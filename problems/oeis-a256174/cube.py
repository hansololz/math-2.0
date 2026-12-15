"""Second exact band check. Enumerate the inner runs instead of the subtotal.

No pilot sieve imports. The driver wrapper is shared. Use disjoint moduli.
"""
import ctypes as C
from hashlib import sha256
import json
from math import isqrt
import os
from pathlib import Path
from time import monotonic, sleep

from band_cuda import Device, U, Q

# 2*MAX**2 + 3*MAX < 2**53. At selection s<=MAX and
# |e|<=3*d<1.5*MAX, so 2*s*abs(e)<2**54. The device verifies
# both exact floor inequalities on every active input.
MAX = 60000000
LIMIT = 100000
KERNEL = r"""
typedef long long I;
typedef unsigned long long L;
extern "C" __global__ void test(const unsigned char* bits, unsigned* buf,
                       unsigned base, unsigned bound, unsigned control,
                       unsigned lower, unsigned offset) {
    unsigned x = base+blockIdx.y;
    unsigned d = offset+blockIdx.x*blockDim.x+threadIdx.x;
    bool active = 2*d<x;
    unsigned y = active ? x-d : x;
    L u = (L)x*y;
    unsigned span = control ? 3*d : d/2;
    unsigned neg = control==2 && span>=x ? x-1 : span;
    L target = u*2 + neg;
    unsigned s = (unsigned)sqrt((double)target);
    L square = (L)s*s;
    if (active && (square>target || square+2*s+1<=target)) atomicAdd(buf+2,1);
    I e = 2*(I)u-(I)square;
    bool selected = active && x<s && lower<=s && s<=bound && s<=2*y && e!=0 && e<=(I)span
                   && (control!=2 || (e<=(I)x && 10*x>=7*s));
    unsigned mask=__ballot_sync(0xffffffff,selected);
    if ((threadIdx.x&31)==0 && mask) atomicAdd(buf+1,(unsigned)__popc(mask));
    if (!selected) return;
    L w = square-u;
    I adjust = 2*(I)s*e;
    // SQUARE
    unsigned slot=atomicAdd(buf,1);
    if (slot<100000) {
        buf[3+2*slot]=x;
        buf[4+2*slot]=y;
    }
}
"""


