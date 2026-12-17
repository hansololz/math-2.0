"""Recover A(59*73^4) by a reset and a native Python integer recurrence.

Use write or match after both bound filters and binary_terms.py reset59.
Use replay UTC to regenerate from R. The short check reads only archived
inputs including the six exceptional modulus factorizations.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from math import isqrt,lcm,prod
from struct import unpack_from,pack_into
from sys import argv
from time import monotonic,process_time
import json

from binary_bridge import B,WORK,UTC,Prefix,archive,lines,elapsed
from bridge_records import compare_mixed
from binary_terms import load
from memory_guard import GIB,check_memory
from stream_records import HERE

BASE=1074000000
R=1674710730
N=59*73**4
LIMIT=34784
DEST=HERE/'reset59.json'
TARGET=HERE/'mixed59-records.json'


def factors(n):
    ans=[]
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        if n%p==0:
            ans.append(p)
            while n%p==0:
                n//=p
    if n>1:
        ans.append(n)
    return ans


def source():
    compare_mixed()
    rows,_=archive()
    terms=load(rows)
    keys=[]
    ledger=WORK/'binary-filter-34590-16755.jsonl'
    count=0
    for i,r in enumerate(lines(ledger)):
        assert r['i']==16754-i and r['goal']==34590
        for n,b in r['pairs']:
            assert r['i']*B<n<=(r['i']+1)*B
            if n<=R and b>=LIMIT:
                keys.append(n)
        count+=1
    assert count==6015 and len(keys)==len(set(keys))==6 and max(keys)==R
    return dict(bounds=sha256(ledger.read_bytes()).hexdigest(),
                exceptions={str(n):{str(n//p):hex(terms[n//p]) for p in factors(n)}
                            for n in sorted(keys)})


def reset(doc):
    assert len(bytes.fromhex(doc['bounds']))==32
    values={}
    for k,row in doc['exceptions'].items():
        n=int(k)
        assert BASE<n<=R and set(map(int,row))=={n//p for p in factors(n)}
        assert all(0<int(v,16)<2**28255 for v in row.values())
        values[n]=lcm(*(int(v,16) for v in row.values()))
    assert len(values)==6 and max(values)==R
    print('LCM lengths',[(n,x.bit_length()) for n,x in values.items()],flush=True)
    # Every omitted step is bounded by 2^(LIMIT-1). Include each
    # earlier exceptional modulus explicitly in the running upper bound.
    bound=(1<<28255)+(R-1-BASE-5)*(1<<(LIMIT-1))+sum(v for k,v in values.items() if k<R)
    assert bound<values[R]
    print('Forced reset at',R,'prior bound bits',bound.bit_length(),flush=True)
    return values[R]


def get(z,n):
    i,j=divmod(n-1,B)
    buf=z.raw[i] if i<500 else z.cache[i]
    a,b=unpack_from('<II',buf,j*4)
    assert 4*(B+1)<=a<b<=len(buf)
    return int.from_bytes(buf[a:b],'little')


def splits(low,high,primes):
    # Sieve prime divisors, and determine the possible large prime by
    # removing all powers of the marked primes in Python integers.
    table=[[] for n in range(low,high+1)]
    for p in primes:
        for j in range((-low)%p,len(table),p):
            table[j].append(p)
    for n,ps in enumerate(table,low):
        m=n
        for p in ps:
            assert m%p==0
            while m%p==0:
                m//=p
        if m>1:
            ps.append(m)
        assert ps
        yield n,ps


def replay(initial,until):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError('reset replay')
    guard()
    target=json.loads(TARGET.read_text())
    blocks={b[0]:b for b in target['blocks']}
    test={int(k):int(v,16) for k,v in target['terms'].items()}
    assert set(test)=={N-2,N-1,N,N+1}
    rows,_=archive()
    first=(R-1)//B
    stop=(N+B-1)//B
    primes=[i for i in range(2,isqrt(stop*B)+1) if all(i%j for j in range(2,isqrt(i)+1))]
    z=Prefix(rows,guard,stop)
    print('Prefix ready',first,elapsed(start,cpu),flush=True)
    seen=set()
    with ThreadPoolExecutor(1) as pool:
        for i in range(first,stop):
            guard()
            view=z.ready(i,pool)
            high=(i+1)*B
            data=bytearray(4*(B+1))
            for n,ps in splits(max(R,i*B+1),high,primes):
                if n%10000==0:
                    guard()
                    print('Through',n-1,elapsed(start,cpu),flush=True)
                L=lcm(*(get(z,n//p) for p in ps))
                if n==R:
                    assert L==initial
                    x=L
                else:
                    step=L-x%L
                    assert (step==1)==(len(ps)==1 and ps[0]==n)
                    x+=step
                if n in test:
                    assert test[n]==x
                    seen.add(n)
                    if n==N:
                        assert x%72==24
                pack_into('<I',data,4*((n-1)%B),len(data))
                raw=x.to_bytes((x.bit_length()+7)//8,'little')
                data.extend(raw)
            pack_into('<I',data,4*B,len(data))
            b=blocks[i]
            assert sha256(raw).hexdigest()==b[4]==b[6]
            if i>first:
                assert sha256(data).hexdigest()==b[3]==b[5]
            del data,view
            print('Matched',high,elapsed(start,cpu),flush=True)
    assert seen==set(test)
    print('Done',N,'residue mod 72',test[N]%72,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','write','match','replay')
    if argv[1] in ('write','match'):
        doc=source()
        reset(doc)
        if argv[1]=='write' and not DEST.exists():
            with DEST.open('x',encoding='ascii',newline='') as dest:
                json.dump(doc,dest,indent=1)
                dest.write('\n')
        assert json.loads(DEST.read_text())==doc
    else:
        initial=reset(json.loads(DEST.read_text()))
        if argv[1]=='replay':
            replay(initial,datetime.fromisoformat(argv[2]))
