"""Auxiliary polynomials on the fixed-distance quartic for B=s+t."""
from sympy import Poly, Matrix, symbols, factor, lcm, gcd, ZZ
from sympy.matrices.normalforms import hermite_normal_form
from math import gcd as igcd
from os import getenv

T,z = symbols('T z')


def curve(t,L):
    n,c = 2*t+1,t*(t+1)
    N = 1+n*T+c*T**2
    r2 = 2+4*z*z+(4*L+2)*z*T+L*L*T**2
    M = (1+z*T)*(3+z*T+2*N*L)-4*N*z*(n+c*T-z)
    return Poly(M**2-4*(1+z*T)**2*r2, T,z, domain=ZZ)


def kernel(f,m,b):
    index = [(i,j) for i in range(m+b) for j in range(m-3) if i+j>m-8]
    coeff = {k:int(v) for k,v in f.terms()}
    rows = [[coeff.get((i-u,j-v),0) for u,v in index]
            for i in range(m+b) for j in range(max(0,m-i+1),m+1)]
    W=Matrix(rows).nullspace()
    if not W:
        return []
    M=Matrix.hstack(*W).T
    M=(M*lcm([x.q for x in M])).applyfunc(int)
    for j in range(M.rows):
        M[j,:]=M[j,:]/igcd(*map(int,M[j,:]))
    H=hermite_normal_form(M)
    M=H.inv()*M
    assert all(x.q==1 for x in M)
    from unittest.mock import patch
    # Avoid a conversion through float in the nearest-integer step.
    with patch('sympy.polys.matrices.lll.mfloor',lambda x: int(x.numerator)//int(x.denominator)):
        M=M.lll()
    out=[]
    for row in M.tolist():
        R=Poly.from_dict(dict(zip(index,row)),T,z,domain=ZZ)
        P=R*f
        den=igcd(*(int(v) for (i,j),v in P.terms() if i<m+b))
        assert den
        bounds=[sum(abs(int(v)) for (i,j),v in P.terms() if i==k) for k in range(m+b,m+b+6)]
        assert all(i+j<=m or i>=m+b for (i,j),v in P.terms())
        assert any(bounds)
        cap=1
        while sum(v*cap**(5-k) for k,v in enumerate(bounds))>=den*cap**(5+b):
            cap*=2
        out.append((cap,den,bounds,R))
    return sorted(out,key=lambda x:x[0])


def main():
    assert __debug__
    first=int(getenv('BF_FIRST_TOP',getenv('BF_TOP')))
    top=int(getenv('BF_TOP'))
    maxb=int(getenv('BF_ORDER','4'))
    for t in range(first,top+1):
      for L in range(-t,t+1):
        if getenv('BF_SHIFT') and L!=int(getenv('BF_SHIFT')):continue
        f=curve(t,L)
        print('curve',t,L,factor(f.as_expr().subs(T,0)), f.degree(T),flush=True)
        for b in range(int(getenv('BF_MINORDER','1')),maxb+1):
            m=b+int(getenv("BF_MARGIN","6"))
            res=kernel(f,m,b)
            print(b,len(res),[r[0] for r in res],flush=True)
            if getenv('BF_TOP_SAVE')=='1':
                import json
                from pathlib import Path
                def score(r):
                    P=f*r[-1]
                    return sum(abs(int(v))*4**(m-j) for (i,j),v in P.terms() if i==m+b)//r[1]
                chosen=min(res,key=score)
                data=[t,L,m,b,[[i,j,int(v)] for (i,j),v in chosen[-1].terms()]]
                name='top-%d-%d-%d-%d.json'%(t,L,m,b)
                print('save',name,score(chosen),flush=True)
                Path(__file__).with_name(name).write_text(json.dumps(data,separators=(',',':'))+'\n',encoding='ascii')
    print('Completed fixed distance',t,maxb)
