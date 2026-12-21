"""Recompute the 70 small-exponent cutoffs after additional term recoveries.

Use the same factor lists as audit_cutoffs.py, but compute each cutoff
from all available operands. No completeness claim beyond 59^6 - 1.
"""
from csv import DictReader
from math import gcd, isqrt, lcm
from sys import argv

from audit_cutoffs import HERE, LIMIT, read, terms, divisors, prime_factors

TRIALS = [
    ('operand-1833439859', 1833439859, 1, 59, 67),
    ('operand-1850633683', 1850633683, 11, 73, 74),
    ('adjacent-2348', 2348595131, 1, 59, 29),
    ('adjacent-2661', 2661218842, 11, 73, 74),
    ('adjacent-3209', 3209158922, 17, 73, 99),
    ('adjacent-3667', 3666879718, 1, 59, 67),
]


def add_term(a, name, e, m, p, k):
    assert m * pow(p, k, e) % e == 1
    doc = read(name)
    t = {int(i): int(x,16) for i,x in doc['terms'].items()}
    assert sorted(t) == list(range(e-2,e+2))
    assert t[e-2] < t[e-1] < t[e] < t[e+1]
    if name.startswith('operand'):
        assert all(e % d for d in range(2, isqrt(e)+1))
        assert t[e] == t[e-1]+1 and t[e] % 3 == 1
        with (HERE/'continuation.csv').open(encoding='ascii') as f:
            row = next(row for row in DictReader(f) if int(row['end']) >= e)
        assert int(row['end'])-100000 < e and row['sha256'] == doc['sha256']
    else:
        assert doc['meeting'] <= e-2
        modulus = lcm(*(a[e//u] for u in prime_factors(e)))
        assert t[e] == (t[e-1]//modulus+1)*modulus
    assert e not in a
    a[e] = t[e]
    print(name, t[e].bit_length(), 'bits, residue mod 72', t[e] % 72)


def classify(a, m, p, k, primes):
    n = m*p**k
    left = {b*p**i for b in (1,m) for i in range(k+1) if 1 < b*p**i <= LIMIT}
    right = divisors(n-1, primes)
    assert all(n % d == 0 for d in left) and all(n % e == 1 for e in right)
    known = sorted((max(d,e),d,e,g) for d in left & a.keys() for e in right & a.keys()
                   if (g := gcd(a[d],a[e])) > 1)
    # To extend past an unobserved divisor, require a known multiple
    # on its own side with no successful pair below the proposed cutoff.
    end = known[0][0] if known else LIMIT+1
    for side in (left,right):
        usable = [v for v in side if v in a and v < end]
        missing = [d for d in side if d < end and not any(v%d == 0 for v in usable)]
        assert not known or not missing
        if missing:
            end = min(end,min(missing))
    if known:
        top,d,e,g = known[0]
        assert top == end and g > 1
        # Compute the period starting with Euler's totient.
        period = e
        for r in prime_factors(e):
            period = period // r * (r-1)
        for r in prime_factors(period):
            while period % r == 0 and pow(p,period//r,e) == 1:
                period //= r
        assert pow(p,period,e) == 1
        assert all(pow(p,period//r,e) != 1 for r in prime_factors(period))
        return end-1,d,e,g,period
    return end-1,0,0,0,0


def main(stage):
    assert 0 <= stage <= len(TRIALS)
    a = terms()
    primes = read('cutoff97-primes') + read('long97-primes')['primes']
    rows = list(DictReader((HERE/'cutoff97-results.csv').read_text().splitlines()))
    assert len(rows) == 70
    for trial in TRIALS[:stage]:
        add_term(a,*trial)
    unknown = []
    for row in rows:
        m,p,k,c,d,e,g,t = map(int,row.values())
        result = classify(a,m,p,k,primes)
        if result != (c,d,e,g,t):
            assert not g and (result[0] > c or (result[0] == c and result[3] > 1))
            print('Changed',m,p,k,'old cutoff',c,'new cutoff and witness',result)
        if stage>=4 and (m,p,k)==(11,73,74):
            assert result==(2661218841,11,2661218842,2,665304710)
        if result[3] == 0:
            unknown.append(result[0])
    print('Unresolved', len(unknown), 'first cutoffs', sorted(unknown)[:6])
    if stage>=4:
        assert len(unknown)==50 and min(unknown)==[3209158921,3666879717,3863418496][stage-4]
        print('At least 2^32-1 and 59^6-1',sum(c>=2**32-1 for c in unknown),
              sum(c>=LIMIT for c in unknown))


if __name__ == '__main__':
    assert __debug__ and len(argv) == 2
    main(int(argv[1]))
