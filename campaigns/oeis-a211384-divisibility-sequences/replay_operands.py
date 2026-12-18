"""Check the small archived inputs and replay singleton index cofactors.
Use all 500 base block hashes and the committed hash of each replay.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import isqrt,lcm
from struct import pack_into
from sys import argv
from time import monotonic
import json

from check_front import operands
from memory_guard import check_memory,GIB
from reset59 import get,splits
from stream_records import B,HERE,records
from twin import Lower


def check(until):
    start=monotonic()
    def guard():
        check_memory(3*GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    z=Lower(710,guard)
    terms=operands(False)
    for name,field in [('front-limit.json','small'),('outer-records.json','operands'),
                       ('singleton-1.json','operands'),('singleton-2.json','operands')]:
        for k,v in json.loads((HERE/name).read_text())[field].items():
            n,x=int(k),int(v,16)
            assert terms.setdefault(n,x)==x
    for n,x in terms.items():
        if n<=500*B:
            assert get(z,n)==x
    print('Checked through 50M',sum(n<=500*B for n in terms),round(monotonic()-start,2),flush=True)
    rows=records('verification')
    want=[57750487,60114493,70274689]
    for target in want:
        guard()
        i=(target-1)//B
        row=rows[i]
        assert int(row['end'])==(i+1)*B
        prev=z.produce(i-1)
        assert sha256(prev).hexdigest()==rows[i-1]['sha256']
        z.cache[i-1]=prev
        x=get(z,i*B)
        del z.cache[i-1],prev
        buf=bytearray(4*(B+1))
        high=(i+1)*B
        ps=[p for p in range(2,isqrt(high)+1) if all(p%j for j in range(2,isqrt(p)+1))]
        seen=False
        for n,factors in splits(i*B+1,high,ps):
            if n%10000==0:
                guard()
            d=lcm(*(get(z,n//p) for p in factors))
            x+=d-x%d
            pack_into('<I',buf,4*((n-1)%B),len(buf))
            buf.extend(x.to_bytes((x.bit_length()+7)//8,'little'))
            if n==target:
                assert x==terms[n]
                seen=True
        pack_into('<I',buf,4*B,len(buf))
        assert seen and sha256(buf).hexdigest()==row['sha256']
        print('Verified',target,'block',i,'seconds',round(monotonic()-start,2),flush=True)
        del buf


if __name__=='__main__':
    assert __debug__
    check(datetime.fromisoformat(argv[1]))
