"""Integer log pairing search with a C# enumerator compiled in memory."""
from pathlib import Path
import os
import subprocess
from hashlib import sha256
import json


def main():
    cs = Path(__file__).with_name('Meet.cs').resolve()
    k = int(os.getenv('BF_K','10'))
    sec = int(os.getenv('BF_SEC','180'))
    lo,hi = int(os.getenv('BF_FROM','2')),int(os.environ['BF_MEET'])
    save = os.getenv('BF_SAVE')=='1'
    path = cs.with_name(f'meet-{k}-{lo}-{hi}.jsonl')
    if save and path.exists():
        raise FileExistsError(str(path))
    env = dict(os.environ, BF_MEET_SRC=str(cs), BF_MEET_OUT=str(path) if save else '')
    script = """$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -ne 3) { throw 'Set affinity mask 3' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_MEET_SRC)) -CompilerParameters $opt
    $run=[Meet]::new(%d,%d)
    $run.Run(%d,%d,$env:BF_MEET_OUT)
    """ % (k,sec,lo,hi)
    subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],
                   check=True,env=env,timeout=sec+60)
    if save:
        rows = list(map(json.loads,path.read_text(encoding='utf-8-sig').splitlines()))
        assert all(lo<=b<=hi and 0<s<b and 4<=mi<=ma<=k for b,s,mi,ma,z in rows)
        print('Saved',len(rows),'rows',sha256(path.read_bytes()).hexdigest(),flush=True)
