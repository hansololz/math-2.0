"""Optional second-pass congruence screen. Requires the LONG_SCREEN DLL.
Run with no arguments for the synthetic CPU/GPU cross-check.
"""
import ctypes as c
from os import environ
from pathlib import Path
from random import Random
from struct import unpack_from
from sys import path
from time import monotonic

from auditstream import Review, B
from memory_guard import check_memory,GIB

HERE=Path(__file__).resolve().parent
path.insert(0,str(HERE.parent/'oeis-a256174-boomerang-fractions'))
from band_cuda import Device, S, U

CAP=8192
STRIDE=5120


def idle():
    # Independent utilization and memory check between batches.
    lib=c.WinDLL(str(Path(environ['WINDIR'])/'System32/nvml.dll'))
    if lib.nvmlInit_v2():
        return False
    try:
        dev=c.c_void_p()
        mem=(c.c_uint64*3)()  # total, free, used
        util=(U*2)()
        return (not lib.nvmlDeviceGetHandleByIndex_v2(0,c.byref(dev))
                and not lib.nvmlDeviceGetMemoryInfo(dev,mem)
                and not lib.nvmlDeviceGetUtilizationRates(dev,util)
                and mem[1]>4*GIB and util[0]<45)
    finally:
        lib.nvmlShutdown()


class Batch:
    def __init__(self,review):
        self.guard=review.guard
        self.lib=review.lib
        self.args=review.args
        self.weights=review.weights
        self.device=None
        self.calls=0
        assert review.digits==1280 and review.rules[-15]*10>=8*STRIDE
        assert len(self.weights)==1280*(len(review.small)+7*len(review.rules)//15)
        self.ns=U(len(review.small))
        self.nr=U(len(review.rules)//15)

    def start(self):
        g=self.device=Device()
        self.kernel=g.build((HERE/'prime_screen.cu').read_text(encoding='ascii'),'prime_screen')
        self.x=g.alloc(CAP*STRIDE)
        self.lens=g.alloc(4*CAP)
        self.w=g.alloc(4*len(self.weights))
        self.low=g.alloc(4*self.ns.value)
        self.rules=g.alloc(60*self.nr.value)
        self.out=g.alloc(4*CAP)
        g.call('cuMemcpyHtoD_v2',self.w,c.c_void_p(self.weights.buffer_info()[0]),S(4*len(self.weights)))
        g.call('cuMemcpyHtoD_v2',self.low,self.args[0],S(4*self.ns.value))
        g.call('cuMemcpyHtoD_v2',self.rules,self.args[2],S(60*self.nr.value))

    def close(self):
        if self.device is not None:
            self.device.call('cuCtxSetCurrent',self.device.ctx)
            self.device.close()
            self.device=None

    def cpu(self,rows):
        flags=[]
        for j,x in enumerate(rows):
            if j%1024==0:
                self.guard()
            flags.append(self.lib.filter_index(x,len(x),*self.args))
        return flags

    def gpu(self,rows):
        n=len(rows)
        assert 0<n<=CAP and all(0<len(x)<=STRIDE for x in rows)
        raw=b''.join(x.ljust(STRIDE,b'\0') for x in rows)
        lengths=(U*n)(*map(len,rows))
        g=self.device
        out=(U*n)(*([2]*n))
        g.call('cuMemcpyHtoD_v2',self.x,raw,S(len(raw)))
        g.call('cuMemcpyHtoD_v2',self.lens,lengths,S(n*4))
        g.call('cuMemcpyHtoD_v2',self.out,out,S(n*4))
        g.launch(self.kernel,(n,1,1),[self.x,self.lens,self.w,self.low,self.ns,self.rules,self.nr,self.out])
        g.call('cuMemcpyDtoH_v2',out,self.out,S(n*4))
        assert all(x<=1 for x in out)
        return list(out)

    def __call__(self,data,indices,block):
        self.guard()
        check_memory(GIB//4)
        rows=[]
        for q in indices:
            assert block*B<q<=(block+1)*B
            l,r=unpack_from('<II',data,4*((q-1)%B))
            assert 4*(B+1)<=l<r<=len(data) and r-l<=STRIDE
            rows.append(bytes(data[l:r]))
        if not 0<len(rows)<=CAP or not idle():
            print('CPU screen',block,flush=True)
            return self.cpu(rows)
        if self.device is None:
            self.start()
        t=monotonic()
        flags=self.gpu(rows)
        elapsed=monotonic()-t
        if self.calls%50==0:
            t=monotonic()
            assert self.cpu(rows)==flags
            print('Screen match',block,len(rows),sum(flags),'GPU',round(elapsed,4),
                  'CPU',round(monotonic()-t,4),flush=True)
        self.calls+=1
        return flags


def pilot():
    from power_sieve import power_candidate
    def guard():
        check_memory(GIB)
    guard()
    assert idle()
    review=Review(guard,maximum=16000,library='auditstream40960.dll',operands=True)
    batch=Batch(review)
    yes=[b**e for b in (2,3,5,1019,1021,1031,65537,2**127-1) for e in
         (2,3,5,11,97,1031,3001,4001,4099,40959) if (b**e).bit_length()<=40960]
    assert all(power_candidate(x) is not None for x in yes)
    rng=Random(211384)
    values=yes+[x+1 for x in yes]+[2**40960-1,2**40960-2]
    values+=[rng.getrandbits(30007 if i%2 else 40960) for i in range(4800)]
    rows=[x.to_bytes((x.bit_length()+7)//8,'little') for x in values]
    t=monotonic()
    direct=batch.cpu(rows)
    t1=monotonic()
    try:
        batch.start()
        t2=monotonic()
        actual=batch.gpu(rows)
        t3=monotonic()
        assert actual==direct and all(actual[:len(yes)])
        print('Controls',len(yes),'rows',len(rows),'fallback',sum(actual),
              'CPU',t1-t,'CUDA startup',t2-t1,'GPU with transfers',t3-t2)
        print('Independent comparison with Python on 128 rows',flush=True)
        for i,x in enumerate(values[:128]):
            assert actual[i] or power_candidate(x) is None
    finally:
        batch.close()


if __name__=='__main__':
    assert __debug__
    pilot()
