"""Lattices of forms in C, e, (e³+1)/C and |Z|/C."""
from functools import lru_cache
from time import monotonic
from pathlib import Path
import json,os
from sympy import Matrix
from puiseux import series,prod,plus,mult,I,O,scale,F
from contact import kernel,reduced


def tab(n,d):
    R,D,B,V=series(n,True)
    T=[]
    cols=[]
    one=[I]+[O]*n
    w2=[O,O,I]+[O]*(n-2)
    w6=[O]*6+[I]+[O]*(n-6)
    def pw(a,b):
        return prod(a,b,n)
    def P(*l):
        a=one
        for b in l:a=pw(a,b)
        return a
    def S(*l):
        a=[]
        for b in l:a=plus(a,b,n)
        return a
    b2=pw(B,B)
    b3=pw(b2,B)
    Q=mult(S(b3,w6),2)
    Q1=mult(b2,6)
    Q2=mult(B,12)
    L=mult(V,8)
    L2=P(L,L)
    L3=P(L2,L)
    G=S(mult(b3,32),mult(one,-1),mult(P(w2,B),8),mult(w6,8))
    G1=S(mult(b2,96),mult(w2,8))
    G2=S(P(L2,G1),mult(P(G,G),-8))
    @lru_cache(None)
    def base(j,k):
        # b^j Q^k and first two derivatives wrt b
        if not j+k:return one,[O]*(n+1),[O]*(n+1)
        if j:
            a,b,c=base(j-1,k)
            return P(a,B),S(a,P(b,B)),S(mult(b,2),P(c,B))
        a,b,c=base(0,k-1)
        return P(a,Q),S(P(a,Q1),P(b,Q)),S(P(a,Q2),mult(P(b,Q1),2),P(c,Q))
    for r in range(2):
        for j in range(3):
            for k in range(d//4+1):
                m=3*r+2*j+4*k
                if m>d:break
                a,b,c=base(j,k)
                if r:
                    u,v,z=P(a,V),S(P(L,V,b),P(G,a)),S(P(L3,V,c),mult(P(L2,G,b),2),P(G2,a))
                else:u,v,z=a,P(L,b),P(L3,c)
                for i in range((d-m)//2+1):
                    T.append([i,j,k,r])
                    cols.append([[O]*(d-m-2*i)+mult(x,F(1,2**i)) for x in (u,v,z)])
    mats=[Matrix([[c[idx][t][h] for c in cols] for t in range(n+1) for h in range(3)])
          for idx in range(3)]
    return T,mats


def lattice(d,n,levels):
    T,mats=tab(n,d)
    A=Matrix.vstack(*(m[:3*k,:] for m,k in zip(mats,levels)))
    groups={}
    for j,(a,b,c,z) in enumerate(T):
        # Split by the power of cube root of 2 in a column at any given order.
        groups.setdefault((a-b-c-z)%3,[]).append(j)
    print('levels',levels,'d',d,'terms',len(T),flush=True)
    U=[]
    for g,idx in groups.items():
        block=A[:,idx]
        K=kernel(block)
        L=reduced(K)
        print('block',g,len(idx),'kernel',K.rows,'min',
              min([sum(map(abs,v)) for v in L if sum(map(abs,v))>1] or [0]),flush=True)
        for v in L:
            row=[0]*len(T)
            for j,m in zip(idx,v):row[j]=m
            if not row[0]:U.append(row)
    # At a fixed order, the supports of distinct groups must be disjoint.
    for k in range(A.rows):
        assert sum(any(A[k,j] for j in idx) for idx in groups.values())<=1
    return T,mats,U


def main():
    assert __debug__
    start=monotonic()
    d=int(os.environ["BF_CONTACT3"])
    n=d+4
    assert 10<=d<=22
    levels=[d,d-6,d-12]
    if os.getenv("BF_LEVELS"):
        levels=list(map(int,os.environ["BF_LEVELS"].split(",")))
    assert min(levels)>=0
    T,M,U=lattice(d,n,levels)
    print('total rank',len(U),'seconds',round(monotonic()-start,3),flush=True)
    if os.getenv("BF_SAVE")=="1":
        path=Path(__file__).with_name('cubic-forms-'+str(d)+'-'+'-'.join(map(str,levels))+'.json')
        assert not path.exists()
        path.write_text(json.dumps(dict(terms=T,forms=U))+"\n",encoding="ascii")
    assert monotonic()-start<int(os.environ.get("BF_SEC","300"))
