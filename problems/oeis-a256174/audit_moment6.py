"""Replay the circular inequalities from trace counts, without the pilot arithmetic."""
from math import prod, isqrt
from fractions import Fraction
from pathlib import Path
from time import monotonic
import json
import os


def bound(s,d,k,h,N,trace):
    size=2*s
    assert 4*h==4*s*d+k*k-s**4
    Q=Fraction(s**3,6)-Fraction(2*h,s)
    assert Q>=0
    # The scaled count contains V and the fourth moment with no constants.
    def scale(D):
        return (48*D-Fraction(2*s**6,15))/size+size**2*Q/2-3*Q**2/size
    high=scale(N**2*(trace-h))
    low=scale((N**2-s*s)*(trace-h))
    offset=N*k-int(Fraction(h*N+d*s*s,N*N-s*s))
    a=Fraction(max(offset,0),size)
    w=0
    while w<s and (w+1)**2<=2*a:w+=1
    if high-Q**2/size<24*w*(a*a-a*w*w/3+Fraction(w**4,20)):
        return False
    H=1
    while 2*H**3<3*Q:H+=1
    v=isqrt(int(Q/s))+1
    if v>1 and (v-1)**2==Q/s:v-=1
    R=(Fraction(100000*s,314159))**2
    if low>Q*(12*R+H**2):return False
    # Discriminant test on the quadratic in sqrt(tail energy).
    w=9*R-H**2-2*H*v-3*Q/s
    z=low-12*R*Q-3*Q**2/(4*s)
    return w<=0 or z*w*size**2<=Q**3


def main():
    assert __debug__
    from moment6 import row
    # Machin's identity with alternating series truncated down and up.
    def series(n,m):
        return sum(Fraction((-1)**i,(2*i+1)*n**(2*i+1)) for i in range(m))
    assert 16*series(5,6)-4*series(239,3)>Fraction(314159,100000)
    stop=monotonic()+int(os.getenv('BF_SEC','60'))
    n=t=a=b=0
    for line in Path(__file__).with_name("box-201-300.jsonl").read_text().splitlines():
        B,pr,_,records=json.loads(line)
        N=B*(B+1)
        for s,vec,op in records:
            if monotonic()>stop:raise TimeoutError(B)
            p=prod(q**i for q,i in zip(pr,vec) if i>0)
            r=prod(q**(-i) for q,i in zip(pr,vec) if i<0)
            trace=Fraction((N*N*(p-r))**2,p*r)-(s*N)**2
            good=[k for d,k,h in op if bound(s,d,k,h,N,trace)]
            assert good==row(B,s,dict(zip(pr,vec)),op)
            n+=1;t+=len(op);a+=bool(good);b+=len(good)
    print('Circular audit',n,t,a,b)
    assert (n,t,a,b)==(8997,14116,7571,10136)
