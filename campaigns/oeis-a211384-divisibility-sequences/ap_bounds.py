"""Exact constants after inserting the published BMOR theta bounds.
No prime-generation input needed for 'constants'. In ordinary mode also
check the structure of the four finite-interval ledgers. This is separate
from the two primality computations on each interval.
"""
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from math import factorial, gcd
from pathlib import Path
from sys import argv

from wide_records import prefix

HERE=Path(__file__).resolve().parent
B=1200000000
ROWS=[(190,99,9405,5891,4320,884,1118,27721),
      (104,315,16380,5513,3456,2372,1300,36001)]
# p, prime base, exponent at p, row, iterations, exponent increase
ITER=[(5,7,1,0,2,11),(7,13,1,1,2,9),(13,5,2,0,3,20),
      (17,73,1,0,3,8),(19,11,2,1,3,14)]


def constants():
    a=prefix(315)
    lower,upper=Fraction(2718,1000),Fraction(2719,1000)
    s=sum(Fraction(1,factorial(i)) for i in range(8))
    assert lower<s and s+Fraction(9,8*factorial(8))<upper
    assert 2236**1271<1000**1271*27721**100
    X=10**32
    assert upper**73<X and 13*X<10*lower**75
    for d,e,q,b,phi,c,u,h in ROWS:
        assert q==d//2*e and gcd(q,b)==1 and (2*b-2)%d==(2*b-1)%e==0
        assert sum(gcd(i,q)==1 for i in range(q))==phi
        assert gcd(a[d],a[e])+1==h
        delta=Fraction(u-1000,1000*phi)-Fraction((1000+u)*c,10**9*73)
        assert X*delta>75*h
        print('q, b, phi, values, prime lower bound',q,b,phi,a[d],a[e],int(X*delta/75))
    for p,r,i,j,b,k in ITER:
        u,h=ROWS[j][-2:]
        assert a[p]==r**i and (2*u)**b<=p*1000**b
        assert r**(k-1)<h**b<=r**k
        print('p, base, multiplier, minimal difference',p,r,h**b,k)


def ledger():
    for j,tag in enumerate(('','-wide')):
        u,h=ROWS[j][-2:]
        for size,low,end,n in [('small',B,10**13,65 if j else 167),
                               ('large',10**13,10**32,204 if j else 508)]:
            src=HERE/('ap-'+size+tag+'.csv')
            with src.open(encoding='ascii') as f:
                rows=list(DictReader(f))
            assert len(rows)==n
            for row in rows:
                a,b=int(row['low']),int(row['high'])
                assert a==low<=b and 1000*b<u*a
                low=b+1
                assert len(bytes.fromhex(row['sha256']))==32
                if size=='small':
                    assert int(row['primes'])>=h
                else:
                    t=int(row['last_t'])
                    assert b<t and 1000*t<=u*a
            assert low==end+1
            print(src.name,len(rows),sha256(src.read_bytes()).hexdigest())


def source(path):
    raw=path.read_bytes()
    assert sha256(raw).hexdigest()=='ce5d67887f3e95a4b76b5cfcf9037187c0399357d6848a2f24e65cadf03f443c'
    lines=raw.decode('ascii').splitlines()
    assert lines[0].split()[5]=='c_theta'
    for _,_,q,_,_,bound,_,_ in ROWS:
        row,=[v.split() for v in lines[1:] if v.split()[0]==str(q)]
        assert Fraction(row[5])<=Fraction(bound,10**6)
        print('Data file',q,row[5])


if __name__=='__main__':
    assert __debug__ and len(argv)<=2
    constants()
    if len(argv)==1:
        ledger()
    elif argv[1]!='constants':
        source(Path(argv[1]))
