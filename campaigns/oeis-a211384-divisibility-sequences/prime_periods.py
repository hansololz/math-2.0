"""Search for additional prime periods at bases 2 and 59.

Targets are optional. Every published row is checked independently.
Generate a local candidate list first, then evaluate recurrence blocks
only until a witness has been found for a given period or time runs out.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic
import json

from memory_guard import GIB,check_memory
from stream_records import records, HERE, WORK, lines, B
from twin import Lower, OUT, LEDGER, MAX
from wide import reblock, value

LIMIT = 1074000000
SIEVE = WORK/'period-candidates.json'
LOG = WORK/'period-blocks.jsonl'
BASES = {2:30, 59:5}


def guard():
    check_memory(3*GIB)
    if datetime.now(timezone.utc)>=until or (WORK/'pause-periods').exists():
        raise TimeoutError('periods')


def candidates(limit):
    # For odd prime t, a prime dividing p^t-1 either divides p-1
    # or is 1 modulo 2t. Keep all products up to LIMIT, except
    # divisors of p-1 alone (already tested in the prime-power scan).
    guard()
    prime = bytearray([1])*((LIMIT+1)//2)
    prime[0] = 0
    for q in range(3,isqrt(LIMIT)+1,2):
        if prime[q//2]:
            begin = (q*q)//2
            prime[begin::q] = bytes(len(range(begin,len(prime),q)))
    known = {2:{37,53,73},59:set()}
    for name in ('families','orders'):
        for row in records(name):
            p,t = int(row['p']),int(row['t'])
            if p in known:
                known[p].add(t)
    rows = []
    start = monotonic()
    for t in range(13,limit+1,2):
        if not prime[t//2]:
            continue
        todo = [p for p in BASES if t not in known[p]]
        if not todo:
            continue
        guard()
        factors = {2:set(),59:{2,29}}
        v = prime[::t]
        k = v.find(b'\1',1)
        while k!=-1:
            q = 2*k*t+1
            for p in todo:
                if pow(p,t,q)==1:
                    factors[p].add(q)
            k = v.find(b'\1',k+1)
        for p in todo:
            ds = [1]
            for q in sorted(factors[p]):
                d = q
                more = []
                while d<=LIMIT and pow(p,t,d)==1:
                    more.extend(a*d for a in ds if a*d<=LIMIT)
                    d *= q
                ds.extend(more)
            for d in sorted(ds):
                if (p-1)%d:
                    assert pow(p,t,d)==1
                    rows.append([p,t,d])
        if t%100<12:
            print('prime',t,'candidates',len(rows),'time',round(monotonic()-start,2),flush=True)
    print('Candidates',len(rows),'blocks',len({(d-1)//B for p,t,d in rows}),flush=True)
    SIEVE.write_text(json.dumps(rows),encoding='ascii')


def evaluate(limit):
    guard()
    tests = json.loads(SIEVE.read_text())
    table = defaultdict(list)
    for p,t,d in tests:
        if t<=limit:
            table[(d-1)//B].append((p,t,d))
    processed = set()
    covered = set()
    if LOG.exists():
        with LOG.open('rb') as f:
            for s in f:
                assert s.endswith(b'\n')
                i,cap,hits = json.loads(s)
                processed.update((i,t) for _,t,_ in table[i] if t<=cap)
                covered.update((p,t) for p,t,_,_ in hits)
    allrows = sum((records(name) for name in
                   ('verification','wide','wide-extra','stream','twin')),[])
    assert len(allrows)*B == LIMIT
    special = json.loads((HERE/'special.json').read_text())
    terms = {p:int(special['values'][str(p**j)],16) for p,j in BASES.items()}
    front = list(lines(LEDGER))
    tail = [row for row,_ in lines(OUT)]
    z = Lower(LIMIT//B,guard,extra_rows=front,library='wide1074.dll')
    start = monotonic()
    with ThreadPoolExecutor(1) as pool:
        for i in sorted(table):
            guard()
            todo = [(p,t,d) for p,t,d in table[i] if (p,t) not in covered and (i,t) not in processed]
            if not todo:
                continue
            if i<500:
                buf = z.raw[i]
            elif i<1343:
                # The stored differences include block 500, whose previous
                # term is in a mapped block with no entry in z.old.
                buf = z.produce(i)
            else:
                view = z.ready(i,pool)
                seed = bytes.fromhex((z.old[i-1] if i<=MAX else tail[i-MAX-1])['last'])
                buf,row = reblock(z.lib,i,view.views,z.s,seed,1,int(allrows[i]['bytes']))
                del view
            assert sha256(buf).hexdigest()==allrows[i]['sha256']
            hits = []
            for p,t,d in todo:
                if (p,t) in covered:
                    continue
                x = value(buf,d)
                if gcd(terms[p],x)>1:
                    hits.append((p,t,d,hex(x)))
                    covered.add((p,t))
            del buf
            with LOG.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps([i,limit,hits])+'\n')
            print('block',i,'limit',limit,'total hits',len(covered),'time',
                  round(monotonic()-start,2),flush=True)


if __name__=='__main__':
    if not __debug__ or len(argv)!=4 or argv[1] not in ('list','test'):
        raise ValueError('Use list or test, prime limit and UTC cutoff')
    until = datetime.fromisoformat(argv[3])
    limit = int(argv[2])
    assert 13<=limit<=10000
    (candidates if argv[1]=='list' else evaluate)(limit)
