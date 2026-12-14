"""Control for the constructive part of words.md at W=231(211)^5.
Use explicit terminal residues from word_audit.txt. Check every actual gcd.
"""
from math import gcd
from sympy import Matrix,primerange
from sympy.ntheory.modular import crt
from word_audit import W,replay
from random import Random

def lattice(k):
    J=Matrix([[25110,-17229,23654],[-15182,10417,-14312],[0,0,1]])**k
    a,b=tuple(map(int,J[:2,0])),tuple(map(int,J[:2,1]))
    # Euclidean reduction without floating point.
    norm=lambda v:v[0]**2+v[1]**2
    while True:
        if norm(a)>norm(b):a,b=b,a
        q=(2*(a[0]*b[0]+a[1]*b[1])+norm(a))//(2*norm(a))
        u=b[0]-q*a[0],b[1]-q*a[1]
        if norm(u)>=norm(b):break
        b=u
    assert abs(a[0]*b[1]-a[1]*b[0])==192**k
    return J,a,b

def witness(k,cutoff):
    J,a,b=lattice(k)
    prescribed={4:(0,0),9:(2,0),13:(0,9),151:(0,14)}
    for p in primerange(5,cutoff+1):
        if p not in prescribed:
            prescribed[p]=tuple(v*pow(1963,-1,p)%p for v in (-11188,-13610))
    r,M=crt(list(prescribed),[v[0] for v in prescribed.values()])
    s,N=crt(list(prescribed),[v[1] for v in prescribed.values()])
    assert M==N
    M=int(M)
    # Translate the initial class to a small parallelogram around zero.
    x,y,_=map(int,J*Matrix([r,s,1]))
    det=(a[0]*b[1]-a[1]*b[0])*M
    i=(x*b[1]-y*b[0])//det
    j=(y*a[0]-x*a[1])//det
    x-=M*(i*a[0]+j*b[0])
    y-=M*(i*a[1]+j*b[1])
    rng=Random(192*k)
    for t in range(1,5001):
        i,j=rng.randrange(-15,16),rng.randrange(-15,16)
        X=x+M*(i*a[0]+j*b[0])
        Y=y+M*(i*a[1]+j*b[1])
        if min(X,Y)<=0:continue
        u,v=X,Y
        for g in map(int,W*k):
            if gcd(u,v)!=g:break
            u,v=v,g+u//g+v//g
        else:
            assert (u,v)==replay(X,Y,W,k)
            assert (u%M,v%M)==(r,s)
            for block in range(k):
                assert (X%2,Y%2,X%3,Y%3)==(0,0,2,0)
                X,Y=replay(X,Y,W,1)
            print(k,cutoff,t,x+M*(i*a[0]+j*b[0]),y+M*(i*a[1]+j*b[1]),flush=True)
            return
    raise ValueError('control exhausted',k,cutoff)

if __name__=='__main__':
    assert __debug__
    for k,cutoff in [(2,13),(10,41),(30,97),(60,197),(120,373)]:
        witness(k,cutoff)
