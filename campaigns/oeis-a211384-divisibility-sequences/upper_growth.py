"""Rational bounds for the odd-prime exponent and the interval cover.
No floating point operations are used.
"""
from collections import Counter
from fractions import Fraction as F
from functools import cache
from math import isqrt

N=512
S=10**12
LO,HI=F(153,125),F(49,40)
PRIMES=[i for i in range(2,N+1) if all(i%j for j in range(2,isqrt(i)+1))]
ODD=PRIMES[1:]


@cache
def power(n,s):
    # Endpoints for n^(-s) by comparing positive integer powers.
    p,q=s.numerator,s.denominator
    v=S**q//n**p
    a,b=0,S+1
    while b-a>1:
        m=(a+b)//2
        if m**q<=v:
            a=m
        else:
            b=m
    assert a**q*n**p<=S**q<b**q*n**p
    return F(a,S),F(b,S)


def bounds(s):
    a,b=(sum(x) for x in zip(*(power(i,s) for i in range(1,N+1)),strict=True))
    a+=(N+1)*power(N+1,s)[0]/(s-1)
    b+=N*power(N,s)[1]/(s-1)
    for p in PRIMES:
        u,v=power(p,s)
        a=F((a*(1-v)*S).__floor__(),S)
        b=F((b*(1-u)*S).__ceil__(),S)
    assert 1<a<=b<2

    def log1(x,n):
        return sum((-1)**(j+1)*x**j/j for j in range(1,n+1))

    l=(1-power(N,s)[1])*log1(a-1,6)
    h=log1(b-1,7)
    l+=sum(power(p,s)[0] for p in ODD)
    h+=sum(power(p,s)[1] for p in ODD)
    print('Odd-prime sum at',s,'per million',int(l*10**6),(h*10**6).__ceil__())
    assert l<=h
    return l,h


def cover():
    # Cover [p,3p) for primes 3<p<=N. Assert domination again
    # by a separate direct test of every possible integer part.
    ps=ODD[1:]
    events=Counter(ps)
    events.subtract(3*p for p in ps)
    deficit=0
    starts=[]
    for u in range(1,3*N+1):
        deficit+=events[u]
        if deficit>0:
            starts.extend([u]*deficit)
            events[2*u]+=deficit
            deficit=0
    assert all(sum(p<=j<3*p for p in ps)<=sum(u<=j<2*u for u in starts)
               for j in range(3*N+1))
    print('Cover',len(ps),'prime windows by',len(starts),'dyadic windows')
    return starts


def main():
    assert bounds(LO)[0]>1>bounds(HI)[1]
    def up(n):
        return power(n,LO)[1]
    def tail(primes):
        return 1-sum(power(p,HI)[0] for p in primes)
    r=up(2)
    assert r<F(3,7)
    costs=[sum(up(u) for u in cover())+(1+r)*tail(ODD),
           (1+r+r*r)*tail([3,5]),tail([3,5,7])/(1-r)]
    assert all(x<F(994,1000) for x in costs)
    print('Upper costs per million',[(x*10**6).__ceil__() for x in costs])
    assert 2*3*5*7*11>256 and 3*5*7*11>256
    assert up(3)+up(5)+up(7)<F(3,5) and (up(5)+up(7))/(1-r)<F(3,5)
    assert 16/(1-r)<28


if __name__=='__main__':
    assert __debug__
    main()
