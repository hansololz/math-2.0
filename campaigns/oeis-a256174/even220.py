"""Preparation and finite fee checks for reverse projection on B=220."""
from pathlib import Path
import os
import subprocess
from batch import rows
from cyclic import credits220


def fees():
    N = 220*221
    table = []
    for p, i, cap, n in ((5, 1, 16, 22), (11, 2, 52, 12), (13, 3, 60, 1), (17, 4, 32, 13)):
        charges = []
        for r in range(1, 197):
            f = credits220(r)
            if r % 13 == 0:
                f[3] = r-1-sum(f)
            assert sum(f) <= r-1
            c = f[i]
            assert c >= p-1 if not r % p else c == 0
            charges.append(c)
        assert (31-n)*(p-1) >= cap
        work = [(1, 0, 0)]
        tested = 0
        while work:
            x, y, cost = work.pop()
            tested += 1
            assert x % p
            for r in range(p, 197, p):
                if cost+charges[r-1] < cap:
                    work.append((r//p*x+(N//p)**2*y, x, cost+charges[r-1]))
        print("fee", p, cap, tested, flush=True)
        table.extend(charges)
    return ",".join(map(str, table))


def main():
    assert __debug__
    data, = [t for t in rows(220, 220) if t[1] == 196]
    assert data[2:6] == ({2:-59, 5:22, 11:-12, 13:-1, 17:13}, 31, 50, 899972)
    assert 2*77**3 > data[5]
    N = 220*221
    for d, delta, h in data[6]:
        assert delta in (14, 16, 18) and h*N+d*196**2 < 3000*(N*N-196**2)
    lo = int(os.getenv("BF_FROM", "31"))
    hi = int(os.environ["BF_EVEN220"])
    sec = int(os.getenv("BF_SEC", "300"))
    path = Path(__file__).with_name("Even220.cs").resolve()
    script = """$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -notin 3,12) { throw 'Set mask 3 or 12' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_CSHARP)) -CompilerParameters $opt
    ([Even220]::new()).Run(%d,%d,%d,$env:BF_FEETABLE)
    """ % (lo, hi, sec)
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                   check=True, timeout=sec+40,
                   env=dict(os.environ, BF_CSHARP=str(path), BF_FEETABLE=fees()))
