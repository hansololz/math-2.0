"""Exact quintic profile search for oeis-a087597. Coefficients are low to high."""
from check import *
from functools import lru_cache
import time

BOUND=2000000

def uppers(a,N):
    p=a*a//8%9
    for c in range(-N,N+1,20):
        if c==0:continue
        n=a*c//4
        r=(p+n)%9
        for r8 in ([r] if r else [0,9]):
            f8=transition(n,p,r8)//5
            if not sq(f8):continue
            u4=isqrt(f8)
            for d in range(-N,N+1,20):
                n7=a*d//4
                if not n7:
                    yield a,c,d,r8,u4,0
                    continue
                if remainder(r8,n7)!=r8: continue
                r7=(r8+n7)%9
                for s in ([r7] if r7 else [0,9]):
                    f7=transition(n7,r8,s)//5
                    if f7%(2*u4):continue
                    u3=f7//(2*u4)
                    if u3<=BOUND:
                        yield a,c,d,s,u4,u3

def lowers(N,B):
    for b0 in range(1,B+1,2):
        t=8*tail(b0)+1
        if not sq(t):continue
        y0=isqrt(t)
        q0=(b0*b0-9)//8
        r0=remainder(-q0,q0)
        for b in (-b0,b0):
            for e in range(-N,N+1,20):
                q1=e*b//4
                p1=remainder(-q0-q1,q1 or q0)
                f1=transition(q1,p1,r0)//5
                if f1%y0:continue
                u1=f1//y0
                if u1<=BOUND:
                    yield b,e,p1,y0,u1

def cpu(u,l):
    a,c,d,p6,u4,u3=u
    b,e,r2,y0,u1=l
    if a*b%5 or (a+b+c+d+e)%3:return False
    n2=(e*e+2*b*d)//8
    p2=remainder(r2-n2,n2)
    f2=transition(n2,p2,r2)//5 if n2 else 0
    if (f2-u1*u1)%y0:return False
    u2=(f2-u1*u1)//y0
    if abs(u2)>BOUND:return False
    n6=(c*c+2*a*e)//8
    if n6 and remainder(p6,n6)!=p6:return False
    r6=(p6+n6)%9
    for s in ([r6] if r6 else [0,9]):
        f6=transition(n6,p6,s)//5 if n6 else 0
        if abs(f6-u3*u3)==abs(2*u4*u2):return True
    return False

def verify(u,l):
    a,c,d,p6,u4,u3=u
    b,e,r2,y0,u1=l
    A=[b,e,d,c,0,a]
    v=coefficients(A)
    assert v[8]==5*u4*u4 and v[7]==10*u4*u3 or p6 in [0,9] or d==0
    for s in [16,23]:assert direct(A,s)==eval_poly(v,10**s)
    return root_if_square(A)

if __name__=='__main__':
    import sys
    for N in (200,2000,20000):
        l=list(lowers(N,10001));print(N,len(l),end=' ')
        for a in (4,8,20,40,80,200):
            if N==20000 and a!=4:continue
            t=time.perf_counter()
            u=list(uppers(a,N));print((a,len(u),round(time.perf_counter()-t,2)),end=' ',flush=True)
        print()
