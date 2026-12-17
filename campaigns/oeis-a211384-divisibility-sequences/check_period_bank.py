"""Replay bridge-orders.csv without reading any order discovery files.
Usage: check_period_bank.py ISO_UTC_CUTOFF. Continues by entire blocks.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd
from sys import argv
from time import monotonic, process_time
import json

from auditstream import Review
from check_prime_periods import extract
from memory_guard import check_memory, GIB
from stream_records import records, HERE, WORK, lines, B
from twin import Lower
from wide import address, elapsed

BANK=HERE/'bridge-orders.csv'
LOG=WORK/'check-period-bank.jsonl'
COUNT=2000


def checks():
    power=json.loads((HERE/'bridge-records.json').read_text())['terms']
    old=json.loads((HERE/'special.json').read_text())['values']
    a={2:int(power[str(2**31)],16),59:int(old[str(59**5)],16)}
    todo=defaultdict(list)
    seen=set()
    data=BANK.read_bytes()
    assert data.startswith(b'p,t,d,g\n') and data.endswith(b'\n')
    for line in data.splitlines()[1:]:
        p,t,d,g=map(int,line.split(b','))
        assert (p,t) not in seen and p in a and 2<=t<=5000000
        seen.add((p,t))
        assert 2<=d<=COUNT*B and g>1 and a[p]%g==0
        s=1
        for bit in bin(t)[2:]:
            s=s*s%d
            if bit=='1':
                s=s*p%d
        assert s==1
        todo[(d-1)//B].append((p,d,g))
    return sha256(data+repr(sorted((k,hex(v)) for k,v in a.items())).encode()).hexdigest(),todo,a


def rebuild(until):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(2*GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError('period replay')
    guard()
    key,tests,a=checks()
    expected=records('verification')+records('wide')+records('wide-extra')
    assert len(expected)>=COUNT
    records_done=list(lines(LOG)) if LOG.exists() else []
    if LOG.exists():
        assert LOG.read_bytes().endswith(b'\n')
    for i,row in enumerate(records_done):
        assert row==[key,i,expected[i]['sha256'],len(tests[i])]
    count=sum(row[-1] for row in records_done)
    if len(records_done)<COUNT:
        z=Lower(COUNT,guard,library='wide1074.dll')
        r=Review(guard,maximum=COUNT,library='auditstream1074.dll',operands=z)
        print('Prefix ready',len(records_done),count,key,elapsed(start,cpu),flush=True)
        with ThreadPoolExecutor(1) as pool:
            for i in range(len(records_done),COUNT):
                guard()
                if i<500:
                    buf=z.raw[i]
                else:
                    view=z.ready(i,pool)
                    if i==500:
                        t=extract(z.raw[499],500*B)
                        seed=t.to_bytes((t.bit_length()+7)//8,'little')
                    else:
                        seed=bytes.fromhex(z.old[i-1]['last'])
                    buf=bytearray(int(expected[i]['bytes']))
                    ptr,sizes=view.views
                    code=r.lib.review(i,ptr,sizes,len(ptr),r.primes,len(r.primes),
                                      r.work,seed,len(seed),address(buf),len(buf),r.events)
                    assert code==0
                    del view
                actual=sha256(buf).hexdigest()
                assert actual==expected[i]['sha256'] and int(expected[i]['end'])==(i+1)*B
                for p,d,g in tests[i]:
                    assert gcd(extract(buf,d),a[p])==g
                del buf
                count+=len(tests[i])
                with LOG.open('a',encoding='ascii',newline='') as f:
                    f.write(json.dumps([key,i,actual,len(tests[i])])+'\n')
                if i%10==9:
                    print(datetime.now(timezone.utc).isoformat(timespec='seconds'),
                          i+1,count,elapsed(start,cpu),flush=True)
    assert count==sum(len(v) for v in tests.values())
    print('Done',COUNT,count,key,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    assert __debug__ and len(argv)==2
    rebuild(datetime.fromisoformat(argv[1]))
