from functools import cache
from bisect import bisect_left,bisect_right
from collections import defaultdict
from time import perf_counter
D=10000
B=sorted(set([i*100 for i in range(101)]+[2490,2510,3330,6660,7490,7510,4999,5001,6666,6667,3750,3840,3830,6250,6150,6520,6470,6450,6670,6550,6610,6620,6630,6640,6650,6430,6480,6580,6560,6510,6530,6540,3820]))
SCALE=10**18
def up(n,d):return (n+d-1)//d
@cache
def transitions(gap,b):
    l,h=B[b:b+2]
    j=4 if gap==-1 else min(4,gap+1)
    T=[]
    def add(g,f,lo,hi):
        a=max(0,bisect_left(B,lo)-1)
        c=min(len(B)-1,bisect_right(B,hi))
        T.append((f,[(g,i,B[i],B[i+1]) for i in range(a,c)]))
    def low(g):return D*g*(D-h)//(D+g*(D-h))
    def high(g):return up(D*g*(D-l),D+g*(D-l))
    add(j,1,low(1),high(1))
    if gap>=0:
        add(j,5,low(5),D)
        if gap not in (1,3):
            add(0,3,low(3),high(3))
            add(0,6,low(6),D)
        if l<=2500<=h:
            add(j,7,7500,7500)
            if gap not in (1,3):add(0,7,7500,7500)
        if l<=7500<=h:add(-1,8,5000,5000)
        if l<=5000<=h:add(-2,9,5000,5000)
    return T
def certify(limit=1600,r=7685):
    V={(4,i):[(SCALE,SCALE)] for i in range(len(B)-1)}
    tic=perf_counter()
    for step in range(1,limit+1):
        W=defaultdict(list)
        for key,L in V.items():
            for f,targets in transitions(*key):
                for x,y in L:
                    if f==1:u,v=up(y*r*r,D*D),up((x+y)*r*r,D*D)
                    elif f<=6:u,v=up(y*D,r),up((x+y)*D,f*r)
                    elif f==7:
                        v=up(min(3*x,y)*D,3*r)
                        u=3*v
                    elif f==8:u=v=up(min(x,3*y)*D,3*r)
                    else:u=v=up(min(x,y)*D,r)
                    for g,i,l,h in targets:
                        a=min(u,up(v*h,D-h)) if h<D else u
                        b=min(v,up(u*(D-l),l)) if l else v
                        W[g,i].append((a,b))
        V={}
        for key,L in W.items():
            best=-1
            V[key]=out=[]
            for a,b in sorted(L,reverse=True):
                if b>best:
                    out.append((a,b))
                    best=b
        mx=max(max(z) for L in V.values() for z in L)
        if step%100==0 or 2*mx<SCALE:print(step,r,mx,SCALE,perf_counter()-tic,flush=True)
        if 2*mx<SCALE:return
    raise ValueError('no certificate')
if __name__=='__main__':certify()

