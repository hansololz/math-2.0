from fractions import Fraction as F
from math import prod
from collections import Counter
def coeff(G,t):
    a,b=1,0
    for g in G:
        a,b=b,(a+b)/(g or t)
    return b
def words(G,t=1,j=-1):
    if not G.count(0):
        if coeff(G,1)==1:yield G
        return
    a,b=F(1),F(0)
    for g in G:
        a,b=b,(a+b)/g if g else F(0)
    if b>=1:return
    if G.count(0)==1:
        x,y=F(1),F(0)
        for g in G:x,y=y,(x+y)/(g or 1)
        u=(y-b)/(1-b)
        if u.denominator==1 and (u>t or u==t and G.index(0)>j):
            yield tuple(g or int(u) for g in G)
        return
    while True:
        x,y=F(1),F(0)
        for g in G:x,y=y,(x+y)/(g or t)
        if y<1:return
        if y==1:
            if all(g or i>j for i,g in enumerate(G)):yield tuple(g or t for g in G)
            return
        for i,g in enumerate(G):
            if not g and i>j:yield from words(G[:i]+(t,)+G[i+1:],t,i)
        t+=1
        j=-1
def test(G):
    a,b,e,h,r,s=map(F,(1,0,0,0,1,0))
    for g in G:
        a,b,e,h,r,s=h,r,s,(a+h)/g,(b+r)/g,g+(e+s)/g
    assert h==1
    D=b-a*r
    C=(a*s-e)/D
    assert C.denominator==1
    R=r*(1+a)/2
    for d in range(int(R)+1,int(2*R)+1):
        c=d/(d-R)
        if c.denominator!=1:continue
        A=(c-1)/(1+a)
        B=(c*d+C-D*c)/(1+a)
        if B*d-A*d*d==r*C+s:
            print('candidate',G,'C,c,d,A,B',C,c,d,A,B,flush=True)
if __name__=='__main__':
    for p in range(1,10):
        n=0
        for G in words((0,)*p):
            test(G)
            n+=1
        print(p,n,flush=True)
