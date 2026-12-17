"""Find extra exclusions by allowing more prime powers in the periods.

The checker only needs divisibilities of powers, not least orders.
A pilot uses the local paired ledger and additional-order pilot.
"""
from collections import defaultdict
from csv import DictReader
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, isqrt
from sys import argv
from time import monotonic
import json

from check_smooth97 import TAIL
from memory_guard import check_memory, GIB
from mixed_orders import M, logs, order, smallest_factors
from special_records import collect
from stream_records import HERE, WORK, B, records
from wide import CACHE, value

MOD = M * 6
LIMIT = 50_000
MAXQ = 251
OUT = HERE / 'lift-orders.csv'


def allowed(t):
    if t > LIMIT:
        return False
    u = t // gcd(t, MOD)
    if u > MAXQ:
        return False
    for p in range(2, isqrt(u)+1):
        if u % p == 0:
            while u % p == 0:
                u //= p
            return u == 1
    return True


def search(limit, until, pilot):
    start = monotonic()
    check_memory(GIB)
    data = collect(None) if pilot else json.loads((HERE/'special.json').read_text())
    terms = {int(n): int(x, 16) for n, x in
             (data['values'] | json.loads((HERE/'smooth-upper.json').read_text())).items()}
    archive = records('verification')
    blocks = {}

    def get(n):
        if n not in terms:
            j = (n-1)//B
            if j not in blocks:
                buf = (CACHE/f'{j:05d}.bin').read_bytes()
                assert sha256(buf).hexdigest() == archive[j]['sha256']
                blocks[j] = buf
            terms[n] = value(blocks[j], n)
        return terms[n]

    cases = defaultdict(dict)
    for m, p, k in TAIL:
        if m in (1, 67):
            continue
        # Always use only the data available by 715M, even when
        # regenerating later. The 83 row here starts at exponent 22.
        j = 5 if p == 59 else 4
        b = 3 if m in (59, 83) else 4
        ds = (m*p**b,) if b == j else (p**j, m*p**b)
        cases[p][m] = [(d, get(d)) for d in ds]
    blocks.clear()
    add = WORK/'pilot-additional.csv' if pilot else HERE/'additional-orders.csv'
    used = defaultdict(set)
    with add.open(encoding='ascii') as f:
        for row in records('mixed-orders') + list(DictReader(f)):
            m, t, r = (int(row[key]) for key in ('m','t','r'))
            if t <= LIMIT:
                used[m,t].add(r)
    spf = smallest_factors(limit)
    orders = {t for t in range(1, LIMIT+1) if allowed(t)}
    divisors = {t: sorted({d for i in range(1,isqrt(t)+1) if t%i == 0
                           for d in (i, t//i)}) for t in orders}

    def covered(m, r, t):
        return any(r%d in used.get((m,d), ()) for d in divisors[t])

    found = {}
    for i in range(limit//B):
        check_memory(GIB)
        buf = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest() == archive[i]['sha256']
        for e in range(max(2,i*B+1), (i+1)*B+1):
            if e % 2000 == 0:
                if datetime.now(timezone.utc) >= until or (WORK/'pause-orders').exists():
                    raise TimeoutError
            x = None
            for p, group in cases.items():
                if e % p == 0:
                    continue
                t = order(p, e, spf)
                if t not in orders:
                    continue
                possible = [m for m in group if e % m and pow(m,t,e) == 1]
                if not possible:
                    continue
                for m, r in logs(p,e,t,possible):
                    if (m,r,t) in found or covered(m,r,t):
                        continue
                    if x is None:
                        x = value(buf, e)
                    for d, y in group[m]:
                        if gcd(x,y) > 1:
                            found[m,r,t] = (p,d,e)
                            break
        if i % 10 == 0 or (i+1)*B == limit:
            print('Through', (i+1)*B, 'found', len(found),
                  'seconds', round(monotonic()-start,2), flush=True)
    rows = []
    for m,r,t in sorted(found, key=lambda key:(key[2],key[0],key[1])):
        if covered(m,r,t):
            continue
        used[m,t].add(r)
        p,d,e = found[m,r,t]
        rows.append((m,p,d,e,r,t))
    print('Retained',len(rows),'first',rows[:8],flush=True)
    return 'm,p,d,e,r,t\n'+''.join(','.join(map(str,row))+'\n' for row in rows)


if __name__ == '__main__':
    if not __debug__ or len(argv)<3 or argv[3:] not in ([],['--pilot'],['--write']):
        raise ValueError('Use limit, UTC deadline, optionally --write or --pilot')
    n = int(argv[1])
    assert 1 <= n//B <= 500 and n%B == 0
    trial = argv[3:] == ['--pilot']
    result = search(n, datetime.fromisoformat(argv[2]), trial)
    if trial:
        (WORK/'pilot-lift.csv').write_text(result,encoding='ascii',newline='')
    else:
        if argv[3:] == ['--write'] and not OUT.exists():
            with OUT.open('x',encoding='ascii',newline='') as dst:
                dst.write(result)
        assert OUT.read_text() == result
