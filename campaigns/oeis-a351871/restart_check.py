"""Verify the restart measurement for m=13 and replay the small windows only."""
from scale_filter import test
from rebuild_windows import reconstruct
from math import gcd
assert __debug__
for u in range(1,13,2):
    w=list(reconstruct(13,u))
    n=sum(r[-1] for r in w)
    _,_,total,high=test(13,u)
    assert n==total and high==max((m*(r+d*(k-1)) for m,_,r,d,k in w),default=0)
    print(u,len(w),n,high,flush=True)
    if n>2000000:continue
    for m,v,r,d,k in w:
        for t in range(r,r+d*k,d):
            x,y=u*t,m*t
            for j in range(500):
                g=gcd(x,y)
                x,y=y,g+x//g+y//g
                if y>m*t:break
            else:raise ValueError((u,t))
    print('resolved',u,flush=True)

