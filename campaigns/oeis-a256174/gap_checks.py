"""Exact algebra and bookkeeping checks for top-gap.md and shift-gap.md.

These checks do not prove the irreducibility or the analytic arguments.
"""
from math import factorial
from fractions import Fraction as Fr
from sympy import Poly, expand, symbols
from verify_top import curve


def main():
    assert __debug__
    T,z,s,t,E,L = symbols("T z s t E L")
    n,c = 2*t+1,t*(t+1)
    N = (s+t)*(s+t+1)
    W = s**2+E
    M = W*(3*s**2+E+2*L*N)-4*N*E*(N-W)
    J = 2*W+(2*E+L)**2
    integ = expand(M**2-4*s**2*W**2*J)
    assert expand(M.subs(s,0)-E*(n*n*E+2*c*(L-2*c))) == 0
    assert expand(integ.coeff(E,4)-(2*s+n)**4+16*s*s) == 0
    discr = (4*L+2)**2-16*(2*s**2+L**2)
    assert expand(discr-4*(4*L+1-8*s**2)) == 0
    # The integer equation at an actual return, outside the size hypothesis.
    assert integ.subs({s:28,t:-25,E:224,L:3-448}) == 0
    assert integ.subs({s:28,t:-25,E:224,L:4-448}) != 0
    assert expand(M.subs(t,0)-W*(3*s**2+E+2*L*s*(s+1))+4*s*(s+1)*E*(s-E)) == 0
    f,_ = curve(n,c,L)
    for shifted in (False,True):
        A = 1-t*T if shifted else 1
        actual = sum(v*T**i*z**j*A**(8-i-j) for (i,j),v in f.items())
        p = Poly(expand(actual),T,z)
        assert p.degree(z)==4 and p.total_degree()==8
        b = s+t if shifted else s
        assert expand(sum(v*b**(8-i-j)*E**j for (i,j),v in p.terms())-integ)==0
        if shifted:
            P,W = 1+T,A**2+T*z
            J = 2*W+(2*z+L*T)**2
            M = W*(2*A**2+W+2*L*P)-4*P*z*(n-t*t*T-z)
            assert expand(M**2-4*A**2*W**2*J-p.as_expr())==0
        print("checked quartic", "B" if shifted else "s", len(p.terms()))
    # alpha>=1/sqrt(3) and thus bounds r/n and 1/r from above.
    alpha = Fr(7,12)
    assert 3*alpha**2>1
    assert Fr(4,3)+(2+alpha/2)**2 < 7 and 28*alpha+2 < 19
    assert 19**2+112 < 480
    for m,jmax,H,A,k,w,norm,D in [(9,2,4,4,28,4,600,40),(10,3,2,4,27,5,480,28)]:
        pos = [(i,j) for i in range(m+1) for j in range(jmax+5)]
        x = [H*i-A*j+k for i,j in pos if j<=jmax and i+j>m-8]
        y = [H*i-A*j+k+4*w for i,j in pos if i+j>m]
        assert min(x+y)>0 and sum(x)>=sum(y)
        assert (1<<D)**len(x) >= ((2*norm+1)<<D)**len(y)
        height = 55 if m==9 else 43
        assert len(x)*norm*(1<<D) < (1<<height)
        for d in range(jmax+5):
            deg = 4*d+4*m
            exp = Fr(deg*H,4)+w*d+k+4*w-A*d
            coeff = factorial(d+4)*norm**d*(1<<(4*height))
            assert exp<=(104 if m==9 else 88)
            assert coeff < 1 << (302 if m==9 else 261)
        print("checked box",m,len(x),len(y),sum(x),sum(y),exp)
    print("Completed gap checks")
