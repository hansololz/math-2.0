"""Two direct checks of the small prime branch. No subtotal restriction."""
import os
from math import isqrt
from time import monotonic


def scan_power(top):
    mark=bytearray(top+1)
    ps=[]
    for p in range(2,top+1):
        if mark[p]:continue
        ps.append(p)
        if p*p<=top:
            mark[p*p::p]=bytes([1])*((top-p*p)//p+1)
    candidates=[]
    squares=[]
    for p in ps:
        if p%3!=1:continue
        for i in range(2,p):
            a=pow(i,(p-1)//3,p)
            if a!=1:break
        assert 1<a<p and a**3%p==1
        for b in (a,p-1-a):
            assert b!=1 and (b*b+b+1)%p==0
            e=2*p-b
            assert p<e<2*p-1 and (e*e-e+1)%p==0
            if e**3>=2*p**3:continue
            candidates.append((p,e))
            M=p*(2*p**2+p*e*e+e**4-e*(p**3-1))
            if M>=0 and isqrt(M)**2==M:
                squares.append((p,e,isqrt(M)//p))
    return sorted(candidates),sorted(squares)


def scan_e(top):
    # Factor each k²-k+1. If e=p+k and e³<2p³ then 3k<p and
    # there is at most one prime factor p>3k of k²-k+1.
    terms=[k*k-k+1 for k in range(top//3+1)]
    # Trial divide up to the square root of the remaining cofactor.
    primes=[]
    for n in range(2,top//3+1):
        for p in primes:
            if p*p>n:break
            if n%p==0:break
        if not primes or p*p>n:primes.append(n)
    candidates=[]
    squares=[]
    for k,n in enumerate(terms):
        if not k:continue
        for t in primes:
            if t*t>n:break
            while n%t==0:n//=t
        if not (3*k<n<=top):continue
        e=n+k
        if e**3>=2*n**3:continue
        candidates.append((n,e))
        Q=(e*e-e+1)//n
        H=e*(e+1)*Q+2*n+e*e-n**2*e
        if H>=0 and isqrt(H)**2==H:
            squares.append((n,e,isqrt(H)))
    return sorted(candidates),sorted(squares)


def main():
    assert __debug__
    top=int(os.environ["BF_SMALL_PRIME"])
    assert 100<=top<=200000
    start=monotonic()
    A=scan_power(top)
    print("direct",len(A[0]),"squares",len(A[1]),A[1][:10],flush=True)
    assert (19,27) not in A[0]
    assert (43,50) in A[0]
    B=scan_e(top)
    assert A==B
    if top==100000:assert len(A[0])==2507 and not A[1]
    print("Both enumerations agree",round(monotonic()-start,3),flush=True)
