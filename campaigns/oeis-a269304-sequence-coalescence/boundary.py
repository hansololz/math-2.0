from check import sieve
from collections import Counter
from time import perf_counter
def boundary(N,B):
    start=perf_counter()
    A=sieve(N)
    for i in range(N,0,-1):
        j=i+i//A[i]+1
        A[i]=A[j] if j<=N else j
    labels=Counter(A[1:B+1])
    print(N,B,len(labels),labels.most_common(10),perf_counter()-start,flush=True)
    return sorted(labels)
if __name__=='__main__':
    out=boundary(100000000,60000000)
    with open('boundary.txt','w') as f:
        for i in out:print(i,file=f)
