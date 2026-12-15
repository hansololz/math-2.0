"""Necessary charges at all maximal powers and optional block overlaps."""
from functools import lru_cache
from heapq import heappush,heappop
from math import isqrt


def capacity(B,s,es,kmin,fs,level):
    # A high digit pays for each covered prime power, the largest one
    # retaining any unallocated excess. At 175 add the mandatory loss
    # of one 7-adic unit for every 7-high digit. Here maximal powers
    # cannot overlap because of the energy restriction.
    special=B==175 and s==120
    if special:
        assert kmin==24 and level==95748 and es[7]==-23 and fs[7]==1
    available=2*s-(23 if special else kmin)
    maxrun=max(i for i in range(s+1) if i**3<=4*level)
    bound=max(i for i in range(s//2+1) if 2*i**3<=level)
    high={p:p**e for p,e in fs.items()}
    weights={p:{} for p in fs}
    for r in range(1,maxrun+1):
        pay=[p for p,q in high.items() if not r%q]
        if pay:
            assert not special or len(pay)==1
            largest=max(pay,key=high.get)
            excess=r-1
            for p in pay:
                if p!=largest:
                    weights[p][r]=high[p]-1
                    excess-=high[p]-1
            weights[largest][r]=excess+int(special and largest==7)
            assert excess>=high[largest]-1
    return available,maxrun,bound,weights


def price(p,q,t,prices,bound,sidecap,endpoint):
    # Shortest path with the two parity capacities. A virtual initial
    # vertex uses the boundary directly (ratio 1), or ratio zero for
    # a start after a light. The terminal state is encoded as p.
    inv=pow(t,-1,p)
    work=[(0,0,0,False)]+([(0,0,1,True)] if endpoint else [])
    best={}
    while work:
        cost,here,x,first=heappop(work)
        if x==p:
            return cost
        if best.get((here,x,first),10**6)<=cost:
            continue
        best[here,x,first]=cost
        for r,a in prices.items():
            if here+a>sidecap or first and r>bound:
                continue
            y=(x+(r//q)*inv)%p
            heappush(work,(cost+a,cost-here,pow(y,-1,p) if y else p,False))
    return 10**6


def closure(p,q,t,prices,bound):
    # Minimum outside price for a mandatory contiguous high witness
    # meeting an already-known substring, read in this prime's direction.
    # Used only for the small disjoint B=175 case.
    inv=pow(t,-1,p)
    def advance(x,r):
        y=(x+(r//q)*inv)%p
        return pow(y,-1,p) if y else p
    # Forward and backward distances by relaxation on p+1 vertices.
    big=10**6
    lead=[0]+[big]*p
    tail=[big]*p+[0]
    for r,a in prices.items():
        if r<=bound:
            y=advance(1,r)
            lead[y]=min(lead[y],a)
    for _ in range(p+1):
        for x in range(p):
            for r,a in prices.items():
                y=advance(x,r)
                lead[y]=min(lead[y],lead[x]+a)
                tail[x]=min(tail[x],tail[y]+a)
    @lru_cache(maxsize=40000)
    def discount(w,left,right):
        states=lead[:-1] if left else [big]*p
        out=lead[p]
        for i,r in enumerate(w):
            states[0]=0
            if left and not i and r<=bound:
                states[1]=0
            nxt=[big]*(p+1)
            for x,a in enumerate(states):
                y=advance(x,r)
                nxt[y]=min(nxt[y],a)
            out=min(out,nxt[p])
            states=nxt[:-1]
        if right:
            out=min(out,min(x+y for x,y in zip(states,tail)))
        return out
    return lead[p],discount


def costs(B,s,es,kmin,kmax,fs,level,prime):
    if level<0:
        return None
    budget,limit,end,prices=capacity(B,s,es,kmin,fs,level)
    N=B*(B+1)
    cap=s-kmin//2
    require={}
    rates={}
    special=(B,s)==(175,120)
    for p,e in fs.items():
        q=p**e
        t=N//q*(-1 if es[p]<0 else 1)
        c=price(p,q,t,prices[p],end,cap+int(special and p==7)*kmax,True)
        if not es[p] and not s%q:
            c=min(c,kmin*(q-1))
        if special:
            c,rates[p]=closure(p,q,t,prices[p],end)
        require[p]=c
        if sum(require.values())>budget:
            return None
    q=prime**fs[prime]
    # Core resonances are measured in actual excess, not apportioned fees.
    raw={i:i-1 for i in prices[prime]}
    internal=price(prime,q,N//q,raw,end,cap,False)
    assert internal>0
    left=budget-sum(require.values())
    fees=[(c,[pr.get(i,0) for i in range(limit+1)])
          for p,pr in prices.items() if (c:=require[p])]
    def plain(w):
        if max(w)>limit:
            return False
        gap=sum(w)-len(w)-left
        if gap<=0:
            return True
        for need,data in fees:
            gap-=min(need,sum(map(data.__getitem__,w)))
            if gap<=0:
                return True
        return False
    if not special:
        return plain,internal,require
    # Core is p=5, oriented from the end with negative exponent.
    assert prime==5
    index=[0]*(limit+1)
    for p,values in prices.items():
        for r in values:
            index[r]=p
    def possible(w):
        if max(w)>limit:
            return False
        spend=sum(w)-len(w)
        if spend+len(w)<=left:
            return True
        more=require.copy()
        i=0
        while i<len(w):
            p=index[w[i]]
            if not p:
                i+=1
                continue
            j=i+1
            while j<len(w) and index[w[j]]==p:
                j+=1
            a,b=(i==0),(j==len(w))
            v=w[i:j]
            if p==7:
                spend+=len(v)
            if es[p]>0:
                a,b,v=b,a,v[::-1]
            more[p]=min(more[p],rates[p](v,a,b))
            i=j
        return spend+sum(more.values())<=budget
    return possible,internal,require
