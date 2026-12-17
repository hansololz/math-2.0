"""Check the new lines of exclusion on the 59,101 exponent pair.
The old bound is conditional on exponent classes modulo 2520 and
primes through 5000. Each new prime is coprime to all of these.
"""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from struct import unpack_from
from sys import argv
import json

from check_pairs101 import prime,ceiling,lower_log
from memory_guard import GIB,check_memory
from stream_records import HERE,WORK,B,records
from wide import CACHE

N=59**3*101**2
H=60
DEST=HERE/'more101.csv'
S=10**24


def verify(path,table):
    x=int(json.loads((HERE/'pair101-records.json').read_text())['terms'][str(N)],16)
    sources=defaultdict(list)
    tests=defaultdict(set)
    with path.open(encoding='ascii') as f:
        for row in DictReader(f):
            q,h,e,z=(int(row[k]) for k in ('q','h','e','z'))
            ell=q*h+1
            assert q>5000 and H%h==0 and prime(q) and prime(ell)
            assert e in (ell,2*ell) and e<=500*B and z>1 and x%z==0
            assert ell not in tests[q]
            tests[q].add(ell)
            sources[(e-1)//B].append((e,z))
    if table:
        archive=records('verification')
        for i,rows in sorted(sources.items()):
            check_memory(GIB)
            data=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(data).hexdigest()==archive[i]['sha256']
            for e,z in rows:
                l,r=unpack_from('<II',data,4*((e-1)%B))
                assert 4*(B+1)<=l<r<=len(data)
                assert int.from_bytes(data[l:r],'little')%z==0
            del data
        print('Checked divisibilities in',len(sources),'blocks',flush=True)
    print('Conditions',sum(map(len,tests.values())),'primes',len(tests),flush=True)
    return tests


def survival(tests):
    # Earlier exclusions leave only odd i and even j. A single active
    # line for this core class and q suffices to remove at least 1/q.
    weights={(a,b):S for a in range(1,H,2) for b in range(0,H,2)}
    for q,moduli in sorted(tests.items()):
        active=set()
        for ell in moduli:
            assert pow(59,H*q,ell)==pow(101,H*q,ell)==1
            right=defaultdict(list)
            for b in range(0,H,2):
                right[pow(101,-q*b,ell)].append(b)
            for a in range(1,H,2):
                active.update((a,b) for b in right[pow(59,q*a,ell)])
        for k in active:
            weights[k]=ceiling(weights[k]*(q-1),q)
    return weights


def count(weights):
    # A uniform bound, without having to reopen the earlier count.
    high=Fraction(max(weights.values()),S)
    base=Fraction(88734368,10**9)
    coefficient=base*high/(2*lower_log(59)*lower_log(101))
    print('Largest survival, per billion',ceiling(high.numerator*10**9,high.denominator))
    print('Upper coefficient, per billion',ceiling(coefficient.numerator*10**9,coefficient.denominator))


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','table','write')
    source=WORK/'more101.csv' if argv[1]=='write' else DEST
    weights=survival(verify(source,argv[1]!='check'))
    count(weights)
    from check_pairs101 import verify as old_verify
    mass,c=old_verify(False,(weights,S))
    assert ceiling(mass.numerator*10**9,mass.denominator)==83753304
    assert ceiling(c.numerator*10**9,c.denominator)==2225313
    if argv[1]=='write':
        if not DEST.exists():
            with DEST.open('xb') as f:
                f.write(source.read_bytes())
        assert DEST.read_text(encoding='ascii')==source.read_text(encoding='ascii')
