"""Circular path bounds for the sixth alternating subsequence count."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import isqrt,prod
from time import monotonic
import os

from batch import rows
from check_moments import counts


def up_root(x,n):
    a,b=0,1
    while b**n<x:
        b*=2
    while a+1<b:
        c=(a+b)//2
        if c**n>=x:b=c
        else:a=c
    return b


def limits(m,Q,j):
    # Lower and upper bounds for 12 V + integral y^4.
    assert Q>=0
    mu=F(j,m)
    h=min(m//2,isqrt(int(2*mu)))
    low=Q*Q/m+24*(h*mu**2-mu*h**3/3+F(h**5,20))
    R=F((50000*m)**2,314159**2)
    H=up_root(3*Q/2,3)
    top=(12*R+H*H)*Q
    H1=up_root(2*Q/m,2)
    C=9*R-6*Q/m-2*H*H1-H**2
    if C>0:
        top=min(top,12*R*Q+3*Q*Q/(2*m)+Q**3/(C*m*m))
    base=F(m**6,23040)-m**3*Q/96+Q**2/16
    return base+m*low/48,base+m*top/48


def row(b,s,z,op):
    N=b*(b+1)
    L=prod(F(p)**a for p,a in z.items())
    g=1-F(s*s,N*N)
    a=N**4*(L+1/L-2)-s*s*N*N
    keep=[]
    for d,t,h in op:
        U=N*N*(a-h)
        Q=F(2*s**3-6*d,3)-F(t*t,2*s)
        j=max(0,N*t-(h*N+d*s*s)//(N*N-s*s))
        lo,hi=limits(2*s,Q,j)
        if hi>=g*U and lo<=U:keep.append(t)
    return keep


def main():
    assert __debug__
    cap=int(os.environ['BF_MOMENT6'])
    start=monotonic()
    end=start+float(os.getenv('BF_SEC','60'))
    assert 1<=cap<=10
    num=0
    for s in range(1,cap+1):
        for chosen in combinations(range(2*s),s):
            if num%512==0 and monotonic()>end:raise TimeoutError(num)
            bits=[0]*(2*s)
            for i in chosen:bits[i]=1
            D,d=counts(bits)
            D+=[0]*6
            d+=[0]*3
            Q=F(2*s**3-6*D[3],3)-F(d[2]**2,2*s)
            lo,hi=limits(2*s,Q,abs(d[3]))
            assert lo<=D[6]<=hi
            num+=1
    print('Circular controls',cap,num,flush=True)
    stats=Counter()
    for b,s,z,k,K,e,op in rows(201,300):
        if monotonic()>end:raise TimeoutError(b)
        keep=row(b,s,z,op)
        stats['inputs']+=1
        stats['tuples']+=len(op)
        stats['retained tuples']+=len(keep)
        if not keep:stats['ruled out']+=1
        if (b,s) in {(220,196),(272,237),(272,243),(299,249),(299,251),(299,256),(299,258)}:
            print('Change',b,s,[x[1] for x in op],keep,flush=True)
    print('Completed circular comparison',dict(stats),round(monotonic()-start,2),flush=True)
