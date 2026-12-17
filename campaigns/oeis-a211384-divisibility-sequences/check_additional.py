"""Check further sufficient progression tests and the new coefficient.

The earlier reduction and the table and mixed-orders checks are inputs.
No extra term cache is needed for the arithmetic on the archived data.
With --table additionally recheck all small e against the retained terms.
"""
from csv import DictReader
from hashlib import sha256
from math import gcd
from struct import unpack_from
from sys import argv
import json

from check_smooth97 import TAIL
from special_records import families,collect
from stream_records import HERE,WORK,B,records
from wide import CACHE


def main(pilot,table):
    data=collect(None) if pilot else json.loads((HERE/'special.json').read_text())
    terms={int(k):int(v,16) for k,v in data['values'].items()}
    terms.update({int(k):int(v,16) for k,v in
                  json.loads((HERE/'smooth-upper.json').read_text()).items()})
    assert terms[11*73**4]%72==8 and terms[17*73**4]%72==65
    name=WORK/'pilot-additional.csv' if pilot else HERE/'additional-orders.csv'
    with name.open(encoding='ascii') as f:
        tests=list(DictReader(f))
    cases={(m,p):k for m,p,k in TAIL}
    seen={(int(row['m']),int(row['p']),int(row['r']),int(row['t']))
          for row in records('mixed-orders')}
    needed=set()
    for row in tests:
        m,p,d,e,r,t=[int(row[c]) for c in ('m','p','d','e','r','t')]
        assert 1<e<=10**6 and 0<=r<t<=20000
        assert p==73 and m in (11,17,23) and d==m*p**4 and cases[m,p]>=4
        assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
        assert (m,p,r,t) not in seen
        seen.add((m,p,r,t))
        needed.add(e)
    file=HERE/'additional-terms.json'
    if table:
        archive=records('verification')
        result={}
        for i in sorted({(e-1)//B for e in needed}):
            buf=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(buf).hexdigest()==archive[i]['sha256']
            for e in sorted(needed):
                if (e-1)//B==i:
                    x,y=unpack_from('<II',buf,4*((e-1)%B))
                    assert 4*(B+1)<=x<y<=len(buf)
                    result[str(e)]=hex(int.from_bytes(buf[x:y],'little'))
        if not pilot and '--write' in argv and not file.exists():
            with file.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(result,indent=2)+'\n')
        if not pilot:
            assert json.loads(file.read_text())==result
    else:
        result=json.loads(file.read_text())
    assert needed==set(map(int,result))
    for row in tests:
        assert gcd(terms[int(row['d'])],int(result[row['e']],16))>1
    print('Additional progressions checked',len(tests))
    families(terms,tests)


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--table'],['--pilot'],['--table','--write']):
        raise ValueError('Use assertions and optionally --table, --table --write or --pilot')
    main('--pilot' in argv,len(argv)>1)
