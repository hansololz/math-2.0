"""Recheck each new progression and its effect on the upper fraction.
The two earlier counts use independent grouping and directed rounding.
"""
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import gcd,lcm
from sys import argv
import json

from factor14243 import B, D, F, HERE, ROWS, check_memory, GIB, records, CACHE
from million_orders import inputs, bound, count, billion, MOD, S, lower_log
from stream_records import WORK

def split(n):
    ps=[]
    j=2
    while j*j<=n:
        if not n%j:
            ps.append(j)
            while not n%j:
                n//=j
        j+=1
    if n>1:
        ps.append(n)
    return ps


def period(e):
    t=e
    for p in split(e):
        t=t//p*(p-1)
    assert pow(101,t,e)==1
    for p in split(t):
        while t%p==0 and pow(101,t//p,e)==1:
            t//=p
    assert t>0 and pow(101,t,e)==1 and all(pow(101,t//p,e)!=1 for p in split(t))
    return t


def old_groups():
    g,_=inputs()
    for name in ('million-orders','longer-orders','shared-orders'):
        for row in records(name):
            m,p,d,e,r,t=map(int,row.values())
            g[m,p].add((r,t))
    assert sum(map(len,g.values()))==169826
    return g


def guard():
    check_memory(2*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def certificates(mode,groups):
    dest=HERE/'witnesses14243.csv'
    if mode=='write':
        src=WORK/'factor14243-500-5000000.jsonl'
        assert src.read_bytes().endswith(b'\n')
        rows=[json.loads(line) for line in src.read_text().splitlines()]
        data='m,k,e,r,t\n'
        for m,k,e in rows:
            t=period(e)
            data+=f'{m},{k},{e},{k%t},{t}\n'
        if not dest.exists():
            with dest.open('x',encoding='ascii',newline='') as f:
                f.write(data)
        assert dest.read_text()==data
    a=int(json.loads((HERE/'adjacent-3017.json').read_text())['terms'][str(D)],16)
    assert D==3017751629 and a>0 and a%F==0
    by_block=defaultdict(set)
    classes=defaultdict(set)
    for row in records('witnesses14243'):
        m,k,e,r,t=map(int,row.values())
        assert m in ROWS and 100<k<=5000000 and 1<e<=500*B
        assert 4<=r<t and k%t==r and m%29==0 and D==29*101**4
        assert pow(101,t,e)==1 and m*pow(101,r,e)%e==1
        assert m*pow(101,k,e)%e==1
        assert all(k%h!=s for s,h in groups[m,101])
        assert (r,t) not in classes[m]
        classes[m].add((r,t))
        by_block[(e-1)//B].add(e)
    refs=records('verification')
    for i,es in sorted(by_block.items()):
        guard()
        data=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest()==refs[i]['sha256']
        def read(j):
            return int.from_bytes(data[4*j:4*j+4],'little')
        for e in es:
            j=e-1-i*B
            u,v=read(j),read(j+1)
            assert 4*(B+1)<=u<v<=len(data)
            z=int.from_bytes(data[u:v],'little')
            assert z>0 and z%F==0 and gcd(a,z)%F==0
        del data
    print('Verified',len(by_block),'blocks and',sum(map(len,by_block.values())),
          'different predecessors, classes',[(m,len(c)) for m,c in classes.items()],flush=True)
    return classes


def restrict(pairs,r,t):
    # The residue b modulo h cuts out a single class on r+t*j
    # if and only if gcd(t,h) divides b-r.
    sub=set()
    for b,h in pairs:
        g=gcd(t,h)
        if (b-r)%g:
            continue
        q=h//g
        z=((b-r)//g*pow(t//g,-1,q))%q
        assert (r+t*z)%h==b and t*q==lcm(t,h)
        sub.add((z,q))
    return sub


def measure(pairs):
    guard()
    lo,hi=count(pairs,MOD)
    upper=Fraction(bound(pairs,MOD),S)
    assert 0<=lo<=hi and lo<=upper and upper-lo<Fraction(1,10**14)
    return lo,upper


def estimate(groups,classes):
    total=Fraction()
    for (m,p),pairs in sorted(groups.items()):
        old,upper=measure(pairs)
        if m in ROWS:
            assert p==101
            new=sorted(classes[m])
            saving=Fraction()
            for r,t in new:
                sub=restrict(pairs,r,t)
                lo,hi=measure(sub)
                assert lo>0
                saving+=lo/t
                print(m,r,t,'lower saving per trillion',10**12*lo//t,flush=True)
            # Subtract all pair intersections, even if previously covered.
            cost=sum((Fraction(1,lcm(t,h)) for (r,t),(b,h) in combinations(new,2)
                      if (r-b)%gcd(t,h)==0),Fraction())
            assert upper>saving>cost
            print('Row',m,'old',billion(upper),'saving floor per trillion',10**12*saving//1,
                  'cost ceiling per trillion',-(-10**12*cost//1),'new',billion(upper-saving+cost),flush=True)
            upper=upper-saving+cost
        total+=upper/lower_log(p)
    print('Total',billion(total),'combined',billion(total)+227911722,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('write','check','measure')
    until=datetime.fromisoformat(argv[2])
    guard()
    groups=old_groups()
    classes=certificates(argv[1],groups)
    if argv[1]=='measure':
        estimate(groups,classes)
