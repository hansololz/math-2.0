"""Check candidate C when the smaller endpoint divisor is 1 and C squarefree."""
from math import isqrt
import os
from time import monotonic
from pathlib import Path
import json


def screen(c,e):
    if e<c or e**3>=2*c**3:return False
    if (e**3+1)%c:return False
    y=e*(e**3+1)//c+2*c+e*e-c*c*e
    return y>=0 and isqrt(y)**2==y


def coarse(first,last):
    # Leading two terms, used from 100001 onwards only.
    assert first>100000 and last<=20000000
    a=12599210498948731
    d=10**16
    assert a**3<2*d**3<(a+1)**3
    for c in range(first,last+1):
        # center=alpha*c-sqrt(2c)/3.  h-1.01 < center < h+1.01
        h=a*c//d-isqrt(2*c)//3
        for e in range(h-3,h+4):
            if (e*e*e+1)%c==0 and screen(c,e):yield c,e


def ratios(first,last):
    from outer_gap import ratio,bound_e
    for c in range(first,last+1):
        if c<16:
            low,hi=c,2*c
        else:
            assert 384*80*c<=36*c**4
            L,H=ratio(1,c**3,c,c**4)
            low,hi=bound_e(c,c**4,L,H)
        for e in range(low,hi+1):
            if screen(c,e):yield c,e


def divisors(k):
    # Full list of divisors of k^3+1 via the two factors.
    from collections import Counter
    factors=Counter()
    for v in (k+1,k*k-k+1):
        p=2
        while p*p<=v:
            while v%p==0:
                factors[p]+=1
                v//=p
            p+=1
        if v>1:factors[v]+=1
    out=[1]
    for p,r in factors.items():
        out=[d*p**j for d in out for j in range(r+1)]
    return out


def direct(top):
    out=[]
    for k in range(1,top//3+1):
        for c in divisors(k):
            if not (max(2,3*k)<c<=top):continue
            e=c+k
            n=c*(2*c*c+c*e*e+e**4-e*(c**3-1))
            if e**3<2*c**3 and n>=0 and isqrt(n)**2==n:out.append((c,e))
    return sorted(out)


def modular(pairs):
    from inverse_gap import possible
    mods=(2,3,4,5,7,8,9,11,13,16,17,19,23,25,29,31)
    assert all(possible(4,4,16,1,p) for p in mods)
    for c,e in pairs:
        for u,v,E in ((1,c**3,e),(c**3,1,-e)):
            for p in mods:
                if not possible(c,u,v,E,p):
                    print("excluded",c,E,"mod",p,flush=True)
                    break
            else:raise AssertionError((c,E))


def main():
    assert __debug__
    start=monotonic()
    top=int(os.environ["BF_UNIT_SMALL"])
    assert 100000<=top<=20000000
    mode=os.getenv("BF_UNIT_METHOD","ratio")
    assert mode in ("ratio","coarse")
    assert screen(1,1) and not screen(43,50)
    assert sorted(divisors(2))==[1,3,9]
    assert sorted(divisors(5))==[i for i in range(1,127) if 126%i==0]
    assert sorted(ratios(3,100))==direct(100)
    first=int(os.getenv("BF_FROM","3"))
    assert first==3 or (100000<first<=top)
    print("checks passed",mode,first,top,flush=True)
    if first==3:
        z=list(ratios(3,100000)) if mode=="ratio" else direct(100000)
        print("small",len(z),z[:10],flush=True)
        if z:modular(z)
        first=100001
    last=first-1
    count=0
    for lo in range(first,top+1,500000):
        hi=min(lo+499999,top)
        assert lo==last+1
        todo=ratios if mode=="ratio" else coarse
        out=list(todo(lo,hi))
        print("checked",lo,hi,len(out),out[:4],round(monotonic()-start,3),flush=True)
        if out:modular(out)
        last=hi
        count+=hi-lo+1
        assert monotonic()-start<int(os.getenv("BF_SEC","1200"))
    assert last==top and count==top-first+1
    print("complete",mode,top,round(monotonic()-start,3))
