"""Propagate two seeds to 2^31 or 73^5 with distinct exact algorithms.

The upper seed is provisional until checked against binary_filter.py.
The suffix is also provisional until the simulated terms coincide.
Use the two new DLLs described in reproduce.md. Both paths read the
same authenticated cofactor terms. No new prefix is implied.
"""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import datetime
from hashlib import sha256
from math import gcd
from struct import unpack_from
from sys import argv, byteorder
from time import monotonic, process_time
import ctypes as ct
import json

from binary_filter import archive, PS, N, B, WORK, UTC, END, lines, U, P
from memory_guard import check_memory, GIB
from twin import Lower, LEDGER, OUT
from wide import address, elapsed, reblock, term, value

FIRST=21319
BOUND=38861
GOAL=38830
FILE=WORK/'bridge.jsonl'
CAP=4*(B+1)+5300*B
POINTS=(N-2,N-1,N,N+1)


@dataclass(frozen=True)
class Plan:
    first: int
    stop: int
    goal: int
    file: object
    points: tuple

    @property
    def bound(self):
        return self.goal+31


BINARY=Plan(FIRST,END,GOAL,FILE,POINTS)
FIFTH=Plan(20410,(73**5+B-1)//B,37810,WORK/'fifth.jsonl',
           tuple(73**5+j for j in (-2,-1,0,1)))
MIXED_INDEX=59*73**4
MIXED=Plan(16700,(MIXED_INDEX+B-1)//B,34590,WORK/'mixed59.jsonl',
           tuple(MIXED_INDEX+j for j in (-2,-1,0,1)))
PAIR_INDEX=59**3*101**2
PAIR=Plan(FIFTH.stop,(PAIR_INDEX+B-1)//B,0,WORK/'pair101.jsonl',
          tuple(PAIR_INDEX+j for j in (-2,-1,0,1)))
PLANS={'bridge':BINARY,'fifth':FIFTH,'mixed59':MIXED,'pair101':PAIR}


def digest(x):
    return sha256(x).hexdigest()


