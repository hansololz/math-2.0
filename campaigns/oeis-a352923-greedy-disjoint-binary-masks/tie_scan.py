"""Probe robustness to changing the low-bit order at high-to-high steps.
Use a fixed permutation of low bits per trace. Actual path included as seed 0.
"""
from pathlib import Path
import sys
from time import perf_counter
import ctypes as C
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'oeis-a256174-boomerang-fractions'))
from band_cuda import Device, U, S
from collections import Counter
from math import factorial

kernel = r"""
extern "C" __global__ void perturb(unsigned n, unsigned first, unsigned count,
                                      unsigned *seen, unsigned *out) {
    unsigned t=threadIdx.x+blockIdx.x*blockDim.x;
    if(t>=count) return;
    const unsigned N=1u<<n,M=N-1;
    unsigned rank=first+t;
    unsigned order[16];
    // Factorial radix by successively removing one item. Identity chooses MSB first.
    unsigned left=M;
    for(unsigned i=n;i>0;i--){
        unsigned b=rank%i;
        rank/=i;
        unsigned v=left;
        while(b--)v^=1u<<(31-__clz(v));
        order[n-i]=1u<<(31-__clz(v));
        left^=order[n-i];
    }
    unsigned x=0,h=1,prev=0;
    for(unsigned s=0;s<20*N;s++){
        seen[(x>>5)*count+t]|=1u<<(x&31);
        unsigned v=(h-1)^x;
        if(seen[(v>>5)*count+t] & (1u<<(v&31)))v=h;
        else {
            for(unsigned b=h>>1;b>=N;b>>=1){
                if((b&v) && !(seen[((v-b)>>5)*count+t]&(1u<<((v-b)&31))))v-=b;
            }
            // First possible high quotient is fixed. Low-order ties vary.
            bool alt=(x>=N && v>=N);
            for(unsigned k=0;k<n;k++){
                unsigned b=alt?order[k]:(1u<<(n-1-k));
                if((b&v) && !(seen[((v-b)>>5)*count+t]&(1u<<((v-b)&31))))v-=b;
            }
        }
        if(x==M){
            out[t]=(prev>>n)*64+(v>>n);
            out[t+count]=s;
            return;
        }
        if(v==h)h*=2;
        if(h>64*N)return;
        prev=x;x=v;
    }
}
"""

def order(n,i):
    left=list(range(n-1,-1,-1))
    ans=[]
    for k in range(n,0,-1):
        i,b=divmod(i,k)
        ans.append(left.pop(b))
    return ans

def cpu(n,i):
    N=1<<n
    A=set()
    x=0
    perm=order(n,i)
    regular=list(range(n-1,-1,-1))
    moves=[]
    for s in range(20*N):
        A.add(x)
        # Literal reference on small n, then use an independently ordered scan.
        v=0
        while v in A:v=((v|x)+1)&~x
        if x==N-1:return (prev//N,v//N,s,moves)
        if x>=N and v>=N:
            q=v//N
            d=N-1-(x%N)
            for b in perm:
                if d>>b&1 and q*N+(d^(1<<b)) not in A:d^=1<<b
            if q*N+d!=v:moves.append((s,x,v,q*N+d))
            v=q*N+d
        prev,x=x,v
    raise ValueError('control length')

def scan(d,fn,n,first,total):
    batch=min(4096 if n<=9 else 1024,total)
    size=batch*(1<<n)*8
    seen=d.alloc(size)
    ptr=d.alloc(8*batch)
    dist=Counter()
    failed=0
    worst=100
    wit=None
    times=0
    last=perf_counter()
    for off in range(first,first+total,batch):
        cnt=min(batch,first+total-off)
        r=(U*(2*cnt))()
        t0=perf_counter()
        d.call('cuMemsetD32_v2',seen,U(0),S(size//4))
        d.call('cuMemsetD32_v2',ptr,U(0),S(2*cnt))
        d.launch(fn,((cnt+255)//256,1,1),[U(n),U(off),U(cnt),seen,ptr])
        d.call('cuMemcpyDtoH_v2',C.byref(r),ptr,S(8*cnt))
        times+=perf_counter()-t0
        for j in range(cnt):
            m,p=divmod(r[j],64)
            if not p:
                failed+=1
                continue
            dist[m,p]+=1
            if max(m,p)<worst:
                worst=max(m,p)
                wit=(off+j,m,p,r[cnt+j])
            if off==first and (j<3 or (n<=5 and j<100)):
                assert (m,p,r[cnt+j])==cpu(n,off+j)[:3]
        if perf_counter()-last>90:
            print('checkpoint',n,off+cnt,worst,failed,flush=True)
            last=perf_counter()
    print('n',n,'ranks',first,total,'unresolved',failed,'time',round(times,4),'worst',wit,
          'p misses',sum(v for (m,p),v in dist.items() if p<n),
          'r misses',sum(v for (m,p),v in dist.items() if max(m,p)<n),flush=True)
    if worst<n:
        ref=cpu(n,wit[0])
        assert ref[:3]==wit[1:]
        print('tie witness',order(n,wit[0]),len(ref[3]),ref[3][:4],flush=True)

if __name__=='__main__':
    device=Device()
    try:
        fn=device.build(kernel,'perturb')
        for n in range(int(sys.argv[1]),int(sys.argv[2])+1):
            scan(device,fn,n,0,min(factorial(n),int(sys.argv[3])))
    finally:
        device.close()
