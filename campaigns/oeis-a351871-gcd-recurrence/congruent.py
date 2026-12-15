from math import gcd
from functools import lru_cache
from boxes import poss,box
@lru_cache(maxsize=50000)
def legal(p,L):
    for r in range(p):
        x,y=0,r
        for g in L:
            if not (x or y):break
            x,y=y,(g+(x+y)*pow(g,-1,p))%p
        else:
            if not (x or y):return True
    return False
def ok(G):
    for i,x in enumerate(G):
        if not x:continue
        y=G[i-1]
        if y:
            q=gcd(x,y)
            if gcd(q,x//q)!=1:return False
        if x==1:continue
        for p in (3,5,7,11):
            if x%p:continue
            j=i-1
            while G[j]%p:j-=1
            if G[j] and not legal(p,G[j+1:i]):return False
    return True
def oddparts(G,t=3,j=0):
    if not poss(G):return
    n=G.count(0)
    if n==1:
        yield None,G,t
        return
    while True:
        v=box(G,t,t)
        if v and (v[0]*v[1]<=500 or ((n==2 or t>=33) and v[0]*v[1]<=4*prod2(box(G,2*t,2*t)))):
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:
                gg=G[:i]+(t,)+G[i+1:]
                if ok(gg):yield from oddparts(gg,t,i)
        t+=2
        j=0
def prod2(v):return v[0]*v[1]
