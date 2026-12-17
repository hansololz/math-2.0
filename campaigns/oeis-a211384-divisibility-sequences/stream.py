"""Continue the direct jump search from 268.5M to a chosen full block.

The lower-half data above 134.3M are regenerated on demand in RAM.
Authenticate every dependency against the earlier block digests. Scratch
ledger is append-only with restart at a whole block. Use with assertions.
"""
from array import array
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd
from sys import argv
from time import monotonic,process_time
import json

from mapped_input import map_input
from memory_guard import check_memory
from check_records import records
from wide import (B,CACHE,WORK,DATA,P,U,address,convert,reblock,
                  prime_powers,wide_lib,term,value,elapsed)

START=2685
MAX=2*START
TARGETS=(502870481,2**29)
LEDGER=WORK/'stream.jsonl'
UTC=timezone.utc


class Operands:
    def __init__(self,blocks,guard,*,extra_rows=(),library='wide.dll'):
        self.guard=guard
        self.lib=wide_lib(library)
        check_memory(2 * (B * blocks + 1))
        self.s=array('H',[0])*(B*blocks+1)
        self.lib.sieve(self.s.buffer_info()[0],B*blocks)
        assert self.s.itemsize==2 and self.s[101]==0 and self.s[15]==3
        self.old=[None]*500+[json.loads(v) for v in
                              (WORK/'extended.jsonl').read_text().splitlines()]
        assert len(self.old)==START
        for i,r in enumerate(self.old[500:],500):
            assert r['end']==(i+1)*B
        for i,s in enumerate((WORK/'refill.jsonl').read_text().splitlines(),1000):
            n,digest=json.loads(s)
            assert n==self.old[i]['end']
            self.old[i]['delta']=digest
        self.old.extend(extra_rows)
        count=len(self.old)
        self.views=(P*count)(),(U*count)()
        self.raw={}
        self.cache={}
        self.expanded=self.restored=0
        for i,r in enumerate(records('verification')[:500]):
            guard()
            buf=map_input(CACHE/f'{i:05d}.bin', self.views[0], i)
            assert sha256(buf).hexdigest()==r['sha256']
            self.raw[i]=buf
            self.views[1][i]=len(buf)

    def bind(self,i,buf):
        ptr,size=self.views
        ptr[i]=address(buf)
        size[i]=len(buf)

    def deps(self,i):
        return {i//p for p in (2,3,5,7) if i//p>=500}

    def prepare(self,i):
        # p>=11 only needs indices through 50M. Child blocks have
        # i//p <=2684, hence all grandchildren are already packed.
        need=self.deps(i)
        extra={j for j in need if j>=1343}
        for j in extra:
            need.update(self.deps(j))
        ptr,sizes=self.views
        for j in self.cache.keys()-need:
            del self.cache[j]
            ptr[j]=None
            sizes[j]=0
        for j in sorted(need-self.cache.keys()):
            self.guard()
            r=self.old[j]
            if j<1343:
                check_memory(3 * r['bytes'])
                packed=bytearray((DATA/f'{j:05d}.dif').read_bytes())
                assert sha256(packed).hexdigest()==r['delta']
                buf=convert(self.lib,packed,bytearray(r['bytes']),False)
                assert sha256(buf).hexdigest()==r['sha256']
                self.expanded+=1
            else:
                seed=bytes.fromhex(self.old[j-1]['last'])
                buf,row=reblock(self.lib,j,self.views,self.s,seed,0,r['bytes'])
                assert all(row[k]==r[k] for k in row)
                self.restored+=1
            assert len(buf)==r['bytes']
            self.cache[j]=buf
            self.bind(j,buf)

    def snapshot(self,i):
        self.prepare(i)
        # Keep the buffers live even if prepare(i+1) evicts their keys.
        ptr,sizes=self.views
        views=type(ptr).from_buffer_copy(ptr),type(sizes).from_buffer_copy(sizes)
        return views,list(self.cache.values()),self.expanded,self.restored


def main(stage,blocks,until,pool):
    if not __debug__ or not START<blocks<=MAX or stage not in ('stream','bench','verifycache'):
        raise ValueError
    t,cpu=monotonic(),process_time()

    def guard():
        check_memory()
        if datetime.now(UTC)>=until or (WORK/'pause-stream').exists():
            raise TimeoutError

    guard()
    rows=[] if not LEDGER.exists() else [json.loads(x) for x in LEDGER.read_text().splitlines()]
    assert [r['end'] for r in rows]==list(range((START+1)*B,(START+len(rows)+1)*B,B))
    if any(r['jumps'] or r['powers'] for r in rows):
        raise ArithmeticError('Review previous events before resuming')
    z=Operands(blocks,guard)
    pp=prime_powers(blocks*B)
    begin=START+len(rows)
    print('Prefix ready',stage,begin,elapsed(t,cpu),flush=True)
    seed=bytes.fromhex((rows[-1] if rows else z.old[-1])['last'])
    indices=range(begin,blocks) if stage=='stream' else [START-1,START,blocks-1]
    if stage=='verifycache':
        assert len(rows)>=13 and begin<=blocks
        indices=range(begin-12,begin)
        seed=bytes.fromhex(rows[-13]['last'])
    pending=None
    for i in indices:
        guard()
        t0,c0=monotonic(),process_time()
        views,pins,expanded,restored=z.snapshot(i) if pending is None else pending.result()
        pending=pool.submit(z.snapshot,i+1) if pool is not None and i+1 in indices else None
        if stage=='bench':
            # Synthetic seed for measuring only, except last known block.
            seed=bytes.fromhex(z.old[i-1]['last']) if i<START else bytes([255])*(1804 if i==START else 2500)
        capacity=(len(seed)+200)*B+4*(B+1)
        raw,row=reblock(z.lib,i,views,z.s,seed,1,capacity)
        assert row['squares_tested']==sum(j==2 for _,j in pp[i])
        if stage=='bench' and i<START:
            assert all(row[k]==z.old[i][k] for k in row)
        row['families']=[[p,j,gcd(value(z.raw[0],p-1),value(raw,p**j))] for p,j in pp[i]]
        row['special']={}
        for target in TARGETS:
            if i*B<target<=(i+1)*B:
                row['special'][str(target)]=hex(value(raw,target))
        if stage=='verifycache':
            assert row==rows[i-START]
        if stage=='stream':
            with LEDGER.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(row,separators=(',',':'))+'\n')
        seed=bytes.fromhex(row['last'])
        print(datetime.now(UTC).isoformat(timespec='seconds'),stage,row['end'],row['bits'],
              row['min_index'],row['gap_bits'],row['jumps'],row['powers'],
              expanded,restored,elapsed(t0,c0),elapsed(t,cpu),flush=True)
        if stage=='stream' and (row['jumps'] or row['powers']):
            raise ArithmeticError('Inspect events before continuing')
        del raw,pins
    print('Done',stage,blocks*B,elapsed(t,cpu),flush=True)


if __name__=='__main__':
    args=argv[1],int(argv[2]),datetime.fromisoformat(argv[3])
    if argv[4:]==['--prefetch']:
        with ThreadPoolExecutor(max_workers=1) as pool:
            main(*args,pool)
    else:
        main(*args,None)
