"""Verify the cubic certificate, independently of the lattice calculation."""
import json
from hashlib import sha256
from pathlib import Path
from math import comb
from verify_contact import F, Poly, polynomial, check, read_curve


def main(graded=False):
    assert __debug__
    path=Path(__file__).with_name("unit-contact.json")
    data=json.loads(path.read_bytes())
    if graded:
        table=Path(__file__).with_name("cubic-forms-18-19-13-6.json")
        record=json.loads(table.read_bytes())
        row=min(record["forms"],key=lambda x:sum(map(abs,x)))
        assert len(record["terms"])==len(row)
        data["form"]=[t+[m] for t,m in zip(record["terms"],row) if m]
        print("Graded form",sha256(table.read_bytes()).hexdigest())
    R,D,U,V=[read_curve(x,27) for x in data["curves"]]
    w=Poly([(0,0,0),(1,0,0)])
    alpha=Poly([(0,1,0)])
    check(U-F(1,2)*alpha+F(1,3)*w,2,1,"coarse bound")
    check(R-F(5,4),0,F(1,40),"R")
    check(D-F(5,4),0,F(1,40),"D")
    check(U-F(63,100),0,F(1,200),"U")
    check(V-F(2,5),0,F(1,100),"V")
    check(D**2-R**2-4*w**2,27,10**10,"D residual")
    check(R**6*(R+D)-8*(2*w+D),27,10**10,"R residual")
    check(8*R**2*U**2-(R-2*w)**2*(R+D)*(D+2*w),27,10**10,"U residual")
    check(V**2-(2*U**4-F(1,4)*U+w**2*U**2+w**4+2*w**6*U),27,10**10,"V residual")

    # Write normalized form as A(b)+v B(b), polynomials in b with
    # coefficients in Q[w]. Expand (2 b³ + 2 w^6)^k before differentiating.
    pp=[[polynomial(0) for _ in range(14)] for _ in range(2)]
    norm=0
    for i,j,k,l,m in data["form"]:
        assert all(type(x) is int for x in (i,j,k,l,m))
        d=2*i+2*j+4*k+3*l
        assert min(i,j,k,l)>=0 and l<=1 and d<=18 and j+3*k<=13
        norm+=abs(m)
        for r in range(k+1):
            pp[l][j+3*r]+=F(m*comb(k,r)*2**k,2**i)*w**(18-d+6*(k-r))
    if graded:
        assert norm==4149605132
        assert {(2*i+j+k+l)%3 for i,j,k,l,m in data["form"]}=={1}
        assert all(i+j+2*k+2*l<=10 for i,j,k,l,m in data["form"])
    else:assert norm==3046552
    def deriv(c):
        return [(i+1)*x for i,x in enumerate(c[1:])]
    def ev(c):
        y=polynomial(0)
        for x in reversed(c):y=y*U+x
        return y
    A,B=pp
    a,b=ev(A),ev(B)
    a1,b1=ev(deriv(A)),ev(deriv(B))
    a2,b2=ev(deriv(deriv(A))),ev(deriv(deriv(B)))
    L=8*V
    G=32*U**3-1+8*w**2*U+8*w**6
    G1=96*U**2+8*w**2
    H=a+V*b
    J=L*(a1+V*b1)+G*b
    K=L**3*(a2+V*b2)+2*L**2*G*b1+(L**2*G1-8*G**2)*b
    if graded:
        print("leading",[F(a,H.den) for a in H.a[19]],flush=True)
        check(H+42000000*w**19,19,1000000,"H graded",6000)
        check(J,13,10**9,"J graded",6000)
        check(K,6,4*10**9,"K graded",6000)
        return
    check(H-F(763113,5)*w**18,18,F(1,20),"value",6000)
    check(J,11,F(1,8),"first derivative",6000)
    check(K,4,1,"second derivative",6000)
    print("All checks passed",len(data["form"]),sha256(path.read_bytes()).hexdigest())
