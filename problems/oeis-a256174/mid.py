"""Verification data for the midpoint enumeration, using fresh price bounds."""
from pathlib import Path
from heapq import heappop,heappush
from functools import lru_cache
import os
import subprocess
from batch import rows
from audit_sieve import factors

@lru_cache(None)
def price(B,p,sign,lim,first,side):
    # Keep both parity costs. For each ray retain all nondominated pairs.
    N=B*(B+1)
    f=factors(N)
    q=p**f[p]
    T=N//q
    others=[r**e for r,e in f.items() if r**e<q]
    larger=[r**e for r,e in f.items() if r**e>q]
    fees=[]
    for r in range(q,lim+1,q):
        w=q-1 if any(r%d==0 for d in larger) else r-1-sum(d-1 for d in others if r%d==0)
        assert w>=q-1
        fees.append((r,w))
    # Top/bottom of the input. Boundary first and internal first separately.
    frontier=[(0,0,1,0,False),(0,0,1,sign%p,True)]
    seen={}
    while frontier:
        total,a,x,y,edge=heappop(frontier)
        b=total-a
        if not x:return total
        key=(y*pow(x,-1,p)%p,edge)
        if any(u<=a and v<=b for u,v in seen.get(key,[])):continue
        seen.setdefault(key,[]).append((a,b))
        for r,w in fees:
            if a+w>side or edge and r>first:continue
            u=(x*(r//q)+T*y)%p
            v=T*x%p
            heappush(frontier,(total+w,b,u,v,False))
    return 10**6

def prepare(B,s,z,mi,ma,E,op,core):
    f=factors(B*(B+1))
    assert core==max(f) and f[core]==1
    lim=max(i for i in range(s+1) if i**3<=4*E)
    first=max(i for i in range(s//2+1) if 2*i**3<=E)
    rates=[]
    for p,e in f.items():
        q=p**e
        w=price(B,p,1 if z[p]>=0 else -1,lim,first,s-mi//2)
        if z[p]==0 and s%q==0:w=min(w,(q-1)*mi)
        rates.append(w)
    if sum(rates)>2*s-mi:return None
    if any(abs(z[p])+f[p]>f[p]*ma for p in f):raise ValueError('bounds')
    N=B*(B+1)
    low=10**18
    high=0
    for d,t,h in op:
        eps=(h*N+d*s*s+N*N-s*s-1)//(N*N-s*s)
        low=min(low,t*N-eps);high=max(high,t*N+eps)
    return (s,mi,ma,z[core],E,max(item[-1] for item in op),max(low,0),high,*z.values(),*rates[:-1])

def collect(B):
    f=factors(B*(B+1))
    prime=max(f)
    data=[]
    count=0
    for b,s,z,mi,ma,E,op in rows(B,B):
        count+=1
        entry=prepare(B,s,z,mi,ma,E,op,prime)
        if entry:data.append(entry)
    return count,data

def main():
    assert __debug__
    B=int(os.environ['BF_MID'])
    sec=int(os.getenv('BF_SEC','300'))
    f=factors(B*(B+1))
    n,items=collect(B)
    print('total',B,n,'charges left',len(items),flush=True)
    path=Path(__file__).parent.resolve()
    cap=int(os.getenv('BF_EC',str(2*B)))
    mincap=int(os.getenv('BF_RC','0'))
    low=int(os.getenv('BF_LS','1'))
    high=int(os.getenv('BF_HS',str(B-1)))
    signed=os.getenv('BF_SIGNED')
    name=f'mid-{B}-{mincap}-{cap}-{low}-{high}'
    if signed:name+='-n'+signed
    todo=[z for z in items if mincap<=2*z[0]-z[1]<=cap and low<=z[0]<=high
          and (not signed or z[3]==int(signed))]
    if not todo:
        if items:raise ValueError('empty selection')
        print('no survivors before midpoint test')
        return
    print(name,len(todo),'rows',flush=True)
    if os.getenv('BF_PREP'):return
    file=path/(name+'.in')
    values=[[p**e for p,e in f.items()],*todo]
    file.write_text(''.join(' '.join(map(str,x))+'\n' for x in values),encoding='ascii')
    env=dict(os.environ,BF_MIDFILE=str(file),BF_CSHARP=str(path/'Middle.cs'))
    script="""$ErrorActionPreference='Stop'
    if ((Get-Process -Id $PID).ProcessorAffinity -ne 3) { throw 'Set mask 3' }
    $opt=New-Object System.CodeDom.Compiler.CompilerParameters
    $opt.GenerateInMemory=$true
    $opt.CompilerOptions='/checked+ /optimize+'
    [void]$opt.ReferencedAssemblies.Add('System.Numerics.dll')
    [void]$opt.ReferencedAssemblies.Add('System.dll')
    Add-Type -TypeDefinition ([IO.File]::ReadAllText($env:BF_CSHARP)) -CompilerParameters $opt
    $job=[Middle]::new([int]$env:BF_MID,%d,$env:BF_MIDFILE)
    $job.Check()
    """%sec
    subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',script],check=True,
                    env=env,timeout=sec+40)
