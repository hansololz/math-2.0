"""Try exactly two alternate high-to-low decisions, keeping strict successor
monotonicity on ALL sources through the index of M. Original paths use none.
"""
from single import Device, returns, options, data, cuda, U, P, S
from time import perf_counter
from array import array
import ctypes as C
import sys
from collections import Counter

kcode = cuda[:cuda.index('extern "C" __global__ void walk')] + r"""
#define USED(z) (seen[((z)>>5)*cnt+t] & (1u<<((z)&31)))
extern "C" __global__ void branch(unsigned n, unsigned *items, unsigned *pairs, unsigned first,
                                unsigned cnt, unsigned *seen, unsigned *counter, unsigned cap,
                                unsigned generate, unsigned *stats){
    unsigned t=threadIdx.x+blockIdx.x*blockDim.x;
    if(t>=cnt)return;
    unsigned u=first+t;
    unsigned i=3*(generate?u:pairs[4*u]),src=items[i],old=items[i+1],alt=items[i+2];
    const unsigned N=1u<<n,M=N-1;
    unsigned src2=generate?0xffffffffu:pairs[4*u+1], alt2=0;
    bool changed=false, second=false;
    unsigned x=0,h=1,prev=0;
    for(unsigned s=0;s<20*N;s++){
        if(USED(x)){atomicAdd(stats,1);return;}
        seen[(x>>5)*cnt+t]|=1u<<(x&31);
        unsigned v=(h-1)^x;
        if(USED(v))v=h;
        else {
            for(unsigned b=h>>1;b;b>>=1)
                if((b&v) && !USED(v-b))v-=b;
        }
        if(x==src){
            if(v!=old || (alt&x) || alt<=v || alt>=N){atomicAdd(stats,1);return;}
            v=alt;
            changed=true;
        } else {
            if(generate && changed && x>=N && v<N){
                unsigned a=M&~x;
                for(unsigned y=a;y>v;y=(y-1)&a){
                    if(USED(y) || ((x&src)==src && y<alt))continue;
                    unsigned w=y;
                    while(w && USED(y-(w&-w)))w&=w-1;
                    if(!w){
                        unsigned z=atomicAdd(counter,1);
                        if(z<cap){
                            pairs[4*z]=u;
                            pairs[4*z+1]=x;
                            pairs[4*z+2]=v;
                            pairs[4*z+3]=y;
                        }
                    }
                }
            }
            if(x==src2){
                alt2=pairs[4*u+3];
                if(!changed || v!=pairs[4*u+2] || (alt2&x) || alt2<=v || alt2>=N){
                    atomicAdd(stats,1);
                    return;
                }
                second=true;
                v=alt2;
            }
            if(((x&src)==src && v<alt) || ((x&src2)==src2 && v<alt2))return;
        }
        if(x==M){
            if(generate)return;
            if(!second){atomicAdd(stats,1);return;}
            unsigned m=prev>>n,p=v>>n;
            atomicAdd(stats+1,1);
            if(p<n){
                atomicAdd(stats+2,1);
                atomicMin(stats+4,u);
            }
            if(max(m,p)<n){
                atomicAdd(stats+3,1);
                atomicMin(stats+5,u);
            }
            return;
        }
        if(v==h)h*=2;
        if(h>64*N){atomicAdd(stats,1);return;}
        prev=x;x=v;
    }
    atomicAdd(stats,1);
}
"""


def reference(n, cases):
    f = {}
    N = 1 << n
    x = 0
    j = 0
    for s in range(20*N):
        assert x not in f
        v = 0
        while v in f or v == x:
            v = ((v | x)+1) & ~x
        if j<2 and x==cases[j][0]:
            assert v==cases[j][1] and x>=N and v<N
            v=cases[j][2]
            assert v<N and v not in f and not (x&v)
            for i in range(n):
                if v>>i&1:
                    assert v-(1<<i) in f
            j+=1
        b=x
        while b:
            if f[x-(b&-b)]>=v:
                return None
            b&=b-1
        f[x]=v
        if x==N-1:
            assert j==2
            return prev//N,v//N,s
        prev,x=x,v
    raise AssertionError('control')


