from math import gcd
from collections import Counter
from functools import cache
@cache
def div(n):
    return tuple(g for g in range(1,n+1) if n%g==0)
def edges(a,b,H,P):
    def rec(x,y,L,C,word):
        if not L:
            assert C%y==0
            yield x,y,C//y,word
            return
        if len(word)>=P:return
        for g in div(gcd(x+y,abs(L))):
            z=(x+y)//g
            if z>H:continue
            D=g*y-L//g
            assert (D+z*C)%y==0
            yield from rec(y,z,D,(D+z*C)//y,word+(g,))
    yield from rec(b,1,b*(a+b),a+b,(0,))
if __name__=='__main__':
    H=50
    P=16
    n=0
    adj={}
    for a in range(1,H+1):
        for b in range(1,H+1):
            if gcd(a,b)>1:continue
            L=list(edges(a,b,H,P))
            if L:adj[a,b]=L
            n+=len(L)
    print(n,len(adj))
    while True:
        Q={k:[e for e in L if e[:2] in adj and any(f[:2]==k for f in adj[e[:2]]) or (e[:2] in adj and any(any(w[:2]==k for w in adj.get(u[:2],())) for u in adj[e[:2]]))] for k,L in adj.items()}
        Q={k:L for k,L in Q.items() if L}
        if len(Q)==len(adj):break
        adj=Q
    print(len(adj),sum(map(len,adj.values())))
    for k,L in list(adj.items())[:20]:print(k,L[:4])

