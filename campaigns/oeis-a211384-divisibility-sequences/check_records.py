"""Fast independent coverage checks on the archived summaries.

No cache needed. This verifies index counts, ranges, and modular
conditions. Recompute the sequence to verify the terms themselves.
"""
from collections import Counter
from csv import DictReader
from math import gcd, isqrt, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
N = 100_000_000
B = 100_000


def records(name):
    with (HERE / (name + ".csv")).open(encoding="ascii") as f:
        return list(DictReader(f))


def odd_multiples(n, d):
    return (n // d + 1) // 2


def allowed(n):
    # Count odd numbers divisible by neither 15 nor 33, before
    # removing the prime powers. Their common multiple is 165.
    return (odd_multiples(n, 1) - odd_multiples(n, 15)
            - odd_multiples(n, 33) + odd_multiples(n, 165))


def main():
    if not __debug__:
        raise ValueError("assertions required")
    odd = bytearray(b"\1") * (N // 2)
    odd[0] = 0
    for p in range(3, isqrt(N) + 1, 2):
        if odd[p // 2]:
            start = p * p // 2
            odd[start::p] = bytes(1 + (len(odd) - 1 - start) // p)

    def prime(x):
        return x == 2 or (2 < x < N and x % 2 and odd[x // 2])

    powers, squares = Counter(), Counter()
    for p in range(2, isqrt(N) + 1):
        if prime(p):
            x = p * p
            squares[(x-1) // B] += 1
            while x <= N:
                if p > 2 and x >= 26:
                    powers[(x-1) // B] += 1
                x *= p
    scan, h3 = records("verification"), records("h3")
    assert len(scan) == len(h3) == N // B
    digests = set()
    total = Counter()
    for i, (a, b) in enumerate(zip(scan, h3)):
        end = (i+1)*B
        assert end == int(a["end"]) == int(b["end"])
        assert len(bytes.fromhex(a["sha256"])) == 32
        digests.add(a["sha256"])
        lo = max(i*B, 25)
        count = odd.count(1, i*B//2, end//2) + (i == 0)
        assert count == int(a["primes"])
        assert squares[i] == int(a["squares_tested"])
        # No prime power is divisible by 15 or by 33.
        basic = allowed(end) - allowed(lo) - odd.count(1, (lo+1)//2, end//2) - powers[i]
        assert basic == int(b["basic"])
        assert 0 == int(b["hits"]) <= int(b["before_power"]) <= basic
        total.update(primes=count, squares=squares[i], basic=basic,
                     before_power=int(b["before_power"]))
    assert len(digests) == len(scan)
    assert total == dict(primes=5761455, squares=1229, basic=39691710, before_power=19783)
    print("Checked each block's prime, prime-square and basic H3 counts.", dict(total))
    least = list(map(int, (HERE/"least-primes.txt").read_text().splitlines()))
    assert least == sorted(set(least)) and len(least) == 3803
    assert all(3 < p < 10**7 and p != 11 and prime(p) for p in least)
    assert least[:5] == [5,7,13,17,19]
    full = records("all-exponents")
    limits = {int(row["p"]): int(row["j"]) for row in full}
    assert len(limits) == len(full) == 962
    assert Counter(limits.values()) == {2:941,3:16,4:5}
    assert all(prime(p) and 2 <= j <= 4 and p**j <= N for p,j in limits.items())
    assert sum(p <= 7071 for p in limits) == 720
    # Every witness uses a predecessor index through 9999. Recompute
    # that whole prefix with all proper divisors, independently of
    # the streamed cofactor recurrence for the large table.
    moduli = [1] * 10001
    terms = [0,1,3]
    for d in range(2, 10001):
        if d > 2:
            terms.append((terms[-1] // moduli[d] + 1) * moduli[d])
        for n in range(2*d,10001,d):
            moduli[n] = lcm(moduli[n], terms[d])
    assert [n for n in range(4,10001) if not prime(n)
            and terms[n] == terms[n-1]+1] == [10,25]
    complete = 0
    for row in full:
        p,j,g = (int(row[x]) for x in ("p","j","gcd"))
        assert 1 < g <= terms[p-1] and terms[p-1] % g == 0
        if p**j <= 10000:
            assert gcd(terms[p-1],terms[p**j]) == g
            complete += 1
    print("Recomputed all predecessor divisibilities and",complete,"full gcds.")
    print("Checked list shapes and prime indices.", len(least), len(limits))
    for name in ("families","orders"):
        seen = set()
        for row in records(name):
            p,j,t,d = (int(row[x]) for x in ("p","j","t","d"))
            assert prime(p) and 1 <= j <= 26 and p**j <= N
            assert 2 <= d <= N and 1 <= t <= 100000 and pow(p,t,d) == 1
            assert (p,t) not in seen
            seen.add((p,t))
            if t == 1:
                assert d == p-1 and limits[p] <= j
        print(name, len(seen), "modular witnesses checked. Gcds require the full run.")


if __name__ == "__main__":
    main()
