"""Select further active congruences with h dividing 2520 and q > 5000.
Search uses approximate candidate masks only as a filter. Check with
check_orbits.py and the authenticated term blocks before using the bound.
"""
from array import array
from collections import defaultdict
from datetime import datetime
from sys import argv,byteorder
from time import monotonic
import ctypes as c

from masks import masks,SMALL
from orbit101 import DS,MOD,core,lookup,HERE,records,guard
from prime_screen import Device,S,U,idle
from safe101 import sieve

TOP=50000000
MAX=4096
EXTRA=HERE/'large-orbits.csv'


def prior():
    for name in ('more101','safe101'):
        for r in records(name):
            yield int(r['q']),int(r.get('h','2')),int(r['e'])


def discover(until):
    guard(until)
    known={(q,h) for q,h,e in prior()}
    terms=lookup(DS)
    flags=masks(500)
    hits={}
    for bit,z in enumerate(SMALL):
        for d in DS:
            if terms[d]%z==0:
                hits[1<<bit]=(d,z)
                break
    mask=sum(hits)
    ps=sieve(TOP)
    for h in range(2,MOD+1,2):
        if MOD%h:
            continue
        guard(until)
        for q in range(5001,(TOP-1)//h+1,2):
            p=q*h+1
            if not ps[p] or not ps[q] or (q,h) in known:
                continue
            if pow(59,(p-1)//2,p)!=1:
                continue
            for e in (p,2*p):
                if e>TOP:
                    continue
                row=mask&flags[e]
                if row:
                    d,z=hits[row&-row]
                    yield q,h,e,d,z
                    break


def cpu(pts,rows):
    out=[]
    for q,h,*_ in rows:
        p=q*h+1
        x=pow(59,q,p)
        y=pow(101,-q,p)
        a=b=1
        l=[]
        r=[]
        for i in range(h):
            l.append(a)
            r.append(b)
            a=a*x%p
            b=b*y%p
        assert a==b==1
        mask=0
        for i,(u,v,_) in enumerate(pts):
            if l[u%h]==r[v%h]:
                mask|=1<<i
        out.append(mask)
    return out


class Test:
    def __init__(self,pts):
        self.pts=pts
        assert len(pts)<=2048 and idle()
        g=self.g=Device()
        self.kernel=g.build((HERE/'orbit101.cu').read_text(encoding='ascii'),'orbit101')
        raw=array('I',(k for a,b,_ in pts for k in (a,b))).tobytes()
        self.xy=g.alloc(len(raw))
        self.input=g.alloc(MAX*12)
        self.out=g.alloc(MAX*256)
        g.call('cuMemcpyHtoD_v2',self.xy,raw,S(len(raw)))

    def run(self,rows):
        assert 0<len(rows)<=MAX and all(3<=q*h+1<=TOP for q,h,*_ in rows)
        g=self.g
        data=array('I')
        for q,h,*_ in rows:
            p=q*h+1
            data.extend((p,pow(59,q,p),pow(101,q,p)))
        g.call('cuMemcpyHtoD_v2',self.input,data.tobytes(),S(len(data)*4))
        g.launch(self.kernel,(len(rows),1,1),[self.xy,U(len(self.pts)),self.input,self.out])
        buf=(c.c_ubyte*(256*len(rows)))()
        g.call('cuMemcpyDtoH_v2',buf,self.out,S(c.sizeof(buf)))
        raw=bytes(buf)
        ans=[int.from_bytes(raw[i:i+256],'little') for i in range(0,len(raw),256)]
        assert all(m.bit_length()<=len(self.pts) for m in ans)
        return ans


def main(until):
    t=monotonic()
    pts=core()
    rows=list(prior())
    k=len(rows)
    rows+=sorted(discover(until),key=lambda x:(x[1],x[0]))
    print('Prior',k,'additional candidates',len(rows)-k,'seconds',monotonic()-t,flush=True)
    guard(until)
    test=Test(pts)
    chosen=[]
    active=defaultdict(int)
    try:
        control=rows[::max(1,len(rows)//1024)]
        t1=monotonic()
        ref=cpu(pts,control)
        t2=monotonic()
        assert ref==test.run(control)
        t3=monotonic()
        print('Pilot',len(control),'CPU',t2-t1,'GPU with transfers',t3-t2,flush=True)
        for i in range(0,len(rows),MAX):
            guard(until)
            batch=rows[i:i+MAX]
            if t3-t2<t2-t1 and idle():
                flags=test.run(batch)
                assert flags[::251]==cpu(pts,batch[::251])
            else:
                flags=cpu(pts,batch)
            for j,(r,f) in enumerate(zip(batch,flags,strict=True),i):
                q=r[0]
                if j>=k and f&~active[q]:
                    chosen.append(r)
                active[q]|=f
    finally:
        test.g.close()
    text='q,h,e,d,z\n'+''.join(','.join(map(str,r))+'\n' for r in chosen)
    if not EXTRA.exists():
        with EXTRA.open('x',encoding='ascii',newline='') as f:
            f.write(text)
    assert EXTRA.read_text()==text
    print('New',len(chosen),'active primes',sum(bool(m) for m in active.values()),
          'distinct masks',len(set(active.values())),'wall',monotonic()-t)


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    main(datetime.fromisoformat(argv[1]))
