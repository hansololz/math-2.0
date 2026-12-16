"""A finite CRT tree with independent one-prime bounds at leaves.

All weights are integer upper bounds in units of 10^-24. Only terms at
indices <= N are inspected. Product cap H and cutoff Y control the size
of the partition. H*Y <= N covers the last branching step. The fixed
prime bands are a deliberate relaxation, explained in density.md.
"""
from array import array
from bisect import bisect_right
from datetime import datetime, timezone
from functools import lru_cache
from math import prod
from pathlib import Path
from sys import argv
from time import monotonic, process_time
import json

from density import cells, primes, UNIT
from masks import masks, CACHE


def up(a,b):
    return (a+b-1)//b


def times(w,x):
    return up(w*x,UNIT)


def score(blocks, H, Y, until, small=(5,3,2,2), label='test'):
    flags = masks(blocks)
    n = len(flags)-1
    basis = list(zip([2,3,5,7],small))
    M = prod(p**k for p,k in basis)
    assert __debug__ and M<=n and H*Y<=n and 11<=Y<=5000 and H>0
    ps = primes(n)[4:]
    K = bisect_right(ps,Y)
    start,cpu = monotonic(),process_time()
    # For each upper endpoint n//d the extension factor is any divisor <=d.
    caps = [d for d in (20000,4000,800,160,32,8,2,1) if n//d>Y]
    assert caps[-1]==1
    limits = [K]+[bisect_right(ps,n//d) for d in caps]
    assert limits[-1]==len(ps)
    leafcap = min(n//Y,20000)
    stats = [0,0,0]
    # Index a sub-divisor for each threshold; the largest one is a heuristic.
    # Removing larger primes first always produces an actual divisor.
    def sub(d,limit):
        if d<=limit:
            return d
        rem,r = d,1
        for p in smallps:
            while rem%p==0:
                if r*p>limit:
                    return r
                r *= p
                rem //= p
            if rem==1:
                return r
        return r
    smallps = [2,3,5,7]+ps[:K]

    @lru_cache(maxsize=150000)
    def grouped(j,d):
        # For this band multiply factors (q-1)/q separately per flag pattern.
        groups = {}
        for i in range(limits[j],limits[j+1]):
            q = ps[i]
            b = flags[d*q]
            if b:
                w = groups.get(b,UNIT)
                groups[b] = w-w//q
        return tuple(groups.items())

    @lru_cache(maxsize=400000)
    def band(j,d,m):
        w = UNIT
        for b,v in grouped(j,d):
            if b&m:
                w = times(w,v)
        return w

    @lru_cache(maxsize=250000)
    def outside(d,m):
        w = UNIT
        for j,limit in enumerate(caps):
            w = times(w,band(j,sub(d,limit),m))
        return w

    @lru_cache(maxsize=50000)
    def inside(d,m):
        w = UNIT
        ww = [w]*(K+1)
        for i in range(K-1,-1,-1):
            q = ps[i]
            if flags[d*q]&m:
                w -= w//q
            ww[i] = w
        return ww

    def side(d,m,i):
        if not m:
            return UNIT
        w = outside(d,m)
        if i<K:
            w = times(w,inside(sub(d,leafcap),m)[i])
        return w

    def walk(e,o,i):
        a,b = flags[e],flags[o]
        if a&b:
            stats[0] += 1
            return 0
        if i==K or e*o>H:
            stats[1] += 1
            return times(side(e,b,i),side(o,a,i))
        stats[2] += 1
        q = ps[i]
        return up((q-2)*walk(e,o,i+1)+walk(e*q,o,i+1)+walk(e,o*q,i+1),q)

    classes = sorted(cells(basis),key=lambda row:-row[-1])
    name = f'tree-{blocks}-{H}-{Y}-'+''.join(map(str,small))+'-'+label
    assert label.isalnum()
    dest = CACHE.parent/(name+'.jsonl')
    rows = [] if not dest.exists() else [json.loads(r) for r in dest.read_text().splitlines()]
    total = 0
    active = 0
    last = start
    for i,(e,o,count) in enumerate(classes):
        if i<len(rows):
            ee,oo,c,v = rows[i]
            assert (ee,oo,c)==(e,o,count)
        else:
            if datetime.now(timezone.utc)>=until or (CACHE/'hold-tree').exists():
                print('Pause after',i,'of',len(classes),flush=True)
                return
            v = walk(e,o,0)
            with dest.open('a',encoding='ascii') as f:
                f.write(json.dumps([e,o,count,v])+'\n')
        assert 0 <= v <= UNIT
        active += count
        total += count*v
        if monotonic()-last > 30:
            print(i+1,'of',len(classes),'upper',up(total+(M-active)*UNIT,M),
                  stats,round(monotonic()-start,1),flush=True)
            last = monotonic()
    assert active==M
    print(name,'upper / 10^24',up(total,M),'stats',stats,
          'wall',round(monotonic()-start,2),'cpu',round(process_time()-cpu,2),
          'cached',grouped.cache_info(),inside.cache_info(),flush=True)


if __name__=='__main__':
    blocks,H,Y = map(int,argv[1:4])
    score(blocks,H,Y,datetime.fromisoformat(argv[4]),label=argv[5])
