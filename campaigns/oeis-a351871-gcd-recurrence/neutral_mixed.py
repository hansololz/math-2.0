from neutral import sign,possible
from mixed_partition import viable
from audit import inverse
from time import perf_counter
from collections import Counter
from math import lcm
def walk(G,t=1,j=0):
    if not viable(G) or not possible(G):return
    if G.count(0)==1:
        c=sign(G,0)
        b=sign(G,1)-c
        h,r=divmod(-c,b)
        if not r and (h>t or h==t and G.index(0)>j):
            yield tuple(g or h for g in G)
        return
    while True:
        v=sign(G,t)
        if v>0:return
        if v==0:
            if all(k>j or x for k,x in enumerate(G)):
                yield tuple(g or t for g in G)
            return
        for i in range(j+1,len(G)):
            if not G[i]:yield from walk(G[:i]+(t,)+G[i+1:],t,i)
        t+=1
        j=0
def solve(p):
    start=perf_counter()
    n=Counter()
    for G in walk((1,)+(0,)*(p-1)):
        if any(G[i:]+G[:i]<=G for i in range(1,p)):continue
        if not viable(G):continue
        n[0]+=1
        if lcm(*G)>sum(G):continue
        n[1]+=1
        D,r=inverse(G)
        if r:continue
        n[2]+=1
        if not D%lcm(*G):print('check',G,D,flush=True)
    print(p,n,perf_counter()-start,flush=True)
if __name__=='__main__':
    for p in range(4,14):solve(p)
