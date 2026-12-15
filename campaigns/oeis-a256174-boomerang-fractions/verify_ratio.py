"""Independent congruence-first check of the small-ratio exclusion."""
from math import gcd, isqrt
import os


def columns(P, T, e, h, end):
    # Vectors (z,d,dT-Pz) spanning d=e*z mod h.
    a, b = (0, h, h*T), (1, e, e*T-P)
    if b[2] < 0:
        a = tuple(-x for x in a)
    for j in range(end):
        Z = 1 << j
        while b[0] == 0 or abs(b[2])*Z > h*T:
            k = a[2]//b[2]
            a, b = b, tuple(x-k*y for x, y in zip(a, b))
        if b[0] < 0:
            a, b = tuple(-x for x in a), tuple(-x for x in b)
        for x, y, w in (a, b):
            assert (y-e*x) % h == 0 and w == T*y-P*x
        assert abs(a[0]*b[1]-a[1]*b[0]) == h
        assert 1 <= b[0] <= Z and abs(b[2])*Z <= h*T
        yield Z, a, b


def points(P, T, e, h, end, C):
    for Z, (r,s,v), (x,y,w) in columns(P, T, e, h, end):
        H = C*T//Z
        N = 2+C//h
        for n in range(-N, N+1):
            # z = nr+mx, d = ns+my, |nv+mw| <= H
            lo = -((n*r-Z)//x)
            hi = (2*Z-1-n*r)//x
            if w:
                a = (-H-n*v, H-n*v)
                left, right = a if w > 0 else a[::-1]
                lo = max(lo, -((-left)//w))
                hi = min(hi, right//w)
            elif abs(n*v) > H:
                continue
            if n == 0:
                lo, hi = max(lo, -2), min(hi, 2)
            for m in range(lo, hi+1):
                d, z = n*s+m*y, n*r+m*x
                if gcd(z, h) == 1 and gcd(z, d) <= 2:
                    yield d, z


def test_square(a, b, K):
    W = a*b
    discr = (a**3+b**3+4*W*K)**2-4*W*K**4
    return discr >= 0 and isqrt(discr)**2 == discr


def verify():
    # Compare points with an independent rectangular traversal.
    for P in [0, 213, 8192, 33137, 312311]:
        for h in (1, 7, 13):
            for e in range(h):
                T = 8192
                C = 37
                slow = []
                for z in range(1, 128):
                    Z = 1 << (z.bit_length()-1)
                    for d in range(P*z//T-38, P*z//T+39):
                        if ((d-e*z) % h == 0 and gcd(z,h) == 1 and
                                gcd(z,d) <= 2 and abs(T*d-P*z)*Z <= C*T):
                            slow.append((d,z))
                assert sorted(slow) == sorted(points(P,T,e,h,7,C))
    assert test_square(1,1,2) and not test_square(1,2,4)


def main():
    assert __debug__
    verify()
    top = int(os.environ["BF_VERIFY_RATIO"])
    end = int(os.getenv("BF_BITS", "512"))
    assert 2 <= top <= 100 and 1 <= end <= 512
    T = 16*4**end
    # Construct all products from the full prime list through 100.
    good = {1}
    for p in range(7, top+1, 3):
        if all(p % d != 0 for d in range(2, isqrt(p)+1)):
            for q in list(good):
                while q*p <= top:
                    q *= p
                    good.add(q)
    good.remove(1)
    assert sorted(good) == [n for n in (7,13,19,31,37,43,49,61,67,73,79,91,97) if n <= top]
    rows = passed = checked = squares = 0
    for L in sorted(good | {3*q for q in good}):
        h = L//gcd(L,3)
        for M in range(1,L):
            if not (6*M < 5*L and 15*L < 19*M and gcd(M,L) == 1):
                continue
            rows += 1
            # M^2-4 L² X0 = k + sqrt(D)
            k = M*M-12*L*M+8*L*L
            D = 16*(L-M)**2*L*(5*L-2*M)
            assert isqrt(D)**2 < D
            U = isqrt(D*T**4)
            low = k*T*T+U
            high = low+1
            # For any return |X-X0|<1/40000000. Require
            # X0<-1e-6 or M²/L²-4X0<-1e-6 to discard.
            if (low-M*M*T*T)*10**6 > 4*L*L*T*T or high*10**6 < -L*L*T*T:
                continue
            assert (M*M*T*T-high)*5000 > 4*L*L*T*T and low > 0
            P = isqrt(low)
            C = 1+(8*L*L-4*L*M-4*M*M)//L
            hits = 0
            for e in range(h):
                if (3*e*e+M*M) % h:
                    continue
                for d,z in points(P,T,e,h,end,C):
                    if not (0 < d < M*z and (M*z-d) % 2 == 0):
                        continue
                    b = (M*z-d)//2
                    a = b+d
                    if gcd(a,b) != 1 or gcd(a*b,L*z) != 1:
                        continue
                    if (a*a-a*b+b*b) % L:
                        continue
                    hits += 1
                    if test_square(a,b,L*z):
                        squares += 1
                        print("Control",a,b,L*z,flush=True)
                        assert (a,b,L*z) == (57,2,73) and (L*z)**2 < 60000000
            passed += 1
            checked += hits
            print("independent", L, M, hits, flush=True)
    assert squares == int(top >= 73)
    print("Completed verify ratio",top,end,rows,passed,checked,squares)
