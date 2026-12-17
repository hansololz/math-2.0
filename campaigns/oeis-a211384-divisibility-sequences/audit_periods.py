"""Independent exact arithmetic audit for the two pure power period counts.

Condition on one prime valuation at a time in each component of the
periods. No fixed list of central primes or graph of pairs is needed.
"""
from collections import defaultdict
from datetime import datetime, timezone
from fractions import Fraction
from functools import lru_cache
from math import prod
from sys import argv
import json

from check_records import HERE, records
from memory_guard import check_memory,GIB


@lru_cache(maxsize=None)
def parts(t):
    out = {}
    p = 2
    while p*p<=t:
        while t%p==0:
            out[p] = out.get(p,1)*p
            t //= p
        p += 1
    if t>1:
        out[t] = t
    return out


def density(periods,until):
    calls = 0
    @lru_cache(maxsize=60000)
    def visit(state):
        nonlocal calls
        calls += 1
        if calls%1000==0:
            check_memory(GIB)
            if datetime.now(timezone.utc)>=until:
                raise TimeoutError
        if not state:
            return Fraction(1)
        if 1 in state:
            return Fraction(0)
        if len(state)==1:
            n = next(iter(state))
            return Fraction(n-1,n)
        # Split into coprime components by connecting periods sharing
        # a prime. The remaining counts are independent under CRT.
        groups = defaultdict(set)
        for t in state:
            for p in parts(t):
                groups[p].add(t)
        left = set(state)
        components = []
        while left:
            todo = [left.pop()]
            part = set(todo)
            while todo:
                t = todo.pop()
                for p in parts(t):
                    add = left & groups[p]
                    if add:
                        left.difference_update(add)
                        part.update(add)
                        todo.extend(add)
            components.append(frozenset(part))
        if len(components)>1:
            return prod(visit(c) for c in components)
        p = max(groups,key=lambda q:(len(groups[q]),-q))
        power = max(parts(t)[p] for t in groups[p])
        fixed = state-groups[p]
        d = 1
        total = 0
        while d<=power:
            w = power//d if d==power else power//d-power//(p*d)
            tests = fixed|{t//parts(t)[p] for t in groups[p] if parts(t)[p]<=d}
            total += w*visit(tests)
            d *= p
        return total/power
    v = visit(frozenset(periods))
    print('States',calls,'denominator bits',v.denominator.bit_length(),flush=True)
    visit.cache_clear()
    return v


def main(until):
    check_memory(GIB)
    tests = json.loads((HERE/'prime-periods.json').read_text())
    for p,expected in [(2,144332886),(59,172105834)]:
        ts = {int(r['t']) for r in records('orders') if int(r['p'])==p}
        if p==2:
            ts.update((37,53,73))
        ts.update(t for b,t,d,x in tests if b==p)
        x = density(ts,until)
        print(p,'upper per billion',-(-x.numerator*10**9//x.denominator),flush=True)
        assert (expected-1)*x.denominator<x.numerator*10**9<=expected*x.denominator
        from period_crt import full
        assert x == full(ts)
        print('Full rational value agrees for',p,flush=True)


if __name__=='__main__':
    if not __debug__ or len(argv)!=2:
        raise ValueError('Use a UTC deadline')
    main(datetime.fromisoformat(argv[1]))
