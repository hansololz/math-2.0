"""Independent check of the exponent sieve and its finite cutoff limitation."""
from collections import Counter,defaultdict
from fractions import Fraction
from hashlib import sha256
from math import isqrt
from struct import unpack_from
from sys import argv
import json

from check_records import HERE,records,B
from check_mixed_orders import lower_log,ceiling
from masks import CACHE
from memory_guard import check_memory,GIB
from stream_records import WORK

CUT = 1223853460


def obstruction(detail,pilot):
    p = 31314844442729
    assert 59*101**6 == 2*p+1 and p > CUT and 59**4*101 == CUT+1
    assert all(p%d for d in range(2,isqrt(p)+1))
    ds = {59**i*101**j for i in range(6) for j in range(5)
          if 59**i*101**j <= CUT}
    assert 59**6 > CUT and 101**5 > CUT
    assert {d for d in ds if d>500*B} == {59*101**3,101**4,59**5}
    if pilot:
        from special_records import collect
        rep = collect(None)
    else:
        rep = json.loads((HERE/'special.json').read_text())
    assert int(rep['values'][str(59**5)],16)%3
    if detail:
        archive = records('verification')
        mid = (CACHE/'tail-checks.jsonl').read_bytes().splitlines()
        for d in sorted(ds-{59**5}):
            i,j = divmod(d-1,B)
            if i < 500:
                buf = (CACHE/f'{i:05d}.bin').read_bytes()
                assert sha256(buf).hexdigest()==archive[i]['sha256']
                x,y = unpack_from('<II',buf,4*j)
                assert 4*(B+1)<=x<y<=len(buf)
                assert int.from_bytes(buf[x:y],'little')%3
            else:
                buf = ((CACHE if i<1000 else WORK)/f'{i:05d}.flags').read_bytes()
                digest = sha256(buf).hexdigest()
                if i<1000:
                    assert json.loads(mid[i-500]) == [(i+1)*B,digest]
                else:
                    assert records('wide')[i-1000]['flags_sha256']==digest
                assert not (unpack_from('<H',buf,2*j)[0]&2)
    print('Cutoff',CUT,'divisors',len(ds),'full table checks',detail,flush=True)


def exact():
    rows = records('pairs101')
    tests = [int(r['e']) for r in rows if r['q']=='1']
    allowed = [(1<<2520)-1]*2520
    for e in tests:
        forbid = defaultdict(int)
        for j in range(2520):
            forbid[pow(101,-j,e)] |= 1<<j
        for i in range(2520):
            allowed[i] &= ~forbid[pow(59,i,e)]
    count = Counter()
    for i,m in enumerate(allowed):
        for j in range(360):
            n = sum((m>>v)&1 for v in range(j,2520,360))
            if n:
                count[i%360,j] += n
    assert sum(count.values()) == 931392
    groups = defaultdict(list)
    for row in rows:
        q = int(row['q'])
        if q>1:
            groups[q].append(int(row['h']))
    # Reconstruct each line by modular powers without using its recorded direction.
    coords = list(count)
    numerators = [count[a] for a in coords]
    denominator = 2520**2
    for q,hs in sorted(groups.items()):
        marks = defaultdict(set)
        for h in hs:
            ell = h*q+1
            if pow(59,h,ell)==1:
                assert pow(101,h,ell)!=1
                direction = q
            else:
                direction = next(u for u in range(q)
                                 if pow(59,u*h,ell)*pow(101,h,ell)%ell==1)
            left = [pow(59,a*q,ell) for a in range(360)]
            right = [pow(101,-b*q,ell) for b in range(360)]
            for pos,(a,b) in enumerate(coords):
                if left[a]==right[b]:
                    marks[pos].add(direction)
        denominator *= q*q
        for i in range(len(coords)):
            numerators[i] *= (q-1)*(q+1-len(marks[i])) if i in marks else q*q
    mass = Fraction(sum(numerators),denominator)
    c = mass/(2*lower_log(59)*lower_log(101))
    assert ceiling(mass.numerator*10**9,mass.denominator)==88734368
    assert ceiling(c.numerator*10**9,c.denominator)==2357659
    print('Exact combined mass checked, denominator bits',mass.denominator.bit_length())
    return coords,numerators,denominator


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--table']):
        raise ValueError('Use assertions, optionally --table or --pilot')
    check_memory(GIB)
    obstruction(len(argv)>1,'--pilot' in argv)
    exact()
