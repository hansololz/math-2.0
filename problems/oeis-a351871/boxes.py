from math import gcd
from itertools import product
from functools import lru_cache
from collections import Counter

# Bound normalized states u=x/M via positive affine maps
# g fixed costs g/m, unknown costs 1, M>=m
def box(G,t,m):
    # unknown gcds >= t. Index 0 is M
    a,b,c,d,e,f,Q=1,0,0,1,0,0,1
    for i,g in enumerate(G):
        j=g or (t if i else m)
        z=g or m
        a,b,c,d,e,f,Q=c*j,d*j,a+c,b+d,f*j,e+f+z*j*Q,Q*j
    det=(Q-a)*(Q-d)-b*c
    if det<=0 or a>=Q:return None
    return ((Q-d)*e+b*f)//(m*det),(c*e+(Q-a)*f)//(m*det)

def poss(G):
    # remove all unknown reciprocals
    a,b,c,d,Q=1,0,0,1,1
    for g in G:
        if g:a,b,c,d,Q=c*g,d*g,a+c,b+d,Q*g
        else:a,b,c,d=c,d,0,0
    return a+d<Q

def cover(G,m,t=1,j=0):
    if not poss(G):return
    while True:
        v=box(G,t,m)
        if v:
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:
                yield from cover(G[:i]+(t,)+G[i+1:],m,t,i)
        if G.count(0)==1:
            yield None,G,t
            return
        j=0
        t+=1
        if t>m:
            yield None,G,t
            return
if __name__=='__main__':
    for p in range(3,9):
        for m in [100,1000,10000]:
            L=list(cover((0,)*p,m))
            V=[(x*y,x,y,G,t) for v,G,t in L if v for x,y in [v]]
            print(p,m,len(L),len(L)-len(V),max(V),flush=True)
            if len(L)==len(V):break
