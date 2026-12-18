"""Check completeness of the divisor test for the 108 early survivors.
The initial GPU list supplies candidate factors only. Verify lack of any
missing small prime by a segmented CPU prime sieve and product gcds.
"""
from csv import DictReader
from datetime import datetime,timezone
from math import gcd,isqrt,prod
from sys import argv
from time import monotonic
import json

from check_tails101_orders import CASES,OUT,witnesses
from front_terms import earlier,lookup
from memory_guard import GIB,check_memory
from stream_records import B,HERE,WORK

LIMIT=1458200000
TIP=1410894614
CERT=HERE/'front-limit.json'


def survivors():
    groups=witnesses(OUT)
    with (HERE/'front101.csv').open() as f:
        done={(int(r['m']),int(r['p']),int(r['k'])) for r in DictReader(f)}
    left=[(m,p,k) for (m,p),tests in sorted(groups.items()) for k in range(CASES[m,p],101)
          if all(k%t!=r for r,t in tests) and (m,p,k) not in done]
    assert len(left)==108
    return left


def divisors(n,primes,limit=LIMIT,maximal=True):
    vals=[1]
    for p in primes:
        if n%p:
            continue
        power=1
        initial=vals[:]
        while n%p==0:
            power*=p
            n//=p
            vals.extend(v*power for v in initial if v*power<=limit)
    assert len(vals)==len(set(vals))
    if not maximal:
        return n,sorted(vals[1:])
    return n,[d for d in vals if d>1 and not any(u>d and u%d==0 for u in vals)]


def inputs(allowed,limit=LIMIT,maximal=True):
    assert sorted(set(allowed))==allowed
    assert all(2<=p<=limit and all(p%d for d in range(2,isqrt(p)+1)) for p in allowed)
    rows=[]
    rem=1
    for m,p,k in survivors():
        # All factors of m are <= 101. Divide n down to 1 as a check.
        factors=[s for s in range(2,102) if all(s%d for d in range(2,s))]
        z,ds=divisors(m*p**k,factors,limit,maximal)
        assert z==1 and ds
        r,es=divisors(m*p**k-1,allowed,limit,maximal)
        assert r>=1 and es
        rem*=r
        rows.append((m,p,k,ds,es))
    return rows,rem


def generate():
    import sympy
    primes=set()
    for name in ('tail-front-50000000','tail-rest','tail-tip'):
        for _,_,_,e in json.loads((WORK/(name+'.json')).read_text()):
            primes.update(sympy.factorint(e))
    primes=sorted(primes)
    rows,_=inputs(primes)
    need={v for m,p,k,ds,es in rows for v in ds+es if v<=500*B}
    small=lookup(need)
    data=dict(primes=primes,small={str(i):hex(small[i]) for i in sorted(need)})
    if not CERT.exists():
        with CERT.open('x',encoding='ascii',newline='') as f:
            json.dump(data,f,indent=1)
            f.write('\n')
    assert json.loads(CERT.read_text())==data


def sieve(rem,until,limit=LIMIT):
    """Exact trial division via gcd against batches of distinct primes."""
    check_memory(GIB)
    top=isqrt(limit)
    marked=bytearray(top+1)
    ps=[]
    for j in range(2,top+1):
        if not marked[j]:
            ps.append(j)
            marked[j*j::j]=bytes([1])*max(0,1+(top-j*j)//j)
    start=monotonic()
    count=0
    for i,low in enumerate(range(2,limit+1,5000000)):
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
        high=min(limit,low+4999999)
        marks=bytearray([1])*(high-low+1)
        for p in ps:
            if p*p>high:
                break
            j=max(p*p-low,-low%p)
            if j<len(marks):
                marks[j::p]=bytes(1+(len(marks)-1-j)//p)
        batch=[low+j for j,ok in enumerate(marks) if ok]
        count+=len(batch)
        for j in range(0,len(batch),2048):
            a=batch[j:j+2048]
            while len(a)>16:
                a=[prod(a[t:t+8]) for t in range(0,len(a),8)]
            assert gcd(prod(a),rem)==1
        if i%20==0 or high==limit:
            print('Through',high,count,'primes wall',round(monotonic()-start,2),flush=True)
    return count


def test(mode):
    if mode=='write':
        generate()
    data=json.loads(CERT.read_text())
    rows,rem=inputs(data['primes'])
    terms=earlier()
    small={int(i):int(x,16) for i,x in data['small'].items()}
    assert all(1<j<=500*B for j in small)
    if mode=='write':
        regen=lookup(small)
        assert all(regen[j]==x for j,x in small.items())
    terms.update(small)
    complete=mode in ('check','full')
    if complete:
        x=terms[TIP]=int(json.loads((HERE/'front-tip.json').read_text())[str(TIP)],16)
        assert x>0 and x%5==0 and terms[11*101**4]%5==0
        assert (1067*101**70-1)%TIP==0 and pow(101,352723653,TIP)==1
        assert TIP==2*705447307 and all(705447307%i for i in range(2,isqrt(705447307)+1))
    bad=[]
    for m,p,k,ds,es in rows:
        for d in ds:
            for e in es:
                if e==TIP and mode in ('write','sieve'):
                    continue
                if e==TIP:
                    assert (m,p,k)==(1067,101,70)
                    assert d<TIP and gcd(terms[d],3)==gcd(terms[d],terms[TIP//2])==1
                assert terms[d]>0 and terms[e]>0
                z=gcd(terms[d],terms[e])
                if z!=1:
                    bad.append((m,p,k,d,e,z))
    if complete:
        assert sorted(bad)==[(1067,101,70,1099331167,TIP,156228655),
                             (1067,101,70,1144664411,TIP,5387195)]
    else:
        assert not bad
    print('Residual product bits',rem.bit_length(),'cases',len(rows),'pairs',
          sum(len(ds)*len(es) for _,_,_,ds,es in rows),'exceptions',bad,flush=True)
    if mode in ('sieve','full'):
        count=sieve(rem,datetime.fromisoformat(argv[2]))
        assert count==72746024
        print('Total',count,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('sieve','write','check','full')
    test(argv[1])
