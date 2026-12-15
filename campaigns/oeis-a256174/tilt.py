"""Exact small controls of shear and compression along a time block."""
from functools import lru_cache
import os
from time import monotonic
from arc import words, stats, alternating


@lru_cache(None)
def tilted(s,w,a):
    A,E,L,_=stats(s,w)
    m=len(w)
    z=w.count('X')-w.count('Y')
    n=m+a*z
    U=A+a*z*z
    V=E+a*z**3
    K=L+a*(2*E+3*z*(m*z-A))+z**3
    # Independently integrate on the selected steps at speed 1/2.
    y=t=P=Q=R=T=B=0
    for j,c in enumerate(w):
        u=1 if c=='X' else -1
        if a==u:
            P+=2*(2*y+u)
            Q+=2*u*((y+u)**3-y**3)
            R+=6*(2*y+u)*(2*t+2-n)+4*u
            t+=2
            T+=2*(2*j+1)
            B+=2*((j+1)**3-j**3)
        y+=u
    assert (n,U,V,K)==(t,P,Q,R)
    assert T==m*m+a*(2*m*z-A)
    assert 2*B==2*m**3+a*(6*m*m*z-L-3*m*A)
    M=2*s
    v=(M-n)//2
    left=4*M*(B+2*v**3)-3*(T-2*v*v)**2
    right=4*M*(B+2*((m+v)**3-m**3))-3*(T+2*v*(2*m+v))**2
    for h in range(v+1):
        p=v-h
        assert 4*M*(B+2*(h**3+(m+p)**3-m**3))-3*(T-2*h*h+2*p*(2*m+p))**2>=min(left,right)
    return n,U,V,K,min(left,right)


def main():
    top=int(os.environ['BF_TILT_TEST'])
    assert __debug__ and 1<=top<=8
    start=monotonic()
    limit=int(os.environ.get('BF_SEC','120'))
    total=cuts=0
    for s in range(1,top+1):
        M=2*s
        for w in words(s,s):
            assert monotonic()-start<limit
            total+=1
            dd,d,d3,h=alternating(w)
            E=2*s**3-6*d
            L=-12*d3
            for a in (-1,1):
                assert tilted(s,w,a)[:4]==(M,-2*dd,E,L+2*a*E)
            for i in range(M):
                for j in range(i+1,M+1):
                    for a in (-1,1):
                        n,U,V,K,b=tilted(s,w[i:j],a)
                        assert n*(L+2*a*E-K)**2<=(4*n*(E-V)+3*U*U)*(M**3-n**3)
                        assert b<=M**4-2*a*L*M
                    cuts+=1
    print('Tilt controls',total,cuts,top,round(monotonic()-start,3))
