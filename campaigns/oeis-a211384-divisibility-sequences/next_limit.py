"""Raise the tested divisor threshold on the 62 remaining uint32 cases.
Exact CPU control using disjoint prime intervals and a residual product.
"""
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from datetime import datetime,timezone
from math import gcd,isqrt,prod
from sys import argv
from time import monotonic
import json

from archive_summary import prime_counts
from front_limit import divisors
from memory_guard import check_memory,GIB
from outer_limit import CAP,LIMIT,ADDITIONAL,OUTER,inputs,CERT,earlier

STOP=10510100500


def band(args):
    start,stop,rem,until=args
    tick=monotonic()
    hits=[]
    count=0
    top=isqrt(stop)
    mark=bytearray(top+1)
    ps=[]
    for j in range(2,top+1):
        if mark[j]==0:
            ps.append(j)
            if j*j<=top:
                mark[j*j::j]=bytes([1])*(1+(top-j*j)//j)
    for i,lo in enumerate(range(start,stop+1,5000000)):
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError(lo)
        hi=min(stop,lo+4999999)
        a=bytearray([1])*(hi-lo+1)
        for p in ps:
            if p*p>hi:
                break
            j=(-lo)%p
            if j<len(a):
                a[j::p]=bytes(1+(len(a)-1-j)//p)
        group=[lo+j for j,x in enumerate(a) if x]
        count+=len(group)
        for j in range(0,len(group),1024):
            batch=group[j:j+1024]
            m=prod(prod(batch[t:t+16]) for t in range(0,len(batch),16))
            g=gcd(rem,m)
            if g>1:
                v=[p for p in batch if g%p==0]
                assert prod(v)==g
                hits.extend(v)
        if i%50==0 or hi==stop:
            print(start,hi,count,hits,round(monotonic()-tick,2),flush=True)
    return count,hits


def prepare():
    known=sorted(json.loads(CERT.read_text())['primes']+ADDITIONAL)
    rows,_=inputs(known,CAP,False)
    stored=set(earlier())|{OUTER,1526916283}
    keep=[(m,p,k) for m,p,k,ds,es in rows
          if (m,p,k) not in [(1067,101,70),(23,101,54)]
          and all(v<=LIMIT or v in stored for v in ds+es)]
    assert len(keep)==62
    return known,keep


def report(known,keep,extra):
    assert all(CAP<p<=STOP and all(p%i for i in range(2,isqrt(p)+1)) for p in extra)
    fs=[p for p in range(2,102) if all(p%i for i in range(2,p))]
    result=Counter()
    for m,p,k in keep:
        n=m*p**k
        _,ds=divisors(n,fs,STOP,False)
        _,es=divisors(n-1,known+extra,STOP,False)
        miss=min([STOP+1]+[v for v in ds+es if v>CAP])
        result[miss]+=1
    assert result=={4474597243:5,6139563659:8,8518547003:1,9511188847:1,
                    9694102109:7,10093858897:6,10510100501:34}
    print('First missing divisor or STOP+1',sorted(result.items()),flush=True)


def main(until):
    check_memory(3*GIB)
    known,keep=prepare()
    rem=prod(divisors(m*p**k-1,known,CAP,False)[0] for m,p,k in keep)
    print('Bits',rem.bit_length(),flush=True)
    expected=[8518547003,9511188847]
    assert rem.bit_length()==22148 and all(rem%p==0 for p in expected)
    assert prime_counts(STOP)[0]-prime_counts(CAP)[0]==273898947
    if until is None:
        # This checks arithmetic only. Absence of further factors
        # requires the product pass with a UTC cutoff.
        return report(known,keep,expected)
    edges=[CAP+(STOP-CAP)*i//4 for i in range(5)]
    assert edges[0]==CAP and edges[-1]==STOP
    with ProcessPoolExecutor(max_workers=4) as workers:
        out=list(workers.map(band,[(l+1,h,rem,until) for l,h in zip(edges,edges[1:])]))
    extra=[p for _,v in out for p in v]
    print('Primes',sum(n for n,_ in out),'factors',extra,flush=True)
    assert sum(n for n,_ in out)==273898947 and extra==expected
    report(known,keep,extra)


if __name__=='__main__':
    assert __debug__
    main(None if argv[1]=='check' else datetime.fromisoformat(argv[1]))
