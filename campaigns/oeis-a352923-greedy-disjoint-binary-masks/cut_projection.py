"""Check the projected-family estimate on all nonempty downsets of small cubes."""
from check import fast
from compress import pack,unpack
from colex import capacity
from itertools import combinations
from functools import lru_cache
import sys

@lru_cache(None)
def ideals(k):
    if not k:return (0,1)
    a=ideals(k-1)
    return tuple(x|(y<<(1<<(k-1))) for x in a for y in a if not y&~x)

def inspect(K,n,k,f):
    N=1<<k;M=N-1
    lab=[]
    for x in range(N):
        a=unpack(~K&((1<<n)-1),x)
        y=f[K-a]
        lab.append((pack(K,y&~K),pack(~K&((1<<n)-1),y&K)))
    assert all(not y&~x for x,(b,y) in enumerate(lab))
    best=N;witness=0;checked=0;errors=0
    for mask in ideals(k):
        if not mask:continue
        U=[x for x in range(N) if mask>>x&1]
        done=[x for x in range(N) if not mask>>x&1]
        h={u:0 for u in U}
        for x in done:
            b,y=lab[x]
            v=y
            while True:
                if v in h:h[v]=max(h[v],b+(v!=y))
                if v==0:break
                v=(v-1)&y
        H=sum(1<<r for r in h.values())
        if H<best:best=H;witness=mask
        t=H.bit_length()-1
        assert t*12500>4459*k and t>=h[0]
        def G(q,d):
            A=1<<d
            V={u for u in U if u<A and h[u]>=q}
            return V|{z%A for z in done if lab[z][0]>=q and lab[z][1]<A}
        assert len(G(0,k))==N
        assert len(G(1,k))+H>=N//2
        assert all(len(G(t,d))<=2 for d in range(k+1))
        for d in range(1,k+1):
            A=1<<d
            for q in range(min(t,k)):
                W=G(q,d); V=G(q+1,d-1)
                C=set();e=0
                for x in W:
                    u=x%(A//2)
                    if u in V:continue
                    if x in h and h[x]>=q:
                        e+=1;continue
                    z=next(z for z in done if z%A==x and lab[z][0]>=q and lab[z][1]<A)
                    b,y=lab[z]
                    if y>=A//2:
                        assert u in h and h[y-A//2]>b
                        e+=1
                    else:
                        assert b==q and y not in C
                        C.add(y)
                        v=y
                        while v:
                            v=(v-1)&y
                            assert v in V
                assert (e<<q)<=H and len(C)<=capacity(d-1,len(V))
                assert len(W)<=len(C)+2*len(V)+e
                checked+=1
                errors+=e
    return best,witness,checked,errors

def main(n,maxk):
    f=dict(zip((a:=fast((1<<n)-1)),a[1:]))
    for k in range(2,maxk+1):
        assert len(ideals(k))==[2,3,6,20,168,7581][k]
        minimum=1<<k;steps=errors=cases=0
        for p in combinations(range(n),k):
            K=sum(1<<i for i in p)
            b,w,m,e=inspect(K,n,k,f)
            cases+=len(ideals(k))-1
            steps+=m;errors+=e
            if b<=minimum:minimum=b;which=K,w
        print('k',k,'cut cases',cases,'projections',steps,'error terms',errors,'min H',minimum,'witness',which,flush=True)
if __name__=='__main__':main(int(sys.argv[1]),int(sys.argv[2]))
