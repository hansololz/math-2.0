"""Show why the present small crossed divisors miss two surviving powers."""
from csv import DictReader
from hashlib import sha256
from math import gcd, isqrt, prod
from pathlib import Path
from struct import unpack_from
from sys import argv
import json

HERE = Path(__file__).resolve().parent
CACHE = HERE.parents[1]/'.local'/'a211384-run'/'table'


def small_prime(p):
    assert p >= 2 and all(p % d for d in range(2, isqrt(p)+1))


def main():
    if not __debug__:
        raise ValueError('assertions required')
    # Full multiplicative order modulo every prime divisor of Q forces
    # that divisor to be at least Q.
    Q = 1809873235795386729241
    factors = [2,2,2,3,3,5,7,13,59,163,1741,3541,931837]
    assert prod(factors) == Q-1 and pow(23,Q-1,Q) == 1
    for p in set(factors):
        small_prime(p)
        assert gcd(pow(23,(Q-1)//p,Q)-1,Q) == 1
    for p in (223,616318177,2147483647):
        small_prime(p)
    assert 59**13-1 == 58*Q
    assert 2**37-1 == 223*616318177
    assert 2**31-1 == 2147483647
    for p,j,k,d,y,res in [(59,4,13,58,3756,2063),(2,26,37,223,2510821,2175263)]:
        assert p**j <= 10**8 < p**(j+1)
        assert gcd(res,y) == 1
        for file in ('orders.csv','families.csv'):
            with (HERE/file).open() as f:
                orders = [int(r['t']) for r in DictReader(f) if int(r['p']) == p]
            assert all(k % t for t in orders)
            if file == 'orders.csv':
                assert all(any(u % t == 0 for t in orders)
                           for u in range(j+1,k) if (p,u) != (2,31))
        if argv[1:] == ['--table']:
            with (HERE/'verification.csv').open() as f:
                rows = list(DictReader(f))

            def term(n):
                i,z = divmod(n-1,100000)
                if i >= 500:
                    sparse = json.loads((CACHE/f'h3-{i:05d}.json').read_text())
                    return int(sparse[str(n)],16)
                data = (CACHE/f'{i:05d}.bin').read_bytes()
                assert sha256(data).hexdigest() == rows[i]['sha256']
                a,b = unpack_from('<II',data,4*z)
                return int.from_bytes(data[a:b],'little')

            assert term(d) == y and term(p**j) % y == res
        else:
            assert len(argv) == 1
        print('No crossed pair up to 100 million for',p,k,'using',
              'rechecked' if len(argv)>1 else 'recorded','remainders')


if __name__ == '__main__':
    main()
