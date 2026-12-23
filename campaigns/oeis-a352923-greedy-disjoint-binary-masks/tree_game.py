"""Test a projection onto the pending low words with contiguous column histories.
The only freedom is which currently possible corner to add at a long excursion.
"""
import random
import sys
from functools import lru_cache
from collections import Counter

class Layout:
    def __init__(self,n):
        self.n=n
        self.N=1<<n
        self.full=(1<<self.N)-1
        self.up=[self.full//((1<<(1<<i))+1)<<(1<<i) for i in range(n)]
        self.down=[self.full]
        self.sup=[self.full]
        for i,u in enumerate(self.up):
            self.down+=self.down
            for j in range(1<<i):self.down[j]&=~u
            self.sup+=[v&u for v in self.sup]
        self.start=(self.N-1,(self.full,))
    def step(self,d,groups):
        live=0
        b=1<<d
        for i,w in enumerate(groups):
            if w&b:h=i
            live|=w
        s=groups[h]&self.down[d]
        y=(s&-s).bit_length()-1
        assert y>=0
        def put(q,x):
            g=list(groups)+( [0] if q+1==len(groups) else [] )
            g[h]^=b
            g[q]^=1<<x
            g[q+1]|=1<<x
            while not g[-1]:g.pop()
            return (self.sup[x]&(live^b)).bit_length()-1,tuple(g)
        if h==0:
            x=d^(self.N-1)
            assert groups[0]>>x&1
            yield -1,x,put(h,x)
            return
        if d!=y:
            yield h,y,put(h,y)
            return
        assert h>0
        for q,w in enumerate(groups):
            if not q:continue
            choices=w&~b
            for i,m in enumerate(self.up):
                choices&=~((w<<(1<<i))&m)
            while choices:
                x=(choices&-choices).bit_length()-1
                choices&=choices-1
                yield q,x,put(q,x)

def literal(n,trace):
    N=1<<n
    U=set(range(N))
    g=[0]*N
    d=N-1
    losses=[]
    pick=iter(trace)
    minimum=N
    extra=0
    while d:
        h=g[d]
        U.remove(d)
        y=N-1-d if h==0 else next(y for y in range(d+1) if y&d==y and g[y]==h)
        assert y in U or y==d
        if y==d:
            y=next(pick)
            assert y in U and g[y]>0
            extra+=1
        assert all(g[x]>g[y] for x in U if x!=y and x&y==x)
        g[y]+=1
        d=max(x for x in U if x&y==y)
        minimum=min(minimum,sum(1<<g[x] for x in U))
        if h>g[y]-1:losses.append((len(U),h,g[y]-1))
    assert next(pick,None) is None
    return g[0],minimum,extra,losses

def search(n,maxstates):
    layout=Layout(n)
    count=0
    @lru_cache(maxsize=200000)
    def solve(d,gs):
        nonlocal count
        count+=1
        if count>maxstates:raise OverflowError
        if d==0:return len(gs)-1,1,()
        best=100000
        total=0
        for q,x,state in layout.step(d,gs):
            r,num,path=solve(*state)
            total+=num
            if r<best:
                best=r
                how=path if q==-1 or x&d==x and gs[q]>>d&1 else (x,)+path
            if best<n:break
        return best,total,how
    try:
        best,total,how=solve(*layout.start)
        values=literal(n,how)
        assert best==values[0]
        print('search',n,count,best,total,values[:3],how[:20],flush=True)
        if best<n:print('miss',how,flush=True)
    except OverflowError:
        print('cap',n,count,flush=True)
    solve.cache_clear()

if __name__=='__main__':
    for n in range(1,int(sys.argv[1])+1):search(n,int(sys.argv[2]))
