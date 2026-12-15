"""One envelope per prime and orientation for additional B=285 rows."""
from collections import defaultdict
from pathlib import Path
import os
import subprocess
from prefix285 import candidates, factors, N
from moment6 import row as circle


def groups(lo, hi, only):
    data = defaultdict(list)
    counts = defaultdict(int)
    fs = factors(N)
    direction = int(os.getenv("BF_DIRECTION", "0"))
    assert direction in (-1, 0, 1)
    for key, (p, sign, d, s, k, E), options in candidates(315):
        if not lo <= d <= hi or only and only != p:
            continue
        if direction and direction != sign:
            continue
        assert all(2*abs(t[1]) < s for t in options)
        counts[p, sign] += bool(circle(285, s, dict(zip(fs, key[1:])), options))
        data[p, sign].append((d, s, k, E))
    out = []
    for (p, sign), entries in sorted(data.items(), reverse=True):
        d, s, k, E = zip(*entries)
        out.append((p, sign, max(d), max(s), min(k), max(E)))
        print("envelope", out[-1], len(entries), counts[p, sign], flush=True)
    assert out
    print("coverage", lo, hi, only, sum(map(len, data.values())), sum(counts.values()), flush=True)
    return out


def length_groups(hi, only):
    """Exclude *actual lengths* up to |n|+hi, even when the row cap is higher."""
    data = defaultdict(list)
    fs = list(factors(N))
    cap = int(os.environ["BF_LENGTH285"])
    assert 336 <= cap <= 502 and 1 <= hi <= 10
    for key, (_, _, _, s, k, E), options in candidates(335):
        if 2*s-k > cap:
            continue
        for p, n in zip(fs, key[1:]):
            if p not in (11, 13, 19) or only and p != only or k > abs(n)+hi:
                continue
            assert n and all(2*abs(t[1]) < s for t in options)
            # For short rows use the actual length restriction also in
            # the loss cap. Longer cases can keep the original cap.
            split = int(os.getenv("BF_SPLIT_K", "0"))
            if split and k < split:
                low = min(hi, split-1-abs(n))
                if low>0:
                    data[p, 1 if n>0 else -1, low].append((s,k,E))
                if abs(n)+hi < split:
                    continue
                kfloor=split
            else:
                kfloor=k
            data[p, 1 if n>0 else -1, hi].append((s,kfloor,E))
    out = []
    for (p, sign, loss), entries in sorted(data.items(), reverse=True):
        s, k, E = zip(*entries)
        out.append((p, sign, loss, max(s), min(k), max(E)))
        print("length envelope", cap, out[-1], len(entries), flush=True)
    assert out
    return out


def main():
    assert __debug__
    lo = int(os.getenv("BF_FROM", "7"))
    hi = int(os.getenv("BF_GROUP285", "0") or 0)
    audit = int(os.getenv("BF_RAW285", "0"))
    only = int(os.getenv("BF_PRIME", "0"))
    sec = int(os.getenv("BF_SEC", "600"))
    if os.getenv("BF_LENGTH285"):
        data = length_groups(audit or hi, only)
    else:
        data = groups(lo, audit or hi, only)
    if audit:
        from raw285 import sweep
        sweep(data, sec)
        return
    direct = os.getenv("BF_RAW_LENGTH") == "1"
    path = Path(__file__).with_name("RawLength.cs" if direct else "Gain13.cs").resolve()
    table = ";".join(",".join(map(str, row)) for row in data)
    script = """$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -notin 3,12) { throw 'Set mask 3 or 12' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_CSHARP)) -CompilerParameters $opt
    ([Gain13]::new()).Run285($env:BF_GROUPS,%d)
    """ % sec
    if direct:
        script=script.replace("[Gain13]::new()).Run285", "[RawLength]::new()).Run")
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                   check=True, timeout=sec+40, env=dict(os.environ, BF_CSHARP=str(path), BF_GROUPS=table))
