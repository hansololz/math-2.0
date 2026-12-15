"""Independent five- and six-run calculations with no modular high-block sieve.
Use only the length, threshold and total numerator projection rules.
"""
from functools import cache
from math import isqrt,prod,gcd
from sympy import factorint
from time import monotonic
from collections import Counter
import os


@cache
def isprime(p):
    if p<2:return False
    if p<=1000000:
        return all(p%u for u in range(2,isqrt(p)+1))
    # Find a single primitive root for p via a complete factorization of p-1.
    divisors=decompose(p-1)
    for a in range(2,2000):
        if pow(a,p-1,p)==1 and all(pow(a,(p-1)//q,p)!=1 for q in divisors):return True
    return False


@cache
def decompose(n):
    assert n>=1
    result={int(q):int(v) for q,v in factorint(n).items()}
    assert prod(q**v for q,v in result.items())==n
    assert all(v>=1 and isprime(q) for q,v in result.items())
    return result


def inputs(m,k=5):
    assert k in (5,6)
    size=108 if k==5 else 729
    for p in range(2,(2*m)**(k-2)+1):
        if m%p==0 or not isprime(p):continue
        def down(t):
            h=1
            while h*p<=t:h*=p
            return h
        c=down(2*m)
        d=down(4*m*m*c)
        h=down(8*m**3*c*d)
        # The parity balance forces the last two caps to agree.
        caps=[c,d,h,h] if k==5 else [c,d,h]+[down(16*m**4*c*d*h)]*2
        q=p
        while size*(m*q-1)<m**(k-1)*prod(caps):
            for r in [m*q-1,m*q+1]:
                b=min(m*q,r)
                if b<=100000:continue
                if size*r>=m**(k-1)*prod(min(q,x) for x in caps):continue
                yield b,p,q,r
            q*=p


def scaled(pairs,other):
    w=[other]
    for t,a in pairs:
        # Include all exponents [-a,a], with an extra shift a.
        v=w.copy()
        for j in range(2*a):
            v=[x*t for x in v]
            w.extend(v)
    return sorted(w)


def matches(b,left,right):
    A=prod(p**a for p,a in left)
    C=prod(p**a for p,a in right)
    u=scaled(left,C)
    v=scaled(right,A)
    j=0
    for x in u:
        while j<len(v) and v[j]*(b+1)<=x*b:j+=1
        k=j
        while k<len(v) and v[k]<x:
            yield x,v[k]
            k+=1


def audit(b,fs,limit,length=5):
    groups=[[],[]]
    sizes=[1,1]
    for p,e in sorted(fs.items(),key=lambda pair:(pair[1],pair[0]),reverse=True):
        a=e*(length-2 if 2*p**(e+1)>3*b+1 else length-1)
        side=int(sizes[0]>sizes[1])
        sizes[side]*=2*a+1
        groups[side].append((p,a))
    assert max(sizes)<=limit,(b,sizes)
    n=b*(b+1)
    hits=0
    for u,v in matches(b,*groups):
        assert v<u and u*b<v*(b+1)
        hits+=1
        defect=n**2*(u-v)**2
        s=isqrt(defect//(u*v))
        if not 1<=s<=b-2:continue
        if not 0<12*(defect-u*v*s*s)<u*v:continue
        # Keep a weaker growth bound that omits length.
        x,y=u-v,u+v
        if 2*n*x*(3*y*y+x*x)<=3*s*y**3:
            raise ArithmeticError(('unexcluded',b,s,u,v))
    return hits,prod(sizes)


def main():
    assert __debug__
    small=int(os.getenv('BF_FROM','3'))
    large=int(os.environ['BF_AUDIT5'])
    k=int(os.getenv('BF_LENGTH','5'))
    assert k in (5,6)
    assert 3<=small<=large
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    limit=int(os.getenv('BF_ITEMS','3000000'))
    w=list(matches(7,[(2,2),(7,1)],[(3,2),(5,1)]))
    assert len(w)==4
    print('Control',w,flush=True)
    total=Counter()
    for m in range(small,large+1):
        t0=monotonic()
        st=Counter()
        for b,p,q,r in inputs(m,k):
            if monotonic()>stop:raise TimeoutError((m,b,p,q))
            st['cases']+=1
            # These two factorizations have disjoint bases.
            f=decompose(m*q)|decompose(r)
            assert prod(a**e for a,e in f.items())==b*(b+1)
            if any(a**e>=b for a,e in f.items()):continue
            if any(a>(2*((r if r%a==0 else m*q)//a**e))**(k-2) for a,e in f.items()):continue
            st['searched']+=1
            count,num=audit(b,f,limit,k)
            st['near']+=count
            st['vectors']+=num
        total.update(st)
        print('Checked',m,dict(st),round(monotonic()-t0,3),flush=True)
    print('Completed five' if k==5 else 'Completed six',small,large,dict(total),round(monotonic()-start,3),flush=True)
