from math import gcd
from functools import lru_cache
from time import perf_counter
@lru_cache(maxsize=None)
def power(e):
    if e>=0:return 771**e,1000**e
    return 1000**(-e),771**(-e)
def block(x,y,k,cap):
    M=max(x,y)
    e=0
    for i in range(1,cap+1):
        g=gcd(x,y)
        x,y=y,g+(x+y)//g
        e+=2 if g==1 else -1
        a,b=power(e)
        if k*a*max(x,y)<=b*M:return i
    return 0
def test(H,k,cap):
    tic=perf_counter()
    rec=0
    count=0
    total=0
    for x in range(1,H,2):
        for y in range(1,H-x,2):
            i=block(x,y,k,cap)
            if not i:raise ValueError((x,y))
            count+=1
            total+=i
            if i>rec:
                print('record',x,y,i,flush=True)
                rec=i
        if x%1000==1:print('progress',x,count,total,rec,perf_counter()-tic,flush=True)
    print('done',H,k,cap,count,total,rec,perf_counter()-tic,flush=True)
if __name__=='__main__':test(10000,8,500)
