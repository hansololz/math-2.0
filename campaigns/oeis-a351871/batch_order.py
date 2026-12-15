"""Independent matrix checks, zero-based offset j from pair 3773."""
import math
from batch import A,B,P,Q
def fib(n,d):
    if n==0:return 0,1
    x,y=fib(n//2,d)
    a=x*(2*y-x)%d
    b=(x*x+y*y)%d
    return (b,(a+b)%d) if n%2 else (a,b)
def pair(j,d):
    x,y=fib(j,d)
    return ((y-x)*A+x*B)%d,(x*A+y*B)%d
def prime(d):
    assert d>1 and all(d%i for i in range(2,math.isqrt(d)+1))
def order():
    for par,d in ((0,34501),(1,151),(1,P)):
        prime(d)
        assert (Q-(-1)**par)%d==0
        if d!=P:
            a,b=pair(par,d)
            start=a,b
            for i in range(1,2*d+4):
                assert (a,b)!=(1,1)
                a,b=(a+b)%d,(a+2*b)%d
                if (a,b)==start:break
            assert (a,b)==start
            print(d,par,'no hits, period',i)
    factors=[2,79,317,701,5563]
    for f in factors:prime(f)
    assert math.prod(factors)==P+1
    h=P+1
    assert fib(2*h,P)==(0,1)
    for f in factors:
        if fib(2*(h//f),P)==(0,1):h//=f
    k=124790036616
    print('order',h,'least k',k%h,'index',3774+2*(k%h))
    assert pair(1+2*k,P)==(1,1)
    assert pair(1+2*(k%h),P)==(1,1)
if __name__=='__main__':order()
