from mixed_partition import masks
from time import perf_counter
def ranges(G,m,t):
    a,b,c,d,Q=1,0,0,1,1
    for i in range(1,len(G)):
        h=G[i] or t+((t+1+(m>>i))%2)
        a,b,c,d,Q=c*h,d*h,a+c,b+d,Q*h
    if c>=Q:return None
    B=d//(Q-c)
    M=B
    a,b=B,1
    for i in range(1,len(G)):
        h=G[i] or t+((t+1+(m>>i))%2)
        a,b=b,(a+b)//h
        M=max(M,b)
    return M,B
def cover(G,m,t=1,j=0):
    a,c,Q=1,0,1
    for h in G[1:]:
        if h:a,c,Q=c*h,a+c,Q*h
        else:a,c=c,0
    if c>=Q:return
    while True:
        v=ranges(G,m,t)
        if v is not None:
            yield v,G,m,t
            return
        for i in range(j+1,len(G)):
            if not G[i] and (t+(m>>i))%2:
                yield from cover(G[:i]+(t,)+G[i+1:],m,t,i)
        j=0
        t+=1
def batch(p):
    for m in masks(p):
        if m&3==3 and m<2**p-1:
            yield from cover((0,)*p,m)
def report(p):
    t=perf_counter()
    n=0;best=(0,);large=0
    for v,G,m,j in batch(p):
        n+=1
        if v[0]>best[0]:best=v+(G,m,j)
        if v[0]>600:large+=1
    print(p,n,large,best,perf_counter()-t,flush=True)
if __name__=='__main__':
    for p in range(4,15):report(p)
