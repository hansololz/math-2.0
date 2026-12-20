"""Extra progression witnesses for the four mixed rows below 101.
The pure row retains its separate period-bank upper fraction.
"""
from datetime import datetime
from fractions import Fraction
from math import gcd
from sys import argv
import json
from stream_records import HERE
from time import monotonic

from joint_bound import added,guard,predecessor_values,joint,billion,records
from check_progressions import get_terms, FIRST
from mixed_crt import BASELINE,log_lower

INITIAL={(m,p):k for m,(p,k) in FIRST.items() if m!=59}


def previous():
    g={key:set() for key in INITIAL}
    for name in ('mixed-orders','additional-orders','lift-orders','lift-83','further-orders'):
        for row in records(name):
            m,p,r,t=(int(row[k]) for k in ('m','p','r','t'))
            if (m,p) in g:
                assert 0<=r<t
                g[m,p].add((r,t))
    assert {m:len(pairs) for (m,p),pairs in g.items()}=={11:14461,17:12729,23:13539,83:9068}
    return g


def check(top,end,g,a):
    extra={key:set() for key in g}
    rows=records(f'joint97-{top}-{end}')
    low=predecessor_values({int(row['e']) for row in rows},end)
    source={key:set() for key in g}
    for row in rows:
        m,p,r,t,d,e,k=map(int,row.values())
        key=m,p
        assert INITIAL[key]<=k<=top and 0<=r<t and k%t==r
        assert 1<d and m*p**INITIAL[key]%d==0 and gcd(a[d],low[e])>1
        assert m*pow(p,r,e)%e==1 and pow(p,t,e)==1
        assert (r,t) not in extra[key]
        extra[key].add((r,t))
        source[key].add(k)
    print('Verified',len(rows),'classes',flush=True)
    before=after=0
    for key,tests in g.items():
        start=INITIAL[key]
        mask=bytearray([1])*(top+1)
        for group in [tests,extra[key]]:
            for r,t in group:
                if r<=top:
                    mask[r::t]=bytes(1+(top-r)//t)
            assert mask[start]
            if group is tests:
                before+=sum(mask[start:])
                small={i for i in range(start,101) if mask[i]}
                assert all(mask[i] for i in source[key])
        after+=sum(mask[start:])
        print(key,'new hits through 100',sorted(i for i in small if not mask[i]),flush=True)
    print('Exponents through',top,'before',before,'after',after,flush=True)
    return extra


def include_cutoffs(g,extra,a,extended=False):
    # These terms have their own complete block checks.
    for name in ('cutoff97-small','cutoff97-index','cutoff97-upper'):
        for i,s in json.loads((HERE/(name+'.json')).read_text()).items():
            x=int(s,16)
            assert x>1 and a.setdefault(int(i),x)==x
    for i in (3024,2515):
        for n,v in json.loads((HERE/f'adjacent-{i}.json').read_text())['terms'].items():
            a[int(n)]=int(v,16)
    count=0
    for row in records('cutoff97-results'):
        m,p,k,c,d,e,f,t=map(int,row.values())
        if f==0:
            continue
        assert f>1 and a[d]%f==a[e]%f==0
        assert m*pow(p,k,e)%e==pow(p,t,e)==1
        if m==1:
            assert p==59 and k==t==43
            continue
        key=m,p
        assert m*p**INITIAL[key]%d==0 and (k%t,t) not in g[key]|extra[key]
        extra[key].add((k%t,t))
        count+=1
    assert count==18
    if extended:
        e=2661218842
        doc=json.loads((HERE/'adjacent-2661.json').read_text())
        x=int(doc['terms'][str(e)],16)
        assert doc['meeting']<e and x%72==42 and a[11]==22 and gcd(x,a[11])==2
        r,t=74,665304710
        assert 11*pow(73,r,e)%e==pow(73,t,e)==1
        assert (r,t) not in g[11,73]|extra[11,73]
        extra[11,73].add((r,t))


if __name__=='__main__':
    assert __debug__ and argv[1] in ('find','check','measure','updated','extended')
    top,end=map(int,argv[2:4])
    assert 100<top<=50000 and 1000<=end<=50000000
    added.until=datetime.fromisoformat(argv[4])
    guard()
    g=previous()
    a=get_terms()
    if argv[1]=='find':
        from mixed_tail import search,eligible
        rows=eligible(top,g,{key:set() for key in g},1)
        rows=[(p,k,m) for p,k,m in rows if k>=INITIAL[m,p]]
        search(top,end,rows,a,INITIAL,'joint97')
    else:
        ex=check(top,end,g,a)
        if argv[1] in ('measure','updated','extended'):
            start=monotonic()
            total=old=Fraction(161492299,10**9)/log_lower(59)
            if argv[1] in ('updated','extended'):
                from period43 import update
                total=Fraction(update(),10**9)/log_lower(59)
                include_cutoffs(g,ex,a,argv[1]=='extended')
            for (m,p),pairs in sorted(g.items()):
                guard()
                cap,base,n,save,cost=joint(pairs,ex[m,p])
                assert billion(base)==BASELINE[m]
                old+=base/log_lower(p)
                total+=cap/log_lower(p)
                print(m,p,len(ex[m,p]),n,billion(base),billion(cap),save,cost,round(monotonic()-start,2),flush=True)
            assert billion(old)==227911722
            print('97 upper per billion',billion(total),flush=True)
