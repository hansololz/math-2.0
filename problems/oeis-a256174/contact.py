"""Find integral forms with small coefficients and high contact with the prime curve."""
import os,json
from pathlib import Path
from time import monotonic
from math import lcm
from sympy import Matrix, symbols, expand, ZZ, Rational
from sympy.matrices.normalforms import hermite_normal_form
from puiseux import series,columns,plus,prod,power,mult,I,O,scale


def deriv(s,d,n,terms):
    # 8Z times the derivative wrt w²e, of the scaled polynomial w^d P.
    X=mult(s[1],2)
    dz=plus(plus(mult(power(X,3,n),4),[scale(I,-1)],n),
            plus([O,O]+mult(X,4),[O]*6+[scale(I,8)],n),n)
    de=mult(s[3],8)
    dq=prod(plus(mult(X,2),[O,O,scale(I,-2)],n),de,n)
    tab=[[],de,dq,dz]
    cols=[]
    for t in terms:
        m=2*sum(t)+t[3]
        r=[O]*(n+1)
        for j,c in enumerate(t):
            if not c or not j:continue
            v=mult(tab[j],c)
            for i,y in enumerate(t):
                v=prod(v,power(s[i],y-int(i==j),n),n)
            r=plus(r,v,n)
        cols.append([O]*(d-m)+r)
    return Matrix([[a[l][f] for a in cols] for l in range(n+1) for f in range(3)])


def kernel(A):
    # If V parametrizes the rational nullspace then the parameter vectors
    # giving integer values are the dual lattice of the rows of V.
    vs=A.nullspace()
    if not vs:return Matrix.zeros(0,A.cols)
    V=Matrix.hstack(*vs)
    t=lcm(*(int(z.q) for z in V))
    H=hermite_normal_form((t*V.T).applyfunc(int))
    B=V*H.T.inv()*t
    assert B.applyfunc(int)==B and A*B==Matrix.zeros(A.rows,len(vs))
    return B.T.applyfunc(int)


def reduced(B):
    if not B.rows:return []
    try:
        L=B.lll(delta=Rational(3,4))
    except AssertionError:
        L=B.lll(delta=Rational(51,100))
    return list(sorted((list(map(int,L.row(j))) for j in range(L.rows)),
                       key=lambda v:sum(i*i for i in v)))


def order(M,v):
    w=M*Matrix(v)
    i=next((i//3 for i,x in enumerate(w) if x),M.rows//3)
    return i,list(w[3*i:3*i+3])


def pol(terms,v):
    u=0
    for val,t in zip(v,terms):
        for a,b in zip(symbols("p e q z"),t):val*=a**b
        u+=val
    return u


def run(s,d,n,extra,save):
    M,T=columns(s,d,n)
    D=deriv(s,d,n,T)
    i,j=d+extra,max(0,d-7+int(os.getenv("BF_ORDER",str(extra))))
    A=Matrix.vstack(M[:3*i,:],D[:3*j,:])
    K=kernel(A)
    print("pole",d,"extra",extra,"cols",len(T),"kernel",K.rows,flush=True)
    if not K.rows:return
    L=reduced(K)
    for u,v in enumerate(L[:3]):
        r,a=order(M,v)
        t,b=order(D,v)
        print("coeff",max(map(abs,v)),"sum",sum(map(abs,v)),"order",r-d,a,"deriv",t+2-d,b,
              "constant",v[0],flush=True)
        if not u:print("form",pol(T,v),flush=True)
    if save:
        path=Path(__file__).with_name(f"prime-forms-{d}-{extra}-{j}.json")
        assert not path.exists()
        path.write_text(json.dumps(dict(terms=T,forms=L))+"\n",encoding="ascii")


def main():
    assert __debug__
    start=monotonic()
    d=int(os.environ["BF_CONTACT"])
    n=d+5
    assert 6<=d<=14
    s=series(n)
    for j in range(int(os.getenv("BF_FROM",str(d))),d+1):
        for extra in map(int,os.getenv("BF_EXTRA","0,1").split(",")):
            run(s,j,n,extra,os.getenv("BF_SAVE")=="1")
            assert monotonic()-start<int(os.environ.get("BF_SEC","180"))
    print("completed",round(monotonic()-start,3))
