"""Check gap.json via the determinant inequalities.

With a future UTC deadline additionally audit the entire interval using
check_gap.c. --pilot reads completed rows before the full archive. Keep
assertions enabled. No imports from the certificate producer.
"""
import ctypes as ct
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from mmap import mmap,ACCESS_COPY
from pathlib import Path
from struct import unpack_from
from sys import argv
from time import monotonic,process_time
import json

import psutil

from check_records import records
from wide_records import WORK

HERE=Path(__file__).resolve().parent
BASE=HERE.parents[1]/'.local'/'a211384-run'/'table'
S,N=226_000_000,451_853_159
B=100000
U32,P,Z=ct.c_uint32,ct.c_void_p,ct.c_size_t


def certificate():
    row=json.loads((HERE/'gap.json').read_text())
    c,d,u,h,v,k,r,g=(int(row[j],16) for j in ('C','D','U','h','v','k','l','gap'))
    assert min(c,d,u,v,k,g)>0 and min(h,r)>=0
    assert u==2**21528 and r*d<=u<(v+r)*d
    assert v*k-h*r==1 and d*v-c*h>=0 and c*k-d*r==g>1
    assert (N-S)*2**21500 < u
    print('Checked determinant certificate. Gap >=',g,'gcd',gcd(c,d))
    return c,d


def check(c,d,pilot,deadline):
    def guard():
        if (datetime.now(timezone.utc)>=deadline or (WORK/'pause').exists() or
                psutil.virtual_memory().available < (6<<30)):
            raise TimeoutError
    start,cpu=monotonic(),process_time()
    guard()
    lib=ct.CDLL(str(WORK/'check_gap.dll'))
    lib.interval.argtypes=[U32,U32,U32,P,Z,P,Z,P,P,P,P]
    rows=records('verification')+records('wide')
    ext=[json.loads(s) for s in (WORK/'extended.jsonl').read_text().splitlines()]
    checks=[json.loads(s) for s in (WORK/'independent.jsonl').read_text().splitlines()]
    if pilot:
        rows+=ext[1500:1760]
    else:
        rows+=records('wide-extra')
    assert len(rows)>=2260
    for i,r in enumerate(rows[:2260]):
        assert int(r['end'])==(i+1)*B and int(r['bits'])<21500
        if i>=1000:
            assert ext[i-500]['sha256']==r['sha256']==checks[i-1000]['sha256']
            assert int(r['bits'])==int.from_bytes(bytes.fromhex(ext[i-500]['last']),
                                                   'little').bit_length()
    bits=(U32*2261)(1,*(int(r['bits']) for r in rows[:2260]))
    ptrs,sizes=(P*500)(),(U32*500)()
    data=[]
    for i in range(500):
        guard()
        with (BASE/f'{i:05}.bin').open('rb') as f:
            buf=mmap(f.fileno(),0,access=ACCESS_COPY)
        assert sha256(buf).hexdigest()==rows[i]['sha256']
        data.append(buf)
        ptrs[i]=ct.addressof(ct.c_char.from_buffer(buf))
        sizes[i]=len(buf)

    ps=[]
    for i in range(2,isqrt(N)+1):
        if all(i%p for p in ps if p*p<=i):
            ps.append(i)
    def factors(x):
        for p in ps:
            if x%p==0:
                yield p
                while x%p==0:
                    x//=p
        if x>1:
            yield x

    def exact(m):
        z=1
        for p in factors(m):
            t=m//p
            i,j=divmod(t-1,B)
            if i>=500:
                assert t==225926579
                value=json.loads((WORK/f'sparse-{i}.json').read_text())[str(t)]
                if not pilot:
                    r=json.loads((WORK/'shifted.jsonl').read_text().splitlines()[i])
                    assert r['special'][str(t)]==value and r['sha256']==rows[i]['sha256']
                x=int(value,16)
            else:
                left,right=unpack_from('<II',data[i],j*4)
                x=int.from_bytes(data[i][left:right],'little')
            z=z//gcd(z,x)*x
        return z

    assert (c,d)==(exact(N),exact(N-1))
    primes=(U32*len(ps))(*ps)
    work=(U32*(12*B))()
    out=(U32*(3+B))()
    digest=sha256()
    total=0
    peak=(0,0)
    for low in range(S+1,N,B):
        high=min(low+B-1,N-1)
        guard()
        ret=lib.interval(low,high,21500,bits,len(bits),primes,len(primes),
                         work,ptrs,sizes,out)
        if ret:
            raise ArithmeticError((low,ret))
        assert out[0]<=B and out[1]<21500,(low,out[1],out[2])
        peak=max(peak,(out[1],out[2]))
        total+=out[0]
        digest.update(memoryview(out).cast('B')[12:12+4*out[0]])
        if high%20000000==0 or high==N-1:
            print(high,total,peak,round(monotonic()-start,2),flush=True)
    print('All',N-1-S,'moduli checked. Refined',total,digest.hexdigest())
    print('Seconds',round(monotonic()-start,2),'CPU',round(process_time()-cpu,2))


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Assertions required')
    c,d=certificate()
    if len(argv)>1:
        check(c,d,'--pilot' in argv[2:],datetime.fromisoformat(argv[1]))
