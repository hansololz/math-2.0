"""An independent checker for a hypothetical weakening at every binary width.
This altered walk is NOT A109812. Only substitute in a high-to-low step,
never from a multiple of 2048, and never across binary lengths.
"""
from functools import cache

N = 2048
M = N-1


def order(s):
    # Generate a deterministic priority at each altered step.
    mask = (1 << 32)-1
    a = (64107 + 0x9e3779b9*s) & mask
    a = ((a ^ (a >> 16))*0x7feb352d) & mask
    a = ((a ^ (a >> 15))*0x846ca68b) & mask
    a ^= a >> 16
    step = 1 if a >> 31 else -1
    return a % 11, step


@cache
def options(k, start, step):
    # Enumerate an entire binary length in the specified priority.
    bits = tuple((start+step*i) % 11 for i in range(11))
    return sorted(range(1 << (k-1), 1 << k),
                  key=lambda y: tuple(y>>i&1 for i in bits))


def walk():
    x = 0
    f = {}
    changes = []
    while True:
        assert x not in f
        u=x
        while u:
            b=u & -u
            assert x-b in f
            u-=b
        y = 1
        # Simple upward disjoint enumeration.
        while x & y or y in f:
            y = ((y | x)+1) & ~x
        assert y != x
        v = y
        if y<N<=x and x%N:
            v = next(w for w in options(y.bit_length(), *order(len(f)))
                     if w not in f and not x & w)
        if v != y:
            assert v > y and v.bit_length() == y.bit_length()
            changes.append((len(f), x, y, v))
        f[x] = v
        if x == M:
            return f, changes
        x = v


def verify(f):
    seq = list(f)
    pos = {x:i for i,x in enumerate(seq)}
    assert seq[:2]==[0,1] and seq[1:]==list(f.values())[:-1]
    assert f[M] not in pos
    for n in range(1,12):
        B = 1 << n
        K = B-1
        E = {x for x,y in f.items() if y<B}
        assert len(E)==K
        assert all(f[x]==seq[pos[x]+1] for x in E)
        for x in E:
            t=x
            while t:
                b=t&-t
                assert x-b in E
                t-=b
        for x in seq:
            assert (x in E) == (pos[x]<pos[K-(x% B)])
        for x in range(B):
            d = K-x
            q = 0
            while q*B+d in E:
                q += 1
            assert f[x]//B==q
            # Every proper submask preceding an exact departure, and the
            # actual remainder of a strict departure, make a strict jump.
            y = f[x] % B
            assert y & d == y
            if y!=d:
                assert f[K-y]//B > q
            else:
                t = d
                while t:
                    assert f[x+(t&-t)]//B > q
                    t &= t-1
        m, p = seq[pos[K]-1]//B, f[K]//B
        print(n, pos[K], m, p, len(E))
        if n < 11:
            assert max(m, p)>=n
        else:
            assert (pos[K],m,p)==(6383,10,9)
    for x in range(N):
        u=x
        while u:
            assert f[x-(u&-u)] < f[x]
            u &= u-1
    violations=[(x,x-(1<<i)) for x in seq for i in range(x.bit_length())
                if x>>i&1 and f[x-(1<<i)]>f[x]]
    print('successor order violations outside low sources',len(violations),violations[:1])


if __name__=='__main__':
    f, changes=walk()
    print('altered',len(changes),changes[:3])
    assert len(changes)==511
    verify(f)
