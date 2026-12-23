"""Independently replay shortcuts. All steps except the shortcuts are literal greedy moves."""
from pathlib import Path
from collections import Counter
import sys

def replay(file):
    n,*choices=map(int,Path(__file__).with_name(file).read_text().split())
    N=1<<n
    M=N-1
    it=iter(choices)
    seq=[]
    seen=set()
    cols=[0]*N
    x=0
    jumps=Counter()
    violations=Counter()
    while True:
        assert x not in seen
        assert all(x-(1<<i) in seen for i in range(x.bit_length()) if x>>i&1)
        seen.add(x);seq.append(x)
        q,d=divmod(x,N)
        assert q==cols[d]
        cols[d]+=1
        y=1
        while y in seen or x&y:y+=1
        if x==M:
            assert y%N==seq[-2]%N==0
            assert max(y,seq[-2])<n*N
            assert all(u in seen for u in range(N)) and next(it,None) is None
            print('relaxation',file,n,len(seq)-1,seq[-2]//N,y//N,'jumps',sum(jumps.values()))
            print('jump pairs',sorted(jumps.items()),'violations',violations)
            break
        if q and y>=N:
            assert seq[-2]==M-d
            w=next(it)
            h=cols[w]
            z=h*N+w
            assert h>0 and M-w not in seen
            jumps[q,h]+=1
            violations['overlap']+=bool(z&x)
            violations['higher bits overlap']+=bool(q&h)
            violations['wrong next quotient']+=h!=y//N
            violations['not least']+=y!=z
            violations['odd return']+=h%2
            if sum(jumps.values())==1:
                print('first jump',seq[-2],x,'true next here',y,'assigned',z)
            y=z
        x=y

if __name__=='__main__':
    for arg in sys.argv[1:]:replay(arg)
