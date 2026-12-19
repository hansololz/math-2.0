"""Independent arithmetic check of all 70 rows, using the saved factors and terms.

The factor coverage and recurrence runs are premises. This does not use the
original divisor generator, representative selection or period finder.
"""
from collections import Counter
from csv import DictReader
from itertools import product
from json import loads
from math import gcd, isqrt, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 59**6 - 1


def read(name):
    return loads((HERE / (name + '.json')).read_text(encoding='ascii'))


def terms():
    fifth = read('fifth-records')
    a = {}
    for table in (read('special')['values'], read('smooth-upper'),
                  fifth['terms'], {73**4: fifth['fourth']},
                  read('bridge-records')['terms'], read('cutoff97-index'),
                  read('cutoff97-small'), read('cutoff97-upper'),
                  *(read('adjacent-'+tag)['terms'] for tag in ('2514','2515','3024'))):
        for key, value in table.items():
            n, x = int(key), int(value, 16)
            assert x == a.setdefault(n, x)
    return a


def divisors(n, primes):
    parts = []
    for p in primes:
        if n % p:
            continue
        powers = [1]
        while n % p == 0:
            powers.append(powers[-1]*p)
            n //= p
        parts.append(powers)
    return {v for row in product(*parts) if 1 < (v := prod(row)) <= LIMIT}


def prime_factors(n):
    p = 2
    while p*p <= n:
        if n % p == 0:
            yield p
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        yield n


def audit():
    a = terms()
    primes = read('cutoff97-primes') + read('long97-primes')['primes']
    assert len(primes) == len(set(primes)) == 66
    assert all(2 <= p <= LIMIT and all(p % i for i in range(2,isqrt(p)+1)) for p in primes)
    seen, negatives = set(), []
    hits = Counter()
    comparisons = occurrences = 0
    for row in DictReader((HERE / 'cutoff97-results.csv').read_text().splitlines()):
        m,p,k,c,d,e,g,t = (int(row[key]) for key in ('m','p','k','failed_through','d','e','g','t'))
        assert (m,p,k) not in seen and 1 <= k <= 100 and 0 < c <= LIMIT
        seen.add((m,p,k))
        n = m*p**k
        assert LIMIT < n-1 and p**(k+1) > c
        left = {h*p**i for i in range(k+1) for h in (1,m) if 1 < h*p**i <= LIMIT}
        right = divisors(n-1, primes)
        occurrences += len(right)
        # Representatives must themselves divide the appropriate side.
        def cover(side):
            known = {j for j in side if j <= c and j in a}
            for j in side:
                if j <= c:
                    assert any(h % j == 0 for h in known), (m,p,k,j)
            return known
        for x,y in product(cover(left),cover(right)):
            assert gcd(a[x],a[y]) == 1, (m,p,k,c,x,y)
            comparisons += 1
        if g:
            assert d in left and e in right and max(d,e) == c+1
            assert g == gcd(a[d],a[e]) > 1
            assert n % d == 0 and n % e == 1 and pow(p,t,e) == 1 and t > 0
            assert all(pow(p,t//q,e) != 1 for q in prime_factors(t))
            hits[m,p] += 1
        else:
            assert d == e == t == 0
            negatives.append(c)
    assert len(seen) == 70 and occurrences == 339
    assert hits == {(1,59):1, (11,73):6, (17,73):5, (23,73):6, (83,59):1}
    assert len(negatives) == 51 and min(negatives) == 1833439858
    assert sum(c >= 2**32-1 for c in negatives) == 46 and negatives.count(LIMIT) == 18
    print('Cases',len(seen),'predecessor divisors',occurrences,'negative gcd checks',comparisons)
    print('Exact successes',sum(hits.values()),'unresolved',len(negatives))


if __name__ == '__main__':
    assert __debug__
    audit()
