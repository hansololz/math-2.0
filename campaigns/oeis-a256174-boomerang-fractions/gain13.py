"""Exact necessary tests on the remaining row at B=272."""
from pathlib import Path
import os
import subprocess
from batch import rows


def main():
    if not __debug__:
        raise RuntimeError("enable assertions")
    row, = [t for t in rows(272, 272) if t[1] == 243]
    assert row[2:6] == ({2: 21, 3: 5, 7: -50, 13: 50, 17: -18}, 51, 60, 2125530)
    assert all(t[0] == 4428714 and abs(t[1]) <= 13 for t in row[-1])
    assert 272*273 == 74256 == 13*5712 and 2*243**3 - 6*4428714 == row[5]
    lo = int(os.getenv("BF_FROM", "51"))
    hi = int(os.environ["BF_GAIN13"])
    sec = int(os.getenv("BF_SEC", "300"))
    path = Path(__file__).with_name("Gain13.cs").resolve()
    script = """$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -notin 3,12) { throw 'Set mask 3 or 12' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_CSHARP)) -CompilerParameters $opt
    ([Gain13]::new()).Run(%d,%d,%d)
    """ % (lo, hi, sec)
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script],
                   check=True, timeout=sec+40, env=dict(os.environ, BF_CSHARP=str(path)))
