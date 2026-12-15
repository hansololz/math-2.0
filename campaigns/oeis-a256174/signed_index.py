"""Signed divisor relation for the four-run power estimate."""
from sympy import symbols, expand, resultant, factor, cancel, Poly, rem


def main():
    assert __debug__
    w,q,z,k,J,T,y,c,e=symbols('w q z k J T y c e')
    fq = k*k-6*k+1-2*q
    ft = 4*T*k*k-k**4+4*k**3+1
    F = factor(resultant(fq,ft,k)/16)
    B = q**5+2*q**4-5*q**3+2*q**2+q+2
    A = 4*q**2+12*q+1
    R = (B-A*J)**2-32*q*(2*q+1)**2*(J**2-4)
    print('F',F)
    print('R(q,2+qT^2) / product',cancel(R.subs(J,2+q*T*T)/(F*F.subs(T,-T))))
    H=expand(cancel(F.subs({q:e**2/c,T:y/(e*c)})*(e*c*c)**2))
    print('H', H)
    print('Degree, weight, l1',Poly(H,e,c,y).total_degree(),
          max(i+2*j+3*l for (i,j,l),_ in Poly(H,e,c,y).terms()),
          sum(abs(v) for v in Poly(H,e,c,y).coeffs()))
    assert rem(F.subs({q:(w-2)*(w+1+z),T:w*z-(w+1)}),z*z-w*(w+2),z)==0
    J0=(w-1)*(w**5-5*w**3+5*w)+(w-2)*z*(w**4-3*w**2+1)
    assert rem((w-2)*(w+1+z)*(w*z-w-1)**2+2-J0,z*z-w*(w+2),z)==0
    print('Signed identities checked')
    assert expand(R.subs(J,2+q*T*T)-q**2*F*F.subs(T,-T))==0
    a,b,h=symbols('a b h')
    x,z=h+a,h+b
    U=x*z
    d=a-b
    V=a*b
    D=U*(a**6*x-b**6*z)
    P=expand(H.subs({c:U*V**2,e:U*d,y:D}))
    assert rem(P,h*h-a*a-b*b,h)==0
    print("At true height",factor(P))
