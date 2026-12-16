"""Recheck the two rounded upper density bounds from the per-class output.

Use --export after independently reproducing the two local computations
to create the archive, --compare to compare and no arguments to total it.
"""
import csv
import json
from collections import Counter
from fractions import Fraction
from math import gcd
from pathlib import Path
from sys import argv

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1]/'.local'/'a211384-run'
PREFIX = 'hybrid-500-50000-997-500-main'
TARGET = HERE/'density.csv'
if '--valuations' in argv:
    argv.remove('--valuations')
    PREFIX = 'hybrid-1000-100000-997-2500-valuations'
    TARGET = HERE/'density-100m.csv'
elif '--overlap' in argv:
    argv.remove('--overlap')
    PREFIX = 'hybrid-2000-100000-997-2500-overlap'
    TARGET = HERE/'density-200m.csv'
M = 1_058_400
U = 10**24
Q = 2**84
HEADER = ['even','odd','weight','upper_10pow24','excluded_2pow84']


def local_rows():
    def values(suffix):
        rows = {}
        for line in (SOURCE/(PREFIX+suffix+'.jsonl')).read_text().splitlines():
            e,o,w,v = json.loads(line)
            assert (e,o,w) not in rows
            rows[e,o,w] = v
        return rows
    a,b = values(''),values('-lower')
    assert a.keys() == b.keys()
    return [(*key,a[key],b[key]) for key in sorted(a)]


def bounds(rows):
    def pair(i):
        j,k = (i,i-1) if i%2==0 else (i-1,i)
        return gcd(j,M),gcd(k,M)
    observed = Counter(pair(i) for i in range(1,M+1))
    assert len(rows) == len(observed) == 875
    assert sum(w for e,o,w,x,z in rows) == M
    first = second = discrepancy = 0
    for e,o,w,x,z in rows:
        assert w==observed.pop((e,o)) and 0<=x<=U and 0<=z<=Q
        first += w*Fraction(x,U)
        second += w*Fraction(Q-z,Q)
        discrepancy = max(discrepancy,abs(x-(U-U*z//Q)))
    assert first*4 < M and second*4 < M
    print('ceilings x 10^24',-(-first*U//M),-(-second*U//M),
          'maximum discrepancy at same scale',discrepancy)
    print('exact second upper bound',second/M)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('assertions must be enabled')
    if argv[1:]==['--export']:
        rows = local_rows()
        bounds(rows)
        with TARGET.open('x',newline='',encoding='ascii') as f:
            writer = csv.writer(f,lineterminator='\n')
            writer.writerow(HEADER)
            writer.writerows(rows)
    else:
        with TARGET.open(encoding='ascii') as f:
            reader = csv.reader(f)
            assert next(reader)==HEADER
            rows = [tuple(map(int,r)) for r in reader]
        if argv[1:]==['--compare']:
            assert rows==local_rows()
        else:
            assert len(argv)==1
        bounds(rows)
