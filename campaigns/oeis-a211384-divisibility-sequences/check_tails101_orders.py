"""Check all remaining one-exponent progressions involving 101.
No GPU, discovery ledger or cached small term data needed for check.
"""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from math import gcd
from sys import argv
import json

from check_lift import MOD,S,bound,ceiling,lower_log
from check_tails101 import CASES,LARGE
from memory_guard import GIB,check_memory
from mixed_crt import count
from stream_records import HERE,WORK,B
from wide_records import prefix

OUT=HERE/'tails101-orders.csv'


def witnesses(src):
    y=prefix(B)
    extra={int(k):int(v,16) for k,v in json.loads(LARGE.read_text()).items()}
    n=59**3*101**2
    extra[n]=int(json.loads((HERE/'pair101-records.json').read_text())['terms'][str(n)],16)
    assert extra[545029229]%3==0 and 1587*101**CASES[1587,101]%545029229==0
    groups=defaultdict(set)
    with src.open(encoding='ascii') as f:
        for row in DictReader(f):
            m,p,d,e,r,t=(int(row[k]) for k in ('m','p','d','e','r','t'))
            k=CASES[m,p]
            assert m!=1587 and d>1 and m*p**k%d==0 and 1<e<=B and 0<=r<t<=B
            assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
            assert gcd(y[d] if d<=B else extra[d],y[e])>1
            assert (r,t) not in groups[m,p]
            groups[m,p].add((r,t))
    assert groups.keys()<=CASES.keys() and sum(map(len,groups.values()))==15157
    print('Verified 15157 new progressions',flush=True)
    return groups


def billion(x):
    return ceiling(x.numerator*10**9,x.denominator)


def main(mode):
    check_memory(2*GIB)
    source=WORK/OUT.name if mode=='write' else OUT
    groups=witnesses(source)
    part=Fraction()
    for m,p in sorted(CASES):
        if m==1587:
            continue
        check_memory(2*GIB)
        tests=groups[m,p]
        if mode=='second':
            lo,hi=count(tests,MOD)
            assert billion(lo)==billion(hi)
        else:
            hi=Fraction(bound(tests,MOD),S)
        part+=hi/lower_log(p)
        k=CASES[m,p]
        start=next((i for i in range(k,501) if all(i%t!=r for r,t in tests)),None)
        assert start is not None or hi==0
        print(m,p,len(tests),start,billion(hi),flush=True)
    print('Linear coefficient for 101 multiples',billion(part),'per billion',flush=True)
    print('Including 97-smooth',billion(part)+227911722,'per billion',flush=True)
    if mode=='write':
        if not OUT.exists():
            with OUT.open('xb') as dest:
                dest.write(source.read_bytes())
        assert OUT.read_text(encoding='ascii')==source.read_text(encoding='ascii')


if __name__=='__main__':
    assert __debug__ and argv[1] in ('write','check','second')
    main(argv[1])
