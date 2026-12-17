"""Link all 962 early witnesses to retained blocks and the extension ledger.

Uses the absolute cutoff argument to stop at a block boundary if requested.
"""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from json import loads
from math import gcd
from mmap import ACCESS_READ, mmap
from struct import unpack_from
from sys import argv

from check_records import records, B
from masks import CACHE
from memory_guard import check_memory, GIB
from wide_records import WORK, prefix


def check(until):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc) >= until:
            raise TimeoutError('stop after completed block')

    guard()
    rows = records('all-exponents')
    targets = defaultdict(list)
    for r in rows:
        p, j, g = (int(r[k]) for k in ('p', 'j', 'gcd'))
        targets[(p**j-1)//B].append((p, j, g))
    scans = records('verification')
    a = prefix(10000)
    direct = saved = 0
    for i in range(500):
        if not targets[i]:
            continue
        guard()
        with (CACHE/f'{i:05}.bin').open('rb') as f, mmap(f.fileno(), 0, access=ACCESS_READ) as data:
            assert sha256(data).hexdigest() == scans[i]['sha256']
            for p, j, g in targets[i]:
                left, right = unpack_from('<II', data, 4*((p**j-1) % B))
                assert 4*(B+1) <= left < right <= len(data)
                assert gcd(int.from_bytes(data[left:right], 'little'), a[p-1]) == g > 1
                direct += 1
    print('Retained values matched', direct, flush=True)
    with (WORK/'extended.jsonl').open() as f:
        for i in range(500, 1000):
            guard()
            row = loads(next(f))
            assert row['end'] == (i+1)*B and row['sha256'] == scans[i]['sha256']
            triples = set(map(tuple, row['families']))
            for p, j, g in targets[i]:
                assert (p, j, g) in triples and g > 1
                saved += 1
    assert direct+saved == len(rows) == 962
    print('Extension ledger matched', saved)


if __name__ == '__main__':
    if not __debug__ or len(argv) != 2:
        raise ValueError('enable assertions and supply a UTC cutoff')
    check(datetime.fromisoformat(argv[1]))
