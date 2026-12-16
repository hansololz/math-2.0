"""Test A(n-1)+1 at every index n, independently of the jump predicate.

Input is the two-pass prefix, the extended hashes and the .dif operands.
Read stored terms while possible, then replay by GMP LCM and remainder.
Also perform a separate literal H3 count beyond 100M with the odd sieve.
The append-only ledger includes successors of the last term in each
block, so its index interval is [block*B+2,(block+1)*B+1].
"""
from array import array
from csv import DictReader
from datetime import datetime,timezone
from hashlib import sha256
import json
from math import gcd,isqrt
from sys import argv
from time import monotonic,process_time
import psutil

from mapped_input import map_input
from memory_guard import check_memory
from check_antecedent import first_odd
from confirm import classify,primes_to
from wide import (B,HERE,CACHE,DATA,WORK,U,P,address,wide_lib,reblock,
                  convert,value,elapsed,prime_powers)

FINAL=2685
HOLD=1343
OUT=WORK/'shifted.jsonl'


def literal(i,raw,parts,odd,seed):
    """All odd mixed indices in the term block, including its first.

    Discard a pair if the term at the smallest prime divisor does not
    divide the one at a second prime. For survivors enumerate every proper
    divisor, all ordered pairs in increasing order, and all required gcds.
    """
    def get(d):
        return value(parts[(d-1)//B],d)

    basic=0
    tested=[]
    hits=[]
    for n in range(i*B+1,(i+1)*B,2):
        p=odd[n//2]
        if not p or n%15==0 or n%33==0:
            continue
        t=n
        while t%p==0:
            t//=p
        if t==1:
            continue
        basic+=1
        q=odd[t//2] or t
        if get(q)%get(p):
            continue
        m=n
        ds=[1]
        while m>1:
            r=odd[m//2] or m
            powers=[1]
            while m%r==0:
                powers.append(powers[-1]*r)
                m//=r
            ds=[d*u for u in powers for d in ds]
        ds.sort()
        assert ds[-1]==n and ds[-2]==n//p
        vals=[get(d) for d in ds[:-1]]
        if any(v%u for j,v in enumerate(vals) for u in vals[:j]):
            continue
        prev=value(raw,n-1) if n>i*B+1 else int.from_bytes(seed,'little')
        if any(gcd(v,prev)>1 for v in vals):
            continue
        tested.append(n)
        if classify(prev+1) is not None:
            hits.append(n)
    return basic,tested,hits


def control(lib):
    # Check import, +1 and indexing at the two block ends on known powers.
    from struct import pack
    offsets=[4*(B+1)]
    buf=bytearray()
    expected=[]
    cases={0:4,1:8,4:25,15:2**255,900:1031**23,B-1:(2**127-1)**11}
    for j in range(B):
        x=cases.get(j,10)
        if j in cases:
            expected.append(j+2)
        buf.extend((x-1).to_bytes(((x-1).bit_length()+7)//8,'little'))
        offsets.append(offsets[0]+len(buf))
    block=bytearray(pack('<100001I',*offsets))+buf
    out=(U*(B+1))()
    assert lib.shifted(0,address(block),len(block),B+1,out)==0
    assert out[1:out[0]+1]==expected
    assert lib.shifted(0,address(block),len(block),B,out)==0
    assert out[1:out[0]+1]==expected[:-1]


def run(blocks,until):
    assert __debug__ and 1<=blocks<=FINAL
    assert len(psutil.Process().cpu_affinity())<=3
    start,c0=monotonic(),process_time()
    def guard():
        check_memory()
        if datetime.now(timezone.utc)>=until or (WORK/'pause').exists():
            raise TimeoutError('Time or pause. Last complete block retained.')
    guard()
    lib=wide_lib('shifted.dll')
    lib.shifted.argtypes=[U,P,U,U,P]
    control(lib)
    with (HERE/'verification.csv').open() as f:
        old=list(DictReader(f))
    ext=[json.loads(x) for x in (WORK/'extended.jsonl').read_text().splitlines()]
    assert len(old)==1000 and blocks<=len(ext)+500
    for j in range(500):
        assert old[500+j]['sha256']==ext[j]['sha256']
    meta=old+ext[500:]
    packed={500+j:r['delta'] for j,r in enumerate(ext[:500])}
    for end,dig in map(json.loads,(WORK/'refill.jsonl').read_text().splitlines()):
        packed[end//B-1]=dig
    done=[] if not OUT.exists() else [json.loads(x) for x in OUT.read_text().splitlines()]
    assert len(done)<=blocks
    for i,r in enumerate(done):
        assert r['end']==(i+1)*B and r['sha256']==meta[i]['sha256']
    if len(done)==blocks:
        print('Done shifted',blocks*B,elapsed(start,c0),flush=True)
        return
    parts={}
    ptrs,lens=(P*HOLD)(),(U*HOLD)()
    def load(i):
        guard()
        if i<500:
            raw=map_input(CACHE/f'{i:05}.bin', ptrs, i)
        else:
            check_memory(3 * int(meta[i]['bytes']))
            enc=bytearray((DATA/f'{i:05}.dif').read_bytes())
            assert sha256(enc).hexdigest()==packed[i]
            raw=convert(lib,enc,bytearray(int(meta[i]['bytes'])),False)
        assert len(raw)==int(meta[i]['bytes']) and sha256(raw).hexdigest()==meta[i]['sha256']
        return raw
    def require(i):
        if i not in parts:
            parts[i]=load(i)
            if i>=500:
                ptrs[i]=address(parts[i])
            lens[i]=len(parts[i])
    if blocks>1000:
        check_memory(2 * blocks * B)
        odd=first_odd(blocks*B,primes_to(isqrt(blocks*B)))
        for i in range(500):
            require(i)
    if blocks>HOLD:
        check_memory(2 * (blocks * B + 1))
        sieve=array('H',[0])*(blocks*B+1)
        lib.sieve(sieve.buffer_info()[0],blocks*B)
        pp=prime_powers(blocks*B)
    print('Prefix checked shifted',blocks,elapsed(start,c0),flush=True)
    out=(U*(B+1))()
    for i in range(len(done),blocks):
        t,cpu=monotonic(),process_time()
        guard()
        if i>=1000:
            seed=bytes.fromhex(ext[i-501]['last'])
        if i<HOLD:
            raw=parts[i] if i in parts else load(i)
        else:
            needed={i//q for q in (2,3,5) if i//q>=500}
            for j in list(parts):
                if j>=500 and j not in needed:
                    del parts[j]
                    ptrs[j],lens[j]=None,0
            for j in needed:
                require(j)
            raw,row=reblock(lib,i,(ptrs,lens),sieve,seed,0,int(meta[i]['bytes']))
            row['families']=[[p,j,gcd(value(parts[0],p-1),value(raw,p**j))] for p,j in pp[i]]
            assert row=={k:v for k,v in meta[i].items() if k!='delta'}
        status=lib.shifted(i,ptrs[i] if i<500 else address(raw),len(raw),FINAL*B,out)
        assert status==0
        candidates=out[1:out[0]+1]
        rec=dict(end=(i+1)*B,sha256=meta[i]['sha256'],powers=candidates)
        if candidates:
            rec['shifted']={n:hex(value(raw,n-1)+1) for n in candidates}
        if i>=1000:
            basic,tested,hits=literal(i,raw,parts,odd,seed)
            rec.update(basic=basic,tested=tested,hits=hits)
            assert not hits,(i,hits)
            keys=(216690473,225926579,2**28)
            extra={n:hex(value(raw,n)) for n in keys if i*B<n<=(i+1)*B}
            if extra:
                rec['special']=extra
        with OUT.open('a',encoding='ascii') as f:
            f.write(json.dumps(rec,separators=(',',':'))+'\n')
        print(datetime.now(timezone.utc).isoformat(timespec='seconds'),'shifted',
              (i+1)*B,candidates,len(rec.get('tested',[])),
              elapsed(t,cpu),elapsed(start,c0),flush=True)
        if candidates and i>0:
            print('Inspect all positive hits before resumption',flush=True)
            raise ArithmeticError(candidates)
    print('Done shifted',blocks*B,elapsed(start,c0),flush=True)


if __name__=='__main__':
    if argv[1]!='shifted':
        raise ValueError('Expected shifted, blocks, UTC cutoff')
    run(int(argv[2]),datetime.fromisoformat(argv[3]))
