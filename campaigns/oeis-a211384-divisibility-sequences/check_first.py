"""Independent necessary-list check using actual proper factors or Fermat.

For every omitted prime p > 19 find a proper divisor of A(p), or verify
by binary modular powering that the Fermat congruence fails. The earlier
power screen rules out composite prime powers. No primality conclusions
are drawn from positive Fermat tests.
"""
from array import array
import csv
from datetime import datetime,timezone
from hashlib import sha256
import json
from math import gcd,prod
from pathlib import Path
from sys import argv
from time import monotonic,process_time

from sympy import primerange

HERE = Path(__file__).resolve().parent
TABLE = HERE.parents[1]/'.local'/'a211384-run'/'table'
SMALL = tuple(map(int,primerange(2,16385)))
SPLITS = [prod(SMALL[i:i+512]) for i in range(0,len(SMALL),512)]


def proper_factor(n):
    for m in SPLITS:
        g = gcd(m,n)
        if 1<g<n:
            return g
        if g==n:
            return next((r for r in SMALL if r<n and n%r==0),None)
    return None


def binary_fermat(x):
    # Start at the leading 1, then append one bit per iteration.
    r = 2
    for bit in bin(x-1)[3:]:
        r = (r*r)%x
        if bit=='1':
            r += r
            if r>=x:
                r -= x
    return r


def check(blocks,deadline):
    if not __debug__:
        raise ValueError('assertions required')
    assert 1<=blocks<=100
    assert binary_fermat(341)==1 and proper_factor(341) in (11,31)
    assert proper_factor(65537) is None and binary_fermat(65537)==1
    assert binary_fermat(32771*65537)!=1
    assert all(binary_fermat(x)==pow(2,x-1,x) for x in range(3,2048))
    base = TABLE.parent/'first-factor.jsonl'
    results = TABLE.parent/'checked-first.jsonl'
    first = [json.loads(r) for r in base.read_text().splitlines()]
    previous = [json.loads(r) for r in results.read_text().splitlines()] if results.exists() else []
    assert len(first)>=blocks
    with (HERE/'verification.csv').open() as f:
        ref = list(csv.DictReader(f))
    all_kept = []
    start,cpu = monotonic(),process_time()
    for i in range(blocks):
        bound,digest,counts,keep=first[i]
        assert bound==int(ref[i]['end'])==(i+1)*100000
        raw=(TABLE/f'{i:05}.bin').read_bytes()
        assert sha256(raw).hexdigest()==ref[i]['sha256']==digest
        assert len(keep)==counts[0] and sum(counts)==int(ref[i]['primes'])
        all_kept.extend(keep)
        if i<len(previous):
            assert previous[i]==first[i]
            continue
        loc=array('I')
        loc.frombytes(raw[:400004])
        def value(p):
            j=p-1-100000*i
            return int.from_bytes(raw[loc[j]:loc[j+1]],'little')
        if i==0:
            assert [value(q) for q in (2,3,5,7,11,13,17,19)]==[3,4,7,13,22,25,73,121]
        checked=[]
        factors=failures=0
        for j,p in enumerate(primerange(bound-99999,bound+1)):
            if j%128==0 and (datetime.now(timezone.utc)>=deadline or (TABLE/'hold-second').exists()):
                raise TimeoutError('paused with previous blocks intact')
            x=value(int(p))
            if p<=19:
                checked.append(int(p))
                continue
            assert x>2
            d=proper_factor(x)
            if d:
                assert 1<d<x and x%d==0
                factors+=1
            elif binary_fermat(x)!=1:
                failures+=1
            else:
                checked.append(int(p))
        assert checked==keep and [len(checked),factors,failures]==counts
        with results.open('a',encoding='ascii') as f:
            f.write(json.dumps(first[i])+'\n')
        print(bound,len(checked),'cumulative',len(all_kept),'wall',round(monotonic()-start,1),
              'CPU',round(process_time()-cpu,1),flush=True)
    if blocks==100:
        # Remove 2 by oddness, 3 by the 3 B^2 bound for unit jumps,
        # and 11 because A(11)=22 has two distinct prime factors.
        relevant=[p for p in all_kept if p not in (2,3,11)]
        dest=HERE/'least-primes.txt'
        body=''.join(str(p)+'\n' for p in relevant)
        if dest.exists():
            assert body==dest.read_text()
        else:
            with dest.open('x',encoding='ascii',newline='') as out:
                out.write(body)
        print('necessary list for odd mixed prime-power jumps',len(relevant),relevant[:16],
              'last',relevant[-1])


if __name__=='__main__':
    check(int(argv[1]),datetime.fromisoformat(argv[2]))
