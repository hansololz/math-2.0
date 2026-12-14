from ray_cover import masks,ranges,perf_counter
from raycheck import check
from math import gcd
from collections import Counter
from certificates import divs,stats
def data(G,h):
    a,b,c,d,Q=1,0,0,1,1
    for g in G[1:]:
        u=g or h
        a,b,c,d,Q=c*u,d*u,a+c,b+d,Q*u
    return Q-c,d,b+(-1)**(len(G)-1)
def choices(G,m,t,i,H):
    A,B,R=data(G,0)
    C,D,S=data(G,1)
    C-=A;D-=B;S-=R
    assert C>0
    K=C*B-A*D
    assert K>0
    k=gcd(K,C*R-A*S)
    if k<A+C*t:return
    # q | k and q>=1. Find q via complementary divisor.
    for q in divs(k):
        h,r=divmod(q-A,C)
        if r or h<t or (h+(m>>i))%2==0:continue
        b,r=divmod(B+D*h,q)
        if not r and b%2:yield b,h
def solve(p,H=600):
    start=perf_counter()
    count=Counter()
    vmax=0
    def verify(b,G,m):
        nonlocal vmax
        w=[b,1]
        for i,g in enumerate(G[1:],1):
            x,y=w[-2:]
            if ((x*y)%2)!=((m>>i)&1):return
            z,r=divmod(x+y,g)
            if r or gcd(y,z)>1:return
            w.append(z)
        assert w[-1]==b
        if w[-2]%2==0:return
        count['words']+=1
        vmax=max(vmax,max(w))
        if max(w)<=H:return
        count['large']+=1
        u=check(tuple(w))
        if u:
            print('possible',p,w,u[0],flush=True)
            count['candidate']+=1
    def rec(G,m,t=1,j=0):
        count['node']+=1
        a,c,Q=1,0,1
        for h in G[1:]:
            if h:a,c,Q=c*h,a+c,Q*h
            else:a,c=c,0
        if c>=Q:return
        n=G.count(0)-1
        while True:
            v=ranges(G,m,t)
            if v and (v[0]<=H or v[1]==0 or t>2*v[0]):return
            if n==1:
                i=G.index(0,1)
                count['last']+=1
                for b,h in choices(G,m,t,i,H):
                    verify(b,G[:i]+(h,)+G[i+1:],m)
                return
            for i in range(j+1,p):
                if not G[i] and (t+(m>>i))%2:
                    rec(G[:i]+(t,)+G[i+1:],m,t,i)
            t+=1
            j=0
    for m in masks(p):
        if m&3==3 and m<2**p-1:rec((0,)*p,m)
    print('end',p,H,count,vmax,perf_counter()-start,flush=True)
if __name__=='__main__':
    for p in range(10,16):solve(p);print(stats,flush=True)




