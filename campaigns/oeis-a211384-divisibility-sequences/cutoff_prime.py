"""Primality certificate for a large unavoidable predecessor divisor.
The checker uses integer arithmetic and does not depend on the search.
"""
from datetime import datetime,timezone
from math import gcd,isqrt,prod
from pathlib import Path
from sys import argv
import json

PATH=Path(__file__).with_name('cutoff-prime.json')


def candidate(a,b):
    assert a>0 and b and a%2 and not b%2
    t=59**a*101**b-1 if b>0 else abs(59**a-101**(-b))
    assert t%4==2
    return t//2


def check(data):
    def prove(obj):
        n=obj[0]
        assert n>=2
        if len(obj)==1:
            assert n<=10**8 and all(n%d for d in range(2,isqrt(n)+1))
            return n
        assert len(obj)==2
        f=1
        for cert,k,a in obj[1]:
            q=prove(cert)
            assert k>0 and gcd(q,f)==1 and (n-1)%(q**k)==0
            assert 1<a<n and pow(a,n-1,n)==1
            assert gcd(pow(a,(n-1)//q,n)-1,n)==1
            f*=q**k
        assert (n-1)%f==0 and f*f>n
        return n
    p=prove(data['proof'])
    assert candidate(data['a'],data['b'])==p and p>31314844442729
    print('Exponents',data['a'],data['b'],'prime',p,'decimal digits',len(str(p)))


def saturation():
    from csv import DictReader
    with PATH.with_name('pairs101.csv').open() as f:
        es={int(r['e']) for r in DictReader(f) if r['q']=='1'}
    m=2520
    ps=[11,13,17,19,29,31,37,41,43,61,71,73,127,181,211,281,421,631,2143,2521,6841]
    assert gcd(59**m-1,101**m-1)==32*27*25*49*prod(ps)
    useful=[]
    assert {3,4}<=es
    for p in [3,5,7]+ps:
        assert all(p%i for i in range(2,isqrt(p)+1))
        if {pow(59,i,p) for i in range(1,m,2)}.intersection(
                pow(101,-j,p) for j in range(0,m,2)):
            assert p in es or 2*p in es
            useful.append(p)
    assert all(59**a*101**b%4==3 for a in (1,3) for b in (0,2))
    print('Possible odd prime divisors',useful)


def search(until):
    from sympy import isprime,factorint
    def guard():
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    def prove(n):
        guard()
        if n<=10**8:
            return [n]
        fs={int(p):int(k) for p,k in factorint(n-1,limit=100000).items() if isprime(p)}
        f=1
        out=[]
        for q,k in sorted(fs.items(),reverse=True):
            sub=prove(q)
            if sub is None:
                continue
            for a in range(2,64):
                if pow(a,n-1,n)==1 and gcd(pow(a,(n-1)//q,n)-1,n)==1:
                    out.append([sub,k,a])
                    f*=q**k
                    break
            if f*f>n:
                return [n,out]
        return None
    best=31314844442729
    data=None
    for a in range(1,251,2):
        guard()
        for b in range(-250,251,2):
            if not b or gcd(a,b)>1:
                continue
            n=candidate(a,b)
            if not best<n or n.bit_length()>320 or not isprime(n):
                continue
            tree=prove(n)
            if tree:
                data=dict(a=a,b=b,proof=tree)
                check(data)
                best=n
    assert data is not None
    if not PATH.exists():
        with PATH.open('x',encoding='ascii',newline='') as f:
            json.dump(data,f,indent=1)
            f.write('\n')
    assert data==json.loads(PATH.read_text())


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','search')
    if argv[1]=='search':
        search(datetime.fromisoformat(argv[2]))
    data=json.loads(PATH.read_text())
    assert (data['a'],data['b'])==(7,18)
    check(data)
    saturation()
