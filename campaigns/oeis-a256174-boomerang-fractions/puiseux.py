"""Integral polynomials along the prime-index asymptote at infinity."""
import os
from math import lcm
from fractions import Fraction as F
from time import monotonic
from sympy import Matrix, symbols, factor

O=(0,0,0)
I=(1,0,0)
A=(0,1,0)


def add(x,y):
    return tuple(a+b for a,b in zip(x,y))


def neg(x):
    return tuple(-a for a in x)


def mul(x,y):
    a,b,c=x
    d,e,f=y
    return (a*d+2*(c*e+b*f),a*e+b*d+2*c*f,a*f+b*e+c*d)


def scale(x,t):
    return tuple(a*t for a in x)


def prod(x,y,n):
    z=[O]*(n+1)
    for i,a in enumerate(x[:n+1]):
        if a==O:continue
        for j,b in enumerate(y[:n+1-i]):
            if b!=O:z[i+j]=add(z[i+j],mul(a,b))
    return z


def power(x,k,n):
    p=[I]
    for _ in range(k):p=prod(p,x,n)
    return p


def plus(x,y,n):
    return [add(a,b) for a,b in zip(x+[O]*(n+1-len(x)),y+[O]*(n+1-len(y)))][:n+1]


def mult(x,c):
    return [scale(a,c) for a in x]


def residual(R,D,X,Z,n):
    def dot(a,b):
        return prod(a,b,n)
    def sq(a):
        return dot(a,a)
    def sub(a,b):
        return plus(a,mult(b,-1),n)
    u=[O,scale(I,2)]
    v=plus(R,D,n)
    h=plus(u,D,n)
    a=sub(sub(sq(D),sq(R)),sq(u))
    b=sub(dot(power(R,6,n),v),mult(h,8))
    c=sub(sq(dot(R,X)),mult(dot(sq(sub(R,u)),dot(v,h)),F(1,2)))
    f=plus(sub(power(X,4,n),X),[O,O]+mult(sq(X),2),n)
    f=plus(plus(f,[O]*4+[scale(I,8)],n),[O]*6+mult(X,8),n)
    d=sub(sq(Z),mult(f,F(1,8)))
    return [s[n] for s in (a,b,c,d)]


def series(n,full=False):
    # w=(2p)^(-1/2), R=2wr, D=2w sqrt(1+r²), X=e/p, Z=w³z
    R,D,X,Z=[A],[A],[A],[(0,0,F(1,4))]
    assert residual(R,D,X,Z,0)==[O]*4
    for i in range(1,n+1):
        for t in (R,D,X,Z):t.append(O)
        a,b,_,_=residual(R,D,X,Z,i)
        delta=scale(mul(a,mul(A,A)),F(-1,4))
        R[i]=scale(add(scale(delta,4),neg(b)),F(1,48))
        D[i]=add(R[i],delta)
        _,_,c,_=residual(R,D,X,Z,i)
        X[i]=scale(c,F(-1,4))
        _,_,_,d=residual(R,D,X,Z,i)
        Z[i]=neg(mul(A,d))
        assert residual(R,D,X,Z,i)==[O]*4
    if full:return R,D,mult(X,F(1,2)),Z
    Q=plus(plus(prod(X,X,n),[O,O]+mult(X,-2),n),[O]*4+[scale(I,4)],n)
    return [[(F(1,2),0,0)],mult(X,F(1,2)),mult(Q,F(1,2)),Z]


def columns(s,d,n):
    terms=[]
    cols=[]
    for j in range(2):
        for k in range(2):
            for i in range(d//2+1):
                for h in range(d//2+1):
                    m=2*(h+i+j)+3*k
                    if m>d:continue
                    t=(h,j,i,k)
                    terms.append(t)
                    col=[I]
                    for a,b in zip(s,t):col=prod(col,power(a,b,n),n)
                    cols.append([O]*(d-m)+col)
    M=Matrix([[a[l][f] for a in cols] for l in range(n+1) for f in range(3)])
    return M,terms


def run(s,d,n):
    M,terms=columns(s,d,n)
    ns=M[:3*(d+1),:].nullspace()
    print('pole',d,'columns',len(terms),'kernel',len(ns),flush=True)
    if not ns:return
    for v in ns[:3]:
        v=v*lcm(*(int(q.q) for q in v))
        w=M*v
        first=next((i for i,j in enumerate(w) if j),None)
        print('order',first//3-d if first is not None else None,
              'leading',w[first//3*3:first//3*3+3] if first is not None else None,flush=True)
        pol=0
        for term,val in zip(terms,v):
            for a,b in zip(symbols('p e q z'),term):val*=a**b
            pol+=val
        print('relation',factor(pol),flush=True)


def main():
    start=monotonic()
    assert __debug__ and mul(A,mul(A,A))==(2,0,0)
    d=int(os.environ["BF_PUISEUX"])
    assert 5<=d<=14
    n=d+3
    s=series(n)
    assert s[1][1]==(F(-1,3),0,0)
    print("e",s[1][:5],"z",s[3][:5],flush=True)
    for j in range(4,d+1):
        run(s,j,n)
        assert monotonic()-start<int(os.environ.get("BF_SEC","120"))
    print('completed',round(monotonic()-start,3))
