"""Test the common divisor 11*101^4 of four 101-smooth tails.
Replay a full authenticated block both ways and check the target term.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from math import lcm
from sys import argv
import json

from check_tails101 import CASES,LARGE
from singleton_bridge import Inputs,Reverse,PS,CAP,UTC,B,HERE,reblock,value
from memory_guard import check_memory,GIB

D=11*101**4
I=(D-1)//B
FILE=HERE/'eleven101.json'


def reproduce(until):
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until:
            raise TimeoutError
    z=Inputs(2*(I+1),guard,False)
    rev=Reverse('auditstream3000.dll',PS,CAP)
    with ThreadPoolExecutor(1) as helper:
        view=z.ready(I,helper)
        seed=bytes.fromhex(z.old[I-1]['last'])
        lo,r=reblock(z.lib,I,view.views,z.s,seed,0,CAP)
        assert r['sha256']==z.rows[I]['sha256']
        pts={str(j):hex(value(lo,j)) for j in range(D-1,D+2)}
        del lo
        guard()
        hi,t=rev.run(I,view,seed)
        assert t['sha256']==r['sha256']
        for j,x in pts.items():
            assert value(hi,int(j))==int(x,16)
        y=D//101
        small=value(z.raw[(y-1)//B],y)
    return dict(terms=pts,small=hex(small),sha256=r['sha256'])


def check(data):
    from stream_records import records
    row=records('continuation')[I-10740]
    assert int(row['end'])==(I+1)*B and row['sha256']==data['sha256']
    prev,x,nxt=(int(data['terms'][str(j)],16) for j in range(D-1,D+2))
    big=int(json.loads(LARGE.read_text())[str(D//11)],16)
    small=int(data['small'],16)
    mod=lcm(small,big)
    assert x==mod*(1+prev//mod) and x<nxt and x.bit_length()<=int(row['bits'])
    rows=[(m,p,k) for (m,p),k in CASES.items() if m*p**k%D==0]
    assert {m for m,_,_ in rows}=={11,407,1067,103499}
    assert all(p==101 and k>=4 for m,p,k in rows)
    print(D,'bits',x.bit_length(),'mod 72',x%72,'mod 3',x%3,'rows',rows,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('write','match','check')
    if argv[1]!='check':
        data=reproduce(datetime.fromisoformat(argv[2]))
        check(data)
        if argv[1]=='write' and not FILE.exists():
            with FILE.open('x',encoding='ascii',newline='') as f:
                json.dump(data,f,indent=1)
                f.write('\n')
        assert json.loads(FILE.read_text())==data
    check(json.loads(FILE.read_text()))
