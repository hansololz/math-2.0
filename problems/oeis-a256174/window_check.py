"""Drive the streaming peak experiment from cached multiplier lists."""
from pathlib import Path
import os
import subprocess
from batch import rows
from audit_cost import costs,capacity,price
from audit_sieve import factors

def discounts(b,s,mi,keys,fs,E,w,mins,zz,partial,bound):
    matrix=[[0 for _ in range(s+1)] for q in keys]
    for i,q in enumerate(keys):
        if not mins[i]:continue
        high=q**fs[q]
        costs0={r:max(partial[i],min(v,mins[i])) for r,v in w[q].items() if r**3<=2*E}
        t=b*(b+1)//high
        def passes():
            def fare(sg,f):
                return price(q,high,sg*t,costs0,bound,s-mi//2,f)
            if partial[i]:
                return min(fare(1,False),fare(1,True)+fare(-1,True))>=mins[i]
            return fare(1 if zz[i]>=0 else -1,True)>=mins[i]
        assert passes()
        for r in sorted(costs0,reverse=True):
            low,top=partial[i],costs0[r]
            while low<top:
                costs0[r]=(low+top)//2
                if passes():top=costs0[r]
                else:low=costs0[r]+1
            costs0[r]=low
        assert passes()
        if not zz[i] and not s%high:raise ValueError('all-high case')
        for r,v in costs0.items():
            matrix[i][r]=v
    return matrix


def main():
    b=int(os.environ['BF_NET'])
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
    kmin=int(os.getenv('BF_MIN_K','1'))
    kmax=int(os.getenv('BF_MAX_K',str(2*b)))
    climb=int(os.getenv('BF_CLIMB285','0'))
    if climb:
        assert b==285 and p==19 and 1<=climb<=100 and os.getenv('BF_NET285')=='1'
        assert 336<=rcap<=cap<=502 and kmin==1 and kmax==2*b
    assert 1<=kmin<=kmax
    assert fs[p]==1
    keys=sorted(fs,key=lambda q:q**fs[q])
    for B,s,z,mi,ma,en,op in rows(b,b):
        if not lo<=s<=hi:continue
        if climb:
            if not 336<=2*s-mi<=502 or abs(z[19])<climb:continue
            cost=2*s-max(mi,8+max(abs(z[r]) for r in (11,13,19)))
            if not rcap<=cost<=cap:continue
        elif 2*s-mi>cap or 2*s-mi<rcap:continue
        if os.getenv('BF_SIGNED'):
            if z[p]!=int(os.environ['BF_SIGNED']):continue
        mi=max(mi,kmin)
        ma=min(ma,kmax)
        if mi>ma:continue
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
    partial=[0]*len(keys)
    mins=[min(pay[q] for pay in reqs) if q!=p else 0 for q in keys]
    cyclic=os.getenv('BF_CYCLIC_FEE')
    if cyclic:
        from cyclic import fees272,credits272,credits220,verify_prices
        assert len(spec)==1
        assert not any(os.getenv('BF_'+v) for v in ('PLAIN','BOTH','CAPS','DISCOUNTS'))
        s,mi,ma,_,E,*zz=spec[0]
        verify_prices()
        if b==272:
            assert p==17 and pr==[3,7,13,16,17]
            mins=fees272(s,mi,dict(zip(keys,zz)))
            allocate=credits272
            if os.getenv('BF_EARLY13')=='1':
                assert s==243 and 52<=mi<=ma<=53 and zz[2]==50 and E==2125530
                assert 169**3>2*E and 2*103**3>E and os.getenv('BF_TIGHT')=='1'
                mins[2]=48
                allocate=lambda r:credits272(r,True)
        else:
            assert b==220 and p==13 and pr==[4,5,11,13,17]
            assert s==196 and 31<=mi<=ma<=50 and zz==[-59,22,-12,-1,13]
            mins=[4,16,52,0,32]
            allocate=credits220
    if os.getenv('BF_BOTH'):
        assert len(spec)==1
        s,mi,ma,_,E,*zz=spec[0]
        _,_,bound,weights=capacity(b,s,dict(zip(keys,zz)),mi,fs,E)
        for i,q in enumerate(keys):
            if q==p:continue
            high=pr[i]
            costs0={r:w for r,w in weights[q].items() if r**3<=2*E}
            t=b*(b+1)//high
            sides=[price(q,high,sgn*t,costs0,bound,s-mi//2,True) for sgn in (1,-1)]
            internal=price(q,high,t,costs0,bound,s-mi//2,False)
            count=max(0,mi-abs(zz[i]))
            joint=min(internal,sum(sides),count*(high-1))
            if joint>mins[i]:
                mins[i]=joint
                partial[i]=(joint+count-1)//count
                assert partial[i]<=high-1
        print('two-sided partial',partial,flush=True)
    if os.getenv('BF_PLAIN'):
        # Synthetic loose limits, to compare unconditional costs with heights.py.
        h=int(os.getenv('BF_PLAIN'))
        assert 2*h>cap
        spec=[(h,2*h-cap,2*h,0,2*h**3)]
        mins=[0]*len(fs)
    print('B,p,lo,hi,cap,rows,primes,charges',b,p,lo,hi,cap,len(spec),pr,mins,flush=True)
    base=Path(__file__).resolve().parent
    stem=f'net-{b}-{p}-{lo}-{hi}-{rcap}-{cap}'
    if climb:stem+=f'-climb{climb}'
    if os.getenv('BF_SIGNED'):stem+='-n'+os.environ['BF_SIGNED']
    if os.getenv('BF_PLAIN'):stem+='-plain'
    if os.getenv('BF_WINDOW'):stem+='-proj'
    if os.getenv('BF_BOTH'):stem+='-both'
    if cyclic:stem+='-cyclic'
    if os.getenv('BF_MIN_K') or os.getenv('BF_MAX_K'):stem+=f'-k{kmin}-{kmax}'
    inp=base/(stem+'.in')
    inp.write_text(''.join(' '.join(map(str,x))+'\n' for x in [pr,mins,*spec]),encoding='ascii')
    opts=dict(os.environ,BF_SRC=str(base/'Window.cs'),BF_INPUT=str(inp))
    opts['BF_PARTIAL']=' '.join(map(str,partial))
    if cyclic:
        opts['BF_ALLOC']=' '.join(str(c) for r in range(1,s+1) for c in allocate(r))
    if len(spec)==1 and not os.getenv('BF_PLAIN') and os.getenv('BF_WINDOW'):
        opts['BF_PROJECTION']=' '.join(map(str,windows[0]))
        print('projection limits',windows[0],flush=True)
    if os.getenv('BF_CAPS'):
        assert os.getenv('BF_BOTH') and len(spec)==1
        amounts=discounts(b,s,mi,keys,fs,E,weights,mins,zz,partial,bound)
        opts['BF_DISCOUNTS']=' '.join(str(k) for a in amounts for k in a)
    run="""$ErrorActionPreference='Stop'
    $mask=(Get-Process -Id $PID).ProcessorAffinity
    if ($mask -ne 3 -and !($mask -eq 12 -and ($env:BF_RAY220 -eq '1' -or $env:BF_NET285 -eq '1'))) { throw 'Check CPU mask' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_SRC)) -CompilerParameters $opt
    $job=[Window]::new(%d,%d,%d,$env:BF_INPUT)
    $job.Run()
    """%(b,p,sec)
    subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',run],
                    check=True,env=opts,timeout=sec+45)
