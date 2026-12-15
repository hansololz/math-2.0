"""Eliminate the smaller endpoint when the index C is prime."""
from sympy import symbols,factor,expand,cancel,Poly
from math import gcd
import os


def discr(c,g,e):
    H=c+g
    T=2*c+g
    S=c*(c**2+e)/g+e
    A=2*c*S-e*H
    D=A**2+4*c*S**3/T
    print('sign',e,'g',g,'D',factor(D),flush=True)
    print('A',factor(A),'B',factor(c*S**3/T))


def local(mod,control=False):
    # c odd, (c+1)j = k, 2mj = c²-c+2, H=c+2.
    # m^3+2cmk-H=c(c+1)^2*j^3/2 by k²=(2c+2)(m+pH).
    # Include the divided forms by lifting to 2*mod for even modulus.
    half=2 if mod%2==0 else 1
    out=set()
    for c in range(half*mod):
        t=c+1
        H=c+2
        F=(c*c-c+2)//2
        for j in range(mod):
            if not control and half==2 and (c%4!=3 or j%2!=0):continue
            k=t*j
            A=t*j*j
            if A%2: A+=mod
            for m in range(mod):
                if (m*j-F)%mod:continue
                if (m**3+2*c*m*k-H-c*k*(A//2))%mod:continue
                D=A//2-m
                d=gcd(H,mod)
                if D%d:continue
                p0=(D//d)*pow(H//d,-1,mod//d)%(mod//d)
                for p in range(p0,mod,mod//d):
                    if not control and gcd(p,mod)>1:continue
                    if not control and ((p-1)%gcd(mod,3) or (p+1)%gcd(mod,8)):continue
                    E=4*p*p*t-m*m
                    if (E*c*m-1-(p*c-m)*k)%mod:continue
                    out.add((c%mod,j,m,p))
    return out


def test_local(limit):
    for mod in (3,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,53,59,61,64,67,71,73,79,81,83,89,97,101,121,125,128,169,243,256):
        if mod>limit:return
        if mod<=13:assert (1,1,1,0) in local(mod,True)
        out=local(mod)
        if not out or mod<=9 or mod in (16,27,32,64,81,128,243,256):
            print('mod',mod,'count',len(out),'examples',sorted(out)[:3],flush=True)
        if not out:return


def special(limit):
    from math import isqrt
    t=symbols("t")
    c,H=t-1,t+1
    f=t*t-3*t+4
    A=c*t*f-H
    w=1+5*t-11*t*t
    v=-1-3*t+8*t*t
    p3=-1+4*t-19*t*t
    for r in (16*w*(w+A)-c*t*t*f**3,
              8*(v+w)-t*f*f, v**3-p3*H**3*w*w):
        q=cancel(r/t**3)
        print("residual",factor(q))
        assert Poly(q,t,domain="ZZ").as_expr()==q
    small=[]
    extra=[]
    assert limit>=750
    for t in range(2,limit+1,2):
        c=t-1
        F=(t*t-3*t+4)//2
        A=2*c*t*F-(t+1)
        D=A*A+2*c*t*t*F**3
        if isqrt(D)**2==D:
            small.append((t,(isqrt(D)-A)//2))
        for p in range(2,(t-1)//3+1):
            if 16*(p**3+1-4*t+19*t*t)%t**3==0:
                extra.append((t,p))
    print("square D",small[:8],len(small),"divisible",extra[:8],len(extra))
    assert small==[(2,1)] and not extra


def main():
    assert __debug__
    if os.getenv('BF_SPECIAL'):
        return special(int(os.environ['BF_SPECIAL']))
    if int(os.environ["BF_PRIME_GAP"])>1:
        return test_local(int(os.environ["BF_PRIME_GAP"]))
    c,g=symbols('c g')
    for e in (1,-1):
        discr(c,g,e)
    discr(c,2,1)
    discr(c,8,-1)
