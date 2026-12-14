"""Read-only check of all denominator-13 window and replay summaries.
Also cover t below the original peak cutoff directly for m=13.
"""
from pathlib import Path
from random import Random
from math import gcd
from collections import Counter
from hashlib import sha256
from rebuild_windows import reconstruct
from scale_filter import test

def cpu(u,t):
    x,y=u*t,13*t
    M=y
    for j in range(2000):
        h=gcd(x,y)
        x,y=y,(x+y)//h+h
        if y>M:return j
    raise ValueError('unresolved',u,t)

def totals(path,rows):
    text=Path(path).read_text(encoding='ascii').splitlines()
    sums=[0]
    maxima=[]
    n0=0
    for s in text:
        if not s.startswith('row '):continue
        j,num,seen,work,mx=map(int,s.split()[1:6])
        assert j==len(maxima) and seen==n0+num and 0<num<=rows[j][-1]
        if num==rows[j][-1]:
            sums.append(work)
            maxima.append(mx)
            n0=seen
    tokens=text[-1].split()
    assert tokens[0] in ('complete','verified') and int(tokens[3])==0
    assert len(maxima)==len(rows)
    assert list(map(int,tokens[4:7]))==[n0,sums[-1],maxima[-1]]
    # Unknown order among rows with equal counts. Group them for comparison.
    c=Counter()
    for row,last,x in zip(rows,sums,sums[1:]):c[row[-1]]+=x-last
    return c,n0,sums[-1],maxima[-1]

def verify():
    rng=Random(351871)
    total=steps=0
    for u in (1,3,5,7,9,11):
        m=13
        low=[cpu(u,t) for t in range(1,1000000//m+1,2)]
        assert len(low)==38462
        rows=sorted(reconstruct(m,u),key=lambda r:-r[-1])
        count,depth,number,high=test(m,u)
        assert number==sum(row[-1] for row in rows)
        assert high==max((m*(r+(n-1)*d) for m,u,r,d,n in rows),default=0)
        assert high<2**61
        print('u',u,'small',len(low),'max',max(low),'nodes',count,'depth',depth,'rows',len(rows),'high',high)
        if u in (3,5):
            assert not rows
            continue
        b=totals(f"euclid_13_{u}.txt",rows)
        total+=b[1];steps+=b[2]
        if u in (1,11):
            a=totals(f"gpu_13_{u}.txt",rows)
            assert a==b
        else:
            work=[cpu(u,r+j*d) for _,_,r,d,n in rows for j in range(n)]
            assert b[1:]==(len(work),sum(work),max(work))
        checked=0
        for _,_,r,d,n in rows:
            assert r>0 and r%2 and d>0 and d%2==0 and n>=1
            for j in {0,n-1,n//2}|{rng.randrange(n) for i in range(32)}:
                assert cpu(u,r+j*d)<=b[3]
                checked+=1
        digest=sha256(repr(sorted(rows)).encode()).hexdigest()
        print('summary',b[1:],'controls',checked,'sha256',digest)
    print('complete positions',total,'post-peak updates',steps)

if __name__=='__main__':
    assert __debug__
    verify()
