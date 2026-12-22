"""Estimate what packing large cases into 2-4-way splits would require.
This only analyzes raw search tapes. None of these estimates is a proof.
A positive position denotes red, a negative one blue. Cells here are nonzero.
"""
import sys
from check import temp

def stop(data,start):
    need=1
    k=start
    while need:
        v=data[k]
        k+=1
        need+=1 if v<218 else -1 if v==255 else 0
    return k

def split_tree(i,cap):
    data=(temp/f'case{i}.bin').read_bytes()
    def rec(a,end,path):
        size=data.count(255,a,end)
        if size<=cap:
            yield path,size,a,end
            return
        # A large subtree with a forced first choice needs additional
        # bookkeeping. Do not omit those choices without a proof.
        assert 0<data[a]<218,(path,data[a])
        mid=stop(data,a+1)
        assert a+1<mid<end
        yield from rec(a+1,mid,path+[data[a]])
        yield from rec(mid,end,path+[-data[a]])
    yield from rec(0,len(data),[])

def stats(i,cap):
    parts=list(split_tree(i,cap))
    sizes=[n for p,n,a,b in parts]
    jobs=len(parts)
    d=0
    while 4**d<jobs:d+=1
    print(i,'total',sum(sizes),'parts',jobs,'max',max(sizes),
        'above 330000',sum(n>330000 for n in sizes),
        'above 440000',sum(n>440000 for n in sizes),
        'minimum reduction levels for these parts',d,flush=True)
    return parts

if __name__=='__main__':
    for i in sys.argv[2:]:
        stats(int(i),int(sys.argv[1]))
