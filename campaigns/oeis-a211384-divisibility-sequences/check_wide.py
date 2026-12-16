"""Independent integer replay of wide.c results. No GMP or foreign code.

Use the pre-existing recurrence certificates through 100M as input. For
50M < n <= 134.3M, decode the difference files and require the archived
SHA256 of the complete sequence block. For each later block derive every
term from the previous term and its proper divisor values. Compare with
the extended digest and the other arithmetic checks. Uses enabled asserts.
"""
from array import array
import csv
from datetime import datetime, timezone
from hashlib import sha256
import json
from math import gcd, lcm
from mmap import mmap, ACCESS_READ
from pathlib import Path
from struct import pack, unpack_from
from sys import argv
from time import monotonic, process_time

import psutil

from memory_guard import check_memory
from confirm import factors_segment
from masks import PRODUCT, DIVISORS, SMALL
from power_sieve import power_candidate, test

B = 100_000
HERE = Path(__file__).resolve().parent
PREFIX = HERE.parents[1]/'.local'/'a211384-run'/'table'
W = HERE.parents[1]/'.local'/'a211384-dec16'
REPORT = W/'independent.jsonl'
UTC = timezone.utc
# Extra predecessor divisors to audit for two odd 71-smooth indices.
SPECIAL = frozenset((216_690_473,225_926_579))


