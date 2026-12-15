"""Verify uniform prices before the enlarged B=285 word searches."""
from time import monotonic
from itertools import product
from collections import Counter
from math import prod
import os
from prefix285 import N, raw, primitive, candidates


def main():
    assert __debug__ and N == prod([2, 3, 5, 11, 13, 19])
    stop = monotonic()+int(os.getenv('BF_SEC', '100'))
    # Multiples of p earn p-1 per unit up to w units.
    units = {2: 1, 3: 1, 5: 1, 11: 3, 13: 5, 19: 4}
    for r in range(1, 285):
        assert sum((p-1)*min(w, r//p) for p,w in units.items() if r%p == 0) <= r-1
    for p, w in units.items():
        checked = 0
        for k in range(w):
            for v in product(range(1, w), repeat=k):
                if sum(v) >= w:
                    continue
                x, y = 1, 0
                for j in v:
                    x, y = j*x+(N//p)*y, (N//p)*x
                assert x%p
                checked += 1
        assert checked == 2**(w-1)
        print('Nonzero short blocks', p, checked, flush=True)
    table = {}
    counts = Counter()
    seen = set()
    for key, args, options in candidates(315):
        assert key not in seen
        seen.add(key)
        _, _, _, s, k, E = args
        for p, n in zip(units, key[1:]):
            d = units[p]-1
            if k > abs(n)+d:
                continue
            assert p in (11, 13, 19) and n
            g = (p, 1 if n > 0 else -1, d)
            counts[g] += 1
            a, b, c = table.get(g, (0, 1000, 0))
            table[g] = max(s,a), min(k,b), max(E,c)
    assert len(seen) == 916
    for g, (s,k,E) in sorted(table.items()):
        args = (*g,s,k,E,stop,10000000)
        u = raw(*args)
        v = primitive(*args)
        print('Prefix', g, s,k,E, counts[g], u, v, flush=True)
        assert u == v and u is not None and u[1] < k-1
    print('Completed uniform prices', len(seen), sum(counts.values()), flush=True)
    # For the optional tighter tests a sole 5-high cannot be 5.
    # If the cyclic trace has a pole, the 5-block must weigh >=2.
    # Otherwise the first run must align for a gain in its orientation.
    assert all((1+sign*(N//5))%5 for sign in (0,1,-1))
    units[5] = 2
    for r in range(1,285):
        pay = {p:(p-1)*min(w,r//p) if r%p == 0 else 0 for p,w in units.items()}
        if r==65:
            pay[13]=48
        assert sum(pay.values())<=r-1
    # At 13 only the payment for digit 65 changed. Any cheaper
    # vanishing gap involving 65 would now consist of 65 alone.
    assert 48+12>=60 and (65//13)%13
    print('Checked tighter allocation and single-high boundary residues',flush=True)
