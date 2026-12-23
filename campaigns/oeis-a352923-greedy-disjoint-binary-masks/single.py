"""One change at a return. Check all later steps, and successor monotonicity.
This is a robustness test of an auxiliary statement. It does not change
the sequence in the A352923 computation.
"""
from array import array
from collections import Counter
import ctypes as C
from pathlib import Path
import sys
from time import perf_counter
from escapes import data
from tie_scan import Device, S, U
P = C.c_void_p

cuda = r"""
extern "C" __global__ void candidates(unsigned N, unsigned *p, unsigned *ret,
                                      unsigned *counter, unsigned *items,unsigned cap) {
    unsigned t=threadIdx.x+blockIdx.x*blockDim.x;
    if(t>=N/2-1)return;
    unsigned x=ret[3*t], w=ret[3*t+1], s=ret[3*t+2];
    unsigned a=(N-1)&~x;
    for(unsigned y=a;y>w;y=(y-1)&a){
        if(p[y]<=s)continue;
        unsigned j=y;
        while(j && p[y-(j&-j)]<=s)j&=j-1;
        if(!j) {
            unsigned n=atomicAdd(counter,1);
            if(n<cap){
                items[3*n]=x;
                items[3*n+1]=w;
                items[3*n+2]=y;
            }
        }
    }
}
extern "C" __global__ void walk(unsigned n, unsigned *items, unsigned first,unsigned cnt,
                                unsigned *seen,unsigned *out){
    unsigned t=threadIdx.x+blockIdx.x*blockDim.x;
    if(t>=cnt)return;
    unsigned i=3*(first+t),src=items[i],old=items[i+1],alt=items[i+2];
    const unsigned N=1u<<n,M=N-1;
    bool changed=false,mono=true;
    unsigned x=0,h=1,prev=0;
    for(unsigned s=0;s<20*N;s++){
        if(seen[(x>>5)*cnt+t] & (1u<<(x&31)))return;
        seen[(x>>5)*cnt+t]|=1u<<(x&31);
        unsigned v=(h-1)^x;
        if(seen[(v>>5)*cnt+t] & (1u<<(v&31)))v=h;
        else {
            for(unsigned b=h>>1;b;b>>=1){
                if((b&v) && !(seen[((v-b)>>5)*cnt+t]&(1u<<((v-b)&31))))v-=b;
            }
        }
        if(x==src){
            if(v!=old || (alt&x) || alt<=v || alt>=N)return;
            v=alt;
            changed=true;
        } else if((x&src)==src && v<alt)mono=false;
        if(x==M){
            if(!changed)return;
            out[t]=((prev>>n)*64+(v>>n))*2+mono;
            out[t+cnt]=s;
            return;
        }
        if(v==h)h*=2;
        if(h>64*N)return;
        prev=x;x=v;
    }
}
"""


def literal(n, case):
    # All subsequent decisions by upward numerical scan. Check monotonicity
    # explicitly against every immediate submask, including other sources.
    N = 1 << n
    src, old, alt = case
    x = 0
    f = {}
    mono = True
    for s in range(20*N):
        assert x not in f
        v = 0
        while v in f or v == x:
            v = ((v | x)+1) & ~x
        if x == src:
            assert v == old and alt not in f and not alt & x
            v = alt
        u = x
        while u:
            if f[x-(u & -u)] >= v:
                mono = False
            u &= u-1
        f[x] = v
        if x == N-1:
            assert src in f
            return prev//N, v//N, int(mono), s
        prev, x = x, v
    raise ArithmeticError('literal step limit')


