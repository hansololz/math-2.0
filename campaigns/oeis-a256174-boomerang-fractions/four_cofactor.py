"""Check unique vanishing blocks for the cofactor four."""
import os
from verify_three import multiply,verify
from itertools import product
from math import gcd,prod
from time import monotonic
def prefixes(w,m):
    for i in [0,1]:
        cost=sum(w[j]*(m-sum(w[1-i:j:2])) for j in range(i,len(w),2))
        if 2*cost>m*m:return False
    return True

def cases(m,sg):
    items={}
    for k in range(1,2*m-1):
        for w in product(range(1,m),repeat=k):
            if max(sum(w[0::2]),sum(w[1::2]))>=m:continue
            a,b,c,d=multiply(w,sg*m)
            for side,K,allowed in [('left',a-c,prefixes(w,m)),('middle',a,True),('right',a+b,prefixes(w[::-1],m))]:
                if not allowed:continue
                z=abs(K)
                assert z>0
                p=2
                while z>1:
                    if p*p>z:p=z
                    if z%p==0:
                        if m%p:items.setdefault(p,[]).append((side,w))
                        while z%p==0:z//=p
                    p+=1
    return items

def single(m,pairs):
    return all((side==t and side!='middle') or sum(u)+sum(v)>2*m-2 for (side,u),(t,v) in product(pairs,repeat=2))

def main():
    assert __debug__
    m=4
    h=int(os.getenv('BF_H','10'))
    selected=int(os.environ['BF_FOURCO'])
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','60'))
    total=rows=0
    for sg in [1,-1]:
        table=cases(m,sg)
        assert len(table)==22
        assert {p for p in table if not single(m,table[p])}=={3,5,7,11,13,17}
        for p in sorted(table,reverse=True):
            if p<selected:continue
            if os.getenv('BF_OMIT61') and p==61:
                print('Omitting 61',flush=True)
                continue
            assert single(m,table[p])
            for side,w in table[p]:
                cnt=deep=0
                for e in range(h):
                    if os.getenv('BF_REPORT'):
                        print('Testing',sg,p,side,w,e,cnt,round(monotonic()-start,3),flush=True)
                    if p==61 and sg*e in (6,10,-5):
                        # Opposite side 5 or 3 times a large prime. Certified by
                        # trial division and the separate Lean base theorem.
                        from math import isqrt
                        j=5 if sg==1 else 3
                        P,r=divmod(4*61**e+sg,j)
                        assert not r and P>(2*j)**(2*(j-1))
                        if P<10**12:
                            assert all(P%u for u in range(2,isqrt(P)+1))
                        else:
                            from audit5 import isprime
                            assert isprime(P)
                        rows+=1
                        continue
                    if monotonic()>stop:raise TimeoutError('incomplete')
                    v,t=verify(p,sg,side,w,e,h,stop,rate=4000,cofactor=m)
                    cnt+=v
                    deep=max(deep,t)
                    rows+=1
                print('Done',sg,p,side,w,cnt,deep,round(monotonic()-start,3),flush=True)
                total+=cnt
    assert rows>0
    print('Completed cofactor 4',selected,h,total,rows,round(monotonic()-start,3))
