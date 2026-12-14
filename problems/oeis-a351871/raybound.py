from boxes import poss
def bounds(G,t):
    # phase 0 reset, start second velocity b and third 1
    a,c,Q=1,0,1
    u,v=0,1
    for g in G[1:]:
        h=g or t
        a,c,u,v,Q=c*h,a+c,v*h,u+v+(0 if g else h*Q),Q*h
    if c>=Q:return
    b=v//(Q-c)
    return (a*b+u)//Q,b
def coverR(G,t=1,j=0):
    if not poss(G):return
    while True:
        v=bounds(G,t)
        if v and (t>=8 or v[0]*v[1]<100 or bounds(G,2*t)[1]*2>=v[1]):
            yield v,G,t
            return
        for i in range(j+1,len(G)):
            if not G[i]:yield from coverR(G[:i]+(t,)+G[i+1:],t,i)
        j=0
        t+=1
if __name__=='__main__':
    for p in range(2,12):
        L=list(coverR((0,)*p))
        print(p,len(L),max(x for (x,y),G,t in L),max(y for (x,y),G,t in L),sum(x*y for (x,y),G,t in L),flush=True)
