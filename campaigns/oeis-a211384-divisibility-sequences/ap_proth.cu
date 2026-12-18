// NVRTC defines L at launch preparation. Each modulus n is 1 mod 2^32.
// The whole test is a filter. Recheck every accepted prime with GMP.
typedef unsigned U;
typedef unsigned long long Q;

__device__ __forceinline__ void reduce(U *x, U high, const U *n){
    U y[L];
    U borrow=0;
    #pragma unroll
    for (int i=0;i<L;i++){
        Q d=(Q)x[i]-n[i]-borrow;
        y[i]=(U)d;
        borrow=(U)(d>>63);
    }
    #pragma unroll
    for(int i=0;i<L;i++) x[i]=high>=borrow?y[i]:x[i];
}

__device__ __forceinline__ void add(U *x,const U *a,const U *n){
    Q c=0;
    #pragma unroll
    for(int i=0;i<L;i++){
        c+=(Q)x[i]+a[i];
        x[i]=(U)c;
        c>>=32;
    }
    reduce(x,(U)c,n);
}

// CIOS Montgomery square. At the end of each outer loop the
// accumulator is below 2*n. n[0]=1 gives m=-low mod 2^32.
__device__ __forceinline__ void square(U *x,const U *n){
    U t[L]={};
    U high=0;
    #pragma unroll
    for(int i=0;i<L;i++){
        Q c=0;
        #pragma unroll
        for(int j=0;j<L;j++){
            c+=(Q)x[i]*x[j]+t[j];
            t[j]=(U)c;
            c>>=32;
        }
        Q top=c+high;
        U m=0u-t[0];
        c=0;
        #pragma unroll
        for(int j=0;j<L;j++){
            c+=(Q)m*n[j]+t[j];
            if(j) t[j-1]=(U)c;
            c>>=32;
        }
        top+=c;
        t[L-1]=(U)top;
        high=(U)(top>>32);
    }
    reduce(t,high,n);
    #pragma unroll
    for(int i=0;i<L;i++) x[i]=t[i];
}

extern "C" __global__ void proth(const U *numbers, U bits, U count, unsigned char *flags){
    U idx=blockIdx.x*256+threadIdx.x;
    if(idx>=count) return;
    U n[L],one[L]={},x[L];
    #pragma unroll
    for(int j=0;j<L;j++) n[j]=numbers[L*idx+j];
    one[0]=1;
    for(int j=0;j<L*32;j++) add(one,one,n);
    #pragma unroll
    for(int j=0;j<L;j++) x[j]=one[j];
    // Shift n right by one to read (n-1)/2 in binary.
    for(int i=(int)bits-1;i>=1;--i){
        square(x,n);
        if((n[i/32]>>(i%32))&1u){
            U save[L];
            #pragma unroll
            for(int j=0;j<L;j++) save[j]=x[j];
            add(x,x,n);
            add(x,save,n);
        }
    }
    add(x,one,n);
    U nonzero=0;
    #pragma unroll
    for(int j=0;j<L;j++) nonzero|=x[j];
    flags[idx]=nonzero==0;
}
