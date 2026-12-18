// One block per congruence. Exponent tuples in radix 12 or 5,
// first coordinate fastest. Each modulus is at most 50,000,000.
typedef unsigned int U;
typedef unsigned long long L;
extern "C" __global__ void quartic(const U *data, U *out) {
    U t=threadIdx.x, k=blockIdx.x;
    const U *r=data+7*k;
    U p=r[0], b=r[1], size=b*b*b*b;
    __shared__ U powers[48];
    if(t<4){
        U v=1;
        for(U j=0;j<b;j++){
            powers[12*t+j]=v;
            v=(L)v*r[t+3]%p;
        }
    }
    __syncthreads();
    for(U i=t;i<20736;i+=256){
        bool pass=false;
        if(i<size){
            U v=r[2], j=i;
            for(U d=0;d<4;d++){
                v=(L)v*powers[12*d+j%b]%p;
                j/=b;
            }
            pass=v==1;
        }
        U mask=__ballot_sync(0xffffffffU,pass);
        if(t%32==0) out[648*k+i/32]=mask;
    }
}
