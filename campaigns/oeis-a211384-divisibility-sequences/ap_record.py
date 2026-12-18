"""Witness generator for 90721 or 123137 (--higher). All intervals are independent.
Below 10^21 use 64*r or 256*r > sqrt(t) for an odd auxiliary prime r and GMP.
Above that use D=2^a > sqrt(t) and a CUDA filter or GMP on the CPU.
Keep candidate lists only under .local. Independently check with check_record.py.
"""
import ctypes as ct
from datetime import datetime,timezone
from math import gcd,isqrt
from sys import argv
from time import monotonic

from sympy import nextprime

from ap_large import trial_primes
from memory_guard import GIB,check_memory
from stream_records import HERE,WORK

HIGHER='--higher' in argv
NEED=63293 if HIGHER else 46631
LOW_D,LOW_E=(256,495) if HIGHER else (64,315)
PIVOT=10**21
LAST=10**165 if HIGHER else 10**96
ROOT=WORK/('ap-higher' if HIGHER else 'ap-record')
BYTES=72 if HIGHER else 40
N=65536


def bands():
    low=10**13
    while low<PIVOT:
        high=min(PIVOT-1,1090*low//1000)
        yield low,high
        low=high+1
    while low<=LAST:
        scale=1090 if low<10**22 else 1110 if low<10**23 else 1116
        high=min(10**96 if low<=10**96 else LAST,scale*low//1000)
        yield low,high
        low=high+1


class Direct:
    def __init__(self):
        self.f=ct.CDLL(str(WORK/'ap_proth.dll')).proth_test
        self.f.argtypes=[ct.c_char_p,ct.c_uint,ct.c_uint,ct.c_uint,ct.c_void_p]
        self.f.restype=ct.c_uint

    def __call__(self,raw,width,r=1):
        n=len(raw)//width
        assert 0<n<=N and n*width==len(raw) and 0<r<2**32
        flags=(ct.c_ubyte*n)()
        passed=self.f(raw,width,n,r,flags)
        value=bytes(flags)
        assert passed==value.count(1)
        return value


class Cuda:
    def __init__(self):
        from prime_screen import idle
        from band_cuda import Device,S,U
        self.idle=idle
        assert idle()
        self.s,self.u=S,U
        self.g=g=Device()
        self.data=g.alloc(BYTES*N)
        self.out=g.alloc(N)
        self.mods={}

    def close(self):
        self.g.close()

    def __call__(self,raw,width,bits):
        n=len(raw)//width
        assert n<=N and 0<bits<=8*width<=8*BYTES and n*width==len(raw) and width%4==0
        g,S,U=self.g,self.s,self.u
        if width not in self.mods:
            code=(HERE/'ap_proth.cu').read_text(encoding='ascii')
            self.mods[width]=g.build('#define L '+str(width//4)+'\n'+code,'proth')
        dst=(ct.c_ubyte*n)()
        g.call('cuMemcpyHtoD_v2',self.data,raw,S(len(raw)))
        g.launch(self.mods[width],((n+255)//256,1,1),[self.data,U(bits),U(n),self.out])
        g.call('cuMemcpyDtoH_v2',dst,self.out,S(n))
        return bytes(dst)


def candidates(h,end,D,primes,big):
    # t = 1 + D*v, and 2*D*v = -1 mod e.
    e=315 if big else LOW_E
    v=h//D+1
    v+=(-pow(2*D,-1,e)-v)%e
    first,step=1+D*v,e*D
    while first<=end:
        n=min(4*N,(end-first)//step+1)
        keep=bytearray([1])*n
        for p in primes:
            if p>min(50000 if big else 500,n+100):
                break
            if step%p:
                j=(-first*pow(step,-1,p))%p
                if j<n:
                    keep[j::p]=bytes((n-1-j)//p+1)
        pos=keep.find(b'\x01')
        values=[]
        while pos!=-1:
            values.append(first+step*pos)
            pos=keep.find(b'\x01',pos+1)
        for start in range(0,len(values),N):
            yield values[start:start+N]
        first+=step*n


def witnesses(low,high,primes,cpu,gpu,guard,compare,i):
    end=1118*low//1000
    big=low>=PIVOT
    bits=end.bit_length()
    width=4*((bits+31)//32)
    r=1 if big else isqrt(end)//LOW_D
    got={}
    # Reuse the earlier sorted prime lists. The higher verifier
    # rechecks every witness including this prefix from scratch.
    old=WORK/'ap-record'/f'{i:04}.bin'
    if HIGHER and big and low<=10**96 and old.exists():
        data=old.read_bytes()
        assert len(data)==46631*44
        got={int.from_bytes(data[j:j+40],'little'):1 for j in range(0,len(data),44)}
        assert len(got)==46631 and high<min(got)<=max(got)<=end
        high=max(got)
    elapsed=0
    counted=0
    while len(got)<NEED:
        guard()
        if big:
            D=1<<((bits+1)//2)
            assert D>=2**32
        else:
            r=int(nextprime(r))
            D=LOW_D*r
        assert D**2>end and D%64==0 and gcd(D,315 if big else LOW_E)==1
        for values in candidates(high,end,D,primes,big):
            assert high<values[0]<=values[-1]<=end and (values[0]-1)%D==0
            raw=b''.join(t.to_bytes(width,'little') for t in values)
            if big and gpu:
                start=monotonic()
                flags=gpu(raw,width,bits)
                elapsed+=monotonic()-start
                if compare:
                    start=monotonic()
                    assert flags==cpu(raw,width)
                    elapsed_cpu=monotonic()-start
                    print('Matched',bits,len(flags),'GPU with transfers',round(elapsed,5),
                          'CPU',round(elapsed_cpu,5),flush=True)
                    compare=False
            else:
                flags=cpu(raw,width,r)
            counted+=len(values)
            for t,flag in zip(values,flags,strict=True):
                if flag:
                    got[t]=r
                    if len(got)==NEED:
                        return got,counted,elapsed
        if big:
            raise ArithmeticError((low,high,len(got)))
    raise AssertionError


def run(mode,until,start,stop):
    def guard():
        check_memory(GIB)
        if datetime.now(timezone.utc)>=until:
            raise TimeoutError
    guard()
    cpu=Direct()
    plans=list(bands())
    first=next(i for i,(l,h) in enumerate(plans) if l==PIVOT)
    print('Planned',len(plans),'GPU starts at',first,flush=True)
    gpu=None
    prim=trial_primes(50000)
    t0=monotonic()
    pilots={0,first-1,first,first+25,first+46,len(plans)//2,len(plans)-2}
    ROOT.mkdir(exist_ok=True)
    try:
        for i,(l,h) in enumerate(plans):
            if mode=='pilot' and i not in pilots or not start<=i<stop:
                continue
            dst=ROOT/f'{i:04}.bin'
            width=BYTES if l>=PIVOT else 12
            if dst.exists() and mode!='pilot':
                assert dst.stat().st_size==NEED*(width+4)
                continue
            guard()
            s=monotonic()
            if mode!='cpu' and l>=PIVOT:
                if gpu is None:
                    gpu=Cuda()
                elif i%10==0 and not gpu.idle():
                    raise RuntimeError('GPU busy at checkpoint')
            got,count,secs=witnesses(l,h,prim,cpu,gpu,guard,mode=='pilot' or i%100==0 or i in pilots,i)
            if mode=='pilot':
                tests=list(got.items())[:300]
                for t,r in tests:
                    assert pow(3,(t-1)//2,t)==t-1
                    assert r==1 or gcd(pow(3,(t-1)//r,t)-1,t)==1
            else:
                raw=b''.join(t.to_bytes(width,'little')+r.to_bytes(4,'little') for t,r in sorted(got.items()))
                tmp=dst.with_suffix('.partial')
                tmp.write_bytes(raw)
                tmp.replace(dst)
            if mode=='pilot' or i%10==0 or i+1==len(plans):
                print('Band',i,h,'tested',count,'GPU',round(secs,3),
                      'wall',round(monotonic()-s,3),'total',round(monotonic()-t0,2),flush=True)
    finally:
        if gpu:
            gpu.close()
    print('Done',mode,round(monotonic()-t0,3),flush=True)


if __name__=='__main__':
    if HIGHER:
        argv.remove('--higher')
    assert __debug__ and argv[1] in ('pilot','resume','cpu') and len(argv) in (3,5)
    run(argv[1],datetime.fromisoformat(argv[2]),*(map(int,argv[3:]) if len(argv)>3 else (0,10000)))
