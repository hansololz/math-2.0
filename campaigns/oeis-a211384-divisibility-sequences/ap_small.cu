// One thread per possible divisor, including composite divisors.
// n_i = first + step*i has gcd(first,step) = 1.
// Solve step*i == -first mod d using the extended Euclidean algorithm.
extern "C" __global__ void strike(unsigned long long first, unsigned step,
                                  unsigned count, unsigned root, unsigned *used) {
    unsigned d=blockIdx.x*256+threadIdx.x+2;
    if (d>root) return;
    unsigned x=step,y=d;
    long long a=1,b=0;
    while(y){
        unsigned q=x/y,t=x%y;
        x=y; y=t;
        long long c=a-q*b;
        a=b; b=c;
    }
    if(x!=1) return;
    long long start=(-(long long)(first%d)*a)%d;
    if(start<0) start+=d;
    for(unsigned i=(unsigned)start;i<count;i+=d) atomicExch(used+i,1u);
}
