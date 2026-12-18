"""Independent coarse bound. Use only on an idle Windows CUDA device.
No big integers on the GPU. Check the GPU against the full CPU sieve on
selected intervals before using its maxima for planning. No sequence writes.
"""
from datetime import datetime
from pathlib import Path
from time import monotonic
from sys import argv, path, byteorder
from hashlib import sha256
import ctypes as ct
import json

from binary_filter import archive, WORK, B, N, END, UTC, PS, U, P
from memory_guard import GIB, check_memory

HERE=Path(__file__).resolve().parent
path.insert(0,str(HERE.parent/'oeis-a256174-boomerang-fractions'))
from band_cuda import Device, S

FIRST=10740
TILE=64
CHECK={FIRST,12709,15437,19312,20000,21000,END-2,END-1}


def main(deadline, *, start_block=FIRST, end_block=END, limit=N, primes_table=PS,
         table=archive, library='binary_filter.dll', name='binary-coarse.json', checks=CHECK):
    if not __debug__ or byteorder!='little':
        raise ValueError
    def guard():
        check_memory(1*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    FIRST,END,N,PS=start_block,end_block,limit,primes_table
    _,bits=table()
    signature=sha256(bytes(bits)).hexdigest()
    assert PS[0]==2 and PS[-1]**2>N and len(PS)>65
    primes=(U*len(PS))(*PS)
    lib=ct.CDLL(str(WORK/library))
    lib.shortlist.argtypes=[U,U,U,P,U,P,U,P,P,P,U,P]
    control=(U*(B+4))()
    work=(U*(12*B))()
    data=(U*(B*TILE))()
    raw=memoryview(data).cast('B')
    zero=monotonic()
    gpu=Device()
    try:
        source=(HERE/'binary_bounds.cu').read_text(encoding='ascii')
        strike=gpu.build(source,'strike')
        coarse=gpu.build(source,'coarse')
        free,tot=S(),S()
        gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(tot))
        if free.value<4*(N//2)+4*GIB:
            raise MemoryError('CUDA headroom')
        sieve=gpu.alloc(4*(N//2))
        pp=gpu.alloc(ct.sizeof(primes))
        gb=gpu.alloc(ct.sizeof(bits))
        out=gpu.alloc(len(raw))
        gpu.call('cuMemcpyHtoD_v2',pp,primes,S(ct.sizeof(primes)))
        gpu.call('cuMemcpyHtoD_v2',gb,bits,S(ct.sizeof(bits)))
        gpu.call('cuMemsetD32_v2',sieve,U(0xffffffff),S(N//2))
        for low in range(0,N//2,1<<25):
            guard()
            for x,j,end in [(128,1,65),(2,65,len(PS))]:
                gpu.launch(strike,(x,end-j,1),[sieve,pp,U(j),U(low),U(min(N//2,low+(1<<25)))])
        start=monotonic()
        print('Startup including odd sieve',round(start-zero,3),flush=True)

        def batch(i,k):
            count=min(N-1,k*B)-i*B
            gpu.launch(coarse,((count+255)//256,1,1),[sieve,gb,U(i*B+1),U(count),out])
            gpu.call('cuMemcpyDtoH_v2',data,out,S(4*count))
        gtime=ctime=0
        for i in sorted(checks):
            k=min(END,i+1)
            high=min(N-1,k*B)
            t0=monotonic()
            batch(i,k)
            t1=monotonic()
            assert not lib.shortlist(i*B+1,high,0,bits,len(bits),primes,len(primes),
                                     work,None,None,0,control)
            t2=monotonic()
            assert raw[:4*(high-i*B)]==memoryview(control).cast('B')[16:16+4*(high-i*B)]
            gtime+=t1-t0
            ctime+=t2-t1
        print('Controls',len(checks),'CPU',round(ctime,5),'GPU+copy',round(gtime,5),flush=True)
        if (start-zero)+gtime*(END-FIRST)/len(checks)>=ctime*(END-FIRST)/len(checks):
            print('No projected gain')
            return
        lib.peak.argtypes=[P,U]
        lib.peak.restype=U
        rows=[]
        total=0
        for i in range(FIRST,END,TILE):
            guard()
            k=min(i+TILE,END)
            gpu.call('cuMemGetInfo_v2',ct.byref(free),ct.byref(tot))
            if free.value<3*GIB:
                raise MemoryError('CUDA headroom')
            t=monotonic()
            batch(i,k)
            total+=monotonic()-t
            for j in range(i,k):
                length=min(B,N-1-j*B)
                r=raw[4*(j-i)*B:4*((j-i)*B+length)]
                top=lib.peak(ct.byref(data,4*(j-i)*B),length)
                rows.append([j,top,sha256(r).hexdigest()])
        print('Sweep including transfers',round(total,3),'total wall',round(monotonic()-zero,3))
        print('First blocks',[(g,min((i for i,b,_ in rows if b>=g),default=None)) for g in range(36000,50001,1000)])
        dest=WORK/name
        result=dict(signature=signature,blocks=rows)
        if not dest.exists():
            with dest.open('x',encoding='ascii') as f:
                json.dump(result,f)
        assert json.loads(dest.read_text())==result
        print('Done',len(rows),'blocks',max(b for _,b,_ in rows))
    finally:
        gpu.close()


if __name__=='__main__':
    main(datetime.fromisoformat(argv[1]))
