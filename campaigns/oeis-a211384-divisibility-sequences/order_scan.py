"""Obtain optional periods with a small prime in common.
Each output is only a proposed witness. Check it separately on the CPU.
"""
from datetime import datetime,timezone
from sys import argv,byteorder
from time import monotonic
from math import gcd,isqrt
from hashlib import sha256
import ctypes as ct
import json

from masks import masks, SMALL
from confirm import primes_to
from stream_records import HERE,WORK,records
from memory_guard import GIB,check_memory
from binary_bounds import Device,S,U
from wide import address

N=200000000
LIMIT=5000000
TILE=2000000
SAMPLE=32768


def control(d,p,primes):
    # Repeated trial division for both factorizations.
    def factors(m):
        fs=[]
        for q in primes:
            if q*q>m:
                break
            if m%q==0:
                fs.append(q)
                while m%q==0:
                    m//=q
        if m>1:
            fs.append(m)
        return fs
    if d<2 or gcd(d,p)>1:
        return 0
    e=d
    for q in factors(d):
        e=e//q*(q-1)
    for q in factors(e):
        while e%q==0 and pow(p,e//q,d)==1:
            e//=q
    return e


def prior(p):
    known={int(r['t']) for r in records('orders') if int(r['p'])==p}
    if p==2:
        known.update((37,53,73))
    known.update(t for b,t,d,x in json.loads((HERE/'prime-periods.json').read_text()) if b==p)
    return known


def mark(used,t):
    used[t::t]=bytes([1])*((len(used)-1)//t)


def flagged(p):
    table=memoryview((WORK/f'orders-{p}.bin').read_bytes()).cast('I')
    assert len(table)==LIMIT+1
    used=bytearray(LIMIT+1)
    for t in prior(p):
        mark(used,t)
    for t,d in enumerate(table):
        if d<=N and not used[t]:
            assert t>=2 and d>=2
            mark(used,t)
            yield t,d


def main(until,extra=False):
    assert __debug__ and byteorder=='little'
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    first=monotonic()
    flags=masks(N//100000)
    assert flags.itemsize==2
    terms={2:int(json.loads((HERE/'bridge-records.json').read_text())['terms'][str(2**31)],16),
           59:int(json.loads((HERE/'special.json').read_text())['values'][str(59**5)],16)}
    tags={p:sum(1<<j for j,v in enumerate(SMALL) if x%v==0) for p,x in terms.items()}
    primes=primes_to(isqrt(N)+100)
    assert primes[0]==2 and primes[-1]**2>N
    ps=(U*len(primes))(*primes)
    start=monotonic()
    gpu=Device()
    try:
        free,tot=S(),S()
        gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(tot))
        if free.value<5*GIB:
            raise MemoryError('CUDA memory')
        strike=gpu.build((HERE/'binary_bounds.cu').read_text(encoding='ascii'),'strike')
        orders=gpu.build((HERE/'order_scan.cu').read_text(encoding='ascii'),'orders')
        sieve=gpu.alloc(4*(N//2+1))
        pp=gpu.alloc(ct.sizeof(ps))
        inbuf=gpu.alloc(2*len(flags))
        out=gpu.alloc(4*(LIMIT+1))
        gpu.call('cuMemcpyHtoD_v2',pp,ps,S(ct.sizeof(ps)))
        gpu.call('cuMemcpyHtoD_v2',inbuf,ct.c_void_p(flags.buffer_info()[0]),S(2*len(flags)))
        gpu.call('cuMemsetD32_v2',sieve,U(0xffffffff),S(N//2+1))
        for lo in range(0,N//2,1<<24):
            for x,j,end in [(128,1,65),(2,65,len(primes))]:
                gpu.launch(strike,(x,end-j,1),[sieve,pp,U(j),U(lo),U(min(N//2,lo+(1<<24)))])
        setup=monotonic()-start
        print('Setup with copies',round(setup,4),'tags',tags,flush=True)
        def run(p,lo,count,cap):
            gpu.launch(orders,((count+255)//256,1,1),
                       [sieve,inbuf,U(p),U(tags[p]),U(lo),U(count),U(cap),out])
        cpu=gtime=0
        for p in tags:
            for lo in (1,N-SAMPLE+1):
                guard()
                v=(U*SAMPLE)()
                t0=monotonic()
                run(p,lo,SAMPLE,0)
                gpu.call('cuMemcpyDtoH_v2',v,out,S(ct.sizeof(v)))
                t1=monotonic()
                expected=[control(d,p,primes) for d in range(lo,lo+SAMPLE)]
                cpu+=monotonic()-t1
                gtime+=t1-t0
                assert list(v)==expected
        print('Exact controls',4*SAMPLE,'CPU',round(cpu,4),'GPU + copies',round(gtime,5),flush=True)
        if gtime+setup*2*SAMPLE/N>=cpu:
            raise RuntimeError('Pilot shows no benefit')
        for p in tags:
            t=monotonic()
            if extra:
                # Revisit uncovered small orders without a prime-factor mask.
                cutoff=200000
                blocked=bytearray(cutoff+1)
                for v in prior(p)|{v for v,d in flagged(p)}:
                    if v<=cutoff:
                        mark(blocked,v)
                buf=bytearray(4*TILE)
                vals=memoryview(buf).cast('I')
                rows=[]
                for low in range(1,N+1,TILE):
                    guard()
                    run(p,low,TILE,0)
                    gpu.call('cuMemcpyDtoH_v2',ct.c_void_p(address(buf)),out,S(len(buf)))
                    rows.extend([v,low+i] for i,v in enumerate(vals) if 1<v<=cutoff and not blocked[v])
                    gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(tot))
                    if free.value<3*GIB:
                        raise MemoryError('CUDA headroom')
                print(p,'unmasked',len(rows),'elapsed',round(monotonic()-t,3),flush=True)
                dest=WORK/f'unmasked-{p}.json'
                if not dest.exists():
                    with dest.open('x',encoding='ascii') as f:
                        json.dump(rows,f,separators=(',',':'))
                assert json.loads(dest.read_text())==rows
                continue
            gpu.call('cuMemsetD32_v2',out,U(0xffffffff),S(LIMIT+1))
            for low in range(1,N+1,TILE):
                guard()
                if (low-1)%(10*TILE)==0:
                    gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(tot))
                    if free.value<3*GIB:
                        raise MemoryError('CUDA headroom')
                run(p,low,TILE,LIMIT)
            buf=bytearray(4*(LIMIT+1))
            gpu.call('cuMemcpyDtoH_v2',ct.c_void_p(address(buf)),out,S(len(buf)))
            print(p,'elapsed',round(monotonic()-t,4),'digest',sha256(buf).hexdigest(),flush=True)
            dest=WORK/f'orders-{p}.bin'
            if not dest.exists():
                with dest.open('xb') as f:
                    f.write(buf)
            assert dest.read_bytes()==buf
    finally:
        gpu.close()
    print('Done',round(monotonic()-first,3))


if __name__=='__main__':
    assert argv[2:] in ([],['--extra'])
    main(datetime.fromisoformat(argv[1]),'--extra' in argv)
