"""Integer and rational checks for Compression.md. No OEIS input is used."""
from fractions import Fraction as F
from math import comb


def caps(k, t):
    """Rows 0 and 1 of U, labels 0 through t."""
    H = [F(1)]*(t+1)
    for j in reversed(range(k)):
        h = [F(1)]
        prefix = 0
        for old in H[:-1]:
            prefix += old
            h.append(1 + prefix + F(k-j, j+1)*old)
        assert all(x >= y for x, y in zip(h, H))
        if j == 0:
            return h, H
        H = h


def check():
    for k in range(2, 17):
        t = (39*k)//125
        h, g = caps(k, t)
        assert h[t]+g[t] < 2**k
        print(k, t, h[t]+g[t], '<', 2**k)
    b = F(165, 16)
    u = F(149, 165)
    peak = max(F(comb(50, i)*16**i*149**(50-i), 165**50)
               for i in range(51))
    assert peak < F(19, 100)
    assert F(19, 100)*F(11, 4)*(1+b/51) < u**4
    assert 2**500*u**1375 > F(15, 4)**156
    print('binomial peak at 50 < 19/100, prefactor < 1 and base comparison passed')


if __name__ == '__main__':
    check()
