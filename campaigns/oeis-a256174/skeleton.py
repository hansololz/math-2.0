"""Ordered high blocks with light-only gaps, cofactor 3 at base 2.
Return 'pending' if any bound, width or time guard is met.
"""
from itertools import product
from math import gcd,prod
from time import monotonic
from collections import Counter
import os


def mat(a,b):
    x,y,z,t=a
    u,v,w,h=b
    return x*u+y*w,x*v+y*h,z*u+t*w,z*v+t*h


def scalar(w,t):
    M=(1,0,0,1)
    for j in w:M=mat(M,(j,t,t,0))
    return M


def unit(a):
    return a&(-a) if a else 1<<5000


def cases(sg):
    # Enumerate total weight up to three. One gap means at least one light.
    for n in range(1,4):
        for w in product((1,2),repeat=n):
            if sum(w)>3:continue
            for cut in product((0,1),repeat=n-1):
                blocks=[(w[0],)]
                for b,j in zip(cut,w[1:]):
                    if b:blocks.append((j,))
                    else:blocks[-1]+=(j,)
                for le,ri in product((False,True),repeat=2):
                    if not le and not ri and len(blocks)==1:continue
                    hit=False
                    for i,block in enumerate(blocks):
                        a,b,c,d=scalar(block,sg*3)
                        if i==0 and not le:a-=c
                        if i==len(blocks)-1 and not ri:a+=b
                        if not a%2:hit=True
                    if not hit:continue
                    for bits in product((0,1),repeat=len(blocks)-1):
                        yield tuple(blocks),le,ri,(0,)+bits


def add(a,b):
    x,y,u,v,left,right,n=a
    i,j,r,s,l,z,m=b
    return x+i,y+j,u+r+x*j,v+s+y*i,left,z,n+m


def digit(m,side):
    return (0,m,0,0,1,1,1) if side else (m,0,0,0,0,0,1)


