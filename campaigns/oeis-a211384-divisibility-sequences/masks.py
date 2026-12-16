"""Record divisibility by the first nine primes for CRT screening only."""
from array import array
from csv import DictReader
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import gcd, prod
from pathlib import Path
from sys import argv
from time import monotonic

from memory_guard import check_memory

CACHE = Path(__file__).resolve().parents[2]/'.local'/'a211384-run'/'table'
SMALL = (2,3,5,7,11,13,17,19,23)
DIVISORS = {prod(p for j,p in enumerate(SMALL) if mask>>j & 1): mask
            for mask in range(1<<len(SMALL))}
PRODUCT = prod(SMALL)


def path(i):
    return CACHE/f'{i:05}.flags'


def build(blocks, until):
    assert __debug__
    checked = [json.loads(line) for line in (CACHE/'checked.jsonl').read_text().splitlines()]
    assert blocks <= len(checked)
    t = monotonic()
    for i in range(blocks):
        if datetime.now(timezone.utc)>=until:
            break
        if path(i).exists() and path(i).stat().st_size==200000:
            continue
        check_memory()
        data = (CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest() == checked[i]['sha256']
        offsets = memoryview(data)[:400004].cast('I')
        flags = array('H')
        for j in range(100000):
            v = int.from_bytes(data[offsets[j]:offsets[j+1]],'little')
            mask = DIVISORS[gcd(v,PRODUCT)]
            if i == 0 or j%1024==0:
                assert mask == sum(1<<b for b,p in enumerate(SMALL) if v%p==0)
            flags.append(mask)
        path(i).write_bytes(flags.tobytes())
        if i%20==19 or i==blocks-1:
            print(i+1,round(monotonic()-t,2),flush=True)


def masks(blocks):
    check_memory(2 * (100000 * blocks + 1))
    table = array('H',[0])
    if blocks>1000:
        with Path(__file__).with_name('wide.csv').open(encoding='ascii') as src:
            rows=list(DictReader(src))
        assert 1000+len(rows)>=blocks
    for i in range(blocks):
        if i>=1000:
            raw=(CACHE.parents[1]/'a211384-dec16'/f'{i:05}.flags').read_bytes()
            row=rows[i-1000]
            assert int(row['end'])==(i+1)*100000 and len(raw)==200000
            assert sha256(raw).hexdigest()==row['flags_sha256']
            table.frombytes(raw)
            continue
        with path(i).open('rb') as f:
            table.fromfile(f,100000)
    assert len(table) == 100000*blocks + 1 and list(table[:7]) == [0,0,2,1,3,8,3]
    return table


if __name__=='__main__':
    build(int(argv[1]),datetime.fromisoformat(argv[2]))
