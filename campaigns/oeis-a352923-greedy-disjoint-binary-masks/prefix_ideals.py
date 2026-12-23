"""Finite audit of the projection leakage estimate for arbitrary ideals."""
from escapes import data
from time import perf_counter
from collections import Counter
from sys import argv

def ideals(n):
    if n==0:return [frozenset(),frozenset([0])]
    t=ideals(n-1)
    return [a|frozenset(i+(1<<(n-1)) for i in b) for a in t for b in t if b<=a]

def masks(n,f,allU):
    M=(1<<n)-1
    nr=leaks=bad=0
    hi=0;low=1<<n
    schemes=[([0,1],1),([0,1,2],1),([0,1,2,4],1),(range(8),3),(range(8),4),(range(16),8)]
    for U in allU:
        if not U:continue
        b=[f[M-i]>>n for i in range(M+1)]
        y=[f[M-i]&M for i in range(M+1)]
        P=[i for i in range(M+1) if i not in U]
        for j in U:
            b[j]=max([0]+[b[i]+int(y[i]!=j) for i in P if j&y[i]==j])
        H=sum(1<<b[i] for i in U)
        low=min(low,H)
        t=H.bit_length()-1
        assert max(b)<=t and b.count(t)<=2
        for i in P:
            for j in range(y[i]):
                if y[i]&j==j:assert b[j]>b[i]
        for k in range(n+1):
            for r,h in schemes:
                candidates=[i for i in range(M+1) if i>>k in r]
                for q in range(t):
                    nr+=1
                    lost=Counter()
                    B=C=D=0
                    for i in candidates:
                        if b[i]<q:continue
                        u=max(j for j in range(h) if j&(i>>k)==j)
                        w=(u<<k)+i%(1<<k)
                        B+=1
                        if b[w]>q:D+=1
                        elif i in U:lost['pending']+=1
                        elif b[i]==q and (y[i]>>k)<h:C+=1
                        else:
                            v=y[i]%(1<<k)
                            assert w in U and v in U and b[v]>=b[i]
                            lost[v,b[i]]+=1
                            assert lost[v,b[i]]<=16
                    err=sum(lost.values())
                    assert B<=C+D+err and (err<<q)<=17*H and err<=16<<k
                    if err:leaks+=1
                    if err>lost['pending']:bad+=1
                    hi=max(err,hi)
    print(n,len(allU)-1,low,'projections',nr,'leakage',leaks,'processed',bad,'maximum',hi,flush=True)

if __name__=='__main__':
    nmax=int(argv[1]);assert 1<=nmax<=5
    f=data(nmax)
    start=perf_counter()
    for n in range(1,nmax+1):
        masks(n,f,ideals(n))
        assert perf_counter()-start<240
