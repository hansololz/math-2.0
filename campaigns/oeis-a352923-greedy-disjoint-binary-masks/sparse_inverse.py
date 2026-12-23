"""Check all possible neighbours by inserting occupied positions into q.
The proof that this finite set suffices is in Sparse.md.
"""
from itertools import combinations_with_replacement as gaps
from pathlib import Path
import sys
from sparse_audit import read,test

def candidates(k,b):
    words=set()
    for q in range(b):
        pos=[i for i in range(q.bit_length()) if q>>i&1]
        for g in gaps(range(k+1),len(pos)):
            words.add(sum(1<<(p+t) for p,t in zip(pos,g)))
    return words

def expand(K,q):
    result=0
    i=0
    while q:
        if not K>>i&1:
            if q%2:result+=1<<i
            q//=2
        i+=1
    return result

def check(D,k,b):
    poss=candidates(k,b)
    miss=poss-D.keys()
    last=max(D[y][0] for y in poss if y in D)
    for side,j in [('succ',1),('pred',2)]:
        pairs=[]
        for y in poss:
            if y in miss:continue
            K=D[y][j]
            if K.bit_count()!=k:continue
            for q in range(b):
                t=expand(K,q)
                if t>y:break
                if t==y:
                    pairs.append((q,K,y,D[y][0]))
                    break
        a,c,d,e,f=test(D,k,side,b)
        assert (a,c,e,f)==(len(poss),len(miss),last,sorted(pairs))
        assert set(d).issubset(miss)
        if miss:continue
        if pairs:
            q,K,y,i=min(pairs)
            print(f"k={k:2} {side} min={q:2} hits={sum(v[0]==q for v in pairs):3} witness K={K} y={y} at i={i}")
            assert q>=k-(side=='pred'),pairs[:3]
        else:
            print(f"k={k:2} {side} at least {b}")
    return len(miss)

def main(a,b,stop,maximum):
    D=read(a,stop)
    assert D==read(b,stop)
    for k in range(1,maximum+1):
        bound=min(31,k+4)
        while True:
            m=check(D,k,bound)
            if m==0:break
            print(k,'incomplete for',bound,'missing',m)
            bound-=1
            assert bound>=1
        print('tested q below',bound,'from',len(candidates(k,bound)),'possible neighbours')
        assert bound>=k,(k,bound)
    print('checked both directions for weights 1 to',maximum)

if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
