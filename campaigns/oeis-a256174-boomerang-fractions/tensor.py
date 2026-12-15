"""Four-ended audit for 3*5^e, two interior blocks, base 5.
Use multilinear coefficients, keeping interior indices coupled at closure.
"""
from functools import lru_cache
from math import gcd
from time import monotonic
from itertools import product
import os


# Bits in order from left to right. Store a coefficient even when a
# corresponding outer end has been closed, but only use active bits.
def reveal(A,i,f,t,close):
    b=1<<i
    if not close:
        return tuple(t*A[m-b] if m&b else f*A[m]+t*A[m+b] for m in range(16))
    if i in (0,3):
        return tuple(0 if m&b else (f+(-t if i==0 else t))*A[m]+t*A[m+b]
                     for m in range(16))
    return tuple(0 if m&6 else f*A[m]+t*(A[m+2]+A[m+4]) for m in range(16))


def start_coeff(t):
    k=(1+t*t,t,t,t*t)
    return tuple(k[m%4]*k[m//4] for m in range(16))


def controls():
    # Close all three missing factors and match the direct scalar on an
    # ordered list. Test the one-light gap as well as two and three lights.
    count=0
    for t in (3,-3,42):
        for choices in product((1,2),repeat=5):
            l,r,v,w,h=choices
            for inner in ([(v,5)],[(v,5),(w,25)],[(v,5),(w,25),(h,5)]):
                left=[(l,5),(r,25)]
                right=[(w,5),(v,5)]
                whole=left+[(1,1)]*2+inner+[(1,1)]*2+right
                a,b=1,-1
                for f,q in whole:a,b=f*a+t*q*b,t*q*a
                for side in (1,2):
                    A=start_coeff(t)
                    for ix,digs in [(0,left[::-1]),(3,right),(side,inner if side==1 else inner[::-1])]:
                        for j,(f,q) in enumerate(digs):
                            A=reveal(A,ix,f,t*q,j+1==len(digs))
                    assert A[0]==a+b
                    count+=1
    print("Direct scalar matches",count,flush=True)


@lru_cache(maxsize=4096)
def summary(w):
    x=y=u=v=0
    for i,j in enumerate(w):
        if i%2:
            u+=x*j
            y+=j
        else:
            v+=y*j
            x+=j
    return x,y,u,v


def run(e,h,sign,stop,cap):
    rate=int(os.getenv("BF_RATE","3000"))
    g=5**(e or h)
    base=3*(3*g+sign)
    t=base if e else 3*sign
    P=5**(max(144,9*e) if e else h)
    used=0
    joined=0
    deep=0

    def dfs(A,ends,l,r,prod,level):
        nonlocal used,joined,deep
        used+=1
        if used%4096==0 and (used>=cap or monotonic()>stop):
            raise TimeoutError((used,joined,deep))
        deep=max(level,deep)
        if e and max(ends)>g:return
        length=len(l)+len(r)+int(bool(r))+int(bool(ends[0]))+int(bool(ends[3]))
        s=3*g
        if e:s-=int(sign<0)+max(1,(length-1)//2)
        s=min(s,(rate*g+999)//1000)
        limit=min(s,3*g-1)
        H=(2*s*s+s-1)//4
        if not ends[0]:
            a,b,c,d=summary(l)
            if max(2*l[0],a,b)>s or max(s*a-d,s*b-c)>H:return
        if not ends[3]:
            tail=r or l
            a,b,c,d=summary(tail[::-1])
            if max(2*tail[-1],a,b)>s or max(s*a-d,s*b-c)>H:return
        x,y,u,v=summary(l)
        if r:
            if sum(l)+sum(r)>2*limit:return
            a,b,c,d=summary(r)
            if len(l)%2:a,b,c,d=b,a,d,c
            if (max(x+a,y+b)>limit or max(u+c+x*b,v+d+y*a)>H) and (
                    max(x+b,y+a)>limit or max(u+d+x*a,v+c+y*b)>H):return
        elif max(x,y)>limit or max(u,v)>H:return
        if not any(ends):
            if x==y and prod>=base and not A[0]%P:raise ValueError('unresolved terminal')
            return
        if not A[0]%P:raise ArithmeticError(('insufficient precision',level,used))
        # For every subset, the associated unknown monomial is divisible by
        # the product of the recorded powers at its indices.
        costs=[1]
        for d in ends:costs.extend([c*d for c in costs])
        discounts=[gcd(P,A[m]*costs[m]) for m in range(16)]
        if min(discounts[1:])>discounts[0]:return
        active=[j for j,q in enumerate(ends) if 0<q<=g]
        # Rank the four ends using exact powers of 5 in monomials.
        i=min(active,key=lambda j:(discounts[1<<j],ends[j],-j))
        D=ends[i]
        def change(u):return ends[:i]+(u,)+ends[i+1:]
        if not e or D<g:dfs(A,change(5*D),l,r,prod,level+1)
        b=1<<i
        # All monomials except the empty set and chosen singleton,
        # plus D times constant, must vanish modulo W.
        W=min([D*discounts[0],P]+[discounts[m] for m in range(1,16) if m!=b])
        a=A[0]
        val=-D*t*A[b]
        while W>1 and not a%5:
            if val%5:return
            a//=5
            val//=5
            W//=5
        f0=(val*pow(a,-1,W))%W
        unit=g//D
        room=2*limit-sum(l)-sum(r)
        if not r:
            x0,y0,u0,v0=summary(l if i==0 else l[::-1])
            room=min(room,limit-y0,(H-v0)//x0)
        if room//unit>W*cap:raise TimeoutError(('width',used))
        for f in range(f0 or W,room//unit+1,W):
            if not f%5:continue
            z=(f*unit,)
            if i==0:left,right=z+l,r
            elif i==1:left,right=l+z,r
            elif i==2:left,right=l,z+r
            elif r:left,right=l,r+z
            else:left,right=l+z,r
            c=min(base,f*prod)
            if i in (0,3):
                dfs(reveal(A,i,f,t*D,True),change(0),left,right,c,level+1)
            elif D>=ends[3-i]:
                joined+=1
                dfs(reveal(A,i,f,t*D,True),(ends[0],0,0,ends[3]),left+right,(),c,level+1)
            dfs(reveal(A,i,f,t*D,False),change(5),left,right,c,level+1)
    dfs(start_coeff(t),(5,)*4,(g,g),(g,g),1,0)
    return used,joined,deep


def main():
    assert __debug__
    h=int(os.environ['BF_TENSOR'])
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','300'))
    nodes=int(os.getenv('BF_NODES','3000000'))
    controls()
    for word in os.getenv('BF_LIST','0').split():
        i=int(word)
        for sg in ((1,-1) if i==0 else ((1,) if i>0 else (-1,))):
            print('tensor',sg,abs(i),h,run(abs(i),h,sg,stop,nodes),round(monotonic()-start,3),flush=True)
    print('Completed tensor checks',flush=True)
