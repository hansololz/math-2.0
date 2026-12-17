"""Check the reduction for odd composite indices containing 101.

The supporting 97-smooth witnesses and earlier pair support checks are
separate inputs. Verify all new small terms in table mode. Use
extra101.py for authenticated reconstructions of the larger ones.
"""
from collections import defaultdict
from hashlib import sha256
from math import isqrt
from struct import unpack_from
from sys import argv
import json

from memory_guard import check_memory,GIB
from stream_records import HERE,records,B
from wide import CACHE

CAP={29:5,37:4,59:4,73:4,101:4}
FIXED={4989502919,5832799187}
CASES={(3,101):7,(11,101):11,(23,101):11,(43,101):11,(59,101):6,
       (407,101):4,(667,101):5,(1067,101):8,(1587,101):5,
       (24679,101):11,(103499,101):6,(149683,101):5,(205379,101):11,
       (10201,59):11}
TOP=1130000000
LARGE=HERE/'extra101.json'


def triples():
    tests=[tuple(int(r[k]) for k in ('d','e','z')) for r in records('tails101')]
    assert len(set(tests))==len(tests)==136
    for d,e,z in tests:
        assert 1<d<=200000000 and 1<e<=200000000 and z>1
        if e==2:
            assert z==3
    return tests


def extra_indices():
    xs={v for d,e,z in triples() for v in (d,e) if v>500*B}
    for m,p in CASES:
        for a in range(1,isqrt(m)+1):
            if m%a:
                continue
            for d in (a,m//a):
                while d<=TOP:
                    if d>200000000 and d!=59**5:
                        xs.add(d)
                    d*=p
    return xs


def table(terms):
    byblock=defaultdict(set)
    for d,e,z in triples():
        for n in (d,e):
            if n<=500*B:
                byblock[(n-1)//B].add(n)
    archive=records('verification')
    for i,ns in sorted(byblock.items()):
        check_memory(GIB)
        data=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest()==archive[i]['sha256']
        for n in ns:
            a,b=unpack_from('<II',data,4*((n-1)%B))
            assert 4*(B+1)<=a<b<=len(data)
            terms[n]=int.from_bytes(data[a:b],'little')
        del data
    print('Table values',sum(map(len,byblock.values())),len(byblock),'blocks')


def logic():
    tests=triples()
    forbidden={int(r['divisor']) for r in records('smooth97') if int(r['predecessor_divisor'])==2}
    forbidden.update(int(r['d']) for r in records('pairs101') if r['q']=='0')
    forbidden.add(59*73**4)
    forbidden.update(d for d,e,z in tests if e==2)
    reps={1}
    for p in range(3,102,2):
        if any(p%j==0 for j in range(2,isqrt(p)+1)):
            continue
        top=CAP.get(p)
        if not top:
            top=next(k for k in range(1,20) if p**k in forbidden)-1
        reps={n*p**j for n in reps for j in range(int(p==101),top+1)
              if all((n*p**j)%d for d in forbidden)}
    assert len(reps)==255
    def excluded(u,v,step=0):
        return any(u%d==0 and (v-1)%e==0 and step%e==0 for d,e,z in tests)
    fixed=set()
    families=set()
    pairs=[]
    parity=initial=singles=0
    for n in reps:
        high=[p for p,k in CAP.items() if n%p**k==0]
        if len(high)>1:
            pairs.append(n)
        elif not high:
            if n>1074000000:
                if excluded(n,n):
                    singles+=1
                else:
                    fixed.add(n)
        else:
            p,=high
            m=n//p**CAP[p]
            if (m,p) in CASES:
                for k in range(CAP[p],CASES[m,p]):
                    x=m*p**k
                    assert x<=1074000000 or excluded(x,x)
                    initial+=1
                families.add((m,p))
            else:
                assert all(excluded(n,n*p**r,p*p-1) for r in (0,1))
                parity+=1
    assert fixed==FIXED and families==CASES.keys() and pairs==[(59*101)**4]
    print('Representatives',len(reps),'parity',parity,'fixed above cutoff excluded',singles,
          'initial exponents',initial,'remaining',len(fixed),len(families),len(pairs))
    for n in fixed:
        p=(n-1)//2
        assert 2*p+1==n and p>2_400_000_000 and all(p%d for d in range(2,isqrt(p)+1))


def reduce(terms):
    removed={}
    keep=[]
    for (m,p),k in CASES.items():
        d=next((d for d,x in terms.items() if x%3==0 and m*p**k%d==0),None)
        if d:
            removed[m,p]=d
        else:
            keep.append((m,p,k))
    print('Excluded by 3',removed)
    print('Remaining',keep)
    big=next((d for d,x in terms.items() if x%3==0 and (59*101)**4%d==0),None)
    print('Two-exponent exclusion by',big)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('logic','table','check')
    logic()
    if argv[1]!='logic':
        terms={int(k):int(x,16) for k,x in json.loads(LARGE.read_text()).items()}
        assert terms.keys()==extra_indices()
        if argv[1]=='table':
            table(terms)
        for d,e,z in triples():
            for u in (d,e):
                if u in terms:
                    assert terms[u]%z==0
                else:
                    assert argv[1]=='check' and u<=500*B
        for name,n in (('pair101-records',59**3*101**2),('continuation-101',59**4*101)):
            f=HERE/(name+'.json')
            if f.exists():
                terms[n]=int(json.loads(f.read_text())['terms'][str(n)],16)
        reduce(terms)
