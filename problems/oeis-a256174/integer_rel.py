"""Search the integer weight filtration for equalities on the limiting conic."""
from sympy import Poly, Matrix, symbols, factor, lcm, cancel
from itertools import product
from os import getenv


def main():
    high=int(getenv("BF_INTEGER_REL"))
    assert 5<=high<=15
    z=symbols('z')
    a,b,h=1-z*z,2*z,1+z*z
    U=(a+h)*(b+h)
    V=a*b
    C=U*V**2
    E=U*(a-b)
    Z=U**2*(V*(a-b)**2*h+V**2*(h-a-b))
    u=U*b**6*(h+b)
    v=U*a**6*(h+a)
    R,Y=u+v,v-u
    assert (Z**2-C*(2*C**2+C*E**2+E**4-E*Y)).expand()==0
    assert (R**2-Y**2-4*C**3).expand()==0
    ds=1,2,3,3,3
    coeff=[Poly(cancel(f/(z+1)**d),z) for f,d in zip((E,C,Y,R,Z),ds)]
    print([factor(f.as_expr()) for f in coeff])
    var=symbols('E C Y R Z')
    e,c,y,r,t=var
    for d in range(5,high+1):
        for kind in (0,1):
            terms=[]
            cols=[]
            for i,j,k,l in product(range(d//2+1),range(d//3+1),range(2),range(2)):
                if (k+l)%2!=kind:continue
                left=d-2*i-3*(j+k+l)
                if left<0:continue
                v,p=1,Poly(1,z)
                for m,f,w in zip((left,i,j,k,l),coeff,var):
                    v*=w**m
                    p*=f**m
                terms.append(v)
                cols.append(p)
            table=Matrix([[p.nth(i) for p in cols] for i in range(max(p.degree() for p in cols)+1)])
            basis=table.nullspace()
            print(d,kind,table.shape,len(basis),flush=True)
            for row in basis[:3]:
                eq=factor(sum(x*y for x,y in zip(row,terms))*lcm([v.q for v in row]))
                print("relation",eq,flush=True)
                n=(eq*eq.subs(t,-t)).expand().subs({r**2:y*y+4*c**3,t**2:c*(2*c*c+c*e*e+e**4-e*y)})
                print("norm",factor(n),flush=True)
        if d>=10 and basis:break
