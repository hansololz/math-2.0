"""Exact integer growth bound using the ranks of adjacent layers."""
from math import comb
from bisect import bisect_left

def growth(n,start=1):
    # The maximal relaxed closure adjoining all elements whose immediate
    # predecessors lie in the old ideal. Count edges between ranks.
    sums = []
    cur,term=0,1
    for j in range(n+2):
        sums.append(cur)
        cur+=term
        term=term*(n-j)//(j+1)
    v=start
    out=[v]
    while v<1<<(n-1):
        k=bisect_left(sums,v)-1
        cl=sums[k+1]+(v-sums[k])*(n-k)//(k+1)
        v+=cl
        out.append(v)
    return out

def report(n):
    p=len(growth(n))
    # B_m has at most two entries, and B_1 exactly N/2
    m=len(growth(n,2))
    return n,p,m,3*p-n,3*m-n

if __name__=='__main__':
    for n in [*range(1,31),40,60,100,200,500,1000,2000,5000]:
        print(*report(n))