class Prefix(Lower):
    def deps(self,i):
        assert 0<=i<END
        # For i <= 21474 and p >= 43 the input is among the first 500.
        return {i//p for p in PS[:13] if i//p>=500}

    def __init__(self,rows,guard,stop):
        assert PS[12]==41 and PS[13]==43
        extra=list(lines(LEDGER))+[r for r,_ in lines(OUT)]
        super().__init__(stop,guard,extra_rows=extra,library='wide2148.dll')
        assert len(self.old)==len(rows)==10740
        assert all(r['sha256']==rows[i]['sha256'] and r['end']==(i+1)*B
                   for i,r in enumerate(self.old[500:],500))
        assert self.s[-1]==2


class Reverse:
    def __init__(self,library='auditstream2148.dll',primes=PS,capacity=CAP):
        self.capacity=capacity
        self.lib=ct.CDLL(str(WORK/library))
        self.lib.review.argtypes=[U,P,P,U,P,U,P,P,ct.c_size_t,P,ct.c_size_t,P]
        self.ps=(U*len(primes))(*primes)
        self.work=(U*(12*B))()
        self.events=(U*(B+4))()

    def run(self,i,view,seed):
        check_memory(self.capacity)
        data=bytearray(self.capacity)
        ptr,sz=view.views
        assert self.ps[-1]**2>(i+1)*B
        status=self.lib.review(i,ptr,sz,len(ptr),self.ps,len(self.ps),self.work,
                               seed,len(seed),address(data),self.capacity,self.events)
        if status:
            raise ArithmeticError(('review',status,i))
        length=memoryview(data).cast('I')[B]
        assert 4*(B+1)<length<=self.capacity
        raw=memoryview(data)[:length]
        p,s,n,resets=self.events[:4]
        assert i*B<n<=(i+1)*B
        prev=int.from_bytes(seed,'little') if n==i*B+1 else value(raw,n-1)
        gap=value(raw,n)-prev
        assert gap>1
        rec=dict(end=(i+1)*B,primes=p,squares_tested=s,min_index=n,min_gap=hex(gap),
                 resets=resets,sha256=digest(raw),last=term(raw,(i+1)*B).hex(),
                 seed=digest(seed))
        return raw,rec


def check_pair(i,lower,upper,r,a,prior_equal,plan=BINARY):
    assert r['primes']==a['primes'] and r['squares_tested']==a['squares_tested']
    assert r['end']==a['end']==(i+1)*B
    if r['jumps'] or r['powers']:
        raise ArithmeticError(('investigate simulated hits',r['jumps'],r['powers']))
    if prior_equal:
        for k in a:
            assert r[k]==a[k],(i,k)
        meet=i*B+1
    elif r['last']==a['last']:
        # Equality is absorbing, so find the first agreement in this block.
        lo,hi=i*B,(i+1)*B
        while hi-lo>1:
            j=(lo+hi)//2
            if value(lower,j)==value(upper,j):
                hi=j
            else:
                lo=j
        meet=hi
        assert value(lower,meet)==value(upper,meet)
        if meet>i*B+1:
            assert value(lower,meet-1)<value(upper,meet-1)
        # Compare from the meeting point, ignoring different offsets.
        base=(meet-1)%B
        # Only the offset table is word-aligned. Term bytes need not be.
        left=unpack_from('<I',lower,4*base)[0]
        right=unpack_from('<I',upper,4*base)[0]
        assert digest(lower[left:])==digest(upper[right:])
    else:
        assert value(lower,r['end'])<value(upper,a['end'])
        meet=0
    special={}
    for n in plan.points:
        if i*B<n<=(i+1)*B:
            assert meet and meet<=n and value(lower,n)==value(upper,n)
            special[str(n)]=hex(value(lower,n))
    return dict(i=i,direct=r,reverse=a,meet=meet,special=special)


def seeds(rows,plan=BINARY):
    if plan==PAIR:
        from stream_records import HERE
        doc=json.loads((HERE/'fifth-records.json').read_text())
        last=doc['blocks'][-1]
        row=list(lines(FIFTH.file))[-1]
        assert row['i']==last[0]==PAIR.first-1
        assert row['direct']['last']==row['reverse']['last']
        term=bytes.fromhex(row['direct']['last'])
        assert digest(term)==last[4]==last[6]
        return term,term
    v=list(lines(OUT))[-1][0]
    low=bytes.fromhex(v['last'])
    assert digest(low)==rows[-1]['last'] and v['end']==10740*B
    return low,(1<<plan.bound).to_bytes(plan.bound//8+1,'little')


def resume(rows,plan=BINARY):
    x,y=seeds(rows,plan)
    start=plan.first
    if plan.file.exists():
        for row in lines(plan.file):
            assert row['i']==start
            r,a=row['direct'],row['reverse']
            assert r['seed']==digest(x) and a['seed']==digest(y)
            if x==y:
                assert all(r[k]==a[k] for k in a)
            x,y=bytes.fromhex(r['last']),bytes.fromhex(a['last'])
            assert bool(row['meet'])==(x==y)
            start+=1
        assert plan.file.read_bytes().endswith(b'\n')
    return start,x,y


def main(mode,deadline):
    assert __debug__ and byteorder=='little' and (mode=='pilot' or mode in PLANS)
    plan=PLANS.get(mode,BINARY)
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    rows,_=archive()
    if mode=='pilot':
        first,stop=10738,10740
        x=y=bytes.fromhex(list(lines(OUT))[-3][0]['last'])
        assert digest(x)==rows[first]['seed']
    else:
        first,x,y=resume(rows,plan)
        stop=plan.stop
        if first==stop:
            print('Done previously',first)
            return
    z=Prefix(rows,guard,stop)
    rev=Reverse()
    print('Prefix ready',mode,first,'equal',x==y,elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as helper, ThreadPoolExecutor(1) as other:
        for i in range(first,stop):
            guard()
            view=z.ready(i,helper)
            guard()
            job=other.submit(rev.run,i,view,y)
            lower,r=reblock(z.lib,i,view.views,z.s,x,1,CAP)
            r['seed']=digest(x)
            upper,a=job.result()
            entry=check_pair(i,lower,upper,r,a,x==y,plan)
            del lower,upper,job,view
            if mode=='pilot':
                assert r['sha256']==rows[i]['sha256'] and r['seed']==rows[i]['seed']
                assert digest(bytes.fromhex(r['last']))==rows[i]['last']
            else:
                with plan.file.open('a',encoding='ascii',newline='') as f:
                    f.write(json.dumps(entry,separators=(',',':'))+'\n')
            x,y=bytes.fromhex(r['last']),bytes.fromhex(a['last'])
            print(datetime.now(UTC).isoformat(timespec='seconds'),mode,r['end'],r['bits'],
                  int.from_bytes(y,'little').bit_length(),'meeting',entry['meet'],
                  'resets',a['resets'],elapsed(start,cpu),flush=True)
    if mode=='bridge':
        from stream_records import HERE
        a2=int(entry['special'][str(N)],16)
        factors=json.loads((HERE/'binary.json').read_text())
        print('Provisional gcds',[(p,gcd(a2,int(factors[str(p)],16))) for p in (13367,164511353)])
    if mode=='fifth':
        x=int(entry['special'][str(73**5)],16)
        print('Provisional 73^5 residue modulo 72',x%72)
    if mode=='pair101':
        x=int(entry['special'][str(PAIR_INDEX)],16)
        print('Provisional 101 pair residue modulo 72',x%72)
    if mode=='mixed59':
        x=int(entry['special'][str(MIXED_INDEX)],16)
        print('Provisional mixed residue modulo 72',x%72)
    print('Done',mode,stop,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    main(argv[1],datetime.fromisoformat(argv[2]))
