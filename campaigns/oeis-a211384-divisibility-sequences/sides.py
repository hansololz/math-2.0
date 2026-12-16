"""Exact one-sided CRT bounds. See density.md for the separation proof.

For each of the two sides keep every obstruction from a product of a
prefix of included primes and one other prime. A necessary event for all
subproducts is decreasing and is contained in this easier event.
"""
from bisect import bisect_right
from datetime import datetime, timezone
from functools import lru_cache
from math import isqrt, prod
from time import monotonic, process_time
from sys import argv
import json

from density import cells, primes, UNIT
from masks import masks, CACHE
from memory_guard import check_memory


def up(x,y):
    return (x+y-1)//y


def mul(x,y):
    return up(x*y, UNIT)


class Stop(Exception):
    pass


class OneSide:
    def __init__(self, flags, base, until):
        self.flags = flags
        self.n = len(flags)-1
        self.base = base
        self.ps = [p for p in primes(self.n) if p > base[-1]]
        self.until = until
        self.calls = self.visits = 0

    def guard(self):
        check_memory()
        if datetime.now(timezone.utc) >= self.until or (CACHE/'hold-sides').exists():
            raise Stop()

    def rec(self, d, mask, lo):
        # The primes to be considered in this node are exactly those in
        # ps[lo:hi]. Apart from this range there are no untested assumptions.
        self.calls += 1
        if not self.calls%4096:
            self.guard()
        ps,flags = self.ps,self.flags
        size = self.n//d
        hi = bisect_right(ps,size,lo)
        if hi <= lo:
            return UNIT
        self.visits += hi-lo
        mid = bisect_right(ps,isqrt(size),lo,hi)
        conditional = []
        v = UNIT
        for i in range(lo,mid):
            p = ps[i]
            # Larger primes outside the child's range still see divisor d.
            bound = size//p
            while hi>mid and ps[hi-1]>bound:
                hi -= 1
                q = ps[hi]
                if flags[d*q]&mask:
                    v -= v//q
            conditional.append(v)
        # If none of the small primes divides this side, only individual
        # obstructions can remain among d times a product of these primes.
        while hi>mid:
            hi -= 1
            q = ps[hi]
            if flags[d*q]&mask:
                v -= v//q
        for i in range(mid-1,lo-1,-1):
            p = ps[i]
            w = 0 if flags[d*p]&mask else mul(self.rec(d*p,mask,i+1),conditional[i-lo])
            v = up((p-1)*v+w,p)
        return v

    @lru_cache(maxsize=4096)
    def tails(self,d):
        # If the whole base index d is too large, strip its largest factor
        # until the product fits. Use each disjoint prime interval once.
        if d==1:
            return {}
        p = next(p for p in reversed(self.base) if d%p==0)
        sub = d//p
        out = self.tails(sub).copy()
        ps,flags = self.ps,self.flags
        for i in range(bisect_right(ps,self.n//d),bisect_right(ps,self.n//sub)):
            q = ps[i]
            b = flags[q*sub]
            if b:
                v = out.get(b,UNIT)
                out[b] = v-v//q
        return out

    def run(self,d,m):
        self.guard()
        if not m:
            return UNIT
        if self.flags[d]&m:
            return 0
        v = self.rec(d,m,0)
        for b,w in self.tails(d).items():
            if b&m:
                v = mul(v,w)
        return v


def run(blocks, code, until, label):
    t, cpu = monotonic(),process_time()
    base = (2,3,5,7,11,13,17,19,23)[:len(code)]
    assert 1<=len(code)<=len(base) and all(c in '123456789' for c in code)
    assert label.isalnum() and __debug__
    factors = list(zip(base,map(int,code)))
    M = prod(p**k for p,k in factors)
    flags = masks(blocks)
    assert M<len(flags)
    calc = OneSide(flags,base,until)
    classes = cells(factors)
    needed = set()
    for e,o,w in classes:
        if not flags[e]&flags[o]:
            needed.update(((e,flags[o]),(o,flags[e])))
    name = f'sides-{blocks}-{code}-{label}'
    dest = CACHE.parent/(name+'.jsonl')
    results = {}
    if dest.exists():
        for line in dest.read_text().splitlines():
            d,m,v = json.loads(line)
            assert (d,m) in needed and 0 <= v <= UNIT
            results[d,m] = v
    last = t
    print(name,len(classes),'classes',len(needed),'queries, starting after',len(results),flush=True)
    try:
        with dest.open('a',encoding='ascii') as f:
            for d,m in sorted(needed):
                if (d,m) in results:
                    continue
                v = calc.run(d,m)
                assert 0<=v<=UNIT
                results[d,m] = v
                f.write(json.dumps([d,m,v])+'\n')
                f.flush()
                if monotonic()-last>30:
                    print('checked',len(results),'of',len(needed),calc.visits,'visits at',d,m,
                          round(monotonic()-t,1),'seconds',flush=True)
                    last = monotonic()
    except Stop:
        print('Paused',len(results),'of',len(needed),flush=True)
        return
    upper = sum(w*mul(results[e,flags[o]],results[o,flags[e]]) for e,o,w in classes
                if not flags[e]&flags[o])
    print(name,'upper / 10^24',up(upper,M),'nodes',calc.calls,'visits',calc.visits,
          'wall',round(monotonic()-t,2),'cpu',round(process_time()-cpu,2),flush=True)


if __name__=='__main__':
    run(int(argv[1]),argv[2],datetime.fromisoformat(argv[3]),argv[4])
