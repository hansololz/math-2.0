"""Independent necessary-prefix check at B=272, s=243 via raw continuants.
All controls use ordinary Python integers. No primitive-vector/area tests.
"""
from array import array
import ctypes as C
from math import gcd
import os
from time import monotonic, sleep

from band_cuda import Device, U, Q

N = 272*273
BASE = 13**8
E = 2*243**3 - 6*4428714
BOUND = 204
SIZE = 19*4
CAP = 12000000
KERNEL = r"""
typedef unsigned long long L;
typedef unsigned I;
// The host supplies BASE_VALUE, PRIME, DENOM, SUBTOTAL and ENERGY.
const I base = BASE_VALUE;
struct Node {
    I x[8], v[8];
    int a, b, energy;
};
extern "C" __global__ void extend(const Node *src, Node *dst, I *counts,
    I n, I cap, I idx, I scale, I inc, I reserve, I lo, I hi, const I *table) {
    I i=blockIdx.x*blockDim.x+threadIdx.x;
    if (i>=n) return;
    const Node &p=src[i];
    int z=p.a-p.b;
    int high=SUBTOTAL-p.a-(int)reserve;
    if(high>(int)hi)high=(int)hi;
    if(high<(int)lo)return;

    // Low idx whole limbs vanish. The next is divisible by scale.
    I x=p.x[idx],v=p.v[idx];
    if(x%scale||v%scale){atomicAdd(counts+1,1u);return;}
    I start=1, step=1;
    if(inc!=1){
        x/=scale;v/=scale;
        if(scale==base/PRIME && inc==PRIME*PRIME){ // Read one more base-p digit.
            x+=PRIME*(p.x[idx+1]%PRIME);v+=PRIME*(p.v[idx+1]%PRIME);
        }
        I entry=table[(inc==PRIME?0:PRIME*PRIME)+(x%inc)*inc+(v%inc)];
        if(!entry)return;
        start=entry&511u;
        step=entry>>9;
    }
    if(start<lo)start+=((lo-start+step-1)/step)*step;
    for(int r=(int)start;r<=high;r+=(int)step){
        int w=z+r;
        int e=p.energy+w*w*w-z*z*z;
        if(e+abs(w*w*w)>ENERGY)break;
        I pos=atomicAdd(counts,1u);
        if(pos>=cap)continue;
        Node &out=dst[pos];
        out.a=p.b;out.b=p.a+r;out.energy=e;
        L c=0,d=0;
        #pragma unroll
        for(int h=0;h<8;h++){
            c+=(L)r*p.x[h]+p.v[h];
            d+=(L)DENOM*DENOM*p.x[h];
            out.x[h]=(I)(c%base);out.v[h]=(I)(d%base);
            c/=base;d/=base;
        }
    }
}
"""


def exponent(k, j):
    return max(0, 2*j+1+50-k)


def seeds(k):
    # Unscaled x_0=1, x_1=N+r, x_(j+1)=r*x_j+N^2*x_(j-1).
    out = []
    first = 0
    for a in range(1, BOUND+1):
        if 2*a**3 > E or (N+a) % 13**exponent(k, 1):
            continue
        first += 1
        for b in range(1, BOUND+1):
            x = b*(N+a)+N**2
            e = 2*a**3+(b-a)**3
            if x % 13**exponent(k, 2) == 0 and e+abs(b-a)**3 <= E:
                out.append((x, N*N*(N+a), a, b, e))
    return first, out