def returns(f, n):
    N = 1 << n
    x = 0
    r = array('I')
    pos = array('I',[0])*N
    s = 0
    while True:
        if x < N:
            pos[x] = s
        if x == N-1:
            break
        y = f[x]
        if x >= N and y < N:
            r.extend((x,y,s))
        x = y
        s += 1
    assert len(r) == 3*(N//2-1) and len(set(pos)) == N
    return r, pos


def options(r, p):
    for i in range(0, len(r), 3):
        x, w, s = r[i:i+3]
        for y in range(w+1,len(p)):
            if p[y]>s and not x&y and all(p[y-(1 << j)]<=s for j in range(y.bit_length()) if y>>j&1):
                yield x, w, y


def run(lo, hi, mins, skip=0):
    assert 3<=lo<=hi<=17
    d = Device()
    deadline = perf_counter()+mins*60
    try:
        fn, walk = d.build(cuda,'candidates'), d.build(cuda,'walk')
        top = 1 << hi
        batch = min(8192, 1 << (27-hi))
        cap = min(1 << 24, top*128)
        pos, ret, counter, items = [d.alloc(b) for b in (4*top, 6*top, 4, 12*cap)]
        seen = d.alloc(8*top*batch)
        out = d.alloc(8*batch)
        f = data(hi+6)
        for n in range(lo,hi+1):
            N = 1 << n
            r, p = returns(f,n)
            for g, a in ((pos,p),(ret,r)):
                d.call('cuMemcpyHtoD_v2',g,P(a.buffer_info()[0]), S(4*len(a)))
            d.call('cuMemsetD32_v2',counter,U(0),S(1))
            d.launch(fn,((N//2+255)//256,1,1),[U(N),pos,ret,counter,items,U(cap)])
            count = U()
            d.call('cuMemcpyDtoH_v2', C.byref(count), counter, S(4))
            total = count.value
            assert 0 < total <= cap
            flat = (U*(total*3))()
            d.call('cuMemcpyDtoH_v2', C.byref(flat), items, S(12*total))
            # Sort the generated cases to fix order across restarts.
            order = sorted(zip(flat[::3],flat[1::3],flat[2::3]))
            if n<=11:
                assert order == sorted(options(r,p))
            a = array('I',(x for case in order for x in case))
            d.call('cuMemcpyHtoD_v2',items,P(a.buffer_info()[0]),S(12*total))
            stats = Counter()
            controls = set()
            t0 = last = perf_counter()
            start = skip if n==lo else 0
            print('start', n, 'cases', total, 'batch', batch, 'skip', start,flush=True)
            for off in range(start,total,batch):
                if perf_counter()>deadline:
                    print('time limit, resume', n, off,flush=True)
                    return
                cnt = min(batch,total-off)
                d.call('cuMemsetD32_v2',seen,U(0),S(2*N*cnt))
                d.call('cuMemsetD32_v2',out,U(0),S(2*cnt))
                d.launch(walk,((cnt+255)//256,1,1),[U(n),items,U(off),U(cnt),seen,out])
                buf = (U*(2*cnt))()
                d.call('cuMemcpyDtoH_v2',C.byref(buf),out,S(8*cnt))
                for j in range(cnt):
                    code, mono = divmod(buf[j],2)
                    m,p = divmod(code,64)
                    assert m and p, (n, off+j, order[off+j])
                    stats[m,p,mono] += 1
                    key = (mono,max(m,p)<n,p<n)
                    if key not in controls or n<=7:
                        controls.add(key)
                        case = order[off+j]
                        assert (m,p,mono,buf[cnt+j]) == literal(n,case)
                        if p<n and stats[m,p,mono]==1:
                            print('weak', n, case, 'm p mono s', m,p,mono,buf[cnt+j],flush=True)
                if perf_counter()-last>90:
                    print('checkpoint', n, off+cnt, 'of', total, 'minmax', min(max(m,p) for m,p,b in stats),flush=True)
                    last=perf_counter()
            print('done',n,'count',sum(stats.values()),'mono',sum(v for (m,p,b),v in stats.items() if b),
                  'root misses',sum(v for (m,p,b),v in stats.items() if max(m,p)<n),
                  'distribution',sorted(stats.items()), 'seconds', round(perf_counter()-t0,3), flush=True)
    finally:
        d.close()


if __name__=='__main__':
    run(*map(int,sys.argv[1:]))
