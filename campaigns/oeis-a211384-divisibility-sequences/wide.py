"""Extend A211384 from the retained 50M prefix, using the local wide.c.

Generate full-block SHA256 commitments, skip completed work on restart.
The checkpoint profile retains only the necessary compressed lower half.
The output jump list concerns composites only. Power hits are candidates,
since a perfect power may have a composite base with several primes.
"""
from array import array
from collections import defaultdict
import csv
import ctypes as c
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import gcd, isqrt
from pathlib import Path
from shutil import disk_usage
from struct import unpack_from
from sys import argv
from time import monotonic, process_time

from mapped_input import map_input
from memory_guard import check_memory
from scan import B, CACHE, ROOT

HERE = Path(__file__).resolve().parent
WORK = ROOT / '.local' / 'a211384-dec16'
DATA = WORK / 'packed'
SCALE = 1024**3
LIMIT = 60*SCALE
UTC = timezone.utc
U, P, Z = c.c_uint32, c.c_void_p, c.c_size_t


def address(buf):
    return c.addressof(c.c_char.from_buffer(buf))


def term(buf,n):
    j = (n-1)%B
    l,r = unpack_from('<II',buf,j*4)
    assert 4*(B+1)<=l<r<=len(buf)
    return bytes(buf[l:r])


def value(buf,n):
    return int.from_bytes(term(buf,n),'little')