def control(k, data):
    # Direct trial of all possible digits, retaining exact unscaled values.
    counts = [0]*33
    def check(j, x, v, a, b, e):
        counts[j] += 1
        if j >= 32:
            raise ValueError("long prefix")
        m = 13**exponent(k, j+1)
        z = a-b
        for digit in range(1, min(BOUND, 243-a-(k-j-1)//2)+1):
            w = z+digit
            ee = e+w**3-z**3
            if ee+abs(w)**3 > E:
                break
            u = digit*x+v
            if u % m == 0:
                check(j+1, u, N*N*x, b, a+digit, ee)
    for row in data:
        check(2, *row)
    return counts


def lookup(prime=13, bound=BOUND):
    table = array("I")
    for mod in (prime, prime**2):
        for x in range(mod):
            step = mod//gcd(mod, x)
            for v in range(mod):
                valid = [r for r in range(1, bound+1) if not (r*x+v) % mod]
                if valid:
                    assert valid == list(range(valid[0], bound+1, step))
                    table.append(valid[0]+512*step)
                else:
                    table.append(0)
    return table


def upload(device, addr, words):
    assert words.itemsize == 4
    device.call("cuMemcpyHtoD_v2", addr, words.tobytes(), C.c_size_t(len(words)*4))


def packed(seeds_in, base=BASE):
    words = array("I")
    for x, v, a, b, e in seeds_in:
        for t in (x, v):
            t %= base**8
            for _ in range(8):
                t, digit = divmod(t, base)
                words.append(digit)
            assert not t
        words.extend((a, b, e))
    assert len(words)*4 == SIZE*len(seeds_in)
    return words


class Sweep:
    def __init__(self, device, stop, prime=13, den=N, subtotal=243, energy=E,
                 bound=BOUND, deficit=None):
        self.prime, self.deficit, self.bound = prime, deficit, bound
        self.width = 6 if prime == 19 else 8
        self.base = prime**self.width
        assert prime in (11, 13, 19) and den % prime == 0 and den % (prime**2)
        assert (den*den+bound+2)*self.base < 2**63 and CAP*bound < 2**32
        assert bound < 512 and self.base < 2**32
        defs = dict(BASE_VALUE=self.base, PRIME=prime, DENOM=den,
                    SUBTOTAL=subtotal, ENERGY=energy)
        head = "".join(f"#define {key} {val}\n" for key, val in defs.items())
        self.device = device
        self.stop = stop
        self.kernel = device.build(head+KERNEL, "extend")
        self.x = device.alloc(SIZE*CAP)
        self.y = device.alloc(SIZE*CAP)
        self.counts = device.alloc(8)
        table = lookup(prime, bound)
        self.table = device.alloc(4*len(table))
        upload(device, self.table, table)

    def group(self, k, data, cuts=()):
        src, dst = self.x, self.y
        n = len(data)
        hist = [0]*33
        hist[2] = n
        if not n:
            return hist
        upload(self.device, src, packed(data, self.base))
        p, w = self.prime, self.width
        depth = min(4*w, k-1)
        loss = k-50 if self.deficit is None else self.deficit
        for j in range(3, depth+1):
            if monotonic() > self.stop:
                raise TimeoutError(("unfinished", k, j))
            q = max(0, 2*j-1-loss)
            t = max(0, 2*j+1-loss)
            assert q <= t <= min(8*w, q+2) and q < 8*w
            low, high = cuts[j-3] if j-3 < len(cuts) else (1, self.bound)
            args = [src, dst, self.counts, U(n), U(CAP), U(q//w), U(p**(q % w)),
                    U(p**(t-q)), U((k-j)//2), U(low), U(high), self.table]
            self.device.call("cuMemsetD32_v2", self.counts, 0, C.c_size_t(2))
            self.device.launch(self.kernel, ((n+255)//256, 1, 1), args)
            buf = (U*2)()
            self.device.call("cuMemcpyDtoH_v2", buf, self.counts, C.c_size_t(8))
            n = buf[0]
            if buf[1]:
                raise ArithmeticError(("inexact scale", k, j, buf[1]))
            if not n:
                return hist
            if n > CAP:
                # Discard the entire attempt. Partition the input, rerun both.
                if len(data) > 1:
                    m = len(data)//2
                    a = self.group(k, data[:m], cuts)
                    b = self.group(k, data[m:], cuts)
                else:
                    part = list(cuts)
                    for h in range(j-2):
                        if h == len(part):
                            part.append((1, self.bound))
                        lo, hi = part[h]
                        if lo == hi:
                            continue
                        mid = (lo+hi)//2
                        part[h] = (lo, mid)
                        a = self.group(k, data, part)
                        part[h] = (mid+1, hi)
                        b = self.group(k, data, part)
                        # Before the split digit the two histories coincide.
                        assert a[:h+3] == b[:h+3]
                        b[:h+3] = [0]*(h+3)
                        break
                    else:
                        raise ArithmeticError("unsplittable group")
                return [x+y for x, y in zip(a, b)]
            hist[j] = n
            src, dst = dst, src
        raise ArithmeticError(("prefix depth limit reached", k, depth, hist))

    def run(self, k):
        start = monotonic()
        first, data = seeds(k)
        step = {58: 768, 59: 120, 60: 12}.get(k, 3000)
        hist = [0]*33
        last = start
        for i in range(0, len(data), step):
            t = monotonic()
            group = data[i:i+step]
            ret = self.group(k, group)
            if k <= 55:
                assert ret == control(k, group), (k, i, ret)
            hist = [x+y for x, y in zip(hist, ret)]
            if monotonic()-last >= 30:
                print("checked", k, i+len(group), "of", len(data), sum(hist), flush=True)
                last = monotonic()
            sleep(0.3*(monotonic()-t))
        assert hist[2] == len(data)
        hist[0:2] = [1, first]
        while not hist[-1]:
            hist.pop()
        print("prefix", k, "deepest", len(hist)-1, "nodes", sum(hist), "hist", hist,
              "seconds", round(monotonic()-start, 3), flush=True)


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    lo = int(os.getenv("BF_FROM", "51"))
    hi = int(os.environ["BF_AUDIT13"])
    assert 51 <= lo <= hi <= 60
    assert N == 74256 and E == 2125530 and (BOUND+1)**3 > 4*E
    assert (N*N+BOUND+2)*BASE < 2**63 and CAP*BOUND < 2**32
    stop = monotonic()+float(os.getenv("BF_SEC", "900"))
    device = Device()
    try:
        sweep = Sweep(device, stop)
        if lo > 55:
            sweep.run(54)
        for k in range(lo, hi+1):
            sweep.run(k)
        print("Independent prefix audit complete", lo, hi, flush=True)
    finally:
        device.close()
