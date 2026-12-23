"""Extend the unbounded-position test using the width-30 continuation.
Run after numeric30.txt has stopped. A truncated trace can certify only
sets of candidates with no missing members.
"""
from pathlib import Path
from itertools import combinations
from audit import lines,profiles
from sparse_audit import read,test
from sparse_inverse import candidates
from colex import capacity
import sys

def lower(k,start):
    for t in range(1,k+1):
        v=start
        for d in range(k-t+1,k):
            v=min(1<<(d+1),2*v+capacity(d,v))
        if 2*v>=1<<k:return t

def main(name):
    t,*_=profiles('b')
    first={int(k):(int(i),int(x)) for a,k,i,x in
           (s.split() for s in lines('bracket30b.txt') if s.startswith('first '))}
    cutoff=t[30]['s']
    assert first[30]==(cutoff,(1<<30)-1)
    D=read(name,29)
    assert D==read('sparse-m29.txt',29)==read('sparse-b29.txt',29)
    with Path(__file__).with_name(name).open(encoding='utf-8-sig') as f:
        last=-1
        for s in f:
            if s.startswith('width '):continue
            i,x,y,z=map(int,s.split())
            assert last<i<=cutoff and y.bit_count()<=4 and (x|z)&y==0
            last=i
            if i<=t[29]['s']:continue
            assert y not in D
            D[y]=(i,x,z)
    print('sparse records',len(D),'latest index',last,'first weight 30 at',cutoff)
    for k,b in [(29,31),(30,30),(30,31),(31,14),(31,15),(31,16)]:
        C=candidates(k,b)
        missing=C-D.keys()
        latest=max(D[y][0] for y in C&D.keys())
        print('k',k,'B',b,'candidates',len(C),'missing',len(missing),'first',sorted(missing)[:3],'latest',latest)
        for side in ('succ','pred'):
            total,m,_,mark,bad=test(D,k,side,b)
            assert (total,m,mark)==(len(C),len(missing),latest)
            if k>=30:assert not bad
            print('  ',side,'incomplete' if missing else 'complete','below',len(bad),bad[:2])
    for k in range(32,40):
        print('projected colex',k,lower(k,1),lower(k,2))
        assert min(lower(k,1),lower(k,2))>=14
    assert 4459*40>13*12500
    C=candidates(30,14)|candidates(31,14)
    if C-D.keys():
        print('incomplete for B=14')
        return
    print('both ordinals >=14 at k>=30, using the integer bounds for k>=32')
    for r,q in ((0,13),(1,6)):
        count=0;witness=None
        for n in range(1,32+r):
            for J in combinations(range(n),r):
                x=(q<<n)+sum(1<<i for i in J)
                assert x in D
                if D[x][2]>=1<<n:
                    count+=1
                    witness=(n,x,D[x][2])
        print('r',r,'q',q,'exception count',count,'last witness',witness)
if __name__=='__main__':main(sys.argv[1])
