"""Extend the 70 predecessor divisor lists up to 59^6-1.
The 32-bit part is checked separately by cutoff97.py full. Compute
a digest of the sorted primes for comparison across two sieves.
"""
from array import array
from datetime import datetime
from hashlib import sha256
from math import isqrt,prod
from sys import argv,byteorder
from time import monotonic
import json

from cutoff97 import added,guard,cases,lists,WORK,PRIMES,HERE,put,divisors,CAP
from long_sieve import small,cpu,Sieve,control,batch,segments,prime_counts,LAST

LEDGER=WORK/'long97'
RESULT=HERE/'long97-primes.json'


def run(mode,rem):
    ps=small(isqrt(LAST))
    tag=sha256(rem.to_bytes((rem.bit_length()+7)//8,'little')).hexdigest()
    reference=None
    if mode in ('cpu','check'):
        reference=LEDGER.with_suffix('.gpu').read_bytes()
        assert reference.endswith(b'\n')
        reference=[json.loads(s) for s in reference.splitlines()]
    path=LEDGER.with_suffix('.cpu' if mode=='check' else '.'+mode)
    rows=[]
    if path.exists():
        data=path.read_bytes()
        assert data.endswith(b'\n')
        rows=[json.loads(s) for s in data.splitlines()]
    dev=None
    if mode=='gpu':
        from prime_screen import idle
        dev=Sieve(ps)
    start=monotonic()
    try:
        use=dev and control(dev,ps)
        count=0
        found=[]
        for i,(lo,n) in enumerate(segments(CAP+1,LAST)):
            guard()
            if i==len(rows):
                assert mode!='check'
                if use and idle():
                    vals=sorted(dev.run(lo,n))
                    if i%64==0:
                        assert vals==cpu(lo,n,ps)
                else:
                    vals=cpu(lo,n,ps)
                assert lo<=vals[0]<=vals[-1]<lo+2*n
                sig=sha256(array('Q',vals).tobytes()).hexdigest()
                hits=batch(rem,vals)
                r=[lo,n,tag,len(vals),sig,hits]
                if reference is not None:
                    assert r==reference[i]
                del vals
                with path.open('a',encoding='ascii') as out:
                    out.write(json.dumps(r)+'\n')
                rows.append(r)
            r=rows[i]
            if reference is not None:
                assert r==reference[i]
            assert r[:3]==[lo,n,tag] and 0<r[3]<=n and len(r[4])==64
            assert all(lo<=p<lo+2*n and rem%p==0 and
                       all(p%j for j in range(2,isqrt(p)+1)) for p in r[5])
            count+=r[3]
            found+=r[5]
            if (i+1)%40==0 and mode!='check':
                print(i+1,lo+2*n-2,count,found,'seconds',round(monotonic()-start,2),flush=True)
        assert i+1==len(rows) and (reference is None or len(reference)==len(rows))
        assert count==prime_counts(LAST)[0]-prime_counts(CAP)[0]
        assert found==sorted(set(found))
        print('Sieve',mode,'segments',len(rows),'primes',count,'factors',found,flush=True)
        data=dict(count=count,primes=found,sha256=sha256(path.read_bytes()).hexdigest())
        if mode=='gpu':
            put(RESULT,data)
        else:
            assert json.loads(RESULT.read_text())==data
    finally:
        if dev:
            dev.g.close()


def extended(base):
    extra=json.loads(RESULT.read_text())['primes']
    assert extra==sorted(set(extra))
    assert all(CAP<p<=LAST and all(p%j for j in range(2,isqrt(p)+1)) for p in extra)
    ps=json.loads(PRIMES.read_text())+extra
    out=[]
    for m,p,k,ds,es in base:
        n=m*p**k
        _,left=divisors(n,sorted({m,p}-{1}),LAST,False)
        _,right=divisors(n-1,ps,LAST,False)
        assert ds==[d for d in left if d<=CAP] and es==[e for e in right if e<=CAP]
        out.append((m,p,k,left,right))
    return out


if __name__=='__main__':
    assert __debug__ and byteorder=='little' and argv[1] in ('check','gpu','cpu')
    added.until=datetime.fromisoformat(argv[2])
    guard()
    ins,rem=lists(cases())
    assert len(ins)==70 and rem.bit_length()==21124
    run(argv[1],rem)
    print('All predecessor divisors >1',sum(len(es) for m,p,k,ds,es in extended(ins)))
