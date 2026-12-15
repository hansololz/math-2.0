from congruent import oddparts as partition
from reduced import last,cycle,gcd
from crt import search
from sparse import majorant
from time import perf_counter
from itertools import combinations
from functools import lru_cache
def exclude(p,S):
    # if all coordinates bounded by 1024, use grid control
    return all((v:=majorant(p,{(j-i)%p for j in S})) is not None and v<=1024 for i in range(p))
def small(p):
    for x in range(1,1025,2):
        for y in range(1,1025,2):
            if cycle(x,y,p):raise ValueError((x,y))
def run(p):
    tic=perf_counter()
    small(p)
    out=set()
    count=0
    for s in range(1,p):
        for S in combinations(range(1,p),s):
            if exclude(p,S):continue
            G0=tuple(int(i in S) for i in range(p))
            for v,G,t in partition(G0,3):
                count+=1
                if count%100000==0:print(p,s,count,perf_counter()-tic,flush=True)
                if v is None:
                    out.update(pair for pair in last(G,t) if pair[0]*pair[1]%2)
                    continue
                l,r=v
                for X in range(1,l+1,2):
                    for Y in range(1,r+1,2):
                        if gcd(X,Y)==1:
                            for M in search(G,t,t,X,Y):
                                if M%2:out.add((X*M,Y*M))
        print('mask',p,s,count,perf_counter()-tic,flush=True)
    print('complete',p,count,out,perf_counter()-tic,flush=True)
    assert not out
if __name__=='__main__':
    for p in (9,10,12):run(p)

