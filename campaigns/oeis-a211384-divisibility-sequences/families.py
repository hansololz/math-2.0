"""Find reusable gcd witnesses for prime-power indices in A211384.

The table is local scratch from scan.py and confirm.py. The companion
check_families.py validates every reported witness independently. We need
only sufficient divisors d, so the search for possible orders is heuristic.
"""
from csv import writer
from datetime import datetime,timezone
from math import isqrt,gcd
from pathlib import Path
from sys import argv
import json
from scan import Table,CACHE,smallest_factors,B

HERE = Path(__file__).resolve().parent
LIMIT = 50_000_000


def orders(limit):
    # For a prime t, a prime modulus r of order t satisfies r = 1 (mod t).
    # Include r=t as well, to test the higher t-part of p^t - 1 if t | p-1.
    f = smallest_factors(limit)
    return {t:[t]+[r for r in range(1+t,limit+1,t) if not f[r]]
            for t in range(2,98) if not f[t]}


def choices(p,t,rs):
    if t==1:
        if p>2:
            yield p-1
        return
    y = p**t-1
    if y<=LIMIT:
        yield y
        return
    for r in rs:
        if y%r:
            continue
        if r==t:
            if (p-1)%t:
                continue
            d = (p-1)*t
        elif p%r==1:
            continue
        else:
            d = (p-1)*r
        if d<=LIMIT and y%d==0:
            yield d
        if r!=t:
            yield r


def search(until):
    assert __debug__
    table = Table()
    rows = [json.loads(line) for line in (CACHE/'checked.jsonl').read_text().splitlines()]
    for i in range(LIMIT//B):
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
        assert rows[i]['end']==(i+1)*B
        table.load(i,rows[i]['sha256'])
    primes = smallest_factors(isqrt(LIMIT))
    data = orders(100000)
    out = []
    counts = [0,0,0,0]
    for p in range(2,len(primes)):
        if primes[p]:
            continue
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
        counts[0] += 1
        x = p
        terms = []
        while x<=LIMIT:
            terms.append(table.get(x))
            x *= p
        def find(t,rs):
            for d in choices(p,t,rs):
                value = table.get(d)
                if gcd(terms[-1],value)==1:
                    continue
                for j,z in enumerate(terms,1):
                    if gcd(z,value)>1:
                        return [p,j,t,d]
        one = find(1,[])
        if one:
            counts[1] += 1
            out.append(one)
            continue
        any_t = False
        for t,rs in data.items():
            rec = find(t,rs)
            if rec:
                counts[2] += 1
                any_t = True
                out.append(rec)
        if not any_t:
            counts[3] += 1
    dest = HERE/'families.csv'
    with dest.open('x',encoding='ascii',newline='') as f:
        w = writer(f,lineterminator='\n')
        w.writerow(['p','j','t','d'])
        w.writerows(out)
    print('bases, unrestricted bases, further witnesses, untouched bases',counts)


if __name__=='__main__':
    search(datetime.fromisoformat(argv[1]))
