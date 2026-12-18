"""Sharper growth constant, using the checked block endpoint lengths.
Run after upper_growth.py and archive_summary.py (at least 15000 blocks).
"""
from math import prod

from upper_growth import F,LO,PRIMES,power
from stream_records import records,B


def check():
    limit=15000
    archive=[]
    for stem in ['verification','wide','wide-extra','stream','twin','continuation']:
        archive.extend(records(stem))
    rows=archive[:limit]
    assert [int(r['end']) for r in rows]==list(range(B,(limit+1)*B,B))
    bits=[1]+[int(r['bits']) for r in rows]
    assert B==100000 and bits==sorted(bits) and bits[-1]==32730
    # For x in [iB,(i+1)B], F(x) is at most bits[i+1] log 2
    # and F(x/2) is at least (bits[i//2]-1) log 2.
    assert 1+F(7,10)+F(7,10)**2/2+F(7,10)**3/6>2
    for i in range(limit):
        left=(i*B)**153
        a=max(0,7*(bits[i+1]-bits[i//2]+1)-6000)
        b=max(0,7*bits[i+1]-25000)
        assert left>=(a*200000)**125
        assert left*7**125>=(b*800000)**125
    assert prod(PRIMES[:12])>10**12
    r=F(3,7)
    assert F(7,4)*(1-sum(power(p,F(49,40))[0] for p in [3,5,7]))<F(891,1000)
    costs=[(1,71),(1+r,66),(1+r+r**2,53),(F(7,4),43)]
    for j,(mult,top) in enumerate(costs):
        v=mult*sum(power(p,LO)[1] for p in PRIMES[j+1:j+11])
        assert v<F(top,100)
        print('Least prime',PRIMES[j],'upper per million',(v*10**6).__ceil__())
    assert (limit*B)**153>(85000*2000000)**125
    assert 2**40>10**12+1
    assert (10**12)**153>(200000000*2000000)**125
    assert (10**12)**459>(50000*2000000)**500
    print('Checked',len(rows),'blocks and all induction thresholds')


if __name__=='__main__':
    assert __debug__
    check()
