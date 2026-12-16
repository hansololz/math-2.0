"""Find progressions of forbidden exponents at bases 2 and 59.

For d <= 10^8 coprime to the base compute the multiplicative order by
prime factorization and CRT. Keep at most one witness for each order
through 100000. Only sufficient obstructions are asserted.
"""
from array import array
from csv import writer
from datetime import datetime,timezone
from math import lcm
from pathlib import Path
from sys import argv
from time import monotonic,process_time

from masks import masks,CACHE
from scan import smallest_factors

HERE = Path(__file__).resolve().parent


def prime_order(a,q,small):
    v = f = q-1
    while f>1:
        p = small[f] or f
        while f%p==0:
            f //= p
        while v%p==0 and pow(a,v//p,q)==1:
            v //= p
    return v


def search(base,j,flags,small,until,limit):
    start,cpu = monotonic(),process_time()
    N = len(flags)-1
    assert base**j<=N and base in (2,59)
    tag = flags[base**j]
    orders = array('I',[0])*(N+1)
    orders[1]=1
    hits = {}
    for d in range(2,N+1):
        if not d%1000000:
            if datetime.now(timezone.utc)>=until or (CACHE/'hold-order').exists():
                raise TimeoutError('stop at next million')
            if not d%10000000:
                print(base,d,len(hits),'elapsed',round(monotonic()-start,2),flush=True)
        if not d%base:
            continue
        p = small[d]
        if not p:
            t = prime_order(base,d,small)
        else:
            m = d//p
            if m%p:
                t = lcm(orders[m],orders[p])
            else:
                while m%p==0:
                    m //= p
                if m>1:
                    t = lcm(orders[m],orders[d//m])
                else:
                    t = orders[d//p]
                    if pow(base,t,d)!=1:
                        t *= p
        orders[d] = t
        if t<=limit and flags[d]&tag and t not in hits:
            hits[t] = d
    # Primitive in this particular set of orders. Other terms or primes
    # may exclude exponent classes for which no row is given.
    multiples = bytearray(limit+1)
    rows = []
    for t in sorted(hits):
        if not multiples[t]:
            d = hits[t]
            assert pow(base,t,d)==1
            rows.append((base,j,t,d))
            multiples[t::t] = bytes([1])*(limit//t)
    print('base',base,'primitive',len(rows),'initial',rows[:10],
          'wall',round(monotonic()-start,2),'CPU',round(process_time()-cpu,2),flush=True)
    return rows


if __name__=='__main__':
    if not __debug__:
        raise ValueError('assertions required')
    blocks = int(argv[1])
    until = datetime.fromisoformat(argv[2])
    assert 1<=blocks<=1000
    f = masks(blocks)
    s = smallest_factors(len(f)-1)
    rows = []
    for p in (2,59):
        j = 1
        while p**(j+1)<len(f):
            j += 1
        rows.extend(search(p,j,f,s,until,100000))
    if blocks==1000:
        with (HERE/'orders.csv').open('x',encoding='ascii',newline='') as out:
            w = writer(out,lineterminator='\n')
            w.writerow(('p','j','t','d'))
            w.writerows(rows)
