from boxes import *
def partition(G,t=1,j=0,cap=500):
    if 1 not in G and t>1:return
    if not poss(G):return
    n=G.count(0)
    if n==1:
        yield None,G,t
        return
    while True:
        v=box(G,t,t)
        if v and v[0]*v[1]<=cap:
            yield v,G,t
            return
        if v and (n==2 or t>=32):
            vv=box(G,2*t,2*t)
            if v[0]*v[1]<=4*vv[0]*vv[1]:
                yield v,G,t
                return
        for i in range(j+1,len(G)):
            if not G[i]:
                yield from partition(G[:i]+(t,)+G[i+1:],t,i,cap)
        t+=2
        j=0
if __name__=='__main__':
    for p in range(3,9):
        stats=Counter()
        for v,G,t in partition((0,)*p):
            stats[G.count(0)]+=1
            if v:stats['area']+=v[0]*v[1]
        print(p,stats,flush=True)


