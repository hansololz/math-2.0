"""Sufficient tests for compositeness of A(p), for primes p up to 10M.

Use P(100M) from the complete recurrence audits. No primality is inferred
from a test that passed. Cache one row per finished block for resumption.
"""
from csv import DictReader
from datetime import datetime,timezone
from hashlib import sha256
import json
from math import prod,gcd
from pathlib import Path
from struct import unpack_from
from sys import argv
from time import monotonic,process_time

from scan import CACHE,B,smallest_factors

HERE=Path(__file__).resolve().parent
OUT=CACHE.parent/'first-factor.jsonl'
LIMIT=16384
F=smallest_factors(LIMIT)
PRODUCT=prod(x for x in range(2,LIMIT+1) if not F[x])


def reason(x):
    # At the indices tested A(p)>2. A nontrivial divisor, including the
    # case of a whole product of small primes, certifies compositeness.
    if x<=LIMIT:
        return 1 if F[x] else 0
    if gcd(PRODUCT,x)>1:
        return 1
    return 2 if pow(2,x-1,x)!=1 else 0


def main(blocks,until):
    if not __debug__:
        raise ValueError('assertions required')
    assert 1<=blocks<=100
    assert reason(17)==reason(32771)==0
    assert reason(561)==reason(1009*65537)==1
    assert reason(32771*65537)==2
    with (HERE/'verification.csv').open() as f:
        data=list(DictReader(f))
    done=[] if not OUT.exists() else [json.loads(r) for r in OUT.read_text().splitlines()]
    S=smallest_factors(B*blocks)
    start,cpu=monotonic(),process_time()
    for i in range(blocks):
        raw=(CACHE/f'{i:05d}.bin').read_bytes()
        checksum=sha256(raw).hexdigest()
        assert checksum==data[i]['sha256'] and int(data[i]['end'])==(i+1)*B
        if i<len(done):
            assert done[i][0]==(i+1)*B and done[i][1]==checksum
            continue
        counts=[0,0,0]
        keep=[]
        for p in range(max(2,i*B+1),(i+1)*B+1):
            if p%512==0 and (datetime.now(timezone.utc)>=until or (CACHE/'hold-first').exists()):
                raise TimeoutError('paused before next block')
            if S[p]:
                continue
            lo,hi=unpack_from('<II',raw,4*((p-1)%B))
            x=int.from_bytes(raw[lo:hi],'little')
            code=0 if p<=19 else reason(x)
            counts[code]+=1
            if code==0:
                keep.append(p)
        assert sum(counts)==int(data[i]['primes']) and len(keep)==counts[0]
        with OUT.open('a',encoding='ascii') as f:
            f.write(json.dumps([(i+1)*B,checksum,counts,keep])+'\n')
        print(datetime.now(timezone.utc).isoformat(timespec='seconds'),(i+1)*B,
              counts,'wall',round(monotonic()-start,2),'cpu',round(process_time()-cpu,2),flush=True)


if __name__=='__main__':
    main(int(argv[1]),datetime.fromisoformat(argv[2]))
