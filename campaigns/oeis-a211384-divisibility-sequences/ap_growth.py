"""Check the finite prime supply for ap-growth.md's progression argument."""
from bisect import bisect_right
from fractions import Fraction
from math import gcd, isqrt, prod

LO, HI = 500_000_000, 8_000_000_000
Q, B, NEED = 3168, 545, 2521


def upper(x):
    return 1117 * x // 1000


def sieve():
    # Sieve only t=B+Q*j in (LO,upper(HI)]. All possible sieving
    # primes are strictly smaller than LO, so none needs retaining.
    limit = isqrt(upper(HI))
    assert limit < LO and gcd(B, Q) == 1
    small = bytearray([1]) * (limit + 1)
    first = (LO - B) // Q + 1
    size = (upper(HI) - B) // Q + 1 - first
    alive = bytearray([1]) * size
    for p in range(2, limit + 1):
        if not small[p]:
            continue
        if p * p <= limit:
            small[p*p::p] = bytes((limit - p*p) // p + 1)
        if Q % p:
            i = (-B * pow(Q, -1, p) - first) % p
            if i < size:
                alive[i::p] = bytes((size - 1 - i) // p + 1)
    return [B + Q * (first + i) for i, v in enumerate(alive) if v]


def event_check(ps):
    # Only the departure of a prime from the left can lower the count.
    i = j = 0
    best = (len(ps), LO)
    while True:
        x = ps[i-1] if i else LO
        if x > HI:
            break
        while j < len(ps) and ps[j] <= upper(x):
            j += 1
        best = min(best, (j - i, x))
        if i == len(ps):
            break
        i += 1
    print(len(ps), "sieved primes, minimum and location", best, flush=True)
    assert best[0] >= NEED


def independent_lower_bound(ps):
    # The input is just candidate witnesses. Certify primality independently
    # by coprimality to a multiple of every possible least prime divisor.
    # No completeness or correctness of sieve() is needed for this check.
    m = isqrt(8_936_000_000)
    factors = [i for i in range(2, m + 1)
               if all(i % j for j in range(2, isqrt(i) + 1))]
    test = prod(factors)
    assert all(500_000_000 < t <= 8_936_000_000 and t % 3168 == 545
               and gcd(t, test) == 1 for t in ps)
    assert all(a < b for a, b in zip(ps, ps[1:]))
    low, blocks = 500_000_000, 0
    least = len(ps)
    while low <= 8_000_000_000:
        high = min(low + low // 200, 8_000_000_000)
        count = bisect_right(ps, low * 1117 // 1000) - bisect_right(ps, high)
        assert count >= 2521
        least = min(least, count)
        low, blocks = high + 1, blocks + 1
    print(blocks, "closed intervals, minimum common prime count", least)


def constants():
    assert sum(gcd(i, Q) == 1 for i in range(Q)) == 960
    assert Fraction(272, 100)**45 < HI**2
    assert Fraction(27, 10)**24 > upper(HI)
    delta = Fraction(117, 960000) - Fraction(2117, 840 * 22500)
    assert HI * delta > NEED * 24
    assert 2 * 1117 * 2 * 1117 < 5 * 1000**2
    print("analytic lower bound exceeds", HI * delta // 24)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    constants()
    primes = sieve()
    event_check(primes)
    independent_lower_bound(primes)
