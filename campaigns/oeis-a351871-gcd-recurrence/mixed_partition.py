from math import gcd
from functools import cache
from boxes import box,poss
@cache
def masks(p):
    S=[]
    for i in range(1,1<<p):
        E=[j for j in range(p) if (i>>j)&1]
        if all(b-a in (1,3) for a,b in zip(E,E[1:]+[p+E[0]])):
            S.append(i)
    return S
@cache
def compatible(p,even,odd):
    return any(not (m&odd) and (m&even)==even for m in masks(p))
def viable(G):
    n=len(G)
    even=odd=0
    for i,g in enumerate(G):
        if not g:continue
        if g%2:odd|=1<<i
        else:even|=1<<i
        h=G[i-1]
        if h:
            q=gcd(h,g)
            if gcd(g//q,q)!=1:return False
        if g%3==0:
            for s in (2,4):
                if G[i-s]%3==0 and G[i-s] and all(G[i-j]%3 for j in range(1,s)):return False
    return compatible(n,even,odd)
def partition(G,t=1,j=0,cap=500):
    if (t>1 and 1 not in G) or not viable(G) or not poss(G):return
    n=G.count(0)
    if n==1:
        yield None,G,t
        return
    while True:
        v=box(G,t,t)
        if v and (v[0]*v[1]<=cap or ((n==2 or t>=32) and v[0]*v[1]<=4*prod2(box(G,2*t,2*t)))):
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:yield from partition(G[:i]+(t,)+G[i+1:],t,i,cap)
        t+=1
        j=0
        if 1 not in G:return
def prod2(v):return v[0]*v[1]
