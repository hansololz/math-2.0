"""Exact, search-independent verification of the weight-seven comparison in conic.md."""
from sympy import symbols, expand, Poly, cancel, Rational as Fr


def main():
    assert __debug__
    C,E,Q,R,T=symbols('C E Q R T')
    Y=E**3-C*Q
    H=(E**10+2*C*E**8-5*C**2*E**6-6*C**3*E**4-23*C**4*E**2
       +(-4*E**7-6*C*E**5+10*C**2*E**3+6*C**3*E)*Y+(2*E**2-C)**2*Y**2)
    A=(-2*C**3*(7*E+3*Q)-C**2*(9*E**3+2*E**2*Q+2*E*Q**2+Q**3)
       -2*C*E**2*(E**3-5*E**2*Q-5*E*Q**2-Q**3)-E**5*(5*E**2+5*E*Q+Q**2))
    B=2*(C*(3*E+Q)+E**2*(2*E+Q))
    P=A+B*R*T
    norm=A**2-B**2*(2*C+E**2+E*Q)*(Y**2+4*C**3)
    assert expand(norm-(2*C+3*E**2+3*E*Q+Q**2)**2*H)==0
    print('Norm identity passed')
    z=symbols('z')
    a,b,h=1-z*z,2*z,1+z*z
    U=(a+h)*(b+h)
    V=a*b
    c=U*V**2
    e=U*(a-b)
    t=U*((a-b)**2*h/V+h-a-b)
    u,v=U*b**6*(h+b),U*a**6*(h+a)
    q=(e**3-v+u)/c
    # Clear denominators before expanding.
    den=V**2
    coords=[cancel(value*den**weight) for value,weight in
            zip((c,e,q,u+v,t),(2,1,1,3,1))]
    assert all(Poly(value,z) for value in coords)
    table=Poly(P,C,E,Q,R,T)
    coeff=Fr(0)
    at=Poly(0,z)
    for powers,k in table.terms():
        i,j,l,r,w=powers
        assert 2*i+j+l+3*r+w==7
        assert i+2>=l+w and i+j+r>=2
        assert 2*i-2*l-w>=-4 and 21+4*l<=33
        coeff+=abs(k)*Fr(1,28)**i*Fr(2,7)**j*Fr(5,4)**l*Fr(1,50)**r*Fr(6,5)**w
        mono=Poly(k,z)
        for value,power in zip(coords,powers):
            mono*=Poly(value,z)**power
        at+=mono
    assert at.is_zero
    assert coeff<Fr(51,1000) and (4*99*Fr(51,1000))**3<100**2
    print('Conic and term bounds passed',len(table.terms()),coeff)
    assert Fr(9,16)**2*2+Fr(9,16)<Fr(5,4)
    assert Fr(9,16)*(2+Fr(1,56))<Fr(6,5)
    assert Fr(9,16)*Fr(9,8)/64<Fr(1,100)
    # Auxiliary T identity after E=U(d+V/N)/N and h²−a²−b²=E.
    a,b,h,N=symbols('a b h N')
    d=a-b
    V=a*b
    U=(a+h)*(b+h)
    W=h**2-a**2-b**2
    assert expand((a+b+h)*V+U*(h-a-b)-h*W)==0
    print('Numerical bounds and height identity passed')
