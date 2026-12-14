"""Illustrate the applicability of several sufficient hypotheses."""
from array import array
from collections import Counter
from math import isqrt
from os import getenv
from time import monotonic


def factors(n,spf):
    while n>1:
        p=spf[n] or n
        q=p
        n//=p
        while n%p==0:
            n//=p
            q*=p
        yield p,q


def classify(b,items):
    if any(m<=2 for _,m in items):
        return 'prime or twice power'
    if any(m<=12 and p>(2*m)**(2*(m-1)) for p,m in items):
        return 'large base all lengths'
    if any(m==3 and p>=7 for p,m in items):
        return 'three times (Python)'
    if any(m*b>(2*m)**15 for p,m in items):
        return 'length bound, four'
    if any(p>4*m*m for p,m in items):
        return 'base bound, four'
    if sum(2*p*p>3*b+1 for p,m in items)>=2:
        return 'two primes, four'
    return 'remaining'


def main():
    assert __debug__
    limit=int(getenv('BF_COVER'))
    assert 100<=limit<=10000000
    start=monotonic()
    spf=array('I',[0])*(limit+2)
    for i in range(2,isqrt(limit+1)+1):
        if not spf[i]:
            for j in range(i*i,limit+2,i):
                if not spf[j]:
                    spf[j]=i
    assert list(factors(72,spf))==[(2,8),(3,9)]
    counts=Counter()
    examples={}
    prev=[]
    for b in range(1,limit+1):
        cur=[(p,(b+1)//q) for p,q in factors(b+1,spf)]
        group=classify(b,prev+cur)
        counts[group]+=1
        if counts[group]<=10:
            examples.setdefault(group,[]).append(b)
        prev=cur
        if b in {100,1000,10000,100000,limit}:
            print('B through',b,dict(counts),'sec',round(monotonic()-start,2),flush=True)
    for key,values in examples.items():
        print(key,values)
