"""Independently recount primes and prime squares in each prefix block.

Uses the six CSV files and the standard library. Option --added also
reads the five later JSON records from the 17,033 block run. The odd sieve
does not establish the stored sequence values or their gap sizes.
"""
from collections import Counter
from csv import DictReader
from datetime import datetime, timezone
from json import loads
from math import isqrt
from pathlib import Path
from sys import argv

HERE = Path(__file__).resolve().parent
BLOCK = 100_000
BATCH = 50


def rows():
    for name in ('verification', 'wide', 'wide-extra', 'stream', 'twin', 'continuation'):
        with (HERE / (name + '.csv')).open(encoding='ascii', newline='') as file:
            yield from DictReader(file)


def additions(data):
    """Fixed comparison between the 15,089 and 17,033 block handoffs."""
    assert len(data) >= 17033
    covered = set(range(15089))
    # Zero-based block numbers for the nine old intervals.
    for start, end in [(15251,15270),(16746,16755),(20431,21248),
                       (21350,21475),(22908,23227),(23588,23934),
                       (24770,25103),(25936,26139),(28623,29164)]:
        covered.update(range(start, end))
    assert len(covered) == 15089 + 2712
    added = {}
    for i in range(15089,17033):
        if i in covered:
            continue
        row = data[i]
        added[i] = (int(row['primes']), int(row['min_gap']), int(row['min_index']))
    assert len(added) == 1916
    for tag in ['2956','3017','3024','2514','2515']:
        doc = loads((HERE / ('adjacent-'+tag+'.json')).read_text())
        for row in doc['blocks']:
            i = row[0]
            assert i not in covered and i not in added and doc['meeting'] <= i*BLOCK+1
            assert row[3:5] == row[5:7] and i*BLOCK < row[8] <= (i+1)*BLOCK
            added[i] = (row[1], int(row[9],16), row[8])
    count = sum(BLOCK - primes for primes, _, _ in added.values())
    minimum = min((gap,n) for _,gap,n in added.values())
    assert len(added) == 3051 and count == 290856797
    assert minimum == (10771127771602003541103857438677795524695162209433979175, 39019**2)
    print('Added indices',len(added)*BLOCK,'composites',count,'minimum gap and index',*minimum)


def since_17033(data):
    """Subtract the earlier union before counting new blocks."""
    assert len(data)==21475
    old=set(range(17033))
    for l,h in [(20431,21248),(21350,21475),(22908,23227),(23588,23934),
                (24770,25159),(25936,26139),(28623,30243)]:
        old.update(range(l,h))
    assert len(old)==17033+3819
    fresh={i:(int(r['primes']),int(r['min_gap']),int(r['min_index']))
           for i,r in enumerate(data) if i not in old}
    assert len(fresh)==3500
    assert sum(BLOCK-p for p,_,_ in fresh.values())==333609808
    for name in ['shared-3574','adjacent-3586','adjacent-2348','adjacent-2661']:
        path=HERE/(name+'.json')
        if not path.exists():
            continue
        doc=loads(path.read_text())
        for row in doc['blocks']:
            i=row[0]
            if doc['meeting']>i*BLOCK+1:
                continue
            assert i not in old and i not in fresh and i>=len(data)
            assert row[3:5]==row[5:7] and i*BLOCK<row[8]<=(i+1)*BLOCK
            fresh[i]=(row[1],int(row[9],16),row[8])
    count=sum(BLOCK-p for p,_,_ in fresh.values())
    gap,n=min((g,n) for _,g,n in fresh.values())
    assert gap>1
    print('Additional indices',len(fresh)*BLOCK,'composites',count,'union',1983246719+count)
    print('Minimum new gap',gap,'at',n,'block',(n-1)//BLOCK+1)


def check(until, compare=False):
    data = list(rows())
    limit = len(data) * BLOCK
    root = isqrt(limit)
    primes = [2]
    for p in range(3, root + 1, 2):
        for q in primes:
            if q*q > p:
                primes.append(p)
                break
            if p % q == 0:
                break
    squares = Counter((p*p - 1) // BLOCK for p in primes)
    jumps = []
    total = 0
    for first in range(0, len(data), BATCH):
        if datetime.now(timezone.utc) >= until:
            raise TimeoutError(first * BLOCK)
        part = data[first:first+BATCH]
        lo = first * BLOCK + 1
        # Entry j represents the odd integer lo + 2*j.
        mask = bytearray(len(part) * (BLOCK // 2))
        if first == 0:
            mask[0] = 1
        for p in primes[1:]:
            if p*p >= lo + 2*len(mask):
                break
            j = (p*p - lo) // 2
            if j < 0:
                j %= p
            mask[j::p] = b'\x01' * len(range(j, len(mask), p))
        for i, record in enumerate(part, first):
            start = (i-first) * (BLOCK // 2)
            count = mask.count(0, start, start+BLOCK//2) + (i == 0)
            assert int(record['end']) == (i+1)*BLOCK
            assert count == int(record['primes']), i
            assert squares[i] == int(record['squares_tested']), i
            total += count
            indices = loads(record['jumps'])
            jumps.extend(indices)
            if 'min_index' in record:
                assert int(record['min_gap']) > 1
                indices.append(int(record['min_index']))
            for n in indices:
                assert n > 2 and (n-1)//BLOCK == i
                assert not n % 2 or mask[(n-lo)//2] == 1
    assert jumps == [10, 25]
    print('Blocks', len(data), 'endpoint', limit, 'primes', total,
          'composites', limit-total-1, 'prime squares', len(primes))
    print('Recorded composite jumps', jumps)
    if compare:
        additions(data)
    if argv[2:]==['--since-17033']:
        since_17033(data)


if __name__ == '__main__':
    assert __debug__ and len(argv) >= 2 and argv[2:] in ([], ['--added'], ['--since-17033'])
    check(datetime.fromisoformat(argv[1]), bool(argv[2:]))
