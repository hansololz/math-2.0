"""Eliminate the recurrent 20-component cycles outside residue (4,0) mod 5.
Cycles supplied by cap_direct. Check every word against the return rules, then
test how many whole laps can survive at a new prime.
"""
from pathlib import Path
from cap_language import words
from math import gcd

def advance(x,y,word,p):
    for c in word:
        for g in words(20)[int(c)]:
            if gcd(x,y,p)>1:return None
            x,y=y,((x+y)*pow(g,-1,p)+g)%p
    if gcd(x,y,p)>1:return None
    return x,y

def audit():
    taken=set()
    cost=0
    for line in Path("cap_direct.txt").read_text(encoding="utf16").splitlines():
        if not line.startswith("cycle "):continue
        _,start,w=line.split()
        xy=divmod(int(start),715)
        orig=xy
        for c in w:
            assert xy not in taken
            taken.add(xy)
            assert (tuple(t%5 for t in xy)==(4,0)) == ('0' not in w)
            xy=advance(*xy,c,715)
        assert xy==orig
        if '0' not in w:continue
        for p in (17,19):
            S={(x,y) for x in range(p) for y in range(p)}
            laps=0
            while S:
                T={z for x,y in S if (z:=advance(x,y,w,p)) is not None}
                if S==T:break
                S=T
                laps+=1
            if not S:
                print(start,len(w),p,laps)
                cost+=(laps+2)*len(w)
                break
        else:raise ValueError(w)
    assert len(taken)==474
    # In residue 20 (5*4+0), 1 stays, 0 permits at most two more returns.
    assert advance(4,0,'1',5)==(4,0)
    assert advance(4,0,'0',5)==(1,1)
    assert advance(1,1,'0',5)==(1,0)
    assert advance(1,1,'1',5) is None
    assert all(advance(1,0,w,5) is None for w in ('0','1'))
    print('covered',len(taken),'cost',cost)
if __name__=='__main__':
    assert __debug__
    audit()