def build():
    # For each pair, mark bits representing forbidden residues. Each
    # intermediate in the signed discriminant is < 2^56 in magnitude.
    a = [p for p in range(167,402) if all(p%j for j in range(2,isqrt(p)+1))]
    data = bytearray()
    lines = []
    for p,q in zip(a[::2],a[1::2]):
        m = p*q
        assert 0<m<180000
        lines.append(f"""
    {{
        I t = ((I)(u%{m})*(x+y)-adjust)%{m};
        I r = w%{m};
        unsigned z = ((t*t-4*r*r*r)%{m}+{m})%{m};
        if ((bits[{len(data)}+(z>>3)]>>(z&7))&1) return;
    }}""")
        table = bytearray([255])*((m+7)//8)
        for i in range(m):
            r = i**2%m
            table[r>>3] &= ~(1<<(r&7))
        data.extend(table)
    return KERNEL.replace('// SQUARE', ''.join(lines)),bytes(data)


class Checker:
    def __init__(self,dev):
        self.dev = dev
        src,bits = build()
        self.kernel = dev.build(src,'test')
        self.bits = dev.alloc(len(bits))
        dev.call('cuMemcpyHtoD_v2',self.bits,bits,C.c_size_t(len(bits)))
        self.buf = dev.alloc(4*(2*LIMIT+3))

    def batch(self,lo,hi,bound,control,stop,lower=2):
        assert 1<=lo<=hi<=bound<=MAX
        assert 2<=lower<=bound
        pos = lo
        scanned = left = 0
        exact = []
        while pos<=hi:
            if monotonic()>stop:
                raise TimeoutError((lo,hi,pos))
            length = min(hi-pos+1,65535,200000000//hi)
            last = pos+length-1
            # For the wide nearest-integer test, |2xy-s^2| <= x.
            # Both bounds on d below are monotone increasing in x.
            start,end=1,(last-1)//2
            if control==2 and lower>2:
                start=max(start,pos-(bound**2+pos)//(2*pos))
                end=min(end,last-(lower**2-last+2*last-1)//(2*last))
            if end<start:
                pos=last+1
                continue
            self.dev.call('cuMemsetD32_v2',self.buf,0,C.c_size_t(3))
            self.dev.launch(self.kernel,((end-start+256)//256,length,1),
                            [self.bits,self.buf,U(pos),U(bound),U(control),U(lower),U(start)])
            counts = (U*3)()
            self.dev.call('cuMemcpyDtoH_v2',counts,self.buf,C.c_size_t(12))
            count,total,bad = counts
            assert not bad and count<=LIMIT and count<=total<=length*last//2
            scanned += total
            left += count
            if count:
                pairs = (U*(2*count))()
                self.dev.call('cuMemcpyDtoH_v2',pairs,Q(self.buf.value+12),C.c_size_t(8*count))
                for x,y in zip(pairs[::2],pairs[1::2]):
                    assert pos<=x<=last and x>y and y+y>x
                    d = x-y
                    u = x*y
                    t = 3*d if control else d//2
                    s = isqrt(2*u+(min(x-1,t) if control==2 else t))
                    if control==2:
                        assert y==(s*s+x)//(2*x) and 10*x>=7*s
                    assert x<s<=min(2*y,bound) and lower<=s
                    e = 2*u-s*s
                    assert 0<abs(e)<=t
                    z = (u*(x+y)-2*s*e)**2-4*(s*s-u)**3
                    assert z==u*(u*d*d+4*e*(s-y)*(s-x))
                    if z>=0 and isqrt(z)**2==z:
                        exact.append((s,x,y))
            pos = last+1
        return scanned,left,sorted(exact)


def main():
    assert __debug__
    start = monotonic()
    stop = start+int(os.getenv('BF_SEC','360'))
    limit = int(os.environ['BF_CUBE'])
    assert 2<=limit<=MAX
    save = os.getenv('BF_SAVE')=='1'
    wide = int(os.getenv('BF_WIDE','0'))
    assert wide in (0,1)
    label = 'wide-' if wide else ''
    lower=int(os.getenv('BF_MIN_S','2'))
    assert 2<=lower<=limit and (wide or lower==2)
    first=1 if lower==2 else (7*lower+9)//10
    if lower>2:
        label+=f'{lower}-'
        first=int(os.getenv('BF_FIRST_X',str(first)))
        assert (7*lower+9)//10<=first<=limit
        if first!=(7*lower+9)//10:label+=f'x{first}-'
    path = Path(__file__).with_name(f'cube-{label}{limit}.jsonl')
    if save and path.exists():
        raise FileExistsError(str(path))
    dev = Device()
    try:
        checker = Checker(dev)
        a,b,c = checker.batch(1,1300,1300,True,stop)
        assert (117,91,75) in c and (1160,1025,656) in c
        print('Control squares',len(c),c[:8],flush=True)
        a,b,c = checker.batch(1,20000,20000,False,stop)
        assert a==8705162 and not c
        print('Through 20000',a,b,len(c),flush=True)
        a,b,c = checker.batch(1,1300,1300,2,stop)
        assert a==186286 and c==[(117,91,75),(1160,1025,656)]
        print('Wide controls',a,c,flush=True)
        if lower>2:
            for cut in (3,117,118,800,1160,1161):
                ref=checker.batch(1,cut-1,cut-1,2,stop)
                new=checker.batch((7*cut+9)//10,1300,1300,2,stop,cut)
                assert ref[0]+new[0]==a and ref[1]+new[1]==b and sorted(ref[2]+new[2])==c
            print('Split controls passed',flush=True)
        n = m = k = 0
        for pos in range(first,limit+1,100000):
            last = min(limit,pos+99999)
            t = monotonic()
            a,b,c = checker.batch(pos,last,limit,2*wide,stop,lower)
            seconds = monotonic()-t
            if save:
                with path.open('a',encoding='ascii') as f:
                    f.write(json.dumps([pos,last,a,b,c],separators=(',',':'))+'\n')
            print(pos,last,a,b,c[:4],round(seconds,3),flush=True)
            n += a
            m += b
            k += len(c)
            if last<limit:
                sleep(0.30*seconds)
        print('Completed cube',limit,n,m,k,round(monotonic()-start,2),
              sha256(path.read_bytes()).hexdigest() if save else '',flush=True)
    finally:
        dev.close()
