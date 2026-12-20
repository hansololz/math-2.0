"""Cross-file arithmetic for the A211384 archive, without the large cache.

This checks metadata and saved residues. It cannot substitute for either
recurrence pass. Run with Python assertions enabled, from the project root.
"""
from collections import Counter
from hashlib import sha256
from json import loads
from math import gcd, isqrt
from sys import argv

from check_records import records
from wide_records import prefix

SIZE = 100_000
BOUND = 1_074_000_000
STAGES = [('verification', 1000), ('wide', 1000), ('wide-extra', 685),
          ('stream', 2685), ('twin', 5370)]


def prime_counts(n):
    """Count primes by sieving distinct floor quotients, without a table to n."""
    h = isqrt(n)
    keys = [n//i for i in range(1, h+1)]
    keys.extend(range(min(h, keys[-1]-1), 0, -1))
    count = {x: x-1 for x in keys}  # all numbers from 2 to x
    primes = []
    for p in range(2, h+1):
        if count[p] == count[p-1]:
            continue
        primes.append(p)
        # Remove just the composites with least prime factor p. Processing
        # x in decreasing order keeps count[x//p] at the previous stage.
        earlier = count[p-1]
        for x in keys:
            if x < p*p:
                break
            count[x] -= count[x//p] - earlier
    assert count[h] == len(primes)
    return count[n], primes


def scans():
    digests = set()
    ordered = sha256()
    before = None
    total = Counter()
    bits = 1
    end = 0
    for name, size in STAGES:
        data = records(name)
        assert len(data) == size
        for row in data:
            end += SIZE
            assert int(row['end']) == end
            last = int(row['bits'])
            assert last >= bits
            payload = int(row['bytes']) - 4*(SIZE+1)
            assert SIZE*((bits+7)//8) <= payload <= SIZE*((last+7)//8)
            bits = last
            digest = bytes.fromhex(row['sha256'])
            assert len(digest) == 32 and digest not in digests
            ordered.update(digest)
            digests.add(digest)
            if 'seed' in row:
                seed = bytes.fromhex(row['seed'])
                assert len(seed) == 32 and (before is None or before == seed)
                before = bytes.fromhex(row['last'])
                assert len(before) == 32
            assert loads(row['jumps']) == ([10, 25] if end == SIZE else [])
            if name == 'verification':
                assert loads(row['prime_powers']) == (
                    [[3, 2, 2], [13, 5, 2], [19, 11, 2]] if end == SIZE else [])
                assert loads(row['square_hits']) == []
            else:
                assert loads(row['powers']) == []
            total.update({k: int(row[k]) for k in ('primes', 'squares_tested', 'bytes')})
    if BOUND==1074000000:
        assert bits==28255
    else:
        assert 28255<=bits<=40960
    assert end == BOUND and len(digests) == BOUND//SIZE
    print('Ordered SHA-256 of block digests', ordered.hexdigest())
    count, primes = prime_counts(end)
    assert count == total['primes'] and len(primes) == total['squares_tested']
    print('Range 1 to', end, 'composites', end-1-count, dict(total))
    return set(primes)


def witnesses(primes):
    a = prefix(isqrt(BOUND))
    first = {}
    for r in records('all-exponents'):
        p, j, g = (int(r[k]) for k in ('p', 'j', 'gcd'))
        assert p in primes and p not in first and j >= 2 and p**j <= 100_000_000
        assert g > 1 and a[p-1] % g == 0
        if p**j < len(a):
            assert gcd(a[p-1], a[p**j]) == g
        first[p] = j
    assert len(first) == 962
    remaining = set()
    for p in primes:
        n = p*p
        while n <= BOUND:
            if n > 100_000_000:
                remaining.add(n)
            n *= p
    files=['wide-gcd','wide-gcd-extra','stream-gcd','twin-gcd']
    if BOUND>1074000000:
        files.append('continuation-gcd')
    for name in files:
        if name=='continuation-gcd':
            assert Counter(first.values())=={2:2711,3:33,4:6}
        for r in records(name):
            n, p, j, x, g = (int(r[k]) for k in ('n', 'p', 'j', 'residue', 'gcd'))
            assert p in primes and j >= 2 and n == p**j
            remaining.remove(n)  # also detects duplicates across stages
            assert 0 <= x < a[p-1] and gcd(x, a[p-1]) == g
            if g > 1:
                first[p] = min(j, first.get(p, j))
    assert not remaining and first[5] == 3
    counts = Counter(first.values())
    if BOUND==1074000000:
        assert counts == {2: 2711, 3: 33, 4: 6}
    print('Prime bases', len(first), 'by first stored exclusion', dict(sorted(counts.items())))


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('enable assertions')
    assert prime_counts(100) == (25, [2, 3, 5, 7])
    assert len(argv)<=2
    if len(argv)==2:
        extra=int(argv[1])-BOUND//SIZE
        assert 0<extra<=21475-10740
        STAGES.append(('continuation',extra))
        BOUND+=extra*SIZE
    witnesses(scans())
