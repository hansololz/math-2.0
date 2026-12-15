"""Raw-continuant GPU check for small lengths on B=220, s=196.
Shares the price table and group scheduler with the primitive-pair version.
"""
SRC = r"""
typedef unsigned U;
typedef unsigned long long L;
// Keep X_j, N^2 X_(j-1) modulo 2^160, with V_0=-N.
struct Prefix {
    U x[5],v[5],record[4];
    int a,b,E,A,J,even,unused;
#ifdef CHECK11
    U x11,y11;
#endif
};
#ifdef CHECK11
__constant__ U powers11[9]={1,11,121,1331,14641,161051,1771561,19487171,214358881};
#endif
__device__ U low(const U *x,int offset) {
    int i=offset/32,s=offset%32;
    U a=x[i]>>s;
    if(s>28)a|=x[i+1]<<(32-s);
    return a&15;
}
__device__ int need(int j,int k){return max(0,4*j+61-2*k);}
__device__ int tri(int z){return z*z*z;}
__device__ int deficit(U record,U *next,int fee,int cap,int h0){
    // The leading string remains open to the other end of the word.
    int hits=record%64;
    int head=(record>>6)&63,tail=(record>>12)&63;
    bool initial=(record&(1u<<18))==0;
    if(fee){
        hits++;
        if(initial)head=min(cap,head+fee);
        else tail=min(cap,tail+fee);
    } else {
        if(tail>=cap)head=cap;
        initial=false;
        tail=0;
    }
    *next=hits+(head<<6)+(tail<<12)+(initial?0:1<<18);
    int block=max(0,cap-head-tail);
    return h0 ? min(block,cap*max(0,h0-hits)/h0) : block;
}
extern "C" __global__ void step(const Prefix *src,Prefix *out,U *counts,U n,U limit,
    int k,int j,const U *fees,int first,int last) {
    U index=blockIdx.x*blockDim.x+threadIdx.x;
    if(index>=n)return;
    const Prefix &p=src[index];
    int q=need(j,k),m=1<<(need(j+1,k)-q);
    int u=low(p.x,q),v=low(p.v,q);
    int step=1;
    while(step*u%m)step*=2;
    if(v%(m/step))return;
    int r=first;
    while((r*u+v)%m)r++;
    int z=p.a-p.b, t=p.a+p.b;
    int rest=k-j-1,more=rest/2;
    int high=min(last,196-more-p.a);
    for(;r<=high;r+=step){
#ifdef CHECK11
        // The same end has exponent -12 at 11. Impose the first
        // eight powers of the raw prefix divisibility simultaneously.
        int q11=min(8,max(0,2*j+15-k));
        U x11=(U)(((L)r*p.x11+48620ULL*p.y11)%214358881ULL);
        if(q11 && x11%powers11[q11])continue;
#endif
        int w=z+r;
        int ee=p.E+tri(w)-tri(z);
        int H=899972-ee-abs(tri(w));
        if(H<0)break;
        int A=p.A+w*w-z*z;
        int free=392-t-r-abs(w);
        int diff=max(0,abs(A+w*abs(w))-36);
        if(3LL*diff*diff>4LL*H*free)continue;
        int even=p.even+(r%2==0)+(r%4==0);
        int ea=196-p.a-r-more,eb=196-p.b-rest+more;
        if(ea<0||eb<0||even+ea%2+eb%2>2*k-59)continue;
        int J=p.J+6*t*(w*w-z*z)+6*z*r*r+4*tri(r);
        if(rest==1){
            if(ea||H||w<=0)continue;
            int area=A+w*w;
            if(abs(area)!=28&&abs(area)!=32&&abs(area)!=36)continue;
            int total=J+6*(t+r)*w*w+2*tri(w);
            if(abs(abs(1176*area-total)-6*48620*abs(area))>36000)continue;
            atomicAdd(counts+1,1u);
            continue;
        }
        int R=392-t-r;
        int centered=abs(3*(392+t+r)*A-J);
        int h=3*(t+r);
        int d=99999999;
        for(int a=28;a<=36;a+=4)
            d=min(d,abs(abs(centered-291720*a)-h*a));
        d=max(0,d-36000);
        int a0=max(0,abs(A)-36);
        if(1LL*d*d+9LL*R*R*a0*a0>4LL*R*R*R*(899972-ee))continue;
        U codes[4];
        int due=deficit(p.record[0],codes,fees[r-1],16,k-22)
               +deficit(p.record[1],codes+1,fees[195+r],52,k-12)
               +deficit(p.record[2],codes+2,fees[391+r],60,0)
               +deficit(p.record[3],codes+3,fees[587+r],32,0);
        if(R-rest<due)continue;
        U id=atomicAdd(counts,1u);
        if(id>=limit)continue;
        Prefix &b=out[id];
        L l=0,g=0;
        #pragma unroll
        for(int i=0;i<5;i++){
            l+=(L)r*p.x[i]+p.v[i];
            g+=48620ULL*48620ULL*p.x[i];
            b.x[i]=(U)l;b.v[i]=(U)g;
            l>>=32;g>>=32;
        }
        #pragma unroll
        for(int i=0;i<4;i++)b.record[i]=codes[i];
        b.a=p.b;b.b=p.a+r;b.E=ee;b.A=-A;b.J=-J;b.even=even;b.unused=0;
#ifdef CHECK11
        b.x11=x11;
        b.y11=(U)(48620ULL*p.x11%214358881ULL);
#endif
    }
}
"""
