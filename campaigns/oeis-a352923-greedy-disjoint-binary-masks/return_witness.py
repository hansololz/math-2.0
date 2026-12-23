"""A fixed priority only for returns from high nonmultiples. No GPU required."""
from collections import Counter

# From returns.py 11 11 39916800 2, permutation index 4988510.
priority = (0, 10, 1, 3, 2, 4, 5, 7, 9, 8, 6)


def generate(order):
    n = len(order)
    N = 1 << n
    M = N-1
    assert sorted(order) == list(range(n))
    low = sorted(range(N), key=lambda y: tuple(y >> i & 1 for i in order))
    used = set()
    seq = []
    f = {}
    x = 0
    changes = 0
    while True:
        assert x not in used
        bits = x
        while bits:
            assert x-(bits & -bits) in used
            bits &= bits-1
        used.add(x)
        seq.append(x)
        # Ordinary rule. Enumerate candidates, including all inter-block choices.
        v = 0
        while v in used:
            v = ((v | x)+1) & ~x
        y = v
        if v < N and x >= N and x % N:
            y = next(z for z in low if z not in used and not z & x)
            changes += y != v
        assert y // N == v // N and y not in used and not x & y
        f[x] = y
        if x == M:
            break
        x = y
    assert len([x for x in seq if x<N]) == N
    # Every source below N retains the original numerical greedy rule.
    for x in range(N):
        b = x
        while b:
            assert f[x-(b & -b)] < f[x]
            b &= b-1
    m, p = seq[-2]//N, f[M]//N
    print('n', n, 's', len(seq)-1, 'm', m, 'p', p, 'changes', changes)
    print('multiples', [(x//N, f[x]) for x in seq if x and not x%N])
    B = Counter(f[x]//N for x in range(N))
    print('sizes', [sum(B[j] for j in range(i,p+1)) for i in range(p+1)])
    return len(seq)-1, m, p, changes


if __name__ == '__main__':
    assert generate(tuple(reversed(range(11)))) == (7252, 11, 12, 0)
    assert generate(priority) == (6933, 10, 9, 659)