def wide_lib(name='wide.dll'):
    f = c.CDLL(str(WORK/name))
    f.sieve.argtypes = [P,U]
    f.sieve.restype = None
    f.power_test.argtypes = [P,Z]
    f.delta.argtypes = [P,U,P,U,c.c_int]
    f.replay.argtypes = [U,P,U,P,P,Z,P,Z,P,U,P,c.c_int]
    for x in (2,3,5,2**19+25,2**127-1,2**1200+101):
        for k in (2,3,5,7,11,31):
            y=x**k
            raw = y.to_bytes((y.bit_length()+7)//8,'little')
            assert f.power_test(raw,len(raw))
    assert not f.power_test(bytes([10]),1)
    return f


def prime_powers(n):
    # Trial primality is separate from the block sieve.
    pp = defaultdict(list)
    for p in range(2,isqrt(n)+1):
        if any(p%d==0 for d in range(2,isqrt(p)+1)):
            continue
        j = 2
        while p**j <= n:
            pp[(p**j-1)//B].append((p,j))
            j += 1
    return pp


def elapsed(start,cpu):
    return f'wall {monotonic()-start:.2f} cpu {process_time()-cpu:.2f}'


def convert(lib,buf,out,pack):
    code = lib.delta(address(buf),len(buf),address(out),len(out),int(pack))
    if code:
        raise ArithmeticError(('delta',code))
    return memoryview(out)[:unpack_from('<I',out,4*B)[0]]


def reblock(lib,i,views,s,seed,mode,capacity):
    check_memory(capacity + 4 * (2 * B + 8))
    events = (U*(2*B+8))()
    buf = bytearray(capacity)
    ptrs,lens = views
    code = lib.replay(i,ptrs,len(ptrs),lens,s.buffer_info()[0],len(s),
                      seed,len(seed),address(buf),len(buf),events,mode)
    if code:
        raise ArithmeticError(('replay',i,code))
    size = unpack_from('<I',buf,4*B)[0]
    raw = memoryview(buf)[:size]
    last = term(raw,(i+1)*B)
    low = events[5]
    left = value(raw,low-1) if low>i*B+1 else int.from_bytes(seed,'little')
    gap = value(raw,low)-left
    assert gap>0 and gap.bit_length()==events[6]
    row = dict(end=(i+1)*B,bytes=size,bits=int.from_bytes(last,'little').bit_length(),
               primes=events[2],squares_tested=events[3],resets=events[1],
               min_index=low,gap_bits=events[6],min_gap=hex(gap),
               jumps=events[8:8+events[0]],powers=events[B+8:B+8+events[4]],
               sha256=sha256(raw).hexdigest(),last=last.hex())
    return raw,row


def verify_old(row,old):
    for k in ('end','bytes','bits','primes','squares_tested','jumps','sha256'):
        assert row[k]==old[k], (k,row[k],old[k])


def main(stage,blocks,until):
    import psutil
    assert __debug__ and stage in ('pilot','extend','compare','refill')
    assert 500<=blocks<=2685 and B==100000 and c.sizeof(P)==8
    assert stage!='refill' or 1000<blocks<=1343
    assert len(psutil.Process().cpu_affinity())<=3
    DATA.mkdir(exist_ok=True,parents=True)
    lib = wide_lib()
    start,cpu = monotonic(),process_time()
    keep = max(500,(blocks+1)//2)
    with (HERE/'verification.csv').open() as file:
        old = [{k:v if k=='sha256' else json.loads(v) for k,v in r.items()}
               for r in csv.DictReader(file)]
    assert len(old)==1000
    archived = [json.loads(r) for r in (CACHE/'blocks.jsonl').read_text().splitlines()]
    for r,t in zip(archived,old,strict=True):
        verify_old(r,t)
    ledger = WORK/'extended.jsonl'
    rows = [] if not ledger.exists() else [json.loads(r) for r in ledger.read_text().splitlines()]
    assert len(rows)<=2185
    for i,r in enumerate(rows,500):
        assert r['end']==(i+1)*B
        if i<1000:
            verify_old(r,old[i])
    # Regenerate compressed operands only after checking all original
    # block commitments. Never change the first pass's append-only ledger.
    deltas=WORK/'refill.jsonl'
    filled=[] if not deltas.exists() else [
        json.loads(line) for line in deltas.read_text().splitlines()]
    for i,(end,digest) in enumerate(filled,1000):
        r=rows[i-500]
        assert r['end']==end and 'delta' not in r
        r['delta']=digest
        assert (DATA/f'{i:05d}.dif').is_file()
    used = sum(path.stat().st_size for path in DATA.glob('*.dif'))

    def guard():
        if (datetime.now(UTC)>=until or (WORK/'pause').exists() or
                disk_usage(DATA).free<50*SCALE or used>LIMIT):
            raise TimeoutError('Time, pause or storage limit')
        check_memory()

    guard()
    check_memory(2 * (B * blocks + 1))
    s=array('H',[0])*(B*blocks+1)
    assert s.itemsize==2
    lib.sieve(s.buffer_info()[0],B*blocks)
    assert s[1]==s[2]==s[23]==0 and s[25]==5 and s[60]==2 and s[49]==7
    pp=prime_powers(blocks*B)
    ptrs,lens=(P*keep)(),(U*keep)()
    loaded={}
    for i in range(500):
        guard()
        mem=map_input(CACHE/f'{i:05d}.bin', ptrs, i)
        assert len(mem)==old[i]['bytes'] and sha256(mem).hexdigest()==old[i]['sha256']
        loaded[i]=mem
        lens[i]=len(mem)
    print('Prefix checked',stage,blocks,elapsed(start,cpu),flush=True)

    def dependencies(i):
        # n = i*B+1,...,(i+1)*B. If p divides n then n/p is in block i//p.
        need=set()
        for p in range(2,(i+1)//500+1):
            if not s[p]:
                k=i//p
                if 500<=k<keep:
                    need.add(k)
        for k in list(loaded):
            if k>=500 and k not in need:
                del loaded[k]
                ptrs[k],lens[k]=None,0
        for k in sorted(need-set(loaded)):
            r=rows[k-500]
            check_memory(3 * r['bytes'])
            packed=bytearray((DATA/f'{k:05d}.dif').read_bytes())
            assert sha256(packed).hexdigest()==r['delta']
            mem=convert(lib,packed,bytearray(r['bytes']),False)
            assert len(mem)==r['bytes'] and sha256(mem).hexdigest()==r['sha256']
            loaded[k]=mem
            ptrs[k],lens[k]=address(mem),len(mem)

    if stage=='pilot':
        assert blocks>=1000
        for i in (1,199,499,500,790,984,999):
            guard()
            seed=term(loaded[i-1],i*B) if i<=500 else int(
                archived[i-1]['last'],16).to_bytes((old[i-1]['bits']+7)//8,'little')
            for mode in (1,0):
                t,c0=monotonic(),process_time()
                buf,r=reblock(lib,i,(ptrs,lens),s,seed,mode,old[i]['bytes'])
                verify_old(r,old[i])
                assert sum(j==2 for _,j in pp[i])==r['squares_tested']
                check_memory(2 * len(buf))
                packed=convert(lib,buf,bytearray(len(buf)),True)
                copy=convert(lib,packed,bytearray(len(buf)),False)
                assert sha256(copy).hexdigest()==r['sha256']
                print(i,mode,len(packed),r['powers'],r['gap_bits'],elapsed(t,c0),flush=True)
        return

    if stage in ('compare','refill'):
        assert len(rows)>=blocks-500
    begin=500+len(rows) if stage=='extend' else 1000
    if stage=='refill':
        begin+=len(filled)
        assert begin<=blocks
    if stage=='extend':
        for k in range(500,min(begin,keep)):
            assert (DATA/f'{k:05d}.dif').exists() and 'delta' in rows[k-500]
    seed=term(loaded[499],500*B) if begin==500 else bytes.fromhex(rows[begin-501]['last'])
    for i in range(begin,blocks):
        guard()
        t,c0=monotonic(),process_time()
        dependencies(i)
        capacity=(len(seed)+160)*B+4*(B+1)
        raw,row=reblock(lib,i,(ptrs,lens),s,seed,int(stage=='extend'),capacity)
        assert row['squares_tested']==sum(j==2 for _,j in pp[i])
        row['families']=[[p,j,gcd(value(loaded[0],p-1),value(raw,p**j))] for p,j in pp[i]]
        if i<1000:
            verify_old(row,old[i])
        if stage in ('extend','refill'):
            if stage=='refill':
                assert row=={k:v for k,v in rows[i-500].items() if k!='delta'}
            if i<keep or stage=='refill':
                check_memory(len(raw))
                packed=convert(lib,raw,bytearray(len(raw)),True)
                row['delta']=sha256(packed).hexdigest()
                if used+len(packed)>LIMIT:
                    raise TimeoutError('storage cap')
                dest=DATA/f'{i:05d}.dif'
                if dest.exists():
                    assert sha256(dest.read_bytes()).hexdigest()==row['delta']
                else:
                    with dest.open('xb') as f:
                        f.write(packed)
                    used+=len(packed)
            if stage=='extend':
                with ledger.open('a',encoding='ascii') as f:
                    f.write(json.dumps(row,separators=(',',':'))+'\n')
                rows.append(row)
            else:
                with deltas.open('a',encoding='ascii') as f:
                    f.write(json.dumps([row['end'],row['delta']])+'\n')
        else:
            assert row=={k:v for k,v in rows[i-500].items() if k!='delta'}
        seed=bytes.fromhex(row['last'])
        print(datetime.now(UTC).isoformat(timespec='seconds'),stage,row['end'],row['bits'],
              row['min_index'],row['gap_bits'],row['jumps'],row['powers'],used,
              elapsed(t,c0),elapsed(start,cpu),flush=True)
        if row['jumps'] or row['powers']:
            raise ArithmeticError('Inspect exceptional row before continuing')
    print('Done',stage,blocks*B,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    main(argv[1],int(argv[2]),datetime.fromisoformat(argv[3]).astimezone(UTC))
