"""Certify the leading coefficient for odd 997-smooth unit jumps.

--table is for the additional divisors only. Run check_high_powers.py
--table first for the support reduction. Without tables all listed
divisor residues are numerical inputs.
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, lcm, prod
from sys import argv

from check_high_powers import evaluate, large, check_sparse, table
from check_mixed_orders import lower_log, ceiling
from memory_guard import check_memory, GIB
from stream_records import HERE, WORK, B
from wide_records import prefix

MOD = 360360


def extras(s, thresholds, proof):
    reduced = set()
    for d in proof:
        for p in s:
            while d%p==0:
                d //= p
        reduced.add(d)
    if 1 in reduced:
        return []
    # The outside part m cannot be a multiple of any reduced divisor.
    ps = [p for p,b in thresholds.items() if p not in s and b>1 and p not in reduced]
    candidates = [tuple(p**j for j in range(thresholds[p])) for p in ps]
    assert prod(map(len,candidates)) <= 1000000
    return [m for v in product(*candidates) if (m:=prod(v))>0
            and all(m%d for d in reduced)]


def subgroup(s):
    h = {1}
    for p in s:
        assert gcd(p,MOD)==1
        old = tuple(h)
        v = p%MOD
        while v not in old:
            h.update(x*v%MOD for x in old)
            v = v*p%MOD
    assert 1 in h and all(x*p%MOD in h for p in s for x in h)
    return h


def leading(terms, thresholds, families, proof):
    total = Fraction()
    cases = Counter()
    hits = 0
    for s in families:
        ms = extras(s,thresholds,proof)
        cases[len(ms)] += 1
        h = subgroup(s)
        ways = 0
        for m in ms:
            # s-primes have arbitrarily high exponents for this leading
            # term. Only the first two powers are needed in this test.
            factors = [(p,2 if p in s else b-1) for p,b in thresholds.items()
                       if p in s or m%p==0]
            low = {1}
            for p,b in factors:
                low.update({d*p**j for d in tuple(low) for j in range(1,b+1)
                            if d*p**j<len(terms) and (p in s or m%(p**j)==0)})
            multiple = lcm(*(terms[d] for d in low))
            assert all((prod(s)**2*m)%d==0 for d in low)
            weights = Counter(gcd(m*u-1,MOD) for u in h)
            n = sum(w for e,w in weights.items() if gcd(terms[e],multiple)==1)
            hits += n>0
            ways += n
        total += Fraction(ways,24*len(h))/prod(lower_log(p) for p in s)
    print('Number of m by support',sorted(cases.items()))
    print('Families before and after congruences',sum(i*n for i,n in cases.items()),hits)
    print('Upper coefficient per billion',ceiling(total.numerator*10**9,total.denominator))


def main(pilot,detail):
    check_memory(GIB)
    if pilot:
        first,second = (WORK/'pilot-quartic.txt').read_text().split('---')
    else:
        first = (HERE/'high-powers.txt').read_text()
        second = (HERE/'quartic.txt').read_text()
    ds = list(map(int,first.split()))
    more = list(map(int,second.split()))
    assert more==sorted(set(more)-set(ds)) and 1<min(more)<=max(more)<=1074000000
    if detail:
        other = large([n for n in more if n>2000*B],False)
        check_sparse(other or [])
        table([n for n in more if n<=2000*B])
    thresholds,families = evaluate(ds,True)
    terms = prefix(1000000)
    leading(terms,thresholds,families,ds+more)


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--table']):
        raise ValueError('Use assertions and optionally --table or --pilot')
    main('--pilot' in argv,'--table' in argv)
