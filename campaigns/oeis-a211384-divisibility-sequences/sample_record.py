"""Rehash every high-threshold prime list and sample its order proofs.
This is a quick independent control, not a replacement for check_record.
"""
from csv import DictReader
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic

from memory_guard import GIB,check_memory
from stream_records import HERE,WORK


def check(until):
    start=monotonic()
    with (HERE/'ap-higher.csv').open() as f:
        rows=list(DictReader(f))
    assert len(rows)==3243
    sampled=size=0
    for i,row in enumerate(rows):
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError(i)
        check_memory(GIB)
        raw=(WORK/'ap-higher'/f'{i:04}.bin').read_bytes()
        key=sha256(raw).digest()
        assert key.hex()==row['sha256']
        size+=len(raw)
        low,high=int(row['low']),int(row['high'])
        early=low<10**21
        d,e,w=(512,495,16) if early else (4096,315,76)
        assert len(raw)==w*63293
        # Choose the endpoints and one index per digest byte, with duplicates removed.
        picks={0,63292}
        for j,b in enumerate(key):
            picks.add((j*63293+b*247)//32)
        prev=high
        for pos in sorted(picks):
            assert 0<=pos<63293
            item=raw[pos*w:(pos+1)*w]
            t=int.from_bytes(item[:-4],'little')
            r=int.from_bytes(item[-4:],'little')
            assert prev<t and 1000*t<=1118*low and t%2==1
            assert (t-1)%(d//2)==(2*t-1)%e==0
            assert pow(3,(t-1)//2,t)==t-1
            odd=t-1
            while odd%2==0:
                odd//=2
            if early:
                assert r>7 and odd%r==0 and all(r%k for k in range(2,isqrt(r)+1))
                assert gcd(t,pow(3,(t-1)//r,t)-1)==1
            else:
                assert r==1
            assert (t-1)//odd*r>isqrt(t)
            prev=t
            sampled+=1
        if i%500==0:
            print('Lists',i+1,'checked samples',sampled,'seconds',round(monotonic()-start,2),flush=True)
    print('Complete',len(rows),size,sampled,round(monotonic()-start,2))


if __name__=='__main__':
    assert __debug__
    check(datetime.fromisoformat(argv[1]))
