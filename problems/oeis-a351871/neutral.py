from math import gcd
from collections import Counter
from drift import test
import drift

def mat(G,t):
    a,b,c,d=1,0,0,1
    Q=1
    for h in G:
        g=h or t
        Q*=g
        a,b,c,d=c*g,d*g,a+c,b+d
    return a,b,c,d,Q
def sign(G,t):
    a,b,c,d,Q=mat(G,t)
    return Q-a-d+(-1)**len(G)
def possible(G):
    # Numerator trace leading term for infinite remaining denominators
    a,b,c,d=1,0,0,1
    Q=1
    for g in G:
        if g:
            Q*=g
            a,b,c,d=c*g,d*g,a+c,b+d
        else:a,b,c,d=c,d,0,0
    return Q>a+d
def generate(G,m=1,j=-1):
    if not possible(G):return
    n=G.count(0)
    if n==1:
        s=sign(G,0)
        t=sign(G,1)-s
        if -s%t==0 and -s//t>=m:
            k=G.index(0)
            if -s//t==m and k<=j:return
            yield tuple(g or -s//t for g in G)
        return
    while True:
        s=sign(G,m)
        if s>0:return
        if s==0:
            if all(g or k>j for k,g in enumerate(G)):
                yield tuple(g or m for g in G)
            return
        for k,g in enumerate(G):
            if not g and k>j:
                yield from generate(G[:k]+(m,)+G[k+1:],m,k)
        m+=1
        j=-1
def enumerate_period(p):
    drift.stats=Counter()
    largest=0
    for G in generate((0,)*p):
        if any(G[i:]+G[:i]<=G for i in range(1,p)):continue
        a,b,c,d,Q=mat(G,1)
        h=gcd(b,Q-a)
        x,y=b//h,(Q-a)//h
        w=[]
        for g in G:
            w.append(x)
            assert (x+y)%g==0
            x,y=y,(x+y)//g
        assert (x,y)==(b//h,(Q-a)//h)
        largest=max(largest,max(G))
        test(tuple(w))
    print(p,largest,drift.stats,flush=True)
if __name__=='__main__':
    for p in range(1,8):enumerate_period(p)
