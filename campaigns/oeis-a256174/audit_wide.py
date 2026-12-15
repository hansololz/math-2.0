"""Verify row ranges, counts and rational witnesses for the two wide sweeps.

The sieves remain necessary for the exclusion. This audits the saved files.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import json
import os


def audit(name,first,last):
    n=m=0
    hits=[]
    for line in Path(__file__).with_name(name).read_text(encoding='ascii').splitlines():
        a,b,count,kept,triples=json.loads(line)
        assert first==a<=b<=last and count>=kept>=len(triples)
        assert all(a<=w[0 if name.startswith('gpu') else 1]<=b for w in triples)
        first=b+1
        n+=count; m+=kept
        hits+=triples
    assert first==last+1
    print(name,n,m,len(hits))
    return n,sorted(hits)


def main():
    assert __debug__
    a=audit('gpu-band-1-2-10000000.jsonl',2,10000000)
    b=audit('cube-wide-10000000.jsonl',1,10000000)
    assert a==b==(11073033655299,[[117,91,75],[1160,1025,656]])
    requested=int(os.environ.get('BF_AUDIT_WIDE','1'))
    lower=10000001
    while lower<=requested:
        limit=next(u for u in (30000000,40000000,60000000,requested) if lower<=u<=requested)
        if (lower,limit)==(40000001,60000000):
            # First process stopped at the last full block, then restarted.
            # Both files retain the originally requested upper limit.
            left=audit('gpu-band-1-40000001-60000000.jsonl',lower,43700000)
            right=audit('gpu-band-1-43700001-60000000.jsonl',43700001,limit)
            subtotal=(left[0]+right[0],sorted(left[1]+right[1]))
        else:
            subtotal=audit(f'gpu-band-1-{lower}-{limit}.jsonl',lower,limit)
        inner=audit(f'cube-wide-{lower}-{limit}.jsonl',(7*lower+9)//10,limit)
        assert subtotal==inner
        a=(a[0]+subtotal[0],a[1]+subtotal[1])
        print('Combined',limit,a[0],len(a[1]))
        lower=limit+1
    for s,x,y in a[1]:
        U=x*y
        d=x-y
        E=2*U-s*s
        assert 2*d<abs(E)<=3*d and -x<E<=x
        D=U**2*d*d+4*U*E*(s-x)*(s-y)
        root=isqrt(D)
        assert root**2==D
        for z in (root,-root):
            n=F(U*d+z,2*E)
            assert n<0 and 4*abs(n)<s*s
            for i,j,t in [(x,y,n),(y,x,-n)]:
                # Matrix calculation, from the first to the last run.
                r,q=F(1),F(1)
                for k in [s-i,j,i,s-j]:
                    assert 0<k<s and r!=0
                    r,q=q+k*r/t,r
                assert r==q!=0
            print((s,x,y),n,F(abs(E),d))
    print('Completed wide file audit')
