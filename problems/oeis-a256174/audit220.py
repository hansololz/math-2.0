"""Independent reverse check for the small run counts on the 196 row.
Use primitive pairs, 160-bit residues, and a GPU breadth-first traversal.
"""
from array import array
import ctypes as C
from time import monotonic, sleep
import os
from band_cuda import Device, U
from even220 import fees

N = 48620
ENERGY = 899972
LIMIT = 8000000
SIZE = 4*21
SRC = r"""
typedef unsigned I;
typedef unsigned long long L;
struct Row {
    I x[5], y[5], cost[4];
    int mass,z,energy,area,tm,twos,loss;
};
__device__ int cube(int r){return r*r*r;}
__device__ int price(I old,int pay,int steps,int need,int cap,I &result){
    int count=old&255, first=(old>>8)&255, last=(old>>16)&255;
    bool ok=(old>>24)!=0;
    if(pay){
        if(count==steps) first=min(cap,first+pay);
        else last=min(cap,last+pay);
        count++;
    } else last=0;
    if(last>=cap||first>=cap)ok=true;
    result=(I)(count+(first<<8)+(last<<16)+(ok?1<<24:0));
    if(ok)return 0;
    int equality=need ? (cap*count+need-1)/need : 0;
    return max(0,cap-max(first+last,equality));
}
extern "C" __global__ void step(const Row *src, Row *out,I *counter,I n,I limit,
                                int k,int j,const I *fees,int lower,int upper) {
    I id=blockIdx.x*blockDim.x+threadIdx.x;
    if(id>=n)return;
    const Row &a=src[id];
    // Before common-factor removal, the new top must have at least
    // max(0,6-loss) factors of 2. 'loss' is the remaining allowance.
    I m=1u<<max(0,6-a.loss);
    I u=a.x[0]&(m-1), v=(48620u*a.y[0])&(m-1);
    I g=u?(u&-u):m;
    if(v&(g-1))return;
    I stride=m/g;
    int r0=lower;
    while(r0<lower+(int)stride&&((u*r0+v)&(m-1)))r0++;
    if(r0==lower+(int)stride){atomicAdd(counter+1,1u);return;}
    int left=k-j-1,active=(a.mass+a.z)/2,other=a.mass-active;
    int end=min(upper,196-active-left/2);
    for(int r=r0;r<=end;r+=stride){
        int z=a.z+r,b=abs(z),en=a.energy+cube(z)-cube(a.z);
        int rem=899972-en-cube(b);
        if(rem<0)break;
        int t=a.mass+r,R=392-t;
        if(j+1==k-1 && (active+r!=196||rem!=0))continue;
        int even=a.twos+min(2,__ffs(r)-1);
        if(even+((active+r+left/2)&1)+((other+(left+1)/2)&1)>2*k-59)continue;
        int A=a.area+r*(2*a.z+r);
        int gap=max(0,abs(A+z*b)-36);
        if(3LL*gap*gap>4LL*rem*(R-b))continue;
        // The linear moment over the interval has local centered value r^3.
        int tm=a.tm+3*(a.mass+t)*r*(a.z+z)+cube(r);
        int M=abs(tm-3*(392+t)*A);
        int H=min(abs(M-12*48620*14),min(abs(M-12*48620*16),abs(M-12*48620*18)));
        int D=max(0,H-36000-108*t),F=max(0,abs(A)-36);
        if(1LL*D*D+9LL*R*R*F*F>4LL*R*R*R*(899972-en))continue;
        I costs[4];
        int due=price(a.cost[0],fees[r-1],j,k-22,16,costs[0])
              +price(a.cost[1],fees[196+r-1],j,k==37?0:k-12,52,costs[1])
              +price(a.cost[2],fees[392+r-1],j,k==37?0:k-1,60,costs[2])
              +price(a.cost[3],fees[588+r-1],j,k==37?0:k-13,32,costs[3]);
        if(due>R-left)continue;
        I x[5],y[5];
        L s=0,q=0;
        #pragma unroll
        for(int h=0;h<5;h++){
            s+=(L)r*a.x[h]+48620ULL*a.y[h];
            q+=48620ULL*a.x[h];
            x[h]=(I)s;y[h]=(I)q;s>>=32;q>>=32;
        }
        int c=__ffs(x[0]|y[0])-1;
        if(c<0||c>4){atomicAdd(counter+1,1u);return;}
        if(4-c>a.loss)continue;
        if(j+1==k-1){
            // The last digit is forced by balance. Its image must
            // have opposite entries, even at the current scale.
            int digit=196-other;
            if(digit<=0)continue;
            if(((digit+48620u)*x[0]+48620u*y[0])&65535u)continue;
        }
        I index=atomicAdd(counter,1u);
        if(index>=limit)continue;
        Row &brow=out[index];
        #pragma unroll
        for(int h=0;h<5;h++){
            brow.x[h]=(x[h]>>c)|((c&&h<4)?x[h+1]<<(32-c):0);
            brow.y[h]=(y[h]>>c)|((c&&h<4)?y[h+1]<<(32-c):0);
        }
        #pragma unroll
        for(int h=0;h<4;h++)brow.cost[h]=costs[h];
        brow.mass=t;brow.z=-z;brow.energy=en;brow.area=-A;brow.tm=-tm;
        brow.twos=even;brow.loss=a.loss-4+c;
    }
}
"""


