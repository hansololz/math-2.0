"""Certify factor lists recursively using exact full-order witnesses."""
from functools import lru_cache
from math import prod
from sympy import factorint
stats=[0,0,0]
@lru_cache(maxsize=500000)
def prime(n):
    assert n>=2
    if n==2:return True
    F=factors(n-1)
    for a in range(2,min(n,10000)):
        if pow(a,n-1,n)==1 and all(pow(a,(n-1)//p,n)!=1 for p in F):return True
    raise ValueError(('no proof',n))
def factors(n):
    F=factorint(n)
    assert prod(p**e for p,e in F.items())==n
    for p,e in F.items():
        assert e>0 and prime(int(p))
    return F
@lru_cache(maxsize=50000)
def divs(n):
    assert n>0
    stats[0]+=1
    stats[1]=max(stats[1],n)
    if n>=2**64:stats[2]+=1
    L=[1]
    for p,e in factors(n).items():
        L.extend([x*int(p)**j for j in range(1,e+1) for x in L])
    return L
def install():
    import crt,fast,reduced,ray_long
    crt.divs=fast.divs=reduced.divs=ray_long.divs=divs
def cycles(parity):
    import strip_run,strips_odd
    install()
    for p in (range(4,13) if parity==0 else range(4,12)):
        if parity==0:strip_run.solve(p)
        else:strips_odd.run(p)
        print('audit',p,stats,flush=True)
def rays():
    import ray_long
    install()
    for p in range(4,15):
        ray_long.solve(p,0 if p<=13 else 600)
        print('audit',p,stats,flush=True)
if __name__=='__main__':
    rays()
