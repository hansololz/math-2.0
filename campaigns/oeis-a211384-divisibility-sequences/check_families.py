"""Check every entry of families.csv against the confirmed recurrence.

Each row forbids a unit jump at p^k for every k >= j divisible by t.
For k<j use only the finite result in verification.csv, which is separately
obtained by the two complete recurrence passes and must be reproduced first.
"""
from collections import Counter,defaultdict
from csv import DictReader
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from struct import unpack_from
from sys import argv
import json

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1]/'.local'/'a211384-run'/'table'
N = 50_000_000


def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))


def check(deadline):
    if not __debug__:
        raise ValueError('assertions must be enabled')
    with (HERE/'verification.csv').open() as fp:
        index = list(DictReader(fp))
    assert [int(r['end']) for r in index] == list(range(100000,2*N+1,100000))
    assert sum((json.loads(r['jumps']) for r in index),[]) == [10,25]
    need = defaultdict(set)
    cuts = defaultdict(set)
    rows = []
    with (HERE/'families.csv').open() as fp:
        for row in DictReader(fp):
            p,j,t,d = (int(row[key]) for key in ('p','j','t','d'))
            assert prime(p) and p*p<=N and 1<=j<=25 and p**j<=N
            assert 2<=d<=N and (t==1 or (prime(t) and t<=97))
            assert pow(p,t,d) == 1
            assert t not in cuts[p]
            cuts[p].add(t)
            rows.append((p,j,t,d))
            for n in (p**j,d):
                need[(n-1)//100000].add(n)
    a = {}
    for i,subset in sorted(need.items()):
        if datetime.now(timezone.utc)>=deadline:
            raise TimeoutError
        raw = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(raw).hexdigest()==index[i]['sha256']
        for n in subset:
            l,r = unpack_from('<II',raw,4*((n-1)%100000))
            assert 400004<=l<r<=len(raw)
            a[n] = int.from_bytes(raw[l:r],'little')
    assert all(gcd(a[p**j],a[d])>1 for p,j,t,d in rows)
    # Each fixed p has asymptotic density of remaining exponents at most
    # product(1 - 1/t) by CRT. A factor t=1 means the whole tail is excluded.
    bases = [p for p in range(2,isqrt(N)+1) if prime(p)]
    survive = {p:prod((Fraction(t-1,t) for t in cuts[p]),start=Fraction(1))
               for p in bases}
    print('valid rows',len(rows),'bases',len(bases),'no row',sum(v==1 for v in survive.values()))
    print('all large exponents excluded',sum(v==0 for v in survive.values()),
          'by j',sorted(Counter(j for p,j,t,d in rows if t==1).items()))
    print('all large exponents excluded under 100',[p for p,v in survive.items() if not v and p<100])
    print('first uncovered bases',[p for p,v in survive.items() if v][:20])
    print('exponent survival averaged equally over bases, rounded up / 10^6',
          -(-10**6*sum(survive.values())//len(bases)))
    print('orders used for 2',sorted(cuts[2]))
    print('maximum j',max(row[1] for row in rows))


if __name__=='__main__':
    check(datetime.fromisoformat(argv[1]))
