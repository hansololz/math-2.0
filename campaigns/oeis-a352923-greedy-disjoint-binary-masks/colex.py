"""Maximum number of sets all of whose proper subsets are in a family of size v."""
from math import comb
from functools import lru_cache

def cliques(n,r,m):
    # Count (r+1)-sets whose r-subsets are all among the first m r-sets.
    assert 0<=m<=comb(n,r)
    if not m:return 0
    if r==0:return n
    if m==comb(n,r):return comb(n,r+1)
    h=n-1
    while comb(h,r)>m:h-=1
    # All r-sets on [h], followed by sets containing h+1.
    return comb(h,r+1)+cliques(h,r-1,m-comb(h,r))

def capacity(n,v):
    if v>=1<<n:return 1<<n
    rank=0
    while v>=comb(n,rank):
        v-=comb(n,rank)
        rank+=1
    return sum(comb(n,i) for i in range(rank+1))+cliques(n,rank,v)

def floor(k,start,verbose=False):
    v=start
    for q in range(1,k+2):
        if verbose:print(k,q,v)
        if v>=1<<(k-1):return q
        v+=capacity(k,v)
    raise AssertionError

def tests():
    table=[1,1]
    for n in range(1,13):
        vals=[]
        for v in range(1+(1<<n)):
            f=max(table[v-b]+min(v-b,table[b]) for b in range(max(0,v-(1<<(n-1))),v//2+1))
            assert f==capacity(n,v),(n,v,f,capacity(n,v))
            vals.append(f)
        table=vals
    print('two-section upper bounds equal colex capacities through n=12')
    for k in range(2,65):
        print(k,'successor',floor(k,1),'predecessor',floor(k,2))

if __name__=='__main__':tests()
