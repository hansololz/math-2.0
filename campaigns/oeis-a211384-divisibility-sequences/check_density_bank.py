"""Second upper count for bridge-orders.csv using a different CRT enumeration
and progressive two-event intersections. Witnesses are checked separately.
"""
from collections import defaultdict
from csv import reader
from math import gcd, lcm
from sys import argv
import json

from memory_guard import check_memory, GIB
from stream_records import HERE, records

S=10**25
CENTRE=(2,3,5,7,13,17,19,29,37,43)


def upper(n,d=S):
    return (n+d-1)//d


def recursive(limit,vertices,edges):
    if not edges:
        return S
    if limit:
        adj=defaultdict(set)
        for x,y in edges:
            adj[x].add(y)
            adj[y].add(x)
        v=min(adj,key=lambda x:(-vertices[x]*sum(vertices[y] for y in adj[x]),x))
        order=sorted(adj[v])
        free=[e for e in edges if v not in e]
        bound0=recursive(limit-1,vertices,free)
        rest=[(x,y) for x,y in free if x not in adj[v] and y not in adj[v]]
        bound1=recursive(limit-1,vertices,rest)
        for u in order:
            bound1=upper(bound1*(S-vertices[u]))
        return upper((S-vertices[v])*bound0+vertices[v]*bound1)
    # Include every intersection with an earlier edge once. The first
    # term assumes independence. Adjust the two incident sums for a
    # shared endpoint, which must be present only once.
    fail=0
    both=0
    incident=defaultdict(int)
    for x,y in edges:
        a,b=vertices[x],vertices[y]
        both+=a*b*(fail+(S-a)*incident[x]+(S-b)*incident[y])
        fail+=a*b
        incident[x]+=b
        incident[y]+=a
    num=S**4-S*S*fail+both
    assert num>=0
    return min(S,upper(num,S**3))


def sieve(n):
    small=list(range(n+1))
    for i in range(2,n+1):
        if i*i>n:
            break
        if small[i]==i:
            for j in range(i*i,n+1,i):
                small[j]=i
    return small


def divisors(n):
    # The complement b of each divisor a supplies phi(b) residue classes.
    data=[(1,1,1)]
    for p in CENTRE:
        u=1
        while n%p==0:
            n//=p
            u*=p
        prev,data=data,[]
        k=u
        while k:
            data.extend((a*(u//k),b*k,c*(k-k//p)) for a,b,c in prev)
            k//=p
    assert n==1
    return data


def solve(periods,small):
    # Retain only conditions with no proper divisor in the input.
    # Test by factoring with the sieve and listing visited divisors.
    accepted=[]
    for t in periods:
        v=t
        ds=[1]
        while v>1:
            p=small[v]
            prev=ds[:]
            u=1
            while v%p==0:
                v//=p
                u*=p
                ds.extend(a*u for a in prev)
        if not any(d in periods and d<t for d in ds):
            accepted.append(t)
    M=1
    outside=[]
    block=[]
    for t in accepted:
        u=t
        for p in CENTRE:
            while u%p==0:
                u//=p
        M=lcm(M,t//u)
        if u==1:
            block.append(t)
        else:
            outside.append((t//u,u))
    answer=0
    weight=0
    for a,b,c in divisors(M):
        assert a*b==M
        weight+=c
        if any(a%t==0 for t in block):
            continue
        residual={u for g,u in outside if gcd(a,g)==g}
        singles={}
        edges=[]
        for u in residual:
            q=small[u]
            r=u
            while r%q==0:
                r//=q
            if r==1:
                singles[q]=min(u,singles.get(q,u))
            elif small[r]==r and q*r==u:
                edges.append((q,r))
        chances={}
        allowed=S
        for q,u in singles.items():
            absent=u-u//q
            chances[q]=S-(absent*S+u-2)//(u-1)
            allowed-=allowed//u
        for q,r in edges:
            chances.setdefault(q,S//q)
            chances.setdefault(r,S//r)
        live=[(q,r) for q,r in edges if chances[q]*chances[r]]
        allowed=upper(allowed*recursive(4,chances,live))
        answer+=c*allowed
    assert weight==M
    return upper(answer*10**9,S*M)


if __name__=='__main__':
    assert __debug__ and len(argv)==1
    check_memory(GIB)
    inputs={2:{37,53,73},59:set()}
    for row in records('orders'):
        inputs[int(row['p'])].add(int(row['t']))
    for p,t,_,_ in json.loads((HERE/'prime-periods.json').read_text()):
        inputs[p].add(t)
    with (HERE/'bridge-orders.csv').open(encoding='ascii') as f:
        rows=reader(f)
        assert next(rows)==['p','t','d','g']
        for p,t,d,g in rows:
            inputs[int(p)].add(int(t))
    small=sieve(max(max(ts) for ts in inputs.values()))
    for p,expected in ((2,134567286),(59,161492299)):
        ans=solve(inputs[p],small)
        print(p,len(inputs[p]),ans,flush=True)
        assert ans==expected
