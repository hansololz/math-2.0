from mixed_partition import partition
from fast import last
from strip import candidates
from time import perf_counter
def solve(p):
    start=perf_counter()
    S=set()
    for i,(v,G,t) in enumerate(partition((0,)*p),1):
        S.update(last(G,t) if not v else candidates(v,G,t))
        if i%200000==0:print('partial',p,i,S,perf_counter()-start,flush=True)
    print('complete',p,i,S,perf_counter()-start,flush=True)
if __name__=='__main__':
    for p in range(6,13):solve(p)
