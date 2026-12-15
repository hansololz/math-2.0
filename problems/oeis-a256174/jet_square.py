"""Reduce the degree-six jet relation modulo the four-run quartic."""
from sympy import Poly,symbols,expand,factor,cancel,rem
from jetrel import init
from exact_jet import form


def main():
    assert __debug__
    a,b,h,n,z,t,r,w=symbols('a b h N z t r w')
    W=form(init(),a,b,h,n,6)
    V=a*b
    U=(a+h)*(b+h)
    E=h*h-a*a-b*b
    d=a-b
    F=E*n*n-U*(d*n+V)
    C=E*(V-d*n)+U*d*d
    def red(P):
        return cancel(rem(P,F,n))
    u=cancel(red(C**2*((h-a)*n-a*h))/a**4)
    v=cancel(red(C**2*((h-b)*n+b*h))/b**4)
    assert u.is_polynomial(a,b,h,n) and v.is_polynomial(a,b,h,n)
    Z=expand(W+u+v)
    print('Z',factor(Z))
    for j in range(2):
        p=Z.coeff(n,j)
        print('coeff',j,factor(p))
        print('W',j, factor(p.subs({a:(w+z)/2,b:(w-z)/2})))
    assert red(Z**2-C*(2*C*C+C*E*E+E**4-E*(v-u)))==0
    print('verified')
    R=factor(expand(d*Z+C*(E*(h-a-b)-d*d*(h+a+b))))
    print('dZ remainder',R)
    P=factor(expand((d*n+V)*Z).subs(n,0))
    print('factor',factor(red(Z*n)/U))
    print('normlead',factor(red(Z*n**3)/U))
    # Use T=1/N as the variable; every power of E yields a T.
    def coeff(P,q):
        return factor(expand(P).coeff(t,q))
    for g in (0,1):
        P=Z.coeff(n,g)
        f=Poly(P,h)
        while not f.is_zero:
            f,rest=f.div(Poly(E,h))
            print('coeff E',g,factor(rest.as_expr()))
    A,B,H=1-z*z,2*z,1+z*z
    from jets import series
    cols=series(9,6)
    out=0
    for (i,j,k),m in Poly(Z.subs(n,1),a,b,h).terms():
        for (x,y,l),o in cols[k].items():
            if i+j+x+y+l==9:
                out+=m*o*A**(x+i)*B**(y+j)*H**l
    print('leading',factor(out))
