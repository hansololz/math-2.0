"""Universal finite reduction by the weight k of the central word.
A low ordinal q<B consumes a neighbour below B*2^k with at most
max_{q<B} popcount(q) set bits. Enumerate those neighbours, never the
unbounded central words. The position of each neighbour is unique.
"""
from pathlib import Path
from itertools import combinations
from math import comb
from audit import profiles
from compress import pack,unpack
from functools import lru_cache
import sys

def read(name,stop):
    t,*_=profiles("b")
    D={}
    previous=-1
    n=0
    with Path(__file__).with_name(name).open(encoding='utf-8-sig') as stream:
        for s in stream:
            if s.startswith("width "):
                k,i,m,p=map(int,s.split()[1:])
                assert k==n+1 and (i,m,p)==(t[k]['s'],t[k]['m']<<k,t[k]['p']<<k)
                n=k
                if k==stop:break
            else:
                i,x,y,z=map(int,s.split())
                assert i>previous and y.bit_count()<=4 and y not in D and z>0
                assert not y&x and not y&z and (x==0)==(i<=1)
                previous=i
                D[y]=(i,x,z)
    assert n==stop
    assert sum(y<1<<stop for y in D)==sum(comb(stop,j) for j in range(5))
    return D

def rank(K,y):
    assert K&y==0
    return sum(1<<(i-(K% (1<<i)).bit_count()) for i in range(y.bit_length()) if y>>i&1)

@lru_cache(None)
def sparse(bits):
    return sorted(sum(1<<i for i in v) for r in range(5) for v in combinations(range(bits),r))

def test(D,k,side,b):
    assert 1<=b<=31
    weight=max(j.bit_count() for j in range(b))
    top=(b-1)<<k
    rows=0
    missing=[]
    smaller=[]
    latest=0
    for y in sparse(top.bit_length()):
        if y>top:break
        if y.bit_count()>weight:continue
        # In the compressed value the i-th set bit from the bottom
        # must land at or above i and cannot be moved down over k places.
        v=0;j=0;u=y
        while u:
            h=u&-u
            v+=1<<max(j,h.bit_length()-1-k)
            j+=1;u-=h
        if v>=b:continue
        rows+=1
        if y not in D:
            missing.append(y)
            continue
        i,x,z=D[y]
        latest=max(latest,i)
        K=x if side=="succ" else z
        if K.bit_count()!=k:continue
        q=rank(K,y)
        assert q==pack(K,y) and y==unpack(K,q) and v<=q
        if q<b:smaller.append((q,K,y,i))
    return rows,len(missing),missing[:2],latest,sorted(smaller)

def main(a,b,stop,maxk):
    t,*_=profiles('b')
    D=read(a,stop)
    assert D==read(b,stop)
    print('matching sparse records',len(D),'through s',stop,t[stop]['s'])
    for k in range(1,maxk+1):
        M=(1<<k)-1
        for side,label in [('succ','p'),('pred','m')]:
            bound=t[k][label]
            if not bound:continue
            count,missing,examples,latest,bad=test(D,k,side,bound)
            print(k,side,'test',bound,'candidates',count,'missing',missing,examples,
                  'last',latest,'below',len(bad),bad[:2])
            if missing or bad:
                target=k if side=='succ' else k-1
                if not target:continue
                count,missing,examples,latest,bad=test(D,k,side,target)
                print('weaker',k,side,target,'candidates',count,'missing',missing,examples,
                      'last',latest,'below',len(bad),bad[:2])
            if k<=stop:
                y=t[k][label]<<k
                if y in D:assert D[y][1 if side=='succ' else 2]==M

if __name__=='__main__':main(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]))
