"""Find sufficient exclusions for the six mixed 97-smooth tails.

Inputs are blocks of up to 100000 predecessor divisors, and a UTC cutoff.
Use check_mixed_orders.py to verify the witnesses and compute the bound.
"""
from collections import defaultdict
from csv import writer,reader
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from struct import unpack_from
from sys import argv
from time import monotonic

from check_smooth97 import TAIL,CACHE,prime,B,WORK
from check_records import records
from scan import smallest_factors

M=55440
HERE=Path(__file__).resolve().parent


def order(p,e,spf):
    u=e
    t=u
    while u>1:
        q=spf[u] or u
        t-=t//q
        while u%q==0:
            u//=q
    u=t
    while u>1:
        q=spf[u] or u
        while u%q==0:
            u//=q
        while t%q==0 and pow(p,t//q,e)==1:
            t//=q
    return t


def logs(p,e,t,ms):
    step=isqrt(t)+1
    gap=pow(p,-step,e)
    small={}
    x=1
    for j in range(step):
        small.setdefault(x,j)
        x=x*p%e
    for m in ms:
        x=pow(m,-1,e)
        for k in range(0,t,step):
            if x in small:
                yield m,(k+small[x])%t
                break
            x=x*gap%e


def search(limit,until):
    start=monotonic()
    archive=records('verification')
    cache={}

    def get(n):
        i,j=divmod(n-1,B)
        if i not in cache:
            data=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(data).hexdigest()==archive[i]['sha256']
            cache[i]=data
        data=cache[i]
        l,r=unpack_from('<II',data,4*j)
        return int.from_bytes(data[l:r],'little')

    cases=defaultdict(dict)
    for m,p,k in sorted(TAIL):
        if m==1:
            continue
        ds=[max(c*p**j for j in range(k+1) if c*p**j<=500*B) for c in (1,m)]
        cases[p][m]=[(d,get(d)) for d in ds]
    spf=smallest_factors(limit)
    found=defaultdict(dict)
    for e in range(2,limit+1):
        if e%1000==0:
            if datetime.now(timezone.utc)>=until or (WORK/'pause').exists():
                raise TimeoutError
            if e%50000==0:
                print(e,sum(map(len,found.values())),round(monotonic()-start,2),flush=True)
        x=get(e)
        for p,group in cases.items():
            if e%p==0:
                continue
            t=order(p,e,spf)
            l=t//gcd(t,M)
            if l>1 and (not prime(l) or M%l==0):
                continue
            available={}
            for m,ds in group.items():
                if e%m==0:
                    continue
                for d,y in ds:
                    if gcd(x,y)>1:
                        available[m]=d
                        break
            if available:
                for m,r in logs(p,e,t,available):
                    assert (m*pow(p,r,e)-1)%e==0
                    found[m,p].setdefault((t,r),(available[m],e))
    rows=[]
    for (m,p),table in sorted(found.items()):
        used=defaultdict(set)
        for (t,r),(d,e) in sorted(table.items()):
            if any(r%h in used.get(h,()) for v in range(1,isqrt(t)+1)
                   if t%v==0 for h in (v,t//v)):
                continue
            used[t].add(r)
            rows.append((m,p,d,e,r,t))
        print('Retained through',m,p,len(rows),round(monotonic()-start,2))
    return rows


if __name__=='__main__':
    if not __debug__ or len(argv) not in (3,4):
        raise ValueError('Pass limit, deadline, optionally --write or --pilot')
    bound=int(argv[1])
    mode=argv[3:] or ['--match']
    assert mode in (['--pilot'],['--write'],['--match']) and 1<=bound<=1_000_000
    results=search(bound,datetime.fromisoformat(argv[2]))
    if mode!=['--pilot']:
        dest=HERE/'mixed-orders.csv'
        if mode==['--write'] and not dest.exists():
            with dest.open('x',encoding='ascii',newline='') as f:
                out=writer(f,lineterminator='\n')
                out.writerow(('m','p','d','e','r','t'))
                out.writerows(results)
        with dest.open() as f:
            assert results==[tuple(map(int,r)) for r in list(reader(f))[1:]]
