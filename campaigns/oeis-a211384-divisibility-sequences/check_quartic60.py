"""Verify quartic60.csv and count the survivors conditional on k modulo 12.
table: check all terms and CPU arithmetic. gpu: CUDA/CPU mask comparison
with an independent fixed-point reduction. check: CPU arithmetic alone.
"""
from array import array
from collections import defaultdict
from csv import DictReader
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from math import prod,gcd
from struct import unpack_from
from sys import argv,byteorder
from time import monotonic
import ctypes as c

from check_high_powers import evaluate,prime
from check_quartic import extras
from check_mixed_orders import lower_log,ceiling
from audit_quartic import lower
from quartic60 import PATH,MAX,HERE,guard
from stream_records import B,records
from wide import CACHE

N=12**4
S=10**24
ALL=(1<<625)-1
POSITIONS=[[i for i in range(8) if v>>i&1] for v in range(256)]


def cases():
    ds=list(map(int,(HERE/'high-powers.txt').read_text().split()))
    more=list(map(int,(HERE/'quartic.txt').read_text().split()))
    caps,sets=evaluate(ds,True)
    result=sorted((s,m) for s in sets for m in extras(s,caps,ds+more))
    assert len(result)==len(set(result))==174
    return result


def inputs(fam,until,table):
    guard(until)
    items=defaultdict(set)
    groups=[[] for _ in fam]
    pairs=set()
    with PATH.open() as f:
        for row in DictReader(f):
            i,d,e,q,h=map(int,row.values())
            assert 0<=i<len(fam)
            s,m=fam[i]
            assert 1<min(d,e)<=max(d,e)<=MAX and m*prod(s)**20%d==0
            assert gcd(e,m*prod(s))==1
            if q==1:
                assert h==60 and all(pow(x,60,e)==1 for x in (*s,m))
                groups[i].append((q,e))
            else:
                p=q*h+1
                assert q>5 and prime(q) and h>0 and 12%h==0 and e==2*p and prime(p)
                assert any(pow(x,h,p)!=1 for x in s)
                groups[i].append((q,p))
            items[(e-1)//B].add(e)
            items[(d-1)//B].add(d)
            pairs.add((d,e))
    assert all(g and len(set(g))==len(g) for g in groups)
    print('Tests',sum(map(len,groups)),'distinct gcds',len(pairs),flush=True)
    if table:
        refs=records('verification')
        terms={}
        for j,keys in sorted(items.items()):
            guard(until)
            raw=(CACHE/f'{j:05}.bin').read_bytes()
            assert sha256(raw).hexdigest()==refs[j]['sha256']
            for n in keys:
                a,b=unpack_from('<II',raw,4*((n-1)%B))
                assert 4*(B+1)<=a<b<=len(raw)
                terms[n]=int.from_bytes(raw[a:b],'little')
                assert terms[n]>0
            del raw
        assert all(gcd(terms[d],terms[e])>1 for d,e in pairs)
        print('Authenticated',len(terms),'terms in',len(items),'blocks',flush=True)
    return groups


def cpu(s,m,tests):
    # Split the four coordinates into two pairs. Compare positive
    # powers of the first two bases with inverse powers of the others.
    ans=[]
    for p,b,z in tests:
        data=[]
        for k,v in enumerate(s):
            f=pow(v,z if k<2 else -z,p)
            row=[1]
            for _ in range(b-1):
                row.append(row[-1]*f%p)
            data.append(row)
        first=defaultdict(int)
        start=pow(m,z,p)
        for j,y in enumerate(data[1]):
            r=start*y%p
            for i,x in enumerate(data[0]):
                first[r*x%p]|=1<<(i+b*j)
        parts=[first.get(x*y%p,0) for y in data[3] for x in data[2]]
        # Pack consecutive b^2-bit masks in a balanced tree.
        size=b*b
        while len(parts)>1:
            if len(parts)%2:
                parts.append(0)
            parts=[x|(y<<size) for x,y in zip(parts[::2],parts[1::2],strict=True)]
            size*=2
        ans.append(parts[0])
    return ans


class GPU:
    def __init__(self):
        from prime_screen import Device,idle
        assert idle()
        self.idle=idle
        g=self.g=Device()
        self.kernel=g.build((HERE/'quartic60.cu').read_text(encoding='ascii'),'quartic')
        self.a=g.alloc(2048*28)
        self.out=g.alloc(2048*(N//8))

    def run(self,s,m,tests):
        from prime_screen import S as Size
        g=self.g
        n=len(tests)
        assert 0<n<=2048
        data=array('I')
        for p,b,z in tests:
            data.extend((p,b,pow(m,z,p),*(pow(x,z,p) for x in s)))
        raw=data.tobytes()
        assert len(raw)==28*n
        g.call('cuMemcpyHtoD_v2',self.a,raw,Size(len(raw)))
        g.launch(self.kernel,(n,1,1),[self.a,self.out])
        buf=(c.c_ubyte*(n*N//8))()
        g.call('cuMemcpyDtoH_v2',buf,self.out,Size(c.sizeof(buf)))
        raw=bytes(buf)
        return [int.from_bytes(raw[i:i+N//8],'little') for i in range(0,len(raw),N//8)]


def indices(mask):
    for j,v in enumerate(mask.to_bytes(N//8,'little')):
        if v:
            for i in POSITIONS[v]:
                yield 8*j+i


def mass(s,m,group,dev,first):
    core=[(p,12,5) for q,p in group if q==1]
    extra=[(p,12,q) for q,p in group if q>1]
    tests=core+[(p,5,12) for p,b,z in core]+extra
    a=monotonic()
    if dev and dev.idle():
        masks=dev.run(s,m,tests)
        b=monotonic()
        if first:
            assert masks==cpu(s,m,tests)
            print('Pilot',len(tests),'GPU',b-a,'CPU',monotonic()-b,flush=True)
        else:
            assert masks[::43]==cpu(s,m,tests[::43])
    else:
        masks=cpu(s,m,tests)
    k=len(core)
    other=defaultdict(int)
    for (p,b,q),mask in zip(extra,masks[2*k:],strict=True):
        other[q]|=mask
    if dev:
        # Sum the complement by ORing forbidden subsets of the 625 points.
        bad=[0]*N
        for u,v in zip(masks[:k],masks[k:2*k],strict=True):
            for i in indices(u):
                bad[i]|=v
        weights=[625-x.bit_count() for x in bad]
    else:
        good=[ALL]*N
        for u,v in reversed(list(zip(masks[:k],masks[k:2*k],strict=True))):
            keep=ALL^v
            for i in indices(u):
                good[i]&=keep
        weights=[x.bit_count() for x in good]
    left=sum(weights)
    if not left:
        return 0,Fraction()
    grouped=defaultdict(list)
    for q,u in other.items():
        if u:
            grouped[u].append(q)
    if dev:
        weights=[w*S for w in weights]
        for u,qs in grouped.items():
            f=S
            for q in qs:
                f-=f//q
            for i in indices(u):
                weights[i]=ceiling(weights[i]*f,S)
        result=Fraction(sum(weights),S*60**4)
    else:
        # Exact common denominator. Each prime appears at most once.
        den=prod(q for qs in grouped.values() for q in qs)
        weights=[x*den for x in weights]
        for u,qs in reversed(list(grouped.items())):
            a=prod(q-1 for q in qs)
            b=prod(qs)
            for i in indices(u):
                weights[i]=weights[i]//b*a
        result=Fraction(sum(weights),den*60**4)
    return left,result


def main(mode,until):
    start=monotonic()
    fam=cases()
    tests=inputs(fam,until,mode=='table')
    dev=GPU() if mode=='gpu' else None
    total=base=Fraction()
    active=0
    sig=sha256()
    try:
        for j,((s,m),g) in enumerate(zip(fam,tests,strict=True)):
            guard(until)
            left,y=mass(s,m,g,dev,j==0)
            active+=bool(left)
            den=24*prod((lower if dev else lower_log)(p) for p in s)
            total+=y/den
            base+=Fraction(left,60**4)/den
            sig.update(f'{j} {left} {ceiling(y.numerator*10**12,y.denominator)}\n'.encode())
            if j%20==19:
                print('Families',j+1,'seconds',round(monotonic()-start,2),flush=True)
    finally:
        if dev:
            dev.g.close()
    print('Active',active,'core/full per billion',
          *(ceiling(x.numerator*10**9,x.denominator) for x in (base,total)),flush=True)
    print('Case digest',sig.hexdigest(),'seconds',monotonic()-start,flush=True)


if __name__=='__main__':
    assert __debug__ and byteorder=='little' and argv[1] in ('table','check','gpu')
    main(argv[1],datetime.fromisoformat(argv[2]))
