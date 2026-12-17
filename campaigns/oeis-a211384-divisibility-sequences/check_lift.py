"""Check new 97-smooth witnesses and conditional prime-power counts.

--table verifies the required operands against recurrence block hashes.
Without it the previous arithmetic checks and the term gcds are premises.
"""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, lcm
from struct import unpack_from
from sys import argv
import json

from check_mixed_orders import S, ceiling, lower_log
from check_smooth97 import TAIL
from memory_guard import check_memory, GIB
from special_records import collect
from stream_records import HERE, WORK, B, records
from twin import N
from wide import CACHE

MOD = 332640


def split(q):
    p = next((i for i in range(2,isqrt(q)+1) if q%i == 0),q)
    u = q
    while u%p == 0:
        u //= p
    assert u == 1
    return p


def coverage(group, mod, p):
    # For given a mod mod, each congruence is either impossible or
    # fixes the next log_p(q) digits of the exponent above v_p(mod).
    period = lcm(*(g for _,g,_ in group))
    height = 1
    while mod%(height*p) == 0:
        height *= p
    largest = max(q for _,_,q in group)
    if largest > 251:
        assert largest == p and height == 1
        marks = defaultdict(set)
        for r,g,q in group:
            for a in range(r%g, period, g):
                marks[a].add(r%p)
        return period, largest, {a:len(v) for a,v in marks.items()}
    bits = defaultdict(int)
    for r,g,q in group:
        assert g%height == 0 and largest%q == 0
        b = (r//height)%q
        mask = ((1<<largest)-1)//((1<<q)-1) << b
        for a in range(r%g,period,g):
            bits[a] |= mask
    return period, largest, {a:v.bit_count() for a,v in bits.items()}


def bound(pairs, mod=MOD):
    core = [S]*mod
    extra = defaultdict(list)
    for r,t in pairs:
        assert 0 <= r < t
        g = gcd(t,mod)
        q = t//g
        if q == 1:
            for a in range(r,mod,t):
                core[a] = 0
        else:
            extra[split(q)].append((r,g,q))
    # Combine groups having the same period before visiting full classes.
    weights = {}
    for p,group in extra.items():
        period,q,marks = coverage(group,mod,p)
        assert mod%period == 0
        if period not in weights:
            weights[period] = [S]*period
        row = weights[period]
        for a,v in marks.items():
            assert 0 < v <= q
            row[a] = ceiling(row[a]*(q-v),q)
    # Only surviving residues can contribute.
    active = [i for i,x in enumerate(core) if x]
    for period,row in weights.items():
        for i in active:
            core[i] = ceiling(core[i]*row[i%period],S)
    return ceiling(sum(core),mod)


def controls():
    for mod,pairs in ((12,[(0,2),(1,6),(2,5),(7,10),(2,15),(5,7),(11,21)]),
                      (6,[(1,4),(5,8),(7,12),(4,9),(2,27),(1,5),(9,25),(1,18)]),
                      (12,[(2,8),(10,16),(2,32),(14,48),(3,9),(2,25),(0,5)]),
                      (30,[(1,8),(2,15),(3,10),(7,125),(6,12),(2,14),(0,7)])):
        n = lcm(mod,*(t for _,t in pairs))
        exact = sum(all(k%t != r for r,t in pairs) for k in range(n))
        assert exact*S <= n*bound(pairs,mod) <= exact*S+20*n


def main(pilot, table, pure=Fraction(176701,10**6)):
    controls()
    check_memory(GIB)
    data = collect(None) if pilot else json.loads((HERE/'special.json').read_text())
    terms = {int(n): int(x,16) for n,x in
             (data['values'] | json.loads((HERE/'smooth-upper.json').read_text())).items()}
    cases = {(m,p):k for m,p,k in TAIL if m not in (1,67)}
    cases[83,59] = 22
    rows = records('mixed-orders')
    for name in ('additional','lift'):
        path = WORK/f'pilot-{name}.csv' if pilot else HERE/f'{name}-orders.csv'
        with path.open(encoding='ascii') as f:
            more = list(DictReader(f))
        rows.extend(more)
    path = WORK/'pilot-467.csv' if pilot else HERE/'lift-83.csv'
    with path.open(encoding='ascii') as f:
        late = list(DictReader(f))
    assert N == 83*59**4 and terms[N]%467 == 0
    assert all((int(r['m']),int(r['p']),int(r['d'])) == (83,59,N) for r in late)
    rows.extend(late)
    more.extend(late)
    pairs = defaultdict(set)
    for row in rows:
        m,p,d,e,r,t = (int(row[k]) for k in ('m','p','d','e','r','t'))
        if m == 67:
            continue
        assert 1 < e <= 50_000_000 and 1 < d <= N
        assert m*p**cases[m,p] % d == 0 and 0 <= r < t
        assert pow(p,t,e) == 1 and m*pow(p,r,e)%e == 1
        assert (r,t) not in pairs[m,p]
        pairs[m,p].add((r,t))
    assert set(pairs) == set(cases)
    if table:
        byblock = defaultdict(set)
        for row in more:
            for key in ('d','e'):
                n = int(row[key])
                if n not in terms:
                    assert n <= 500*B
                    byblock[(n-1)//B].add(n)
        archive = records('verification')
        for i,indices in sorted(byblock.items()):
            check_memory(GIB)
            buf = (CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(buf).hexdigest() == archive[i]['sha256']
            for n in indices:
                a,b = unpack_from('<II',buf,4*((n-1)%B))
                assert 4*(B+1) <= a < b <= len(buf)
                terms[n] = int.from_bytes(buf[a:b],'little')
        assert all(gcd(terms[int(row['d'])],terms[int(row['e'])])>1 for row in more)
        assert all(terms[int(row['e'])]%467 == 0 for row in late)
    print('Checked new progression arithmetic',len(more),'term gcds',table,flush=True)
    assert terms[29**6]%3 == 0 and gcd(terms[59**5],3756) == 1
    total = pure/lower_log(59)
    for (m,p),tests in sorted(pairs.items()):
        check_memory(GIB)
        if m == 83 and N in terms and terms[N]%3 == 0:
            print('83 row excluded by 3',flush=True)
            continue
        x = bound(tests)
        print(m,p,len(tests),x,ceiling(x*10**6,S),flush=True)
        total += Fraction(x,S)/lower_log(p)
    print('Combined upper coefficient per million',ceiling(total.numerator*10**6,total.denominator))


if __name__ == '__main__':
    if not __debug__ or argv[1:] not in ([],['--table'],['--pilot']):
        raise ValueError('Use assertions and optionally --table or --pilot')
    main('--pilot' in argv,len(argv)>1)
