"""Segmented complete check of the modulus bound for triple.py.

With --pilot read the current direct ledger and check only the last
few blocks. With --provisional read the direct ledger and save work
against individual hashes. A subsequent full check requires the public
archive and revalidates the SHA256 of all intermediate bit lengths.
"""
from array import array
import ctypes as ct
from datetime import datetime,timezone
from hashlib import sha256
from struct import pack
import json
from sys import argv,byteorder
from time import monotonic,process_time

from stream import Operands, WORK, LEDGER, B, START
from stream_records import lines,records
from wide import U,P,elapsed
from memory_guard import check_memory
from triple import S,N

FIRST=S//B
END=(N-2)//B+1
UTC=timezone.utc


def main(deadline,goal,mode):
    if not __debug__ or byteorder!='little' or mode not in ('--pilot','--provisional','--check'):
        raise ValueError
    start,cpu=monotonic(),process_time()

    def guard():
        check_memory(1<<30)
        if datetime.now(UTC)>=deadline or (WORK/'pause-triple').exists():
            raise TimeoutError

    guard()
    rows=records('verification')+records('wide')+records('wide-extra')
    rows+=(records('stream') if mode=='--check' else list(lines(LEDGER)))[:FIRST-START]
    assert len(rows)==FIRST and all(int(r['end'])==B*(i+1) for i,r in enumerate(rows))
    v=[1]+[int(r['bits']) for r in rows]
    assert v==sorted(v) and v[-1]<goal
    bits=(U*len(v))(*v)
    signature=sha256(bytes(bits)).hexdigest()
    ledger=WORK/f'triple-sieve-{goal}.jsonl'
    prev=[] if mode=='--pilot' or not ledger.exists() else list(lines(ledger))
    first=END-35 if mode=='--pilot' else FIRST
    assert [r['i'] for r in prev]==list(range(first,first+len(prev)))
    assert all(r['bits']==signature and r['goal']==goal for r in prev)
    assert len(prev)<=END-first
    if ledger.exists() and mode!='--pilot':
        assert ledger.read_bytes().endswith(b'\n')
    if len(prev)==END-first:
        summary(prev)
        return
    lib=ct.CDLL(str(WORK/'check_gap1006.dll'))
    lib.interval.argtypes=[U,U,U,P,ct.c_size_t,P,U,P,P,P,P]
    ps=[]
    for p in range(2,32001):
        if all(p%q for q in ps if q*q<=p):
            ps.append(p)
    assert ps[-1]**2>=N
    primes=(U*len(ps))(*ps)
    work=(U*(12*B))()
    out=(U*(3+B))()
    z=Operands(1,guard,library='wide1074.dll')
    ptrs,sizes=z.views
    # For rank j>=3, the two primes dividing the intersection have
    # product >=10. Only 10,14 and 15 can require a block above 50M.
    z.deps=lambda i: {i//d for d in (10,14,15) if i//d>=500}
    print('Prefix ready',first,len(prev),signature,elapsed(start,cpu),flush=True)
    for i in range(first+len(prev),END):
        guard()
        z.prepare(i)
        low=i*B+1
        high=min((i+1)*B,N-1)
        code=lib.interval(low,high,goal,bits,len(bits),primes,len(primes),
                          work,ptrs,sizes,out)
        if code:
            raise ArithmeticError((code,i))
        assert out[0]<=B
        r=dict(i=i,goal=goal,bits=signature,count=out[0],peak=out[1],index=out[2],
               sha256=sha256(memoryview(out).cast('B')[12:12+4*out[0]]).hexdigest())
        if mode!='--pilot':
            with ledger.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(r,separators=(',',':'))+'\n')
        prev.append(r)
        if i%100==0 or i==END-1 or len(prev)==1:
            print(datetime.now(UTC).isoformat(timespec='seconds'),high,
                  sum(b['count'] for b in prev),max(b['peak'] for b in prev),
                  elapsed(start,cpu),flush=True)
    summary(prev)


def summary(rows):
    top=max((r['peak'],r['index']) for r in rows)
    print('Done',len(rows),'blocks, refined',sum(r['count'] for r in rows),
          'peak',top,'blocks exceeding target',sum(r['peak']>=r['goal'] for r in rows))
    print('Digest of block digests',sha256(b''.join(bytes.fromhex(r['sha256']) for r in rows)).hexdigest())


if __name__=='__main__':
    main(datetime.fromisoformat(argv[1]),int(argv[2]),argv[3])
