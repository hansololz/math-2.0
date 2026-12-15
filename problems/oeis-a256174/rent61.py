"""The opposite factor for B = 4 * 61**7. Independent of the p=61 grid."""
from math import isqrt
import os
from time import monotonic
from verify_three import verify
from four_cofactor import cases


def minimum(p, m, w, stop):
    """Minimum sum <= w giving a zero, or w+1. Both endpoint signs."""
    def halves(x, limit):
        # Word ordered from the boundary to the pivot.
        def visit(a, b, word, mass):
            if monotonic() > stop:
                raise TimeoutError("short blocks")
            if a == 0:
                yield mass, None, word
                return
            yield mass, m*b*pow(a, -1, p) % p, word
            for r in range(1, limit-mass+1):
                yield from visit((r*a+m*b) % p, m*a % p, word+(r,), mass+r)
        yield from visit(1, x, (), 0)

    # Pick the entry containing unit position ceil(total/2).
    # The right hand side is common to all endpoint conditions.
    rhs = {}
    best, witness = w+1, None
    for b, v, tail in halves(0, w//2):
        if v is None:
            if b < best:
                best, witness = b, (0, tail)
        elif v not in rhs or b < rhs[v][0]:
            rhs[v] = b, tail
    for sign in (0, 1, -1):
        for a, u, head in halves(sign, (w-1)//2):
            if u is None:
                if a < best:
                    best, witness = a, (sign, head)
                continue
            for r in range(1, best-a):
                hit = rhs.get((-r-u) % p)
                if hit and a+r+hit[0] < best:
                    best = a+r+hit[0]
                    witness = sign, head+(r,)+hit[1][::-1]
    if witness:
        sign, word = witness
        a, b = 1, sign
        for r in word:
            a, b = r*a+m*b, m*a
        assert a % p == 0 and sum(word) == best
    return best, witness


def main():
    assert __debug__
    start = monotonic()
    stop = start + int(os.getenv("BF_SEC", "120"))
    P, m, q = 32651873621, 385, 61**7
    assert P*m == 4*q+1 and not any(P % i == 0 for i in range(2, isqrt(P)+1))
    for p in (7, 19, 31, 61, 97, 197):
        for t in range(1, 6):
            from itertools import product
            best = 11
            for s in range(1, 11):
                for cuts in product((0, 1), repeat=s-1):
                    a, b, r = 1, 0, 1
                    for cut in (*cuts, 1):
                        if cut:
                            a, b, r = r*a+t*b, t*a, 1
                        else:
                            r += 1
                    if a*(a-b)*(a+b) % p == 0:
                        best = s
                        break
                if best == s:
                    break
            assert minimum(p, t, 10, stop)[0] == best
    w = int(os.getenv("BF_W", "35"))
    assert 1 <= w <= 38
    price, hit = minimum(P, m, w, stop)
    print("Short-block controls passed. Price, witness, seconds", price, hit,
          round(monotonic()-start, 3), flush=True)
    if os.environ["BF_RENT61"] == "1":
        return
    patterns = cases(4, 1)[61]
    assert len(patterns) == 2
    for kind, word in patterns:
        n, h = verify(61, 1, kind, word, 7, 24, stop, rate=4000, cofactor=4,
                      rent=(P, price))
        print("Closed", kind, word, n, h, round(monotonic()-start, 3), flush=True)
    print("Completed 61 +7 reserve", P, price, flush=True)
