"""Exact small-weight ranges for a high successor, plus the colex tail.
Invoke with the width of both sparse scans as the first argument.
"""
from sparse_audit import read
from colex import floor
from math import comb
from itertools import combinations
import sys

def main(n):
    D=read('sparse-m29.txt',n)
    assert D==read('sparse-b29.txt',n)
    for t in range(1,5):
        maximum=(20*((1<<t)-1)-1)//7
        k=max([1]+[j for j in range(2,maximum+1) if floor(j,1)<1<<t])
        print('weight',t,'35% through',maximum+t,'colex through',k+t)
        assert k+t==[0,2,5,18,41][t] or t in (1,2)
        for L in range(t,n+1):
            N=1<<L
            words=[sum(1<<i for i in w) for w in combinations(range(L),t)]
            assert len(words)==comb(L,t) and all(y in D for y in words)
            hits=[(y,D[y][2]) for y in words if D[y][2]>=N]
            if hits:
                print('width',L,'crossings',len(hits),'first',hits[0])
                assert L<=k+t
        if k+t>n:print('untested',n+1,'through',k+t)
if __name__=='__main__':main(int(sys.argv[1]))
