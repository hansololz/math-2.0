"""Exact four-run discriminant sieve on the installed GPU, with CPU controls.

For x>y, 0<2|2xy-s*s|<=x-y forces x>0.7s and y to be
the nearest integer to s*s/(2x). No primitive tuple filter.
"""
import ctypes as C
from hashlib import sha256
from math import isqrt
from os import getenv
from pathlib import Path
from time import monotonic, sleep
import json

from band_cuda import Device, U

# Each product fits in 16 bits. The first filter includes powers of 2 and 3.
MODS = (64*9*5*7, 11*13*17*19, 23*29*31, 37*41*43,
        47*53, 59*61, 67*71, 73*79, 83*89, 97*101, 103*107,
        109*113, 127*131, 137*139, 149*151, 157*163)
CAP = 262144
MAX = 1 << 27

SOURCE = r"""
typedef unsigned long long U64;
typedef unsigned int U;
template<U M>
__device__ __forceinline__ bool possible(const unsigned char *qr, U64 u, U64 v, U d, int h){
    U a = u % M, b = v % M, c = d % M;
    U e = (h % (int)M + (int)M) % M;
    U64 t = (c*c) % M;
    return qr[((U64)a*(a*t + 4ULL*b*e)) % M];
}

extern "C" __global__ void screen(const unsigned char *qr, U *out,
        U first, U offset, U width, U wide, U limit){
    U s = first+blockIdx.y;
    U j = 256*blockIdx.x+threadIdx.x;
    U gap = offset+j+1;
    bool active = (j<width && 10*gap<=3*s);
    U x = active ? s-gap : s;
    U64 S = (U64)s*s;
    U y = (U)((S+x)/(2*x));
    U64 u = (U64)x*y;
    U64 v = (U64)gap*(s-y);
    U d = x-y;
    int h = (int)((long long)(2*u)-(long long)S);
    U absH = h<0 ? -h : h;
    bool chosen = active && x>y && 2*y>=s && h!=0 &&
                  (wide ? absH<=3*d : 2*absH<=d);
    U mask = __ballot_sync(0xffffffff, chosen);
    if ((threadIdx.x&31)==0 && mask) atomicAdd(out+1, (U)__popc(mask));
    if (!chosen) return;
    // FILTERS
    U i = atomicAdd(out,1U);
    if (i<limit){ out[2+3*i]=s; out[3+3*i]=x; out[4+3*i]=y; }
}
"""


def tables(moduli):
    filters = []
    data = bytearray()
    for m in moduli:
        assert 1<m<65536
        filters.append(f'if (!possible<{m}>(qr+{len(data)},u,v,d,h)) return;')
        a = bytearray(m)
        for k in range(m):
            a[k*k%m] = 1
        data += a
    return SOURCE.replace('// FILTERS', '\n    '.join(filters)), bytes(data)


def delta(s,x,y):
    u = x*y
    return u*(u*(x-y)**2+4*(2*u-s*s)*(s-x)*(s-y))


def admissible(s,x,y,wide):
    h = abs(2*x*y-s*s)
    return s>x>y>0 and 2*y>=s and 10*x>=7*s and 0<h and (
        h<=3*(x-y) if wide else 2*h<=x-y)


