// Sparse left vector times transposed right vectors. Each block writes one minimum.
// The mask guards exact pairwise disjointness of label supports, including singleton primes.
extern "C" __global__ void strong(const int *vec,const int *left,const int *ptr,
        const unsigned *mask,const int *cost,int *out,int *size,int cap,int n,int off,int words){
    int i=blockIdx.x+off,l=threadIdx.x;
    for(int j=l;j<i;j+=256){
        int z=0;
        for(int k=ptr[i];k<ptr[i+1];++k){
            int a=left[k*3];
            z+=left[k*3+1]*vec[2*a*n+j]+left[k*3+2]*vec[(2*a+1)*n+j];
        }
        if(4*z<=cost[i]+cost[j])continue;
        unsigned conflict=0;
        for(int k=0;k<words;++k)conflict|=mask[i+k*n]&mask[j+k*n];
        if(conflict)continue;
        int p=atomicAdd(size,1);
        if(p<cap){out[p*3]=i;out[p*3+1]=j;out[p*3+2]=cost[i]+cost[j]-2*z;}
    }
}
