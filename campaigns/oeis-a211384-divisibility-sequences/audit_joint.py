"""Second check on the 17 mixed rows used in the two linear bounds.

Reassemble each row from the CSV and paired numerical inputs. In table
mode read both sides through 50M in one pass over the needed blocks.
Use the higher-digit count of check_lift, a different fixed-point scale,
and intersections via lcm(M,t,h). No GPU or joint_bound calls.
"""
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from math import gcd,lcm
from struct import unpack_from
from sys import argv
from time import monotonic

from check_lift import coverage,split
from check_progressions import get_terms
from check_front import operands
from recovered_limit import terms
from check_tails101 import CASES
from memory_guard import check_memory,GIB
from stream_records import B,records
from wide import CACHE

M=332640
D=10**31
RES=1<<26
FIRST={(11,73):7,(17,73):12,(23,73):5,(83,59):22}
FIRST.update({key:k for key,k in CASES.items() if key!=(1587,101)})


def guard():
    check_memory(3*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def inputs(updated=False):
    if updated:
        for x in records('cutoff97-results'):
            m,p,k,c,d,e,g,t=map(int,x.values())
            if m>1 and g:
                yield True,m,p,k%t,t,d,e
    for name in ('tails101-orders','million-orders','longer-orders','shared-orders',
                 'mixed-orders','additional-orders','lift-orders','lift-83','further-orders',
                 'joint-50000-5000000','joint97-50000-5000000'):
        guard()
        for row in records(name):
            m,p,r,t,d,e=(int(row[i]) for i in ('m','p','r','t','d','e'))
            if (m,p) in FIRST:
                yield name.startswith('joint'),m,p,r,t,d,e
    for row in records('outer-orders'):
        e,r,t=map(int,row.values())
        yield False,149683,101,r,t,149683*101**2,e
    for row in records('front101'):
        m,p,k,d,e,g,t,use=map(int,row.values())
        yield not use,m,p,k%t,t,d,e
    for row in records('witnesses14243'):
        m,k,e,r,t=map(int,row.values())
        yield True,m,101,r,t,29*101**4,e
    for m,p,k,d,e,t in [(1067,101,70,1144664411,1410894614,352723653),
                        (23,101,54,2393389223,2138539682,1069269840),
                        (3,101,48,312181203,2510298074,627574518),
                        (101**2,59,55,714924299,2124701602,53117540),
                        (101**2,59,75,714924299,2322682889,1161341444)]:
        yield True,m,p,k,t,d,e


def gather(table,updated=False,extended=False):
    rows=[row for row in inputs(updated) if not updated or (row[1],row[2]) not in CASES]
    if extended:
        assert updated
        rows.append((True,11,73,74,665304710,11,2661218842))
    if table:
        a,_=terms(5)
        if updated:
            import json
            from stream_records import HERE
            files=['adjacent-3024','cutoff97-upper']
            if extended:
                files.append('adjacent-2661')
            for file in files:
                data=json.loads((HERE/(file+'.json')).read_text())
                a.update({int(n):int(v,16) for n,v in data.get('terms',data).items()})
        for data in (get_terms(),operands(False)):
            assert all(a[i]==data[i] for i in a.keys()&data.keys())
            a.update(data)
        need={x for *_,d,e in rows for x in (d,e)}
        grouped=defaultdict(list)
        for n in need:
            if n<=500*B:
                grouped[(n-1)//B].append(n)
            else:
                assert a[n]>1,n
        refs=records('verification')
        for i,indices in sorted(grouped.items()):
            guard()
            blob=(CACHE/f'{i:05}.bin').read_bytes()
            assert sha256(blob).hexdigest()==refs[i]['sha256']
            for n in indices:
                u,v=unpack_from('<II',blob,4*((n-1)%B))
                assert 4*(B+1)<=u<v<=len(blob)
                x=int.from_bytes(blob[u:v],'little')
                assert x>1 and x==a.setdefault(n,x)
            del blob
        print('Checked',len(need),'operands from',len(grouped),'blocks and',
              sum(n>500*B for n in need),'larger values',flush=True)
    groups={key:(set(),set()) for key in FIRST if not updated or key not in CASES}
    for extra,m,p,r,t,d,e in rows:
        base=m*p**FIRST[m,p]
        assert 1<d<=base and base%d==0 and 1<e and 0<=r<t
        assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
        if table:
            assert gcd(a[d],a[e])>1,(m,p,r,t,d,e)
        groups[m,p][int(extra)].add((r,t))
    for keys,exp in [(CASES,(0,0) if updated else (169826,16917)),
                     (FIRST.keys()-CASES.keys(),(49797,7362+int(extended) if updated else 7344))]:
        counts=tuple(sum(len(v[j]) for key,v in groups.items() if key in keys) for j in range(2))
        print('Classes',counts,flush=True)
        assert counts==exp
    print('Raw rows',len(rows),flush=True)
    return groups


def up(a,b):
    return (a+b-1)//b


def masses(tests):
    universe=(1<<M)-1
    stripes={}
    def stripe(r,g):
        if g not in stripes:
            stripes[g]=universe//((1<<g)-1)
        return stripes[g]<<((-r)%g)
    core=universe
    groups=defaultdict(list)
    for r,t in tests:
        a=gcd(t,M)
        if a==t:
            core&=~stripe(r,t)
        else:
            groups[split(t//a)].append((r,a,t//a))
    tables={}
    for p,group in sorted(groups.items(),reverse=True):
        h,q,bad=coverage(group,M,p)
        low,high=tables.setdefault(h,([D]*h,[D]*h))
        for a,v in bad.items():
            low[a]=low[a]*(q-v)//q
            high[a]=up(high[a]*(q-v),q)
    digits=[0]*M
    high=0
    data=core.to_bytes(M//8,'little')
    for i in range(M):
        if not (data[i>>3]>>(i%8))&1:
            continue
        a=b=D
        for h,(lo,hi) in tables.items():
            j=(-i)%h
            a=a*lo[j]//D
            b=up(b*hi[j],D)
        high+=b
        digits[i]=a*RES//D
        if not digits[i]:
            core^=1<<i
    planes=[]
    for j in range(27):
        tmp=bytearray(M//8)
        for i,x in enumerate(digits):
            tmp[i>>3]|=((x>>j)&1)<<(i%8)
        planes.append(int.from_bytes(tmp,'little'))
    return high,core,stripe,planes


def check(tests,more):
    guard()
    cap,live,stripe,planes=masses(tests)
    old=[(s,h,gcd(h,M),h//gcd(h,M)) for s,h in tests if M%h]
    previous=[]
    credit=debit=0
    for i,(r,t) in enumerate(sorted(more)):
        if i%128==0:
            guard()
        g=gcd(M,t)
        q=t//g
        bits=live&stripe(r,g)
        for s,h,k,v in old:
            if gcd(v,q)>1 and (s-r)%gcd(h,t)==0:
                bits&=~stripe(s,k)
        if bits==0:
            continue
        score=sum((bits&plane).bit_count()*(2**j) for j,plane in enumerate(planes))
        credit+=D*score//(RES*lcm(M,t))
        for s,h,box in previous:
            if (r-s)%gcd(t,h)==0:
                debit+=up(D*(bits&box).bit_count(),lcm(t,h,M))
        previous.append((r,t,bits))
    assert 0<debit<credit and (credit-debit)*M<cap
    return Fraction(cap-M*(credit-debit),D*M)


def log_bound(p):
    # 2*atanh(x) at a positive argument below 1.
    def lower(a,b):
        x=Fraction(a-b,a+b)
        assert 0<x<1
        return 2*sum(x**i/i for i in range(1,54,2))
    return 5*lower(2,1)+lower(p,32)


def billion(x):
    return up(10**9*x.numerator,x.denominator)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('table','measure','full','updated','extended')
    until=datetime.fromisoformat(argv[2])
    guard()
    start=monotonic()
    updated=argv[1] in ('updated','extended')
    groups=gather(argv[1]!='measure',updated,argv[1]=='extended')
    if argv[1]!='table':
        small=Fraction(161492299,10**9)/log_bound(59)
        if updated:
            from period43 import update
            small=Fraction(update(),10**9)/log_bound(59)
        large=Fraction()
        for (m,p),rows in groups.items():
            x=check(*rows)
            if (m,p) in CASES:
                large+=x/log_bound(p)
            else:
                small+=x/log_bound(p)
            print(m,p,billion(x),round(monotonic()-start,2),flush=True)
        if updated:
            print('Updated 97 per billion',billion(small))
        else:
            print('97 and additional 101 per billion',billion(small),billion(large))
        assert billion(small) == (212737751 if updated else 213301865)
        assert billion(large) == (0 if updated else 356538923)