def bytes_of(x):
    return x.to_bytes((x.bit_length()+7)//8,'little')


def at(buf,j):
    l,r=unpack_from('<II',buf,j*4)
    assert 4*(B+1)<=l<r<=len(buf)
    return int.from_bytes(buf[l:r],'little')


class Source:
    def __init__(self,rows,stop):
        self.rows=rows
        self.maps={}
        self.tail={}
        for i in range(500):
            stop()
            with (PREFIX/f'{i:05d}.bin').open('rb') as src:
                raw=mmap(src.fileno(),0,access=ACCESS_READ)
            assert sha256(raw).hexdigest()==rows[i]['sha256']
            self.maps[i]=raw

    def expand(self,i):
        assert 500<=i<1343
        check_memory(3 * int(self.rows[i]['bytes']))
        raw=(W/'packed'/f'{i:05d}.dif').read_bytes()
        vals=[]
        h=sha256()
        x=0
        offsets=[4*(B+1)]
        for j in range(B):
            change=at(raw,j)
            assert change>0
            x+=change
            vals.append(x)
            offsets.append(offsets[-1]+(x.bit_length()+7)//8)
        h.update(pack('<100001I',*offsets))
        for v in vals:
            h.update(bytes_of(v))
        assert offsets[-1]==int(self.rows[i]['bytes'])
        assert h.hexdigest()==self.rows[i]['sha256']
        return vals

    def for_block(self,i):
        # A cofactor above 50M forces prime quotient 2, 3 or 5.
        need={i//p for p in (2,3,5) if i//p>=500}
        self.tail={k:v for k,v in self.tail.items() if k in need}
        for k in sorted(need-self.tail.keys()):
            self.tail[k]=self.expand(k)

    def get(self,d):
        assert 1<=d<=1343*B
        i,j=divmod(d-1,B)
        if i>=500:
            return self.tail[i][j]
        return at(self.maps[i],j)


def h3_prefix(n,fs,previous,get):
    # Test the chain of terms at all proper index divisors. The term
    # at n itself is divisible by all of them, by index divisibility.
    if get(fs[1])%get(fs[0]):
        return False
    ds=[1]
    m=n
    for p in fs:
        size=len(ds)
        pk=1
        while m%p==0:
            m//=p
            pk*=p
            ds.extend(ds[i]*pk for i in range(size))
    assert m==1
    ds.sort()
    assert ds[-1]==n and ds[-2]==n//fs[0]
    last=1
    for d in ds[1:-1]:
        v=get(d)
        if v%last:
            return False
        last=v
    return gcd(last,previous)==1


def evaluate(i,source,seed,row,stop):
    get=source.get
    lo=i*B+1
    offsets=[4*(B+1)]
    encoded=bytearray()
    gaps=[]
    nprime=nsq=reset=basic=0
    tested=[]
    families=[]
    previous=seed
    small=None
    flags=[]
    masks=array('H')
    for j,fs in enumerate(factors_segment(lo,lo+B-1)):
        n=lo+j
        if j%4096==0:
            stop()
        if fs==[n]:
            nprime+=1
            x=previous+1
            assert power_candidate(x) is None, ('prime',n)
        else:
            # No rounded quotient. Compute the exact positive increment
            # from the residue, using the LCM in reverse prime order.
            step=lcm(*(get(n//q) for q in reversed(fs)))
            reset+=int(previous<step)
            inc=step-previous%step
            assert 1<=inc<=step
            x=previous+inc
            if inc==1:
                gaps.append(n)
            if small is None or inc<small:
                small=inc
                arg=n
            if len(fs)==1:
                p=fs[0]
                k=1
                pk=p
                while pk<n:
                    pk*=p
                    k+=1
                assert k>=2 and pk==n
                if k==2:
                    nsq+=1
                    assert power_candidate(x) is None, ('square',n)
                g=gcd(get(p-1),x)
                families.append([p,k,g])
                flags.append([n,hex(x)])
            elif n>=26 and n%2 and n%15 and n%33:
                basic+=1
                if h3_prefix(n,fs,previous,get):
                    tested.append(n)
                    assert power_candidate(previous+1) is None, ('H3',n)
                    flags.append([n-1,hex(previous)])
        if n in SPECIAL:
            flags.append([n,hex(x)])
        b=bytes_of(x)
        masks.append(DIVISORS[gcd(x,PRODUCT)])
        offsets.append(offsets[-1]+len(b))
        encoded.extend(b)
        previous=x
    digest=sha256(pack('<100001I',*offsets))
    digest.update(encoded)
    result=dict(end=(i+1)*B,sha256=digest.hexdigest(),bits=x.bit_length(),
                bytes=offsets[-1],resets=reset,min_index=arg,gap_bits=small.bit_length(),
                min_gap=hex(small),primes=nprime,squares_tested=nsq,jumps=gaps,
                powers=[],last=bytes_of(x).hex(),families=sorted(families))
    assert result=={k:v for k,v in row.items() if k!='delta'}, (i,[k for k,v in
        result.items() if v!=row.get(k)])
    assert not gaps
    # Recheck divisibility from the serialized terms in the matched block.
    data=memoryview(encoded)
    for j,mask in enumerate(masks):
        left,right=offsets[j]-offsets[0],offsets[j+1]-offsets[0]
        residue=int.from_bytes(data[left:right],'little')%223092870
        assert mask==sum(1<<k for k,p in enumerate(SMALL) if residue%p==0)
    raw=masks.tobytes()
    assert len(raw)==2*B
    summary=dict(end=(i+1)*B,sha256=digest.hexdigest(),basic=basic,tested=tested,
                 flags_sha256=sha256(raw).hexdigest())
    return x,summary,flags,raw


def main(stage,blocks,deadline):
    assert __debug__ and stage in ('independent','pilot') and 1000<blocks<=2685
    assert len(psutil.Process().cpu_affinity())<=3
    test()
    start,cpu=monotonic(),process_time()

    def stop():
        check_memory()
        if datetime.now(UTC)>=deadline or (W/'pause').exists():
            raise TimeoutError('Time or pause bound')

    stop()

    with (HERE/'verification.csv').open() as f:
        archive=list(csv.DictReader(f))
    checks=[json.loads(line) for line in (PREFIX/'checked.jsonl').read_text().splitlines()]
    assert len(archive)==len(checks)==1000
    for r,t in zip(archive,checks):
        assert int(r['end'])==t['end'] and r['sha256']==t['sha256']
    rows=[json.loads(line) for line in (W/'extended.jsonl').read_text().splitlines()]
    assert len(rows)>=blocks-500
    for i in range(500,1000):
        assert rows[i-500]['sha256']==archive[i]['sha256']
    done=[] if not REPORT.exists() else [json.loads(line) for line in REPORT.read_text().splitlines()]
    source=Source(archive+rows[500:],stop)
    seed=int(checks[-1]['last'],16)
    assert bytes_of(seed).hex()==rows[499]['last']
    print('Prefix checked',stage,blocks,round(monotonic()-start,2),flush=True)
    for i in range(1000,blocks):
        stop()
        t0,c0=monotonic(),process_time()
        row=rows[i-500]
        assert row['end']==(i+1)*B
        if stage=='independent' and i-1000<len(done):
            assert done[i-1000]['sha256']==row['sha256'] and done[i-1000]['end']==row['end']
            assert done[i-1000]['flags_sha256']==sha256((W/f'{i:05}.flags').read_bytes()).hexdigest()
            seed=int.from_bytes(bytes.fromhex(row['last']),'little')
            continue
        if stage=='pilot':
            if i not in (1000,1001,blocks-1):
                continue
            seed=int.from_bytes(bytes.fromhex(rows[i-501]['last']),'little')
        source.for_block(i)
        seed,record,flags,raw=evaluate(i,source,seed,row,stop)
        if stage=='independent':
            (W/f'{i:05}.flags').write_bytes(raw)
            (W/f'sparse-{i}.json').write_text(json.dumps(dict(flags)),encoding='ascii')
            with REPORT.open('a',encoding='ascii') as f:
                f.write(json.dumps(record,separators=(',',':'))+'\n')
        elif i==(2**27-1)//B:
            x=int(dict(flags)[2**27],16)
            y=source.get(223)
            print('power of two test',x.bit_length(),x%y,y,gcd(x,y),flush=True)
        print(datetime.now(UTC).isoformat(timespec='seconds'),stage,row['end'],
              record['basic'],len(record['tested']),row['gap_bits'],row['jumps'],
              f'wall {monotonic()-t0:.2f} cpu {process_time()-c0:.2f}',
              f'total {monotonic()-start:.2f} cpu {process_time()-cpu:.2f}',flush=True)
    print('Done',stage,blocks*B,'seconds',round(monotonic()-start,2),flush=True)


if __name__=='__main__':
    main(argv[1],int(argv[2]),datetime.fromisoformat(argv[3]).astimezone(UTC))
