"""Exact polynomial checks for the four-run power bound. No numerical fitting."""
from sympy import symbols, expand, resultant, discriminant, Poly, rem


def main():
    assert __debug__
    a,b,h,n = symbols('a b h n')
    x,y,s = a+h,b+h,a+b+h
    U,V,d,E = x*y,a*b,a-b,h*h-a*a-b*b
    A,D = (h-a)*n-a*h,(h-b)*n+b*h
    C = E*(V-d*n)+U*d*d
    P,Q = n-a,n+b
    F,G = n*n+y*Q,n*n-x*P
    R = E*n*n-U*(d*n+V)
    for expr in (
        C*n*n-U*V**2-(V-d*n)*R,
        U*A*D-V**2*n*n-h**2*R,
        C+d*y*D-a**2*(E+d*(n+s)),
        C+d*x*A-b**2*(E+d*(n-s)),
        x*F*A-b**2*n**2*P-(h+n)*R,
        y*P*D-a**2*F-R,
        F*G-n*n*P*Q+R):
        assert expand(expr)==0, expr

    w,q,J,z = symbols('w q J z')
    B = q**2-2*q*(w-2)*(w+1)+(w-2)**2
    T = q*w**4+2*w**3-(3*q+2)*w**2-4*w+q+2
    p,t = w**5-5*w**3+5*w,w**4-3*w**2+1
    assert expand(p*p-(w*w-4)*t*t-4)==0
    Tz = (w-1)*p+(w-2)*z*t
    assert expand(T.subs(q,(w-2)*(w+1+z))-Tz)==0
    for expr in (B.subs(q,(w-2)*(w+1+z)),
                 (w+2)**2*(Tz**2-4)-(w**2-4)*((w-1)*(w+2)*t+z*p)**2,
                 (w-2)*(w+z)**2-2*w*(w-2)*(w+1+z)):
        assert rem(expr,z*z-w*(w+2),z)==0
    assert expand(discriminant(B,w)-8*q*q*(q+4))==0
    f = Poly(resultant(B,T-J,w),q,J)
    a0=4*q**2+12*q+1
    b0=q**5+2*q**4-5*q**3+2*q**2+q+2
    norm_form=(b0-a0*J)**2-32*q*(2*q+1)**2*(J**2-4)
    assert expand(f.as_expr()-norm_form)==0
    assert rem(norm_form.subs(J,Tz).subs(q,(w-2)*(w+1+z)),z*z-w*(w+2),z)==0
    assert expand(discriminant(f.as_expr(),J)
        -128*q**2*(q+4)*(2*q+1)**2*(q**2-q+1)**2*(q**2+q-3)**2)==0
    assert max(i+3*j for (i,j),v in f.terms())==10
    norm=sum(abs(v) for v in f.coeffs())
    assert norm<2000
    assert norm*10*36*256**10<2**100
    print("Resultant",f.as_expr())
    print("Identities verified, weighted degree 10, coefficient sum",norm)
