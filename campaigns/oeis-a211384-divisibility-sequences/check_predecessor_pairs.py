"""Integer controls for predecessor-pairs.md, without giant sequence terms."""
from itertools import combinations
from math import isqrt, lcm, gcd


def trial(n):
    return n > 1 and all(n % k for k in range(2, isqrt(n)+1))


def main():
    for q, e, n in [(1508900359, 3772250897, 28459753663606860115),
                    (2000000323, 5000000807, 50000016145001303305)]:
        assert 5 < q < e and all(trial(p) for p in (5, q, e))
        assert 5*q == 2*e+1 and 5*q*e == n
        assert all((b-1) % a for a, b in combinations((5, q, e), 2))
        print(n, 'passes the pairwise test and contains', e, 2*e+1)

    # Rebuild a direct prefix by enumerating proper divisors.
    # Compare all eligible predecessor pairs, including composite e.
    a = [0, 1, 3]
    counts = [0, 0]
    for d in range(3, 3001):
        divs = [b for b in range(1, d) if d % b == 0]
        m = lcm(*(a[b] for b in divs))
        a.append((a[-1]//m+1)*m)
        for e in range(2, d):
            if (d-1) % e:
                continue
            k = (d-1)//e
            if any(1 < c < k for c in divs):
                continue
            counts[0] += 1
            # If A(e) divides A(d), a prime-power term at d would
            # require every proper-divisor term to divide the largest.
            if a[d] % a[e] == 0:
                counts[1] += 1
                assert m > a[max(divs)]
                assert any(a[max(divs)] % a[b] for b in divs)
            assert gcd(e, d) == 1
    assert [n for n in range(4, len(a)) if not trial(n) and a[n]-a[n-1] == 1] == [10, 25]
    print('Eligible pairs and nested endpoint terms', counts)


if __name__ == '__main__':
    assert __debug__
    main()
