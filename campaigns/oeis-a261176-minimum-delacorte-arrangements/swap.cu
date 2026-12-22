// One block explores the full swap graph on a chosen set of 64 mobile labels.
// W has zero diagonal, gcd-1 elsewhere. w, bx and by include all locked labels.
__device__ __forceinline__ unsigned mix32(unsigned h){
    h ^= h >> 16; h *= 0x7feb352d; h ^= h >> 15; h *= 0x846ca68b; return h ^ (h >> 16);
}
extern "C" __global__ void search64(const int *W,const int *info,const int *order,int *result,
                            int N, int steps, unsigned salt, int variant
#ifdef PERTURB
                            ,const int *meta,const int *clusters,int L,int scale
#endif
){
#ifdef PERTURB
    __shared__ int correction[64], club[64], mark[529], wt[64], score1[64], adjust[64];
#endif
    __shared__ int X[64],Y[64],R[64],BX[64],BY[64],A[64],P[64],recent[64];
    __shared__ int E[64*64], now[64], last[64*64], best[64];
    __shared__ long long key[4];
    int tid=threadIdx.x, i=tid&63, g=blockIdx.x;
    unsigned h=mix32(salt+g);
    int ten=3+(h%9), amp=30+int((h>>5)%330);
    int mode=(variant<0 ? int((h>>16)&3) : variant);
    int leave=steps>48?steps-32:steps;
#ifdef PERTURB
    // L families, each identified by a prime p, with cells k*p for 1<=k<=m.
    // At the end use the rearrangement inequality to restore the best true prices.
    for(int l=tid;l<N;l+=128)mark[l]=-1;
    if(tid<L){
        int band=clusters[6*tid+5]; // range of primes in this group
        int v=scale;
        if(scale<0)v=((h>>20)&7)*(-scale);
        wt[tid]=(int(mix32(h^((tid+1)*0x94873f1bU))%201)-100)*band*v/10000;
        wt[tid]=max(1-clusters[tid*6],wt[tid]);
    }
    __syncthreads();
#endif
    if(tid<64){
        int a=order[g*64+i];
        P[i]=a;
        X[i]=info[5*a]; Y[i]=info[5*a+1]; R[i]=X[i]*X[i]+Y[i]*Y[i];
        A[i]=info[5*a+2];BX[i]=info[5*a+3];BY[i]=info[5*a+4];
#ifdef PERTURB
        club[i]=meta[4*a];mark[a]=i;
        correction[i]=club[i]<0?0:wt[club[i]];
        A[i]+=correction[i]*meta[4*a+1];
        BX[i]+=correction[i]*meta[4*a+2];BY[i]+=correction[i]*meta[4*a+3];
#endif
        now[i]=i;best[i]=i;recent[i]=0;
    }
    __syncthreads();
    for(int t=tid;t<4096;t+=128){
        E[t]=W[P[t>>6]*N+P[t&63]];
#ifdef PERTURB
        if(club[t>>6]>=0 && club[t>>6]==club[t&63] && (t>>6)!=(t&63))
            E[t]+=correction[t>>6]*((E[t]+1)/clusters[club[t>>6]*6]);
#endif
        last[t]=0;
    }
    __syncthreads();
    int cost=0,record=2147483647,where=-1;
    for(int step=0;step<steps;++step){
        long long vote=0x7fffffffffffffffLL;
        int temp=step<leave?amp*(leave-step)/leave:0;
        int u=X[i],v=Y[i],a=A[i],b=BX[i],c=BY[i],r=R[i],id=now[i];
        unsigned entropy=mix32(h+step*0x83db7ab9U+tid*0x175533a1U);
        #pragma unroll 4
        for(int q=1+(tid>>6)*16;q<=16+(tid>>6)*16;++q){
            int j=(i+q)&63;
            int dx=X[j]-u,dy=Y[j]-v;
            int delta=(a-A[j])*(R[j]-r)-2*(dx*(b-BX[j])+dy*(c-BY[j]))+2*E[i*64+j]*(dx*dx+dy*dy);
            int rating=delta;
            if(step<leave){
                bool ban=(last[i*64+now[j]]>step || last[j*64+id]>step);
                if(mode&1) ban=ban || (recent[i]>step || recent[j]>step);
                else ban=ban || (recent[i]>step && recent[j]>step);
#ifdef PERTURB
                if(a==0 && A[j]==0)rating+=10000000;
#endif
                if(ban && cost+delta>=0)rating+=20000000;
                entropy=entropy*1664525U+1013904223U;
                rating+=(int(entropy>>23)*temp)>>8;
                if(mode&2)rating-=min(12,dx*dx+dy*dy)*temp/3;
                if(step==0 && !((i==0 && j==1)||(i==1 && j==0))) rating+=40000000;
            }
            long long score=(long long)rating*4096+i*64+j;
            vote=min(vote,score);
        }
        #pragma unroll
        for(int k=16;k;k>>=1)vote=min(vote,__shfl_xor_sync(0xffffffff,vote,k));
        if((tid&31)==0)key[tid>>5]=vote;
        __syncthreads();
        long long low=min(min(key[0],key[1]),min(key[2],key[3]));
        int s=int((low>>6)&63),t=int(low&63);
        int dx=X[t]-X[s],dy=Y[t]-Y[s];
        int d=(A[s]-A[t])*(R[t]-R[s])-2*(dx*(BX[s]-BX[t])+dy*(BY[s]-BY[t]))+2*E[s*64+t]*(dx*dx+dy*dy);
        int Wdiff=E[i*64+s]-E[i*64+t];
        int j=i==s?t:s;
        int xx=X[j],yy=Y[j],rr=R[j],slot=now[j];
        __syncthreads();
        if(step>=leave && d>=0)break;
        cost+=d;
        if(tid<64){
            BX[i]+=Wdiff*dx;BY[i]+=Wdiff*dy;
            if(i==s||i==t){
                last[i*64+id]=step+ten+2;
                recent[i]=step+(ten+2)/2;
                X[i]=xx;Y[i]=yy;R[i]=rr;now[i]=slot;
            }
            if(cost<record)best[i]=now[i];
        }
        if(cost<record){record=cost;where=step;}
        __syncthreads();
    }
#ifdef PERTURB
    if(tid<L){
        const int p=clusters[tid*6], m=N/p;
        int ci=0;
        for(int k=1;k<=m;++k){
            int a=p*k-1,l=mark[a];
            int src=l<0?a:P[best[l]];
            for(int j=1;j<k;++j){
                int b=p*j-1,f=mark[b];
                int dest=f<0?b:P[best[f]];
                int dx=info[src*5]-info[dest*5],dy=info[src*5+1]-info[dest*5+1];
                ci+=((W[a*N+b]+1)/p)*(dx*dx+dy*dy);
            }
        }
        score1[tid]=ci;
    }
    __syncthreads();
    if(tid<L){
        int base=clusters[tid*6+1], total=clusters[tid*6+2], ei=score1[tid];
        int rank=0;
        for(int j=base;j<base+total;j++)
            rank+=score1[j]>ei || (score1[j]==ei && j<tid);
        int orig=clusters[tid*6+3],p=clusters[tid*6];
        adjust[tid]=(clusters[(base+rank)*6]-p)*ei-wt[tid]*(ei-orig);
    }
    __syncthreads();
    if(tid==0){
        cost=record;
        for(int j=0;j<L;++j)record+=adjust[j];
    }
#endif
    if(tid<64)result[g*68+tid]=best[i];
    if(tid==0){
        result[g*68+64]=record;result[g*68+65]=where;result[g*68+66]=cost;result[g*68+67]=mode;
    }
}
