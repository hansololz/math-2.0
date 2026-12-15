"""A linear recurrence for testing the prime_power_near criterion.

All calls use integer arithmetic. Testing a particular prime needs only
the values modulo that prime and an exact or saturated size comparison.
"""
from time import monotonic
import os

def values(m,modulus=0):
    """Scalar list, with signs chosen for fast modular evaluation."""
    assert m>=3 and modulus>=0
    def red(a):
        return a%modulus if modulus else a
    n=m-1
    f=[1,1]
    for _ in range(2,2*n+1):
        f.append(red(f[-1]+m*m*f[-2]))
    yield f[2*n]
    yield f[2*n-1]
    for j in range(1,n):
        t=f[2*(n-j)-1]
        a=red(f[2*n-1]+f[2*j-1]*t)
        yield a
        if abs(n-2*j)<=1:
            c=red(m*(f[2*n-2]+f[2*j-2]*t))
            yield red(a+c)
            yield red(a-c)

def threshold(m):
    a,c=1,1
    for _ in range(2*m-4):
        a,c=a+m*c,m*a
    return (m+1)**2*a//(m*m)

def clears(m,p):
    # Caller is responsible for verifying primality of p.
    return p>threshold(m) and all(values(m,p))

def direct(m):
    # Explicit list construction and right-to-left matrices as in Proof.lean.
    n=2*m-3
    words=[[1]*(n+1),[1]*n]
    for i in range(n):
        w=[1]*n
        w[i]=2
        words.append(w)
    def allowed(w):
        return all(2*sum(v*(m-sum(w[1-i:j:2])) for j,v in enumerate(w)
                         if j%2==i)<=m*m for i in range(2))
    for w in words:
        if max(sum(w[::2]),sum(w[1::2]))>=m:continue
        a,b,c,d=1,0,0,1
        for j in reversed(w):
            a,b,c,d=j*a+m*c,j*b+m*d,m*a,m*b
        yield a
        if allowed(w):yield abs(a-c)
        if allowed(w[::-1]):yield a+b

def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','30'))
    top=int(os.environ['BF_NEAR'])
    assert 3<=top<=300
    for m in range(3,top+1):
        if monotonic()>stop:raise TimeoutError(('near',m))
        v=list(values(m))
        assert sorted(direct(m))==sorted(map(abs,v))
        assert min(map(abs,v))>0
        for p in (2,3,13,61,997,1000000007,2**89-1):
            assert list(values(m,p))==[t%p for t in v]
        if m<=16:
            print('Near',m,threshold(m),len(v),max(map(abs,v)),flush=True)
    print('Completed near check',top,round(monotonic()-start,3))
