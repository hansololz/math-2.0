"""Count literal H3 instances and complete the prime-base family test.

The first-index and cofactor predicates are applied before any power test.
Uses the saved verified block digests for the streamed part. Run in order
of increasing block numbers, with an absolute UTC cutoff.
"""
from datetime import datetime,timezone
from math import gcd,lcm
from pathlib import Path
from sys import argv
from time import monotonic,process_time
import csv
import json

from scan import B,Table,smallest_factors,cofactors,CACHE
from masks import masks
from power_sieve import power_candidate

HERE = Path(__file__).resolve().parent
OUT = CACHE.parent/'antecedent.jsonl'


def chain(n,p,q,get,s):
    """A(1) divides everything and the self-divisor condition is automatic."""
    a,b=get(p),get(q)
    if b%a:
        return False
    if n==p*q:
        return True
    divs=[1]
    r=n
    while r>1:
        u=s[r] or r
        weight=1
        prev=len(divs)
        while not r%u:
            r //= u
            weight *= u
            divs.extend(divs[j]*weight for j in range(prev))
    divs.sort()
    assert divs[-1]==n
    last=1
    for d in divs[1:-1]:
        z=get(d)
        if z%last:
            return False
        last=z
    return True


def audit(blocks,deadline):
    if not __debug__:
        raise ValueError('requires assertions')
    assert 1<=blocks<=1000
    start,cpu=monotonic(),process_time()
    with (HERE/'verification.csv').open() as f:
        archive=list(csv.DictReader(f))
    done=[] if not OUT.exists() else [json.loads(line) for line in OUT.read_text().splitlines()]
    def guard():
        if datetime.now(timezone.utc)>=deadline or (CACHE/'hold-antecedent').exists():
            raise TimeoutError('pause at last completed row')
    table=Table()
    for i in range(min(500,blocks)):
        guard()
        table.load(i,archive[i]['sha256'])
    N=B*blocks
    get=table.get
    F=masks(blocks)
    S=smallest_factors(N)
    pp={}
    for p in range(2,10001):
        if S[p]:
            continue
        j=2
        while p**j<=N:
            pp[p**j]=(p,j)
            j+=1
    for i in range(blocks):
        guard()
        end=(i+1)*B
        digest=archive[i]['sha256']
        stream=i>=500
        if i<len(done):
            assert done[i]['end']==end and done[i]['hash']==digest
            continue
        if stream:
            previous=get(i*B) if i==500 else int(checked[i-1]['last'],16)
        tested=[]
        hits=[]
        certificates=[]
        needed={}
        basic=0
        for n in range(i*B+1,end+1):
            if not n%4096:
                guard()
            p=S[n]
            if stream:
                if not p:
                    x=previous+1
                else:
                    u=lcm(*cofactors(n,S,get))
                    x=previous+u-previous%u
                table.recent.append(x)
            if n in pp:
                r,j=pp[n]
                z=x if stream else get(n)
                if stream:
                    needed[n]=format(z,'x')
                y=get(r-1)
                g=gcd(y,z)
                if g>1:
                    assert z%g==y%g==0
                    certificates.append([r,j])
            if (n>=26 and n%2 and p and n%15 and n%33 and n not in pp):
                basic+=1
                # Necessary conditions using the two least distinct primes.
                # Every retained flag was computed from the checked table.
                m=n//p
                while not m%p:
                    m//=p
                assert m>1
                q=S[m] or m
                if (not F[n//p]&F[n-1] and not F[p]&~F[q] and chain(n,p,q,get,S)):
                    prev=previous if stream else get(n-1)
                    if stream:
                        needed[n-1]=format(prev,'x')
                    # On a chain all proper terms divide A(n/p).
                    if gcd(get(n//p),prev)==1:
                        tested.append(n)
                        res=power_candidate(prev+1)
                        if res:
                            hits.append([n,res[0],res[1]])
            if stream:
                previous=x
        if stream:
            assert previous==int(checked[i]['last'],16)
            assert table.save(i,False)[0]==digest
            (CACHE/f'h3-{i:05}.json').write_text(json.dumps(needed),encoding='ascii')
        if i==0:
            assert len([v for v in tested if v<=10000])==16
        record=dict(end=end,hash=digest,basic=basic,tested=tested,hits=hits,cert=certificates)
        with OUT.open('a',encoding='ascii') as f:
            f.write(json.dumps(record,separators=(',',':'))+'\n')
        if i%10==9 or i==blocks-1 or hits:
            print(end,basic,len(tested),len(hits),'wall',round(monotonic()-start,1),
                  'CPU',round(process_time()-cpu,1),flush=True)
        if hits:
            raise ValueError('review candidates before continuing')


if __name__=='__main__':
    checked=[json.loads(r) for r in (CACHE/'checked.jsonl').read_text().splitlines()]
    audit(int(argv[1]),datetime.fromisoformat(argv[2]))
