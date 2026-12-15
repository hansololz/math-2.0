"""Drive the streaming peak experiment from cached multiplier lists."""
from pathlib import Path
import os
import subprocess
from batch import rows
from audit_cost import costs
from audit_sieve import factors

def main():
    b=int(os.environ['BF_PEAK'])
    p=int(os.getenv('BF_PRIME',max(factors(b*(b+1)))))
    lo=int(os.getenv('BF_LS','1'))
    hi=int(os.getenv('BF_HS',str(b-1)))
    sec=int(os.getenv('BF_SEC','90'))
    cap=int(os.getenv('BF_EC',str(2*b)))
    rcap=int(os.getenv('BF_RC','0'))
    spec=[]
    windows=[]
    reqs=[]
    fs=factors(b*(b+1))
    assert fs[p]==1
    keys=sorted(fs,key=lambda q:q**fs[q])
    for B,s,z,mi,ma,en,op in rows(b,b):
        if not lo<=s<=hi or 2*s-mi>cap or 2*s-mi<rcap:continue
        if os.getenv('BF_SIGNED'):
            if z[p]!=int(os.environ['BF_SIGNED']):continue
        a=costs(b,s,z,mi,ma,fs,en,p)
        if not a:continue
        reqs.append(a[2])
        N=b*(b+1)
        low=min(N*delta-(h*N+d*s*s+N*N-s*s-1)//(N*N-s*s) for d,delta,h in op)
        high=max(N*delta+(h*N+d*s*s+N*N-s*s-1)//(N*N-s*s) for d,delta,h in op)
        windows.append((max(h for d,delta,h in op),max(0,low),high))
        spec.append((s,mi,ma,z[p],en,*(z[q] for q in keys)))
    if not spec:raise ValueError('no input')
    pr=[q**fs[q] for q in keys]
    mins=[min(pay[q] for pay in reqs) if q!=p else 0 for q in keys]
    if os.getenv('BF_PLAIN'):
        # Synthetic loose limits, to compare unconditional costs with heights.py.
        h=int(os.getenv('BF_PLAIN'))
        assert 2*h>cap
        spec=[(h,2*h-cap,2*h,0,2*h**3)]
        mins=[0]*len(fs)
    print('B,p,lo,hi,cap,rows,primes,charges',b,p,lo,hi,cap,len(spec),pr,mins,flush=True)
    base=Path(__file__).resolve().parent
    stem=f'peak-{b}-{p}-{lo}-{hi}-{rcap}-{cap}'
    if os.getenv('BF_SIGNED'):stem+='-n'+os.environ['BF_SIGNED']
    if os.getenv('BF_PLAIN'):stem+='-plain'
    if os.getenv('BF_WINDOW'):stem+='-proj'
    inp=base/(stem+'.in')
    inp.write_text(''.join(' '.join(map(str,x))+'\n' for x in [pr,mins,*spec]),encoding='ascii')
    opts=dict(os.environ,BF_SRC=str(base/'Peak.cs'),BF_INPUT=str(inp))
    if len(spec)==1 and not os.getenv('BF_PLAIN') and os.getenv('BF_WINDOW'):
        opts['BF_PROJECTION']=' '.join(map(str,windows[0]))
        print('projection limits',windows[0],flush=True)
    run="""$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -ne 3) { throw 'Set affinity mask 3' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_SRC)) -CompilerParameters $opt
    $job=[Peak]::new(%d,%d,%d,$env:BF_INPUT)
    $job.Run()
    """%(b,p,sec)
    def run_search():
        subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',run],
                       check=True,env=opts,timeout=sec+45)
    opts.pop('BF_PEAK_AUDIT_PATH',None)
    if os.getenv('BF_PEAK_AUDIT'):
        import tempfile
        import audit_peak
        assert __debug__ and len(spec)==1 and 'BF_PROJECTION' in opts
        with tempfile.TemporaryDirectory(dir=base) as td:
            f=Path(td)/'parts.bin'
            opts['BF_PEAK_AUDIT_PATH']=str(f)
            run_search()
            audit_peak.verify(f,b,p,spec[0],sec)
    else:
        run_search()
