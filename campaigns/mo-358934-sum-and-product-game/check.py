"""Exact finite suffix games after five ignorance statements and a chain
of positive retrospectives followed by a negative retrospective, MO 358934.
No clipping of the initial positive-integer world set.
"""
from collections import Counter
from functools import lru_cache
from math import isqrt
from time import perf_counter

# Edges are unordered worlds represented by (sum, product).
def neighbors(side, n):
    if side == 0:
        for a in range(1, n // 2 + 1):
            b = n-a
            p = a*b
            if p >= 8 and (a != 1 or any(p%d == 0 for d in range(2,isqrt(p)+1))):
                yield p
    else:
        for a in range(1,isqrt(n)+1):
            if n % a == 0:
                yield a + n//a

def boundary(side, current, removed):
    edges=set()
    for x in current:
        for y in neighbors(side,x):
            if y not in removed[1-side]:
                edges.add((x,y) if not side else (y,x))
    return frozenset(edges)

def layers(n):
    removed=[set(),set()]
    current={7}
    for j in range(n):
        side=j%2
        K=boundary(side,current,removed)
        nxt=projection(K,1-side)
        neg={y for y in nxt if any(x not in current and x not in removed[side]
            for x in neighbors(1-side,y))}
        yield j,K,1-side,frozenset(neg)
        removed[side].update(current)
        current=nxt

def projection(E,s):return {e[s] for e in E}
def degree(E,s):return Counter(e[s] for e in E)

def solve(E,s,D,limit=10000):
    # E publicly possible, s next speaker, D observations where speaker did
    # not know the previous claim, B actual edges having this public history.
    # If a profile can announce the pair it should always do so. No other
    # public update depends on what this profile says in counterfactual worlds.
    calls=Counter()
    @lru_cache(800)
    def rec(K,i,neg,B,passed):
        calls['states']+=1
        if calls['states']>limit:raise OverflowError
        d=degree(K,i)
        live=frozenset(e for e in B if d[e[i]]>1)
        if not live:return True
        if not neg and min(d.values())>1 and min(degree(K,1-i).values())>1:
            calls['stable']+=1
            return False
        opts=sorted({e[i] in neg for e in live})
        for mask in range(1<<len(opts)):
            # Set bit means ignorance, unset means truthful retrospective.
            policy={v:2 if mask&(1<<k) else int(v) for k,v in enumerate(opts)}
            ok=True
            for a in sorted(set(policy.values())):
                kept=frozenset(e for e in K if (d[e[i]]>1 if a==2 else int(e[i] in neg)==a))
                actual=frozenset(e for e in live if policy[e[i] in neg]==a)
                skip=kept==K and actual==B and not neg
                if skip and passed:ok=False;break
                lost=frozenset(projection(K-kept,1-i)&projection(kept,1-i))
                if not rec(kept,1-i,lost,actual,skip):
                    ok=False
                    break
            if ok:return True
        return False
    try:out=rec(E,s,D,E,False)
    except (OverflowError,RecursionError):out='budget'
    calls['hits']=rec.cache_info().hits
    rec.cache_clear()
    return out,dict(calls)

def impossible(E,s,D,limit=10000):
    """Edges for which even an individually selected continuation would fail."""
    count=Counter()
    @lru_cache(3000)
    def rec(K,i,neg,passed):
        count['states']+=1
        if count['states']>limit:raise OverflowError
        d=degree(K,i)
        unknown=frozenset(e for e in K if d[e[i]]>1)
        if not unknown:return frozenset()
        if not neg and K==unknown and min(degree(K,1-i).values())>1:
            count['stable']+=1
            return K
        def step(kept):
            if not kept:return frozenset()
            skip=kept==K and not neg
            if skip and passed:return kept
            lost=frozenset(projection(K-kept,1-i)&projection(kept,1-i))
            return rec(kept,1-i,lost,skip)
        a=step(unknown)
        if not a or K==unknown and not neg:return a
        result=set()
        for b in [False,True]:
            if any((e[i] in neg)==b for e in a):
                J=frozenset(e for e in K if (e[i] in neg)==b)
                result.update(a & step(J))
        return frozenset(result)
    try:out=rec(E,s,D,False)
    except (OverflowError,RecursionError):out=None
    count['hits']=rec.cache_info().hits
    rec.cache_clear()
    return out,dict(count)

if __name__=='__main__':
    start=perf_counter()
    for j,K,i,D in layers(7):
        print(j,len(K),len(projection(K,1-i)),len(projection(K,i)),len(D),
              sum(d==1 for d in degree(K,i).values()),solve(K,i,D,20000 if j<6 else 3000),
              round(perf_counter()-start,3),flush=True)
        if j<3:print(sorted(K),flush=True)
