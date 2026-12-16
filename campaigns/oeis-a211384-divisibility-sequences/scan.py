"""Incremental A211384 search with exact cofactor recurrence and power sieve.

Run via check.py with A211384_BLOCKS set to the total number of 100000
term blocks wanted. The scratch cache can be recreated from nothing.
The second pass in confirm.py is separate. No network dependencies.
"""
from array import array
from datetime import datetime, timezone
from hashlib import sha256
from math import isqrt, lcm
from mmap import mmap, ACCESS_READ
from os import environ
from pathlib import Path
from shutil import disk_usage
from time import monotonic, process_time
import json
from memory_guard import check_memory
from power_sieve import power_candidate, test

B = 100_000
ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / '.local' / 'a211384-run' / 'table'
MANIFEST = CACHE / 'blocks.jsonl'
UTC = timezone.utc


def smallest_factors(n):
    # Smallest prime divisor of each composite, zero for primes.
    if n >= 2**32:
        raise ValueError(n)
    s = array('H', [0]) * (n+1)
    for p in range(2,isqrt(n)+1):
        if not s[p]:
            for m in range(p*p, n+1, p):
                if not s[m]:
                    s[m] = p
    return s


def cofactors(n, s, term):
    m = n
    result = []
    while m > 1:
        p = s[m] or m
        result.append(term(n//p))
        m //= p
        while m % p == 0:
            m //= p
    return result


def path(i):
    return CACHE / f'{i:05d}.bin'


class Table:
    def __init__(self):
        self.maps = []
        self.offsets = []
        self.recent = []

    def load(self, i, digest):
        assert i == len(self.maps)
        with path(i).open('rb') as f:
            data = mmap(f.fileno(), 0, access=ACCESS_READ)
        if sha256(data).hexdigest() != digest:
            raise ValueError(f'block {i} checksum mismatch')
        self.maps.append(data)
        self.offsets.append(memoryview(data)[:4*(B+1)].cast('I'))
        self.recent = []

    def get(self, n):
        k, j = divmod(n-1, B)
        if k == len(self.maps):
            return self.recent[j]
        u = self.offsets[k]
        return int.from_bytes(self.maps[k][u[j]:u[j+1]], 'little')

    def save(self, i, keep=True):
        assert len(self.recent) == B
        offs = array('I', [4*(B+1)])
        assert offs.itemsize == 4
        binary = bytearray()
        for x in self.recent:
            binary.extend(x.to_bytes((x.bit_length()+7)//8,'little'))
            offs.append(offs[0] + len(binary))
        digest = sha256(offs)
        digest.update(binary)
        if keep:
            with path(i).open('wb') as f:
                f.write(offs)
                f.write(binary)
            self.load(i, digest.hexdigest())
        else:
            self.recent = []
        return digest.hexdigest(), offs[-1]


def run(blocks):
    assert __debug__ and 1 <= blocks <= 2000
    keep = int(environ.get('A211384_KEEP', blocks))
    # Every proper divisor of an index <= 2*keep*B is at most keep*B.
    assert 0 < keep <= blocks <= 2*keep
    CACHE.mkdir(exist_ok=True, parents=True)
    test()
    start = monotonic()
    until = datetime.fromisoformat(environ['A211384_UNTIL']).astimezone(UTC)
    def stop():
        check_memory()
        return datetime.now(UTC) >= until or (CACHE / 'pause').exists()
    rows = [] if not MANIFEST.exists() else [json.loads(line) for line in MANIFEST.read_text().splitlines()]
    table = Table()
    used = 0
    for i, row in enumerate(rows):
        if stop():
            return
        assert row['end'] == (i+1)*B
        assert ('last' in row) == (i >= keep), 'Keep the original prefix size'
        if i < keep:
            table.load(i, row['sha256'])
            used += row['bytes']
    if len(rows) >= blocks or stop():
        print(f'Already at {len(rows)*B} or stopped.', flush=True)
        return
    prev = (int(rows[-1]['last'],16) if len(rows)>keep else
            table.get(len(rows)*B) if rows else 0)
    check_memory(2 * (blocks * B + 1))
    s = smallest_factors(blocks*B)
    print(f'Resuming after {len(rows)*B}, sieve and cache checked in {monotonic()-start:.2f}s',flush=True)
    control = ROOT / '.local' / 'selection-1215' / 'audit19bfile'
    known = dict(tuple(map(int,l.split())) for l in control.read_text().splitlines()
                 if l.strip() and not l.startswith('#')) if control.exists() else {}
    for i in range(len(rows),blocks):
        if stop() or disk_usage(CACHE).free < 50*2**30 or used >= 60*2**30:
            print('Time, pause or cache bound', flush=True)
            return
        t, cpu = monotonic(), process_time()
        jumps, candidates, squares, count, prime_count = [], [], [], 0, 0
        for n in range(i*B+1,(i+1)*B+1):
            if n % 1024 == 0 and stop():
                print(f'Paused in block {i}. Last durable index {i*B}.',flush=True)
                return
            if n <= 2:
                x = 1 if n == 1 else 3
                prime_count += n == 2
            elif not s[n]:
                x = prev+1
                prime_count += 1
                result = power_candidate(x)
                if result:
                    candidates.append((n, *result))
            else:
                vals = cofactors(n,s,table.get)
                step = lcm(*vals)
                x = prev + step - prev % step
                assert prev < x <= prev+step
                if x == prev+1:
                    assert all((prev+1)%v == 0 for v in vals)
                    jumps.append(n)
                if n == s[n]**2:
                    count += 1
                    if power_candidate(x):
                        squares.append(n)
            if n <= 10000 and known:
                assert known[n] == x
            table.recent.append(x)
            prev = x
        if i == 0:
            assert jumps == [10,25]
            assert [v for v in candidates if v[0]<=10000] == [(3,2,2),(13,5,2),(19,11,2)]
        checksum,size = table.save(i, i < keep)
        if i < keep:
            assert prev == table.get((i+1)*B)
            used += size
        row = dict(end=(i+1)*B, bits=prev.bit_length(), jumps=jumps, primes=prime_count,
                   prime_powers=candidates, squares_tested=count, square_hits=squares,
                   sha256=checksum, bytes=size)
        record = dict(row)
        if i >= keep:
            record['last'] = format(prev,'x')
        line = json.dumps(record, separators=(',',':'))
        with MANIFEST.open('a',encoding='ascii') as f:
            f.write(line+'\n')
        print(datetime.now(UTC).isoformat(timespec='seconds'), json.dumps(row,separators=(',',':')),
              f'wall {monotonic()-t:.2f} CPU {process_time()-cpu:.2f} cache {used}', flush=True)
        if any(n not in (10,25) for n in jumps) or squares or any(n>19 for n,_,_ in candidates):
            print('Inspect exceptional result before extending',flush=True)
            return
