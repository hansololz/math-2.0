"""Crossed-divisor checks on the small exponents in six families.
Candidate divisors come from direct GPU multiplication. Independent
completeness uses a CPU prime sieve against the stripped remainders.
"""
from collections import Counter
from datetime import datetime
from math import gcd, isqrt
from sys import argv
import json

from bridge_periods import sources
from front_limit import sieve, divisors
from front_terms import lookup
from joint97 import previous, INITIAL, get_terms, records
from joint_bound import added, guard
from order_scan import prior
from outer_limit import maximal,CAP,HERE
from stream_records import WORK

PRIMES=HERE/'cutoff97-primes.json'
SMALL=HERE/'cutoff97-small.json'
UPPER=HERE/'cutoff97-upper.json'


def put(dest,data):
    if not dest.exists():
        with dest.open('x',encoding='ascii',newline='') as f:
            json.dump(data,f,indent=1)
            f.write('\n')
    assert json.loads(dest.read_text())==data


def cases():
    old=previous()
    for row in records('joint97-50000-5000000'):
        m,p,r,t,d,e,k=map(int,row.values())
        old[m,p].add((r,t))
    for p in [2,59]:
        old[1,p]={(0,t) for t in prior(p)}
    for row in records('bridge-orders'):
        old[1,int(row['p'])].add((0,int(row['t'])))
    initial={**INITIAL,(1,2):41,(1,59):13}
    rows=[]
    for key,bans in old.items():
        m,p=key
        ks=[k for k in range(initial[key],101) if all(k%t!=r for r,t in bans)]
        assert min(ks)==initial[key]
        print(key,len(ks),ks,flush=True)
        rows.extend((p,k,m) for k in ks)
    return sorted(rows)


def find(rows):
    from mixed_tail import find
    from check14243 import split
    pairs=find(rows,CAP,2097152,32768)
    primes=set()
    for i,e in pairs:
        p,k,m=rows[i]
        assert 1<e<=CAP and m*pow(p,k,e)%e==1
        primes.update(split(e))
    primes=sorted(primes)
    put(PRIMES,primes)
    expected={(i,e) for i,(p,k,m) in enumerate(rows)
              for e in divisors(m*p**k-1,primes,CAP,False)[1]}
    assert len(pairs)==len(expected) and set(pairs)==expected
    print('Positive divisors',len(pairs),'primes',len(primes),flush=True)


def lists(rows):
    ps=json.loads(PRIMES.read_text())
    assert ps==sorted(set(ps))
    assert all(2<=p<=CAP and all(p%i for i in range(2,isqrt(p)+1)) for p in ps)
    rem=1
    ins=[]
    for p,k,m in rows:
        n=m*p**k
        left,ds=divisors(n,sorted({m,p}-{1}),CAP,False)
        right,es=divisors(n-1,ps,CAP,False)
        assert left==1 and all(n%d==0 for d in ds) and all((n-1)%e==0 for e in es)
        rem*=right
        ins.append((m,p,k,ds,es))
    print('Remaining product bits',rem.bit_length(),flush=True)
    return ins,rem


def operands(ins,mode,use_upper=True):
    a=get_terms()
    a[2**31]=sources()[2]
    assert a[59**5]==sources()[59]
    for m,p,k,ds,es in ins:
        assert all(any(h%d==0 for h in a if h in ds) for d in ds)
    wanted={x for m,p,k,ds,es in ins for x in es if x<=50000000}
    if mode in ('small','table'):
        blob=lookup(wanted)
        put(SMALL,{str(i):hex(blob[i]) for i in sorted(wanted)})
    data={int(i):int(x,16) for i,x in json.loads(SMALL.read_text()).items()}
    assert data.keys()==wanted and all(data[i]==a[i] for i in data if i in a)
    a.update(data)
    extra=HERE/'adjacent-3024.json'
    if use_upper and extra.exists():
        n=67*45138343
        v=int(json.loads(extra.read_text())['terms'][str(n)],16)
        assert v>0 and (23*73**62-1)%n==0
        a[n]=v
    if use_upper and UPPER.exists():
        other={int(i):int(x,16) for i,x in json.loads(UPPER.read_text()).items()}
        assert all(50000000<i<=CAP and x>1 for i,x in other.items())
        assert all(other[i]==a[i] for i in other if i in a)
        a.update(other)
    return a


def report(ins,a):
    cuts=Counter()
    hits=[]
    need=set()
    total=0
    for m,p,k,ds,es in ins:
        left=maximal([d for d in ds if d in a])
        right=maximal([e for e in es if e in a])
        total+=len(left)*len(right)
        missing=[e for e in es if not any(v%e==0 for v in right)]
        lim=min(missing+[CAP+1])
        assert all(any(v%d==0 for v in left) for d in ds)
        good=[(d,e,gcd(a[d],a[e])) for d in left for e in right if gcd(a[d],a[e])>1]
        if good:
            hits.append((m,p,k,good))
        else:
            cuts[lim]+=1
            need.update(missing)
    print('Pairs',total,'hits',hits,flush=True)
    print('Missing first or cap+1',sorted(cuts.items()),flush=True)
    print('All needed',len(need),sorted(need),flush=True)
    return need


if __name__=='__main__':
    assert __debug__
    mode=argv[1]
    assert mode in ('find','full','small','table','check')
    added.until=datetime.fromisoformat(argv[2])
    guard()
    rows=cases()
    if mode=='find':
        find(rows)
    ins,rem=lists(rows)
    if mode=='full':
        assert sieve(rem,added.until,CAP)==203280221
    elif mode!='find':
        report(ins,operands(ins,mode))
