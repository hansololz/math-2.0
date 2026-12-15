"""Weighted lower bounds for one contiguous block of P-multiples at 4*61**7."""
from bisect import bisect_left
from time import monotonic
from math import isqrt
import os

P,M=32651873621,385
CAPS=((1,35),(2,49),(3,61),(5,83),(8,109),(16,171),(32,271),(64,445),(128,715))


def minimum(p, m, weight, cap, stop):
    """Score every other entry at weight, with the cheaper orientation free."""
    assert weight>=1 and 0<cap<p
    costs=(1,weight)
    def rays(b,limit):
        def rec(x,y,turn,spent):
            if monotonic()>stop:
                raise TimeoutError("projection table")
            if not x:
                yield None, spent, turn
                return
            yield (m*y*pow(x,-1,p))%p, spent, turn
            t=costs[turn]
            for r in range(1,(limit-spent)//t+1):
                yield from rec((x*r+m*y)%p,m*x%p,1-turn,spent+r*t)
        for first in range(2):
            yield from rec(1,b,first,0)
            if weight==1:break
    # For each possible pivot parity, remember the least cost per ray
    # from the internal side.  At equal weights the labels are immaterial.
    table=[{},{}]
    best=cap+1
    for v,d,j in rays(0,cap//2):
        if v is None:
            best=min(best,d)
        else:
            t=table[j if weight>1 else 0]
            t[v]=min(t.get(v,best),d)
    keys=[sorted(t) for t in table]
    for sign in (0,1,-1):
        for u,d,j in rays(sign,(cap-1)//2):
            if u is None:
                best=min(best,d)
                continue
            c=costs[j]
            k=(best-1-d)//c
            if k<1:continue
            idx=j if weight>1 else 0
            t=table[idx]
            if k<=12:
                for r in range(1,k+1):
                    hit=t.get((-r-u)%p)
                    if hit is not None:
                        best=min(best,d+c*r+hit)
            else:
                # Required v=(-u-r) mod p. Search the circular interval.
                start=(-u-k)%p
                row=keys[idx]
                for lo,hi in ((start,min(p,start+k)),(0,start+k-p)):
                    if hi<=lo:continue
                    i=bisect_left(row,lo)
                    while i<len(row) and row[i]<hi:
                        v=row[i]
                        r=(-u-v)%p
                        assert 1<=r<=k
                        best=min(best,d+c*r+t[v])
                        i+=1
    return best


def brute(p,m,w,cap):
    best=cap+1
    def search(a,b,d,cost):
        nonlocal best
        if a*(a-b)*(a+b)%p==0 and d>0:
            best=min(best,d)
        # Start a positive digit even if the empty vector meets an endpoint.
        for r in range(1,(best-1-d)//cost+1):
            search((r*a+m*b)%p,(m*a)%p,d+r*cost,1 if cost==w else w)
    search(1,0,0,1)
    search(1,0,0,w)
    return best


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    assert M*P==4*61**7+1 and not any(P%i==0 for i in range(2,isqrt(P)+1))
    for p in (13,23,47,79,211,631):
        for m in (1,2,3,5,17,44):
            for w in (1,2,3,4,10):
                for cap in (6,9,11):
                    z=minimum(p,m,w,cap,stop)
                    assert z==brute(p,m,w,cap),(p,m,w,cap,z)
    print('Weighted controls passed',flush=True)
    for weight,cap in CAPS:
        best=minimum(P,M,weight,cap,stop)
        if weight==1:assert best==35
        print('Weight cap minimum',weight,cap,best,round(monotonic()-start,3),flush=True)
    print('Complete',flush=True)
