"""Archive additional period witnesses from the two order searches.
Each retained row needs only modular exponentiation and two divisibilities.
Run check_period_bank.py to replay the latter on authenticated data.
"""
from csv import DictReader
from io import StringIO
from hashlib import sha256
from math import gcd
from sys import argv
import json

from bridge_periods import FILE, sources, archive, B, lines, HERE, prior, LIMIT, N
from order_scan import mark

DEST=HERE/'bridge-orders.csv'


def gather():
    rows,_=archive()
    data={2:{},59:{}}
    completed=0
    powers=sources()
    identity=sha256(repr(sorted(powers.keys())).encode()+b''.join(
        x.to_bytes((x.bit_length()+7)//8,'big') for x in powers.values())).hexdigest()
    total=0
    for r in lines(FILE):
        i=r['i']
        assert i==completed and r['powers']==identity and r['hash']==rows[i]['sha256']
        for p,t,d,g in r['hits']:
            assert (d-1)//B==i and g>1 and powers[p]%g==0 and pow(p,t,d)==1
            if t not in data[p] or d<data[p][t][0]:
                data[p][t]=d,g
            total+=1
        completed+=1
    assert completed*B==N and FILE.read_bytes().endswith(b'\n')
    print('Checked blocks and hits',completed,total)
    text=StringIO()
    text.write('p,t,d,g\n')
    for p,table in data.items():
        mask=bytearray(LIMIT+1)
        for t in prior(p):
            mark(mask,t)
        for t,(d,g) in sorted(table.items()):
            if mask[t]:
                continue
            mark(mask,t)
            text.write(f'{p},{t},{d},{g}\n')
    return text.getvalue()


def validate():
    powers=sources()
    entries={2:{},59:{}}
    with DEST.open(encoding='ascii') as f:
        for r in DictReader(f):
            p,t,d,g=(int(r[k]) for k in ('p','t','d','g'))
            assert 2<=t<=LIMIT and 2<=d<=N and g>1 and powers[p]%g==0
            assert pow(p,t,d)==1 and t not in entries[p]
            entries[p][t]=(d,g)
    for p,more in entries.items():
        print(p,'new periods',len(more),'first',sorted(more)[:12])
        # No new witness may divide any earlier archived unresolved power.
        if p==2:
            assert all(41%t for t in more)
        if p==59:
            assert all(13%t for t in more)
    return entries


if __name__=='__main__':
    assert __debug__ and argv[1:] in ([],['--write'],['--match'])
    if argv[1:]:
        s=gather()
        if '--write' in argv and not DEST.exists():
            with DEST.open('x',encoding='ascii',newline='') as f:
                f.write(s)
        assert s==DEST.read_text(encoding='ascii')
    validate()
