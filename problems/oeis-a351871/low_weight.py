from functools import lru_cache
from math import gcd
from time import perf_counter
@lru_cache(maxsize=None)
def bound(n,c):
    return 8*597**c*1301**(n-c),1000**n
def check():
    t=perf_counter()
    count=mx=total=0
    for s in range(2,10000,2):
        for x in range(1,s,2):
            a,b=x,s-x
            M=max(a,b)
            c=0
            for n in range(1,1001):
                g=gcd(a,b)
                c+=(g==1)
                a,b=b,g+a//g+b//g
                u,v=bound(n,c)
                if u*max(a,b)<=v*M:
                    total+=n
                    count+=1
                    if n>mx:
                        mx=n
                        print('record',x,s-x,mx,flush=True)
                    break
            else:raise ValueError((x,s-x))
        if s%1000==0:print('step',s,total,count,mx,perf_counter()-t,flush=True)
    print('done',count,total,mx,perf_counter()-t,flush=True)
if __name__=='__main__':check()
