"""Rigorous upper bound on weighted powers of the return matrix.
A and B are explicit rational weight ceilings with denominator 10^6.
"""
from math import gcd
def rows(m):
    a,b=pow(2,-1,m),pow(3,-1,m)
    def image(i):
        x,y=divmod(i,m)
        if gcd(x,y,m)!=1:return -1,-1
        z=(2+a*(x+y))%m
        w=(1+y+z)%m
        u=(3+b*(z+w))%m
        if any(gcd(h,k,m)>1 for h,k in ((y,z),(z,w),(w,u))):return -1,-1
        i=w*m+u
        Z=(2+a*(w+u))%m
        W=(1+u+Z)%m
        U=(1+Z+W)%m
        if any(gcd(h,k,m)>1 for h,k in ((u,Z),(Z,W),(W,U))):return i,-1
        return i,W*m+U
    return [image(i) for i in range(m*m)]

def weights(p,q):
    d=10**6
    def ceilroot(n):
        l=0;r=d
        while r>l+1:
            h=(l+r)//2
            if h**q*n**p>=d**q:r=h
            else:l=h
        assert r**q*n**p>=d**q
        return r
    return ceilroot(6),ceilroot(12),d

def verify(m,p,q,steps):
    A,B,d=weights(p,q)
    adj=rows(m)
    C=10**12
    v=[C]*(m*m)+[0]
    print('params',m,p,q,A,B,d,flush=True)
    for n in range(1,steps+1):
        v=[(A*v[i]+B*v[j]+d-1)//d for i,j in adj]+[0]
        if n%20==0 or max(v)<C:print(n,max(v),C,flush=True)
        if max(v)<C:return
    raise ValueError('inconclusive')
if __name__=='__main__':
    import sys
    assert __debug__
    verify(*map(int,sys.argv[1:]))
