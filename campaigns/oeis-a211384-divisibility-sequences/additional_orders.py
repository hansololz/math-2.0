"""Search for new progression witnesses for m * 73^k using A(m * 73^4).

The archived progression checks need no order minimality. Use the
checker in check_additional.py to verify the sufficient conditions.
"""
from collections import defaultdict
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv
import json

from mixed_orders import M,order,logs,smallest_factors,prime
from stream_records import HERE,WORK,B,records
from memory_guard import check_memory
from special_records import collect
from wide import CACHE,value

LIMIT=10**6
OUT=HERE/'additional-orders.csv'


def run(until,pilot):
    # Use only m=11,17,23. The relevant terms in the pilot are all
    # available after the 653.2M block has been paired.
    check_memory()
    data=collect(None) if pilot else json.loads((HERE/'special.json').read_text())
    raw=data['values']|json.loads((HERE/'smooth-upper.json').read_text())
    terms={m:int(raw[str(m*73**4)],16) for m in (11,17,23)}
    used=defaultdict(set)
    for row in records('mixed-orders'):
        m,p,t,r=[int(row[key]) for key in ('m','p','t','r')]
        if p==73 and m in terms:
            used[m,t].add(r)
    archive=records('verification')
    spf=smallest_factors(LIMIT)
    found={}
    for i in range(LIMIT//B):
        check_memory()
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==archive[i]['sha256']
        for e in range(max(2,i*B+1),(i+1)*B+1):
            if e%1000==0 and (datetime.now(timezone.utc)>=until or (WORK/'pause-orders').exists()):
                raise TimeoutError
            if e%73==0:
                continue
            t=order(73,e,spf)
            if t>20000:
                continue
            q=t//gcd(t,M)
            if q>1 and (q>251 or M%q==0 or not prime(q)):
                continue
            available=[m for m in terms if e%m and pow(m,t,e)==1]
            if not available:
                continue
            x=None
            for m,r in logs(73,e,t,available):
                if (m,r,t) in found or r in used[m,t]:
                    continue
                if any(r%u in used[m,u] for h in range(1,isqrt(t)+1)
                       if t%h==0 for u in (h,t//h)):
                    continue
                if x is None:
                    x=value(buf,e)
                if gcd(terms[m],x)>1:
                    assert m*pow(73,r,e)%e==1
                    found[m,r,t]=e
        print('Through',(i+1)*B,'candidates',len(found),flush=True)
    rows=[]
    for m,r,t in sorted(found,key=lambda key:(key[2],key[0],key[1])):
        if any(r%u in used[m,u] for h in range(1,isqrt(t)+1)
               if t%h==0 for u in (h,t//h)):
            continue
        used[m,t].add(r)
        rows.append((m,73,m*73**4,found[m,r,t],r,t))
    print('Retained',len(rows),'first',rows[:8])
    return 'm,p,d,e,r,t\n'+''.join(','.join(map(str,row))+'\n' for row in rows)


if __name__=='__main__':
    if not __debug__ or len(argv)<2 or argv[2:] not in ([],['--pilot'],['--write']):
        raise ValueError('Use a UTC deadline, optionally --write or --pilot')
    trial=argv[2:]==['--pilot']
    result=run(datetime.fromisoformat(argv[1]),trial)
    if argv[2:]==['--write'] and not OUT.exists():
        with OUT.open('x',encoding='ascii',newline='') as dst:
            dst.write(result)
    if not trial:
        assert OUT.read_text()==result
    else:
        (WORK/'pilot-additional.csv').write_text(result,encoding='ascii',newline='')
