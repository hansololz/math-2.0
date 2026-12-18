"""Recount all disjoint complete ranges outside the continuous prefix.
Input: paired summaries. This verifies the coverage and composite counts,
not the recurrence, for which a full replay is required.
"""
import json
from math import isqrt
from pathlib import Path

HERE=Path(__file__).resolve().parent
B=100000


def main():
    ranges=[]
    blocks={}
    for stem in ('bridge-records','mixed59-records','fifth-records',
                 'pair101-records','singleton-1','singleton-2','outer-records'):
        doc=json.loads((HERE/(stem+'.json')).read_text())
        rows=doc['blocks']
        start=(doc['meeting']+B-2)//B
        end=rows[-1][0]+1
        assert start<end
        assert [r[0] for r in rows if r[0]>=start]==list(range(start,end))
        for r in rows:
            i=r[0]
            if i<start:
                continue
            assert i not in blocks and i>=14582
            assert r[3:5]==r[5:7] and int(r[9],16)>1
            assert i*B<r[8]<=(i+1)*B
            blocks[i]=r
        ranges.append((start,end))
    merged=[]
    for l,h in sorted(ranges):
        if merged and merged[-1][1]==l:
            l=merged.pop()[0]
        merged.append((l,h))
    assert len(merged)==6 and len(blocks)==1392
    root=isqrt(merged[-1][1]*B)
    primes=[p for p in range(2,root+1) if all(p%d for d in range(2,isqrt(p)+1))]
    total=0
    for start,end in merged:
        low=start*B+1
        high=end*B
        marked=bytearray(high-low+1)
        for p in primes:
            if p*p>high:
                break
            j=max(p*p-low,-low%p)
            if j<len(marked):
                marked[j::p]=bytes([1])*(1+(len(marked)-1-j)//p)
        for i in range(start,end):
            ix=(i-start)*B
            assert marked.count(0,ix,ix+B)==blocks[i][1]
            assert marked[blocks[i][8]-low]
        composites=marked.count(1)
        total+=composites
        print(low,high,composites)
    print('Steps',len(blocks)*B,'composites',total)
    assert total==132755882


if __name__=='__main__':
    assert __debug__
    main()
