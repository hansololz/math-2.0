"""Independent certificate check for the A211384 scan, one block at a time.

Reads the binary certificate format, without importing either search module.
Use python confirm.py BLOCKS UNTIL_UTC from the campaign directory or root.
Output is append-only. Resumption rehashes the checked blocks. The direct
root tests use no floating point decision and no primality test for huge bases.
"""
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, isqrt, prod
from mmap import mmap, ACCESS_READ
from pathlib import Path
from struct import unpack_from, pack
from sys import argv
from time import monotonic, process_time
from functools import lru_cache
from sympy import integer_nthroot
import json

from memory_guard import check_memory

B = 10**5
CACHE = Path(__file__).resolve().parents[2]/'.local'/'a211384-run'/'table'
REPORT = CACHE/'checked.jsonl'
UTC = timezone.utc


@lru_cache(maxsize=32)
def primes_to(n):
    flags = bytearray([1])*(n+1)
    for p in range(2, isqrt(n)+1):
        if flags[p]:
            flags[p*p::p] = bytes((n-p*p)//p+1)
    return tuple(i for i in range(2,n+1) if flags[i])


PS = primes_to(256)
BASE = prod(PS)


def classify(x):
    """Give an exact exponent if a prime power is still possible."""
    g = gcd(x, BASE)
    if g != 1:
        p = next(t for t in PS if g % t == 0)
        k = 0
        while x % p == 0:
            x //= p
            k += 1
        return (p,k) if x == 1 and k > 1 else None
    # If x = r^k, k>1 and r prime, then r>256 and k < bit_length(x)/8.
    # Every prime divisor of k gives an exact root, so just one would suffice.
    for d in primes_to(x.bit_length()//8):
        b = int(integer_nthroot(x, d)[0])
        lo = b**d
        if not (lo <= x < (b+1)**d):
            raise ArithmeticError('integer root failed its defining inequalities')
        if lo == x:
            return (b,d)
    return None


def factors_segment(low, high):
    # Eratosthenes in [low,high]. Any unfactored residue >1 is prime.
    rem = list(range(low,high+1))
    factors = [[] for _ in rem]
    for p in primes_to(isqrt(high)):
        for i in range(-low % p, len(rem), p):
            factors[i].append(p)
            while rem[i] % p == 0:
                rem[i] //= p
    for j,r in enumerate(rem):
        if r > 1:
            factors[j].append(r)
    return factors


def check(blocks, until):
    if not __debug__:
        raise ValueError('requires enabled assertions')
    assert classify(4) == (2,2) and classify(11**2) == (11,2)
    assert classify(161**2) is None and classify(6**7) is None
    assert classify(257**17) == (257,17)
    assert classify(65537**23) == (65537,23)
    manifest = [json.loads(line) for line in (CACHE/'blocks.jsonl').read_text().splitlines()]
    done = [] if not REPORT.exists() else [json.loads(line) for line in REPORT.read_text().splitlines()]
    assert 0 < blocks <= len(manifest)
    maps = []

    def value(n):
        part, offset = divmod(n-1, 100000)
        data = maps[part]
        l,r = unpack_from('<II', data, 4*offset)
        assert 400004 <= l < r <= len(data)
        return int.from_bytes(data[l:r], byteorder='little')

    def stop():
        check_memory()
        return datetime.now(UTC) >= until or (CACHE/'hold-check').exists()

    prev = 0
    for i in range(blocks):
        if stop():
            return
        t0, c0 = monotonic(),process_time()
        end = (i+1)*B
        assert manifest[i]['end'] == end
        streamed = 'last' in manifest[i]
        if streamed:
            assert 2*len(maps)*B >= end
            digest = manifest[i]['sha256']
            offsets = [400004]
            chunks = []
        else:
            with (CACHE/f'{i:05d}.bin').open('rb') as f:
                raw = mmap(f.fileno(),0,access=ACCESS_READ)
            digest = sha256(raw).hexdigest()
            assert digest == manifest[i]['sha256']
            maps.append(raw)
        if i < len(done):
            assert done[i]['sha256'] == digest and done[i]['end'] == end
            prev = int(done[i]['last'],16) if streamed else value(end)
            if streamed:
                assert done[i]['last'] == manifest[i]['last']
            continue
        count, sq, jumps, powers, sqhits = 0,0,[],[],[]
        base = i*B+1
        for n,fs in enumerate(factors_segment(base,end),base):
            if not n%256 and stop():
                print('Paused at', n, 'last certified', base-1, flush=True)
                return
            if not streamed:
                x = value(n)
            if n <= 2:
                assert x == (1,3)[n-1]
                count += n == 2
            elif fs == [n]:
                count += 1
                if streamed:
                    x = prev+1
                assert x == prev+1
                possible = classify(x)
                if possible:
                    powers.append([n,*possible])
            else:
                # The difference is positive but no greater than the lcm.
                # This plus divisibility is equivalent to the minimum rule.
                m = 1
                for p in reversed(fs):
                    v = value(n//p)
                    m = (m//gcd(m,v))*v
                if streamed:
                    x = (prev//m+1)*m
                assert 0 < x-prev <= m and x%m == 0, n
                if x-prev == 1:
                    jumps.append(n)
                if isqrt(n)**2 == n and len(fs) == 1 and fs[0]**2 == n:
                    sq += 1
                    if classify(x):
                        sqhits.append(n)
            if streamed:
                data = x.to_bytes(1+(x.bit_length()-1)//8,'little')
                chunks.append(data)
                offsets.append(offsets[-1]+len(data))
            prev = x
        row = dict(end=end, primes=count, squares_tested=sq, jumps=jumps,
                   prime_powers=powers, square_hits=sqhits, sha256=digest)
        if streamed:
            h = sha256(pack('<100001I', *offsets))
            for data in chunks:
                h.update(data)
            assert h.hexdigest() == digest and offsets[-1] == manifest[i]['bytes']
            row['last'] = hex(prev)[2:]
        assert prev.bit_length() == manifest[i]['bits']
        for key,v in row.items():
            assert v == manifest[i][key], (key, v, manifest[i][key])
        with REPORT.open('a',encoding='ascii') as out:
            out.write(json.dumps(row,separators=(',',':'))+'\n')
        print(datetime.now(UTC).isoformat(timespec='seconds'), end, 'OK',
              f'wall {monotonic()-t0:.2f} CPU {process_time()-c0:.2f}',flush=True)


if __name__ == '__main__':
    check(int(argv[1]),datetime.fromisoformat(argv[2]).astimezone(UTC))
