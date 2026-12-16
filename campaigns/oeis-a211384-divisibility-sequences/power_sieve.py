"""Exact necessary tests for a prime power with exponent at least two.

Return a superset. We need no primality oracle for the base. If x=r^k,
r prime and k>=2, then either r is small, or r>1024 and some prime
e|k satisfies 10e < bit_length(x). In the second case x is an e-th
power modulo every prime ell = 1 mod e. Reject only on a failed test.
"""
from functools import cache
from math import gcd, isqrt, prod


def prime_trial(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


SMALL = tuple(p for p in range(2, 1025) if prime_trial(p))
PRODUCT = prod(SMALL)


@cache
def filters(e):
    # Fermat gives y^((ell-1)/e) in {0,1} mod ell for y an e-th power.
    rows = []
    j = 1
    while len(rows) < (7 if e <= 5 else 3):
        ell = e*j + 1
        if prime_trial(ell):
            rows.append((ell, j))
        j += 1
    return rows


@cache
def exponents(b):
    return tuple(e for e in range(2, b+1) if prime_trial(e))


def exact_root(x, e):
    if e == 2:
        r = isqrt(x)
    else:
        # Integer Newton iteration from a strict upper bound, stopping at
        # floor(x^(1/e)). Convexity keeps iterates >= that floor.
        r = 1 << ((x.bit_length()+e-1)//e)
        while True:
            s = ((e-1)*r + x // r**(e-1)) // e
            if s >= r:
                break
            r = s
    z = r**e
    if not z <= x < (r+1)**e:
        raise ArithmeticError((x, e, r))
    return r if z == x else None


def power_candidate(x):
    if x <= 3:
        return None
    g = gcd(x, PRODUCT)
    if g > 1:
        # If two distinct small primes divide x, x cannot be a prime power.
        if g not in SMALL or x == g:
            return None
        e = 0
        while x % g == 0:
            x //= g
            e += 1
        return (g, e) if x == 1 and e >= 2 else None
    for e in exponents((x.bit_length()-1)//10):
        for ell, j in filters(e):
            if pow(x % ell, j, ell) not in (0, 1):
                break
        else:
            r = exact_root(x, e)
            if r is not None:
                return r, e
    return None


def test():
    for p in (2, 3, 5, 7, 11, 13, 1019, 1031, 65537, 2**61-1):
        for k in (2, 3, 4, 5, 7, 8, 11, 17, 23, 41, 73):
            x = p**k
            r, e = power_candidate(x)
            assert e > 1 and r**e == x
            assert not power_candidate(x*p*19)
    assert power_candidate(161**2) is None
    assert power_candidate(4) == (2, 2)
    for e in (2,3,5,7,13,29):
        for b in (3, 5, 1025, 2**125+7):
            assert exact_root(b**e, e) == b
            assert exact_root(b**e-1, e) is None
            assert exact_root(b**e+1, e) is None


if __name__ == '__main__':
    test()
    print('Controls passed.')
