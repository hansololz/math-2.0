"""Drive the directional gain search with checked C# arithmetic."""
import os,subprocess
from pathlib import Path


def main():
    B=int(os.environ["BF_RISE"])
    p=int(os.environ["BF_PRIME"])
    sign=int(os.environ["BF_DIR"])
    goal=int(os.environ['BF_GOAL'])
    cost=int(os.environ["BF_COST"])
    loss=int(os.environ["BF_LOSS"])
    sec=int(os.getenv("BF_SEC","180"))
    cs=Path(__file__).with_name('Rise.cs').resolve()
    env=dict(os.environ,BF_RISE_CS=str(cs))
    script="""$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -ne 3) { throw 'Set affinity mask 3' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_RISE_CS)) -CompilerParameters $opt
    $run=[Rise]::new(%d,%d,%d,%d,%d,%d)
    $run.Run(%d)
    """ % (B*(B+1),p,cost,loss,goal,sec,sign)
    subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],
                   check=True,env=env,timeout=sec+45)