def direct(lo,hi,wide):
    selected, exact = 0, []
    for s in range(lo,hi+1):
        for x in range((s+1)//2,s):
            y = (s*s+x)//(2*x)
            if not admissible(s,x,y,wide):
                continue
            selected += 1
            z = delta(s,x,y)
            if z>=0 and isqrt(z)**2==z:
                exact.append((s,x,y))
    return selected, sorted(exact)


class Sieve:
    def __init__(self, dev, moduli):
        self.dev = dev
        src, data = tables(moduli)
        self.func = dev.build(src, 'screen')
        self.qr = dev.alloc(len(data))
        dev.call('cuMemcpyHtoD_v2', self.qr, data, C.c_size_t(len(data)))
        self.out = dev.alloc(4*(2+3*CAP))

    def scan(self, first, last, wide, budget, stop, min_gap=1, max_gap=None):
        # A single kernel processes at most budget slots. Overflow is fatal.
        assert 2 <= first <= last <= MAX and 1 <= min_gap <= last
        assert 1_000_000 <= budget <= 400_000_000
        gap_end = min((3*last)//10, max_gap or last)
        start, selected, survivors, exact = first, 0, 0, []
        while start<=last:
            width = gap_end-min_gap+1
            if width<=0:
                break
            n = min(last-start+1, max(1,budget//width), 65535)
            for x0 in range(min_gap-1,gap_end,max(1,budget//n)):
                if monotonic()>=stop:
                    raise TimeoutError(f'unfinished from {first}')
                length = min(gap_end-x0,budget//n)
                self.dev.call('cuMemsetD32_v2', self.out, 0, C.c_size_t(2))
                self.dev.launch(self.func, ((length+255)//256,n,1),
                    [self.qr,self.out,U(start),U(x0),U(length),U(wide),U(CAP)])
                header = (U*2)()
                self.dev.call('cuMemcpyDtoH_v2', header, self.out, C.c_size_t(8))
                count, tests = header
                assert count<=tests<=length*n
                if count>CAP:
                    raise OverflowError((start,count))
                selected += tests
                survivors += count
                if not count:
                    continue
                triples = (U*(3*count))()
                self.dev.call('cuMemcpyDtoH_v2', triples, C.c_uint64(self.out.value+8),
                              C.c_size_t(12*count))
                for i in range(0,3*count,3):
                    s,x,y = triples[i:i+3]
                    assert start<=s<start+n and x0<s-x<=x0+length
                    assert admissible(s,x,y,wide) and y==(s*s+x)//(2*x)
                    z = delta(s,x,y)
                    if z>=0 and isqrt(z)**2==z:
                        exact.append((s,x,y))
            start += n
        return selected, survivors, sorted(exact)


def main():
    assert __debug__
    start = monotonic()
    stop = start + int(getenv('BF_SEC','90'))
    budget = int(getenv('BF_CHUNK','30000000'))
    dev = Device()
    try:
        sieve = Sieve(dev, MODS)
        for lo,hi,wide in [(2,1300,1),(2,2400,0)]:
            t = monotonic()
            selected, survivors, exact = sieve.scan(lo,hi,wide,budget,stop)
            gpu = monotonic()-t
            t = monotonic()
            ref = direct(lo,hi,wide)
            print('Control',lo,hi,wide,selected,survivors,len(exact),'gpu',round(gpu,4),
                  'cpu',round(monotonic()-t,4),flush=True)
            assert (selected,exact)==ref
            if wide:
                assert (117,91,75) in exact and (1160,1025,656) in exact
        lo, hi = int(getenv('BF_FROM','2')), int(getenv('BF_GPU'))
        assert 2<=lo<=hi<=MAX
        # Check large indices with fewer modular tests to exercise the buffer.
        partial = Sieve(dev, MODS[:1])
        mod = MODS[0]
        qr = {i*i%mod for i in range(mod)}
        for a in (10000019,MAX-2):
            for gap in (a//11,29*a//100-8000):
                b = gap+8000
                chosen = []
                for s in range(a,a+3):
                    for i in range(gap,b+1):
                        x = s-i
                        y = (s*s+x)//(2*x)
                        if admissible(s,x,y,0):
                            chosen.append((s,x,y))
                good = [t for t in chosen if delta(*t)%mod in qr]
                assert good
                squares = [t for t in good if delta(*t)>=0 and isqrt(delta(*t))**2==delta(*t)]
                assert partial.scan(a,a+2,0,budget,stop,gap,b)==(len(chosen),len(good),sorted(squares))
        print('Large-index controls passed', flush=True)
        save = getenv('BF_SAVE')=='1'
        wide = int(getenv('BF_WIDE','0'))
        assert wide in (0,1)
        first = lo
        block = int(getenv('BF_BLOCK','100000'))
        assert block>0
        path = Path(__file__).with_name(f'gpu-band-{wide}-{lo}-{hi}.jsonl')
        if save and path.exists():
            raise FileExistsError(str(path))
        delay = float(getenv('BF_PAUSE','0.25'))
        assert 0<=delay<=1
        total = extras = hits = 0
        while first<=hi:
            last = min(hi, first+block-1)
            t = monotonic()
            selected, survivors, exact = sieve.scan(first,last,wide,budget,stop)
            duration = monotonic()-t
            row = [first,last,selected,survivors,exact]
            if save:
                with path.open('a',encoding='ascii') as out:
                    out.write(json.dumps(row,separators=(',',':'))+'\n')
            total += selected
            extras += survivors
            hits += len(exact)
            print('Band',first,last,selected,survivors,exact[:8],round(duration,4),flush=True)
            if not wide and last==20000 and lo==2:
                assert total==8705162 and not hits
            first = last+1
            if first<=hi:
                sleep(duration*delay)
        print('Completed',lo,hi,wide,total,extras,hits,round(monotonic()-start,2),
              sha256(path.read_bytes()).hexdigest() if save else '',flush=True)
    finally:
        dev.close()
