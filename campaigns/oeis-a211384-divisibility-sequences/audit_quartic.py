"""Alternative enumeration for the 997-smooth coefficient.

Run after check_high_powers.py --table and check_quartic.py --table.
Uses only the retained first million terms apart from those premises.
"""
from collections import deque
from fractions import Fraction
from hashlib import sha256
from math import gcd, isqrt, lcm, prod
from struct import unpack_from

from check_records import records, HERE, B
from masks import CACHE
from memory_guard import check_memory, GIB


def supersets(a, primes):
    caps = {p:1 for p in primes}
    edges = {p:[] for p in primes}
    for d in a:
        used = set()
        for p in primes:
            j = 0
            while d%p==0:
                j += 1
                d //= p
                used.add(p)
            caps[p] = max(caps[p],j)
        assert d==1
        edges[max(used)].append(used)
    states = [frozenset()]
    for p in primes:
        states.extend([s|{p} for s in states
                       if not any(e<=s|{p} for e in edges[p])])
    assert max(map(len,states))==4
    return caps,[s for s in states if len(s)==4]


def outside(s,caps,ds):
    high = prod(s)**20
    # A divisor can only appear when its last outside prime is added.
    groups = {}
    for d in ds:
        rest = d//gcd(high,d)
        if rest==1:
            return []
        q = max(p for p in caps if rest%p==0)
        groups.setdefault(q,set()).add(rest)
    opts = [1]
    for q,b in caps.items():
        if q in s or b==1:
            continue
        if q in groups.get(q,()):
            continue
        opts = [x*q**k for x in opts for k in range(b)
                if all(x*q**k%t for t in groups.get(q,()))]
    return opts


def getgroup(s):
    reached = {1}
    queue = deque([1])
    while queue:
        x = queue.popleft()
        for p in s:
            y = p*x%360360
            if y not in reached:
                reached.add(y)
                queue.append(y)
    return reached


def lower(p):
    # Different truncation, reducing into [1,2) by powers of two.
    def log_rat(x):
        t = (x-1)/(x+1)
        return sum(2*t**j/j for j in range(1,32,2))
    b = p.bit_length()-1
    return b*log_rat(Fraction(2))+log_rat(Fraction(p,2**b))


def verify():
    check_memory(GIB)
    ds = set(map(int,(HERE/'high-powers.txt').read_text().split()))
    more = set(map(int,(HERE/'quartic.txt').read_text().split()))
    ps = [q for q in range(3,998,2) if all(q%i for i in range(2,isqrt(q)+1))]
    caps,sets = supersets(ds,ps)
    archive = records('verification')
    raw = [(CACHE/f'{i:05d}.bin').read_bytes() for i in range(10)]
    for i,buf in enumerate(raw):
        assert sha256(buf).hexdigest()==archive[i]['sha256']

    def term(d):
        i,j = divmod(d-1,B)
        l,r = unpack_from('<II',raw[i],4*j)
        assert 4*(B+1)<=l<r<=len(raw[i])
        return int.from_bytes(raw[i][l:r],'little')

    total = Fraction()
    pairs = active = 0
    for s in sets:
        h = getgroup(s)
        den = 24*len(h)*prod(lower(p) for p in s)
        for m in outside(s,caps,ds|more):
            pairs += 1
            n = prod(s)**2*m
            divs = {1}
            for p in ps:
                while n%p==0:
                    n //= p
                    divs |= {p*d for d in divs if p*d<=1000000}
            assert n==1
            v = lcm(*(term(d) for d in divs))
            left = sum(gcd(term(gcd(360360,m*z-1)),v)==1 for z in h)
            active += left>0
            total += left/den
    count = -(-total.numerator*10**9//total.denominator)
    print('Four-prime sets, pairs, positive weights, upper per billion',
          len(sets),pairs,active,count)
    assert (len(sets),pairs,active,count)==(48,174,172,609738)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Use assertions')
    verify()
