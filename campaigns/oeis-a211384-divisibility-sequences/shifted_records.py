"""Check the shifted power pilot, all reported hits, and the literal H3 audit.

The standalone mode recomputes the positive examples and all smaller
indices using all proper divisors. --match requires both local ledgers
at the final endpoint. --pilot compares their common finished prefix.
The local GMP test, rather than the hit list, is required for exclusions
at other indices without the H3 structural conditions.
"""
from collections import Counter
from json import loads
from math import gcd,isqrt
from sys import argv

from check_records import records
from wide_records import prefix,WORK,B,HI

POWERS={3:(2,2),6:(2,3),13:(5,2),19:(11,2),33:(19,2),
        57:(53,2),65:(71,2),97:(161,2),106:(209,2),115:(241,2)}


def initial():
    a=prefix(max(POWERS))
    found={}
    for n in range(2,len(a)):
        x=a[n-1]+1
        for b in range(2,isqrt(x)+1):
            y=b*b
            k=2
            while y<x:
                y*=b
                k+=1
            if y==x:
                found[n]=(b,k)
                break
    assert found==POWERS
    for n,(b,k) in found.items():
        assert a[n-1]+1==b**k
        if n in (57,65,115):
            d=next(i for i in range(2,n) if n%i==0)
            e=n//d
            assert gcd(a[d],a[e])==1 and min(a[d],a[e])>1
    assert 161==7*23 and 209==11*19
    for n,(p,k) in POWERS.items():
        if n not in (97,106):
            assert all(p%d for d in range(2,isqrt(p)+1))
    print('Exact shifted hits through',max(found),found)


def match(pilot):
    first=[loads(s) for s in (WORK/'shifted.jsonl').read_text().splitlines()]
    second=[loads(s) for s in (WORK/'independent.jsonl').read_text().splitlines()]
    old=records('verification')
    total=Counter()
    allpowers={}
    if not pilot:
        assert len(first)==HI//B and len(second)==HI//B-1000
    common=min(len(first),len(second)+1000)
    assert 1<=common<=HI//B
    for i,row in enumerate(first[:common]):
        end=(i+1)*B
        ref=old[i] if i<1000 else second[i-1000]
        assert row['end']==int(ref['end'])==end and row['sha256']==ref['sha256']
        vals={int(n):int(x,16) for n,x in row.get('shifted',{}).items()}
        assert row['powers']==sorted(vals)
        assert all(i*B+2<=n<=min(end+1,HI) for n in vals)
        allpowers.update(vals)
        if i<1000:
            continue
        assert row['basic']==ref['basic'] and row['tested']==ref['tested'] and not row['hits']
        total.update(basic=row['basic'],before_power=len(row['tested']))
        for n,x in row.get('special',{}).items():
            sparse=loads((WORK/f'sparse-{i}.json').read_text())
            assert x==sparse[n]
    assert allpowers=={n:p**k for n,(p,k) in POWERS.items()}
    print('Compared through',common*B,'including extra H3 checks',dict(total))


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--match'],['--pilot']):
        raise ValueError('Use Python with assertions and --match, --pilot or no argument')
    initial()
    if len(argv)>1:
        match(argv[1]=='--pilot')
