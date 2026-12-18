"""Check each new congruence, then count with normalized local coordinates.

Use table to read all new term witnesses, including the largest operands.
Use check for the arithmetic alone given the term divisibilities.
"""
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd,prod
from struct import unpack_from
from sys import argv
from time import monotonic

from sympy import isprime
from check_mixed_orders import ceiling,lower_log
from orbit101 import MOD,B,CACHE,DS,guard,lookup,records

S=10**30


def points():
    parts=[]
    for p,k in [(2,3),(3,2),(5,1),(7,1)]:
        n=p**k
        w=MOD//n
        c=w*pow(w,-1,n)
        opts=[(0,0,1)]
        for j in range(k):
            d=p**j
            m=n//d
            size=m-m//p
            for b in range(m):
                opts.append((d*c,b*d*c,size))
                if b%p==0:
                    opts.append((b*d*c,d*c,size))
        assert sum(u[2] for u in opts)==n*n
        parts.append(opts)
    es=[int(r['e']) for r in records('pairs101') if int(r['q'])==1]
    assert 3 in es and 4 in es and all(pow(b,MOD,e)==1 for e in es for b in [59,101])
    pts=[]
    for row in product(*parts):
        x,y,z=zip(*row)
        a,b=sum(x)%MOD,sum(y)%MOD
        if all(pow(59,a,e)*pow(101,b,e)%e!=1 for e in es):
            assert a%2 and not b%2
            pts.append((a,b,prod(z)))
    assert len(pts)==1949 and sum(w for _,_,w in pts)==931392
    return pts


def collect(until,table):
    terms=lookup(DS)
    assert all((59*101)**4%d==0 and terms[d]>0 for d in DS)
    groups=defaultdict(list)
    pending=defaultdict(set)
    seen=set()
    for name in ('pairs101','orbit101','more101','safe101','large-orbits'):
        guard(until)
        for row in records(name):
            q=int(row['q'])
            if q<2:
                continue
            h=int(row.get('h',2))
            p=h*q+1
            assert q>7 and MOD%h==0 and h%2==0 and (q,h) not in seen
            assert isprime(q) and isprime(p) and p not in (59,101)
            seen.add((q,h))
            e,z=int(row['e']),int(row['z'])
            assert e in (p,2*p) and 1<z
            if name!='pairs101':
                default=DS[0] if name=='safe101' else DS[1]
                d=int(row.get('d',default))
                assert terms[d]%z==0
            else:
                d=int(row['d'])
                assert (59*101)**4%d==0 and 1<d<=500*B
                pending[(d-1)//B].add((d,z))
            assert 1<e<=500*B
            pending[(e-1)//B].add((e,z))
            groups[q].append(h)
    if table:
        archive=records('verification')
        for i,items in sorted(pending.items()):
            guard(until)
            raw=(CACHE/f'{i:05}.bin').read_bytes()
            assert sha256(raw).hexdigest()==archive[i]['sha256']
            for e,z in items:
                a,b=unpack_from('<II',raw,4*((e-1)%B))
                assert 4*(B+1)<=a<b<=len(raw)
                assert int.from_bytes(raw[a:b],'little')%z==0
            del raw
        print('Checked',sum(map(len,pending.values())),'divisibilities',len(pending),'blocks',flush=True)
    return groups


def count(until,groups):
    pts=points()
    # A bit per representative. Test first and second powers separately.
    bits=defaultdict(dict)
    def active(q,h):
        p=q*h+1
        if h not in bits:
            rows=defaultdict(int)
            for i,(a,b,_) in enumerate(pts):
                rows[a%h,b%h]|=1<<i
            bits[h]=rows
        x,y=pow(59,q,p),pow(101,-q,p)
        assert pow(x,h,p)==pow(y,h,p)==1
        l=r=1
        xs=[]
        ys=[]
        for _ in range(h):
            xs.append(l)
            ys.append(r)
            l=l*x%p
            r=r*y%p
        mask=0
        for (a,b),v in bits[h].items():
            if xs[a]==ys[b]:
                mask|=v
        return mask
    weights=[z for a,b,z in pts]
    den=MOD**2
    grouped=defaultdict(list)
    for j,(q,hs) in enumerate(sorted(groups.items(),reverse=True)):
        if j%500==0:
            guard(until)
        if q>5000:
            mask=0
            for h in hs:
                mask|=active(q,h)
            if mask:
                grouped[mask].append(q)
            continue
        lines=defaultdict(set)
        for h in hs:
            p=q*h+1
            x=pow(59,-h,p)
            y=pow(101,h,p)
            if x==1:
                direction=-1 if y==1 else q
            else:
                z=1
                for direction in range(q):
                    if z==y:
                        break
                    z=z*x%p
                assert z==y
            mask=active(q,h)
            while mask:
                k=mask.bit_length()-1
                lines[k].add(direction)
                mask^=1<<k
        den*=q*q
        for k in range(len(weights)):
            d=lines.get(k)
            left=q*q if not d else 0 if -1 in d else q*q-1-len(d)*(q-1)
            assert 0<=left<=q*q
            weights[k]*=left
    mass0=Fraction(sum(weights),den)
    print('Small-prime mass',ceiling(mass0.numerator*10**9,mass0.denominator),
          'active large primes',sum(map(len,grouped.values())),flush=True)
    lo=[S]*len(weights)
    hi=lo.copy()
    for j,(mask,qs) in enumerate(grouped.items()):
        if j%500==0:
            guard(until)
        # Bound the product from both sides within this class of primes.
        a=b=S
        for q in qs:
            a=a*(q-1)//q
            b=b-b//q
        while mask:
            k=mask.bit_length()-1
            lo[k]=lo[k]*a//S
            hi[k]=ceiling(hi[k]*b,S)
            mask^=1<<k
    def summary(v):
        f=Fraction(sum(w*t for w,t in zip(weights,v,strict=True)),den*S)
        c=f/(2*lower_log(59)*lower_log(101))
        return [ceiling(x.numerator*10**9,x.denominator) for x in (f,c)]
    assert summary(lo)==summary(hi)
    print('Mass and coefficient per billion',summary(hi),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','table')
    start=monotonic()
    until=datetime.fromisoformat(argv[2])
    count(until,collect(until,argv[1]=='table'))
    print('Seconds',monotonic()-start)
