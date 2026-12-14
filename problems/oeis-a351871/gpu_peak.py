"""Exact odd peak replay for affine windows. Run inside the campaign.
Inputs t,d,n are scale origin, stride and count. All coefficients unsigned.
Bounded batches, checked coverage and a hard wall time guard.
"""
from cuda_local import init,Kernel,Buffer
from math import gcd
from time import perf_counter
from rebuild_windows import reconstruct
import sys

src=r"""
using U=unsigned long long;
__device__ __forceinline__ U binary(U x,U y){
    // Both inputs are odd. After every subtraction strip all powers of 2.
    while(x!=y){
        U v=x>y?x-y:y-x;
        y=x<y?x:y;
        x=v>>(__ffsll(v)-1);
    }
    return x;
}
extern "C" __global__ void peak(U m,U u,U r,U d,U n,U *out){
    U i=(U)blockIdx.x*blockDim.x+threadIdx.x;
    unsigned mask=__ballot_sync(0xffffffffu,i<n);
    if(i>=n)return;
    U t=r+i*d, M=t*m;
    U x=M, y=t+m+u;
    unsigned j=0;
    while(y<=M && j<1000){
        U g=binary(x,y);
        U z=g+(x+y)/g;
        x=y;y=z;
        ++j;
    }
    if(y<=M)atomicExch(out+3,i+1);
    // Combine lane counts, total steps and max per full warp or partial warp.
    U steps=j;
    for(int delta=16;delta;delta/=2){
        unsigned other=__shfl_down_sync(mask,j,delta);
        U more=__shfl_down_sync(mask,steps,delta);
        if((threadIdx.x%32)+delta<__popc(mask)){
            steps+=more;
            if(other>j)j=other;
        }
    }
    if((threadIdx.x%32)==0){
        atomicAdd(out,(U)__popc(mask));
        atomicAdd(out+1,steps);
        atomicMax(out+2,(U)j);
    }
}
"""
def prepare():
    assert __debug__
    init()
    return Kernel(src,"peak"),Buffer(4)

def compute(dev,m,u,r,d,n):
    assert 0<u<m and m%2 and u%2 and r>1 and r%2 and d>0 and d%2==0
    assert 1<=n<=2**30 and m*(r+(n-1)*d)<2**61 and d<2**64
    kernel,counters=dev
    counters.data[:]=[0,0,0,0]
    counters.send()
    kernel.run((n+127)//128,128,m,u,r,d,n,counters.address)
    h,s,k,fail=counters.read()
    if fail:raise ValueError("replay",m,u,r+(fail-1)*d)
    assert h==n and k<=1000 and s<=n*k
    return h,s,k

def cpu(m,u,r,d,n):
    steps=mx=0
    for i in range(n):
        t=r+i*d
        M=m*t
        x,y=M,t+m+u
        j=0
        while y<=M:
            g=gcd(x,y)
            x,y=y,x//g+y//g+g
            j+=1
            if j>1000:raise ValueError(t)
        steps+=j
        mx=max(mx,j)
    return n,steps,mx

def pilot(dev):
    for u in [1,11]:
        m=13
        row=max(reconstruct(m,u),key=lambda x:x[-1])
        _,_,r,d,n=row
        for size,offset in [(31,1),(128,0),(100003,0),(100003,n-100003)]:
            args=m,u,r+d*offset,d,size
            a=perf_counter()
            g=compute(dev,*args)
            b=perf_counter()
            c=cpu(*args)
            assert g==c,(g,c)
            print("control",u,offset,g,round(b-a,5),round(perf_counter()-b,5),flush=True)
        for size in (2**22,2**25):
            a=perf_counter()
            got=compute(dev,m,u,r,d,size)
            dt=perf_counter()-a
            print("pilot",u,got,round(dt,4),round(size/dt/1e6,2),"million/s",flush=True)

def run(dev,m,u,seconds,skip=0,chunk=2**25):
    rows=sorted(reconstruct(m,u),key=lambda x:-x[-1])
    total=sum(r[-1] for r in rows)
    print("begin",m,u,len(rows),total,skip,flush=True)
    start=perf_counter()
    seen=work=mx=0
    offset=0
    mark=0
    assert 0<=skip<total
    for j,(_,_,r,d,n) in enumerate(rows):
        i=max(0,skip-offset)
        while i<n:
            if perf_counter()-start>=seconds: raise TimeoutError(skip+seen)
            take=min(chunk,n-i)
            h,s,k=compute(dev,m,u,r+d*i,d,take)
            seen+=h;work+=s;mx=max(mx,k)
            i+=take
            assert skip+seen==offset+i
            if seen-mark>=2**31 or i==n:
                print("row",j,i,skip+seen,work,mx,round(perf_counter()-start,3),flush=True)
                mark=seen
        offset+=n
    assert seen+skip==total
    print("complete",m,u,skip,seen,work,mx,round(perf_counter()-start,3),flush=True)

if __name__=="__main__":
    dev=prepare()
    if len(sys.argv)==1:pilot(dev)
    else:run(dev,*map(int,sys.argv[1:]))
