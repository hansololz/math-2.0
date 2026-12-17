"""Generate optional mixed-period witnesses using only the first 50M
predecessor terms. Screen candidate periods on the GPU. No negative
conclusion depends on the search. CPU controls use trial factorizations.
"""
from collections import defaultdict
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, isqrt, prod
from itertools import groupby
from heapq import merge
from mmap import mmap, ACCESS_READ
import re
from time import monotonic
from sys import argv
import ctypes as ct
import json

from mixed_orders import logs
from memory_guard import GIB, check_memory
from order_scan import Device,U,S,primes_to,control,HERE,WORK,address,records
from wide import B,CACHE,value

BASES={73:(11,17,23,59),59:(83,)}
N=500*B
LIMIT=500000
TILE=10*B
SAMPLE=32768
MOD=332640


def possible(p,e,primes):
    t=control(e,p,primes)
    if not 0<t<=LIMIT:
        return 0
    q=t//gcd(t,MOD)
    if q>1:
        f=next((a for a in primes if q%a==0),q)
        if q>251 and q!=f:
            return 0
        while q%f==0:
            q//=f
        if q!=1:
            return 0
    return t if any(pow(m,t,e)==1 for m in BASES[p]) else 0


def candidates(guard):
    s=monotonic()
    primes=primes_to(isqrt(N)+100)
    ps=(U*len(primes))(*primes)
    gpu=Device()
    try:
        free,total=S(),S()
        def check():
            guard()
            gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(total))
            if free.value<3*GIB:
                raise MemoryError
        check()
        strike=gpu.build((HERE/'binary_bounds.cu').read_text(encoding='ascii'),'strike')
        src='\n'.join((HERE/f).read_text(encoding='ascii') for f in
                      ('order_scan.cu','progression_search.cu'))
        kernel=gpu.build(src,'possible')
        sieve=gpu.alloc(4*(N//2+1))
        pp=gpu.alloc(ct.sizeof(ps))
        out=gpu.alloc(4*TILE)
        gpu.call('cuMemcpyHtoD_v2',pp,ps,S(ct.sizeof(ps)))
        gpu.call('cuMemsetD32_v2',sieve,U(0xffffffff),S(N//2+1))
        for lo in range(0,N//2,1<<24):
            for size,a,b in ((128,1,65),(2,65,len(primes))):
                gpu.launch(strike,(size,b-a,1),[sieve,pp,U(a),U(lo),U(min(N//2,lo+(1<<24)))])
        buf=bytearray(4*TILE)
        start=monotonic()
        def run(p,low,n):
            gpu.launch(kernel,((n+255)//256,1,1),[sieve,U(p),U(low),U(n),U(LIMIT),out])
            gpu.call('cuMemcpyDtoH_v2',ct.c_void_p(address(buf)),out,S(4*n))
            return memoryview(buf).cast('I')[:n]
        cpu=dev=0
        for p in BASES:
            for low in (1,N-SAMPLE+1):
                check()
                ts=monotonic()
                vals=run(p,low,SAMPLE)
                tm=monotonic()
                expected=[possible(p,e,primes) for e in range(low,low+SAMPLE)]
                cpu+=monotonic()-tm
                dev+=tm-ts
                assert list(vals)==expected
        print('Controls',4*SAMPLE,'setup',start-s,'CPU',cpu,'device and copies',dev,flush=True)
        assert dev+(start-s)*2*SAMPLE/N<cpu
        for p in BASES:
            dest=WORK/f'progression-{p}.json'
            rows=[]
            for low in range(1,N+1,TILE):
                check()
                v=run(p,low,TILE)
                rows.extend([low+i,t] for i,t in enumerate(v) if t)
            print(p,len(rows),'candidate orders',monotonic()-s,flush=True)
            if not dest.exists():
                with dest.open('x',encoding='ascii') as f:
                    json.dump(rows,f,separators=(',',':'))
            assert json.loads(dest.read_text())==rows
    finally:
        gpu.close()


def proposals(p):
    # Read the large, ordered arrays incrementally without a list of tuples.
    with (WORK/f'progression-{p}.json').open('rb') as f, mmap(f.fileno(),0,access=ACCESS_READ) as buf:
        prev=0
        for m in re.finditer(rb'\[(\d+),(\d+)\]',buf):
            e,t=map(int,m.groups())
            assert prev<e<=N and 1<=t<=LIMIT
            prev=e
            yield (e-1)//B,e,p,t


def test(guard):
    start=monotonic()
    known=defaultdict(set)
    skip={m:bytearray(N+1) for ms in BASES.values() for m in ms}
    for name in ('mixed-orders','additional-orders','lift-orders','lift-83'):
        for row in records(name):
            m,r,t=map(int,(row['m'],row['r'],row['t']))
            known[m,t].add(r)
            if m in skip:
                e=int(row['e'])
                skip[m][e::e]=bytes([1])*(N//e)
    divisors={}
    def covered(m,r,t):
        if t not in divisors:
            divisors[t]=[d for i in range(1,isqrt(t)+1) if t%i==0 for d in (i,t//i)]
        return any(r%d in known.get((m,d),()) for d in divisors[t])
    vals=json.loads((HERE/'special.json').read_text())['values']
    vals.update(json.loads((HERE/'smooth-upper.json').read_text()))
    vals.update(json.loads((HERE/'fifth-records.json').read_text())['terms'])
    inputs={}
    extra=59*73**3
    j=(extra-1)//B
    buf=(CACHE/f'{j:05d}.bin').read_bytes()
    assert sha256(buf).hexdigest()==records('verification')[j]['sha256']
    vals[str(extra)]=hex(value(buf,extra))
    del buf
    ps=primes_to(5000)
    for p,ms in BASES.items():
        for m in ms:
            j=3 if m==59 else 4
            inputs[m]={n:prod(q for q in ps if int(vals[str(n)],16)%q==0)
                       for n in (p**5,m*p**j)}
    # These two shortcuts can miss witnesses but can never certify one.
    # Skip multiples of existing predecessor divisors for this row, and
    # seek common factors up to 5000. Verify every selected witness later.
    print('Prefix ready',monotonic()-start,flush=True)
    got={}
    expected=records('verification')
    events=merge(*(proposals(p) for p in BASES))
    for i,items in groupby(events,key=lambda x:x[0]):
        guard()
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==expected[i]['sha256']
        for _,e,p,t in items:
            ms=[m for m in BASES[p] if not skip[m][e] and pow(m,t,e)==1]
            if not ms:
                continue
            y=value(buf,e)
            hits={}
            for m in ms:
                for d,x in inputs[m].items():
                    g=gcd(x,y)
                    if g>1:
                        hits[m]=d,g
                        break
            if not hits:
                continue
            for m,r in logs(p,e,t,hits):
                key=m,r,t
                if key in got or covered(m,r,t):
                    continue
                assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
                d,g=hits[m]
                got[key]=(p,d,e,g)
        del buf
        if i%10==9 or i==499:
            print('Block',i+1,'candidates',len(got),'wall',round(monotonic()-start,2),flush=True)
    rows=['m,p,d,e,r,t,g']
    for m,r,t in sorted(got,key=lambda a:(a[2],a[0],a[1])):
        if covered(m,r,t):
            continue
        known[m,t].add(r)
        p,d,e,g=got[m,r,t]
        rows.append(','.join(map(str,(m,p,d,e,r,t,g))))
    text='\n'.join(rows)+'\n'
    path=WORK/'progression-results.csv'
    if not path.exists():
        with path.open('x',encoding='ascii',newline='') as f:
            f.write(text)
    assert path.read_text()==text
    print('Done',len(rows)-1,monotonic()-start)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('screen','test')
    deadline=datetime.fromisoformat(argv[2])
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=deadline or (WORK/'pause-progression').exists():
            raise TimeoutError
    guard()
    (candidates if argv[1]=='screen' else test)(guard)
