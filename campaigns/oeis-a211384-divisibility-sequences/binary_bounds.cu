// Least prime factor for odd composites up to the selected sieve limit.
// Each batch has a contiguous range [lo,hi) of odd-number indices.
// Use 64-bit arithmetic for the first odd multiple and stop at hi.
extern "C" __global__ void strike(unsigned *s, const unsigned *primes,
                                  unsigned start, unsigned lo, unsigned hi) {
    unsigned p=primes[start+blockIdx.y];
    unsigned long long f=2ull*lo+1;
    unsigned long long m=(f+p-1)/p;
    if (m<p) m=p;
    if (!(m&1)) ++m;
    unsigned long long k=(m*p)/2+(unsigned long long)p*(blockIdx.x*256+threadIdx.x);
    for (;k<hi;k+=(unsigned long long)p*gridDim.x*256)
        atomicMin(s+k,p);
}

// One thread per n. Input begins at first, and length is count.
// The largest sum before deducting is at most 10*40960.
extern "C" __global__ void coarse(const unsigned *s, const unsigned *bits,
                                  unsigned first, unsigned count, unsigned *out) {
    unsigned i=blockIdx.x*256+threadIdx.x;
    if (i>=count) return;
    unsigned n=first+i,m=n,a=0,b=0;
    while (m>1) {
        unsigned p=(m&1) ? s[m/2] : 2;
        if (p==0xffffffffu) p=m;
        unsigned d=n/p;
        b+=bits[(d+99999)/100000];
        if (a) b-=bits[d/a/100000]-1;
        else a=p;
        do m/=p; while (m%p==0);
    }
    out[i]=b;
}
