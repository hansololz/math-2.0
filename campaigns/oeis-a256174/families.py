"""Fixed length with a bounded prime-power cofactor. Generate candidate inputs
using the threshold theorem. Search exact multipliers by two integer lists.
"""
from math import prod,gcd,isqrt
from functools import lru_cache
from itertools import product
from time import monotonic
from bisect import bisect_right
from collections import Counter
from pathlib import Path
import os,json
from sympy import factorint

@lru_cache(None)
def certified(n):
    if n<2:return False
    if n<10000:return not any(n%j==0 for j in range(2,isqrt(n)+1))
    for p in split(n-1):
        for a in range(2,300):
            if pow(a,n-1,n)==1 and pow(a,(n-1)//p,n)!=1:break
        else:raise ValueError(('prime certificate',n,p))
    return True


@lru_cache(None)
def split(n):
    assert n>=1
    f={int(p):int(e) for p,e in factorint(n).items()}
    assert prod(p**e for p,e in f.items())==n and all(e>=1 and certified(p) for p,e in f.items())
    return f


def primes(n):
    ok=bytearray([1])*(n+1)
    for p in range(2,n+1):
        if ok[p]:
            yield p
            for j in range(p*p,n+1,p):ok[j]=0


def grid(m,p,k,q=None,h=1):
    # At every non-largest index, a denominator above 1 is bounded by
    # the product of the previous costs. The largest is repeated.
    y=1
    ans=[1]
    for j in range(1,k-1):
        y*=2*m*ans[-1]
        t=ans[-1]
        while j>=h and t*p<=y and (not q or t*p<=q):t*=p
        ans.append(t)
    ans.append(ans[-1])
    return ans


@lru_cache(None)
def possible(m,k):
    # Include all possible prime divisors of a vanishing block.
    minima={}
    for h in range(1,k-1):
        for w in product(range(1,m),repeat=h):
            if sum(w[::2])>=m or sum(w[1::2])>=m:continue
            a,b=1,0
            for r in w:a,b=a*r+b*m,a*m
            for v in (a,a-b,a+b):
                assert v
                for p in split(abs(v)):
                    minima.setdefault(p,h)
    return minima


def cases(m,k,start,patterns=True):
    pivot=(k//2)**(k//2)*((k+1)//2)**((k+1)//2)
    if patterns:
        assert start*m*pivot>=m**k
        mapping=possible(m,k)
    else:
        mapping={p:1 for p in primes((2*m)**(k-2))}
    for p,h in sorted(mapping.items()):
        if m%p==0:continue
        upper=prod(grid(m,p,k,h=h))*m**k
        q=p
        while m*(m*q-1)*pivot<upper:
            cap=m**k*prod(grid(m,p,k,q,h))
            for sign in (1,-1):
                b=m*q-(sign<0)
                if b>=start and m*(m*q+sign)*pivot<cap:
                    yield b,p,q,sign
            q*=p


def lengths(f,b,k):
    total=sum((p**e-1)*(1+(2*p**(e+1)>3*b+1)) for p,e in f.items())
    if (total+k)>2*(b+1-k//2) or any(p**e>=b for p,e in f.items()):return None
    widths=[(p,e*(k-1-(2*p**(e+1)>3*b+1))) for p,e in f.items()]
    left=[];right=[]
    l=1;r=1
    for p,h in sorted(widths,key=lambda x:-x[1]):
        if l<=r:
            left.append((p,h));l*=2*h+1
        else:
            right.append((p,h));r*=2*h+1
    if l>r:return right,left,r,l
    return left,right,l,r


def candidates(b,p,q,m,sign,k):
    other=m*q+sign
    fs={p:qpower(q,p),**split(m),**split(other)}
    assert prod(t**e for t,e in fs.items())==b*(b+1)
    for t,e in fs.items():
        mul=other//t**e if other%t==0 else (m*q)//t**e
        if mul==1 or t>(2*mul)**(k-2):return None
    return lengths(fs,b,k)


def qpower(q,p):
    i=0
    while q>1:
        assert not q%p
        q//=p;i+=1
    return i


def entries(pairs):
    seq=[1]
    for p,h in pairs:
        seq=[j*power for power in [p**i for i in range(2*h+1)] for j in seq]
    return seq


def check_multiplier(b,k,left,right,stop):
    # The targets are products of two integer factors divided by a constant C.
    C=prod(p**e for p,e in left+right)
    n=b*(b+1)
    lhs=entries(left)
    rhs=sorted(entries(right))
    num=0
    for i,x in enumerate(lhs):
        if i%8192==0 and monotonic()>stop:raise TimeoutError(b)
        lower=bisect_right(rhs,C//x)
        upper=bisect_right(rhs,(C*(b+1)-1)//(b*x),lo=lower)
        for j in range(lower,upper):
            y=x*rhs[j]
            assert C<y and b*y<C*(b+1)
            num+=1
            F=(n*(y-C))**2
            E=C*y
            s=isqrt(F//E)
            if not (0<s<b and 2*s+k<=2*b+2 and 0<12*(F-E*s*s)<E):continue
            # length_growth
            if 2*n*(3*k*k*(y-C)*(y+C)**2+(k*k+2)*(y-C)**3)>3*s*k*k*(y+C)**3:continue
            raise ValueError(('possible',b,k,s,y,C))
    return num

def controls():
    # Recover a known admissible vector under cap eight and check a small
    # pair-product rectangle both by sorting and direct iteration.
    known={2:-2,3:-6,5:-5,7:-2,11:7,23:1}
    fs=split(230*231)
    left,right,sz,more=lengths(fs,230,8)
    assert all(-h<=known[p]<=h for p,h in left+right)
    C=prod(p**h for p,h in left+right)
    u=prod(p**(known[p]+h) for p,h in left+right)
    q=230*231
    assert C<u and 230*u<231*C
    assert 0<12*((q*(u-C))**2-C*u*201**2)<C*u
    sides=[[(2,2),(7,1)],[(3,2),(5,1)]]
    a,b=map(entries,sides)
    c=prod(p**h for p,h in sum(sides,[]))
    b.sort()
    found=[]
    for x in a:
        for y in b[bisect_right(b,c//x):bisect_right(b,(8*c-1)//(7*x))]:
            found.append((x,y))
    assert found==[(x,y) for x in a for y in b if c<x*y and 7*x*y<8*c] and found
    return len(found)


def main():
    assert __debug__
    t0=monotonic()
    stop=t0+int(os.getenv('BF_SEC','240'))
    k=int(os.getenv('BF_LENGTH','5'))
    small=int(os.getenv('BF_FROM','3'))
    big=int(os.environ['BF_FAMILY'])
    patterns=os.getenv('BF_POLY','1')=='1'
    limit=int(os.getenv('BF_ITEMS','3000000'))
    print('Control',controls(),flush=True)
    assert 5<=k<=11 and 3<=small<=big
    tot=Counter()
    for m in range(small,big+1):
        stats=Counter()
        tm=monotonic()
        key=0
        peak=0
        for b,p,q,sg in cases(m,k,100001,patterns):
            if monotonic()>stop:raise TimeoutError((m,b,p,q))
            stats['inputs']+=1
            dims=candidates(b,p,q,m,sg,k)
            if dims is None:continue
            left,right,sz,more=dims
            peak=max(peak,more)
            stats['searched']+=1
            stats['vectors']+=sz*more
            stats['entries']+=sz+more
            key+=b
            if more>limit:raise MemoryError((m,b,p,q,left,right,sz,more))
            stats['near']+=check_multiplier(b,k,left,right,stop)
        tot.update(stats)
        print('Passed',k,m,dict(stats),'largest',peak,'checksum',key,'seconds',round(monotonic()-tm,3),flush=True)
    print('Completed family',small,big,k,patterns,dict(tot),round(monotonic()-t0,3),flush=True)
