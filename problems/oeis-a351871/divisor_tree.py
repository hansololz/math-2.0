"""At odd peaks split a progression by possible gcd, allowing overlaps.
No acceptance on timeout. A residual row always restarts at the actual peak.
"""
from math import gcd
from functools import lru_cache
from time import perf_counter
from rebuild_windows import reconstruct

@lru_cache(8192)
def divisors(n):
    ds=[1]
    f=3
    assert n%2
    while f*f<=n:
        if n%f==0:
            prev=len(ds)
            while n%f==0:
                n//=f
                ds.extend(d*f for d in ds[-prev:])
        f+=2
    if n>1:ds.extend(d*n for d in ds[:])
    return tuple(ds)

def euclid(a,b):
    x,y=1,0
    while b:
        q=a//b
        a,b=b,a-q*b
        x,y=y,x-q*y
    return x

def cover(m,u,t,d,n,limit=1000,cap=2000000):
    # State is scale t+d*i with 0<=i<n, and pair (x+a*i,y+b*i).
    stats=[0,0,0,0,0]
    def rec(t,d,n,x,a,y,b,depth):
        stats[0]+=1
        stats[1]=max(stats[1],depth)
        if stats[0]>cap:raise TimeoutError(stats)
        assert min(x,y,a,b,n)>0 and x%2 and y%2 and (a|b)%2==0
        if y>m*t and y+b*(n-1)>m*(t+d*(n-1)):return
        H=gcd(a,b)
        A,B=a//H,b//H
        L=abs(A*y-B*x)
        if depth>=48 or n<=limit:
            stats[2]+=1;stats[3]+=n
            yield t,d,n
            return
        if L==0:
            assert x%A==y%B==0 and x//A==y//B
            yield from rec(t,d,n,y,b,x//A+A+B,H,depth+1)
            return
        c=gcd(H,x,y)
        K=L//c
        while (e:=gcd(K,H//c))!=1:K//=e
        if K>10**9:
            stats[2]+=1;stats[3]+=n;stats[4]+=n
            yield t,d,n
            return
        # ux+vy is the coordinate complementary to L.
        U=euclid(A,B)
        V=(1-U*A)//B
        assert U*A+V*B==1
        z=(U*x+V*y)//c
        r=(-z*pow(H//c,-1,K))%K
        for k in divisors(K):
            i=r%k
            if i>=n:continue
            g=c*k
            X,Y=x+a*i,y+b*i
            assert X%g==Y%g==0 and a*k%g==b*k%g==0
            yield from rec(t+d*i,d*k,1+(n-1-i)//k,Y,b*k,g+(X+Y)//g,(a+b)//c,depth+1)
    return stats,rec(t,d,n,m*t,m*d,t+m+u,d,0)

def run(m,u,limit=1000,writer=None):
    start=perf_counter()
    sums=[0]*5
    rows=sorted(reconstruct(m,u),key=lambda row:-row[-1])
    for j,row in enumerate(rows):
        stats,it=cover(*row,limit)
        for t,d,n in it:
            if writer is not None: print(t,d,n,file=writer)
        if j<5:print('window',j,row[-1],stats,round(perf_counter()-start,2),flush=True)
        for i,v in enumerate(stats):sums[i]=max(sums[i],v) if i==1 else sums[i]+v
    print('covered',m,u,limit,len(rows),sum(r[-1] for r in rows),sums,round(perf_counter()-start,2),flush=True)

if __name__=='__main__':
    import sys
    assert __debug__
    m,u,limit=map(int,sys.argv[1:4])
    if len(sys.argv)==5:
        with open(sys.argv[4],'x') as f:run(m,u,limit,f)
    else:run(m,u,limit)
