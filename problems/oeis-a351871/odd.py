from odd_partition import partition
from odd_reverse import search
from classify import cycle
from functools import lru_cache
from sympy import divisors
divs=lru_cache(maxsize=4096)(divisors)
from math import gcd
from time import perf_counter
def last(G,t):
    a,b,c,d,e,f,Q=1,0,0,1,0,0,1
    for g in G[1:]:
        a,b,c,d,e,f,Q=c*g,d*g,a+c,b+d,f*g,e+f+g*g*Q,Q*g
    C=Q*(Q-c)
    D=Q*d+b*(Q-c)+a*d
    N=d*e-b*f
    assert C>0 and N%Q==0 and D%Q==0 and C%Q==0
    C,D,N=C//Q,D//Q,N//Q

    if N:
        possible=divs(abs(N))
    else:
        assert C*f+d*D>0
        possible=((s+D)//C for s in divs(C*f+d*D))
    for M in possible:
        if M%2==0 or M<t or C*M<=D:continue
        Y,r=divmod(d*M*M+f*M+N,M*(C*M-D))
        if r or Y<=0:continue
        X,r=divmod((a*M+b)*Y+b*M+e,Q*M-b)
        if not r and X>0 and gcd(X,Y)==1 and cycle(X*M,Y*M,len(G)):yield (X*M,Y*M)
def run(p,cap=500):
    tic=perf_counter()
    out=set()
    count=0
    for v,G,t in partition((0,)*p,cap=cap):
        count+=1
        if count%10000==0:print(p,count,perf_counter()-tic,flush=True)
        if 1 not in G and t>1:continue
        if not v:
            out.update(last(G,t))
            continue
        l,r=v
        for X in range(1,l+1,2):
            for Y in range(1,r+1,2):
                if gcd(X,Y)==1:
                    for M in search(G,t,t,X,Y):
                        out.add((M*X,M*Y))
    print(p,count,sorted(out),perf_counter()-tic,flush=True)
    return out
if __name__=='__main__':
    for p in range(3,14):run(p)



