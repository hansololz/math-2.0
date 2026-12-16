"""Check exponent witnesses without using the order sieve.

A row is sufficient if it meets power_family in Proof.lean. The order
need not be minimal. Use the saved and verified small-prime flags, then
bound exponent density from above by CRT with upward rounding.
"""
from collections import defaultdict
from csv import DictReader
from hashlib import sha256
from itertools import product
import json
from math import prod
from pathlib import Path
from struct import unpack_from

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1]/'.local'/'a211384-run'/'table'
S = 10**24
P = (2,3,5,7,11,13,17,19,23)


def ceildiv(a,b):
    return -(-a//b)


def split(t):
    factors = {}
    d = 2
    while d*d<=t:
        while not t%d:
            factors[d] = factors.get(d,0)+1
            t //= d
        d += 1
    if t>1:
        factors[t] = 1
    return factors


def bound(orders):
    # Condition on small prime valuations. Require all remaining one-prime
    # constraints. Dropping constraints on several remaining primes is safe.
    central = (2,3,5,7,13,17,19,29,37,43)
    heights = dict.fromkeys(central,0)
    constraints = []
    for t in orders:
        f = split(t)
        core = 1
        for p in central:
            j = f.pop(p,0)
            core *= p**j
            heights[p] = max(heights[p],j)
        if not f:
            constraints.append((core,1,1))
        elif len(f)==1:
            q,e = next(iter(f.items()))
            constraints.append((core,q,q**e))
    modulus = prod(p**h for p,h in heights.items())
    choices = [ [(p**j, 1 if j==h else (p-1)*p**(h-j-1)) for j in range(h+1)]
                for p,h in heights.items() ]
    mass = total = used = 0
    for state in product(*choices):
        g = prod(x for x,w in state)
        ways = prod(w for x,w in state)
        mass += ways
        cut = {}
        for d,q,u in constraints:
            if g%d==0:
                if q==1:
                    break
                cut[q] = min(cut.get(q,u),u)
        else:
            # The other prime powers are pairwise coprime and coprime to
            # the modulus. One product, rounded up only at the end.
            total += ways*ceildiv(S*prod(u-1 for u in cut.values()),prod(cut.values()))
            used += 1
    assert mass==modulus
    return ceildiv(total,mass),len(constraints),used


def check():
    if not __debug__:
        raise ValueError('need assertions')
    with (HERE/'orders.csv').open() as f:
        rows = [tuple(int(row[x]) for x in ('p','j','t','d')) for row in DictReader(f)]
    needed = defaultdict(set)
    for p,j,t,d in rows:
        assert (p,j) in ((2,26),(59,4)) and 2<=t<=100000 and 2<=d<=10**8
        assert pow(p,t,d)==1
        for v in (p**j,d):
            needed[(v-1)//100000].add(v)
    ledger = [json.loads(line) for line in (CACHE/'tail-checks.jsonl').read_text().splitlines()]
    with (HERE/'verification.csv').open() as f:
        hashes = [r['sha256'] for r in DictReader(f)]
    small = {}
    for i,indices in sorted(needed.items()):
        if i>=500:
            data = (CACHE/f'{i:05d}.flags').read_bytes()
            assert ledger[i-500]==[(i+1)*100000,sha256(data).hexdigest()]
            for n in indices:
                small[n] = unpack_from('<H',data,2*((n-1)%100000))[0]
        else:
            raw = (CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(raw).hexdigest()==hashes[i]
            for n in indices:
                a,b = unpack_from('<II',raw,4*((n-1)%100000))
                term = int.from_bytes(raw[a:b],'little')
                small[n] = sum(1<<j for j,q in enumerate(P) if term%q==0)
    orders = {2:set(),59:set()}
    for p,j,t,d in rows:
        assert small[p**j]&small[d]
        assert t not in orders[p]
        orders[p].add(t)
    for p,tests in orders.items():
        print(p,len(tests),'verified orders, first',sorted(tests)[:22])
        print('upper / 10^24, retained orders, surviving core classes',bound(tests))


if __name__=='__main__':
    check()
