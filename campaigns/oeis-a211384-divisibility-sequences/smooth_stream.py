"""Check the extra 97-smooth tests available above 268.5 million.

Use after stream_records.py --match. A pilot compares only the completed
points in the two local ledgers. The full run also checks the archive.
"""
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, lcm
from sys import argv
import json

from memory_guard import check_memory
from check_records import records
from check_smooth97 import TAIL, remaining
from stream import B, LEDGER, MAX, Operands, START, WORK, reblock, value
from stream_records import lines

Q = 502_870_481
POINTS = [11*73**4, 17*73**4, Q]


def main(until, pilot, write=False):
    def guard():
        check_memory()
        if datetime.now(timezone.utc) >= until or (WORK/'pause-stream').exists():
            raise TimeoutError

    guard()
    remaining()
    # At this cutoff these are the only new maximal divisors on the
    # index side or new factors on the predecessor side for the seven rows.
    extra = []
    for (m,p,k),(_,ps,*_) in TAIL.items():
        top = max(p**j for j in range(k+1) if p**j <= MAX*B)
        assert top <= START*B < MAX*B < top*p
        assert m == 1 or m*top > START*B
        if m > 1 and m*top <= MAX*B:
            extra.append(m*top)
        extra.extend(q for q in ps if q <= MAX*B)
    assert sorted(extra) == POINTS

    front = list(lines(LEDGER))
    back = {row['end']:row for f in WORK.glob('audit-*-*-*.jsonl') for row in lines(f)}
    archive = None if pilot else records('stream')
    todo = [n for n in POINTS if ((n-1)//B+1)*B in back]
    assert todo and (pilot or todo == POINTS)
    guard()
    z = Operands(MAX,guard)
    upper = {}
    for n in todo:
        guard()
        i = (n-1)//B
        j = i-START
        row = front[j]
        other = back[(i+1)*B]
        seed = bytes.fromhex(front[j-1]['last'])
        assert sha256(seed).hexdigest() == other['seed']
        z.prepare(i)
        raw, data = reblock(z.lib,i,z.views,z.s,seed,1,row['bytes'])
        assert all(row[key] == val for key,val in data.items())
        assert data['sha256'] == other['sha256']
        if archive:
            assert data['sha256'] == archive[j]['sha256']
            assert other['seed'] == archive[j]['seed']
        x = value(raw,n)
        if n == Q:
            assert hex(x) == row['special'][str(n)] == other['special'][str(n)]
            a,b = 59**4,83*59**3
            assert 2*Q+1 == 83*59**4 and a < b < 500*B
            u,v = [value(z.raw[(d-1)//B],d) for d in (a,b)]
            assert gcd(lcm(u,v),3) == 1
            print('Q',x.bit_length(),'gcds',gcd(x,u),gcd(x,v),gcd(lcm(u,v),3*x))
        else:
            assert value(z.raw[0],16) == 72
            upper[str(n)] = hex(x)
            print(n,x.bit_length(),'mod 72',x%72,'gcds with 3 and 72',gcd(x,3),gcd(x,72))
        del raw
    if not pilot:
        from pathlib import Path
        path=Path(__file__).with_name('smooth-upper.json')
        if write and not path.exists():
            with path.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(upper,indent=2)+'\n')
        if path.exists():
            assert json.loads(path.read_text())==upper


if __name__ == '__main__':
    if not __debug__ or len(argv)<2 or argv[2:] not in ([],['--pilot'],['--write']):
        raise ValueError('Use UTC cutoff, optionally --pilot or --write, with assertions enabled')
    main(datetime.fromisoformat(argv[1]),argv[2:]==['--pilot'],argv[2:]==['--write'])
