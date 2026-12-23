"""Relax only ties within a high block on high-to-high steps.
All moves involving a low word use the actual numerical greedy order.
A policy can encourage or delay immediate low returns. Discarded outputs
have no implication for the original formula.
"""
from tie_scan import Device,U,S
from collections import Counter
from time import perf_counter
import ctypes as C
import sys

kernel=r"""
#define USED(z) (seen[((z)>>5)*cnt+t] & (1u<<((z)&31)))
__device__ unsigned mix(unsigned a){
    a=(a^(a>>16))*0x7feb352du;
    a=(a^(a>>15))*0x846ca68bu;
    return a^(a>>16);
}
extern "C" __global__ void vary(unsigned n,unsigned cnt,unsigned first,unsigned mode,
                                unsigned *seen,unsigned *out){
    unsigned t=threadIdx.x+blockIdx.x*blockDim.x;
    if(t>=cnt)return;
    unsigned N=1u<<n,M=N-1;
    unsigned x=0,h=1,prev=0,dep=0,changes=0;
    unsigned perm[16];
    unsigned key=first+t;
    for(unsigned i=0;i<n;i++)perm[i]=1u<<i;
    for(unsigned i=n;i>1;i--){
        unsigned j=mix(key+0x9145be4bu*i)%i;
        unsigned w=perm[i-1];perm[i-1]=perm[j];perm[j]=w;
    }
    for(unsigned s=0;s<20*N;s++){
        seen[(x>>5)*cnt+t]|=1u<<(x&31);
        unsigned w=(h-1)^x;
        if(USED(w))w=h;
        else{
            for(unsigned b=h/2;b>=N;b/=2)
                if((w&b) && !USED(w-b))w-=b;
            unsigned top=w;
            for(unsigned b=N/2;b;b/=2)
                if((w&b) && !USED(w-b))w-=b;
            if(x>=N && w>=N && mode){
                unsigned seed=mix(key+0x9e3779b9u*s);
                unsigned rot=(mode&1)?(seed%n):0;
                unsigned z=top;
                for(unsigned i=0;i<n;i++){
                    unsigned b=perm[(i+rot)%n];
                    if((z&b) && !USED(z-b))z-=b;
                }
                bool low=!USED(M-(w&M));
                bool alt=!USED(M-(z&M));
                unsigned b=w>>n;
                unsigned k=mode/2;
                bool prefer=k==1 || (k==2 && b<dep) || (k==3 && b<=dep) ||
                         (k==4 && b==1) || (k==5 && b<dep && !(dep&1)) ||
                         (k==6 && (b&1)) || (k==7 && b<=2);
                bool take=(k==0 || k==8 || low==alt)?(k!=8 || (seed&255)<64):(alt==prefer);
                if(take && z!=w){w=z;changes++;}
            }
        }
        if(x==M){
            out[t]=(prev>>n)*64+(w>>n);
            out[t+cnt]=s;
            out[t+cnt*2]=changes;
            return;
        }
        if(x<N && w>=N)dep=w>>n;
        if(w==h)h*=2;
        if(h>64*N)return;
        prev=x;x=w;
    }
}
"""

def mix(a):
    a&=0xffffffff
    a=(a^(a>>16))*0x7feb352d&0xffffffff
    a=(a^(a>>15))*0x846ca68b&0xffffffff
    return a^(a>>16)

def replay(n,key,mode,show=False):
    perm=[1<<i for i in range(n)]
    for i in range(n,1,-1):
        j=mix(key+0x9145be4b*i)%i
        perm[i-1],perm[j]=perm[j],perm[i-1]
    N=1<<n;M=N-1
    x=0;f={};changes=0;fails=0;dep=0
    for s in range(20*N):
        assert x not in f
        w=1
        while w in f or x&w:w=((w|x)+1)&~x
        if x==M:
            if show:print('checked',n,key,mode,prev//N,w//N,s,changes,'nonincreasing',fails,flush=True)
            return prev//N*64+w//N,s,changes
        if x<N and w>=N:dep=w//N
        if x>=N and w>=N and mode and w&(w-1):
            b=w//N;k=mode//2
            seed=mix(key+0x9e3779b9*s)
            rot=seed%n if mode&1 else 0
            order=perm[rot:]+perm[:rot]
            # Independent direct minimization among all unused compatible residues.
            def candidates():
                mask=M-x%N
                v=mask
                while True:
                    if b*N+v not in f:yield b*N+v
                    if not v:return
                    v=(v-1)&mask
            z=min(candidates(),
                  key=lambda v:tuple(bool(v&bit) for bit in order))
            low=M-w%N not in f and M-w%N!=x
            alt=M-z%N not in f and M-z%N!=x
            prefer=[False,True,b<dep,b<=dep,b==1,b<dep and dep%2==0,b%2==1,b<=2,False][k]
            take=(k!=8 or seed&255<64) if k in [0,8] or low==alt else alt==prefer
            if take and z!=w:w=z;changes+=1
        assert not x&w and w not in f
        for j in range(w.bit_length()):
            if w>>j&1:assert (w^(1<<j)) in f or w^(1<<j)==x
        for j in range(x.bit_length()):
            if x>>j&1:fails+=f[x^(1<<j)]>=w
        f[x]=w;prev,x=x,w
    raise ValueError("long path")

def main(n,total,minutes,first,*modes):
    assert 4<=n<=14 and all(0<=m<18 for m in modes) and 0<total<=2**31 and first+total<=2**32
    start=perf_counter()
    d=Device()
    try:
        fn=d.build(kernel,'vary')
        batch=32768
        seen=d.alloc(8*batch*(1<<n))
        out=d.alloc(batch*12)
        for mode in modes:
            counts=Counter()
            for off in range(first,first+total,batch):
                if perf_counter()>start+60*minutes:
                    print('time cap',n,mode,off,counts,flush=True)
                    return
                cnt=min(first+total-off,batch)
                arr=(U*(3*cnt))()
                d.call('cuMemsetD32_v2',seen,U(0),S(2*cnt*(1<<n)))
                d.call('cuMemsetD32_v2',out,U(0),S(3*cnt))
                d.launch(fn,((cnt+255)//256,1,1),[U(n),U(cnt),U(off),U(mode),seen,out])
                d.call('cuMemcpyDtoH_v2',C.byref(arr),out,S(C.sizeof(arr)))
                if off==first:
                    assert tuple(arr[0::cnt])==replay(n,off,mode)
                cells=arr[:cnt]
                counts.update(cells)
                if not min(cells):raise RuntimeError('incomplete')
                best=min(set(cells),key=lambda v:max(divmod(v,64)))
                if max(divmod(best,64))<n:
                    j=cells.index(best)
                    assert tuple(arr[j::cnt])==replay(n,off+j,mode,True)
                    print('miss',n,mode,off+j,counts,flush=True)
                    return
            print(n,mode,sum(counts.values()),'succ',sum(k for v,k in counts.items() if v%64<n),
                  'best',min((max(divmod(v,64)),*divmod(v,64)) for v in counts),
                  'seconds',round(perf_counter()-start,1),flush=True)
    finally:d.close()

if __name__=='__main__':main(*map(int,sys.argv[1:]))
