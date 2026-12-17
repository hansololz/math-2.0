"""Independent upper bound by prime-support enumeration and Python lcm.

Use 28470 as the exponent and supply a UTC cutoff. The optional
--provisional uses the direct stream for endpoint bit lengths only.
The full run rechecks the ledger signature against the reviewed archive.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import isqrt,lcm
from struct import pack
from sys import argv
from time import monotonic,process_time
import json

from confirm import primes_to
from gap_bound import candidates
from memory_guard import check_memory
from stream import B,WORK,START,LEDGER,Operands
from stream_records import lines,records
from wide import elapsed,value

LIMIT=502900000
N=1005740963
FIRST=LIMIT//B
END=(N-2)//B+1
PS=primes_to(isqrt(N))
UTC=timezone.utc


def support(n):
    out=[]
    for p in PS:
        if p*p>n:
            break
        if n%p:
            continue
        out.append(p)
        while n%p==0:
            n//=p
    if n>1:
        out.append(n)
    return out


def main(cutoff,goal,provisional):
    if not __debug__:
        raise ValueError
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(2<<30)
        if datetime.now(UTC)>=cutoff or (WORK/'pause-support').exists():
            raise TimeoutError
    guard()
    rows=records('verification')+records('wide')+records('wide-extra')
    rows+=(list(lines(LEDGER)) if provisional else records('stream'))[:FIRST-START]
    assert len(rows)==FIRST and all(int(r['end'])==(i+1)*B for i,r in enumerate(rows))
    bits=[1]+[int(r['bits']) for r in rows]
    assert bits==sorted(bits) and bits[-1]<goal
    signature=sha256(b''.join(x.to_bytes(4,'little') for x in bits)).hexdigest()
    dest=WORK/f'triple-support-{goal}.jsonl'
    prev=[] if not dest.exists() else list(lines(dest))
    assert [r['i'] for r in prev]==list(range(FIRST,FIRST+len(prev)))
    assert all(r['bits']==signature and r['goal']==goal for r in prev)
    assert FIRST+len(prev)<=END
    if dest.exists():
        assert dest.read_bytes().endswith(b'\n')
    if FIRST+len(prev)<END:
        z=Operands(1,guard)
        z.deps=lambda i: {i//d for d in (10,14,15) if i//d>=500}
        def read(n):
            i=(n-1)//B
            return value(z.raw[i] if i<500 else z.cache[i],n)
        print('Prefix ready',len(prev),signature,elapsed(start,cpu),flush=True)
    for lo in range(FIRST+len(prev),END,40):
        guard()
        hi=min(lo+40,END)
        stop=min(hi*B,N-1)
        possible=candidates(bits,guard,N=stop+1,S=lo*B,T=goal)
        pos=0
        for i in range(lo,hi):
            guard()
            dig=sha256()
            count=0
            maximum=(0,0)
            while pos<len(possible) and possible[pos]<=(i+1)*B:
                n=possible[pos]
                pos+=1
                assert i*B<n<=stop
                fs=support(n)
                exp=sum(bits[(n//p+B-1)//B] for p in fs)
                exp-=sum(bits[n//(fs[0]*p*B)]-1 for p in fs[1:])
                if exp<goal:
                    continue
                if count==0:
                    z.prepare(i)
                dig.update(pack('<I',n))
                count+=1
                # Reverse refinement order from check_gap.c. Stop at
                # the first successful upper bound for this index.
                for j in range(2,len(fs)):
                    a=n//fs[j]
                    shared=lcm(*(read(a//p) for p in fs[:j]))
                    deduction=shared.bit_length()-bits[a//fs[0]//B]
                    assert deduction>=0
                    exp-=deduction
                    if exp<goal:
                        break
                maximum=max(maximum,(exp,n))
            r=dict(i=i,bits=signature,goal=goal,count=count,peak=maximum[0],
                   index=maximum[1],sha256=dig.hexdigest())
            with dest.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(r,separators=(',',':'))+'\n')
            prev.append(r)
        assert pos==len(possible)
        print(datetime.now(UTC).isoformat(timespec='seconds'),stop,len(possible),
              sum(r['count'] for r in prev),max(r['peak'] for r in prev),
              elapsed(start,cpu),flush=True)
    maximum=max(r['peak'] for r in prev)
    print('Done',len(prev),'blocks, refined',sum(r['count'] for r in prev),
          'peak',maximum,'blocks exceeding target',sum(r['peak']>=goal for r in prev))
    print('Digest of block digests',sha256(b''.join(bytes.fromhex(r['sha256']) for r in prev)).hexdigest())
    if not provisional:
        independent=list(lines(WORK/f'triple-sieve-{goal}.jsonl'))
        for l,r in zip(prev,independent,strict=True):
            assert all(l[k]==r[k] for k in ('i','goal','bits','count','sha256'))
            assert l['peak']<goal and r['peak']<goal
        print('Both reductions agree')


if __name__=='__main__':
    if argv[3:] not in ([],['--provisional']):
        raise ValueError
    main(datetime.fromisoformat(argv[1]),int(argv[2]),bool(argv[3:]))
