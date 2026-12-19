// One possible predecessor divisor e per thread. Entries use sorted
// (base, exponent, multiplier), so most successive powers are reused.
#ifndef MAX_HITS
#define MAX_HITS 65536
#endif
typedef unsigned U;
typedef unsigned long long Q;
extern "C" __global__ void find_tail(U low,U n,U count,const U *cases,U *out){
    U i=blockIdx.x*256+threadIdx.x;
    if(i>=n) return;
    U e=low+i;
    U p=0,k=0,x=1;
    for(U j=0;j<count;j++){
        U base=cases[3*j],power=cases[3*j+1],m=cases[3*j+2];
        if(base!=p){p=base;k=0;x=1;}
        while(k<power){
            x=(U)(((Q)x*p)%e);
            ++k;
        }
        if(((Q)x*m)%e==1){
            U pos=atomicAdd(out,1u);
            if(pos<MAX_HITS){out[2*pos+1]=j;out[2*pos+2]=e;}
        }
    }
}
