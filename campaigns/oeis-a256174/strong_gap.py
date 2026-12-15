"""Test s^3 <= T N after the unconditional quotient bound C>100000."""
from math import isqrt
from bisect import bisect_left
from collections import Counter
import json
import os
from pathlib import Path
from time import monotonic
from outer_gap import B, ratio, bound_e, reject, divisors, witness


def primes_to(n):
    ps=[]
    for v in range(2,n+1):
        for p in ps:
            if p*p>v:break
            if v%p==0:break
        if not ps or p*p>v:ps.append(v)
    return ps


def products(c,ps,low,high):
    # Factor by increasing trial primes. Split the divisors across
    # two coprime factors, skipping products outside [low,high].
    n=c
    parts=[]
    for p in ps:
        if p*p>n:break
        if n%p:continue
        e=0
        while n%p==0:
            n//=p
            e+=3
        parts.append([p**j for j in range(e+1)])
    if n>1:parts.append([1,n,n*n,n**3])
    x=y=[1]
    for piece in sorted(parts,key=len,reverse=True):
        if len(x)>len(y):x,y=y,x
        x=[i*j for i in x for j in piece]
    if len(x)>len(y):x,y=y,x
    y.sort()
    for i in x:
        if i>high:continue
        for j in range(bisect_left(y,(low+i-1)//i),bisect_left(y,high//i+1)):
            yield i*y[j]


def main():
    start=monotonic()
    T=int(os.environ['BF_STRONG'])
    sec=int(os.environ.get('BF_SEC','5400'))
    S=40000000
    assert __debug__ and T==32768
    Z=3*T//16
    W=S*S
    top=(T*140*58**2)**2//(8*99**3)**2
    assert top==3952544 and 8*384*top<W and 40*192*Z<=18*W
    first=int(os.getenv('BF_FROM','100001'))
    last=int(os.getenv('BF_UNTIL',str(top)))
    assert 100001<=first<=last<=top
    ps=primes_to(isqrt(top))
    assert len(ps)==len([i for i in range(2,1+isqrt(top)) if all(i%t for t in range(2,isqrt(i)+1))])
    assert all(all(p%t for t in range(2,isqrt(p)+1)) for p in ps)
    for c in (*range(1,301),100001,1234567,2987640,top):
        n=c**3
        for lo,hi in ((1,n),(1,isqrt(n)),(max(1,isqrt(n)//4),isqrt(n-1))):
            assert sorted(products(c,ps,lo,hi))==sorted(i for i in divisors(c) if lo<=i<=hi)
    assert witness(4,4,16,1,29) is not None
    assert 6 in range(*extend(bound_e(72,W,*ratio(243,1536,72,W,250*Z),96*Z*Z)))
    print('Strong controls',first,last,Z,flush=True)
    found=[]
    count=skips=0
    counts=Counter()
    path=Path(__file__).with_name(f'strong-{T}-{first}-{last}.jsonl')
    save=os.getenv('BF_SAVE')=='1'
    if save:assert not path.exists()
    for c in range(first,last+1):
        if isqrt(2*c)**2==2*c:
            skips+=1
        else:
            n=c*c*c
            lo=(2*n)//(3*(Z-isqrt(c))**3)+1
            hi=isqrt(n-1)
            for u in products(c,ps,lo,hi):
                v=n//u
                assert lo<=u<v and u*v==n
                count+=1
                L,H=ratio(u,v,c,W,250*Z)
                a,b=bound_e(c,W,L,H,96*Z*Z)
                for e in range(a,b+1):
                    for X,Y,d in ((u,v,e),(v,u,-e)):
                        r=reject(c,X,Y,d)
                        counts[r]+=1
                        if not r:found.append((c,X,Y,d))
        if c%100000==0 or c==last:
            info=[c,count,skips,dict(counts),found]
            if save:
                with path.open('a',encoding='ascii') as out:
                    out.write(json.dumps(info,separators=(',',':'))+'\n')
            print('through',c,count,skips,sum(counts.values()),len(found),round(monotonic()-start,2),flush=True)
        if c%512==0 and monotonic()-start>sec:raise TimeoutError('partial only')
    print('Strong finished',first,last,count,skips,dict(counts),found[:12],flush=True)
    assert not found


def extend(bounds):
    return bounds[0],bounds[1]+1
