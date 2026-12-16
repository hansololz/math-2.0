"""Check the odd 61-smooth reduction independently of the search.

After reproducing both recurrence passes, run with a future UTC cutoff.
With --logic-only, check just the reduction from the archived finite data.
The numerical premises are the archived jump list and divisibilities in
smooth.csv. The logic check can run separately without the table.
"""
from collections import defaultdict
from csv import reader,DictReader
from datetime import datetime,timezone
from hashlib import sha256
from math import isqrt,gcd
from pathlib import Path
from struct import unpack_from,pack
from sys import argv
import json

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1]/'.local'/'a211384-run'/'table'
B = 100_000
MAX = 100_000_000


def verify_values(rows,archive,deadline):
    from confirm import factors_segment

    def guard():
        if datetime.now(timezone.utc)>=deadline:
            raise TimeoutError

    required = {u for a,b,r in rows for u in (a,b)}
    assert max(required)==84821527
    blocks = defaultdict(list)
    for u in required:
        blocks[(u-1)//B].append(u)
    assert {i for i in blocks if i>=500}=={848}
    # Recompute block 848 from checked terms, without the search flags.
    checked = [json.loads(v) for v in (CACHE/'checked.jsonl').read_text().splitlines()]
    assert len(checked)==len(archive)
    for a,b in zip(archive,checked):
        assert a['sha256']==b['sha256'] and json.loads(a['jumps'])==b['jumps']
    fs = factors_segment(848*B+1,849*B)
    for i,factors in enumerate(fs,848*B+1):
        for p in factors:
            v = i//p
            blocks[(v-1)//B].append(v)
    terms = {}
    for i,values in sorted(blocks.items()):
        if i==848:
            continue
        guard()
        raw = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(raw).hexdigest()==archive[i]['sha256']
        for n in set(values):
            l,r = unpack_from('<II',raw,4*((n-1)%B))
            assert 400004<=l<r<=len(raw)
            terms[n] = int.from_bytes(raw[l:r],'little')
    last = int(checked[847]['last'],16)
    offsets = [400004]
    binary = bytearray()
    for n,factors in enumerate(fs,848*B+1):
        if n%2048==0:
            guard()
        multiple = 1
        for p in factors:
            v = terms[n//p]
            multiple = multiple*v//gcd(multiple,v)
        last = (last//multiple+1)*multiple
        binary.extend(last.to_bytes((last.bit_length()+7)//8,'little'))
        offsets.append(len(binary)+400004)
        if n in required:
            terms[n] = last
    assert sha256(pack('<100001I',*offsets)+binary).hexdigest()==archive[848]['sha256']
    for d,e,r in rows:
        assert terms[d]%r==terms[e]%r==0
    print('Checked',len(required),'term values against the recurrence data')


def logic(rows,archive):
    assert [int(v['end']) for v in archive]==list(range(B,MAX+1,B))
    assert [n for v in archive for n in json.loads(v['jumps'])]==[10,25]
    P = [n for n in range(3,62,2) if all(n%k for k in range(2,isqrt(n)+1))]
    assert all(a>=1 and b>=1 and r in (2,3) for a,b,r in rows)
    block = {a for a,b,r in rows if b==2}
    extra = [(a,b) for a,b,r in rows if b!=2]
    caps = {29:29**5,37:37**5,59:59**4}
    for p in P:
        if p not in caps:
            assert any(p**i in block for i in range(1,17))
    # Build the divisibility closure one prime at a time. Discarding a
    # multiple of a block is permanent under further multiplication.
    keep = {1}
    for p in P:
        new = set()
        for m in keep:
            n = m
            while not any(n%d==0 for d in block):
                new.add(n)
                if p in caps and n==m*caps[p]:
                    break
                n *= p
        keep = new
    assert len(keep)==459
    deferred = set()
    fixed = 0
    for n in keep:
        free = [p for p,q in caps.items() if n%q==0]
        if not free and n<=MAX:
            fixed += 1
            continue
        assert len(free)<=1
        if n==59**4:
            assert free==[59]
            deferred.add(n)
            continue
        # Split a possible extra exponent into 2s + r. A single divisor
        # pair must obstruct the entire parity class, including s=0.
        for r in range(2 if free else 1):
            p = free[0] if free else 1
            assert any(n%d==0 and (n*p**r-1)%e==0 and (p*p-1)%e==0
                       for d,e in extra), (n,r)
    assert deferred=={59**4}
    print(len(block),'forbidden divisors,',len(keep),'survivors,',fixed,
          'handled by the jump table,',len(keep)-fixed-1,'by congruences')
    print('only residual family: 59^k with k >= 4 (k=4 is below the table bound)')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('assertions required')
    with (HERE/'verification.csv').open() as f:
        archive = list(DictReader(f))
    with (HERE/'smooth.csv').open() as f:
        rows = [tuple(map(int,v)) for v in list(reader(f))[1:]]
    logic(rows,archive)
    if argv[1:]!=['--logic-only']:
        verify_values(rows,archive,datetime.fromisoformat(argv[1]))
