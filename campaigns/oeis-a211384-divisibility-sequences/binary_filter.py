"""Upper bounds for sparse reconstruction of the term at 2^31.
Work backwards in blocks, keeping one append-only ledger per threshold.
Arguments: pilot or sieve, goal, first block (inclusive), end (exclusive),
UTC deadline. Ledger names include the end but not the first block.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import lcm
from sys import argv, byteorder
from time import monotonic, process_time
import ctypes as ct
import json

from confirm import primes_to
from memory_guard import check_memory, GIB
from stream_records import B, WORK, records, lines
from twin import Lower
from wide import elapsed, value, U, P

UTC=timezone.utc
N=2**31
END=(N-2)//B+1
PS=primes_to(46400)
DIVS={p*q for p in PS[:15] for q in PS[2:15] if p<q and p*q<=43}
assert DIVS=={10,14,15,21,22,26,33,34,35,38,39}


def archive():
    rows=sum((records(name) for name in
              ('verification','wide','wide-extra','stream','twin')),[])
    assert len(rows)==10740 and all(int(r['end'])==B*(i+1) for i,r in enumerate(rows))
    v=[1]+[int(r['bits']) for r in rows]
    assert v==sorted(v) and v[-1]==28255
    return rows,(U*len(v))(*v)


class Shared(Lower):
    def deps(self,i):
        if i<10740:
            return super().deps(i)
        assert i<END
        return {i//d for d in DIVS if i//d>=500}


def independent(z,n,bits):
    # Separate factorization and Python integer arithmetic for spot checks.
    a=[]
    m=n
    for p in PS:
        if p*p>m:
            break
        if m%p==0:
            a.append(p)
            while m%p==0:
                m//=p
    if m>1:
        a.append(m)
    b=0
    for j,p in enumerate(a):
        m=n//p
        b+=bits[(m+B-1)//B]
        if j==1:
            b-=bits[m//a[0]//B]-1
        if j>=2:
            c=1
            for q in a[:j]:
                d=m//q
                k=(d-1)//B
                c=lcm(c,value(z.raw[k] if k<500 else z.cache[k],d))
            b-=c.bit_length()-1
    return b


def main(mode,goal,first,end,deadline):
    if not __debug__ or byteorder!='little' or mode not in ('pilot','sieve'):
        raise ValueError
    assert 10740<=first<end<=END and goal>28255
    start,cpu=monotonic(),process_time()

    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError

    guard()
    rows,bits=archive()
    sig=sha256(bytes(bits)).hexdigest()
    ledger=WORK/f'binary-filter-{goal}-{end}.jsonl'
    prior=[] if mode=='pilot' or not ledger.exists() else list(lines(ledger))
    assert [r['i'] for r in prior]==list(range(end-1,end-len(prior)-1,-1))
    assert all(r['bits']==sig and r['goal']==goal for r in prior)
    if ledger.exists() and mode!='pilot':
        assert ledger.read_bytes().endswith(b'\n')
    if len(prior)>=end-first:
        print('Already complete',len(prior))
        return
    z=Shared(2148,guard,library='wide1074.dll')
    assert all(r['sha256']==rows[i]['sha256'] for i,r in enumerate(z.old[500:],500))
    lib=ct.CDLL(str(WORK/'binary_filter.dll'))
    lib.shortlist.argtypes=[U,U,U,P,U,P,U,P,P,P,U,P]
    primes=(U*len(PS))(*PS)
    work=(U*(12*B))()
    out=(U*(4+2*B))()
    print('Prefix ready',len(prior),sig,elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as pool:
        for i in range(end-1-len(prior),first-1,-1):
            guard()
            view=z.ready(i,pool)
            low=i*B+1
            high=min((i+1)*B,N-1)
            code=lib.shortlist(low,high,goal,bits,len(bits),primes,len(PS),work,
                               *view.views,len(z.old),out)
            if code:
                raise ArithmeticError((code,i))
            assert out[0]<=out[1]<=B
            pairs=[[out[j],out[j+1]] for j in range(4,4+2*out[0],2)]
            assert all(low<=n<=high and b>=goal for n,b in pairs)
            if mode=='pilot' or i%100==0:
                for n,b in pairs:
                    assert b==independent(z,n,bits)
                for n in range(low,low+(high-low+1),1009):
                    b=independent(z,n,bits)
                    if b>=goal:
                        assert [n,b] in pairs
            del view
            r=dict(i=i,goal=goal,bits=sig,count=out[1],peak=out[2],index=out[3],pairs=pairs)
            if mode=='sieve':
                with ledger.open('a',encoding='ascii',newline='') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            prior.append(r)
            if i%50==0 or i==first or len(prior)==1:
                print(datetime.now(UTC).isoformat(timespec='seconds'),low,
                      sum(r['count'] for r in prior),sum(len(r['pairs']) for r in prior),
                      max(r['peak'] for r in prior),elapsed(start,cpu),flush=True)
    keep=sorted((b,n) for r in prior for n,b in r['pairs'])
    print('Done',len(prior),'blocks',len(keep),'peaks',keep[-12:],
          'last',sorted(keep,key=lambda v:v[1])[-5:])


if __name__=='__main__':
    main(argv[1],*map(int,argv[2:5]),datetime.fromisoformat(argv[5]))
