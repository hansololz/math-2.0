"""Generate a sufficient list for the odd 101-smooth upper bound."""
from itertools import combinations
from math import isqrt
from sys import argv

from check_records import HERE
from masks import masks, SMALL

M = 360
D = (59, 5959, 601859, 1030301, 20743279)
FILE = HERE/'pairs101.csv'


def prime(p):
    return p > 1 and all(p%i for i in range(2,isqrt(p)+1))


def generate():
    f = masks(500)
    limit = len(f)-1
    ps = [p for p in range(3,102) if prime(p)]
    rows = set()

    def powers(p):
        x = p
        while x <= limit:
            yield x
            x *= p

    def add(ds):
        d = min((d for d in ds if d<=limit and f[d]&2),default=0)
        if d:
            rows.add((d,2,3,0,0,0,0))
        return d

    free = [p for p in ps if not add(powers(p))]
    for p,r in combinations(free,2):
        if (p,r)!=(59,101):
            assert add(x*y for x in powers(p) for y in powers(r))
    for p in ps:
        if p not in (59,101):
            assert add(p*59**i*101**j for i in range(5) for j in range(5))

    def insert(e,h,q,x,y):
        for d in D:
            w = f[d]&f[e]
            if w:
                z = SMALL[(w&-w).bit_length()-1]
                rows.add((d,e,z,h,q,x,y))
                return True
        return False

    for e in (3,4,11,58,62,82,86,211,362,562):
        assert insert(e,2520,1,0,0)
    for q in range(11,5001,2):
        if not prime(q):
            continue
        for h in range(2,M+1,2):
            if M%h:
                continue
            ell = h*q+1
            if ell in (59,101) or not prime(ell):
                continue
            u,v = pow(59,h,ell),pow(101,h,ell)
            if u == v == 1:
                continue
            if u == 1:
                x,y = 1,0
            else:
                x,y,w = 0,1,v
                while w != 1:
                    w = w*u%ell
                    x += 1
                    assert x < q
            if not insert(ell,h,q,x,y):
                insert(2*ell,h,q,x,y)
    print('Rows',len(rows),'support',sum(r[4]==0 for r in rows))
    return 'd,e,z,h,q,x,y\n'+''.join(','.join(map(str,row))+'\n' for row in sorted(rows))


if __name__ == '__main__':
    if not __debug__ or argv[1:] not in ([],['--write']):
        raise ValueError('Use assertions, optionally --write')
    result = generate()
    if '--write' in argv and not FILE.exists():
        with FILE.open('x',encoding='ascii',newline='') as f:
            f.write(result)
    assert FILE.read_text() == result
