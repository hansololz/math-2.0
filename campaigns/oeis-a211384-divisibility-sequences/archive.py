"""Check two completed A211384 passes and export the compact comparison.

An index of the results, not a certificate by itself. To repeat the numerical
test, regenerate the rows with scan.py via check.py and run confirm.py first.
With no arguments compare the archive with the full pair of local manifests.
The explicit --export option creates a new CSV and refuses to overwrite it.
"""
import csv
import json
import sys
from pathlib import Path
from math import isqrt
from hashlib import sha256
from io import StringIO

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1]/'.local'/'a211384-run'/'table'
B = 100_000
FIELDS = ('end','bits','primes','squares_tested','jumps','prime_powers',
          'square_hits','bytes','sha256')


def lines(name):
    with (CACHE/(name+'.jsonl')).open(encoding='ascii') as f:
        return [json.loads(line) for line in f]


def compare(n):
    assert __debug__ and 1 <= n <= 1000
    first, second = lines('blocks'), lines('checked')
    assert min(len(first), len(second)) >= n
    if n == 1000:
        assert len(first) == len(second) == n
    totals = [0,0]
    stream = StringIO()
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(FIELDS)
    for i, (a,b) in enumerate(zip(first[:n],second[:n])):
        assert set(a) == set(FIELDS) | ({'last'} if i>=500 else set())
        assert set(b) == set(a) - {'bits','bytes'}
        assert all(a[k] == v for k,v in b.items())
        assert a['end'] == B*(i+1)
        assert len(a['sha256']) == 64 and len(bytes.fromhex(a['sha256'])) == 32
        if i >= 500:
            assert int(a['last'],16).bit_length() == a['bits']
        assert a['jumps'] == ([10,25] if not i else [])
        assert a['prime_powers'] == ([[3,2,2],[13,5,2],[19,11,2]] if not i else [])
        assert a['square_hits'] == []
        roots = range(isqrt(i*B)+1,isqrt((i+1)*B)+1)
        assert a['squares_tested'] == sum(
            t > 1 and all(t%p for p in range(2,isqrt(t)+1)) for t in roots)
        totals[0] += a['primes']
        totals[1] += a['squares_tested']
        writer.writerow([json.dumps(a[k],separators=(',',':')) if type(a[k]) is list
                         else a[k] for k in FIELDS])
    if n == 1000:
        assert totals == [5761455,1229] and a['bits'] == 9217
    result = stream.getvalue()
    print('through', n*B, 'primes and prime squares', totals, 'bits', a['bits'],
          'CSV sha256 (LF)', sha256(result.encode('ascii')).hexdigest())
    return result


if __name__ == '__main__':
    if not __debug__:
        raise ValueError('run without optimization')
    target = HERE/'verification.csv'
    if sys.argv[1:2] == ['--pilot']:
        compare(int(sys.argv[2]))
    elif sys.argv[1:] == ['--export']:
        data = compare(1000)
        with target.open('x',encoding='ascii',newline='') as file:
            file.write(data)
    elif len(sys.argv) == 1:
        assert compare(1000) == target.read_text(encoding='ascii')
    else:
        raise ValueError('Use --pilot N, --export, or no arguments')
