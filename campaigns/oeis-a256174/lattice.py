"""Exact short-vector enumeration for the rational multiplier sieve."""
from fractions import Fraction as F
from functools import lru_cache
from math import isqrt, prod
from time import monotonic

from sympy import Matrix

SCALE=2**56


def log_atanh(t,steps=24):
    # 0 <= t <= 1/3, evaluates log((1+t)/(1-t)).
    assert 0<=t<=F(1,3)
    lo=2*sum(t**j/j for j in range(1,2*steps,2))
    return lo,lo+2*t**(2*steps+1)/((2*steps+1)*(1-t*t))


@lru_cache(None)
def log_floor(p):
    """Return an integer L with L <= SCALE log p < L+2."""
    shift=p.bit_length()-1
    q=2**shift
    a,b=log_atanh(F(1,3))
    c,d=log_atanh(F(p-q,p+q))
    L=(shift*a+c)*SCALE//1
    assert (shift*b+d)*SCALE<L+2
    return L


def gram(rows):
    """Return scaled upper triangle and leading Gram minors (Bareiss)."""
    n=len(rows)
    g=[[sum(x*y for x,y in zip(u,v)) for v in rows] for u in rows]
    dets=[1]
    for i in range(n):
        d=g[i][i]
        assert d>0
        for j in range(i+1,n):
            for k in range(j,n):
                x=g[j][k]*d-g[i][j]*g[i][k]
                assert x%dets[-1]==0
                g[j][k]=x//dets[-1]
        dets.append(d)
    return g,dets


def reduce_basis(rows):
    """Only the verified unimodular change is needed, not LLL quality."""
    M=Matrix(rows)
    B,U=M.lll_transform()
    assert U*M==B and abs(U.det())==1
    return [[int(x) for x in row] for row in B.tolist()],[
        [int(x) for x in row] for row in U.tolist()]


def ball(rows,r2,stats,stop):
    """Yield original coefficient vectors with squared norm <= r2."""
    reduced,U=reduce_basis(rows)
    g,D=gram(reduced)
    n=len(rows)
    coeff=[0]*n
    def recurse(i,remaining):
        stats['branches']+=1
        if not stats['branches']%8192 and monotonic()>stop:
            raise TimeoutError('lattice search incomplete')
        offset=sum(g[i][j]*coeff[j] for j in range(i+1,n))
        num=remaining*D[i]
        rad=isqrt(num)
        den=D[i+1]
        lo=-((rad+offset)//den)
        hi=(rad-offset)//den
        if i==0:
            if lo>hi:
                return
            origin=[sum(coeff[j]*U[j][k] for j in range(1,n)) for k in range(n)]
            for a in range(lo,hi+1):
                stats['leaves']+=1
                yield tuple(x+a*y for x,y in zip(origin,U[0]))
            return
        for a in range(lo,hi+1):
            coeff[i]=a
            rest=num-(den*a+offset)**2
            assert rest>=0 and rest%den==0
            yield from recurse(i-1,rest//den)
    yield from recurse(n-1,r2*D[n])


def log_enclosure(N,hi,primes,caps):
    """N log L in [s-s^3/(24N^2),s], with 1<=s<=hi."""
    assert 0<hi<N and len(primes)==len(caps) and min(caps)>0
    H=48*N**2
    C=hi**2
    R=C*hi*SCALE+H*N*2*sum(caps)
    widths=tuple(caps)+(hi,)
    steps=[R//w for w in widths]
    assert min(steps)>0
    logs=[H*N*log_floor(p) for p in primes]+[(C-H)*SCALE]
    rows=[[a*int(i==j) for j in range(len(widths))]+[logs[i]]
          for i,a in enumerate(steps)]
    return rows,(len(widths)+1)*R**2


def spectral(N,s,u,v):
    if u<=v or N*(u-v)//v!=s:
        return False
    E=N*N*(u-v)**2-s*s*u*v
    return E>=0 and 12*(30*N*N-s*s)*E<=30*s**4*u*v


def candidates(N,hi,primes,caps,stats,stop):
    rows,r2=log_enclosure(N,hi,primes,caps)
    for z in ball(rows,r2,stats,stop):
        s=z[-1]
        if not 0<s<=hi or any(abs(a)>m for a,m in zip(z,caps)):
            continue
        approx=sum(a*log_floor(p) for a,p in zip(z,primes))*N-SCALE*s
        slack=2*N*sum(caps)
        if approx>slack or (approx+slack)*(24*N*N)<-SCALE*s**3:
            continue
        stats['window']+=1
        u=prod(p**a for p,a in zip(primes,z) if a>0)
        v=prod(p**(-a) for p,a in zip(primes,z) if a<0)
        if spectral(N,s,u,v):
            stats['spectral']+=1
            yield s,u,v,z[:-1]
