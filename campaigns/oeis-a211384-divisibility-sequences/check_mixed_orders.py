"""Verify sufficient mixed exclusions and a rational upper density.

With --table reconstruct all term values from hash-checked lower blocks.
With no argument verify the exponent arithmetic and CRT bound alone.
The separate base 59 input is checked by check_orders.py.
"""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from math import gcd,isqrt,lcm
from pathlib import Path
from struct import unpack_from
from sys import argv

from check_records import records
from check_smooth97 import B,CACHE,TAIL

M=55_440
S=10**20
HERE=Path(__file__).resolve().parent


def ceiling(x,y):
    return (x+y-1)//y


def bound(pairs,mod):
    # Each extra prime has one marked set of excluded residues at each
    # core class. Its contribution has period dividing the core modulus.
    core=[S]*mod
    extra=defaultdict(list)
    for r,t in pairs:
        h=gcd(t,mod)
        q=t//h
        if q==1:
            for a in range(r,mod,t):
                core[a]=0
        else:
            assert gcd(q,mod)==1 and all(q%j for j in range(2,isqrt(q)+1))
            extra[q].append((r%h,h,r%q))
    weights={}
    for q,tests in extra.items():
        period=lcm(*(h for _,h,_ in tests))
        assert mod%period==0
        if period not in weights:
            weights[period]=[S]*period
        row=weights[period]
        marked=defaultdict(set)
        for r,h,b in tests:
            for a in range(r,period,h):
                marked[a].add(b)
        for a,marks in marked.items():
            row[a]=ceiling(row[a]*(q-len(marks)),q)
    for period,row in weights.items():
        for a,x in enumerate(core):
            if x:
                core[a]=ceiling(x*row[a%period],S)
    return ceiling(sum(core),mod)


def control():
    for mod,pairs in ((12,[(0,2),(1,6),(2,5),(7,10),(2,15),(5,7),(11,21)]),
                      (60,[(1,4),(3,5),(5,10),(9,10),(4,5),(24,35)])):
        period=lcm(mod,*(t for _,t in pairs))
        hit=sum(all(a%t!=r for r,t in pairs) for a in range(period))
        estimate=bound(pairs,mod)
        assert hit*S<=period*estimate<=hit*S+10*period


def lower_log(p):
    def series(y):
        x=(y-1)/(y+1)
        return 2*sum(x**j/j for j in range(1,24,2))
    a=p.bit_length()-1
    return a*series(Fraction(2))+series(Fraction(p,2**a))


def run(table):
    control()
    terms={}
    with (HERE/'mixed-orders.csv').open(encoding='ascii') as f:
        rows=list(DictReader(f))
    if table:
        by_block=defaultdict(set)
        for row in rows:
            for n in (int(row['d']),int(row['e'])):
                assert 1<n<=500*B
                by_block[(n-1)//B].add(n)
        archive=records('verification')
        for i,indices in by_block.items():
            buf=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(buf).hexdigest()==archive[i]['sha256']
            for n in indices:
                a,b=unpack_from('<II',buf,4*((n-1)%B))
                assert 4*(B+1)<=a<b<=len(buf)
                terms[n]=int.from_bytes(buf[a:b],'little')
    cases={(m,p):k for m,p,k in TAIL if m>1}
    groups=defaultdict(set)
    for row in rows:
        m,p,d,e,r,t=[int(row[c]) for c in ('m','p','d','e','r','t')]
        k=cases[m,p]
        assert 1<d<=500*B and 1<e<=1_000_000 and 0<=r<t<=1_000_000
        assert m*p**k%d==0 and pow(p,t,e)==1 and m*pow(p,r,e)%e==1
        if table:
            assert gcd(terms[d],terms[e])>1
        groups[m,p].add((r,t))
    assert set(groups)==set(cases) and sum(map(len,groups.values()))==len(rows)
    print('Checked',len(rows),'progressions and',len(terms),'term values')
    total=Fraction(176701,10**6)/lower_log(59)
    for (m,p),pairs in sorted(groups.items()):
        x=bound(pairs,M)
        print(m,p,len(pairs),'scaled upper bound',x,'per million',ceiling(x*10**6,S))
        total+=Fraction(x,S)/lower_log(p)
    assert total < Fraction(395445,10**6)
    print('Combined coefficient per million',ceiling(total.numerator*10**6,total.denominator))


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--table']):
        raise ValueError('Use assertions, optionally --table')
    run(bool(argv[1:]))
