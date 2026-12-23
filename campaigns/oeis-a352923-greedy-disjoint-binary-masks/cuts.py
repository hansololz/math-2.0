"""Check the truncated potential over all masks of a given bit length, k<=22.
positions.ps1 must first write pos22.bin. Nonzero positions are one-based.
Summary inputs are read-only. Rerun individual lengths as needed.
"""
from array import array
from pathlib import Path
import sys
from time import perf_counter
import ctypes as C
from check import greedy
from compress import unpack
from band_cuda import U, S, P, Device

kernels = r"""
typedef long long L;
struct Summary {L net,low,all;};
__device__ unsigned outside(unsigned K, unsigned q){
    unsigned t=~K, v=0;
    while(q){
        if(q&1)v|=t&-t;
        t&=t-1;
        q>>=1;
    }
    return v;
}
__device__ unsigned num(unsigned *p,unsigned x){
    unsigned i=p[x];
    return i?i:0xffffffff;
}
extern "C" __global__ void prune(unsigned *p,unsigned top,unsigned *keep){
    unsigned t=blockIdx.x*blockDim.x+threadIdx.x;
    if(t>=top)return;
    unsigned K=top+t, k=__popc(K);
    for(unsigned q=1;q<k;q++){
        if(num(p,outside(K,q))>=p[top]){
            unsigned j=atomicAdd(keep,1);
            if(j<65535)keep[j+1]=K;
            return;
        }
    }
}
extern "C" __global__ void events(unsigned *p,unsigned K,unsigned k,unsigned len,int *delta){
    unsigned i=threadIdx.x+blockIdx.x*blockDim.x;
    if(i>=(1u<<k))return;
    // Deposit i in K. Retained masks usually have few holes.
    unsigned d=i;
    for(unsigned skip=~K & ((1u<<(32-__clz(K)))-1);skip;skip&=skip-1){
        unsigned bit=skip&-skip;
        d=(d&(bit-1))|((d&-bit)<<1);
    }
    unsigned a=p[d], b=p[K-d];
    if(a>=b)return;
    delta[a-1]=-1; // earlier low, no net change
    unsigned h=1;
    for(;h<k;h++){
        unsigned z=d+outside(K,h);
        unsigned t=num(p,z);
        if(t>=b)break;
        a=max(a,t);
        // At the time the prefix through row h fills, the h-th increase is 2^h.
        // Each used position belongs to a unique column d, written by one thread.
        delta[a-1]+=1<<h;
    }
    delta[b-1]=-(1<<h);
}
__device__ Summary append(Summary a,Summary b){
    return {a.net+b.net,min(a.low,a.net+b.low),min(a.all,a.net+b.all)};
}
extern "C" __global__ void group(int *delta,unsigned len,Summary *prev,Summary *out,unsigned first){
    unsigned i=blockIdx.x*blockDim.x+threadIdx.x;
    const L inf=1ll<<58;
    Summary r={0,inf,inf};
    if(first){
        #pragma unroll
        for(int j=0;j<8;j++){
            unsigned a=i*8+j;
            if(a<len){
                int v=delta[a];
                r.all=min(r.all,r.net);
                if(v<0)r.low=min(r.low,r.net);
                if(v!=-1)r.net+=v;
            }
        }
    } else if(i<len)r=prev[i];
    __shared__ Summary work[256];
    unsigned lane=threadIdx.x;
    work[lane]=r;
    __syncthreads();
    for(unsigned size=1;size<256;size*=2){
        unsigned j=2*size*lane;
        if(j<256)work[j]=append(work[j],work[j+size]);
        __syncthreads();
    }
    if(lane==0)out[blockIdx.x]=work[0];
}
"""


def reference(K, seq):
    # Slow direct prefix update by tracking actually visited numbers.
    k = K.bit_count()
    seen = set()
    g = {}
    net = low = worst = 0
    for x in seq:
        worst = min(net, worst)
        d = x & K
        if x == d:
            low = min(low, net)
            net -= 1 << g.get(K-x, 0)
        seen.add(x)
        if K-d not in seen:
            j = g.get(d, 0)
            net -= 1 << j
            while j < k and d+unpack(K, j) in seen:
                j += 1
            g[d] = j
            net += 1 << j
        if x == K:
            return net, low, worst
    raise ValueError('incomplete sequence')


def masks(d, fn, p, n):
    top = 1 << (n-1)
    out = d.alloc(4*65536)
    d.call('cuMemsetD32_v2', out, U(0), S(1))
    d.launch(fn, ((top+255)//256, 1, 1), [p, U(top), out])
    v = (U*65536)()
    d.call('cuMemcpyDtoH_v2', C.byref(v), out, S(C.sizeof(v)))
    assert v[0] <= 65535
    return sorted(v[1:1+v[0]])


def evaluate(d, create, group, p, delta, buffers, K, pos):
    k = K.bit_count()
    length = pos[K]
    assert length > 0
    d.call('cuMemsetD32_v2', delta, U(0), S(length))
    d.launch(create, (((1 << k)+255)//256, 1, 1), [p, U(K), U(k), U(length), delta])
    first = 1
    prev, nxt = buffers
    while True:
        m = 2048 if first else 256
        blocks = (length+m-1)//m
        d.launch(group, (blocks, 1, 1), [delta, U(length), prev, nxt, U(first)])
        prev, nxt = nxt, prev
        length = blocks
        first = 0
        if blocks == 1:
            break
    v = (C.c_int64*3)()
    d.call('cuMemcpyDtoH_v2', C.byref(v), prev, S(C.sizeof(v)))
    return tuple(v)


def main(start, end):
    assert 1 <= start <= end <= 22 and sys.byteorder == 'little'
    pos = array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'pos22.bin').open('rb') as f:
        pos.fromfile(f, 1 << 27)
    d = Device()
    try:
        p = d.alloc(4 << 27)
        d.call('cuMemcpyHtoD_v2', p, P(pos.buffer_info()[0]), S(4 << 27))
        lim = pos[(1 << end)-1]
        delta = d.alloc(4*lim)
        buffers = [d.alloc(24*((lim+2047)//2048)) for _ in range(2)]
        prune, create, group = [d.build(kernels, name) for name in ('prune', 'events', 'group')]
        deadline = perf_counter()+1200
        for n in range(start, end+1):
            t0 = perf_counter()
            keep = masks(d, prune, p, n)
            control = n <= 11
            if control:
                seq = greedy((1 << n)-1)
                assert all(pos[x] == i+1 for i, x in enumerate(seq[:-1]))
            fail, worst, all_worst = [], (0, None), (0, None)
            target = range(1 << (n-1), 1 << n) if control else keep
            for j, K in enumerate(target):
                assert perf_counter() < deadline
                r = evaluate(d, create, group, p, delta, buffers, K, pos)
                assert r[0] == -(1 << K.bit_count()), (K, r)
                if control:
                    c = reference(K, seq)
                    assert c == r, (K, c, r)
                    if K not in keep:
                        assert r[1] == 0
                if r[1] < worst[0]:
                    worst = r[1], K
                if r[2] < all_worst[0]:
                    all_worst = r[2], K
                if r[1] < 0:
                    fail.append(K)
                if j % 100 == 99 and perf_counter()-t0 > 45:
                    print('checkpoint', n, j+1, worst, flush=True)
            print('n', n, 'kept', len(keep), 'CPU', control, 'low', worst, 'any', all_worst,
                  'fail', len(fail), fail[:5], 'secs', round(perf_counter()-t0, 3), flush=True)
    finally:
        d.close()


if __name__ == '__main__':
    main(*map(int,sys.argv[1:]))
