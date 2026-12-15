"""Audit low-subtotal branches for the cofactor 3 at 2 and 5."""
from itertools import product
from time import monotonic
from math import isqrt
import os
from verify_three import allowed,multiply,verify


def table(p,sg):
    # Global caps are light at 2 because s<2q and both endpoints are <q.
    cap=1 if p==2 else 2
    allcases=[]
    for n in range(1,2*cap+1):
        for w in product(range(1,cap+1),repeat=n):
            if max(sum(w[::2]),sum(w[1::2]))>cap:continue
            a,b,c,d=multiply(w,sg*3)
            if not a%p:allcases.append(('middle',w))
            if p==2:continue
            if not (a-c)%p and allowed(w):allcases.append(('left',w))
            if not (a+b)%p and allowed(w[::-1]):allcases.append(('right',w))
    assert ('middle',(1,1)) in allcases
    if p==2:assert len(allcases)==1
    else:
        assert len(allcases)==3
        assert ('middle',(1,2,1)) in allcases
        assert (('left',(1,2)) if sg==1 else ('right',(2,1))) in allcases
    return allcases


def requirements(p,e,sg,w):
    # Trial division alone. Only for the small individual exponents.
    if not e or e>(32 if p==2 else 16):return ()
    g=p**e
    B=3*g-int(sg<0)
    v=3*g+sg
    out=[]
    d=2
    while v>1:
        if d*d>v:d=v
        if v%d==0:
            q=1
            while v%d==0:q*=d;v//=d
            if q>2:
                assert all(d%k for k in range(2,isqrt(d)+1))
                assert B*(B+1)%q==0 and all(g*j%q for j in w)
                out.append((q,3 if 2*d*q>3*B+1 else 0))
        d+=1
    return tuple(out)


def main():
    assert __debug__
    p=int(os.environ['BF_CO3'])
    rate=int(os.getenv('BF_RATE','2000'))
    assert p in (2,5) and 2000<=rate<=3000
    if p==2:
        assert rate<=2250
        if rate>2000:print('Only interior 11, light tails and no other highs for p=2',flush=True)
    h=int(os.getenv('BF_H','48'))
    assert h>=1
    select=set(map(int,os.getenv('BF_LIST','').split()))
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    visited=total=0
    for sg in (1,-1):
        for kind,w in table(p,sg):
            cutoff=h if w==(1,1) else 10
            for e in range(cutoff):
                if select and sg*e not in select:continue
                if monotonic()>stop:raise TimeoutError('incomplete batch')
                need=() if os.getenv('BF_BARE') else requirements(p,e,sg,w)
                print('checking',p,rate,sg,kind,w,e,need,flush=True)
                count,depth=verify(p,sg,kind,w,e,cutoff,stop,
                                    rate=rate,only_light=p==2,needed=need)
                print('checked',p,sg,kind,w,e,count,depth,round(monotonic()-start,3),flush=True)
                total+=1
                visited+=count
    if not select:assert total==2*h+(40 if p==5 else 0)
    assert total>0
    print('Completed cofactor',p,rate,h,total,visited,round(monotonic()-start,3),flush=True)
