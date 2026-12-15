"""Check the algebra and optionally search for four-run returns."""
import os
from fractions import Fraction
from math import isqrt, gcd

from sympy import Matrix, cancel, symbols


def check_runs(N, runs, expected):
    # The reduction lists runs in reverse chronological order.
    folded = 1
    pair = Matrix([1, 1])
    for r in reversed(runs):
        folded = 1 / folded + r / N
        pair = Matrix([[r, N], [N, 0]]) * pair
    if cancel(folded - pair[0] / pair[1]) != 0:
        raise ValueError(f"Fold mismatch for {runs}")
    if (pair[0] - pair[1] - expected).expand() != 0:
        raise ValueError(f"Numerator mismatch for {runs}")


def roots(s, x, y):
    """All rational roots in N of the four-run equation, including small N."""
    u, v, d = x*y, (s-x)*(s-y), x-y
    D = 2*u-s*s
    if not D:
        return [] if d == 0 else [Fraction(-v, d)]
    disc = (u*d)**2 + 4*D*u*v
    if disc < 0 or isqrt(disc)**2 != disc:
        return []
    return [Fraction(u*d+k, 2*D) for k in {isqrt(disc), -isqrt(disc)}]


def replay(n, s, x, y):
    z = Fraction(1)
    for r in (s-x, y, x, s-y):
        z = 1/z + r/n
    return z


