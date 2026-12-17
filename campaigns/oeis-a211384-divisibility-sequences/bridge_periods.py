"""Check proposed order witnesses with exact gcds, independently of GPU flags.

After order_scan.py and its --extra pass, collect into an append-only
scratch ledger. Blocks 1343 through 1999 are recomputed from the packed
lower half. All term bytes are authenticated against the earlier archive.
"""
from collections import defaultdict
from datetime import datetime
from hashlib import sha256
from math import gcd
from sys import argv
from time import monotonic,process_time
import json

from binary_filter import UTC,WORK,archive,lines
from memory_guard import GIB,check_memory
from order_scan import flagged,prior,LIMIT,N
from stream import Operands
from wide import elapsed,reblock,value,HERE,B

FILE=WORK/'bridge-periods.jsonl'


def sources():
    return {
        2:int(json.loads((HERE/'bridge-records.json').read_text())['terms'][str(2**31)],16),
        59:int(json.loads((HERE/'special.json').read_text())['values'][str(59**5)],16),
    }


def tasks():
    todo=defaultdict(list)
    for p in (2,59):
        for items,masked in ((flagged(p),True),
              (json.loads((WORK/f'unmasked-{p}.json').read_text()),False)):
            for t,d in items:
                assert 2<=d<=N and 2<=t<=LIMIT and pow(p,t,d)==1
                todo[(d-1)//B].append([p,t,d,masked])
    return todo


def collect(deadline):
    assert __debug__
    t0,cpu=monotonic(),process_time()
    def guard():
        check_memory(2*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    tests=tasks()
    rows,_=archive()
    powers=sources()
    identity=sha256(repr(sorted(powers.keys())).encode()+b''.join(
        x.to_bytes((x.bit_length()+7)//8,'big') for x in powers.values())).hexdigest()
    signatures=[sha256(json.dumps(tests[i]).encode()).hexdigest() for i in range(N//B)]
    priorrows=list(lines(FILE)) if FILE.exists() else []
    if FILE.exists():
        assert FILE.read_bytes().endswith(b'\n')
    for i,r in enumerate(priorrows):
        assert r['i']==i and r['hash']==rows[i]['sha256'] and r['tests']==signatures[i]
        assert r['powers']==identity
    if len(priorrows)==N//B:
        print('Done already')
        return
    z=Operands(N//B,guard,library='wide1074.dll')
    assert all(r['sha256']==rows[i]['sha256'] for i,r in enumerate(z.old[500:],500))
    print('Prefix ready',len(priorrows),sum(map(len,tests.values())),elapsed(t0,cpu),flush=True)
    hits=sum(len(r['hits']) for r in priorrows)
    for i in range(len(priorrows),N//B):
        guard()
        if i<500:
            raw=z.raw[i]
        elif i<1343:
            z.prepare(i*2)
            raw=z.cache[i]
        else:
            z.prepare(i)
            seed=bytes.fromhex(z.old[i-1]['last'])
            raw,r=reblock(z.lib,i,z.views,z.s,seed,0,int(rows[i]['bytes']))
            assert r['sha256']==rows[i]['sha256']
        actual=sha256(raw).hexdigest()
        assert actual==rows[i]['sha256']
        yes=[]
        for p,t,d,masked in tests[i]:
            x=value(raw,d)
            g=gcd(powers[p],x)
            assert not masked or g>1
            if g>1:
                yes.append([p,t,d,g])
        del raw
        row=dict(i=i,powers=identity,tests=signatures[i],hash=actual,hits=yes)
        with FILE.open('a',encoding='ascii',newline='') as f:
            f.write(json.dumps(row,separators=(',',':'))+'\n')
        hits+=len(yes)
        if i%10==9 or not i:
            print(datetime.now(UTC).isoformat(timespec='seconds'),i+1,hits,elapsed(t0,cpu),flush=True)
    print('Done',N//B,hits,elapsed(t0,cpu),flush=True)


if __name__=='__main__':
    collect(datetime.fromisoformat(argv[1]))
