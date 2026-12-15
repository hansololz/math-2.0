"""Independent four-run index check by inversion of the limiting J(q)."""
from collections import Counter
from math import isqrt, sqrt
import os
from time import monotonic

Q=10**18


def pairs(limit):
    # Sieve a prime factor for every composite. Use a stack of residual integers.
    pf=list(range(limit+1))
    for p in range(2,isqrt(limit)+1):
        if pf[p]!=p:continue
        for d in range(p*p,limit+1,p):
            pf[d]=p
    for c in range(1,limit+1):
        stack=[(1,c)]
        n=c*c*c
        while stack:
            u,r=stack.pop()
            if u*u>=n:continue
            if r==1:
                yield c,u,n//u
                continue
            p=pf[r]
            k=1
            while r%p==0:
                r//=p
                k+=3
            for _ in range(k):
                stack.append((u,r))
                u*=p


def jbound(x,y,upper):
    # Bound Q^5 * J0(x/y) for q0=x/y. Q*t where t=w-2 is enclosed first.
    k=isqrt((2*x+8*y)*Q**2//y)
    assert k*k*y<=(2*x+8*y)*Q**2<(k+1)**2*y
    if upper:
        t=x*Q**2//(y*(3*Q+k))+1
        q=x*Q//y+1
    else:
        t=x*Q**2//(y*(3*Q+k+1))
        q=x*Q//y
    r=t+2*Q
    # Positive coefficients in t of t^4+8t^3+21t^2+20t+5 and 2t^3+10t^2+12t+2.
    return (q*(r**4-3*r*r*Q**2+Q**4)
           +Q**2*(2*r**3-2*r*r*Q-4*r*Q**2+2*Q**3))


def narrow(c,u,v,S):
    # Only the integer comparisons following this estimate certify exclusions.
    j=(u*u+v*v)/(c**3)
    left,right=0,16*c
    while left+1<right:
        mid=(left+right)//2
        q=mid**2/c
        w=2+q/(3+sqrt(2*q+8))
        value=q*(w**4-3*w*w+1)+2*w**3-2*w*w-4*w+2
        if value<j:left=mid
        else:right=mid
    B=S**2
    R=1
    while R**6*u<4*v:R*=2
    sz=isqrt(c*R*R)+1
    assert 7680*sz<=18*B
    E=min(352*c*c,96*c*R*R)
    L=B+min(500*c,250*sz)
    Z=(u*u+v*v)*Q**5
    # Eliminate all positive integers <= left by upper bounding J0 at left+delta.
    while left>0 and jbound((B*left+E)**2,B**2*c,True)*c**3*L>=Z*B:
        left-=1
    # Eliminate all integers >= right by lower bounding J0 at right-delta.
    while right*B<=E or jbound((B*right-E)**2,B**2*c,False)*c**3*B<=Z*L:
        right+=1
        assert right<=20*c+5
    return range(left+1,right)


def possible(c,u,v,e,p):
    for s in range(p):
        for x in range(p):
            for y in range(p):
                if (2*x*y-s*s-e)%p:continue
                a,b=s-y,s-x
                for n in range(p):
                    if (e*n*n-x*y*((x-y)*n+a*b))%p:continue
                    if (c*n*n-x*y*a*a*b*b)%p:continue
                    if (c-e*(a*b-(x-y)*n)-x*y*(x-y)**2)%p:continue
                    A=(n-a)**2-(n*n-x*(n-a))
                    D=n*n+y*(n+b)-(n+b)**2
                    if (c*c*A-a**4*u)%p or (c*c*D-b**4*v)%p:continue
                    return True
    return False


def main():
    assert __debug__
    limit=int(os.environ["BF_INV_GAP"])
    S=int(os.getenv("BF_SMALL_S","40000000"))
    assert S>=100 and 384*80*limit<=36*S*S
    mods=(3,4,5,7,8,9,11,13,16,17,19,23,25,29,31)
    for p in mods:
        assert possible(4,4,16,1,p)
    assert sorted(pairs(18))==[(c,i,c**3//i) for c in range(1,19)
        for i in range(1,isqrt(c**3)+1) if c**3%i==0 and i*i<c**3]
    # J0(1/2) is attained by u=243, v=1536, C=72.
    assert 6 in narrow(72,243,1536,40000000)
    start=monotonic()
    cnt=0
    tested=Counter()
    unresolved=[]
    for c,u,v in pairs(limit):
        cnt+=1
        for e in narrow(c,u,v,S):
            if isqrt(2*c)**2==2*c:
                tested['square']+=2
                continue
            for U,V,E in ((v,u,-e),(u,v,e)):
                for p in mods:
                    if not possible(c,U,V,E,p):
                        tested[p]+=1
                        break
                else:unresolved.append((c,U,V,E))
    print("inverse check",limit,S,cnt,dict(tested),"pending",len(unresolved),unresolved[:20],
          round(monotonic()-start,2))
    assert not unresolved
