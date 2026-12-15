"""Exact search for equations of the limiting four-run conic in quotient coordinates."""
import os
from sympy import symbols, cancel, Poly, Matrix, factor, lcm


def main():
    D=int(os.environ['BF_CONIC'])
    assert 1<=D<=12
    z=symbols('z')
    a,b,h=1-z*z,2*z,1+z*z
    U=(a+h)*(b+h)
    V=a*b
    C=U*V**2
    E=U*(a-b)
    T=U*((a-b)**2*h/V+h-a-b)
    u=U*b**6*(h+b)
    v=U*a**6*(h+a)
    Q=(E**3-v+u)/C
    R=v+u
    assert cancel(T**2-2*C-E**2-E*Q)==0
    assert cancel(R**2-(E**3-C*Q)**2-4*C**3)==0
    # E and Q switch sign upon interchanging the endpoints (before normalization).
    var=symbols('E Q T C R')
    den=z**2*(z-1)**2*(z+1)**2
    form=[Poly(cancel(t*den**k/(z+1)**(2*k)),z)
          for t,k in zip((E,Q,T,C,R),(1,1,1,2,3))]
    print([factor(x.as_expr()) for x in form])
    for d in range(1,D+1):
        hits=0
        for parity in (0,1):
            cols=[]
            terms=[]
            for r in range(2):
                for t in range(2):
                    for c in range(d//2+1):
                        total=d-3*r-t-2*c
                        if total%2!=parity: continue
                        for q in range(total+1):
                            j=(total-q,q,t,c,r)
                            poly=Poly(1,z)
                            term=1
                            for p,x,k in zip(form,var,j):
                                poly*=p**k
                                term*=x**k
                            cols.append(poly)
                            terms.append(term)
            if not cols: continue
            tab=Matrix([[col.nth(i) for col in cols] for i in range(max(p.degree() for p in cols)+1)])
            basis=tab.nullspace()
            print(d,parity,tab.shape,len(basis),flush=True)
            for row in basis[:5]:
                hits+=1
                eq=factor(sum(x*y for x,y in zip(row,terms))*lcm([x.q for x in row]))
                print('relation',eq,flush=True)
                e,q,x,c,r=var
                A=eq.subs(x,0)
                B=eq.coeff(x,1).coeff(r,1)
                assert (eq-A-B*x*r).expand()==0
                print('norm',factor(A**2-B**2*(2*c+e**2+e*q)*((e**3-c*q)**2+4*c**3)))
        if hits: break
