from check import sieve
from sympy import divisors,isprime, primerange, factorint
from heapq import heapify,heappush,heappop
from time import perf_counter
from math import isqrt,prod
def smooth(B,ps,i=0,q=1):
    yield q
    for j in range(i,len(ps)):
        t=q*ps[j]
        if t>B:break
        yield from smooth(B,ps,j,t)
def frontier(B,cut=47):
    assert B>=3
    A=sieve(B//cut)
    S=set()
    for d in divisors(B):
        if isprime(d-1) and max(factorint(B//d),default=1)<=d-1:
            S.add(B+1)
            break
    for q in range(1,len(A)):
        p=B//q
        if p>=A[q] and (p==A[p] if p<len(A) else isprime(p)):
            S.add((p+1)*q+1)
    for p in primerange(2,cut):
        ps=list(primerange(2,p+1))
        for q in smooth(B//p,ps):
            if (p+1)*q>B:S.add((p+1)*q+1)
    return S
def slow(B):
    P=sieve(B)
    return {n+n//P[n]+1 for n in range(1,B+1) if n+n//P[n]+1>B}
def merge(S,limit=10**13,cap=10000000):
    tic=perf_counter()
    H=list(S)
    heapify(H)
    count=0
    while len(H)>1 and H[0]<=limit and count<cap:
        n=heappop(H)
        S.remove(n)
        p=max(factorint(n))
        y=n+n//p+1
        if y not in S:
            S.add(y)
            heappush(H,y)
        count+=1
        if count%250000==0:print(count,len(H),H[0],perf_counter()-tic,flush=True)
    print('final',len(H),H[0],max(H),count,perf_counter()-tic,flush=True)
    return sorted(H)
if __name__=='__main__':
    for b in (50,97,100,211,4096,10000,60000,1000000):assert frontier(b)==slow(b)
    for b in [60000000,10**9]:
        S=frontier(b)
        print('frontier',b,len(S),min(S),max(S),flush=True)
        out=merge(S)
        with open('pending'+str(b)+'.txt','w') as f:
            for n in out:print(n,file=f)

