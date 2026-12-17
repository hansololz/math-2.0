"""Outward-rounded upper bounds for power exponents avoiding the period bank.
Requires the earlier witness files plus bridge-orders.csv.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import prod
from sys import argv

from memory_guard import check_memory, GIB
from order_scan import prior, mark
from period_bank import validate
from period_crt import CORE, factor, full

D=10**20


def up(n,d=D):
    return -(-n//d)


def second(edges,w):
    """Upper Bonferroni for no edge, in D units."""
    total=squares=0
    nbr=defaultdict(int)
    sq=defaultdict(int)
    for p,q in edges:
        a=w[p]*w[q]
        total+=a
        squares+=a*a
        nbr[p]+=w[q]
        nbr[q]+=w[p]
        sq[p]+=w[q]**2
        sq[q]+=w[p]**2
    correction=sum(w[p]*(D-w[p])*(s*s-sq[p]) for p,s in nbr.items())
    num=2*D**4-2*D**2*total+total**2-squares+correction
    assert num>=0
    return min(D,up(num,2*D**3))


def avoid(edges,w,depth):
    if not edges:
        return D
    if not depth:
        return second(edges,w)
    degree=defaultdict(int)
    for p,q in edges:
        degree[p]+=w[q]
        degree[q]+=w[p]
    v=max(degree,key=lambda p:(degree[p]*w[p],-p))
    neighbors=set()
    rest=[]
    for p,q in edges:
        if v==p:
            neighbors.add(q)
        elif v==q:
            neighbors.add(p)
        else:
            rest.append((p,q))
    neg=avoid(rest,w,depth-1)
    mass=w[v]
    for q in sorted(neighbors):
        mass=up(mass*(D-w[q]))
    pos=avoid([(p,q) for p,q in rest if p not in neighbors and q not in neighbors],w,depth-1)
    return min(D,up((D-w[v])*neg+mass*pos))


def graph(single,edges,depth):
    weight=D
    for q,u in sorted(single.items()):
        weight=up(weight*(u-1),u)
    w={}
    for p,q in edges:
        for v in (p,q):
            u=single.get(v)
            w[v]=D//v if u is None else D*(u//v-1)//(u-1)
    active=[(p,q) for p,q in edges if w[p] and w[q]]
    return up(weight*avoid(active,w,depth)),len(active)


def calc(periods,depth,verbose=True):
    used=bytearray(max(periods)+1)
    heights=dict.fromkeys(CORE,1)
    central=[]
    conditions=defaultdict(list)
    ignored=0
    for t in sorted(periods):
        if used[t]:
            continue
        mark(used,t)
        f=factor(t)
        assert prod(f.values())==t
        g=1
        for p in CORE:
            a=f.pop(p,1)
            heights[p]=max(heights[p],a)
            g*=a
        if not f:
            central.append(g)
        elif len(f)==1 or (len(f)==2 and all(p==a for p,a in f.items())):
            conditions[g].append(f)
        else:
            ignored+=1
    total=survive=mass=0
    choices=[]
    for p,h in heights.items():
        a=1
        opts=[]
        while a<h:
            opts.append((a,h//a-h//(a*p)))
            a*=p
        opts.append((h,1))
        choices.append(opts)
    max_edges=0
    for state in product(*choices):
        m=prod(a for a,w in state)
        ways=prod(w for a,w in state)
        total+=ways
        if any(m%g==0 for g in central):
            continue
        survive+=1
        single={}
        edges=set()
        for g,tests in conditions.items():
            if m%g:
                continue
            for f in tests:
                if len(f)==1:
                    q,u=next(iter(f.items()))
                    single[q]=min(single.get(q,u),u)
                else:
                    edges.add(tuple(sorted(f)))
        fraction,n=graph(single,edges,depth)
        mass+=ways*fraction
        max_edges=max(max_edges,n)
    assert total==prod(heights.values()) and 0<=mass<=total*D
    if verbose:
        print('Minimal',len(central)+sum(map(len,conditions.values()))+ignored,
              'ignored',ignored,'max edges',max_edges,'states',survive,
              'scaled',up(mass,total),'per billion',up(mass*10**9,total*D),flush=True)
    return Fraction(mass,total*D)


def controls():
    for tests in ({11*23,11*31,23*31,2*11,3*23},
                  {11**2,11*23,2*23*31,6,3*31},
                  {2,9,11,11*23,31**2,3*23},
                  {11*23,23*31,31*41,41*11,11*31,23*41}):
        exact=full(tests)
        assert exact<=calc(tests,0,False)
        assert exact<=calc(tests,5,False)<=exact+Fraction(100,D)


if __name__=='__main__':
    assert __debug__ and len(argv)<=2
    depth=int(argv[1]) if len(argv)>1 else 4
    assert 0<=depth<=10
    check_memory(GIB)
    controls()
    extra=validate()
    for p in (2,59):
        print('Base',p,'branch depth',depth,flush=True)
        ans=calc(prior(p)|set(extra[p]),depth)
        if p==59:
            from check_lift import main
            main(False,False,ans)
