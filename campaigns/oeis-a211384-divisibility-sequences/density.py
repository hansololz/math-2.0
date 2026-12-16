"""Rigorous CRT bound on the density of possible A211384 unit jumps.

Condition on gcds with M for the even and odd members of a consecutive
pair. For further primes forbid 0 or 1 (or both) when including that
prime in one index forces a common factor of their sequence values.
"""
from collections import Counter
from math import gcd, prod, isqrt
from pathlib import Path
from sys import argv
from time import monotonic
from functools import cache
from datetime import datetime, timezone
import json

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT/'.local'/'a211384-run'/'table'
UNIT = 10**24


def primes(n):
    mark = bytearray([1])*(n+1)
    for k in range(2,isqrt(n)+1):
        if mark[k]:
            mark[k*k::k] = bytes((n-k*k)//k + 1)
    return [i for i in range(2,n+1) if mark[i]]


def cells(factors):
    # Combine the two orderings into one, putting the even index first.
    triples = [(1,1,1)]
    for p,h in factors:
        assert p >= 2 and h >= 1
        local = []
        if p > 2:
            local.append((1,1,(p-2)*p**(h-1)))
        for j in range(1,h+1):
            mult = 1 if j == h else (p-1)*p**(h-j-1)
            local.append((p**j,1,mult*(2 if p == 2 else 1)))
            if p != 2:
                local.append((1,p**j,mult))
        triples = [(e*u,o*v,c*w) for e,o,c in triples for u,v,w in local]
    assert sum(w for _,_,w in triples) == prod(p**h for p,h in factors)
    return triples


def control_rows():
    # A direct reference calculation with no prime-power combinatorics.
    f = [(2,3),(3,2),(5,1),(7,1),(11,1)]
    m = 27720
    brute = Counter()
    for i in range(m):
        r,s = gcd(i,m),gcd(i-1,m)
        brute[(r,s) if r%2 == 0 else (s,r)] += 1
    assert brute == {(e,o):w for e,o,w in cells(f)}


def load_terms(n):
    # A simple independent sequential reader for a modest prefix.
    rows = [json.loads(line) for line in (CACHE/'checked.jsonl').read_text().splitlines()]
    assert 27720 <= n <= rows[-1]['end']
    from hashlib import sha256
    terms = [0]
    for i in range((n+99999)//100000):
        data = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest() == rows[i]['sha256']
        offs = memoryview(data)[:400004].cast('I')
        terms.extend(int.from_bytes(data[offs[j]:offs[j+1]],'little')
                     for j in range(min(100000,n-i*100000)))
    assert len(terms) == n+1
    assert terms[:10] == [0,1,3,4,6,7,12,13,18,20]
    return terms


def direct(a, factors, extra):
    m = prod(p**h for p,h in factors)
    n = len(a)-1
    assert m <= n
    rows = cells(factors)
    hits = upper = 0
    for e,o,w in rows:
        if gcd(a[e],a[o]) > 1:
            hits += w
            continue
        z = UNIT
        for q in extra:
            # If e*q or o*q exceeds the table, the smaller divisor q still works.
            ce = gcd(a[e*q if e*q<=n else q],a[o]) > 1
            co = gcd(a[o*q if o*q<=n else q],a[e]) > 1
            z -= z*(ce+co)//q
        upper += w*z
    assert 0 <= upper <= UNIT*(m-hits)
    print('M',m,'base hits',hits,'of',m,'cells',len(rows),
          'extra primes',len(extra),'upper / 10^24',(upper+m-1)//m,flush=True)
    return hits, upper


if __name__ == '__main__':
    t = monotonic()
    control_rows()
    n,k = map(int,argv[1:3])
    assert 11 <= k <= n <= 2000000
    a = load_terms(n)
    ps = primes(k)
    f = [(2,3),(3,2),(5,1),(7,1),(11,1)]
    assert ps[:5] == [p for p,h in f]
    hits,u = direct(a,f,ps[5:])
    assert hits == 7656
    if n>=360360 and k>=13:
        direct(a,f+[(13,1)],ps[6:])
    print(datetime.now(timezone.utc).isoformat(),round(monotonic()-t,3),'seconds')
