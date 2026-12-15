"""Independent raw integer arithmetic for grouped B=285 envelopes."""
from time import monotonic, sleep
from audit13 import Sweep, Device
from prefix285 import N


def sweep(groups, sec):
    stop = monotonic()+sec
    for p, sign, d, s, length, energy in groups:
        assert length > 3 and 1 <= d <= 15
        start = monotonic()
        seeds = []
        for r in range(1, s+1):
            first = r+N*sign
            if first % p**max(0, 3-d) or 2*r**3 > energy:
                continue
            for t in range(1, s+1):
                x = t*first+N*N
                e = 2*r**3+(t-r)**3
                if x % p**max(0, 5-d) or e+abs(t-r)**3 > energy:
                    continue
                seeds.append((x, N*N*first, r, t, e))
        device = Device()
        try:
            check = Sweep(device, stop, p, N, s, energy, s, d)
            hist = [0]*33
            size = 256 if d <= 8 else 48 if d == 9 else 10
            for begin in range(0, len(seeds), size):
                t = monotonic()
                h = check.group(length, seeds[begin:begin+size])
                hist = [a+b for a, b in zip(hist, h)]
                sleep(0.3*(monotonic()-t))
            assert hist[2] == len(seeds)
            print("Raw envelope", p, sign, d, s, length, energy, "deepest",
                  max(i for i, n in enumerate(hist) if n), "from pairs", sum(hist),
                  "seconds", round(monotonic()-start, 3), flush=True)
        finally:
            device.close()
    print("Raw envelopes complete", len(groups))
