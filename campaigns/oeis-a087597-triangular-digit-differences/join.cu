// V_j is the sum of the absolute signed boundary digits times their place values.
using I = long long;
using U = unsigned long long;
__device__ inline int mod9(I x) {
    int t = x % 9;
    return t < 0 ? t+9 : t;
}
__device__ inline I mag(I x) {return x < 0 ? -x : x;}
__device__ inline I change(I n, I l) {
    I acc=0, w=1;
    while(n) {
        I digit=(l-n)%10;
        if(digit<0) digit+=10;
        I delta=l-digit;
        acc+=w*mag(delta);
        n=(n-delta)/10;
        l=digit;
        w*=10;
        if (w>100000000000000LL) return -5;
    }
    return acc/5;
}
extern "C" __global__ void join87(const I *hi, const I *lo, U *out, U n, U m, U cap){
    U pos=blockIdx.x*(U)blockDim.x+threadIdx.x, idx=pos/m;
    if(idx>=n)return;
    const I* h=hi+idx*6;
    const I* t=lo+(pos-idx*m)*5;
    I a=h[0],c=h[1],d=h[2],p6=h[3],u4=h[4],u3=h[5];
    I b=t[0],e=t[1],r2=t[2],y0=t[3],u1=t[4];
    if(a*b%5 || (a+b+c+d+e)%3) return;
    I n2=(e*e+2*b*d)/8;
    I f2=change(n2,r2);
    if(f2<0){atomicAdd(out+1,1ULL);return;}
    if((f2-u1*u1)%y0)return;
    I u2=(f2-u1*u1)/y0;
    if(mag(u2)>2000000)return;
    I n6=(c*c+2*a*e)/8;
    if((p6==0 && n6<0)||(p6==9 && n6>0))return;
    int r6=mod9(p6+n6);
    I target=mag(2*u4*u2);
    for(int t6=r6;t6<=9;t6+=9) {
        I f6=change(n6,t6);
        if(f6<0){atomicAdd(out+1,1ULL);return;}
        if(mag(f6-u3*u3)==target){
            U slot=atomicAdd(out,1ULL);
            if(slot<cap)out[2+slot]=pos;
            return;
        }
    }
}
