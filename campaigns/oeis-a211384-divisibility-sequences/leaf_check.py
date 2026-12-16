"""Exhaustive finite controls for the one-extra-prime CRT leaf argument.

These toy tests enumerate monotone families independently of the tree code.
See density.md. They exercise the conditioning and both rounding directions.
"""
from fractions import Fraction
from itertools import product
from math import prod

U,Q = 10**24,2**84


def ceildiv(x,y):
    return -(-x//y)


def down(x,q):
    return int(x*q)


def up(x,q):
    return ceildiv(x.numerator*q,x.denominator)


def check(ps):
    N=1<<len(ps)
    top=N-1
    masks=range(N)
    def family(s):
        return {m for m in masks if s>>m&1}
    def decreasing(F):
        return all(m&n in F for m in F for n in masks)
    fs=[family(x) for x in range(1<<N) if decreasing(family(x))]
    states=[(f,u) for f in fs for u in fs if u<=f]
    prob=[prod(Fraction(1 if m>>i&1 else p-1,p) for i,p in enumerate(ps)) for m in masks]
    alt=[prod(Fraction(1 if m>>i&1 else p-2,p-1) for i,p in enumerate(ps)) for m in masks]
    def mass(f):
        return sum((prob[m] for m in f),Fraction(0))
    joint={}
    for choices in product((0,1,2),repeat=len(ps)):
        x,y=[sum((t==j)<<i for i,t in enumerate(choices)) for j in (1,2)]
        joint[x,y]=prod(Fraction(1 if t else p-2,p) for t,p in zip(choices,ps))
    z=sum(alt[x]*alt[y] for x,y in joint)
    assert z==prod(1-Fraction(1,(p-1)**2) for p in ps)
    assert all(joint[x,y]*z==alt[x]*alt[y] for x,y in joint)
    assert sum(joint.values())==sum(prob)==sum(alt)==1
    def measure(f,u,g,v):
        return sum((joint[x,y] for x in f for y in g
                    if y & (top^x)==y and (x in u or y in v)),Fraction(0))
    data=[(f,u,mass(f),mass(u)) for f,u in states]
    gains=0
    for i,(f,u,x,r) in enumerate(data):
        for g,v,y,s in data[:i+1]:
            J=measure(f,u,g,v)
            sep=x*y
            refined=(x*y-(x-r)*(y-s))/z
            assert J<=min(sep,refined)
            gains+=int(refined<sep)
            a,b,c,d=[up(t,U) for t in (x,y,r,s)]
            direct=min(ceildiv(a*b,U),ceildiv(ceildiv(a*b-(a-c)*(b-d),U)*up(1/z,U),U))
            a,b,c,d=[down(1-t,Q) for t in (x,y,r,s)]
            basic=a+(Q-a)*b//Q
            extra=basic+(c-a)*(d-b)//Q
            w=down(z,Q)
            lower=max(basic,(extra+w-Q)*Q//w)
            for bound in (Fraction(direct,U),1-Fraction(lower,Q)):
                assert min(sep,refined)<=bound<=min(sep,refined)+Fraction(12,U)
    assert gains
    print(ps,len(data),'nested pairs,',len(data)*(len(data)+1)//2,'cases,',gains,'improvements')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Assertions required')
    check([3,5,7])
    check([11,13,17])
    check([997,1009,1013])
