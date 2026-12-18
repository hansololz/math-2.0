"""Search and verify more progressions for all thirteen 101-smooth tails.

Search uses precomputed blocks, verification recomputes the first million
terms by updating the LCM at every multiple. Only positive hits are used.
"""
from collections import defaultdict
from csv import DictReader
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic
import json

from check_front import FILE,OUT,HERE,MOD,S,billion,witnesses,count,bound,lower_log
from check_tails101 import CASES
from front_terms import earlier
from memory_guard import check_memory,GIB
from mixed_orders import order,logs,smallest_factors
from outer_orders import PATH,D
from stream_records import records,B
from wide import CACHE,value
from wide_records import prefix

LIMIT=10*B
NEW=HERE/'million-orders.csv'


def inputs():
    # The previous witness files have separate checkers.
    groups=witnesses(OUT)
    with FILE.open() as f:
        for row in DictReader(f):
            if int(row['use']):
                m,p,k,t=(int(row[a]) for a in ('m','p','k','t'))
                groups[m,p].add((k%t,t))
    with PATH.open() as f:
        for row in DictReader(f):
            groups[149683,101].add((int(row['r']),int(row['t'])))
    assert len(groups)==13 and sum(map(len,groups.values()))==15157+29+49
    terms=earlier()
    terms[D]=int(json.loads((HERE/'outer-records.json').read_text())['terms'][str(D)],16)
    data=json.loads((HERE/'front-limit.json').read_text())
    terms.update({int(i):int(v,16) for i,v in data['small'].items()})
    return groups,terms


def search(until):
    check_memory(3*GIB)
    t0=monotonic()
    groups,terms=inputs()
    a=prefix(B)
    terms.update(enumerate(a))
    pool=defaultdict(dict)
    for m,p in groups:
        n=m*p**CASES[m,p]
        ds=[]
        for d in sorted((v for v in terms if v>1 and n%v==0),reverse=True):
            if all(u%d for u in ds):
                ds.append(d)
        pool[p][m]=ds
    spf=smallest_factors(LIMIT)
    seen=defaultdict(dict)
    for i,row in enumerate(records('verification')[:10]):
        check_memory(3*GIB)
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==row['sha256']
        for e in range(max(2,i*B+1),(i+1)*B+1):
            if e%2000==0 and datetime.now(timezone.utc)>=until:
                raise TimeoutError(e)
            x=value(buf,e)
            for p,ms in pool.items():
                if e%p==0:
                    continue
                t=order(p,e,spf)
                q=t//gcd(t,MOD)
                if spf[q]:
                    if q>251:
                        continue
                    f=spf[q]
                    while q%f==0:
                        q//=f
                    if q!=1:
                        continue
                possible=[m for m in ms if pow(m,t,e)==1]
                if not possible:
                    continue
                for m,r in logs(p,e,t,possible):
                    if (r,t) in groups[m,p] or (r,t) in seen[m,p]:
                        continue
                    for d in ms[m]:
                        if gcd(x,terms[d])>1:
                            seen[m,p][r,t]=(d,e)
                            break
        print('Through',(i+1)*B,sum(map(len,seen.values())),round(monotonic()-t0,2),flush=True)
        del buf
    data=['m,p,d,e,r,t\n']
    for (m,p),tests in sorted(seen.items()):
        pairs=groups[m,p]
        for r,t in sorted(tests,key=lambda v:(v[1],v[0])):
            if any((r%h,h) in pairs for j in range(1,isqrt(t)+1) if t%j==0 for h in (j,t//j)):
                continue
            d,e=tests[r,t]
            pairs.add((r,t))
            data.append(f'{m},{p},{d},{e},{r},{t}\n')
    if not NEW.exists():
        with NEW.open('x',encoding='ascii',newline='') as f:
            f.writelines(data)
    assert NEW.read_text()==''.join(data)
    print('Added',len(data)-1,flush=True)


def check(until):
    check_memory(4*GIB)
    groups,terms=inputs()
    a=prefix(LIMIT)
    with NEW.open() as f:
        for row in DictReader(f):
            m,p,d,e,r,t=map(int,row.values())
            assert (m,p) in groups and 1<e<=LIMIT and d>1
            assert m*p**CASES[m,p]%d==0 and 0<=r<t<=LIMIT
            assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
            z=a[d] if d<=LIMIT else terms[d]
            assert z>0 and gcd(z,a[e])>1
            assert (r,t) not in groups[m,p]
            groups[m,p].add((r,t))
    extra=sum(map(len,groups.values()))-15235
    assert extra==80163
    print('Verified extra',extra,flush=True)
    # Witnesses omitted in the density calculation also count for
    # individual k. Their periods exceed 100 (check_front.py).
    with FILE.open() as f:
        gone={(int(r['m']),int(r['p']),int(r['k'])) for r in DictReader(f)}
    left={(m,p,k) for (m,p),pairs in groups.items() for k in range(CASES[m,p],101)
          if (m,p,k) not in gone and all(k%t!=r for r,t in pairs)}
    assert len(left)==108 and {(23,101,54),(1067,101,70)}<=left
    left-={(23,101,54),(1067,101,70)}
    assert len(left)==106
    del a
    total=Fraction()
    for (m,p),pairs in sorted(groups.items()):
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError(m,p)
        check_memory(3*GIB)
        hi=Fraction(bound(pairs,MOD),S)
        lo,upper=count(pairs,MOD)
        assert lo<=hi and billion(hi)==billion(lo)==billion(upper)
        total+=hi/lower_log(p)
        first=min(k for i,j,k in left if (i,j)==(m,p))
        print(m,p,len(pairs),first,billion(hi),flush=True)
    assert billion(total)==393976853
    print('Linear contribution',billion(total),'combined',billion(total)+227911722)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('search','check')
    (search if argv[1]=='search' else check)(datetime.fromisoformat(argv[2]))
