"""Independent short-prefix exclusions beyond the midpoint range at B=285."""
from collections import Counter
from math import gcd
from time import monotonic
import os

from audit_cost import costs
from audit_sieve import factors
from batch import rows

B = 285
N = B*(B+1)


def raw(p, sign, slack, mass, length, energy, stop, limit):
    """Top continuant and previous scaled top, full integers."""
    count = depth = 0
    mod = [p**max(0, 2*j+1-slack) for j in range(length)]
    def visit(j, x, v, a, b, e):
        nonlocal count, depth
        count += 1
        if count > limit or j+1 >= length:
            raise OverflowError
        if count % 16384 == 0 and monotonic() > stop:
            raise TimeoutError("incomplete raw")
        if j > depth:
            depth = j
        m = mod[j+1]
        g = gcd(x, m)
        if v % g:
            return
        q = m//g
        r = 1+(-1-(v//g)*pow(x//g, -1, q)) % q
        z = a-b
        for i in range(r, mass-a-(length-j-1)//2+1, q):
            w = z+i
            ee = e+w*w*w-z*z*z
            if ee+abs(w)**3 > energy:
                break
            visit(j+1, i*x+v, N*N*x, b, a+i, ee)
    try:
        visit(0, 1, N*sign, 0, 0, 0)
    except OverflowError:
        return None
    return count, depth


def primitive(p, sign, slack, mass, length, energy, stop, limit):
    """Divide each step by its actual common factor, try all residues."""
    count = depth = 0
    pp = p*p
    todo = [(0, 1, sign, slack, 0, 0, 0)]
    while todo:
        j, x, y, budget, total, z, e = todo.pop()
        count += 1
        if count > limit or j+1 >= length:
            return None
        if count % 16384 == 0 and monotonic() > stop:
            raise TimeoutError("incomplete primitive")
        depth = max(depth, j)
        # Only a high avoids a drop from a unit top. After a drop
        # the top is still a unit, so one more loss is necessary.
        unit = x % p != 0
        if unit and budget == 0:
            continue
        step = p if unit and budget < 3 and length-j >= 2 else 1
        bound = mass-(total+z)//2-(length-j-1)//2
        bottom = N*x
        top = N*y
        for r in range(step, bound+1, step):
            t = z+r
            left = e+r*(z*z+z*t+t*t)
            if left+abs(t*t*t) > energy:
                break
            u = top+x*r
            div = 1
            b = budget-2
            if u % p == 0:
                div = p
                b += 1
                if not unit and u % pp == 0:
                    div = pp
                    b += 1
            if b < 0:
                continue
            if b == 0 and (u//div) % p:
                continue
            todo.append((j+1, u//div, bottom//div, b, total+r, -t, left))
    return count, depth


def candidates(cap):
    fs = factors(N)
    assert list(fs) == [2, 3, 5, 11, 13, 19] and set(fs.values()) == {1}
    for b, s, z, k, K, E, options in rows(B, B):
        if 2*s-k <= cap or not costs(B, s, z, k, K, fs, E, 19):
            continue
        n, p = max((abs(z[p]), p) for p in (11, 13, 19))
        assert K > n
        yield (s, *z.values()), (p, 1 if z[p]>0 else -1, K-n, s, k, E), options


def main():
    assert __debug__
    start = monotonic()
    stop = start+float(os.getenv("BF_SEC", "300"))
    first = int(os.getenv("BF_FROM", "1"))
    last = int(os.environ["BF_PREFIX285"])
    limit = int(os.getenv("BF_LIMIT", "20000000"))
    cap = int(os.getenv("BF_RC", "316"))-1
    from moment6 import row as circle
    fs = factors(N)
    seen = set()
    totals = Counter()
    data = sorted(candidates(cap), key=lambda t: t[1][2])
    for key, args, options in data:
        assert key not in seen
        seen.add(key)
        slack = args[2]
        if slack < first or slack > last:
            continue
        if monotonic() > stop:
            raise TimeoutError(("incomplete", key))
        kept = bool(circle(B, key[0], dict(zip(fs, key[1:])), options))
        a = raw(*args, stop, limit)
        b = primitive(*args, stop, limit) if a else None
        print("row", key, "p/sign/slack", args[:3], "raw", a, "primitive", b,
              "circle", kept, "seconds", round(monotonic()-start, 2), flush=True)
        totals["rows"] += 1
        if a and b:
            totals["excluded"] += 1
            totals["extra"] += int(kept)
            totals["raw"] += a[0]
            totals["primitive"] += b[0]
    print("Prefix comparison", cap, first, last, len(seen), dict(totals), flush=True)
