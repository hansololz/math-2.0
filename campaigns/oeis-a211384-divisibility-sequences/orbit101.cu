// One grid block per witness, one bit per pair. All residues below
// 50000000, products below 2^52. No signed arithmetic or floating point.
typedef unsigned int U;
typedef unsigned long long L;
__device__ U power(U x,U a,U p){
    U r=1;
    while(a){
        if(a&1) r=(U)((L)r*x%p);
        x=(U)((L)x*x%p);
        a>>=1;
    }
    return r;
}
extern "C" __global__ void orbit101(const U *xy, U n, const U *data, U *out){
    U k=blockIdx.x, t=threadIdx.x;
    U p=data[3*k], a=data[3*k+1], b=data[3*k+2];
    for(U i=t;i<2048;i+=256){
        bool ok=false;
        if(i<n)
            ok=(L)power(a,xy[2*i],p)*power(b,xy[2*i+1],p)%p==1;
        U v=__ballot_sync(0xffffffffU,ok);
        if(!(t%32)) out[64*k+i/32]=v;
    }
}
