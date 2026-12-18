/* One block per term, one warp per congruence at a time. All 1280
   little-endian words are present, with zero extension. Weight rows
   are bounded by 2^20, so even a complete sum is below 2^63. */
typedef unsigned int U;
typedef unsigned long long Q;

__device__ U mod_word(const U *x, const U *weights, U r, U p) {
    Q sum=0;
    const U *w=weights+1280*r;
    for (U i=threadIdx.x%32;i<1280;i+=32) sum+=(Q)x[i]*w[i];
    for (U d=16;d;d>>=1) sum+=__shfl_down_sync(0xffffffffu,sum,d);
    Q root=__shfl_sync(0xffffffffu,sum,0);
    return (U)(root%p);
}

extern "C" __global__ void prime_screen(const U *in,const U *lens,const U *weights,
        const U *small,U ns,const U *rules,U nr,U *out) {
    const U i=blockIdx.x, warp=threadIdx.x/32;
    const U *x=in+i*1280;
    __shared__ U first,possible;
    if (!threadIdx.x) {first=2*ns; possible=0;}
    __syncthreads();
    for (U j=warp;j<ns;j+=8) {
        U p=small[j],u=mod_word(x,weights,j,p*p);
        if (u%p==0 && !(threadIdx.x%32)) atomicMin(&first,2*j+(u==0));
    }
    __syncthreads();
    if (first<2*ns) {
        if (!threadIdx.x) out[i]=first%2;
        return;
    }
    for (U j=warp;j<nr;j+=8) {
        const U *rule=rules+15*j;
        if (10*rule[0]>=8*lens[i]) break;
        bool rejected=false;
        for (U a=1;a<15;a+=2) {
            U p=rule[a],k=rule[a+1];
            Q u=mod_word(x,weights,ns+7*j+a/2,p),v=1;
            if (!u) continue;
            while (k) {
                if (k&1) v=(v*u)%p;
                u=(u*u)%p; k>>=1;
            }
            if (v!=1) {rejected=true;break;}
        }
        if (!rejected) {
            if (!(threadIdx.x%32)) atomicOr(&possible,1u);
            break;
        }
    }
    __syncthreads();
    if (!threadIdx.x) out[i]=possible;
}
