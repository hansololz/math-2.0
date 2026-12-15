"""Additional signed exponents at 19 via the other consecutive integer."""
from itertools import combinations
from math import comb, prod, gcd, isqrt
from time import monotonic
import os

from cert61 import certify
from four_cofactor import cases
from verify_three import verify

def compositions(budget, length):
    # Positive lists of prescribed length and total at most the budget.
    for ends in combinations(range(1,budget+1),length):
        yield [v-u for u,v in zip((0,)+ends,ends)]

def check(P, m, digits):
    x,y=1,0
    for j in reversed(digits):
        x,y=x*j+m*y,m*x
    # Across strings and reversals, x+y also covers the top on (1,1).
    assert x%P and (x-y)%P and (x+y)%P, digits

def bounded(P, m, a, b, stop):
    visited=0
    for k in range(1,a+b+1):
        for odd in compositions(a,(k+1)//2):
            for even in compositions(b,k//2):
                w=[0]*k
                w[::2]=odd
                w[1::2]=even
                check(P,m,w)
                visited+=1
                if visited%4096==0 and monotonic()>stop:raise TimeoutError('parity check')
    assert visited==comb(a+b+1,a)-1
    return visited

def bymass(P,m,budget):
    total=0
    for s in range(1,budget+1):
        for mask in range(1<<(s-1)):
            ends=[0]+[x for x in range(1,s) if mask>>(x-1)&1]+[s]
            check(P,m,[j-i for i,j in zip(ends,ends[1:])])
            total+=1
    assert total==2**budget-1
    return total

def check67(P):
    # A partial factorization of P-1 plus a short discriminant check.
    factors={2:1,5:3,1999:1,65991151:1,6620805277043:1}
    F=prod(p**e for p,e in factors.items())
    assert all(certify(p) for p in factors)
    S,r=divmod(P-1,F)
    assert not r and pow(2,P-1,P)==1
    assert all(gcd(pow(2,(P-1)//p,P)-1,P)==1 for p in factors)
    # If P=(1+aF)(1+bF), then S=a+b+abF, with a,b positive.
    total=0
    for u in range(S%F,(S+F)//(F+1)+1,F):
        v=(S-u)//F
        disc=u*u-4*v
        assert disc<0 or isqrt(disc)**2!=disc
        total+=1
    print('Partial order',F,total,flush=True)
    return True

def run(code,m,stop):
    e=abs(code)
    q=19**e
    sg=1 if code>0 else -1
    R=4*q+sg
    B=min(4*q,R)
    P,r=divmod(R,m)
    assert r==0 and P>m and P!=19 and R==m*P
    assert check67(P) if code==67 else certify(P)
    print('Opposite factor',code,'B',B,'m',m,'P',P,flush=True)
    if code in (-27,30,67):
        x,y=1,0
        for _ in range(2*m-2):
            x,y=x+m*y,m*x
        assert P>x
        print('Above continuant',x,flush=True)
        return
    T,r=divmod(B*(B+1),P)
    assert not r and T%P==(-sg*m)%P
    spec=cases(4,sg)[19]
    assert len(spec)==4
    assert all(sum(w)>=4 and all(j*q%P for j in w) for _,w in spec)
    if code==-7:
        assert 2*(B-1)-4*q<15*P
        print('Mass check',bymass(P,m,14),flush=True)
        return
    assert code==6
    for side,w in spec:
        if side=='middle':
            assert w in [(1,3),(3,1)]
        else:
            print('Endpoint',side,w,verify(19,sg,side,w,e,96,stop,rate=4000,cofactor=4),flush=True)
    a,b=(B-1-3*q)//P,(B-1-q)//P
    assert (a,b)==(6,18)
    print('Parity check',bounded(P,m,a,b,stop),bounded(P,m,b,a,stop),flush=True)

def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','90'))
    codes=[(6,25),(-7,15),(-27,15),(30,5),(67,7)]
    for x,m in codes:
        if monotonic()>stop:raise TimeoutError('unfinished')
        run(x,m,stop)
    print('Completed extra exponents',codes,round(monotonic()-start,3),flush=True)
