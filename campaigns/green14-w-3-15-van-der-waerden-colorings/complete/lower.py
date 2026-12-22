"""Check the 217-cell example in Connect218.lean, using one-based sets only.
This audit is independent of the tree-search masks and is not used by Lean.
"""
from pathlib import Path
from itertools import combinations
import re

def red_example():
    s=(Path(__file__).resolve().parent/'Connect218.lean').read_text('utf8')
    words=re.findall(r'if \((0x[a-f0-9]+) : ℕ\)\.testBit',s)
    assert len(words)==1
    n=int(words[0],16)
    assert 0<n<2**217
    return {x for x in range(1,218)if n>>(x-1)&1}

def rows(n,length):
    return [tuple(a+t*d for t in range(length))
            for d in range(1,1+(n-1)//(length-1))
            for a in range(1,n-(length-1)*d+1)]

def check(red):
    points=set(range(1,218))
    assert red<=points
    blue=points-red
    triples=rows(217,3)
    long=rows(217,15)
    assert len(triples)==11664 and len(long)==1575
    for color,progressions in ((red,triples),(blue,long)):
        assert all(set(progression)-color for progression in progressions)
        # Every recoloring of just one point forces a forbidden progression.
        locked=set()
        for line in progressions:
            missing=set(line)-color
            if len(missing)==1:locked.update(missing)
        assert locked==points-color
    # Independent checks from endpoints and from consecutive runs.
    assert not any((a+b)%2==0 and (a+b)//2 in red for a,b in combinations(red,2))
    for d in range(1,16):
        for a in range(1,d+1):
            run=0
            for j in range(a,218,d):
                run=(run+1 if j in blue else 0)
                assert run<15
    print('217 valid. Red',len(red),'blue',len(blue),'triples',len(triples),'long',len(long))
    print('Red positions',sorted(red))
    for n,color in [(3,red),(15,blue)]:
        extend=[line for line in rows(218,n) if line[-1]==218 and set(line[:-1])<=color]
        assert extend
        print('Extension by',218,'gives',extend)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Checks require assertions.')
    r=red_example()
    check(r)
    reverse={218-x for x in r}
    assert reverse!=r
    check(reverse)
