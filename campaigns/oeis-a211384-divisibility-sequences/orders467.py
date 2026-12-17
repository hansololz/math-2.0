"""Search for extra 83*59^k exclusions using 467 | A(83*59^4)."""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from math import isqrt
from sys import argv
import json

from lift_orders import allowed, logs, order, smallest_factors, CACHE, B
from memory_guard import check_memory, GIB
from special_records import N, collect
from stream_records import records, HERE, WORK
from wide import value


def search(until, pilot):
    check_memory(GIB)
    data = collect(None) if pilot else json.loads((HERE/'special.json').read_text())
    assert int(data['values'][str(N)],16)%467 == 0
    archive = records('verification')
    used = defaultdict(set)
    for row in records('mixed-orders') + records('lift-orders'):
        if row['m']=='83':
            used[int(row['t'])].add(int(row['r']))

    def covered(r,t):
        return any(r%u in used.get(u,()) for j in range(1,isqrt(t)+1)
                   if t%j==0 for u in (j,t//j))

    hits,ans = 0,{}
    spf = smallest_factors(500*B)
    for i in range(500):
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-orders').exists():
            raise TimeoutError
        buf = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==archive[i]['sha256']
        for e in range(max(2,i*B+1),(i+1)*B+1):
            if not e%59 or not e%83 or value(buf,e)%467:
                continue
            hits += 1
            t = order(59,e,spf)
            if not allowed(t) or pow(83,t,e)!=1:
                continue
            for _,r in logs(59,e,t,[83]):
                if not covered(r,t):
                    ans.setdefault((t,r),e)
        if i%25==24:
            print((i+1)*B,hits,len(ans),flush=True)
    rows = []
    for (t,r),e in sorted(ans.items()):
        if covered(r,t):
            continue
        used[t].add(r)
        rows.append((83,59,N,e,r,t))
    print('Retained',len(rows),rows[:8])
    return 'm,p,d,e,r,t\n'+''.join(','.join(map(str,row))+'\n' for row in rows)


if __name__=='__main__':
    if not __debug__ or len(argv)<2 or argv[2:] not in ([],['--write'],['--pilot']):
        raise ValueError('Supply deadline and optionally --write or --pilot')
    pilot = '--pilot' in argv
    result = search(datetime.fromisoformat(argv[1]),pilot)
    if pilot:
        (WORK/'pilot-467.csv').write_text(result,encoding='ascii',newline='')
    else:
        path = HERE/'lift-83.csv'
        if '--write' in argv and not path.exists():
            with path.open('x',encoding='ascii',newline='') as f:
                f.write(result)
        assert path.read_text()==result
