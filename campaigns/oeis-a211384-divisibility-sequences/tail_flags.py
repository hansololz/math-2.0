"""Recover flags for 50M < n <= 100M using the archived block hashes.

This does not perform another prime-power search. The two main recurrence
passes have to agree before these masks are used. The second mask calculation
is from the serialized bytes within each block, checked before dropping it.
"""
from array import array
from csv import DictReader
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,lcm
from pathlib import Path
from struct import unpack_from
from sys import argv
from time import monotonic,process_time
import json

from masks import PRODUCT,DIVISORS,path,SMALL
from scan import B,CACHE,Table,smallest_factors,cofactors

HERE = Path(__file__).resolve().parent


def recover(deadline,stop):
    if not __debug__:
        raise ValueError('need assertions')
    assert 501<=stop<=1000
    start,cpu = monotonic(),process_time()
    with (HERE/'verification.csv').open() as f:
        rows = list(DictReader(f))
    first = [json.loads(line) for line in (CACHE/'blocks.jsonl').read_text().splitlines()]
    second = [json.loads(line) for line in (CACHE/'checked.jsonl').read_text().splitlines()]
    assert len(first)==len(second)==len(rows)==1000
    table = Table()
    def guard():
        if datetime.now(timezone.utc)>=deadline or (CACHE/'hold-tail').exists():
            raise TimeoutError('retain previous complete blocks')
    for i in range(1000):
        guard()
        assert int(rows[i]['end'])==first[i]['end']==second[i]['end']==(i+1)*B
        assert rows[i]['sha256']==first[i]['sha256']==second[i]['sha256']
        if i<500:
            table.load(i,rows[i]['sha256'])
        else:
            assert first[i]['last']==second[i]['last']
    print('Retained table checked in', round(monotonic()-start,2),flush=True)
    ledger = CACHE/'tail-checks.jsonl'
    done = [] if not ledger.exists() else [json.loads(l) for l in ledger.read_text().splitlines()]
    for i,(end,digest) in enumerate(done,500):
        assert end==(i+1)*B and sha256(path(i).read_bytes()).hexdigest()==digest
    if 500+len(done)>=stop:
        return
    s = smallest_factors(stop*B)
    get = table.get
    for i in range(500+len(done),stop):
        guard()
        stamp = monotonic()
        previous = get(i*B) if i==500 else int(first[i-1]['last'],16)
        binary = bytearray()
        offsets = array('I',[4*(B+1)])
        flags = array('H')
        for n in range(i*B+1,(i+1)*B+1):
            if n%2048==0:
                guard()
            if s[n]:
                u = lcm(*cofactors(n,s,get))
                previous += u-previous%u
            else:
                previous += 1
            binary.extend(previous.to_bytes((previous.bit_length()+7)//8,'little'))
            offsets.append(offsets[0]+len(binary))
            flags.append(DIVISORS[gcd(previous,PRODUCT)])
        assert previous==int(second[i]['last'],16)
        raw = offsets.tobytes()+binary
        assert sha256(raw).hexdigest()==rows[i]['sha256']
        assert len(raw)==int(rows[i]['bytes'])
        for j,mask in enumerate(flags):
            lo,hi = unpack_from('<II',raw,4*j)
            residue = int.from_bytes(raw[lo:hi],'little')%223092870
            assert mask==sum(1<<t for t,p in enumerate(SMALL) if residue%p==0)
        data = flags.tobytes()
        path(i).write_bytes(data)
        with ledger.open('a',encoding='ascii') as f:
            f.write(json.dumps([(i+1)*B,sha256(data).hexdigest()])+'\n')
        if i%5==4 or i==500 or i==stop-1:
            print(datetime.now(timezone.utc).isoformat(timespec='seconds'),(i+1)*B,
                  'block',round(monotonic()-stamp,2),'wall',round(monotonic()-start,1),
                  'CPU',round(process_time()-cpu,1),flush=True)


if __name__=='__main__':
    recover(datetime.fromisoformat(argv[1]),int(argv[2]))
