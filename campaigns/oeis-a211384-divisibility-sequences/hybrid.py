"""Combine the joint CRT tree and separate decreasing events at its leaves.

The evaluation uses a suffix vector indexed by the last prime considered.
Each vector entry is rounded upwards. The proof is in density.md.
"""
from bisect import bisect_right
from collections import defaultdict
from datetime import datetime, timezone
from functools import lru_cache
from math import prod,isqrt
from sys import argv
from time import monotonic,process_time
import json

from density import cells,UNIT
from masks import masks,CACHE
from sides import OneSide,up,mul,Stop


class Suffix(OneSide):
    def __init__(self,flags,until,K,cap):
        super().__init__(flags,[2,3,5,7],until)
        self.K = bisect_right(self.ps,K)
        self.base += self.ps[:self.K]
        self.cap = cap
        assert cap*K<=self.n
        self.memo = {}

    def divisor(self,d):
        if d<=self.cap:
            return d
        r = 1
        for p in self.base:
            while not d%p:
                if r*p > self.cap:
                    return r
                r *= p
                d //= p
            if d==1:
                return r
        return r

    def vector(self,d,m):
        # Modify only the outermost pass of OneSide.rec so all start
        # positions are saved. Larger primes outside this node use tails.
        self.guard()
        ps,flags,K = self.ps,self.flags,self.K
        size = self.n//d
        hi = bisect_right(ps,size)
        mid = bisect_right(ps,isqrt(size))
        assert hi>=K
        suffix = [UNIT]*(K+1)
        self.visits += hi
        extra = UNIT
        for b,w in self.tails(d).items():
            if b&m:
                extra = mul(extra,w)
        conditional = []
        v = UNIT
        for i in range(mid):
            p = ps[i]
            bound = size//p
            while hi>mid and ps[hi-1]>bound:
                hi -= 1
                q = ps[hi]
                if flags[d*q]&m:
                    v -= v//q
                if hi<=K:
                    suffix[hi] = v
            conditional.append(v)
        while hi>mid:
            hi -= 1
            q = ps[hi]
            if flags[d*q]&m:
                v -= v//q
            if hi<=K:
                suffix[hi] = v
        for i in range(mid-1,-1,-1):
            p = ps[i]
            w = 0 if flags[d*p]&m else mul(self.rec(d*p,m,i+1),conditional[i])
            v = up((p-1)*v+w,p)
            if i<=K:
                suffix[i] = v
        # When hi == K at the outset, suffix[K] is indeed one.
        return [mul(z,extra) for z in suffix]

    def side(self,d,m,i):
        if not m:
            return UNIT
        d = self.divisor(d)
        key = (d,m)
        values = self.memo.get(key)
        if values is None:
            values = self.vector(d,m)
            self.memo[key] = values
        return values[i]


def hybrid(blocks,H,Y,cap,until,label):
    assert __debug__ and label.isalnum() and 11<=Y<=2000
    t, cpu = monotonic(),process_time()
    small = [(2,5),(3,3),(5,2),(7,2)]
    M = prod(p**h for p,h in small)
    assert max(H*Y,M,cap*Y) <= blocks*100000 and 0 < cap <= 100000
    flags = masks(blocks)
    engine = Suffix(flags,until,Y,cap)
    stats = [0,0,0]
    if label=='overlap':
        # Condition independent sides on avoiding simultaneous membership
        # at each prime. Upper-bound the reciprocal normalizing factor.
        last = 100000
        correction = [None]*(engine.K+1)
        factor = up(UNIT*last,last-1)
        for i in reversed(range(bisect_right(engine.ps,last))):
            q = engine.ps[i]
            factor = up(factor*(q-1)**2,q*(q-2))
            if i<=engine.K:
                correction[i] = factor
        assert all(c>=UNIT for c in correction)

    def walk(e,o,i):
        a,b = flags[e],flags[o]
        if a&b:
            stats[0]+=1
            return 0
        if i==engine.K or e*o>H:
            stats[1]+=1
            if stats[1]%20000==0:
                engine.guard()
            x,y = engine.side(e,b,i),engine.side(o,a,i)
            basic = mul(x,y)
            if label!='overlap' or (a|b)==511:
                return basic
            # One extra prime cannot occur on both sides, even when its
            # first appearance would be via primes outside the joint tree.
            free = 511^(a|b)
            bit = free & -free
            u = min(x,engine.side(e,b|bit,i))
            v = min(y,engine.side(o,a|bit,i))
            both = up(x*y-(x-u)*(y-v),UNIT)
            return min(basic,mul(both,correction[i]))
        stats[2]+=1
        p = engine.ps[i]
        if label in ('valuations','overlap'):
            power = p
            # Partition mod p^h with the maximum h satisfying eo*p^h <= N.
            while power*p*e*o<=engine.n:
                power *= p
            v = (power-power//p*2)*walk(e,o,i+1)
            u = power
            while u>1:
                weight = 1 if u==power else (power//u)-(power//u//p)
                v += weight*(walk(e*u,o,i+1)+walk(e,o*u,i+1))
                u //= p
            return up(v,power)
        return up((p-2)*walk(e,o,i+1)+walk(e*p,o,i+1)+walk(e,o*p,i+1),p)

    classes = sorted(cells(small),key=lambda row:-row[-1])
    name = f'hybrid-{blocks}-{H}-{Y}-{cap}-{label}'
    dest = CACHE.parent/(name+'.jsonl')
    rows = [] if not dest.exists() else [json.loads(r) for r in dest.read_text().splitlines()]
    total = active = 0
    last = t
    print(name,'resume',len(rows),flush=True)
    try:
        for i,(e,o,count) in enumerate(classes):
            if i<len(rows):
                ee,oo,c,v = rows[i]
                assert (ee,oo,c)==(e,o,count)
            else:
                engine.guard()
                v = walk(e,o,0)
                with dest.open('a',encoding='ascii') as f:
                    f.write(json.dumps([e,o,count,v])+'\n')
            assert 0<=v<=UNIT
            active += count
            total += count*v
            if monotonic()-last > 30:
                print(i+1,'of',len(classes),'upper',up(total+(M-active)*UNIT,M),
                      stats,len(engine.memo),'vectors',engine.visits,'visits',
                      round(monotonic()-t,1),flush=True)
                last = monotonic()
    except Stop:
        print('Time or pause cut. Resume from last row.',flush=True)
        return
    assert active==M
    print(name,'upper / 10^24',up(total,M),'stats',stats,'vectors',len(engine.memo),
          'visits',engine.visits,'wall',round(monotonic()-t,2),
          'cpu',round(process_time()-cpu,2),flush=True)


if __name__=='__main__':
    hybrid(*map(int,argv[1:5]),datetime.fromisoformat(argv[5]),argv[6])
