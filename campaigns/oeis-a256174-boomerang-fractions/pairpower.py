"""Four-run cofactor experiments using two fixed scaled runs."""
from functools import lru_cache
from math import isqrt
from itertools import combinations
from collections import Counter
from time import monotonic
from endpoints import leastprime


sign=(-1,0,0,1)


def setup(M):
    sp=leastprime(3*M*M)
    @lru_cache(None)
    def powers(n):
        out=[]
        while n>1:
            p=sp[n]
            q=1
            while n%p==0:
                q*=p
                out.append((p,q))
                n//=p
        return out
    return powers


def seeds(m,powers,bound):
    # Arrange by the position i of one unit-denominator run. At most
    # one more run has denominator J strictly below D.
    assert bound>=2*m*m
    mind=bound//m
    for i in range(4):
        for u in range(1,(m-1)//(1+abs(sign[i]))+1):
            a=u+m*sign[i]
            for j in range(i+1,4):
                for v in range(1,(m-1)//(1+abs(sign[j]))+1):
                    R=a*(v+m*sign[j])+(j-i==1)*m*m
                    assert R
                    if abs(R)<=mind:
                        continue
                    for p,D in powers(abs(R)):
                        if D>mind and m%p:
                            yield p,D,i,j,u*D,v*D,1
            for p,J in powers(abs(a)):
                if not m%p:
                    continue
                # If separated, D divides a since v is a p-unit.
                for j in (i-1,i+1):
                    if not 0<=j<4:
                        continue
                    for v in range(1,(m*J-1)//(1+abs(sign[j]))+1):
                        if not v%p:
                            continue
                        R=a*(v+m*J*sign[j])+J*m*m
                        assert R
                        D=J*p
                        while R%D==0:
                            if D>mind:
                                yield p,D,i,j,u*D,v*(D//J),J
                            D*=p


def fill(i,j,a,b):
    # Two fixed runs, fill balance via r = constant + variable*slope.
    u=[0]*4
    v=[0]*4
    u[i],u[j]=a,b
    if (i-j)%2:
        u[i^2],u[j^2]=-a,-b
        v[i^2]=v[j^2]=1
    else:
        v[i^1],v[j^1]=1,-1
        u[j^1]=a+b
    return tuple(u),tuple(v)


def poly(w,N):
    a,x,y,b=w
    return (2*x*y-(x+b)**2)*N*N-x*y*((x-y)*N+a*b)


def roots(u,v,N):
    c=poly(u,N)
    f=poly(tuple(x+y for x,y in zip(u,v)),N)
    h=poly(tuple(x-y for x,y in zip(u,v)),N)
    a=(f+h)//2-c
    b=(f-h)//2
    if not a:
        assert c or b
        if b and not c%b:
            yield -c//b
        return
    disc=b*b-4*a*c
    if disc<0:
        return
    r=isqrt(disc)
    if r*r==disc:
        for y in {r,-r}:
            if not (y-b)%(2*a):
                yield (y-b)//(2*a)


def test(m,powers,bound,stats):
    for p,D,i,j,a,b,J in seeds(m,powers,bound):
        stats['seeds']+=1
        stats['maxD']=max(stats['maxD'],D)
        L=D*m
        if i%2==j%2 and not bound<a+b<L:
            continue
        u,v=fill(i,j,a,b)
        g=1
        while 13*g<L:
            for e in (1,-1):
                N=L*(1+e*L*g)
                stats['quadratics']+=1
                for t in roots(u,v,N):
                    stats['root']+=1
                    w=[x+t*y for x,y in zip(u,v)]
                    s=w[0]+w[2]
                    assert poly(w,N)==0 and w[1]+w[3]==s
                    if min(w)>0 and bound<s<L:
                        raise AssertionError(('solution?',m,p,D,g,N,w))
            g*=p


def controls():
    # Known exact zeros and reconstruction at each of the six placements.
    for s,x,y,N in [(117,91,75,-2730),(28,24,21,12),(12,8,9,12),(7,5,5,10)]:
        w=(s-y,x,y,s-x)
        for i,j in combinations(range(4),2):
            u,v=fill(i,j,w[i],w[j])
            assert any(tuple(a+t*b for a,b in zip(u,v))==w for t in roots(u,v,N))
    print('24 placement controls passed',flush=True)


def main():
    import os
    assert __debug__
    lo=int(os.getenv('BF_FROM','1'))
    hi=int(os.environ['BF_PAIRPOWER'])
    bound=int(os.getenv('BF_CUT','20000'))
    assert 1<=lo<=hi<=1000 and bound>=2*hi*hi
    controls()
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    stats=Counter()
    powers=setup(hi)
    for m in range(lo,hi+1):
        if monotonic()>stop:
            raise TimeoutError(('power pilot incomplete',m))
        test(m,powers,bound,stats)
        if m%10==0 or m==hi:
            print('m',lo,m,'scaled s above',bound,stats,round(monotonic()-start,2),flush=True)