def four_runs(lo, hi):
    # For N>s² we have |D| < U*(|d|+1)/s² < s.
    # Multiplying all lengths by g scales each root by g. Primitive
    # tuples suffice for exclusion of rational N>s² on 2..hi.
    assert set(roots(7, 5, 5)) == {-10, 10}
    assert replay(Fraction(10), 7, 5, 5) == 1
    assert Fraction(12) in roots(28, 24, 21)
    assert replay(Fraction(12), 28, 24, 21) == 1
    assert roots(6, 3, 6) == [0]  # boundary, D=0
    assert roots(12, 8, 9) == [12] and replay(Fraction(12), 12, 8, 9) == 1
    assert 2 <= lo <= hi
    candidates = screened = squares = large = 0
    best = (Fraction(0),)
    for s in range(lo, hi+1):
        S = s*s
        for x in range(s//2, s):
            for y in range((S-s)//(2*x)+1, min(s, (S+s-1)//(2*x)+1)):
                u = x*y
                D = 2*u-S
                d = x-y
                if D == 0 or D*d <= 0 or gcd(x,y,s) != 1:
                    continue  # 0 < V/N < 1 and d=0 implies |D|<1
                candidates += 1
                v = (s-x)*(s-y)
                if abs(D)*S*S >= u*(abs(d)*S+v):
                    continue
                screened += 1
                ns = roots(s, x, y)
                squares += bool(ns)
                for n in ns:
                    if n <= 0:
                        continue
                    assert replay(n, s, x, y) == 1
                    best = max(best, (n/S, s, x, y, n))
                    if n > S:
                        large += 1
                        print('large primitive root', s, x, y, n, flush=True)
    print('four runs, primitive s in', (lo,hi), 'candidates, screened, squares, large',
          candidates, screened, squares, large, 'best screened', best)


def main():
    N, a, c, s, x, y = symbols("N a c s x y", positive=True)
    check_runs(N, [a], a)
    check_runs(N, [s, s], s**2)
    check_runs(N, [a, a + c, c], (a + c) * (N * (a - c) + a * c))
    check_runs(N, [s-y, x, y, s-x],
               (s**2 - 2*x*y)*N**2 + x*y*(x-y)*N + x*y*(s-x)*(s-y))
    print("Symbolic folds and numerator differences agree for 1 to 4 runs.")
    for b in range(1, 21):
        step = Fraction(1, b * (b + 1))
        z = Fraction(1)
        for _ in range(b + 1):
            z += step
        z = 1 / z
        for _ in range(b):
            z += step
        if z != 1:
            raise ValueError(f"Upper-bound construction failed at b={b}")
    print("Return construction checked for b=1..20. Minimality remains open.")
    if bound := os.environ.get("BF_FOUR"):
        four_runs(int(os.environ.get("BF_FROM", "2")), int(bound))
    if os.environ.get("BF_FIVE") == "1":
        import verify_five
        verify_five.main()
    if os.environ.get("BF_THREE"):
        import check_three
        check_three.main()
    if os.environ.get("BF_RETRY"):
        import retry_three
        retry_three.main()
    if os.environ.get("BF_CERT"):
        import verify_three
        verify_three.main()
    if os.environ.get("BF_GPU"):
        import gpu_band
        gpu_band.main()
    if os.environ.get("BF_CUBE"):
        import cube
        cube.main()
    if os.environ.get("BF_POWER_BAND"):
        import power_band
        power_band.main()
    if os.environ.get("BF_POWER_GPU"):
        import power_gpu
        power_gpu.main()
    if os.environ.get("BF_SCOUT"):
        import probe
        probe.main()
    if os.environ.get("BF_BOX"):
        import boxes
        boxes.main()
    if os.environ.get("BF_BATCH"):
        import batch
        batch.main()
    if os.environ.get("BF_HEIGHTS"):
        import heights
        heights.main()
    if os.environ.get("BF_PEAK"):
        import peak
        peak.main()
    if os.environ.get("BF_ARC"):
        import arc
        arc.main()
    if os.environ.get("BF_CHECK_BOX"):
        import cover_box
        cover_box.main()
    if os.environ.get("BF_MID"):
        import mid
        mid.main()
    if os.environ.get("BF_MEET"):
        import meet
        meet.main()
    if os.environ.get("BF_HASH_MEET"):
        import hash_meet
        hash_meet.main()
    if os.environ.get("BF_CUTS"):
        import cuts
        cuts.main()
    if os.environ.get("BF_AUDIT_WIDE"):
        import audit_wide
        audit_wide.main()
    if os.environ.get("BF_FIVE_CUTS"):
        import five_cuts
        five_cuts.main()
    if os.environ.get("BF_VERIFY_MEET"):
        import verify_meet
        verify_meet.main()
    if os.environ.get("BF_PATH"):
        import path_moments
        path_moments.main()
    if os.environ.get("BF_GAIN13"):
        import gain13
        gain13.main()
    if os.environ.get("BF_AUDIT13"):
        import audit13
        audit13.main()
    if os.environ.get("BF_PREFIX285"):
        import prefix285
        prefix285.main()
    if os.environ.get("BF_EVEN220"):
        import even220
        even220.main()
    if os.environ.get("BF_AUDIT220"):
        import audit220
        audit220.main()
    if os.environ.get("BF_GROUP285") or os.environ.get("BF_RAW285"):
        import group285
        group285.main()
    if os.environ.get("BF_MOMENT6"):
        import moment6
        moment6.main()
    if os.environ.get("BF_AUDIT_MOMENT6"):
        import audit_moment6
        audit_moment6.main()
    if os.environ.get("BF_RISE"):
        import rise
        rise.main()
    if os.environ.get("BF_NET"):
        import window_check
        window_check.main()
    if os.environ.get("BF_PASSAGE"):
        import passage
        passage.main()
    if os.environ.get("BF_DOUBLE"):
        import double
        double.main()
    if os.environ.get("BF_TENSOR"):
        import tensor
        tensor.main()
    if os.environ.get("BF_CO3"):
        import co3_audit
        co3_audit.main()
    if os.environ.get("BF_SKEL"):
        import skeleton
        skeleton.main()
    if os.environ.get("BF_GAPS"):
        import gaps
        gaps.main()
    if os.environ.get("BF_DEPTH"):
        import depth
        depth.main()
    if os.environ.get("BF_TAIL"):
        import tail_depth
        tail_depth.main()
    if os.environ.get("BF_CHANNELS"):
        import channels
        channels.main()
    if os.environ.get("BF_TABLE"):
        import reschedule
        reschedule.main()
    if os.environ.get("BF_SUFFIX"):
        import suffix
        suffix.main()
    if os.environ.get("BF_FAST"):
        import fast_tail
        fast_tail.main()
    if os.environ.get("BF_WHOLE"):
        import whole
        whole.main()
    if os.environ.get("BF_FAMILY"):
        import families
        families.main()
    if os.environ.get("BF_AUDIT5"):
        import audit5
        audit5.main()
    if os.environ.get("BF_ENDPOINT5"):
        import endpoint5
        endpoint5.main()
    if os.environ.get("BF_CYCLIC"):
        import cyclic
        cyclic.main()
    if os.environ.get("BF_RANGE_CHECKS"):
        import range_checks
        range_checks.main()
    if os.environ.get("BF_FOURCO"):
        import four_cofactor
        four_cofactor.main()
    if os.environ.get("BF_FOURCORE"):
        import four_core
        four_core.main()
    if os.environ.get("BF_RESERVE"):
        import reserve
        reserve.main()
    if os.environ.get("BF_WEIGHT61"):
        import weight61
        weight61.main()
    if os.environ.get("BF_SIGN61"):
        import exponent61
        exponent61.main()
    if os.environ.get("BF_CERT61"):
        import cert61
        cert61.main()
    if os.environ.get("BF_BASETABLE"):
        import base_table
        base_table.main()
    if os.environ.get("BF_BASECHECK"):
        import check_bases
        check_bases.main()
    if os.environ.get("BF_NINETEEN"):
        import nineteen
        nineteen.main()
    if os.environ.get("BF_CERT19"):
        import cert19
        cert19.main()
    if os.environ.get("BF_AUDIT19"):
        import audit19
        audit19.main()
    if os.environ.get("BF_NEAR"):
        import near
        near.main()
    if os.environ.get("BF_BAND"):
        import band
        band.main()
    if os.environ.get("BF_COVER"):
        import coverage
        coverage.main()
    if os.environ.get("BF_MOMENT"):
        import check_moments
        check_moments.main()
    if os.environ.get("BF_SPECTRUM"):
        import spectrum
        spectrum.main()
    if os.environ.get("BF_CLIMB"):
        import climb
        climb.main()
    if os.environ.get("BF_SQUARE"):
        import squares
        squares.main()
    if os.environ.get("BF_VERIFY_RANGE"):
        import verify_range
        verify_range.main()
    if os.environ.get("BF_ENDPOINTS"):
        import endpoints
        endpoints.main()
    if os.environ.get("BF_PAIRPOWER"):
        import pairpower
        pairpower.main()
    if os.environ.get("BF_VERIFY_POWER"):
        import verify_power
        verify_power.main()


if __name__ == "__main__":
    main()