def walk_case(e,h,sg,case,rate,stop,cap):
    assert 2000<=rate<=2250 and h>=3 and (e==0 or e>=3)
    g=2**(e or h)
    t=3*(3*g+sg) if e else 3*sg
    H=2**(512 if e else h)
    limit=(rate*g+999)//1000
    stats=Counter()
    blocks,le,ri,bits=case
    init=[]
    for i,w in enumerate(blocks):
        data=digit(w[0]*g,bits[i])
        for j,d in enumerate(w[1:],1):data=add(data,digit(d*g,bits[i]^(j%2)))
        A=scalar(w,t)
        L=2 if i or le else 0
        R=2 if i<len(blocks)-1 or ri else 0
        if not L:A=mat((1,-1,0,0),A)
        if not R:A=mat(A,(1,0,1,0))
        init.append((A,data,L,R))
    initial=tuple(init)
    charges=[]
    if 0<e<=32 and os.getenv('BF_ARITH'):
        value=3*g+sg
        B=3*g-int(sg<0)
        d=3
        while value!=1:
            if d*d>value:d=value
            if not value%d:
                power=1
                while value%d==0:
                    value//=d
                    power*=d
                # Trial division already establishes primality of d.
                charges.append((power,3 if 2*d*power>3*B+1 else 0))
            d+=2
    def walk(seq,depth,mul,needs):
        stats["nodes"]+=1
        if stats["nodes"]%4096==0 and (stats["nodes"]>cap or monotonic()>stop):
            raise TimeoutError(("limit",stats))
        if depth>stats["depth"]:stats["depth"]=depth
        w=seq[0][1]
        if e and any(max(l,r)>g for M,data,l,r in seq):return
        for _,data,_,_ in seq[1:]:w=add(w,data)
        x,y,u,v,head,tail,n=w
        if max(x,y)>limit:return
        if e:
            k=n+len(seq)-1+bool(seq[0][2])+bool(seq[-1][3])
            s=min(limit,3*g-int(sg<0)-max(1,(k-1)//2))
            if max(x,y)>s:return
        else:s=limit
        if needs:
            a=b=total=0
            for q,mask in needs:
                if mask==0:total+=q
                if mask&1:a+=q
                if mask&2:b+=q
            if x+a>s or y+b>s or x+y+a+b+total>2*s:return
        B=(2*s*s+s-1)//4
        if max(u,v)>B:return
        if not seq[0][2]:
            l,j,q,r=seq[0][1][:4]
            if max(s*l-r,s*j-q)>B:return
        if not seq[-1][3]:
            l,j,q,r=seq[-1][1][:4]
            if max(s*l-q,s*j-r)>B:return
        # A polynomial indexed by subsets of active ends. In a block
        # use mask 1 for its left and 2 for its right row/column index.
        A=prod(M[0] for M,w,L,R in seq)
        if len(seq)==1 and not seq[0][2] and not seq[0][3]:
            if x==y and mul>=3*(3*g+sg) and A%H==0:
                raise ArithmeticError(('terminal',e,sg,seq))
            return
        if A%H==0:raise ArithmeticError(('precision',stats))
        # v is a minimum power dividing a term involving >=2 active ends.
        # old0,old1: constant and lowest power of a singleton term.
        old0,old1,v=1,H,H
        singles=[]
        for i,(M,data,L,R) in enumerate(seq):
            a,b,c,d=M
            bb,cc=b*R,c*L
            small=min(unit(bb),unit(cc))
            v=min(H,v*min(unit(a),small,unit(d*L*R)),old1*min(small,unit(d*L*R)),old0*unit(d*L*R))
            old1=min(H,old1*unit(a),old0*small)
            old0=min(H,old0*unit(a))
            for side,D,co in ((0,L,cc),(1,R,bb)):
                if D and D<=g:
                    z=A//a*co
                    par=1-data[4+side]
                    room=(s-(y if par else x))//(g//D)
                    singles.append((min(unit(z),H),room,i,side,D,z))
        if old0<min(old1,v):return
        singles.sort()
        _,last,i,side,D,z=singles[0]
        M,data,L,R=seq[i]
        if not e or D<g:
            obj=(M,data,L,2*D) if side else (M,data,2*D,R)
            walk(seq[:i]+(obj,)+seq[i+1:],depth+1,mul,needs)
        if last<1:return
        W=min(v,unit(A)*D,H,singles[1][0] if len(singles)>1 else H)
        c=min(unit(A),W)
        if (t*z)%c:return
        st=W//c
        first=((-t*z//c)*pow(A//c,-1,st))%st
        if first==0:first=st
        if first%2==0:return
        st=max(2,st)
        width=max(0,(last-first)//st+1)
        stats['width']=max(stats['width'],width)
        if width>cap:raise TimeoutError(('width',stats))
        for j in range(first,last+1,st):
            u=(j,D*t,D*t,0)
            step=digit(j*(g//D),1-data[4+side])
            obj=(mat(M,u),add(data,step),L,2) if side else (mat(u,M),add(step,data),2,R)
            nm=min(mul*j,3*(3*g+sg))
            pending=()
            if needs:
                other=1<<data[4+side]
                pending=[(q,mask if j%q else mask&other) for q,mask in needs if j%q or mask&other]
            walk(seq[:i]+(obj,)+seq[i+1:],depth+1,nm,pending)
            B0,w0,F,G=obj
            if side==0 and i==0:
                if 2*j*(g//D)>s:continue
                new=(mat((1,-1,0,0),B0),w0,0,G)
                walk((new,)+seq[1:],depth+1,nm,pending)
            elif side==1 and i+1==len(seq):
                if 2*j*(g//D)>s:continue
                new=(mat(B0,(1,0,1,0)),w0,F,0)
                walk(seq[:-1]+(new,),depth+1,nm,pending)
            else:
                lo=i if side else i-1
                left,right=(obj,seq[i+1]) if side else (seq[i-1],obj)
                if D<(right[2] if side else left[3]) or left[1][5]==right[1][4]:continue
                new=(mat(left[0],right[0]),add(left[1],right[1]),left[2],right[3])
                walk(seq[:lo]+(new,)+seq[lo+2:],depth+1,nm,pending)
    walk(initial,0,prod(j for w in blocks for j in w),charges)
    return stats


def main():
    assert __debug__
    rate=int(os.getenv("BF_RATE","2100"))
    h=int(os.environ['BF_SKEL'])
    start=monotonic()
    stop=start+int(os.getenv("BF_SEC","90"))
    cap=int(os.getenv("BF_NODES","150000"))
    todo=os.getenv("BF_LIST","0").split()
    total=0
    failures=[]
    for num in todo:
        for sg in ((1,-1) if num=="0" else ((1,) if int(num)>0 else (-1,))):
            e=abs(int(num))
            for i,case in enumerate(cases(sg)):
                if os.getenv("BF_CASE") and str(i)!=os.getenv("BF_CASE"):continue
                if monotonic()>stop:raise TimeoutError(("incomplete",e,sg,i))
                try:
                    st=walk_case(e,h,sg,case,rate,stop,cap)
                    total+=st['nodes']
                    if st['nodes']>2000:print('checked',sg,e,i,case,dict(st),flush=True)
                except (ArithmeticError,TimeoutError) as ex:
                    print('pending',sg,e,i,case,ex,flush=True)
                    failures.append((sg,e,i))
            print('batch',sg,e,total,round(monotonic()-start,3),flush=True)
    if failures:raise RuntimeError(('incomplete skeletons',failures))
    print('Completed skeletons',rate,total,round(monotonic()-start,3))