def run(n, mins, start=0, stop=None):
    assert 4<=n<=13
    d = Device()
    N = 1 << n
    batch=4096
    cap=1 << 22
    limit=200*N
    t0=last=perf_counter()
    try:
        fn=d.build(kcode,'candidates')
        explore=d.build(kcode,'branch')
        pos,ret,counter,items,pairs,seen,stats=[d.alloc(sz) for sz in
             (4*N,6*N,4,12*limit,16*cap,8*N*batch,24)]
        r,p=returns(data(n+6),n)
        assert len(r)==3*(N//2-1)
        for g,a in ((pos,p),(ret,r)):
            d.call('cuMemcpyHtoD_v2',g,P(a.buffer_info()[0]),S(4*len(a)))
        d.call('cuMemsetD32_v2',counter,U(0),S(1))
        d.launch(fn,((N//2+255)//256,1,1),[U(N),pos,ret,counter,items,U(limit)])
        size=U()
        d.call('cuMemcpyDtoH_v2',C.byref(size),counter,S(4))
        total=size.value
        assert total <= limit
        block=(U*(3*total))()
        d.call('cuMemcpyDtoH_v2', C.byref(block),items,S(12*total))
        order=sorted(zip(block[::3],block[1::3],block[2::3]))
        if n<=11:
            assert order==sorted(options(r,p))
        a=array('I',(x for case in order for x in case))
        d.call('cuMemcpyHtoD_v2',items,P(a.buffer_info()[0]),S(12*total))
        if stop is None:
            stop=total
        assert start<stop<=total
        print('first changes',n,start,stop,'of',total,flush=True)

        def launch(idx,num,generate):
            d.call('cuMemsetD32_v2',seen,U(0),S(2*N*num))
            d.launch(explore,((num+255)//256,1,1),[U(n),items,pairs,U(idx),U(num),seen,
                                                   counter,U(cap),U(generate),stats])
        def get(idx):
            row=(U*4)()
            d.call('cuMemcpyDtoH_v2', C.byref(row), C.c_uint64(pairs.value+16*idx), S(16))
            return order[row[0]], tuple(row[1:])

        counts=[0,0,0,0]
        idx=start
        stride=min(512,1<<max(3,18-n))
        weak=False
        while idx<stop:
            if perf_counter()>t0+mins*60:
                print('time limit resume',n,idx,counts,flush=True)
                return
            num=min(stride,stop-idx)
            d.call('cuMemsetD32_v2',stats,U(0),S(4))
            d.call('cuMemsetD32_v2',C.c_uint64(stats.value+16),U(0xffffffff),S(2))
            d.call('cuMemsetD32_v2',counter,U(0),S(1))
            launch(idx,num,1)
            d.call('cuMemcpyDtoH_v2',C.byref(size),counter,S(4))
            if size.value>cap:
                assert stride>=2
                stride//=2
                continue
            for off in range(0,size.value,batch):
                launch(off,min(batch,size.value-off),0)
            st=(U*6)()
            d.call('cuMemcpyDtoH_v2',C.byref(st),stats,S(24))
            assert st[0]==0, (idx,st[:])
            if n<=7:
                tests=[reference(n,get(i)) for i in range(size.value)]
                good=[v for v in tests if v is not None]
                assert st[1:4]==[len(good),sum(p<n for m,p,s in good),
                                           sum(max(m,p)<n for m,p,s in good)]
            for j,k in enumerate((size.value,st[1],st[2],st[3])):
                counts[j]+=k
            if st[3] or (st[2] and not weak):
                weak=True
                witness=get(st[5] if st[3] else st[4])
                m,p,s=reference(n,witness)
                print('witness',n,witness,m,p,s,flush=True)
                assert p<n and (not st[3] or max(m,p)<n)
            idx+=num
            if perf_counter()-last>=90:
                print('checkpoint',n,idx,stop,counts,round(perf_counter()-t0,2),flush=True)
                last=perf_counter()
            if st[3]:
                break
        print('done',n,'start',start,'end',idx,'of',total,'pairs, mono, weak, root',
              counts,'seconds',round(perf_counter()-t0,2),flush=True)
    finally:
        d.close()


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
