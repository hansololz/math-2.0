"""Independent uncompressed test modulo 715 on the full 20 component.
Use explicit affine block formulas and synchronous source/sink deletion.
Never infer absence of branching merely from outside a recurrent set.
"""
from math import gcd
from collections import Counter
from time import perf_counter
def build(M):
    a=pow(2,-1,M)
    b=pow(3,-1,M)
    def ok(x,y):return gcd(x,y,M)==1
    def targets(i):
        x,y=divmod(i,M)
        if not ok(x,y):return
        for j in range(6):
            z=(2+a*(x+y))%M
            if not ok(y,z):return
            w=(3+b*(y+z))%M if j==0 else (1+y+z)%M
            if not ok(z,w):return
            u=(1+z+w)%M
            if not ok(w,u):return
            x,y=w,u
            if j in (0,5): yield x*M+y
    return [tuple(targets(i)) for i in range(M*M)]

def audit(M=715):
    start=perf_counter()
    adj=build(M)
    print('all',M,Counter(map(len,adj)),flush=True)
    s={i for i,row in enumerate(adj) if row}
    it=0
    while True:
        t={j for i in s for j in adj[i] if j in s}
        t={i for i in t if any(j in t for j in adj[i])}
        if s==t:break
        s=t
        it+=1
    print('pruned',it,len(s),Counter(sum(j in s for j in adj[i]) for i in s),flush=True)
    # Reachability within the remaining set in a separate search per vertex.
    def reachable(i):
        reached={i}
        q=[i]
        while q:
            for j in adj[q.pop()]:
                if j in s and j not in reached:
                    q.append(j);reached.add(j)
        return reached
    r={i:reachable(i) for i in s}
    cycles={}
    for i in s:
        allowed=[j for j in adj[i] if j in s and i in r[j]]
        if len(allowed)>1:raise ValueError('branch',i,allowed)
        if allowed:cycles[i]=allowed[0]
    assert set(cycles)==set(cycles.values())
    sizes=Counter()
    seen=set()
    for i in cycles:
        if i in seen:continue
        v=i
        w=''
        while v not in seen:
            seen.add(v)
            w+=str(adj[v].index(cycles[v]))
            v=cycles[v]
        assert v==i
        sizes[len(w)]+=1
        print("cycle",i,w)
    print('verified',M,len(s),len(cycles),sizes,round(perf_counter()-start,3))
if __name__=='__main__':
    assert __debug__
    audit()
