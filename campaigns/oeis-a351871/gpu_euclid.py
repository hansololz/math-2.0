"""Independent arithmetic and scale generation for the second check.
Sweep each row in reverse, Euclid remainders, direct replay from (ut,mt).
"""
from cuda_local import init,Kernel,Buffer
from time import perf_counter
from pathlib import Path
from math import gcd
import sys

def windows(m,u,cut=10**6,cap=500000):
    # Separate traversal. The flags are pairs of linear functions required coprime.
    moves=0
    stack=[(m-u,-1,u,0,2,(cut//m+1)|1,[(m-u,-1,1,u,0)])]
    while stack:
        A,a,B,b,D,r,flags=stack.pop()
        moves+=1
        if moves>cap or len(flags)>151: raise TimeoutError
        v=m*(m+u)
        while gcd(v,D)>1:v//=gcd(v,D)
        if v==1 and gcd(r+m+u,m*(m+u))==1:continue
        if any(gcd((p*r+q)//f,p*D//f,s*r+l,s*D)>1 for p,q,f,s,l in flags):continue
        T=abs(a)+4*m*(abs(b)+4*m)+1
        if not B:T=max(T,b*b+abs(a)+1)
        if not A:T=max(T,(a*a//4+a+1-b)//B+1)
        if r<T:
            N=(T-r+D-1)//D
            yield r+D*(N-1),D,N
            r+=D*N
        if not A or not B:continue
        # large factor
        if A%B==0:
            j=A//B
            if j%2 and a%j==0:
                k=b-a//j
                if k%2==0 and 0<k-j<=m//B and gcd(k,j)==1:
                    stack.append(((k-j)*B,(k-j)*(b-k),A,a,D,r,flags))
        # small factor
        for h in range(1,(A+m)//B+1,2):
            H=h*B-A
            c=h*(b-h)-a
            if H<0 or (H==0 and c<=0) or (H==m and c>0):continue
            z=gcd(A*D,h)
            if (A*r+a)%z:continue
            M=h//z
            i=(-(A*r+a)//z)*pow(A*D//z,-1,M)%M
            stack.append((H,c,A,a,D*M,r+D*i,flags+[(A,a,h,B,b-h)]))

kernel=r"""
typedef unsigned long long word;
extern "C" __global__ void audit(word m,word u,word last,word stride,word n,word *data){
    word j=threadIdx.x+blockIdx.x*(word)blockDim.x;
    __shared__ unsigned sums[256],high[256];
    unsigned lane=threadIdx.x;
    unsigned updates=0;
    if(j<n){
        word t=last-stride*j;
        word a=t*u,b=t*m,peak=b;
        do{
            word p=a,q=b;
            while(q!=0){
                word r=p%q;p=q;q=r;
            }
            word v=p+a/p+b/p;
            a=b;b=v;
            ++updates;
        }while(b<=peak && updates<2048);
        if(b<=peak) atomicAdd(data+3,1ULL);
    }
    sums[lane]=high[lane]=updates;
    __syncthreads();
    for(int h=128;h>0;h>>=1){
        if(lane<h){
            sums[lane]+=sums[lane+h];
            if(high[lane+h]>high[lane])high[lane]=high[lane+h];
        }
        __syncthreads();
    }
    if(lane==0){
        atomicAdd(data,(word)(n-j<256?n-j:256));
        atomicAdd(data+1,(word)sums[0]);
        atomicMax(data+2,(word)high[0]);
    }
}
"""
def audit(m,u,limit,skip=0):
    assert __debug__ and gcd(m,u)==1 and 0<u<m and m%2==u%2==1
    rows=sorted(windows(m,u),key=lambda x:-x[-1])
    N=sum(n for t,d,n in rows)
    print("audit",m,u,len(rows),N,skip,flush=True)
    if m==13:
        from rebuild_windows import reconstruct
        assert sorted(rows)==sorted((r+d*(n-1),d,n) for _,_,r,d,n in reconstruct(m,u))
    t0=perf_counter()
    init()
    fn=Kernel(kernel,"audit")
    buf=Buffer(4)
    buf.send()
    offset=last=0
    assert 0<=skip<N and N*2048<2**64
    for i,(t,d,n) in enumerate(rows):
        assert 1<t-d*(n-1) and t%2 and d%2==0 and d<2**64 and t*m<2**62
        j=max(0,skip-offset)
        while j<n:
            if perf_counter()-t0>=limit:raise TimeoutError(offset+j)
            k=min(n-j,2**24)
            fn.run((k+255)//256,256,m,u,t-j*d,d,k,buf.address)
            j+=k
            cnt,steps,mx,bad=buf.read()
            assert not bad and cnt==offset+j-skip and steps>=cnt
            if cnt-last>=2**31 or j==n:
                print('row',i,j,cnt,steps-cnt,mx-1,round(perf_counter()-t0,2),flush=True)
                last=cnt
        offset+=n
    assert cnt+skip==N
    ans=[m,u,skip,cnt,steps-cnt,mx-1]
    if skip==0 and m==13 and u in (1,11):
        tokens=Path(f"gpu_13_{u}.txt").read_text().splitlines()[-1].split()
        assert tokens[0]=='complete' and list(map(int,tokens[1:7]))==ans
    print('verified',*ans,round(perf_counter()-t0,2),flush=True)

if __name__=='__main__':audit(*map(int,sys.argv[1:]))
