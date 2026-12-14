from math import prod
from sympy import factorint
from functools import lru_cache
from hashlib import sha256
from time import perf_counter
BASES=(2,3,5,7,11,13,17,19,23,29,31,37)
@lru_cache(maxsize=100000)
def prime(n):
    assert 1<n<318665857834031151167461
    if n<=37:return n in BASES
    if n%2==0:return False
    d=n-1
    a=0
    while d%2==0:
        d//=2
        a+=1
    for p in BASES:
        x=pow(p,d,n)
        if x in (1,n-1):continue
        for _ in range(a-1):
            x=x*x%n
            if x==n-1:break
        else:return False
    return True
def largest(n):
    if n==1:return 1
    F=factorint(n)
    assert all(e>0 and prime(p) for p,e in F.items())
    assert prod(p**e for p,e in F.items())==n
    return max(F)
def walk(x,y,stop,cap):
    digest=sha256()
    a=b=0
    t=perf_counter()
    targets=[10**k for k in range(8,18)]
    while x!=y and min(x,y)<=stop and a+b<cap:
        n=min(x,y)
        p=largest(n)
        digest.update(f'{n} {p}\n'.encode())
        m=n+n//p+1
        if x<y:x=m;a+=1
        else:y=m;b+=1
        if (a+b)%250000==0 or (targets and min(x,y)>targets[0]):
            if targets and min(x,y)>targets[0]:targets.pop(0)
            print(a,b,x,y,digest.hexdigest(),perf_counter()-t,flush=True)
    print('end',a,b,x,y,digest.hexdigest(),perf_counter()-t,flush=True)
if __name__=='__main__':
    assert not prime(341550071728321)
    assert largest(336798560)==19
    walk(1,336798560,10**17,9000000)
