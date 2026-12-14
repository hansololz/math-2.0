from boxes import *
from classify import cycle
from time import perf_counter

# Fixed M, min t. Whenever upper rectangle large refine.
def tight(G,m,t=1,j=0):
    if t>m:return
    if not box(tuple(h or m for h in G),m,m):return
    while t<=m:
        v=box(G,t,m)
        if v and (v[0]*v[1]<=400 or 0 not in G):
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:
                yield from tight(G[:i]+(t,)+G[i+1:],m,t,i)
        j=0
        t+=1
def test(p,limit):
    start=perf_counter()
    out=set()
    n=0
    for m in range(2,limit):
        l=r=0
        for (x,y),G,t in tight((m,)+(0,)*(p-1),m):
            n+=1
            if 0 not in G:
                if min(x,y)>0 and gcd(x,y)==1 and cycle(x*m,y*m,p):out.add((x*m,y*m))
            else:
                l=max(x,l)
                r=max(r,y)
        for x in range(1,l+1):
            for y in range(1,r+1):
                if gcd(x,y)==1 and cycle(x*m,y*m,p):out.add((x*m,y*m))
    print(p,limit,n,out,perf_counter()-start,flush=True)
if __name__=='__main__':
    for p,m in [(3,12),(4,20),(5,40),(6,100),(7,320)]:test(p,m)
