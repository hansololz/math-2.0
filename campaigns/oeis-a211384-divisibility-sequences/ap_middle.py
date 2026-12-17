"""Certify enough primes for row C in the finite gap.

For each interval, sieve the progression by primes and separately mark
the multiples of every nontrivial candidate divisor up to sqrt(top).
No inputs other than the parameters. Results must agree bit for bit.
"""
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, isqrt
from sys import argv
from time import monotonic

from memory_guard import GIB, check_memory

Q,B = 8640,3713
FIRST,LAST = 10**12,4*10**14
N=200000


def base_primes(limit):
    flags=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if flags[p]:
            flags[p*p::p]=bytes(1+(limit-p*p)//p)
    return [p for p in range(7,limit+1) if flags[p]]


def mark(first,limit,primes):
    flags=bytearray([1])*N
    for p in primes:
        if p>limit:
            break
        j=(-first*pow(Q,-1,p))%p
        if j<N:
            flags[j::p]=bytes(1+(N-1-j)//p)
    return flags


def direct(first,limit):
    # Write a candidate divisible by d as d*z. Then z mod Q is
    # determined by d mod Q. Pick the first such multiple >= first.
    taken=bytearray(N)
    for a in range(1,Q):
        if gcd(a,Q)!=1:
            continue
        z=B*pow(a,-1,Q)%Q
        for d in range(Q+1 if a==1 else a,limit+1,Q):
            index=((d*z-first)//Q)%d
            if index<N:
                taken[index::d]=b'\x01'*((N-index+d-1)//d)
    return taken.translate(bytes([1,0]+[0]*254))


def main(until):
    start=monotonic()
    assert gcd(B,Q)==1 and (2*B-2)%128==(2*B-1)%135==0
    check_memory(GIB)
    limit=isqrt(1131*LAST//1000)
    primes=base_primes(limit)
    low=FIRST
    n=0
    digest=sha256()
    least=(N,0)
    while low<=LAST:
        check_memory(GIB)
        if until and datetime.now(timezone.utc)>=until:
            raise TimeoutError
        high=min(LAST,11*low//10)
        first=high+1+(B-high-1)%Q
        top=first+(N-1)*Q
        assert high<first<=top and first%Q==B and 1000*top<=1131*low
        h=isqrt(top)
        assert h<=limit<first
        flags=mark(first,h,primes)
        assert flags==direct(first,h)
        count=flags.count(1)
        assert count>=10081
        least=min(least,(count,low))
        digest.update(first.to_bytes(8,'little'))
        digest.update(flags)
        n+=1
        low=high+1
        if n%10==0:
            print('Intervals',n,'through',high,'seconds',round(monotonic()-start,2),flush=True)
    print(n,'intervals, minimum and location',least,'digest',digest.hexdigest(),
          'seconds',round(monotonic()-start,2),flush=True)


if __name__=='__main__':
    assert __debug__ and len(argv)<=2
    main(datetime.fromisoformat(argv[1]) if len(argv)==2 else None)
