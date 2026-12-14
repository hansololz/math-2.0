"""Primitive, nonsymmetric four-run discriminants in exact bands."""
from math import gcd, isqrt
from os import getenv
from fractions import Fraction as F
from time import monotonic
from check import roots, replay


def band(low,high,M,sec,show=12):
    assert 1<=M<=8
    assert M<low<=high
    assert F(-2730) in roots(117,91,75)
    assert replay(F(-2730),117,91,75)==1
    start=monotonic()
    records=[]
    checked=squares=large=nonprimitive=0
    control=False
    for s in range(low,high+1):
        if monotonic()-start>sec:
            print('Wall cap, completed through',s-1)
            break
        S=s*s
        # For x>=y and 0<|2xy-S|<=M(x-y), use both inequalities.
        for x in range(max((s+1)//2,isqrt(S//2)-M),s):
            lo=max((s+1)//2,(S-M*x-1)//(2*x-M)+1)
            hi=min(x-1,(S+M*x)//(2*x+M))
            for y in range(lo,hi+1):
                U=x*y
                D=2*U-S
                if not D:
                    continue
                if gcd(x,y,s)>1:
                    nonprimitive+=1
                    continue
                d=x-y
                V=(s-x)*(s-y)
                checked+=1
                disc=U*(U*d*d+4*D*V)
                if disc<0 or isqrt(disc)**2!=disc:
                    continue
                squares+=1
                assert abs(D)<=M*d
                if (s,x,y)==(117,91,75):
                    control=True
                ns=roots(s,x,y)
                for n in ns:
                    assert n and replay(n,s,x,y)==1
                    if abs(n)>S:
                        large+=1
                        print('large',s,x,y,n,flush=True)
                records.append((F(d,abs(D)),max(map(abs,ns))/S,s,x,y,D,ns))
        if s%2000==0:
            print('through',s,'tests',checked,'squares',squares,'sec',
                  round(monotonic()-start,2),flush=True)
    else:
        if M>=3 and low<=117<=high:
            assert control
        print('Complete',low,high,'M',M)
    print('Tested',checked,'skipped gcd',nonprimitive,'squares',squares,
          'large',large,'sec',round(monotonic()-start,2))
    for line in sorted(records,reverse=True)[:show]:
        print(*line)


def main():
    band(int(getenv("BF_FROM","9")),int(getenv("BF_BAND")),int(getenv("BF_M","1")),
         int(getenv("BF_SEC","120")))
