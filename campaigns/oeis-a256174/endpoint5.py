"""Dual fifth-count bound using the integral of the signed walk."""
from fractions import Fraction as F
from itertools import combinations
from math import prod
import os
from time import monotonic
from check_moments import counts


def bound(s, E, j, h):
    """A lower bound for D5 given |d3| >= j. Scale by 2160*s."""
    assert s >= h >= 0 and j >= 0
    return (36*s**6 - 180*s**3*E + 5*E**2 +
            36*s*(30*h*h*j - 15*s*h**4 + 8*h**5))


def best(s, E, j):
    # 2*s*h^2/2 - 2*h^3/3 increases up to h=s.
    a,b=0,s
    while a+1 < b:
        h=(a+b)//2
        if h*h*(3*s-2*h) <= 3*j:
            a=h
        else:
            b=h
    return max((F(bound(s,E,j,h),2160*s),h) for h in (a,b))


def case(b,s,z,d,delta):
    n=b*(b+1)
    L=prod(F(p)**e for p,e in z.items())
    h=s*d+(delta**2-s**4)//4
    assert 4*h==4*s*d+delta**2-s**4
    upper=n*n*(n**3*(L-1/L)-2*s*n*n-d)
    E=2*s**3-6*d
    j=max(0,n*delta-(h*n+d*s*s)//(n*n-s*s))
    return j,best(s,E,j),upper


def main():
    assert __debug__
    limit=int(os.environ['BF_ENDPOINT5'])
    t=monotonic()
    count=0
    stop=t+int(os.getenv('BF_SEC','60'))
    for s in range(1,limit+1):
        for positions in combinations(range(2*s),s):
            if count%1000==0 and monotonic()>stop: raise TimeoutError(count)
            bits=[0]*(2*s)
            for i in positions: bits[i]=1
            D,d=counts(bits)
            d+=[0]*5
            D+=[0]*5
            E=2*s**3-6*D[3]
            brute=max(bound(s,E,abs(d[3]),h) for h in range(s+1))
            assert brute<=2160*s*D[5]
            assert brute==best(s,E,abs(d[3]))[0]*2160*s
            count+=1
    print('Control endpoint fifth',limit,count,flush=True)
    z={2:-59,5:22,11:-12,13:-1,17:13}
    for a in (14,16,18):
        j,(low,h),high=case(220,196,z,2359850,a)
        print(a,j,h,low,high.__floor__(),low>high,flush=True)
        assert (low>high)==(a==18)
    print('Completed endpoint fifth',round(monotonic()-t,3))
