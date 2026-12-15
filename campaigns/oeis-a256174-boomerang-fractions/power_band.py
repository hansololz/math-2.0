"""Compile the reviewed local C# source with arithmetic overflow checks."""
from pathlib import Path
import os
import subprocess


def main():
    cs = Path(__file__).with_name("PowerBand.cs").resolve()
    opts = [int(os.environ.get(key,default)) for key,default in (
        ('BF_POWER_BAND',100),('BF_CUT',20000),('BF_SEC',60),('BF_MFROM',1))]
    env = dict(os.environ, BF_POWER_SRC=str(cs))
    script = """$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -notin 3,12) { throw 'Set affinity mask 3 or 12' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_POWER_SRC)) -CompilerParameters $opt
    $run=[PowerBand]::new(%d,%d,%d)
    $run.Run(%d)
    """ % tuple(opts)
    subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],
                   check=True,env=env,timeout=opts[2]+60)
