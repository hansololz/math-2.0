"""Decompose changes of the running potential between consecutive low visits."""
import array
from collections import Counter
from pathlib import Path

def rows(n, f):
    N=1<<n
    M=N-1
    seen=set()
    b=[0]*N
    cur=None
    P=N
    x=0
    while True:
        q,d=divmod(x,N)
        if q==0:
            if cur is not None:
                y,w,H,old,hout=cur
                yield y,w,H,old,hout,P,x
                cur=None
            h=b[M-x]
            if x==M:
                assert P==1<<h
                return
            if h:
                assert h==f[x]//N
                cur=(x,h,P,None,None)
            P-=1<<h
        seen.add(x)
        if M-d not in seen:
            if q and f[x]>=N:raise AssertionError
            if q and cur:
                cur=(*cur[:3],b[d],q)
            if q==b[d]:
                h1=q+1
                while h1*N+d in seen:h1+=1
                P+=(1<<h1)-(1<<q)
                b[d]=h1
        x=f[x]

def data(k):
    f=array.array('I')
    with (Path(__file__).resolve().parents[2]/'.local'/'a352923'/'low27.bin').open('rb') as h:
        f.fromfile(h,1<<k)
    return f

if __name__=='__main__':
    f=data(20)
    for n in range(2,16):
        N=1<<n
        out=list(rows(n,f))
        losses=[(a,q,b,h,j,c,x) for a,q,b,h,j,c,x in out if c<b]
        print(n,'min',min([b-N for a,q,b,h,j,c,x in losses] or [-1]),
              'losses',len(losses),
              'biggest',max([b-c for a,q,b,h,j,c,x in losses] or [-1]),
              'near',[(q,h,j) for a,q,b,h,j,c,x in losses if c==N][:6])
