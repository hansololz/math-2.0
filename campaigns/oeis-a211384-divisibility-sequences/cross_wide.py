"""Crossed divisors at the new endpoints. Requires retained local terms.

--pilot checks the largest matched prefix. Without it require the full
268.5M independent run, its archive and the separate shifted recomputation.
Use check_obstruction.py for the two large primality certificates.
"""
from functools import lru_cache
from hashlib import sha256
from math import gcd,lcm
import json
from struct import unpack_from
from sys import argv

from check_obstruction import CACHE,small_prime
from check_records import records
from wide_records import WORK,B,HI


def divisors(factors):
    ds=[1]
    for p,k in factors:
        small_prime(p)
        ds=[d*p**j for d in ds for j in range(k+1)]
    assert len(ds)==len(set(ds))
    return sorted(ds)


def main(pilot):
    if not __debug__:
        raise ValueError('Assertions required')
    archive=records('verification')
    ext=[json.loads(line) for line in (WORK/'extended.jsonl').read_text().splitlines()]
    replay=[json.loads(line) for line in (WORK/'independent.jsonl').read_text().splitlines()]
    shifted=[json.loads(line) for line in (WORK/'shifted.jsonl').read_text().splitlines()]
    top=(1000+len(replay))*B
    assert 200_000_000<=top<=HI
    if not pilot:
        assert top==len(shifted)*B==HI
        archive+=records('wide')+records('wide-extra')
    print('Matched endpoint',top)

    @lru_cache(3)
    def block(i):
        assert i<500
        data=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest()==archive[i]['sha256']
        return data

    @lru_cache(None)
    def term(n):
        i,j=divmod(n-1,B)
        if i<500:
            buf=block(i)
            l,r=unpack_from('<II',buf,j*4)
            return int.from_bytes(buf[l:r],'little')
        assert 1000<=i and n<=top
        assert ext[i-500]['sha256']==replay[i-1000]['sha256']
        h=json.loads((WORK/f'sparse-{i}.json').read_text())[str(n)]
        if not pilot:
            assert archive[i]['sha256']==shifted[i]['sha256']==ext[i-500]['sha256']
            assert shifted[i]['special'][str(n)]==h
        return int(h,16)

    a,b=term(29**5),term(67*29**4)
    assert 29**5<HI<29**6 and 67*29**4<HI<67*29**5
    assert gcd(lcm(a,b),term(67*29-1))==1
    print('67 times 29^k, representative k=1, no common term factor at d=1942')
    assert gcd(term(59**4),term(58))==1 and 59**4<=HI<59**5
    print('59^13 check',term(59**4)%term(58),term(58))
    for left,right in [([(41,1),(53,3),(71,1)],[(2,1),(103,1),(2103791,1)]),
                       ([(43,1),(47,2),(67,1),(71,1)],[(2,1),(225926579,1)])]:
        A,C=divisors(left),divisors(right)
        n=A.pop()
        assert C.pop()==n-1 and n-1>HI
        if max(C)>top:
            continue
        assert max(A)<=top
        g=gcd(lcm(*(term(d) for d in A)),lcm(*(term(d) for d in C)))
        assert g==2 and term(71)%2==0
        e=4207582 if n==433380947 else 225926579
        assert e in C and term(e)%2==0
        print('n',n,'proper maxima',max(A),max(C),'aggregate gcd',g)
        for d in A:
            for e in C:
                z=gcd(term(d),term(e))
                if z>1:
                    print('witness',d,e,z)
                    break
            else:
                continue
            break
    if 2**28<=top:
        assert 2**28<=HI<2**29 and 223*616318177==2**37-1
        small_prime(616318177)
        x,y=term(2**28),term(223)
        assert (x.bit_length(),x%y,y,gcd(x,y))==(14426,550733,2510821,1)
        print('2^37 test',x.bit_length(),x%y,y,gcd(x,y))


if __name__=='__main__':
    main(argv[1:]==['--pilot'])
