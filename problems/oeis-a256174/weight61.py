"""Apply second prime block mass bounds to the 61 family."""
from reserve import lower
from verify_three import verify
from math import isqrt
from time import monotonic
import os

def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    for r in map(int,os.environ['BF_WEIGHT61'].split(',')):
        p=61
        e,sg=abs(r),1 if r>0 else -1
        Q,cap={5:(3998089,30),7:(32651873621,30),-7:(1396774593787,8)}[r]
        assert all(Q%d for d in range(2,isqrt(Q)+1))
        b=4*p**e
        T,v=divmod(b*(b+sg),Q)
        assert v==0 and T%Q
        n,count=lower(Q,T,cap)
        print('Weights',r,Q,n,count,round(monotonic()-start,3),flush=True)
        visits,d=verify(p,sg,'middle',(1,1,1,1),e,24,stop,rate=4000,cofactor=4,rent=(Q,n))
        print('Checked 61',r,visits,d,round(monotonic()-start,3),flush=True)
    print('Completed second prime weights',round(monotonic()-start,3))
