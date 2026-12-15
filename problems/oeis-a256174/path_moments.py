"""Exact controls for the fifth and sixth alternating selection integrals."""
from fractions import Fraction as F
from math import comb
from itertools import combinations,groupby
from time import monotonic
import os
from check_moments import counts
from functools import cache


@cache
def lower(s,l):
    assert 1<=l<=s
    base=comb(l+3,6)+comb(l+2,6)
    per=3*base//l
    assert per*l==3*base
    mixed=min(sum(comb(j+t,2*t)*comb(l-1-j+2-t,4-2*t)
                  for t in range(3)) for j in range(l))
    return base+2*per*(s-l)+mixed*(s-l)**2


def integrals(w):
    # z is X-Y, Z is its running integral from 0.
    # A=2 Z, E=3 int z^2, c3=4 int z^3, c4=5 int z^4
    # y=12 int Z, J=60 int Z^2, w1=24 int tZ.
    A=E=c3=c4=y=J=w1=z=m=0
    for r in w:
        sign=1 if r>0 else -1
        t=abs(r)
        v=z+r
        dx=6*A*t+6*z*t**2+2*sign*t**3
        w1+=2*m*dx+6*A*t*t+8*z*t**3+3*sign*t**4
        J+=15*A*A*t+30*A*z*t*t+(20*z*z+10*A*sign)*t**3+15*z*sign*t**4+3*t**5
        y+=dx
        A+=sign*(v*v-z*z)
        E+=sign*(v**3-z**3)
        c3+=sign*(v**4-z**4)
        c4+=sign*(v**5-z**5)
        m+=t
        z=v
    assert z==0
    s=m//2
    a=F(A,2)
    f=F(y,12)
    h=F(J,60)
    R=F(E,3)
    P=F(c4,5)
    mu=a/m
    Q=R-a*mu
    P0=P-mu*c3+6*mu**2*R-3*m*mu**4
    V=h-2*mu*F(w1,24)+mu**2*m**3/3-(f-m*a/2)**2/m
    D5=F(s**5,60)-s*s*R/4+P/24+(h-a*f+m*a*a/4)/2
    D6=F(s**6,360)-m**3*Q/96+Q*Q/16+m*(P0/48+V/4)
    return D5,D6,Q,P0,V


def main():
    assert __debug__
    cap=int(os.environ['BF_PATH'])
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','90'))
    num=0
    for s in range(1,cap+1):
        for chosen in combinations(range(2*s),s):
            if num%1024==0 and monotonic()>stop: raise TimeoutError((s,num))
            word=[0]*(2*s)
            for j in chosen: word[j]=1
            w=[(2*i-1)*len(list(g)) for i,g in groupby(word)]
            D,_=counts(word)
            D+=[0]*6
            d,h,Q,P,V=integrals(w)
            assert (d,h)==(D[5],D[6]),(w,D,d,h)
            assert 0<=V and 4*F(314159,100000)**2*V<=(2*s)**2*Q
            assert P>=Q**2/(2*s)
            l=len(w)//2
            assert D[6]>=lower(s,l)
            assert 48*D[6]>=(l*l-4)*D[4]
            num+=1
    print('Completed path controls',cap,num,round(monotonic()-start,3))
