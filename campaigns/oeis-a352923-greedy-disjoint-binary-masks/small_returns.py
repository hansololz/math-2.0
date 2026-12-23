"""Compute last bad width for fixed row q and residue weight r.
colex.floor and Binary.arbitrary_neighbours control the unbounded tail.
"""
from colex import floor
from sparse_audit import read
from itertools import combinations
from math import comb
from check import fast
import sys

def main(stop):
    D=read('sparse-m29.txt',stop)
    assert D==read('sparse-b29.txt',stop)
    small=fast((1<<14)-1)
    f=dict(zip(small,small[1:]))
    for r in range(4):
        for q in range(13>>r):
            B=(q+1)<<r
            maximum=(20*(B-1))//7
            kmax=max([1]+[k for k in range(2,maximum+1) if floor(k,1)<B])
            assert kmax<=29
            last=0;witness=None;count=0;high=0
            for n in range(max(r,1),kmax+r+1):
                N=1<<n
                xs=[q*N+sum(1<<j for j in J) for J in combinations(range(n),r)]
                assert len(xs)==comb(n,r)
                for x in xs:
                    i,a,b=D[x]
                    assert b==f.get(x,b)
                    high=max(high,i)
                    if b>=N:
                        count+=1
                        last=n;witness=x,b
            print('r',r,'q',q,'B',B,'test through',kmax+r,'latest index',high,
                  'bad',count,'last',last,'witness',witness)
            assert last<B+r
if __name__=='__main__':main(int(sys.argv[1]))
