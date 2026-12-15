"""Independent inverse interval check of the 2^15 cubic inequality."""
from collections import Counter
from math import isqrt,sqrt
import os
from pathlib import Path
import json
from time import monotonic
from inverse_gap import jbound,possible,Q

S=40_000_000
B=S*S
T=32768
R=6144
ERROR=96*R*R
RATIO=B+250*R


def sieve(top):
    # Smallest prime factor of composite numbers, zero for primes.
    from array import array
    a=array('I',[0])*(top+1)
    for p in range(isqrt(top),1,-1):
        for j in range(p*p,top+1,p):
            a[j]=p
    return a


def divisors_middle(a,c,rad):
    # Emit u with u<v, uv=c^3, 3u(rad-floor(sqrt(c)))^3 > 2c^3.
    n=c**3
    mult=3*(rad-isqrt(c))**3
    # The stack uses an accumulated divisor and the unsplit base factor.
    stack=[(1,c)]
    while stack:
        u,r=stack.pop()
        if not a[r]:
            # r is prime, so the remaining choices are 1,r,r^2,r^3.
            for _ in range(4):
                if u*u>=n:break
                if u*mult>2*n:yield u
                u*=r
            continue
        p=a[r]
        e=1
        while r%p==0:
            r//=p
            e+=3
        if r==1:
            for _ in range(e):
                if u*u>=n:break
                if u*mult>2*n:yield u
                u*=p
        else:
            stop=mult*r**3
            for _ in range(e):
                if u*u>=n:break
                if u*stop>2*n:stack.append((u,r))
                u*=p


def candidates(c,u,v):
    # J0(q0) is increasing. Find a proposed boundary value for |E|
    # using bisection, then certify both sides with rounded integers.
    n=c**3
    j=(u*u+v*v)/n
    low,high=0,5*R
    while high-low>1:
        mid=(low+high)//2
        q=mid*mid/c
        t=q/(3+sqrt(8+2*q))
        v0=2+t*(12+t*(10+2*t))+q*(5+t*(20+t*(21+t*(8+t))))
        if v0<j:low=mid
        else:high=mid
    desired=(u*u+v*v)*Q**5
    while low and jbound((B*low+ERROR)**2,B*B*c,True)*n*RATIO>=desired*B:
        low-=1
    while jbound((B*high-ERROR)**2,B*B*c,False)*n*B<=desired*RATIO:
        high+=1
        if high>6*R:raise ArithmeticError('large upper bound')
    return range(low+1,high)


def main():
    assert __debug__
    t=monotonic()
    secs=int(os.getenv('BF_SEC','7200'))
    assert int(os.environ['BF_INV_STRONG'])==T
    top=3_952_544
    assert top*(8*99**3)**2<=(140*58**2*T)**2<(top+1)*(8*99**3)**2
    assert 8*384*top<B and 192*40*R<=18*B and R*16==3*T and 0<ERROR<B
    begin=int(os.getenv('BF_FROM','100001'))
    end=int(os.getenv('BF_UNTIL',str(top)))
    assert 100001<=begin<=end<=top
    a=sieve(end)
    for c in range(2,min(500,end)):
        n=c**3
        u=[j for j in range(1,isqrt(n-1)+1) if n%j==0]
        for rad in (R,2*isqrt(c),isqrt(c)+1):
            assert sorted(divisors_middle(a,c,rad))==[d for d in u if 3*d*(rad-isqrt(c))**3>2*n]
    assert 6 in candidates(72,243,1536)
    mods=(3,4,5,7,8,9,11,13,16,17,19,23,25,29,31)
    assert all(possible(4,4,16,1,p) for p in mods)
    print('Inverse controls',begin,end,flush=True)
    save=os.getenv('BF_SAVE')=='1'
    path=Path(__file__).with_name(f'inverse-{T}-{begin}-{end}.jsonl')
    if save:assert not path.exists()
    n=skip=0
    rejects=Counter()
    left=[]
    for c in range(begin,end+1):
        if 2*c==isqrt(2*c)**2:
            skip+=1
        else:
            m=c**3
            for u in divisors_middle(a,c,R):
                v=m//u
                assert v*u==m and u<v
                n+=1
                for e in candidates(c,u,v):
                    for X,Y,d in ((v,u,-e),(u,v,e)):
                        for p in mods:
                            if not possible(c,X,Y,d,p):
                                rejects[p]+=1
                                break
                        else:left.append((c,X,Y,d))
        if c%100000==0 or c==end:
            if save:
                with path.open('a',encoding='ascii') as f:
                    f.write(json.dumps([c,n,skip,dict(rejects),left],separators=(',',':'))+'\n')
            print('verified through',c,n,skip,sum(rejects.values()),len(left),round(monotonic()-t,2),flush=True)
        if c%1024==0 and monotonic()-t>secs:raise TimeoutError('unfinished')
    print('Inverse complete',begin,end,n,skip,dict(rejects),left[:15],flush=True)
    assert not left
