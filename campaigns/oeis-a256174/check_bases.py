"""Verify a list of sufficient exceptions without using base_table.

Generate each parity independently by the distinct positive partial sums
of its run weights.  Find each possible scalar by a column computation.
"""
import json,os
from itertools import combinations
from math import prod,comb
from pathlib import Path
from time import monotonic
from audit5 import decompose

def parts(m,h):
    for s in combinations(range(1,m),h):
        yield tuple(y-x for x,y in zip((0,)+s,s))

def scalars(m):
    for k in range(1,2*m-1):
        for left in parts(m,(k+1)//2):
            for right in parts(m,k//2):
                w=[0]*k
                w[::2],w[1::2]=left,right
                x,y=1,0
                for t in reversed(w):
                    x,y=t*x+m*y,m*x
                out=[x]
                # U+x(m-Y) = sum over left letters of the mass still to follow.
                # These lower bounds never decrease along this prefix.
                a=sum(v*(m-sum(right[:j])) for j,v in enumerate(left))
                b=sum(v*(m-sum(left[:j+1])) for j,v in enumerate(right))
                if 2*max(a,b)<=m*m:out.extend([abs(x-y),x+y])
                yield out

def verify(m,stop):
    # Maximum product of any partition of weight at most r.
    d=[1]
    for r in range(1,m):
        d.append(max([d[-1]]+[i*d[r-i] for i in range(1,r+1)]))
    assert d[-1]**3<=3**(m-1)
    seq=json.loads(Path(__file__).with_name(f'prime-bases-{m}.json').read_text('ascii'))
    assert all(type(t) is int and t>=2 for t in seq)
    assert seq==sorted(set(seq))
    check={m}
    # Check the formal sufficient bound at the first integer outside
    # the range that needs explicit inclusion, even if composite.
    p=1
    while (m*m*p-m)**3<=9**(m-1):
        check.add(p)
        p+=1
    assert m*(m*p-1)>d[-1]**2
    count=0
    for keys in scalars(m):
        count+=1
        if count%10000==0 and monotonic()>stop:raise TimeoutError(('blocks',m,count))
        check.update(keys)
    assert count==comb(2*m-1,m)-1 and min(check)>0
    result=set()
    for i,row in enumerate(sorted(check)):
        if i%4096==0:
            if monotonic()>stop:raise TimeoutError(('prime check',m,i))
            if i%65536==0 and i:print('Verified keys',m,i,flush=True)
        fs=decompose(row)
        assert prod(p**a for p,a in fs.items())==row
        result.update(fs)
    assert sorted(result)==seq
    return count,len(result),max(result),d[-1]

def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','480'))
    first=int(os.getenv('BF_FROM','2'))
    last=int(os.environ['BF_BASECHECK'])
    assert 2<=first<=last<=12
    for m in range(first,last+1):
        print('Verified bases',m,verify(m,stop),round(monotonic()-start,3),flush=True)
    print('Completed check bases',first,last,flush=True)
