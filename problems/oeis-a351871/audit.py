from itertools import combinations
from math import gcd,lcm
from collections import Counter
def poly(G):
    # 0 encodes infinity. Path independent sets via exclude/include vertex zero.
    def path(left,right):
        a=b=1
        for i in range(left,right):
            g=G[i]
            if g:a,b=b,b+g*a
            else:a,b=0,a
        return b
    P=1
    for g in G:P*=g or 1
    if len(G)==1:return P-(2 if G[0] else 0)
    S=path(2,len(G)-1)*(G[0] or 1) if G[1] and G[-1] else 0
    if G[0]:S+=path(1,len(G))
    return P-S+((-1)**len(G) if all(G) else 0)
def walk(G,free,m):
    if poly(G)<=0:return
    if len(free)==1:
        k=free[0]
        slope=poly(G)
        G[k]=1
        t,r=divmod(slope-poly(G),slope)
        if not r and t>=m:
            G[k]=t
            yield tuple(G)
        G[k]=0
        return
    while True:
        for k in free:G[k]=m
        s=poly(G)
        if s==0:yield tuple(G)
        for k in free:G[k]=0
        if s>=0:return
        for n in range(1,len(free)):
            for sub in combinations(free,n):
                if not G[0] and 0 not in sub:continue
                for k in sub:G[k]=m
                yield from walk(G,[k for k in free if k not in sub],m+1)
                for k in sub:G[k]=0
        m+=1
def inverse(G):
    a,b,c,d,u,v=1,0,0,1,0,0
    for g in G:
        a,b,c,d,u,v=b-a,a*g,d-c,c*g,u-a*g*g,v-c*g*g
    assert (1-a)*(1-d)==b*c
    x,y=b,1-a
    h=gcd(x,y)*(1 if x>0 else -1)
    x,y=x//h,y//h
    assert min(x,y)>0
    # left-null (c,1-a)
    return divmod(-c*u-(1-a)*v,c*x+(1-a)*y)
if __name__=='__main__':
    for p in range(1,11):
        counts=Counter()
        for G in walk([0]*p,list(range(p)),1):
            if any(G>=G[i:]+G[:i] for i in range(1,p)):continue
            counts[0]+=1
            D,r=inverse(G)
            if not r:
                counts[1]+=1
                assert D>0 and D%lcm(*G),(G,D)
        print(p,counts,flush=True)

