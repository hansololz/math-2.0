// Sparse left vector times transposed right vectors. Each block writes one minimum.
// The mask guards exact pairwise disjointness of label supports, including singleton primes.
extern "C" __global__ void joins(const int *vec,const int *left,const int *ptr,
        const unsigned *mask,const int *cost,int *out,int n,int off,int words){
    int i=blockIdx.x+off,l=threadIdx.x;
    long long key=0x7fffffffffffffffLL;
    for(int j=l;j<i;j+=256){
        int z=0;
        for(int k=ptr[i];k<ptr[i+1];++k){
            int a=left[k*3];
            z+=left[k*3+1]*vec[2*a*n+j]+left[k*3+2]*vec[(2*a+1)*n+j];
        }
        int pair=cost[i]+cost[j]-2*z;
        long long v=(long long)pair*1000000LL+j;
        if(v<key){
            unsigned conflict=0;
            for(int k=0;k<words;++k)conflict|=mask[i+k*n]&mask[j+k*n];
            if(!conflict)key=v;
        }
    }
    __shared__ long long a[8];
    for(int k=16;k;k>>=1)key=min(key,__shfl_xor_sync(0xffffffff,key,k));
    if((l&31)==0)a[l>>5]=key;
    __syncthreads();
    if(!l){
        for(int k=1;k<8;++k)key=min(key,a[k]);
        if(key==0x7fffffffffffffffLL){out[i*2]=1000000000;out[i*2+1]=-1;}
        else{
            int j=(key%1000000+1000000)%1000000;
            out[i*2]=(key-j)/1000000;out[i*2+1]=j;
        }
    }
}
