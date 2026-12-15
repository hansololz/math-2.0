"""Recover small exact homogeneous forms with large order at the singular point."""
import os
from time import monotonic
from math import lcm,gcd
from sympy import Matrix,symbols,factor,expand,Poly
from jets import series,matrix_rows


def basis(d,k):
    cols=series(k,d)
    terms=[(x,s-j-x,j) for s in (d-1,d) for j in range(2,s+1)
           for x in range(s-j+1)]
    m=Matrix([r for j in range(d+1,k) for r in matrix_rows(cols,terms,j)])
    ans=m.nullspace()
    assert ans and all(m*v==Matrix.zeros(m.rows,1) for v in ans)
    funcs=[]
    for v in ans:
        w=[int(i*lcm(*(int(j.q) for j in v))) for i in v]
        z=gcd(*w)
        w=[i//z for i in w]
        f={}
        cmp={}
        for (a,b,h),r in zip(terms,w):
            if not r:continue
            f[a,b,h]=r
            for (x,y,u),c in cols[h].items():
                t=a+x+b+y+u
                key=a+x,b+y,u
                if t<=d:f[key]=f.get(key,0)-r*c
                if t==k:cmp[key]=cmp.get(key,0)+r*c
        funcs.append((f,cmp))
    return funcs


def form(f,a,b,h,N=1,d=0):
    return sum(r*a**i*b**j*h**l*N**(d-i-j-l)
               for (i,j,l),r in f.items() if r)


def main():
    assert __debug__
    d=int(os.environ["BF_EXACT_JET"])
    k=int(os.environ.get("BF_ORDER","9"))
    start=monotonic()
    assert 2<=d<=21 and d<k<=2*d
    funcs=basis(d,k)
    a,b,h,N,z=symbols('a b h N z')
    coeffs=set().union(*(set(f) for f,_ in funcs))
    keys=sorted(coeffs)
    rows=Matrix([[f.get(i,0) for i in keys] for f,_ in funcs])
    short,change=rows.lll_transform()
    assert change*rows==short
    print('Exact dimension',len(funcs),'seconds',round(monotonic()-start,3))
    for i in range(len(funcs)):
        f={t:int(r) for t,r in zip(keys,short.row(i)) if r}
        g={}
        for w,(_,p) in zip(change.row(i),funcs):
            for t,r in p.items():g[t]=g.get(t,0)+int(w)*r
        leading=factor(form(g,1-z*z,2*z,1+z*z,d=k))
        print('Order',k,'leading',leading)
        if d<=7 or os.getenv('BF_SHOW')=='1':
            print('Polynomial',factor(form(f,a,b,h,N,d)))
        else:print('size',len(f),'norm',sum(abs(r) for r in f.values()))
    top=[Poly(form(g,1-z*z,2*z,1+z*z,d=k),z) for _,g in funcs]
    unit=Matrix([[f.nth(i) for i in range(2*k+1)] for f in top])
    for row in unit.rref()[0].tolist():
        print('Reduced',factor(sum(c*z**i for i,c in enumerate(row))))
