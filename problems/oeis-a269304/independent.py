"""Independent standard-library prefix certificate. No probabilistic primality tests."""
from array import array
from heapq import heapify,heappop,heappush
from hashlib import sha256
from math import isqrt
from time import perf_counter
from functools import lru_cache
def audit(B,target):
    t=perf_counter()
    cutoff=59
    bound=max(B//cutoff,isqrt(target)+1,cutoff)
    gp=array('I',[1])*(bound+1)
    prime_list=[]
    for p in range(2,bound+1):
        if gp[p]!=1:continue
        if p<=max(cutoff,isqrt(target)):prime_list.append(p)
        gp[p::p]=array('I',[p])*(bound//p)
    def largest(n):
        assert 1<=n<=target
        if n<=bound:return gp[n]
        for p in prime_list:
            if p*p>n:return n
            if n%p==0:
                while n%p==0:n//=p
                if n==1:return p
                if n<=bound:return gp[n]
        return n
    exits=set()
    # Small p. Generate all q supported on primes at most p, in descending order.
    def visit(p,j,q):
        y=(p+1)*q+1
        if y>B:exits.add(y)
        for i in range(j,-1,-1):
            r=prime_list[i]
            if p*q*r<=B:visit(p,i,q*r)
    for i,p in enumerate(prime_list):
        if p>=cutoff:break
        visit(p,i,1)
    for q in range(1,B//cutoff+1):
        # All p between ceil(B/q)-1 and floor(B/q).
        for p in range(max(cutoff,gp[q],(B-1)//q),B//q+1):
            if largest(p)==p:exits.add((p+1)*q+1)
    assert max(exits)<=target
    print('frontier',B,len(exits),perf_counter()-t,flush=True)
    H=list(exits)
    heapify(H)
    digest=sha256()
    count=0
    while H[0]<target:
        n=heappop(H)
        exits.remove(n)
        p=largest(n)
        assert p>1 and n%p==0
        y=n+n//p+1
        assert y<=target
        digest.update(f'{n} {p}\n'.encode())
        if y not in exits:
            exits.add(y)
            heappush(H,y)
        count+=1
    assert H==[target]
    print('verified',target,count,digest.hexdigest(),perf_counter()-t)
if __name__=='__main__':audit(336798559,1302124531)
