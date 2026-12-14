from tree import crossing
from sympy import factorint
from time import perf_counter
A,B=1000125989545,1000512031393
memo={A:A,B:B}
count=0
def endpoint(n):
    global count
    walk=[]
    while n not in memo:
        assert n<10**12,n
        walk.append(n)
        n+=n//max(factorint(n),default=1)+1
    e=memo[n]
    count+=len(walk)
    for x in walk[::4]:memo[x]=e
    return e
tim=perf_counter()
base=endpoint(1)
print('anchor',base,count,flush=True)
lo,hi=60000000,10**9
while hi>lo+1:
    b=(hi+lo)//2
    S=crossing(b)
    for z in sorted(S,reverse=True):
        if endpoint(z)!=base:
            hi=b
            break
    else:lo=b
    print(lo,hi,len(S),count,len(memo),perf_counter()-tim,flush=True)
print('witness',hi,endpoint(hi),flush=True)
assert endpoint(hi)!=base
