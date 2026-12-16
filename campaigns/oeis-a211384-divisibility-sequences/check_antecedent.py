"""Independent H3 precondition and prime-power family verification.

Use the checked table and flags. Check exact divisors against the retained
terms and against the digest-checked sparse reconstruction in the tail.
For the second half the mask for A(n-1) is used before further term lookups.
"""
from array import array
from csv import DictReader,writer
from datetime import datetime,timezone
from hashlib import sha256
from math import isqrt,gcd
from mmap import mmap,ACCESS_READ
from pathlib import Path
from struct import unpack_from
from sys import argv
from time import monotonic,process_time
import json

from confirm import classify,CACHE,primes_to

HERE=Path(__file__).resolve().parent
B=100000
SMALL=(2,3,5,7,11,13,17,19,23)


def table(archive,blocks,deadline):
    parts=[]
    flags=array('H',[0])
    checks=[json.loads(line) for line in (CACHE/'tail-checks.jsonl').read_text().splitlines()]
    for i in range(blocks):
        if datetime.now(timezone.utc)>=deadline:
            raise TimeoutError
        data=(CACHE/f'{i:05d}.flags').read_bytes()
        assert len(data)==2*B
        flags.frombytes(data)
        if i<500:
            with (CACHE/f'{i:05d}.bin').open('rb') as f:
                region=mmap(f.fileno(),0,access=ACCESS_READ)
            assert sha256(region).hexdigest()==archive[i]['sha256']
            parts.append(region)
        else:
            assert checks[i-500]==[(i+1)*B,sha256(data).hexdigest()]
    sparse={}
    for i in range(500,blocks):
        for k,h in json.loads((CACHE/f'h3-{i:05d}.json').read_text()).items():
            n=int(k)
            assert i*B<=n<=(i+1)*B
            val=int(h,16)
            assert flags[n]==sum(1<<j for j,p in enumerate(SMALL) if val%p==0)
            sparse[n]=val

    def term(n):
        if n>500*B:
            return sparse[n]
        b,j=divmod(n-1,B)
        raw=parts[b]
        l,r=unpack_from('<II',raw,4*j)
        return int.from_bytes(raw[l:r],'little')
    return term,flags


def first_odd(N,primes):
    # Odd composite m represented by (m-1)/2. Slice updates in descending
    # prime order leave the least odd prime factor. Zero at odd primes.
    sieve=array('H',[0])*((N+1)//2)
    for p in reversed(primes[1:]):
        idx=p*p//2
        sieve[idx::p]=array('H',[p])*len(range(idx,len(sieve),p))
    return sieve


def verify(blocks,deadline):
    if not __debug__:
        raise ValueError('need assertions')
    start,cpu=monotonic(),process_time()
    with (HERE/'verification.csv').open() as f:
        arc=list(DictReader(f))
    first=[json.loads(r) for r in (CACHE.parent/'antecedent.jsonl').read_text().splitlines()]
    assert 1<=blocks<=len(first)<=1000
    N=blocks*B
    A,F=table(arc,blocks,deadline)
    primes=primes_to(isqrt(N))
    spf=first_odd(N,primes)
    powers={}
    pairs=set()
    least={}
    for p in primes:
        j=2
        while p**j<=N:
            v=p**j
            powers[v]=p
            a,b=A(v),A(p-1)
            while b:
                a,b=b,a%b
            if a>1:
                assert A(v)%a==A(p-1)%a==0
                pairs.add((p,j))
                least.setdefault(p,(j,a))
            j+=1
    assert pairs=={tuple(u) for row in first[:blocks] for u in row['cert']}
    print('bases',len(primes),'complete families',len(least),flush=True)
    summary=[]
    for i in range(blocks):
        candidates=[]
        basic=0
        for n in range(max(27,B*i+1),B*(i+1),2):
            if n%8192==1 and datetime.now(timezone.utc)>=deadline:
                raise TimeoutError
            p=spf[n//2]
            if not p or n in powers or not n%15 or not n%33:
                continue
            basic+=1
            if F[n-1]&F[n//p]:
                continue
            # Compute all prime powers and build the divisor list by
            # multiplying lists, then check the cofactor and every divisor.
            m=n
            divs=[1]
            impossible=False
            while m>1:
                q=spf[m//2] or m
                if (F[p]|F[q]) != F[q]:
                    impossible=True
                    break
                if p!=q and A(q)%A(p):
                    impossible=True
                    break
                pp=[1]
                while m%q==0:
                    pp.append(pp[-1]*q)
                    m//=q
                divs=[d*r for r in pp for d in divs]
            if impossible:
                continue
            divs.sort()
            assert divs[-2]==n//p and divs[-1]==n
            values=[A(d) for d in divs[:-1]]
            if not all(b%a==0 for j,b in enumerate(values) for a in values[:j]):
                continue
            prev=A(n-1)
            if any(gcd(prev,x)!=1 for x in values):
                continue
            candidates.append(n)
            assert classify(prev+1) is None,n
        ref=first[i]
        assert ref['hash']==arc[i]['sha256'] and ref['end']==(i+1)*B
        assert basic==ref['basic'] and candidates==ref['tested'] and ref['hits']==[]
        summary.append(((i+1)*B,basic,len(candidates),0))
        if not (i+1)%50:
            print((i+1)*B,'count',sum(r[2] for r in summary),'wall',
                  round(monotonic()-start,2),'CPU',round(process_time()-cpu,2),flush=True)
    print('counts',sum(r[1] for r in summary),sum(r[2] for r in summary),0)
    if blocks==1000:
        for name,header,body in [('h3.csv',('end','basic','before_power','hits'),summary),
                                 ('all-exponents.csv',('p','j','gcd'),
                                  [(p,j,g) for p,(j,g) in sorted(least.items())])]:
            dest=HERE/name
            if not dest.exists():
                with dest.open('x',newline='',encoding='ascii') as f:
                    w=writer(f,lineterminator='\n')
                    w.writerow(header)
                    w.writerows(body)
            else:
                from csv import reader
                with dest.open() as f:
                    rows=reader(f)
                    assert tuple(next(rows))==header and [tuple(map(int,r)) for r in rows]==body


if __name__=='__main__':
    verify(int(argv[1]),datetime.fromisoformat(argv[2]))
