from math import isqrt
from time import perf_counter
from sympy import primerange,isprime
from heapq import heapify,heappop,heappush
from bisect import bisect_right
from functools import lru_cache
from hashlib import sha256

def crossing(B):
    ps=list(primerange(2,isqrt(B)+1))
    S=set()
    prime=lru_cache(maxsize=200000)(isprime)
    def visit(q,i):
        p,r=divmod(B,q)
        if prime(p):S.add(B-r+q+1)
        if not r and (q==1 or p-1>=ps[i]) and prime(p-1):S.add(B+1)
        for j in range(i,bisect_right(ps,isqrt(p))):
            visit(q*ps[j],j)
    visit(1,0)
    return S
def trial():
    primes=list(primerange(2,1000001))
    def largest(n):
        for p in primes:
            if p*p>n:return n
            if n%p==0:
                while n%p==0:n//=p
                if n==1:return p
        raise ValueError(n)
    return largest
def progress(S,limit,cap,largest):
    H=list(S)
    heapify(H)
    t=perf_counter()
    count=0
    digest=sha256()
    while len(H)>1 and H[0]<limit and count<cap:
        n=heappop(H)
        S.remove(n)
        p=largest(n)
        y=n+n//p+1
        digest.update(f'{n} {p}\n'.encode())
        if y not in S:
            S.add(y)
            heappush(H,y)
        count+=1
        if count%500000==0:print('progress',count,len(S),H[0],perf_counter()-t,flush=True)
    print('end',count,len(S),H[0],max(S),digest.hexdigest(),perf_counter()-t,flush=True)
    return sorted(S)
if __name__=='__main__':
    from frontier import frontier
    for b in [97,100,1024,12345,60000000]:assert crossing(b)==frontier(b)
    S=crossing(10**9)
    print('start',len(S),min(S),max(S),flush=True)
    out=progress(S,10**12,3000000,trial())
    with open('trial-pending.txt','w') as f:
        for n in out:print(n,file=f)
