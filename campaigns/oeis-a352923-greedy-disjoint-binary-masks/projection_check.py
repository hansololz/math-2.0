"""Check every projected family for small actual masks by explicit sets."""
from check import fast
from compress import pack,unpack
from colex import capacity
from collections import Counter
import sys

def run(n):
    a=fast((1<<n)-1)
    f=dict(zip(a,a[1:]))
    pred=dict(zip(a[1:],a))
    diff=checks=chains=0
    first=None;strict=None;many=0
    for K in range(1,1<<n):
        k=K.bit_count()
        if k<2:continue
        index={unpack(~K & ((1<<n)-1),j):j for j in range(1<<k)}
        assert all(z&K==z for z in index)
        lab={}
        for z,r in index.items():
            F=f[K-z]
            q=pack(K,F&~K)
            y=index[K&F]
            assert y&r==y
            lab[r]=q,y
        tot=max(v[0] for v in lab.values())
        families=[]
        for d in range(k+1):
            limit=1<<d
            buckets=[{} for _ in range(tot+2)]
            for z,(b,y) in lab.items():
                if y>=limit:continue
                for q in range(b+1):
                    buckets[q].setdefault(z%limit,[]).append(z)
            families.append(buckets)
            for q,group in enumerate(buckets):
                plain={z for z,(b,y) in lab.items() if z<limit and b>=q}
                assert plain<=group.keys()
                if len(plain)!=len(group):
                    diff+=1
                    if first is None:first=(K,d,q,sorted(plain),group)
            if d==0:continue
            for q in range(tot+1):
                B=buckets[q]
                D=families[d-1][q+1]
                C=set()
                for x,zs in B.items():
                    u=x%(limit//2)
                    if u in D:continue
                    for z in zs:
                        b,y=lab[z]
                        assert b==q and y<limit//2 and y not in C
                        C.add(y)
                        h=y
                        while h:
                            h=(h-1)&y
                            assert h in D
                    if len(zs)>1 and strict is None:strict=(K,d,q,x,zs)
                assert len(B)<=len(C)+2*len(D)
                assert len(C)<=capacity(d-1,len(D))
                many+=len(C)
                checks+=1
        assert len(families[k][1])>=1<<(k-1)
        for y in (f[K],pred[K]):
            t=pack(K,y)
            assert all(t>=len(W) or len(W[t])<=2 for W in families)
            chains+=1
    print('K below',1<<n,'endpoint checks',chains,'projected steps',checks,'C members',many)
    print('differences from plain restriction',diff,'first',first)
    print('first multiple witness example',strict)
if __name__=='__main__':run(int(sys.argv[1]))
