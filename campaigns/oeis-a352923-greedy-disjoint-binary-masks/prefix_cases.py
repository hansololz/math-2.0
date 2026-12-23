"""Finite control for the projection and weighted inequalities in Prefixes.md.
Use only extracted successors, no generated support lines. Fractions are exact.
"""
from escapes import data
from fractions import Fraction as Q
from collections import Counter
from itertools import product
from sys import argv
from time import perf_counter
from audit import profiles

def check(n,f,t):
    M=(1<<n)-1
    xq=[f[M-x]>>n for x in range(M+1)]
    xy=[f[M-x]&M for x in range(M+1)]
    assert sum(q>=t for q in xq)<=2
    for x,(q,y) in enumerate(zip(xq,xy)):
        assert y&x==y
        if y<x:assert xq[y]>q
        k=y
        while k:
            bit=k&-k
            assert xq[y-bit]>q
            k-=bit
    W={}
    for k in range(n+1):
        b=Counter(xq[:1<<k])
        for q in range(-2,t+1):W[q,k]=sum(c for v,c in b.items() if v>=q)
    def w(q,k):
        if q>t:return 0
        return W[q,min(k,n)]
    total=0
    for k in range(n+2):
        for q in range(-1,t+1):
            total+=1
            if q<t:
                D=Counter(x>>k for x in range(min(M+1,16<<k)) if xq[x]>q)
                C=Counter(xy[x]>>k for x in range(min(M+1,16<<k)) if xq[x]==q)
                for a in C:
                    for j in range(a):
                        if j&a==j:assert C[a]<=D[j]
                assert w(q,k+3)<=sum(C[j] for j in range(3))+2*D[0]+2*D[1]+4*D[2]
                assert w(q,k+3)<=sum(C[j] for j in range(4))+2*w(q+1,k+2)
                assert w(q,k+4)<=sum(C[j] for j in range(8))+2*w(q+1,k+3)
                assert w(q,k+1)<=C[0]+2*D[0]
            for l in [3,4,6,11]:
                def E(p,h):
                    if p<0 or p>t:return 0
                    if p==t:return 2
                    # floor of 2^((min(h,n)+1) H_2(1/(l-1))) by integer roots
                    d=min(h,n)+1
                    lo=0
                    hi=1<<d
                    while lo<hi:
                        a=(lo+hi+1)//2
                        if a**(l-1)*(l-2)**((l-2)*d)<=(l-1)**((l-1)*d):lo=a
                        else:hi=a-1
                    return min(lo,w(p,h+4))
                e=E(q,k);a=E(q+1,k);b=E(q+1,k+1)
                if q<t:
                    assert all(C[j]<=(l-2)*D[j]+e for j in C)
                assert w(q,k+1)<=l*w(q+1,k)+e
                assert w(q,k+3)+2*w(q+1,k+1)<=(l+1)*(l+2)*w(q+2,k)+3*e+(l+2)*a
                assert w(q,k+3)+w(q+1,k+1)<=2*w(q+1,k+2)+(l*l-1)*w(q+2,k)+3*e+(l-1)*a
                assert w(q,k+4)+w(q+1,k+1)+w(q+1,k+2)<=2*w(q+1,k+3)+(l-1)*(l+2)*w(q+2,k)+(l+1)*w(q+2,k+1)+4*e+(l-1)*a+b
    # Direct test of the shifts, including negative q and the k tail.
    r,u=Q(5,4),Q(7,3)
    def finite(j,h):
        def layer(q):
            if q>t:return 0
            z=sum(w(q,k+h)/r**k for k in range(n))
            return z+w(q,n)/r**(n-1)/(r-1)
        return sum(u**q*layer(q+j) for q in range(-2,t+1))+layer(0)*u**(-2)/(u-1)
    z=finite(0,0)
    for j,h in product(range(3),range(5)):
        e=sum(sum(w(q,k)/r**k for k in range(h))*u**q for q in range(t+1))
        e+=sum(w(0,k)/r**k for k in range(h))/(u-1)
        assert finite(j,h)==r**h/u**j*(z-e)
    return total

if __name__=='__main__':
    start=perf_counter()
    end=int(argv[1]);assert 2<=end<=18
    f=data(end)
    p=profiles('b')[0]
    cnt=0
    for n in range(2,end+1):
        for t in (p[n]['m'],p[n]['p']):
            cnt+=check(n,f,t)
        print(n,cnt,round(perf_counter()-start,2),flush=True)
        assert perf_counter()-start<240
