// Check an explicit list of candidate exponents for the divisibility
// e | m*101^k - 1. All factors below 50 million. For discovery only.
typedef unsigned U;
typedef unsigned long long Q;
extern "C" __global__ void first_hit(U m, U e, const U *ks, U n, U *out) {
    U i=blockIdx.x*256+threadIdx.x;
    if(i>=n) return;
    U k=ks[i], x=m%e, b=101%e;
    for (U j=k; j; j>>=1) {
        if(j & 1) x=(Q)x*b%e;
        b=(Q)b*b%e;
    }
    if(x==1) atomicMin(out,k);
}
