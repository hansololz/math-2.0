"""Vary tie breaking only. None of the alternative paths is the OEIS sequence."""
import random
from collections import Counter

def options(B,S,x):
    # First possible compatible block. Its largest allowed low mask
    # has to be missing. Enumerate minimal missing masks in that block.
    M=B-1
    a=M&~x
    k=0
    while (k&x) or k+a in S:k+=B
    y=0
    while k+y in S:y=(y-a)&a
    return y+k,a,k

def path(n,seed,mode,trace=False):
    B=1<<n
    M=B-1
    rand=random.Random(seed)
    A=set()
    moves=[]
    f={}
    x=0
    P=B
    worst=(B,0)
    ex=0
    h=[0]*B
    while len(A)<40*B:
        assert x not in A
        q,d=divmod(x,B)
        if q==0:
            worst=min(worst,(P,len(A)))
            if x==M:
                assert P==1<<h[0]
                return prev//B,h[0],worst,ex,moves
            P-=1<<h[M-d]
        A.add(x)
        if M-d not in A and h[d]==q:
            while h[d]*B+d in A:h[d]+=1
            P+=(1<<h[d])-(1<<q)
        z,a,k=options(B,A,x)
        if k and q and mode:
            # Enforce exact successor monotonicity when mode >=2.
            bits=x
            lb=0
            while bits:
                b=bits&-bits
                lb=max(lb,f[x-b])
                bits-=b
            candidates=[]
            y=a
            while True:
                u=k+y
                if u not in A and (mode==1 or u>lb):
                    t=u
                    while t and (u-(t&-t)) in A:t&=t-1
                    if not t:
                        candidates.append(u)
                if y==0:break
                y=(y-1)&a
            assert candidates,(n,seed,len(A),x,z,lb)
            v=rand.choice(candidates)
        else:
            v=z
        if v!=z:
            ex+=1
            if trace:moves.append((len(A)-1,x,z,v))
        f[x]=v
        prev,x=x,v
    raise ValueError((n,seed))

if __name__=='__main__':
    for n in range(3,10):
        for mode in [1,2]:
            results=Counter()
            for seed in range(100):
                try:m,p,low,ex,_=path(n,seed,mode)
                except AssertionError:
                    results['dead']+=1
                    continue
                results['lost']+=low[0]<(1<<n)
                results['weak']+=p<n
                results['root']+=max(m,p)<n
            print(n,mode,dict(results))
