"""Independent integer certificates for the strip B-s=1,...,t."""
from math import gcd
from pathlib import Path
import os
import json
from collections import defaultdict


def mul(f, g):
    out = defaultdict(int)
    for (i,j), a in f.items():
        for (k,l), b in g.items():
            out[i+k,j+l] += a*b
    return {key:v for key,v in out.items() if v}


def add(*fs):
    out = defaultdict(int)
    for f in fs:
        for k,v in f.items():
            out[k] += v
    return {key:v for key,v in out.items() if v}


def scale(f,a):
    return {k:a*v for k,v in f.items() if a*v}


def curve(n,c,L):
    # T=1/s, z=E/s. P = N/s², W = 2U/s².
    P = {(0,0):1, (1,0):n, (2,0):c}
    W = {(0,0):1, (1,1):1}
    # r²/s² = 4U/s² + d²/s²
    d = {(0,1):2,(1,0):L}
    J = add(scale(W,2),mul(d,d))
    # 2Wr/s = W*(2+W+2PL)-4Pz*(n+cT-z)
    M = add(mul(W,add({(0,0):2}, W, scale(P,2*L))),
            mul(P,{(0,1):-4*n, (1,1):-4*c, (0,2):4}))
    f = add(mul(M,M),scale(mul(J,mul(W,W)),-4))
    assert all(i+j<=8 and i<=6 and j<=4 for i,j in f)
    return f,M


def strip_sign(poly,lo,hi,B):
    # Test on lo/4 <= z <= hi/4, 0<=T<=1/B. lo,hi are dyadic.
    from fractions import Fraction as F
    mid=(lo+hi)/8
    radius=(hi-lo)/8
    center=sum(v*mid**j for (i,j),v in poly.items() if not i)
    variation=sum(abs(v)*F(j,4**(j-1)) for (i,j),v in poly.items() if not i and j)
    tail=sum(F(abs(v),B**i*4**j) for (i,j),v in poly.items() if i)
    return abs(center)>radius*variation+tail


def disjoint(f,tail,B):
    from fractions import Fraction as F
    visit=[(F(-1),F(1),0)]
    depth=0
    while visit:
        a,b,k=visit.pop()
        depth=max(k,depth)
        if strip_sign(f,a,b,B) or strip_sign(tail,a,b,B):
            continue
        assert k<80
        visit.extend(((a,(a+b)/2,k+1),((a+b)/2,b,k+1)))
    return depth


def certify(f,R,m,b):
    assert R and all(isinstance(x,int) for x in R.values())
    product=mul(f,R)
    low={(i,j):v for (i,j),v in product.items() if i<m+b}
    tail={(i-m-b,j):v for (i,j),v in product.items() if i>=m+b}
    assert low and tail and all(i+j<=m for i,j in low)
    D=gcd(*low.values())
    assert D>0
    def small(B):
        a=max(i for i,j in tail)
        d=max(j for i,j in tail)
        return sum(abs(v)*B**(a-i)*4**(d-j) for (i,j),v in tail.items()) < D*B**(a+b)*4**d
    cap=60000000
    while not small(cap):
        cap*=2
    depth=disjoint(f,tail,cap)
    return cap,depth


def controls():
    # Known balanced return outside the scope, x=73,y=146,s=149,N=876.
    for N,s,x,y in [(876,149,73,146),(10,7,5,5),(12,28,24,21)]:
        E=2*x*y-s*s
        L=x-y-2*E
        f,_=curve(0,N-s*s,L)
        assert sum(v*E**j*s**(8-i-j) for (i,j),v in f.items())==0


def main():
    assert __debug__
    controls()
    top=int(os.environ['BF_VERIFY_TOP'])
    assert 1<=top<=100
    for t in range(1,top+1):
        n,c=2*t+1,t*(t+1)
        for L in range(-t,t+1):
            f,M=curve(n,c,L)
            p=Path(__file__).with_name('top-%d-%d-10-3.json'%(t,L))
            a,l,m,b,terms=json.loads(p.read_text('ascii'))
            assert (a,l,m,b)==(t,L,10,3)
            cap,dep=certify(f,{(i,j):v for i,j,v in terms},m,b)
            print('certified beyond',t,L,cap,dep,flush=True)
    print('Completed tail check',top)
