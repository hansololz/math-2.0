"""Exact dyadic cover for the small-ratio exclusion in ratio-search.md."""
import os
from math import isqrt, gcd
from fractions import Fraction


def split(n):
    d = 2
    while d <= n:
        if n % d == 0:
            if d % 3 != 1:
                return False
            while n % d == 0:
                n //= d
        d += 1
    return True


def short(P, T, Z):
    # Fraction.limit_denominator might favor a semiconvergent. Check
    # the determinant bound explicitly and fall back to Euclid.
    f = Fraction(P, T).limit_denominator(Z)
    p, q = f.numerator, f.denominator
    if abs(q*P-p*T)*Z > T:
        a, b, p, q = 0, 1, 1, 0
        u, v = P, T
        while v:
            h, w = divmod(u, v)
            u, v = v, w
            a, b, p, q = p, q, a+h*p, b+h*q
            if abs(q*P-p*T)*Z <= T:
                break
    assert 1 <= q <= Z and abs(q*P-p*T)*Z <= T and gcd(p, q) == 1
    return p, q


def strip(P, T, Z, C):
    """Z <= z < 2Z, |d*T-z*P| <= C*T/Z, gcd(d,z) <= 2."""
    p, q = short(P, T, Z)
    err = q*P-p*T
    radius = q*C*(T//Z)
    inv = pow(-p, -1, q) if q > 1 else 0
    bound = (radius + (2*Z-1)*abs(err))//T
    for m in range(-bound, bound+1):
        if m == 0:
            for k in (1, 2):
                if Z <= k*q < 2*Z and abs(k*err)*Z <= C*T:
                    yield k*p, k*q
            continue
        lo, hi = Z, 2*Z-1
        if err:
            v = m*T if err > 0 else -m*T
            lo = max(lo, -((radius-v)//abs(err)))
            hi = min(hi, (v+radius)//abs(err))
        elif abs(m*T) > radius:
            continue
        if lo > hi:
            continue
        for z in range(lo+(inv*m-lo) % q, hi+1, q):
            d = (m+p*z)//q
            if gcd(abs(m), z) <= 2 or gcd(d, z) <= 2:
                # gcd(d,z) divides m.
                yield d, z


def eligible(d, z, L, M):
    if not (0 < d < M*z and (d-M*z) % 2 == 0):
        return False
    # L divides Q and gcd(K,W)=1. Also gcd(alpha,beta)=1.
    if (3*d*d+(M*z)**2) % (4*L):
        return False
    a, b = (M*z+d)//2, (M*z-d)//2
    return gcd(a, b) == gcd(L*z, a*b) == 1


def check(d, z, L, M):
    W = ((M*z)**2-d*d)//4
    K, R = L*z, M*z
    # F^2 - F D(W-R^2) + WG = 0 for D=d or -d.
    G = K**4 - 2*K*R**3 + (6*K*R-4*K*K)*W - W*W
    delta = (d*(W-R*R))**2 - 4*W*G
    return delta >= 0 and isqrt(delta)**2 == delta


def controls():
    for P in (0, 1, 997, 4096, 7011, 32767, 100013):
        for Z in (1, 2, 4, 8, 16, 32, 64):
            for C in (1, 3, 71):
                T = 4096
                slow = [(d,z) for z in range(Z, 2*Z)
                        for d in range((P*z)//T-C//Z-2, (P*z)//T+C//Z+3)
                        if abs(d*T-P*z)*Z <= C*T and gcd(d, z) <= 2]
                assert sorted(strip(P, T, Z, C)) == sorted(slow)
    assert check(0, 1, 2, 2)  # W=1, K=R=2, G=-9
    value = Fraction(1)
    for length in (76, 146, 73, 3):
        value = 1/value + Fraction(length,876)
    assert value == 1 and check(55,1,73,59)
    assert 57**3+665 == 73*(76*35-114) and 2**3-665 == 73*(3*35-114)
    assert [q for q in range(2, 31) if split(q)] == [7, 13, 19]


def slope(L, M, T):
    A = L**4-2*L*M**3
    B = 6*L*M-4*L**2
    disc = B*B+4*A
    assert disc > 0 and isqrt(disc)**2 != disc
    # X0 = (B-sqrt(disc))/(2L^2); |X-X0| < 1/40000000
    if A > 0:
        assert disc*10**12 > (B*10**6+2*L*L)**2
        return
    # Require X0>1/5000. If M²-4L²X0<0 check a strict margin.
    assert disc*5000**2 < (B*5000-2*L*L)**2 and B*5000 > 2*L*L
    k = M*M-2*B
    J = k*T*T+2*isqrt(disc*T**4)
    if J < 0:
        assert (k*10**6+L*L) < 0 and (k*10**6+L*L)**2 > 4*disc*10**12
        return
    P = isqrt(J)
    assert P > 0 and (P+2)**2 > J+2
    return P


def main():
    assert __debug__
    controls()
    top = int(os.environ["BF_RATIO"])
    n = int(os.getenv("BF_BITS", "512"))
    assert 2 <= top <= 100 and 1 <= n <= 512
    T = 1 << (2*n+4)
    total = [0]*5
    for L in range(2, 3*top+1):
        if not (L <= top and split(L) or L % 3 == 0 and 1 < L//3 <= top and split(L//3)):
            continue
        for M in range(15*L//19+1, (5*L-1)//6+1):
            if gcd(L, M) != 1:
                continue
            total[0] += 1
            P = slope(L, M, T)
            if P is None:
                continue
            total[1] += 1
            C = 4*(L-M)*(M+2*L)//L+1
            count = hits = 0
            for j in range(n):
                for d, z in strip(P, T, 1 << j, C):
                    count += 1
                    if eligible(d, z, L, M):
                        hits += 1
                        if check(d, z, L, M):
                            assert (L,M,d,z) == (73,59,55,1)
                            assert (L*z)**2 <= 60000000  # s<K², outside wide.md remainder
                            total[4] += 1
                            print("SQUARE", L, M, d, z, flush=True)
            total[2] += count
            total[3] += hits
            print("ratio", L, M, C, count, hits, flush=True)
    print("Completed ratio", top, n, *total)
    assert total[4] == int(top >= 73)
