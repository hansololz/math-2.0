"""Search for uncovered exponents with the new factor at 29 * 101**4."""
from hashlib import sha256
from math import gcd
from sys import argv
from stream_records import records, B, HERE
from wide import CACHE, value
from million_orders import inputs
from memory_guard import check_memory,GIB
from datetime import datetime, timezone
import json

D=29*101**4
F=14243
ROWS=(667,24679)


def survivors(top):
    g,_=inputs()
    for name in ['million-orders','longer-orders','shared-orders']:
        for row in records(name):
            m,p,d,e,k,t=map(int,row.values())
            g[m,p].add((k,t))
    assert sum(map(len,g.values()))==169826
    for m in ROWS:
        mask=bytearray([1])*(top+1)
        for r,t in g[m,101]:
            if r<=top:
                mask[r::t]=bytes(1+(top-r)//t)
        yield m,[k for k,x in enumerate(mask) if x and k>100]


def scan(limit,top,until):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    z=int(json.loads((HERE/'adjacent-3017.json').read_text())['terms'][str(D)],16)
    assert z%F==0
    earlier=23*101**4
    x=int(json.loads((HERE/'shared-23.json').read_text())['terms'][str(earlier)],16)
    assert x%F
    ys=list(survivors(top))
    data=records('verification')
    count=0
    primitive=[]
    rows=[]
    for i in range(limit):
        guard()
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==data[i]['sha256']
        for e in range(i*B+1,(i+1)*B+1):
            a=value(buf,e)
            if a%F:
                continue
            count+=1
            if any(e%v==0 for v in primitive):
                continue
            primitive.append(e)
            if gcd(a,x)>1 or e%101==0:
                continue
            for m,ks in ys:
                if gcd(m,e)!=1:
                    continue
                k=next((j for j in ks if m*pow(101,j,e)%e==1),None)
                if k is not None:
                    rows.append((m,k,e))
                    print('Hit',m,k,e,'gcd',gcd(a,z),flush=True)
        del buf
    print('Count',count,'primitive',len(primitive),'hits',len(rows))


if __name__=='__main__':
    assert __debug__
    scan(int(argv[1]),int(argv[2]),datetime.fromisoformat(argv[3]))
