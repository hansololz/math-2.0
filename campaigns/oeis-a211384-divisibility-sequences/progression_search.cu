// Compiled after order_scan.cu. Every surviving index e is merely a
// candidate for testing by exact integer arithmetic on the host.
__device__ unsigned euclid(unsigned a, unsigned b) {
    while (b) { unsigned r=a%b; a=b; b=r; }
    return a;
}

extern "C" __global__ void possible(const unsigned *s, unsigned p,
                                    unsigned start, unsigned size,
                                    unsigned cap, unsigned *out) {
    unsigned i=blockIdx.x*256+threadIdx.x;
    if (i>=size) return;
    unsigned e=start+i;
    unsigned t=order(s,p,e);
    out[i]=0;
    if (!t || t>cap) return;
    unsigned q=t/euclid(t,332640);
    if (q>1) {
        unsigned f=least(s,q);
        if (q>251 && f!=q) return;
        do q/=f; while (q%f==0);
        if (q!=1) return;
    }
    if (p==59) {
        if (mod_power(83,t,e)==1) out[i]=t;
    } else if (mod_power(11,t,e)==1 || mod_power(17,t,e)==1 ||
               mod_power(23,t,e)==1 || mod_power(59,t,e)==1) {
        out[i]=t;
    }
}
