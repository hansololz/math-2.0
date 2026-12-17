"""Recheck optional prime-period witnesses, including a segmented replay.

Use --write after the candidate pass. With --table and a UTC cutoff,
rebuild each witness block. Without it, check arithmetic on archived terms.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd,isqrt
from struct import unpack_from
from sys import argv
import json

from auditstream import Review
from check_orders import bound, ceildiv, S
from memory_guard import check_memory, GIB
from stream_records import records, HERE, WORK, lines, B
from twin import Lower, OUT, LEDGER, MAX, LIMIT
from wide import address

FILE = HERE/'prime-periods.json'


def from_ledger():
    result = []
    with (WORK/'period-blocks.jsonl').open('rb') as f:
        for s in f:
            i,cap,rows = json.loads(s)
            for p,t,d,x in rows:
                assert (d-1)//B==i and t<=cap
                result.append([p,t,d,x])
    return sorted(result)


def extract(buf,d):
    a,b = unpack_from('<II',buf,4*((d-1)%B))
    assert 4*(B+1)<=a<b<=len(buf)
    return int.from_bytes(buf[a:b],'little')


def rebuild(tests,until):
    def guard():
        check_memory(3*GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-pcheck').exists():
            raise TimeoutError('replay')
    guard()
    expected = sum((records(name) for name in
                    ('verification','wide','wide-extra','stream','twin')),[])
    assert len(expected)==LIMIT
    byblock = defaultdict(list)
    for _,_,d,x in tests:
        byblock[(d-1)//B].append((d,int(x,16)))
    z = Lower(LIMIT,guard,extra_rows=list(lines(LEDGER)),library='wide1074.dll')
    top = [row for row,_ in lines(OUT)]
    r = Review(guard,maximum=LIMIT,library='auditstream1074.dll',operands=z)
    with ThreadPoolExecutor(1) as pool:
        for i,items in sorted(byblock.items()):
            guard()
            if i<500:
                buf = z.raw[i]
            else:
                view = z.ready(i,pool)
                if i==500:
                    t = extract(z.raw[499],500*B)
                    seed = t.to_bytes((t.bit_length()+7)//8,'little')
                else:
                    seed = bytes.fromhex((z.old[i-1] if i<=MAX else top[i-MAX-1])['last'])
                buf = bytearray(int(expected[i]['bytes']))
                ptr,sizes = view.views
                code = r.lib.review(i,ptr,sizes,len(ptr),r.primes,len(r.primes),
                                    r.work,seed,len(seed),address(buf),len(buf),r.events)
                assert code==0
                del view
            assert sha256(buf).hexdigest()==expected[i]['sha256']
            for n,x in items:
                assert extract(buf,n)==x
            del buf
            print('Matched block',i,flush=True)
    print('Rechecked',len(tests),'values in',len(byblock),'blocks')


def validate(tests):
    powers = json.loads((HERE/'special.json').read_text())['values']
    known = {2:set(),59:set()}
    for r in records('orders'):
        known[int(r['p'])].add(int(r['t']))
    # These three separate exclusions are verified by binary_witness.py.
    known[2].update((37,53,73))
    new = {2:[],59:[]}
    for p,t,d,x in tests:
        assert 13<=t<=10000 and all(t%i for i in range(2,isqrt(t)+1))
        assert p in known and t not in known[p]
        assert 1<d<=1074000000 and pow(p,t,d)==1
        j = 30 if p==2 else 5
        assert j<=t
        y = int(powers[str(p**j)],16)
        assert int(x,16)>0 and gcd(y,int(x,16))>1
        known[p].add(t)
        new[p].append(t)
    for p,ts in known.items():
        x,_,_ = bound(ts)
        print('Base',p,'new prime periods',len(new[p]),sorted(new[p])[:12])
        print('Scaled by',S,x,'upper per million',ceildiv(x*10**6,S))


if __name__=='__main__':
    if not __debug__ or (argv[1:] not in ([],['--match'],['--write'],['--pilot'])
                         and not (len(argv)==3 and argv[1]=='--table')):
        raise ValueError('Use --match, --write, --pilot, --table UTC or no arguments')
    if argv[1:] in (['--match'],['--write'],['--pilot']):
        tests = from_ledger()
    else:
        tests = json.loads(FILE.read_text())
    validate(tests)
    if '--write' in argv and not FILE.exists():
        with FILE.open('x',encoding='ascii',newline='') as f:
            json.dump(tests,f,separators=(',',':'))
            f.write('\n')
    if '--pilot' not in argv:
        assert json.loads(FILE.read_text())==tests
    if '--table' in argv:
        rebuild(tests,datetime.fromisoformat(argv[2]))
