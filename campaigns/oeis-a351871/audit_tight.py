"""Replay all completed scale exclusions through m=43 from the second implementation."""
from rebuild_windows import reconstruct
from math import gcd
from pathlib import Path
from time import monotonic
if __name__=='__main__':
    assert __debug__
    raw=Path('tight_scale.txt').read_bytes()
    rows=raw.decode('utf16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    start=monotonic()
    n=0
    record=0
    it=iter(rows)
    for m in range(3,44,2):
        for u in range(1,m,2):
            if gcd(m,u)!=1:continue
            a,b,_,_,count,top=map(int,next(it).split()[:6])
            assert (a,b)==(m,u)
            total=highest=0
            for A,B,r,d,w in reconstruct(m,u):
                assert (m,u)==(A,B)
                total+=w
                highest=max(highest,m*(r+(w-1)*d))
            assert highest==top and total==count and top<10**87
            if top>record:record=top;pair=(m,u)
            n+=1
        print('through',m,n,monotonic()-start,flush=True)
    assert n==199
    print('verified',n,record,pair)
