"""Look for relations among the extra degree-six forms at the quartic node."""
from fractions import Fraction as Q
import os
from math import gcd,lcm
from time import monotonic
from sympy import Matrix,Poly,symbols,factor,expand
from exact_jet import basis,form


def init():
    a,b,h,z=symbols('a b h z')
    f=basis(6,9)
    A,B,H=1-z*z,2*z,1+z*z
    U=(A+H)*(B+H)
    E,C=U*(A-B),U*A*A*B*B
    u,v=U*B**6*(B+H),U*A**6*(A+H)
    known=[E**3,E*C,u+v,v-u]
    def col(p):
        g=Poly(p,z)
        return Matrix([g.nth(i) for i in range(19)])
    mat=Matrix.hstack(*map(col,known))
    assert mat.rank()==4
    for sign in (1,-1):
        for i,(F,G) in enumerate(f):
            t=form(G,A,B,H,d=9)-sign*form(G,B,A,H,d=9)
            if mat.row_join(col(t)).rank()==5:
                print('new generator sign',sign,'sample',i,'leading',factor(t))
                w=Poly(form(F,a,b,h,d=6)+sign*form(F,b,a,h,-1,d=6),a,b,h)
                terms=w.terms()
                g=gcd(*(int(k) for _,k in terms))
                return {idx:int(r)//g for idx,r in terms}
    raise AssertionError


def sample(a,b,F,terms):
    t=a-b+a*b
    A=Q(a*a+b*b+a*b*t,1-t)
    B=Q((a+b)*t,1-t)
    def mul(x,y):
        c,d=x;e,f=y
        return (c*e+d*f*A,c*f+d*e+d*f*B)
    def product(x,y):
        return tuple(r*y for r in x)
    E=(A-a*a-b*b,B)
    C=product((A+a*b,B+a+b),(a*b)**2)
    u=product(mul(mul(C,C),(-a,1-a)),Q(1,a**4))
    v=product(mul(mul(C,C),(-b,1+b)),Q(1,b**4))
    assert mul(u,v)==mul(C,mul(C,C))
    Z=[(1,0)]
    for _ in range(6):Z.append(mul(Z[-1],(0,1)))
    W=tuple(sum(r*a**i*b**j*Z[k][z] for (i,j,k),r in F.items()) for z in (0,1))
    values=[E,C,u,v,W]
    tab=[]
    for i,x in enumerate(values):
        row=[(1,0)]
        for _ in range(max(e[i] for e in terms)):row.append(mul(row[-1],x))
        tab.append(row)
    out=[]
    for e in terms:
        c=(1,0)
        for j,k in enumerate(e):
            if k:c=mul(c,tab[j][k])
        out.append(c)
    for r in zip(*out):
        d=lcm(*(x.denominator for x in r))
        yield [int(x*d) for x in r]


def test(F,d,stop):
    terms=[(d-3*(u+v+w)-2*c,c,u,v,w)
           for u in range(d//3+1) for v in range(d//3+1) if u*v==0
           for w in range(d//3+1) for c in range(d//2+1) if 3*(u+v+w)+2*c<=d]
    mat=[]
    for a in range(2,20):
        for b in range(1,14):
            if b!=a:mat.extend(sample(a,b,F,terms))
            if len(mat)>=len(terms)*2+10:break
        if len(mat)>=len(terms)*2+10:break
    assert monotonic()<stop
    M=Matrix(mat)
    ns=M.nullspace()
    print('Weight',d,'columns',len(terms),'relations',len(ns),flush=True)
    if ns:
        sy=symbols('E C u v W')
        for x in ns[:4]:
            t=lcm(*(int(y.q) for y in x))
            r=[int(y*t) for y in x]
            p=0
            for k,e in zip(r,terms):
                for i,j in zip(sy,e):k*=i**j
                p+=k
            print('Relation',factor(p))
        return True
    return False


def main():
    assert __debug__
    start=monotonic()
    d=int(os.environ['BF_JET_REL'])
    F=init()
    assert 3<=d<=12
    for i in range(3,d+1):
        if test(F,i,start+int(os.getenv('BF_SEC','120'))):break
    print('seconds',round(monotonic()-start,3))
