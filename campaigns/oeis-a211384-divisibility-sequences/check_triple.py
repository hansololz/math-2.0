"""Check triple.json by integer arithmetic only or replay selected operands.

Without arguments the modulus values and the global finite reduction are
computational premises. With a UTC deadline, independently recover C,D,F
and link the two interval ledgers to the archived bit lengths. Reproduce
the ledgers separately as described in reproduce.md.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from sys import argv
import json

from check_records import records
from memory_guard import check_memory
from wide_records import WORK,B

HERE=Path(__file__).resolve().parent
N,S=1_005_740_963,502_900_000


def arithmetic(doc):
    c,d,f,k,h,s,l,g=[int(doc[key],16) for key in ('C','D','F','k','h','s','l','G')]
    assert min(c,d,f,k,h,s)>0 and l>=0
    assert gcd(c,d)==1 and (c*d).bit_length()==26359
    assert k*d*f-h*c*d-l*c*f==s
    assert k*d*f*g+h*c*d*2**19805+s*2**28500<c*d*f
    assert g>=2**1581 and (N-S)*2**28470<=2**28500
    assert 2*max(2**19803,d)<=2**19805
    jump=c*pow(c,-1,d)
    assert jump.bit_length()==26359 and jump<2**28500 and jump%d==1
    print('Gap > 2^1581 conditional on operands and modulus bounds.',
          'First two-modulus jump has',jump.bit_length(),'bits.')
    return c,d,f


def factors(x):
    ps=[]
    for p in range(2,isqrt(x)+1):
        if x%p==0:
            ps.append(p)
            while x%p==0:
                x//=p
    if x>1:
        ps.append(x)
    return ps


def verify(c,d,f,doc,deadline):
    from stream import Operands,reblock,value

    def guard():
        check_memory(2<<30)
        if datetime.now(timezone.utc)>=deadline or (WORK/'pause-triple').exists():
            raise TimeoutError

    guard()
    rows=(records('verification')+records('wide')+records('wide-extra')+records('stream'))[:S//B]
    assert len(rows)*B==S and all(int(r['end'])==(j+1)*B for j,r in enumerate(rows))
    bits=[1]+[int(r['bits']) for r in rows]
    assert bits==sorted(bits) and bits[-1]<28470 and S<N<=2*S
    assert sha256(b''.join(x.to_bytes(4,'little') for x in bits)).hexdigest()==doc['bits']
    for method in ['support','sieve']:
        guard()
        ledger=[json.loads(line) for line in
                (WORK/f'triple-{method}-28470.jsonl').read_bytes().splitlines()]
        assert [r['i'] for r in ledger]==list(range(S//B,(N-2)//B+1))
        assert all(r['bits']==doc['bits'] and r['goal']==28470 and r['peak']<28470 for r in ledger)
        assert sum(r['count'] for r in ledger)==doc['refined']
        assert sha256(b''.join(bytes.fromhex(r['sha256']) for r in ledger)).hexdigest()==doc['digest']
    primes=factors(N-2)
    exponent=0
    for j,p in enumerate(primes):
        t=(N-2)//p
        exponent+=bits[(t-1)//B+1]
        if j:
            exponent-=bits[(t//primes[0])//B]-1
    assert exponent<=19803

    z=Operands(S//B,guard)
    required={m//p for m in (N,N-1,N-3) for p in factors(m)}
    a={}
    for i in sorted({(x-1)//B for x in required}):
        guard()
        if i<500:
            buf=z.raw[i]
        else:
            z.prepare(i)
            prev=z.old[i-1] if i<len(z.old) else next(r for r in
                map(json.loads,(WORK/'stream.jsonl').read_bytes().splitlines()) if r['end']==i*B)
            seed=bytes.fromhex(prev['last'])
            if i>=len(z.old):
                assert sha256(seed).hexdigest()==rows[i]['seed']
            buf,rec=reblock(z.lib,i,z.views,z.s,seed,0,int(rows[i]['bytes']))
            assert rec['sha256']==rows[i]['sha256']
        for x in required:
            if (x-1)//B==i:
                a[x]=value(buf,x)
        del buf
    for x,y in [(N,c),(N-1,d),(N-3,f)]:
        result=1
        for p in reversed(factors(x)):
            v=a[x//p]
            result=result//gcd(result,v)*v
        assert y==result
    print('Moduli, interval signatures and local exponent checked.',exponent)


if __name__=='__main__':
    if not __debug__:
        raise ValueError
    doc=json.loads((HERE/'triple.json').read_text())
    values=arithmetic(doc)
    if len(argv)>1:
        verify(*values,doc,datetime.fromisoformat(argv[1]))
