from math import gcd,lcm
from fractions import Fraction
from collections import Counter
from functools import cache
@cache
def options(x,y,M):
    return [z for z in range(1,min(M,x+y)+1) if (x+y)%z==0 and gcd(y,z)==1]
def words(M,P):
    def dfs(w):
        x,y=w[-2:]
        if len(w)>2 and (x,y)==w[:2]:
            yield w[:-2]
        if len(w)==P+2:return
        for z in options(x,y,w[0]):
            if y==w[0] and z>w[1]:continue
            yield from dfs(w+(z,))
    for x in range(1,M+1):
        for y in range(1,x+1):
            if gcd(x,y)==1:yield from dfs((x,y))
def test(w):
    stats[0]+=1
    W=w+w+w
    G=[(W[i]+W[i+1])//W[i+2] for i in range(len(w))]
    # L_i = g_i^2 w_{i+1} - g_i L_{i+1}
    a,b=1,0
    for i in reversed(range(len(w))):
        g=G[i]
        a,b=-g*a,g*g*W[i+1]-g*b
    if b%(1-a):return
    stats[1]+=1
    L=b//(1-a)
    D=Fraction()
    for i,g in enumerate(G):
        if L%g:return
        D+=Fraction(L,W[i]*W[i+1])
        L=g*W[i+1]-L//g
    stats[2]+=1; print("integral",w,G,D,L)
    if D.denominator!=1 or D%lcm(*G):return
    stats[3]+=1
    print(w,G,D,flush=True)
if __name__=='__main__':
    stats=Counter()
    for w in words(40,12):test(w)
    print(stats)


