"""Finite check of the edge sums in covers.md, with archived flags and terms.

Supply a UTC cutoff. Only the first 500 retained blocks are required.
Each row is an independent band and may be recomputed separately.
"""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from itertools import combinations
from math import gcd
from mmap import mmap, ACCESS_READ
from struct import unpack_from
from sys import argv

from check_covers import odd_primes
from check_records import records
from masks import CACHE, path
from memory_guard import check_memory, GIB
from wide_records import prefix, B

CUTS = (2, 11, 29, 97, 431, 1723, 7071)
S = 10**16


def band(lo, hi, primes, a, blocks, guard):
    guard()
    ps = [p for p in primes if lo < p <= hi]
    byblock = defaultdict(list)
    for p, q in combinations(ps, 2):
        byblock[(p*q-1)//B].append((p, q))
    total = three = any_edge = 0
    weights = [0]*3
    for i, pairs in sorted(byblock.items()):
        guard()
        assert 0 <= i < 500
        flags = path(i).read_bytes()
        with (CACHE/f'{i:05d}.bin').open('rb') as src, mmap(
                src.fileno(), 0, access=ACCESS_READ) as data:
            assert sha256(data).hexdigest() == blocks[i]['sha256']
            for p, q in pairs:
                n = p*q
                j = (n-1) % B
                start, stop = unpack_from('<II', data, 4*j)
                assert 4*(B+1) <= start < stop <= len(data)
                term = int.from_bytes(data[start:stop], 'little')
                hit = term % 3 == 0
                assert hit == bool(flags[2*j] & 2)
                if n < len(a):
                    assert a[n] == term
                edge = hit or gcd(a[2*p], a[q]) > 1 or gcd(a[2*q], a[p]) > 1
                total += 1
                three += hit
                any_edge += edge
                for k, keep in enumerate((True, hit, edge)):
                    if keep:
                        weights[k] += S//n
    assert total == len(ps)*(len(ps)-1)//2 and three <= any_edge <= total
    # Check the printed six-place floors by enclosing each unfloored sum.
    unit = S//10**6
    for v in weights:
        assert v//unit == (v+total)//unit
    print(lo, hi, len(ps), total, three, any_edge, *(x//unit for x in weights), flush=True)


if __name__ == '__main__':
    if not __debug__ or len(argv) != 2:
        raise ValueError('enable assertions and supply a UTC cutoff')
    until = datetime.fromisoformat(argv[1])

    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc) >= until:
            raise TimeoutError('stop at a block boundary')

    guard()
    a = prefix(B)
    ps = odd_primes()
    blocks = records('verification')
    for lo, hi in zip(CUTS, CUTS[1:]):
        band(lo, hi, ps, a, blocks, guard)
