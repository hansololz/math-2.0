"""Reconstruct either selected 101-smooth block with Python integers.
The previous seed and authenticated proper-divisor data remain shared.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from math import isqrt,lcm
from struct import pack_into
from sys import argv
from time import monotonic,process_time
import json

from binary_bridge import Prefix,archive,elapsed,UTC
from continuation import M,B,LOG,HERE,WORK,lines,records,LIMIT
from memory_guard import check_memory,GIB
from reset59 import get,splits


def replay(until,paired):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    target=59**3*101**2 if paired else M
    i=(target-1)//B
    if paired:
        from binary_bridge import PAIR
        doc=json.loads((HERE/'pair101-records.json').read_text())
        previous=next(r for r in lines(PAIR.file) if r['i']==i-1)
        assert previous['direct']['last']==previous['reverse']['last']
        seed=bytes.fromhex(previous['direct']['last'])
        a,b=doc['blocks'][-2:]
        assert a[0]==i-1 and b[0]==i and a[4]==a[6] and b[3:5]==b[5:7]
        record=dict(seed=a[4],last=b[4],sha256=b[3],primes=b[1],
                    min_index=b[8],min_gap=int(b[9],16))
    else:
        record=records('continuation')[i-LIMIT]
        assert int(record['end'])==(i+1)*B
        previous=next(r for r,_ in lines(LOG) if r['end']==i*B)
        seed=bytes.fromhex(previous['last'])
        doc=json.loads((HERE/'continuation-101.json').read_text())
    assert sha256(seed).hexdigest()==record['seed']
    x=int.from_bytes(seed,'little')
    terms={int(k):int(v,16) for k,v in doc['terms'].items()}
    assert sorted(terms)==list(range(target-2,target+2))
    rows,_=archive()
    high=(i+1)*B
    primes=[p for p in range(2,isqrt(high)+1) if all(p%j for j in range(2,isqrt(p)+1))]
    z=Prefix(rows,guard,i+1)
    print('Prefix ready',i,elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as pool:
        view=z.ready(i,pool)
        data=bytearray(4*(B+1))
        best=None
        seen=set()
        count=0
        for n,ps in splits(i*B+1,high,primes):
            if n%10000==0:
                guard()
                print('Through',n-1,elapsed(start,cpu),flush=True)
            modulus=lcm(*(get(z,n//p) for p in ps))
            gap=modulus-x%modulus
            if ps==[n]:
                assert gap==1
                count+=1
            else:
                assert gap>1
                best=min(best or (gap,n),(gap,n))
            x+=gap
            if n in terms:
                assert x==terms[n]
                seen.add(n)
            pack_into('<I',data,4*((n-1)%B),len(data))
            raw=x.to_bytes((x.bit_length()+7)//8,'little')
            data.extend(raw)
        pack_into('<I',data,4*B,len(data))
        assert sha256(data).hexdigest()==record['sha256']
        assert sha256(raw).hexdigest()==record['last']
        assert seen==terms.keys() and terms[target]%72==(44 if paired else 16)
        assert count==int(record['primes'])
        assert best==(int(record['min_gap']),int(record['min_index']))
        print('Done',high,count,'primes',len(seen),'selected terms',elapsed(start,cpu),flush=True)
        del view


if __name__=='__main__':
    assert __debug__ and argv[2:] in ([],['--pair'])
    replay(datetime.fromisoformat(argv[1]),'--pair' in argv)
