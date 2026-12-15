import sys
from strips_odd import *
from certificates import install, stats
from pathlib import Path
def segment(p,s,offset,stride,forward=True):
    install()
    t0=perf_counter()
    small(p)
    masks=list(combinations(range(1,p),s))
    ids=list(range(offset,len(masks),stride))
    if not forward:ids.reverse()
    print('start',p,s,len(masks),len(ids),offset,stride,flush=True)
    count=0
    for i in ids:
        S=masks[i]
        n=0
        if not exclude(p,S):
            G0=tuple(int(j in S) for j in range(p))
            for v,G,t in partition(G0,3):
                n+=1
                if v is None:
                    R=[x for x in last(G,t) if x[0]*x[1]%2]
                else:
                    R=list(candidates(v,G,t,True))
                if R:raise ValueError((p,S,R))
                if n%250000==0:print('progress',s,i,n,stats,perf_counter()-t0,flush=True)
        count+=n
        print('done',s,i,n,count,stats,perf_counter()-t0,flush=True)
    print('complete',p,s,offset,stride,count,stats,perf_counter()-t0,flush=True)
if __name__=='__main__':
    segment(*map(int,sys.argv[1:]))
