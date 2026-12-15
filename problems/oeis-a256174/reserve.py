"""Bound the total mass of a projected high block for a second prime."""
from time import monotonic
from math import isqrt
import os

def lower(P,t,budget):
    assert 2<=P and t%P and 1<=budget<=40
    h=budget//2
    log={}
    for start in [0,-1,1]:
        stack=[(0,start*t%P)]
        while stack:
            cost,r=stack.pop()
            if cost>=log.get(r,h+1):continue
            log[r]=cost
            for i in range(1,h-cost+1):
                a=(r+i)%P
                if not a:
                    raise ArithmeticError('smaller solution',cost,i)
                stack.append((cost+i,t*t*pow(a,-1,P)%P))
    # If a smaller-zero prefix appeared the initialization above failed.
    # Use a table of residues and the minimum possible cost.
    best=budget+1
    for x,cost in log.items():
        for k in range(1,best-cost):
            v=log.get((-x-k)%P)
            if v is not None:best=min(best,v+k+cost)
    return best,len(log)


def main():
    assert __debug__
    budget=int(os.environ['BF_RESERVE'])
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','15'))
    for e,sg,P in [(5,1,3998089),(7,1,32651873621),(7,-1,1396774593787)]:
        if monotonic()>=stop:raise TimeoutError('reserve')
        assert all(P%u for u in range(2,isqrt(P)+1))
        b=4*61**e
        t,r=divmod(b*(b+sg),P)
        assert r==0 and t%P
        cap=min(budget,8) if sg<0 else budget
        w,count=lower(P,t,cap)
        print('Lower',sg,e,P,cap,w,count,w*P/(b//4),flush=True)
    print('Completed block masses',round(monotonic()-start,3))
