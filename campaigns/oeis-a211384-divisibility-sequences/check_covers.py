"""Small exact checks for covers.md, including the one-prime obstruction.

No large-table input is needed. The smooth-number theorem is an external
analytic input only for the general statement about all tests at fixed h.
"""
from fractions import Fraction
from itertools import combinations, product
from math import gcd, isqrt, prod

from wide_records import prefix

B = 100_000
Y = 1_000_000
SCALE = 10**16


def odd_primes():
    flags = bytearray([1])*(Y+1)
    for p in range(2, isqrt(Y)+1):
        if flags[p]:
            flags[p*p::p] = bytes(1+(Y-p*p)//p)
    return [p for p in range(3, Y+1, 2) if flags[p]]


def one(a, primes):
    cut = isqrt(B)
    fraction = Fraction(1, 2)
    tail = (SCALE+Y-1)//Y  # sum_{n>Y} n^{-2} <= 1/Y
    known = {}
    for p in primes:
        x = p*p
        if p <= cut:
            assert a[p] % 3 == 1
            while x <= B and a[x] % 3:
                x *= p
        if x <= B:
            fraction *= Fraction(x-1, x)
            known[p] = x
        else:
            tail += (SCALE+x-1)//x
    assert len(known) == 28 and known[3] == 27 and known[5] == 625
    lo = fraction - Fraction(tail, 2*SCALE)
    assert Fraction(4746, 10000) < lo < fraction < Fraction(474861, 10**6)
    print('Known first obstructions', len(known), 'tail ceiling in units 1e-16', tail)
    print('v2(E)=1 lower and upper, outward in units 1e-9',
          int(lo*10**9), -((-fraction*10**9)//1))


def subsets(u):
    return [frozenset(v) for j in range(1, len(u)+1) for v in combinations(u, j)]


def witness(a, u):
    """Literal squarefree tests, without putting 2 on the even side by default."""
    for sides in product((0, 1), repeat=len(u)):
        left = frozenset(p for p, t in zip(u, sides) if t == 0)
        right = u-left
        for d in (prod(left), 2*prod(left)):
            if gcd(a[d], a[prod(right)]) > 1:
                return left


def packing(events, primes, h):
    # Each event is a set u of primes with a prescribed left subset.
    D = 2**h-1
    cap = {s: Fraction(1, prod(s)) for u in events for s in subsets(u)}
    mass = {}
    for u in events:
        ss = subsets(u)
        mass[u] = min(cap[s] for s in ss)
        for s in ss:
            cap[s] -= mass[u]
    assert all(0 <= mass[u]*prod(u) <= 1 for u in events)
    assert all(any(cap[s] == 0 for s in subsets(u)) for u in events)
    W = sum(mass.values(), Fraction(0))
    assert sum(Fraction(1, prod(s)) for s in cap if not cap[s]) <= D*W
    best = Fraction(-1)
    for left in [frozenset()] + subsets(primes):
        keep = [u for u in events if u & left == events[u] and mass[u]]
        total = sum(mass[u] for u in keep)
        if total > best:
            best, chosen = total, keep
    assert best*2**h >= W
    # Exhaustively average over all preferred-side markings. The independent
    # retention probabilities are integrated out one at a time.
    no = [Fraction(0) for _ in range(len(chosen)+1)]
    for active in [frozenset()] + subsets(primes):
        value = Fraction(prod(p-1 for p in primes-active), prod(primes))
        no[0] += value
        for i, u in enumerate(chosen, 1):
            if u <= active:
                value *= 1-mass[u]*prod(u)/(2*D)
            no[i] += value
    assert no[0] == 1
    for i, u in enumerate(chosen):
        assert no[i+1] <= no[i]*(1-mass[u]/(4*D))
    return len(chosen)


def small(a, primes):
    ps = frozenset(primes[:7])
    assert 2*prod(sorted(ps)[-3:]) <= B
    for h in (1, 2, 3):
        events = {}
        for u in subsets(ps):
            if len(u) > h:
                continue
            side = witness(a, u)
            if len(u) == 1:
                assert side is None
            if len(u) == 2:
                p, q = u
                condition = (a[p*q] % 3 == 0 or gcd(a[2*p], a[q]) > 1
                             or gcd(a[2*q], a[p]) > 1)
                assert (side is not None) == condition
            if side is not None:
                events[u] = side
        print('h', h, 'violating supports', len(events), 'retained orientations',
              packing(events, ps, h))
    # Extra control for overlapping edges with actual saturation of a singleton.
    edges = {frozenset([p, q]): frozenset() for p, q in combinations(primes[:10], 2)}
    assert sum(Fraction(1, p) for p in primes[:9]) > 1
    packing(edges, frozenset(primes[:10]), 2)


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('enable assertions')
    a = prefix(B)
    ps = odd_primes()
    assert len(ps) == 78497
    one(a, ps)
    small(a, ps)
