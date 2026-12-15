"""Replay loss ten with a different radix, solver and energy increment."""
from array import array
from math import gcd
import os
from time import monotonic,sleep
from audit13 import KERNEL, Sweep, Device, SIZE, CAP, upload

N=285*286
cases={13:(255,55,2592456,84123793880),11:(248,67,1518424,82494608765)}
# Host scheduling and raw recurrence shared with audit13. Read two limbs,
# solve after cancellation with modular inverses. No progression tables.
SOLVE=r"""
    L u=p.x[idx],v=p.v[idx];
    if(idx<7){
        u+=(L)base*p.x[idx+1];
        v+=(L)base*p.v[idx+1];
    }
    if(u%scale || v%scale){atomicAdd(counts+1,1u);return;}
    I a=(u/scale)%inc,b=(v/scale)%inc;
    I step=inc,start=1;
    if(!a){
        if(b)return;
        step=1;
    }else{
        if(a%PRIME==0){
            if(b%PRIME)return;
            a/=PRIME;b/=PRIME;step/=PRIME;
        }
        start=step-((b*table[a])%step);
    }
"""
class Replay(Sweep):
    def __init__(self,device,stop,p,S,E):
        self.device,self.stop,self.prime=device,stop,p
        self.width,self.deficit,self.bound=7,10,S
        self.base=base=p**7
        assert base*base<2**63 and (N*N+S+2)*base<2**63
        assert CAP*S<2**32 and S<512
        defs=dict(BASE_VALUE=base,PRIME=p,DENOM=N,SUBTOTAL=S,ENERGY=E)
        head="".join(f"#define {key} {val}\n" for key,val in defs.items())
        start=KERNEL.index("    I x=p.x[idx]")
        end=KERNEL.index("    if(start<lo)")
        prog=KERNEL[:start]+SOLVE+KERNEL[end:]
        prog=prog.replace("w*w*w-z*z*z","r*(w*w+w*z+z*z)")
        self.kernel=device.build(head+prog,"extend")
        self.x=device.alloc(SIZE*CAP)
        self.y=device.alloc(SIZE*CAP)
        self.counts=device.alloc(8)
        tab=array("I",(0 if a%p==0 else pow(a,-1,p*p) for a in range(p*p)))
        self.table=device.alloc(4*len(tab))
        upload(device,self.table,tab)


def control(p,s,k,E,seed):
    # Unbounded signed integers. Test every digit directly.
    hist=[0]*33
    def visit(j,u,v,a,b,e):
        assert j<28
        hist[j]+=1
        if hist[j]>120000:
            raise OverflowError
        mod=p**max(0,2*j+3-10)
        z=a-b
        for r in range(1,s-a-(k-j-1)//2+1):
            w=z+r
            h=e+w**3-z**3
            if h+abs(w)**3>E:
                break
            if (r*u+v)%mod==0:
                visit(j+1,r*u+v,N*N*u,b,a+r,h)
    visit(2,*seed)
    return hist


def main():
    assert __debug__
    p=int(os.environ['BF_REDO285'])
    s,k,E,expected=cases[p]
    start=monotonic()
    stop=start+int(os.environ['BF_SEC'])
    seeds=[]
    # Digits descending by second digit, then descending by first digit.
    for b in range(s,0,-1):
        for a in range(s,0,-1):
            e=2*a**3-(a-b)**3
            if e+abs(a-b)**3<=E:
                seeds.append((N*N+b*(a-N),N*N*(a-N),a,b,e))
    device=Device()
    try:
        runner=Replay(device,stop,p,s,E)
        tests=[]
        for row in seeds[::max(1,len(seeds)//80)]:
            if monotonic()>stop:
                raise TimeoutError
            try:
                ref=control(p,s,k,E,row)
            except OverflowError:
                continue
            assert ref==runner.group(k,[row])
            tests.append(sum(ref))
            if len(tests)>=4 and max(tests)>5000:
                break
        print('direct controls',p,tests,flush=True)
        assert tests and max(tests)>100
        hist=[0]*33
        for i in range(0,len(seeds),12):
            t=monotonic()
            h=runner.group(k,seeds[i:i+12])
            hist=[a+b for a,b in zip(hist,h)]
            sleep(0.3*(monotonic()-t))
        assert hist[2]==len(seeds)
        print("Replay",p,sum(hist),hist,round(monotonic()-start,2),flush=True)
        if expected:
            assert sum(hist)==expected
        print("Completed replay",p)
    finally:
        device.close()
