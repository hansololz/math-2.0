from boxes import *
def small(G,m,t=1,j=0):
    if t>m:return
    # actual upper bound on all g
    if not box(tuple(h or m for h in G),m,m):return
    while t<=m:
        v=box(G,t,m)
        if v:
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:
                yield from small(G[:i]+(t,)+G[i+1:],m,t,i)
        j=0
        t+=1
if __name__=='__main__':
    for p in range(3,8):
        L=[]
        for m in range(2,100):
            V=[(x*y,x,y,G,t) for (x,y),G,t in small((m,)+(0,)*(p-1),m)]
            if V:L.append(max(V))
        print(p,max(L),sum(v[0] for v in L),flush=True)
