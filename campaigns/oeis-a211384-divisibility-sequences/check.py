"""Finite audit of A211384 and the prime-power branch H3, through n = 10000."""

from math import gcd, lcm
from os import environ
from pathlib import Path
from sys import argv

from sympy import perfect_power


def audit(limit=10_000):
    divisors = [[] for _ in range(limit + 1)]
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            divisors[n].append(d)

    a = [0, 1, 3]
    jumps, candidates, powers = [], [], []
    for n in range(3, limit + 1):
        ds = divisors[n]
        primes = [p for p in ds if len(divisors[p]) == 2]
        multiple = lcm(*(a[d] for d in ds[:-1]))
        candidate = a[-1] + 1
        a.append(candidate + (-candidate) % multiple)
        jump = a[n] == candidate
        assert jump == all(candidate % a[n // p] == 0 for p in primes)
        if len(ds) > 2 and jump:
            jumps.append(n)

        if n < 26 or n % 2 == 0 or len(primes) < 2 or n % 15 == 0 or n % 33 == 0:
            continue
        if any(gcd(a[d], candidate - 1) != 1 for d in ds[:-1]):
            continue
        # The table increases strictly, so checking adjacent divisors suffices.
        if any(a[e] % a[d] for d, e in zip(ds, ds[1:])):
            continue
        candidates.append(n)
        # Every composite prime power is a perfect power. The converse can fail.
        if perfect_power(candidate):
            powers.append(n)

    assert a[1:7] == [1, 3, 4, 6, 7, 12]
    print("Composite unit jumps:", jumps)
    print("H3 before testing the next value for a composite prime power:", candidates)
    print("Perfect powers among those next values:", powers)
    return a


if __name__ == "__main__":
    if "A211384_BLOCKS" in environ:
        from scan import run
        run(int(environ["A211384_BLOCKS"]))
        raise SystemExit
    values = audit()
    if len(argv) == 2:
        # Optional local copy of https://oeis.org/A211384/b211384.txt
        lines = Path(argv[1]).read_text(encoding="utf-8").splitlines()
        data = [tuple(map(int, line.split())) for line in lines
                if line.strip() and not line.startswith("#")]
        assert data == list(enumerate(values[1:], 1))
        print("Matched all 10000 OEIS entries.")
