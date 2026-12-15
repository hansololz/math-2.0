"""Local tests for the squarefree four-run index C. Research diagnostic."""
from itertools import product
from math import gcd
import os


def distinct(n):
    if n == 1:
        return []
    for p in range(2, n+1):
        if n % p == 0:
            if n % (p*p) == 0:
                return None
            tail = distinct(n//p)
            return None if tail is None else [p]+tail


def choices(c):
    # C=l*r with l|a and r|b. m|l and j|r record the cross factors in D,A.
    f = distinct(c)
    if f is None:
        return
    for pattern in product(range(4), repeat=len(f)):
        l = r = m = j = 1
        for p,i in zip(f,pattern):
            if i<2:
                l*=p
                if i: m*=p
            else:
                r*=p
                if i==3: j*=p
        yield l,r,m,j


def witnesses(params,mod):
    # a=l*i, b=r*t. A/a=sa*i^3, D/b=sb*t^3.
    l,r,m,j=params
    c=l*r
    sa,sb=l*l*j//m,r*r*m//j
    roots=[[] for _ in range(mod)]
    for k in range(mod):
        roots[c*k*k%mod].append(k)
    for i,t in product(range(mod), repeat=2):
        a,b=l*i,r*t
        if gcd(a,b,mod)>1:continue
        for h in range(mod):
            x,y=a+h,b+h
            e=h*h-a*a-b*b
            for k in roots[x*y%mod]:
                if (e*i*t-1-k*(a-b))%mod:continue
                if (k*b*(h-a)-h-sa*i**3)%mod:continue
                if (k*a*(h-b)+h-sb*t**3)%mod:continue
                yield a,b,h,k


def trial(params,mods,pronic):
    for mod in mods:
        allowed={b*(b+1)%mod for b in range(mod)} if pronic else set(range(mod))
        if not any(a*b*k%mod in allowed for a,b,h,k in witnesses(params,mod)):
            return mod
    return 0


def main():
    assert __debug__
    limit=int(os.environ["BF_OUTER_INDEX"])
    mods=[int(x) for x in os.getenv("BF_MODS","2 3 4 5 7 8 9 11 13 16 17 19").split()]
    # Control with a=b=2, h=3, N=10, C=4, A=4, D=16. Use the odd
    # moduli since k=5/2 and l=r=2 need not be relatively prime at 2.
    for q in mods:
        if q%2==0:continue
        k=(5*pow(2,-1,q))%q
        assert (2,2,3%q,k) in witnesses((2,2,2,1),q)
    for c in range(1,limit+1):
        if distinct(c) is None:continue
        live=[]
        for p in choices(c):
            k=trial(p,mods,False)
            v=trial(p,mods,True) if not k else k
            if not k:live.append((p,v))
            if c<=7:print("split",c,p,k,v)
        print("index",c,len(live),sum(not v for p,v in live),live,flush=True)
