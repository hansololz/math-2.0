"""Extend the two exact passes together after the 537M stream.

The two factorization and rounding algorithms read the same authenticated
operands. A block is committed only after both have agreed. Time cutoff
or a .local/a211384-dec16/pause-twin file requests a cooperative stop.
Run a historical interval with pilot, or use extend after stream_records.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd
from sys import argv, byteorder
from time import monotonic, process_time
import json

from auditstream import Review
from check_records import records
from memory_guard import check_memory, GIB
from stream import Operands, B, WORK, LEDGER, START, MAX, TARGETS, prime_powers
from stream_records import lines
from wide import convert, reblock, elapsed, value, DATA

LIMIT=10740
OUT=WORK/'twin.jsonl'
N=83*59**4
POINTS=tuple(sorted((*TARGETS,29**6,616318177,23*73**4,59**5,
                     N-3,N-2,N-1,N,2**30)))
UTC=timezone.utc


class Snapshot:
    def __init__(self,z,i):
        self.i=i
        self.pins=list(z.cache.values())
        self.views=tuple(type(x).from_buffer_copy(x) for x in z.views)
        self.raw=z.raw

    def prepare(self,i):
        assert self.i==i


class Lower(Operands):
    collector=None

    # For n in block i, (n/p-1)//B == i//p if p divides n.
    # This applies even when p does not divide the block length.
    # For i<10740 and p>=23, i//p<500.
    def deps(self,i):
        assert 0<=i<LIMIT
        return {i//p for p in (2,3,5,7,11,13,17,19) if i//p>=500}

    def produce(self,j):
        self.guard()
        r=self.old[j]
        if j<1343:
            check_memory(3*r['bytes'])
            packed=bytearray((DATA/f'{j:05d}.dif').read_bytes())
            assert sha256(packed).hexdigest()==r['delta']
            buf=convert(self.lib,packed,bytearray(r['bytes']),False)
            assert sha256(buf).hexdigest()==r['sha256']
        else:
            seed=bytes.fromhex(self.old[j-1]['last'])
            buf,row=reblock(self.lib,j,self.views,self.s,seed,0,r['bytes'])
            assert all(row[k]==r[k] for k in row)
        assert r['end']==(j+1)*B and len(buf)==r['bytes']
        if self.collector is not None:
            self.collector.save(j,buf,r['sha256'])
        return buf

    def ready(self,i,helper):
        self.guard()
        todo=self.deps(i)
        need=set()
        while todo:
            j=todo.pop()
            if j not in need:
                need.add(j)
                if j>=1343:
                    todo.update(self.deps(j))
        ptr,sizes=self.views
        for j in self.cache.keys()-need:
            del self.cache[j]
            ptr[j]=None
            sizes[j]=0
        missing=need-self.cache.keys()
        while missing:
            now=sorted((j for j in missing if j<1343 or
                        self.deps(j).isdisjoint(missing)),reverse=True)
            assert now
            # No changes to pointers until both readers finish.
            for t in range(0,len(now),2):
                js=now[t:t+2]
                future=helper.submit(self.produce,js[1]) if len(js)==2 else None
                batch=[self.produce(js[0])]
                if future is not None:
                    batch.append(future.result())
                for j,buf in zip(js,batch,strict=True):
                    self.cache[j]=buf
                    self.bind(j,buf)
                    missing.remove(j)
        return Snapshot(self,i)


def direct(z,i,view,seed,powers,points=POINTS):
    view.prepare(i)
    capacity=(len(seed)+500)*B+4*(B+1)
    raw,r=reblock(z.lib,i,view.views,z.s,seed,1,capacity)
    assert r['squares_tested']==sum(j==2 for _,j in powers[i])
    if r['jumps'] or r['powers']:
        raise ArithmeticError(('Check hits before continuing',r['jumps'],r['powers']))
    r['families']=[[p,j,gcd(value(z.raw[0],p-1),value(raw,p**j))]
                   for p,j in powers[i]]
    r['special']={str(n):hex(value(raw,n)) for n in points if i*B<n<=(i+1)*B}
    if z.collector is not None:
        z.collector.save(i,raw,r['sha256'])
    return r


def second(reviewer,i,view,seed,r):
    reviewer.z=view
    try:
        out,_,_=reviewer.block(i,seed,r)
        return out
    finally:
        reviewer.z=None


def finish(pair,stage,start,cpu):
    if pair is None:
        return
    r,job=pair
    audit=job.result()
    assert audit['end']==r['end'] and audit['sha256']==r['sha256']
    if stage=='extend':
        with OUT.open('a',encoding='ascii',newline='') as f:
            f.write(json.dumps([r,audit],separators=(',',':'))+'\n')
    print(datetime.now(UTC).isoformat(timespec='seconds'),stage,r['end'],r['bits'],
          r['gap_bits'],r['families'],list(r['special']),elapsed(start,cpu),flush=True)


def main(stage,first,stop,deadline):
    if not __debug__ or byteorder!='little' or stage not in ('pilot','extend'):
        raise ValueError('Require assertions, little endian, pilot or extend')
    start,cpu=monotonic(),process_time()

    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-twin').exists():
            raise TimeoutError

    guard()
    prev=list(lines(LEDGER))
    assert all(r['end']==(i+1)*B for i,r in enumerate(prev,START))
    assert START<first<stop<=LIMIT and (stop+1)//2<=START+len(prev)
    if stage=='pilot':
        assert stop<=START+len(prev)
    else:
        assert first==MAX and START+len(prev)==MAX
        for r,arch in zip(prev,records('stream'),strict=True):
            assert r['sha256']==arch['sha256']
            assert sha256(bytes.fromhex(r['last'])).hexdigest()==arch['last']
    seed=bytes.fromhex(prev[first-1-START]['last'])
    if stage=='extend' and OUT.exists():
        with OUT.open('rb') as f:
            for s in f:
                assert s.endswith(b'\n'), 'check interrupted ledger'
                r,a=json.loads(s)
                assert r['end']==a['end']==(first+1)*B and r['sha256']==a['sha256']
                assert sha256(seed).hexdigest()==a['seed']
                seed=bytes.fromhex(r['last'])
                assert sha256(seed).hexdigest()==a['last']
                first+=1
        assert first<=stop
        if first==stop:
            print('Already checked',stop*B)
            return
    z=Lower(stop,guard,extra_rows=prev,library='wide1074.dll')
    if stage=='extend':
        from sparse_three import Collector
        z.collector=Collector()
    rev=Review(guard,maximum=stop,library='auditstream1074.dll',targets=POINTS,operands=z)
    powers=prime_powers(stop*B)
    print('Prefix ready',stage,first,elapsed(start,cpu),flush=True)
    pair=None
    with ThreadPoolExecutor(1) as helper, ThreadPoolExecutor(1) as prep, ThreadPoolExecutor(1) as check:
        pending=prep.submit(z.ready,first,helper)
        for i in range(first,stop):
            guard()
            view=pending.result()
            pending=prep.submit(z.ready,i+1,helper) if i+1<stop else None
            r=direct(z,i,view,seed,powers)
            if stage=='pilot':
                assert r==prev[i-START]
            finish(pair,stage,start,cpu)
            pair=r,check.submit(second,rev,i,view,seed,r)
            seed=bytes.fromhex(r['last'])
        finish(pair,stage,start,cpu)
    print('Done',stage,stop*B,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    main(argv[1],int(argv[2]),int(argv[3]),datetime.fromisoformat(argv[4]))
