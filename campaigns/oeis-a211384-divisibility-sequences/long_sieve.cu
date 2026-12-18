// Mark odd composites above 2^32. One block per odd prime.
// All possible primes are smaller than the first segment start.
typedef unsigned int U;
typedef unsigned long long L;
extern "C" __global__ void mark(const U *primes, L lo, U len, U *marked) {
    U p=primes[blockIdx.x];
    // lo+2*j == 0 modulo p.
    U r=(p-(U)(lo%p))%p;
    if(r&1) r+=p;
    for(U j=(r>>1)+p*threadIdx.x;j<len;j+=256*p)
        atomicOr(marked+(j>>5),1U<<(j&31));
}
extern "C" __global__ void collect(L lo, U len, const U *marked, U *count, L *primes) {
    U j=256*blockIdx.x+threadIdx.x;
    bool ok=j<len && !(marked[j>>5] & (1U<<(j&31)));
    U mask=__ballot_sync(0xffffffffU,ok);
    U lane=threadIdx.x%32;
    U base=0;
    if(!lane && mask) base=atomicAdd(count,__popc(mask));
    base=__shfl_sync(0xffffffffU,base,0);
    if(ok) primes[base+__popc(mask&((1U<<lane)-1))]=lo+2*j;
}
