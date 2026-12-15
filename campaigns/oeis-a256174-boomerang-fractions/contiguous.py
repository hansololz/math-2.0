"""Lower bounds for mandatory pure high substrings in the B=175 pilot."""
from functools import lru_cache


def paths(p,q,T,sign,limit,endpoint,unit):
    # high digit u: x -> 1/(x+u/T), vanishing top corresponds to terminal p
    inv=pow(sign*T,-1,p)
    def step(x,r):
        z=(x+(r//q)*inv)%p
        return pow(z,-1,p) if z else p
    inf=10**5
    d=[[inf]*(p+1) for _ in range(p+1)]
    for x in range(p+1):
        d[x][x]=0
        if x<p:
            for r in range(q,limit+1,q):
                y=step(x,r)
                d[x][y]=min(d[x][y],r-unit)
    for k in range(p):
        for i in range(p):
            for j in range(p+1):
                d[i][j]=min(d[i][j],d[i][k]+d[k][j])
    incoming=[min([d[0][j]]+[r-unit+d[step(1,r)][j] for r in range(q,endpoint+1,q)])
              for j in range(p+1)]
    base=incoming[p]

    @lru_cache(maxsize=30000)
    def edge(w,left,right):
        # Assume w is a maximal q-high block inside a known word. A required
        # witness intersecting it may only extend on its open sides.
        best=base
        for i,r in enumerate(w):
            if not i and left:
                choices=[(x,a) for x,a in enumerate(incoming[:-1]) if a<best]
                if r<=endpoint:
                    choices.append((1,0))
            else:
                choices=[(0,0)]
            for x,a in choices:
                for t in w[i:]:
                    x=step(x,t)
                    if x==p:
                        best=min(best,a)
                        break
                if right:
                    best=min(best,a+d[x][p])
                if not best:
                    return 0
        return best
    return base,edge


def high_costs():
    assert 73**3>4*95748 and 2*37**3>95748
    N=175*176
    keys=(7,11,16,25)
    power={q:p for p,q in [(2,16),(7,7),(5,25),(11,11)]}
    base={}
    edges={}
    at=[0]*73
    for q in keys:
        p=power[q]
        base[q],edges[q]=paths(p,q,N//q,1 if p==2 else -1,72,36,int(p!=7))
        for t in range(q,73,q):
            assert not at[t]
            at[t]=q
    print('mandatory',base,flush=True)
    limit=240-23
    simple=limit-sum(base.values())

    def test(w):
        # w is read from the negative endpoint, as for p=5 or 7.
        extra=sum(w)-len(w)
        if extra>limit or max(w)>72:
            return False
        spare=simple-extra
        if spare>=len(w):
            return True
        best=base.copy()
        i=0
        n=len(w)
        while i<n:
            q=at[w[i]]
            if not q:
                i+=1
                continue
            j=i+1
            while j<n and at[w[j]]==q:
                j+=1
            if q==7:
                extra+=j-i
            if best[q]:
                hit=edges[q](w[i:j][::-1],j==n,i==0) if q==16 else edges[q](w[i:j],i==0,j==n)
                best[q]=min(best[q],hit)
            i=j
        return extra+sum(best.values())<=limit
    return test
