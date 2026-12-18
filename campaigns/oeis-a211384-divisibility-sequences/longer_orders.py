"""New sufficient progressions for the one-variable 101-smooth rows.
Compare search hits against the older tables. Table mode authenticates
all new predecessor operands and checks both residue counts.
"""
from collections import defaultdict
from csv import DictReader
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from math import gcd,isqrt
from struct import unpack_from
from sys import argv
from time import monotonic
import json

from million_orders import (inputs,CASES,MOD,S,billion,bound,count,lower_log,
                            check_memory,GIB,HERE,B,CACHE,records,value,prefix,
                            smallest_factors,order,logs)
from stream_records import WORK

LIMIT=100*B
END=20*B
EASY=50000
NAMES={23:'longer-orders',43:'shared-orders'}
TARGET={23:23*101**4,43:43*59*101**3}


def guard(until):
    check_memory(4*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def prior(key):
    groups,terms=inputs()
    for row in records('million-orders'):
        m,p,d,e,r,t=map(int,row.values())
        groups[m,p].add((r,t))
    assert sum(map(len,groups.values()))==95398
    terms.update(enumerate(prefix(B)))
    for i in TARGET:
        n=TARGET[i]
        doc=json.loads((HERE/f'shared-{i}.json').read_text())
        terms[n]=int(doc['terms'][str(n)],16)
        if i==key:
            break
    return groups,terms


def search(key,until):
    start=monotonic()
    guard(until)
    groups,terms=prior(key)
    if key==43:
        for row in records(NAMES[23]):
            m,p,d,e,r,t=map(int,row.values())
            groups[m,p].add((r,t))
    big=TARGET[key]
    pool=defaultdict(dict)
    for m,p in groups:
        n=m*p**CASES[m,p]
        ds=[]
        for d in sorted((v for v in terms if v>1 and n%v==0),reverse=True):
            if all(u%d for u in ds):
                ds.append(d)
        if key==23 or big in ds:
            pool[p][m]=ds if key==23 else [big]
    print('Available',dict(pool),flush=True)
    if terms[big]%3==0:
        assert key==43
        return [(m,p,big,2,0,1) for p in pool for m in pool[p]]
    found=defaultdict(dict)
    spf=smallest_factors(LIMIT)
    archive=records('verification')
    for i in range(LIMIT//B):
        guard(until)
        raw=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(raw).hexdigest()==archive[i]['sha256']
        for e in range(max(2,i*B+1),(i+1)*B+1):
            if e%5000==0:
                guard(until)
            x=None
            for p,rows in pool.items():
                if e%p==0:
                    continue
                t=order(p,e,spf)
                if e>END and t>EASY:
                    continue
                q=t//gcd(t,MOD)
                if spf[q]:
                    if q>251:
                        continue
                    f=spf[q]
                    while q%f==0:
                        q//=f
                    if q!=1:
                        continue
                possible=[m for m in rows if (e>10*B or big in rows[m]) and pow(m,t,e)==1]
                if not possible:
                    continue
                for m,r in logs(p,e,t,possible):
                    if (r,t) in groups[m,p] or (r,t) in found[m,p]:
                        continue
                    if x is None:
                        x=value(raw,e)
                    for d in rows[m] if e>10*B else (big,):
                        if gcd(x,terms[d])>1:
                            found[m,p][r,t]=d,e
                            break
        del raw
        if (i+1)%5==0:
            print('Through',(i+1)*B,'candidates',sum(map(len,found.values())),
                  'seconds',round(monotonic()-start,2),flush=True)
    out=[]
    for (m,p),table in sorted(found.items()):
        seen=groups[m,p]
        for r,t in sorted(table,key=lambda a:a[::-1]):
            if any((r%h,h) in seen for j in range(1,isqrt(t)+1) if not t%j for h in (j,t//j)):
                continue
            d,e=table[r,t]
            seen.add((r,t))
            out.append((m,p,d,e,r,t))
    return out


def check(key,until,table):
    guard(until)
    groups,terms=prior(key)
    todo=defaultdict(list)
    n=0
    for i in TARGET:
        shared=0
        for row in records(NAMES[i]):
            m,p,d,e,r,t=map(int,row.values())
            assert (m,p) in groups and 1<e<=LIMIT and 1<d and d in terms
            assert m*p**CASES[m,p]%d==0 and 0<=r<t<=LIMIT
            assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
            assert terms[d]>0 and (r,t) not in groups[m,p]
            groups[m,p].add((r,t))
            n+=1
            shared+=d==TARGET[i]
            todo[(e-1)//B].append((d,e))
        print('Cumulative additions',n,'using',TARGET[i],shared,flush=True)
        if i==key:
            break
    if table:
        refs=records('verification')
        for j,tests in sorted(todo.items()):
            guard(until)
            buf=(CACHE/f'{j:05}.bin').read_bytes()
            assert sha256(buf).hexdigest()==refs[j]['sha256']
            for d,e in tests:
                a,b=unpack_from('<II',buf,4*((e-1)%B))
                assert 4*(B+1)<=a<b<=len(buf)
                z=int.from_bytes(buf[a:b],'little')
                assert z>0 and gcd(terms[d],z)>1
            del buf
        print('Authenticated',len(todo),'blocks',flush=True)
    gone={(int(r['m']),int(r['p']),int(r['k'])) for r in records('front101')}
    gone.update({(23,101,54),(1067,101,70)})
    total=Fraction()
    left=set()
    for (m,p),pairs in sorted(groups.items()):
        guard(until)
        ys=[k for k in range(CASES[m,p],101) if (m,p,k) not in gone
            and all(k%t!=r for r,t in pairs)]
        left.update((m,p,k) for k in ys)
        hi=Fraction(bound(pairs,MOD),S)
        lo,upper=count(pairs,MOD)
        assert lo<=hi and billion(hi)==billion(lo)==billion(upper)
        total+=hi/lower_log(p)
        print(m,p,len(pairs),min(ys,default=None),len(ys),billion(hi),flush=True)
    print('Total',sum(map(len,groups.values())),'through 100',len(left),
          'linear',billion(total),'combined',billion(total)+227911722,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('search','check','table')
    key=int(argv[2])
    until=datetime.fromisoformat(argv[3])
    assert key in TARGET
    if argv[1]=='search':
        rows=search(key,until)
        dest=HERE/(NAMES[key]+'.csv')
        data='m,p,d,e,r,t\n'+''.join(','.join(map(str,row))+'\n' for row in rows)
        if not dest.exists():
            with dest.open('x',encoding='ascii',newline='') as f:
                f.write(data)
        assert dest.read_text()==data
        print('Kept',len(rows),flush=True)
    else:
        check(key,until,argv[1]=='table')
