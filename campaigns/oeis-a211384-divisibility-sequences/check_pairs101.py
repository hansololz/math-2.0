"""Verify 101-smooth congruences. Add --table to check operand residues."""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from itertools import combinations
from math import isqrt
from struct import unpack_from
from sys import argv

from check_mixed_orders import B, CACHE, ceiling, lower_log
from check_records import records
from memory_guard import check_memory, GIB

CORE, BASE, SCALE = 2520, 360, 10**24


def prime(p):
    return p > 1 and not any(p%i==0 for i in range(2,isqrt(p)+1))


def table(tests):
    pending = defaultdict(set)
    for d,e,z,*_ in tests:
        for n in (d,e):
            pending[(n-1)//B].add((n,z))
    archive = records('verification')
    for i,items in sorted(pending.items()):
        check_memory(GIB)
        buf = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest() == archive[i]['sha256']
        for n,z in items:
            x,y = unpack_from('<II',buf,4*((n-1)%B))
            assert 4*(B+1) <= x < y <= len(buf)
            assert int.from_bytes(buf[x:y],'little') % z == 0
    print('Checked',sum(map(len,pending.values())),'residues in',len(pending),'blocks')


def reduce_support(ds):
    ps = [p for p in range(3,102,2) if prime(p)]
    free = [p for p in ps if not any(p**20 % d == 0 for d in ds)]
    assert 59 in free and 101 in free
    for p,r in combinations(free,2):
        if (p,r)!=(59,101):
            assert any((p*r)**4 % d == 0 for d in ds)
    for p in ps:
        if p not in (59,101):
            assert any(p*(59*101)**4 % d == 0 for d in ds)
    print('Support witnesses',len(ds),'unbounded candidates',free)


def core_counts(es):
    # Store the allowed pairs modulo CORE binned by their images modulo BASE.
    assert CORE%BASE == 0
    for e in es:
        assert pow(59,CORE,e) == pow(101,CORE,e) == 1
    active = Counter()
    # Direct power tables, with the congruences at 3 and 4 tested first.
    assert 3 in es and 4 in es
    other = sorted(es-{3,4})
    u = [[pow(59,i,e) for e in other] for i in range(CORE)]
    v = [[pow(101,-j,e) for e in other] for j in range(CORE)]
    assert (59%3,101%3,59%4,101%4) == (2,2,3,1)
    for i in range(1,CORE,2):
        for j in range(0,CORE,2):
            if all(x!=y for x,y in zip(u[i],v[j],strict=True)):
                active[i%BASE,j%BASE] += 1
    print('Core survivors',sum(active.values()),'in',len(active),'groups',flush=True)
    return active


def line_counts(q, tests, active):
    # The direction (x,y) is a nonzero kernel vector modulo q.
    # y=1 except for (1,0), so different recorded directions are distinct.
    directions = defaultdict(set)
    for h,x,y in tests:
        ell = h*q+1
        assert h >= 1 and BASE%h == 0 and prime(ell)
        assert (x,y)==(1,0) or (0<=x<q and y==1)
        assert pow(59,h*x,ell)*pow(101,h*y,ell)%ell == 1
        assert pow(59,h,ell)!=1 or pow(101,h,ell)!=1
        left = [pow(59,q*i,ell) for i in range(h)]
        right = defaultdict(list)
        for j in range(h):
            right[pow(101,-q*j,ell)].append(j)
        for i in range(BASE):
            for b in right.get(left[i%h],()):
                for j in range(b,BASE,h):
                    if (i,j) in active:
                        directions[i,j].add((x,y))
    return {a:len(lines) for a,lines in directions.items()}


def verify(detail,extra=None):
    check_memory(GIB)
    tests = [tuple(int(row[k]) for k in ('d','e','z','h','q','x','y'))
             for row in records('pairs101')]
    assert len(tests)==len(set(tests))
    if detail:
        table(tests)
    ds,es,lines = set(),set(),defaultdict(list)
    for d,e,z,h,q,x,y in tests:
        assert 1 < d <= 500*B and 1 < e <= 500*B and z>1
        if q==0:
            assert e==2 and z==3
            ds.add(d)
        else:
            assert (59*101)**4 % d == 0
            if q==1:
                es.add(e)
            else:
                assert 7 < q <= 5000 and prime(q) and CORE%q
                assert e in (h*q+1,2*(h*q+1))
                lines[q].append((h,x,y))
    reduce_support(ds)
    active = core_counts(es)
    weights = {a:SCALE for a in active}
    for q,group in sorted(lines.items()):
        for a,c in line_counts(q,group,active).items():
            assert 1 <= c <= q+1
            weights[a] = ceiling(weights[a]*(q*q-1-c*(q-1)),q*q)
    if extra is not None:
        more,scale=extra
        assert CORE%60==BASE%60==0
        for a,b in active:
            weights[a,b]=ceiling(weights[a,b]*more[a%60,b%60],scale)
    mass = Fraction(sum(active[a]*weights[a] for a in active),SCALE*CORE**2)
    c = mass/(2*lower_log(59)*lower_log(101))
    print('Line tests',sum(map(len,lines.values())),'at',len(lines),'auxiliary primes')
    print('Surviving fraction upper per billion',ceiling(mass.numerator*10**9,mass.denominator))
    print('Log squared coefficient per billion',ceiling(c.numerator*10**9,c.denominator))
    return mass,c


if __name__ == '__main__':
    if not __debug__ or argv[1:] not in ([],['--table']):
        raise ValueError('Use assertions, optionally --table')
    verify('--table' in argv)
