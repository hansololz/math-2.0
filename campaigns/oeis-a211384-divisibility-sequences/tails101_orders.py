"""Get optional single-exponent witnesses once 101 is required.
Lookup terms from the first full block and the larger checked records.
The checker uses the literal recurrence instead for the small operands.
"""
from collections import defaultdict
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
from time import monotonic
import json

from check_tails101 import CASES,LARGE
from memory_guard import GIB,check_memory
from mixed_orders import order,logs,smallest_factors
from stream_records import WORK,HERE,B,records
from wide import CACHE,value

MOD=332640


def search(until):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-progression').exists():
            raise TimeoutError
    guard()
    start=monotonic()
    data=(CACHE/'00000.bin').read_bytes()
    assert sha256(data).hexdigest()==records('verification')[0]['sha256']
    terms={n:value(data,n) for n in range(2,B+1)}
    terms.update({int(n):int(v,16) for n,v in json.loads(LARGE.read_text()).items()})
    n=59**3*101**2
    terms[n]=int(json.loads((HERE/'pair101-records.json').read_text())['terms'][str(n)],16)
    inputs=defaultdict(dict)
    for (m,p),k in CASES.items():
        if m==1587:
            continue
        ds=[]
        for d in sorted((v for v in terms if m*p**k%v==0),reverse=True):
            if all(u%d for u in ds):
                ds.append(d)
        inputs[p][m]=ds
    spf=smallest_factors(B)
    allowed=set()
    for t in range(1,B+1):
        q=t//gcd(t,MOD)
        if not spf[q]:
            allowed.add(t)
        elif q<=251:
            p=spf[q]
            while q%p==0:
                q//=p
            if q==1:
                allowed.add(t)
    result={}
    for e in range(2,B+1):
        if e%1000==0:
            guard()
        for p,ms in inputs.items():
            if e%p==0:
                continue
            t=order(p,e,spf)
            if t not in allowed:
                continue
            maybe=[m for m in ms if pow(m,t,e)==1]
            if not maybe:
                continue
            for m,r in logs(p,e,t,maybe):
                key=m,p,r,t
                if key in result:
                    continue
                for d in ms[m]:
                    if gcd(terms[e],terms[d])>1:
                        result[key]=d,e
                        break
        if e%10000==0:
            print('Through',e,len(result),monotonic()-start,flush=True)
    seen=defaultdict(set)
    divisors={}
    rows=[]
    for m,p,r,t in sorted(result,key=lambda x:(x[3],x[1],x[0],x[2])):
        if t not in divisors:
            divisors[t]=[d for j in range(1,isqrt(t)+1) if t%j==0 for d in (j,t//j)]
        if any(r%d in seen.get((m,p,d),()) for d in divisors[t]):
            continue
        seen[m,p,t].add(r)
        d,e=result[m,p,r,t]
        rows.append((m,p,d,e,r,t))
    text='m,p,d,e,r,t\n'+''.join(','.join(map(str,r))+'\n' for r in rows)
    dest=WORK/'tails101-orders.csv'
    if not dest.exists():
        with dest.open('x',encoding='ascii',newline='') as f:
            f.write(text)
    assert dest.read_text()==text
    print('Done',len(rows),monotonic()-start,flush=True)


if __name__=='__main__':
    assert __debug__
    search(datetime.fromisoformat(argv[1]))
