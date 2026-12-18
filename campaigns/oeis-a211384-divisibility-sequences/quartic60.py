"""Find additional positive witnesses for the quartic coefficient."""
from datetime import datetime,timezone
from math import gcd,prod,isqrt
from sys import argv
from time import monotonic

from audit_quartic import supersets,outside
from front_terms import lookup
from memory_guard import check_memory,GIB
from stream_records import HERE

PATH=HERE/'quartic60.csv'
MAX=50000000


def guard(until):
    check_memory(3*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))


def families():
    ds=set(map(int,(HERE/'high-powers.txt').read_text().split()))
    more=set(map(int,(HERE/'quartic.txt').read_text().split()))
    ps=[p for p in range(3,998,2) if prime(p)]
    caps,sets=supersets(ds,ps)
    fam=sorted((tuple(sorted(s)),m) for s in sets for m in outside(s,caps,ds|more))
    assert len(fam)==len(set(fam))==174
    return fam


def divisors(s,m):
    u=prod(s)**20*m
    ds={1}
    for p in range(3,998,2):
        while u%p==0:
            ds.update([p*d for d in ds if p*d<=MAX])
            u//=p
    assert u==1
    top=[]
    for d in sorted(ds,reverse=True):
        if all(z%d for z in top):
            top.append(d)
    return top


def core():
    es={1}
    for p in (2,2,2,3,3,5,5,7,11,13,31,61):
        es.update([p*d for d in es if p*d<=MAX])
    return sorted(es-{1})


def outside_rows():
    for q in range(7,5001,2):
        if prime(q):
            for h in (2,4,6,12):
                p=h*q+1
                if prime(p):
                    yield q,h,p


def search(until):
    guard(until)
    t=monotonic()
    fam=families()
    pool=[divisors(*r) for r in fam]
    es=core()
    rows=list(outside_rows())
    targets=set(es)|{e for q,h,p in rows for e in (p,2*p)}|set().union(*pool)
    terms=lookup(targets)
    print('Families',len(fam),'core',len(es),'outside',len(rows),
          'operands',len(targets),'seconds',monotonic()-t,flush=True)
    # A term divisible by 3 excludes this whole family. For all other
    # outside rows require a nontrivial generator of the q-part.
    data=['case,d,e,q,h\n']
    for i,((s,m),ds) in enumerate(zip(fam,pool,strict=True)):
        guard(until)
        good=[]
        for e in es:
            if gcd(prod(s)*m,e)!=1 or any(e%a==0 for a in good):
                continue
            for d in ds:
                if gcd(terms[e],terms[d])>1:
                    data.append(f'{i},{d},{e},1,60\n')
                    good.append(e)
                    break
        if 2 not in good:
            for q,h,p in rows:
                if (m*prod(s))%p==0 or all(pow(v,h,p)==1 for v in s):
                    continue
                e=2*p
                for d in ds:
                    if gcd(terms[e],terms[d])>1:
                        data.append(f'{i},{d},{e},{q},{h}\n')
                        break
        if i%20==19:
            print(i+1,'witnesses',len(data)-1,'seconds',monotonic()-t,flush=True)
    if not PATH.exists():
        with PATH.open('x',encoding='ascii',newline='') as f:
            f.writelines(data)
    assert PATH.read_text()==''.join(data)
    print('Total',len(data)-1,'seconds',monotonic()-t,flush=True)


if __name__=='__main__':
    assert __debug__
    search(datetime.fromisoformat(argv[1]))
