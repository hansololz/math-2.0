"""Extra lines for joint exponents from the term at 59^4*101.
Each new prime is absent from the earlier count. A single new line
per prime applies to every class already under consideration.
"""
from collections import defaultdict
from csv import DictReader
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from io import StringIO
from math import isqrt,prod
from struct import unpack_from
from sys import argv
import json

from continuation import B,HERE,M,LOG,lines
from check_mixed_orders import ceiling,lower_log
from memory_guard import GIB,check_memory
from stream_records import records
from wide import CACHE

DST=HERE/'safe101.csv'
MAX=500*B
DIVS=(431,2,5,7,13,17)


def operand():
    path=HERE/'continuation-101.json'
    if path.exists():
        return int(json.loads(path.read_text())['terms'][str(M)],16)
    for r,a in lines(LOG):
        if str(M) in r['special']:
            assert r['special']==a['special']
            return int(r['special'][str(M)],16)
    raise ValueError('Missing checkpoint')


def sieve(top):
    f=bytearray([1])*(top+1)
    for p in range(2,isqrt(top)+1):
        if f[p]:
            f[p*p::p]=bytes(1+(top-p*p)//p)
    return f


def lookup(groups,until):
    archive=records('verification')
    for i,items in sorted(groups.items()):
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
        data=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(data).hexdigest()==archive[i]['sha256']
        for q,e,z in items:
            x,y=unpack_from('<II',data,4*((e-1)%B))
            assert 4*(B+1)<=x<y<=len(data)
            yield q,e,z,int.from_bytes(data[x:y],'little')
        del data
    print('Blocks checked',len(groups),flush=True)


def find(used,until):
    f=sieve(MAX)
    groups=defaultdict(list)
    for q in range(5001,MAX//2,2):
        if not f[q] or q in used:
            continue
        p=2*q+1
        if not f[p] or pow(59,q,p)!=1:
            continue
        for e in (p,2*p):
            if e<=MAX:
                groups[(e-1)//B].append((q,e,0))
    out={}
    for q,e,_,v in lookup(groups,until):
        for z in DIVS:
            if v%z==0:
                if q not in out or z==431:
                    out[q]=(e,z)
                break
    return 'q,e,z\n'+''.join(f'{q},{e},{z}\n' for q,(e,z) in sorted(out.items()))


def verify(text,used,until):
    x=operand()
    assert M==59**4*101 and x%72==16 and all(x%p==0 for p in DIVS)
    old=59**3*101**2
    y=int(json.loads((HERE/'pair101-records.json').read_text())['terms'][str(old)],16)
    assert y%72==44 and y%431
    next_d=59**2*101**3
    assert 59**6>next_d and 101**5>next_d
    assert {59**i*101**j for i in range(6) for j in range(5)
            if M<=59**i*101**j<next_d}=={M,old}
    small=[p for p in range(2,isqrt(MAX)+1) if all(p%k for k in range(2,isqrt(p)+1))]
    seen=set()
    groups=defaultdict(list)
    extra=0
    size=10**24
    factor=size
    for row in DictReader(StringIO(text)):
        q,e,z=map(int,(row['q'],row['e'],row['z']))
        p=2*q+1
        assert q>5000 and q not in seen and q not in used
        assert e in (p,2*p) and e<=MAX and 1<z and x%z==0
        for v in (q,p):
            for a in small:
                if a*a>v:
                    break
                assert v%a
        assert pow(59,q,p)==pow(101,2*q,p)==1
        groups[(e-1)//B].append((q,e,z))
        seen.add(q)
        extra+=int(z==431)
        factor=ceiling(factor*(q-1),q)
    if until:
        for q,e,z,v in lookup(groups,until):
            assert v%z==0
    # Use the published upper bound before this stage. Also compute
    # the same inequality by rounding the whole product downward and
    # upward on a finer grid, processing the primes in reverse order.
    high=low=10**30
    for q in sorted(seen,reverse=True):
        low=low*(q-1)//q
        high=(high*(q-1)+q-1)//q
    assert low<=high and low*size<=factor*10**30
    print('New primes',len(seen),'431 witnesses',extra,'first and last',min(seen),max(seen))
    def product(items):
        while len(items)>1:
            items=[prod(items[i:i+32]) for i in range(0,len(items),32)]
        return items[0]
    a=product([q-1 for q in sorted(seen)])
    b=product(sorted(seen))
    assert low*b<=10**30*a<=high*b and size*a<=factor*b
    assert len(seen)==50329 and extra==223 and min(seen)>400000
    for x in (Fraction(factor,size),Fraction(high,10**30),Fraction(a,b)):
        mass=x*Fraction(83753304,10**9)
        c=mass/(2*lower_log(59)*lower_log(101))
        result=[ceiling(u.numerator*10**9,u.denominator) for u in (x,mass,c)]
        assert result==[989450487,82869748,2201837]
        print('Per billion',*result)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','table','write')
    used={int(r['q']) for r in records('more101')}
    used.update(int(r['q']) for r in records('pairs101'))
    mode=argv[1]
    until=None if mode=='check' else datetime.fromisoformat(argv[2])
    check_memory(GIB)
    text=find(used,until) if mode=='write' else DST.read_text(encoding='ascii')
    verify(text,used,until)
    if mode=='write':
        if not DST.exists():
            with DST.open('x',encoding='ascii',newline='') as f:
                f.write(text)
        assert DST.read_text(encoding='ascii')==text
