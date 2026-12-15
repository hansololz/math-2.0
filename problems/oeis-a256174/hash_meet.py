"""Independent short-run multiplier enumeration with an integer hash table.

Enumerate BOTH sides of a partition of the primes, with no pivot elimination.
Only the integral outer window is searched on the GPU. Recompute every
survivor from exponents and positive integers. See bounded.md.
"""
from array import array
import ctypes as C
from functools import lru_cache
from hashlib import sha256
import json
from math import prod,isqrt
import os
from pathlib import Path
from time import monotonic,sleep
import audit_sieve
from band_cuda import Device,U,Q

S=1<<54
MAXLEFT=8000000
MAXRIGHT=160000000
MAXROWS=1024
CAP=500000
DIM=12
STRIDE=16+2*DIM

SOURCE=r"""
typedef unsigned U;
typedef unsigned long long L;
typedef long long I;
const int stride=40;
const L scale=1ULL<<54;
__device__ I point(const I *row,U code,U beg,U end) {
    I z=0;
    for(U j=beg;j<end;++j) {
        U w=(U)row[16+2*j];
        I v=(I)(code%w)-(I)(w/2);
        z+=v*row[17+2*j];
        code/=w;
    }
    return z;
}
extern "C" __global__ void put(const I *data,const U *tiles,I *values,U *heads,U *next) {
    U pos=tiles[2*blockIdx.x];
    const I *a=data+stride*pos;
    U id=tiles[2*blockIdx.x+1]+threadIdx.x;
    if(id>=a[2]) return;
    I v=point(a,id,0,(U)a[0]);
    U key=(U)(((L)v>>a[6])&a[5]);
    U slot=(U)a[3]+id;
    values[slot]=v;
    next[slot]=atomicExch(heads+(U)a[4]+key,slot+1);
}
extern "C" __global__ void query(const I *data,const U *tiles,const I *values,
                                 const U *heads,const U *next,U *out) {
    U pos=tiles[2*blockIdx.x];
    const I *a=data+stride*pos;
    U id=tiles[2*blockIdx.x+1]+threadIdx.x;
    if(id>=a[7]) return;
    I x=-point(a,id,(U)a[0],(U)a[1]);
    I last=x+a[8];
    U i=(U)(((L)x>>a[6])&a[5]);
    U j=(U)(((L)last>>a[6])&a[5]);
    for(U pass=0;pass<(i==j?1U:2U);++pass) {
        U slot=heads[a[4]+(pass?j:i)];
        while(slot!=0) {
            --slot;
            I v=values[slot];
            if(v>x && v<=last) {
                L low=((L)(v-x)*(L)a[9]) & (scale-1);
                if(low<=(L)a[10] || low>=(L)a[11]) {
                    L k=atomicAdd((L*)out,1ULL);
                    if(k<500000) {
                        out[2+3*k]=pos;
                        out[3+3*k]=slot-(U)a[3];
                        out[4+3*k]=id;
                    }
                }
            }
            slot=next[slot];
        }
    }
}
"""


@lru_cache(None)
def logweight(p):
    y=audit_sieve.log_int(p)
    return S*y//audit_sieve.S


