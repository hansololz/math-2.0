"""Generate denominator-one projected scalar obstructions.

Input is the cofactor m. Include divisors of m conservatively. Collect both
endpoint signs at the left endpoint: reversing the digits interchanges
the off-diagonal entries.
"""
import os,json
from pathlib import Path
from time import monotonic
from math import prod,comb
from sympy import factorint
from hashlib import sha256
from cofactor import high_words,boundary,mat

def build(m,stop):
    keys=set()
    n=count=0
    for word in high_words(m):
        n+=1
        if not n%512 and monotonic()>stop:raise TimeoutError(('keys',m,n))
        a,b,c,d=mat(word,m)
        keys.add(a)
        if boundary(m,word):
            count+=1
            keys.add(abs(a-c))
            keys.add(a+c)
    assert n==comb(2*m-1,m)-1 and min(keys)>0
    out=set()
    # The cubic cap in prime_power_product must hold away from the list.
    extra={m}
    p=2
    while (m*(m*p-1))**3<=3**(2*(m-1)):
        extra.add(p)
        p+=1
    for i,v in enumerate(sorted(keys|extra)):
        if not i%200 and monotonic()>stop:raise TimeoutError(('factors',m,i))
        fs={int(p):int(e) for p,e in factorint(v).items()}
        assert all(k>1 and e>0 for k,e in fs.items()) and prod(k**e for k,e in fs.items())==v
        out.update(fs)
    return n,count,len(keys),sorted(out)


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','240'))
    lo=int(os.getenv('BF_FROM','2'))
    hi=int(os.environ['BF_BASETABLE'])
    assert 2<=lo<=hi<=12
    for m in range(lo,hi+1):
        n,k,w,table=build(m,stop)
        raw=(json.dumps(table,separators=(',',':'))+'\n').encode('ascii')
        path=Path(__file__).with_name(f'prime-bases-{m}.json')
        if path.exists():
            assert path.read_bytes()==raw
        elif os.getenv('BF_SAVE')=='1':
            path.write_bytes(raw)
        print('Generated',m,n,k,w,len(table),max(table),sha256(raw).hexdigest(),round(monotonic()-start,3),flush=True)
    print('Completed base table',lo,hi,flush=True)
