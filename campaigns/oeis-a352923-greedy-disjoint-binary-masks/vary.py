"""Model experiment. Vary only the within-block order for selected edge types.
All these paths respect the greedy first quotient in width n. They need not
be numerically greedy. The exact OEIS path is reproduced in mode 0.
"""
import ctypes as C
from time import perf_counter
from collections import Counter
from tie_scan import kernel, Device, U, S
import sys

# Bit index 0: low-low. 1: low-high. 2: high-low. 3: high-high.
# A bit set in the mode number uses a cyclic, possibly reversed bit priority.
prefix = kernel[:kernel.index('    unsigned rank')].replace(
    'unsigned *out)', 'unsigned *out, unsigned mode)')
mid = kernel[kernel.index('    unsigned x=0'):kernel.index('            bool alt')]
suffix = kernel[kernel.index('                if((b&v)',kernel.index('            bool alt')):]
code = prefix + '    unsigned seed=first+t;\n' + mid + r"""
            unsigned kind=2*(x>=N)+(v>=N);
            bool alt=s && (mode&(1u<<kind));
            if((mode&32) && !(x&M))alt=false;
            if(alt && (mode&16)) {
                // Alternate only within the shortest available bit length.
                for(unsigned b=N>>1;b;b>>=1) {
                    if((v&b)==0)continue;
                    if(seen[((v-b)>>5)*count+t]&(1u<<((v-b)&31)))break;
                    v-=b;
                }
            }
            unsigned a=seed+0x9e3779b9u*s;
            a=(a^(a>>16))*0x7feb352du;
            a=(a^(a>>15))*0x846ca68bu;
            a^=a>>16;
            unsigned pos=alt?a%n:n-1,step=alt && (a>>31)?1:n-1;
            for(unsigned k=0;k<n;k++){
                unsigned b=1u<<pos;
                pos+=step;
                if(pos>=n)pos-=n;
""" + suffix
code = code.replace('x=0,h=1,prev=0', 'x=0,h=N,prev=0')


def choices(seed, s, n, kind, mode):
    if s == 0 or (mode >> kind) & 1 == 0:
        return range(n-1, -1, -1)
    m = (1 << 32)-1
    a = (seed + 0x9e3779b9*s) & m
    a = ((a ^ (a >> 16))*0x7feb352d) & m
    a = ((a ^ (a >> 15))*0x846ca68b) & m
    a ^= a >> 16
    step = 1 if a >> 31 else -1
    return [(a+step*j) % n for j in range(n)]


def replay(n, mode, seed, verbose=False):
    N = 1 << n
    A = set()
    x = 0
    alts = []
    for s in range(20*N):
        assert x not in A
        A.add(x)
        w = 0
        while w in A:
            w = ((w | x)+1) & ~x
        if x == N-1:
            if verbose:
                print('witness', n, mode, seed, prev//N, w//N, s, len(alts), alts[:3], flush=True)
            return prev//N, w//N, s
        q = w//N
        kind = 2*(x >= N)+(q > 0)
        v = q*N+(N-1)-(x % N)
        if mode&16 and not q:
            v &= (1 << w.bit_length())-1
        active = 0 if mode&32 and not x%N else mode
        for i in choices(seed, s, n, kind, active):
            b = 1 << i
            if v & b and v-b not in A and (not mode&16 or q or v-b>=1<<(w.bit_length()-1)):
                v -= b
        if w != v:
            alts.append((s, x, w, v))
        assert not x & v
        for j in range(v.bit_length()):
            if v >> j & 1:
                assert v-(1 << j) in A
        prev, x = x, v
    raise ArithmeticError('incomplete CPU control')


def scan(d, fn, n, mode, first, total, seen, ptr, batch, deadline):
    t0 = perf_counter()
    worst = (100, 100, 100)
    where = {}
    count = Counter()
    last = t0
    for off in range(first, first+total, batch):
        if perf_counter() > deadline:
            raise TimeoutError('batch exceeded time limit')
        cnt = min(batch, first+total-off)
        r = (U*(2*cnt))()
        d.call('cuMemsetD32_v2', seen, U(0), S(2*cnt*(1 << n)))
        d.call('cuMemsetD32_v2', ptr, U(0), S(2*cnt))
        d.launch(fn, ((cnt+255)//256, 1, 1), [U(n), U(off), U(cnt), seen, ptr, U(mode)])
        d.call('cuMemcpyDtoH_v2', C.byref(r), ptr, S(8*cnt))
        assert min(r[:cnt]) > 0
        for j in range(cnt):
            m, p = divmod(r[j], 64)
            assert p
            if off == first and (j == 0 or (j < 4 and n <= 8)):
                assert (m, p, r[j+cnt]) == replay(n, mode, off+j)
            count[m, p] += 1
            pair = max(m, p), min(m, p), p
            if pair < worst:
                worst = pair
                where[worst] = (off+j, r[j+cnt])
        if perf_counter()-last > 90:
            print('checkpoint', n, mode, off+cnt, worst, flush=True)
            last = perf_counter()
        if worst[0] < n:
            break
    seed, steps = where[worst]
    print('n', n, 'mode', mode, 'tested', sum(count.values()), 'seed', seed,
          'minmax', worst[0], 'min', min(min(r) for r in count),
          'successor min', min(r[1] for r in count), 's', steps,
          'secs', round(perf_counter()-t0, 3), flush=True)
    if worst[0] < n:
        m, p, s = replay(n, mode, seed, True)
        assert (max(m, p), min(m, p), p) == worst and s == steps
        return True
    return False


def main(lo, hi, total, minutes, first, *modes):
    assert 2 <= lo <= hi <= 15 and first+total <= (1 << 32)
    assert modes and all(0 <= i <= 15 or i in (20,52) for i in modes)
    deadline = perf_counter()+60*minutes
    d = Device()
    try:
        fn = d.build(code, 'perturb')
        batch = min(8192, 1 << (25-hi), total)
        seen = d.alloc(8*batch*(1 << hi))
        out = d.alloc(8*batch)
        found = set()
        for n in range(lo, hi+1):
            for mode in modes:
                if mode not in found and scan(d, fn, n, mode, first, total if mode else 1,
                                              seen, out, batch, deadline):
                    found.add(mode)
    finally:
        d.close()


if __name__ == '__main__':
    main(*map(int, sys.argv[1:]))