class Audit:
    def __init__(self, device, stop):
        self.device = device
        self.stop = stop
        self.raw = os.getenv("BF_RAW220") == "1"
        self.check11 = os.getenv("BF_CHECK11") == "1"
        assert not self.check11 or self.raw
        self.size = SIZE + (8 if self.check11 else 0)
        code = SRC
        if self.raw:
            from raw220 import SRC as code
            if self.check11:
                assert N % 11 == 0 and N % 121 != 0 and 11**8 == 214358881
                code = "#define CHECK11\n"+code
        self.kernel = device.build(code, "step")
        self.src = device.alloc(self.size*LIMIT)
        self.dst = device.alloc(self.size*LIMIT)
        self.counts = device.alloc(8)
        table = array("I", map(int, fees().split(",")))
        assert table.itemsize == 4 and len(table) == 4*196
        self.table = device.alloc(4*len(table))
        device.call("cuMemcpyHtoD_v2", self.table, table.tobytes(), C.c_size_t(4*len(table)))
        self.last = monotonic()

    def group(self, k, cuts):
        x, y = self.src, self.dst
        initial = array("I", [1, 0, 0, 0, 0]+[2**32-1]*5+[0]*10+[2*k-59])
        if self.raw:
            assert 31 <= k <= 37 and 4*k+2 < 160
            assert (k-1)*12+100 > 392-k and (k-13)*16+128 > 392-k
            initial[5] = 2**32-N
        if self.check11:
            initial.extend((1, 11**8-1))
        assert len(initial)*4 == self.size
        self.device.call("cuMemcpyHtoD_v2", x, initial.tobytes(), C.c_size_t(self.size))
        n, depth = 1, 0
        for j in range(k-1):
            if monotonic() > self.stop:
                raise TimeoutError(("incomplete", k, cuts, j))
            lo, hi = cuts[j] if j < len(cuts) else (1, 196)
            self.device.call("cuMemsetD32_v2", self.counts, 0, C.c_size_t(2))
            args = [x, y, self.counts, U(n), U(LIMIT), U(k), U(j), self.table, U(lo), U(hi)]
            self.device.launch(self.kernel, ((n+255)//256, 1, 1), args)
            buf = (U*2)()
            self.device.call("cuMemcpyDtoH_v2", buf, self.counts, C.c_size_t(8))
            n = buf[0]
            if buf[1]:
                raise ValueError(("full moment candidate" if self.raw else "bad arithmetic", buf[1], k, j))
            if not n:
                return depth
            if n > LIMIT:
                part = list(cuts)
                for d in range(j+1):
                    if d == len(part):
                        part.append((1, 196))
                    a, b = part[d]
                    if a != b:
                        mid = (a+b)//2
                        part[d] = (a, mid)
                        first = self.group(k, part)
                        part[d] = (mid+1, b)
                        return max(first, self.group(k, part))
                raise ArithmeticError("unsplittable")
            depth = j+1
            x, y = y, x
        raise ArithmeticError(("last digit requires exact check", k, cuts, n))

    def run(self, k):
        start = monotonic()
        depth = 0
        size = 76 if k <= 33 else (5 if k == 34 else 1)
        start_at = int(os.getenv("BF_FIRST_DIGIT", "1"))
        assert 1 <= start_at <= 76 and (start_at == 1 or k == 37)
        last = int(os.getenv("BF_LAST_DIGIT", "76"))
        assert start_at <= last <= 76 and (last == 76 or k == 37)
        second = int(os.getenv("BF_SECOND_START", "1"))
        finish = int(os.getenv("BF_SECOND_END", "196"))
        assert 1 <= second <= finish <= 196
        assert (second, finish) == (1, 196) or (k == 37 and start_at == last)
        jobs = range(start_at, last+1, size)
        if k == 37 and os.getenv("BF_DESCEND") == "1":
            jobs = reversed(jobs)
        for a in jobs:
            before = monotonic()
            width = 8 if k >= 35 and a <= 48 else 196
            for b in range(second, finish+1, width):
                top = min(finish, b+width-1)
                depth = max(depth, self.group(k, [(a, min(76, a+size-1)), (b, top)]))
                if monotonic()-self.last > 30:
                    print("completed batch", k, a, b, top, depth, flush=True)
                    self.last = monotonic()
            sleep(0.3*(monotonic()-before))
            if k == 37:
                print("first digit done" if (second, finish) == (1, 196) else "second range done",
                      a, second, finish, depth, round(monotonic()-start, 3), flush=True)
        print("Independent 220", k, depth, round(monotonic()-start, 3),
              "digits", start_at, last, "second", second, finish, flush=True)


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    lo = int(os.getenv("BF_FROM", "31"))
    hi = int(os.environ["BF_AUDIT220"])
    assert 31 <= lo <= hi <= 37
    # At 37 even the cheapest equality cases at 11,13,17 overspend.
    assert all((37-n)*(p-1)+160-cap > 392-37 for p, n, cap in
               [(11,12,52),(13,1,60),(17,13,32)])
    assert 2*77**3 > ENERGY and LIMIT*196 < 2**32 and 4*(hi-1)+16 <= 160
    stop = monotonic()+float(os.getenv("BF_SEC", "600"))
    device = Device()
    try:
        audit = Audit(device, stop)
        for k in range(lo, hi+1):
            audit.run(k)
        print("Completed independent 220", lo, hi)
    finally:
        device.close()
