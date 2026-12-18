"""Union of sufficient prime classes on 1.2e9 <= x <= 1e13.
gpu UTC compares startup controls and generates the interval ledger.
cpu UTC checks it with a prime sieve again, without any CUDA dependency.
"""
from datetime import datetime,timezone
from hashlib import sha256
from math import gcd,isqrt
from sys import argv,path
from time import monotonic
import ctypes as ct

from stream_records import HERE,WORK
from memory_guard import check_memory,GIB
from wide_records import prefix

START=1200000000
LAST=10**13
CAP=500000
WIDE='--wide' in argv
RECORD='--record' in argv
HIGHER='--higher' in argv
NEED=36001 if WIDE else 27721
SCALE=1300 if WIDE else 1118
W=WORK/('ap-small-wide.csv' if WIDE else 'ap-small.csv')
MIN_G=NEED-1
if RECORD:
    assert not WIDE
    MIN_G=90720
    NEED=46631
    W=WORK/'ap-small-record.csv'
if HIGHER:
    assert not WIDE and not RECORD
    MIN_G=123136
    NEED=63293
    W=WORK/'ap-small-higher.csv'


def classes():
    a=prefix(2000)
    out=[]
    for d in range(2,2001,2):
        cap=1000000 if HIGHER else 600000 if RECORD else 200000
        for e in range(3,min(2000,cap//d)+1,2):
            if gcd(d,e)>1 or gcd(a[d],a[e])<MIN_G:
                continue
            if any(d%m==e%n==0 for q,b,m,n in out):
                continue
            q=d//2*e
            b=1+d//2*(-pow(d,-1,e)%e)
            if q%2:
                if b%2==0:
                    b+=q
                q*=2
            assert 0<b<q and gcd(q,b)==1 and (2*b-2)%d==(2*b-1)%e==0
            out.append((q,b,d,e))
    return sorted(out)


def control(first,step,n,root,primes):
    yes=bytearray([1])*n
    for p in primes:
        if p>root:
            break
        if step%p:
            j=-first*pow(step,-1,p)%p
            if j<n:
                yes[j::p]=bytes((n-j-1)//p+1)
    return yes


def run(mode,until):
    gpu=None
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    start=monotonic()
    rows=classes()
    limit=isqrt(SCALE*LAST//1000)
    marks=bytearray([1])*(limit+1)
    for p in range(2,isqrt(limit)+1):
        if marks[p]:
            marks[p*p::p]=bytes((limit-p*p)//p+1)
    primes=[i for i in range(2,limit+1) if marks[i]]
    if mode=='gpu':
        path.insert(0,str(HERE.parent/'oeis-a256174-boomerang-fractions'))
        from band_cuda import Device,S
        gpu=Device()
    try:
        if gpu:
            free,total=S(),S()
            gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(total))
            assert free.value>4*GIB
            kernel=gpu.build((HERE/'ap_small.cu').read_text(encoding='ascii'),'strike')
            u=ct.c_uint
            dst=gpu.alloc(CAP*4)
            buf=(u*CAP)()
        low=START
        text=['low,high,rows,primes,sha256\n']
        while low<=LAST:
            guard()
            scale=1150 if WIDE else (1020 if low<4*10**9 else 1055 if low<3*10**10 else 1090)
            if (RECORD or HIGHER) and low<2000000000:
                scale=1010
            high=min(LAST,scale*low//1000)
            end=SCALE*low//1000
            found=set()
            for k,(q,b,d,e) in enumerate(rows,1):
                first=high+1+(b-high-1)%q
                n=min(CAP,1+(end-first)//q)
                root=isqrt(first+q*(n-1))
                assert 0<n<=CAP and root<=limit<first and gcd(first,q)==1
                if gpu:
                    gpu.call('cuMemsetD32_v2',dst,u(0),S(n))
                    gpu.launch(kernel,((root+255)//256,1,1),[ct.c_ulonglong(first),u(q),u(n),u(root),dst])
                    gpu.call('cuMemcpyDtoH_v2',buf,dst,S(4*n))
                    flags=memoryview(buf).cast('B')[:4*n:4].tobytes().translate(bytes([1,0]+[0]*254))
                    if len(text)==1 or len(text)%40==0:
                        assert flags==control(first,q,n,root,primes)
                else:
                    flags=control(first,q,n,root,primes)
                for j,ok in enumerate(flags):
                    if ok:
                        t=first+q*j
                        assert high<t<=end and (2*t-2)%d==(2*t-1)%e==0
                        found.add(t)
                if len(found)>=NEED:
                    break
            assert len(found)>=NEED,(low,len(found))
            sig=sha256(b''.join(t.to_bytes(8,'little') for t in sorted(found))).hexdigest()
            text.append(f'{low},{high},{k},{len(found)},{sig}\n')
            if len(text)%20==2:
                print('Interval',len(text)-1,'through',high,k,len(found),round(monotonic()-start,2),flush=True)
            low=high+1
        data=''.join(text).encode('ascii')
        dest=HERE/W.name
        if mode=='gpu' and not W.exists():
            with W.open('xb') as f:
                f.write(data)
        if mode=='write' and not dest.exists():
            assert W.read_bytes()==data
            with dest.open('xb') as f:
                f.write(data)
        assert (W if mode=='gpu' else dest).read_text(encoding='ascii')==data.decode('ascii')
        print('Done',len(text)-1,'intervals',len(rows),'classes',round(monotonic()-start,2),flush=True)
    finally:
        if gpu:
            gpu.close()


if __name__=='__main__':
    assert __debug__ and argv[1] in ('gpu','write','cpu')
    run(argv[1],datetime.fromisoformat(argv[2]))