class Region:
    def __init__(self,b,k,fs):
        self.b=b
        self.n=n=b*(b+1)
        self.k=k
        self.fs=fs
        self.lhs=[]
        self.rhs=[]
        self.charges=0
        self.l=self.r=1
        self.copies={}
        self.skip=False
        for p,e in fs.items():
            q=p**e
            if q>=b:
                self.skip=True
                return
            self.copies[p]=1+int(2*p*q>3*b+1)
            self.charges+=(q-1)*self.copies[p]
        if self.charges+4>2*(b-1):
            self.skip=True
            return
        factors=[(p,(k-self.copies[p])*e) for p,e in fs.items()]
        factors.sort(key=lambda x:(-x[1], x[0]))
        for p,w in factors:
            if self.r<self.l:
                self.r*=2*w+1
                self.rhs.append((p,w))
            else:
                self.l*=2*w+1
                self.lhs.append((p,w))
        if self.r<self.l:
            self.r,self.l=self.l,self.r
            self.rhs,self.lhs=self.lhs,self.rhs
        self.factors=self.lhs+self.rhs
        self.weight=[logweight(p) for p,w in self.factors]
        self.err=sum(2*w for p,w in self.factors)
        assert sum(w*logweight(p) for p,w in self.factors)+S<1<<63
        self.window=S//b+self.err+1
        self.shift=self.window.bit_length()
        self.slack=self.err*n
        assert 2*self.slack<S//2 and self.l<=MAXLEFT and self.r<=MAXRIGHT
        self.buckets=1<<(self.l-1).bit_length()
        self.limit=S-self.slack-S//(24*b)-1
        assert len(self.factors)<=DIM and self.buckets<=2*self.l

    def row(self,start,base):
        data=[len(self.lhs),len(self.factors),self.l,start,base,self.buckets-1,
              self.shift,self.r,self.window,self.n,self.slack,self.limit,0,0,0,0]
        for p,w in self.factors:
            data.extend([2*w+1,logweight(p)])
        return data+[0]*(STRIDE-len(data))

    def decode(self,l,r):
        es={}
        for arr,i in ((self.lhs,l),(self.rhs,r)):
            for p,w in arr:
                i,x=divmod(i,2*w+1)
                es[p]=x-w
            assert i==0
        return es

    def verify(self,l,r):
        es=self.decode(l,r)
        t=sum(logweight(p)*z for p,z in es.items())
        assert 1<=t<=self.window
        rem=self.n*t%S
        assert rem<=self.slack or rem>=self.limit
        u=prod(p**z for p,z in es.items() if z>0)
        v=prod(p**-z for p,z in es.items() if z<0)
        if u<=v: return
        num=(self.n*(u-v))**2
        den=u*v
        s=isqrt(num//den)
        if not max(p**e for p,e in self.fs.items())<=s<self.b: return
        if not 0<12*(num-den*s*s)<den: return
        lo=max([4]+[self.copies[p]+(abs(es[p])+e-1)//e for p,e in self.fs.items()])
        hi=min(self.k,2*s-self.charges,2*self.b+2-2*s)
        if lo>hi: return
        return [self.b,s,lo,hi,[[p,es[p]] for p in sorted(es)]]


class Search:
    def __init__(self,dev):
        self.dev=dev
        self.put=dev.build(SOURCE,'put')
        self.query=dev.build(SOURCE,'query')
        self.data=dev.alloc(8*MAXROWS*STRIDE)
        self.tiles=dev.alloc(8*(MAXRIGHT//256+MAXROWS))
        self.values=dev.alloc(8*MAXLEFT)
        self.heads=dev.alloc(8*MAXLEFT)
        self.next=dev.alloc(4*MAXLEFT)
        self.out=dev.alloc(4*(2+3*CAP))
        self.found=0

    def copy(self,ptr,values):
        raw=values.tobytes()
        self.dev.call('cuMemcpyHtoD_v2',ptr,raw,C.c_size_t(len(raw)))

    def batch(self,regions,control=False):
        if not regions: return []
        assert len(regions)<=MAXROWS
        rows=array('q')
        writes=array('I')
        reads=array('I')
        assert rows.itemsize==8 and writes.itemsize==4
        start=base=0
        for pos,o in enumerate(regions):
            rows.extend(o.row(start,base))
            start+=o.l
            base+=o.buckets
            for q,len0 in ((writes,o.l),(reads,o.r)):
                for id0 in range(0,len0,256):
                    q.extend((pos,id0))
        assert start<=MAXLEFT and base<=2*MAXLEFT
        assert len(reads)//2<=MAXRIGHT//256+MAXROWS and len(writes)<=len(reads)
        self.copy(self.data,rows)
        self.dev.call('cuMemsetD32_v2',self.heads,0,C.c_size_t(base))
        self.dev.call('cuMemsetD32_v2',self.out,0,C.c_size_t(2))
        self.copy(self.tiles,writes)
        args=[self.data,self.tiles,self.values,self.heads,self.next]
        self.dev.launch(self.put,(len(writes)//2,1,1),args)
        self.copy(self.tiles,reads)
        self.dev.launch(self.query,(len(reads)//2,1,1),args+[self.out])
        count=Q()
        self.dev.call('cuMemcpyDtoH_v2',C.byref(count),self.out,C.c_size_t(8))
        m=count.value
        assert m<=CAP
        a=(U*(3*m))()
        if m:
            self.dev.call('cuMemcpyDtoH_v2',a,Q(self.out.value+8),C.c_size_t(12*m))
        raw=sorted(zip(a[::3],a[1::3],a[2::3]))
        assert len(raw)==len(set(raw))
        if control:
            assert raw==brute(regions)
        self.found+=m
        return sorted(y for i,l,r in raw if (y:=regions[i].verify(l,r)))


def brute(regions):
    out=[]
    for i,o in enumerate(regions):
        assert o.l*o.r<=1000000
        def vals(fs):
            a=[0]
            for p,w in fs:
                a=[t+x*logweight(p) for x in range(-w,w+1) for t in a]
            return a
        a=vals(o.lhs)
        b=vals(o.rhs)
        for l,x in enumerate(a):
            for r,y in enumerate(b):
                t=x+y
                if not 0<t<=o.window: continue
                v=t*o.n%S
                if v<=o.slack or v>=o.limit: out.append((i,l,r))
    return out


def factors(b):
    f=audit_sieve.factors(b)
    f.update(audit_sieve.factors(b+1))
    assert prod(p**e for p,e in f.items())==b*(b+1)
    return f


def main():
    assert __debug__
    k=int(os.getenv('BF_K','10'))
    lo=int(os.getenv('BF_FROM','2'))
    hi=int(os.environ['BF_HASH_MEET'])
    assert 4<=k<=16 and 2<=lo<=hi<=1000000
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','240'))
    save=os.getenv('BF_SAVE')=='1'
    path=Path(__file__).with_name(f'hash-{k}-{lo}-{hi}.jsonl')
    if save and path.exists(): raise FileExistsError(str(path))
    dev=Device()
    try:
        search=Search(dev)
        controls=[Region(b,4,factors(b)) for b in (14,20,35,44,65,90,104,119,230)]
        controls=[o for o in controls if not o.skip]
        # Include nonempty test windows in the naive CPU comparison.
        for o in controls:
            o.window=S//3
            o.shift=o.window.bit_length()
            o.slack=S//180
            o.limit=S-o.slack
        search.batch(controls,True)
        assert search.found>0
        print('Raw controls',search.found,flush=True)
        control=search.batch([Region(230,8,factors(230))])
        assert [230,201,8,8,[[2,-2],[3,-6],[5,-5],[7,-2],[11,7],[23,1]]] in control
        print('Recovered B=230 control',len(control),flush=True)
        search.found=0
        ns=nl=nr=nh=nc=0
        pending=[]
        left=right=0
        for b in range(lo,hi+2):
            if monotonic()>stop: raise TimeoutError(('incomplete',b))
            o=Region(b,k,factors(b)) if b<=hi else None
            if (b>hi or b%5000==0 or len(pending)==MAXROWS or
                (not o.skip and (left+o.l>MAXLEFT or right+o.r>MAXRIGHT))):
                t=monotonic()
                hits=search.batch(pending)
                if hits and save:
                    with path.open('a',encoding='ascii') as f:
                        for row in hits: f.write(json.dumps(row,separators=(',',':'))+'\n')
                if hits and nh<6: print('Examples',hits[:3],flush=True)
                nh+=len(hits)
                pending=[]
                left=right=0
                if b>hi or b%5000==0:
                    print('Through',b-1,nc,ns,nl,nr,search.found,nh,round(monotonic()-start,2),flush=True)
                if b<=hi: sleep(.12*(monotonic()-t))
            if o is not None and not o.skip:
                pending.append(o)
                left+=o.l
                right+=o.r
                nc+=1
                ns+=o.l*o.r
                nl+=o.l
                nr+=o.r
        if save and not path.exists(): path.touch(exist_ok=False)
        print('Completed hash',lo,hi,k,ns,nh,round(monotonic()-start,2),
              sha256(path.read_bytes()).hexdigest() if save else '',flush=True)
    finally:
        dev.close()
