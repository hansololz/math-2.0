"""Dyadic high-weight verification by direct scalar coefficients.
The interior 11 with light-only tails is checked separately in co3_audit.py.
Represent a known digit by (parity,numerator,denominator). A gap uses
parity -1 and two lower bounds, zero only at an exterior.
"""
from itertools import product
from math import gcd
from time import monotonic
import os


def seeds():
    for n in range(1,4):
        for xs in product((1,2),repeat=n):
            if sum(xs)>3:continue
            for mask in range(1,2**(n+1)):
                if xs==(1,1) and mask==5:continue
                for after in product((0,1),repeat=n-1):
                    w=[]
                    sides=(0,)+after
                    if mask&1:w.append((-1,0,2))
                    for i,x in enumerate(xs):
                        if i and mask>>i&1:w.append((-1,2,2))
                        elif i and sides[i-1]==sides[i]:break
                        w.append((sides[i],x,1))
                    else:
                        if mask>>n&1:w.append((-1,2,0))
                        yield tuple(w)


def coefficient(word,t,mask):
    # The unknown between two digits contributes one selected matrix
    # unit. Multiply the entire row from the left including all signs.
    a,b=1,-1
    for tag,u,v in word:
        if tag>=0:a,b=u*a+t*v*b,t*v*a
        elif not u:
            a,b=((0,1) if mask&1 else (1,0))
            mask>>=1
        elif not v:
            return b if mask&1 else a
        else:
            c=b if mask&1 else a
            a,b=(0,c) if mask&2 else (c,0)
            mask>>=2
    return a+b


def high_bound():
    # Every permitted isolated block at high weight four has tested
    # coefficient nonzero modulo 8. Test also the endpoint prefix bounds.
    for t in [3,-3]:
        checked=0
        for n in range(1,5):
            for w in product((1,2),repeat=n):
                if max(sum(w[::2]),sum(w[1::2]))>2:continue
                for pos in (0,1,2):
                    if pos:
                        order=w if pos==1 else w[::-1]
                        if any(sum(order[j]*(3-sum(order[1-i:j:2]))
                                   for j in range(i,n,2))>=5 for i in (0,1)):continue
                    a,b=1,-int(pos==1)
                    for u in w:a,b=u*a+t*b,t*a
                    assert (a+b*int(pos==2))%8
                    checked+=1
        assert checked==17


def check(e,h,sg,stop,cap):
    g=2**(e or h)
    N0=3*(3*g+sg)
    t=N0 if e else 3*sg
    mod=2**(480 if e else h)
    visited=0

    def enum(w):
        nonlocal visited
        visited+=1
        if visited%2048==0 and (monotonic()>stop or visited>cap):
            raise TimeoutError((e,sg,visited))
        s=9*g//4
        if e:s=min(s-1,3*g-int(sg<0)-max(1,(len(w)-1)//2))
        limit=(2*s*s+s-1)//4
        mass=[0,0]
        pairs=[0,0]
        frontier=[]
        for i,(side,a,d) in enumerate(w):
            if side<0:
                if e and max(a,d)>g:return
                if a:frontier.append((i,0,a))
                if d:frontier.append((i,1,d))
            else:
                z=g//d*a
                mass[side]+=z
                pairs[side]+=mass[1-side]*z
                if (i==0 or i+1==len(w)) and 2*z>s:return
        if max(mass)>s or max(pairs)>limit:return
        # Examine only contiguous known prefixes at the two ends.
        for digits in (w,w[::-1]):
            x=[0,0]
            y=[0,0]
            for side,a,d in digits:
                if side<0:break
                z=g//d*a
                x[side]+=z
                y[side]+=z*(s-x[1-side])
            if max(y)>limit:return
        base=coefficient(w,t,0)
        if not frontier:
            val=1
            for _,u,_ in w:val*=u
            if mass[0]==mass[1] and val>=N0 and base%mod==0:
                raise ArithmeticError(('undecided',e,sg,w))
            return
        if not base%mod:raise ValueError(('precision',e,sg,w))
        single=[coefficient(w,t,1<<j)*q for j,(_,_,q) in enumerate(frontier)]
        # Every coefficient with two or more tags contributes at least
        # two denominator factors. Compute them directly when needed.
        mult=[1]
        for _,_,q in frontier:mult+= [x*q for x in mult]
        common=mod
        for m in range(3,len(mult)):
            if m&(m-1):common=gcd(common,coefficient(w,t,m)*mult[m])
        if base%gcd(common,*single):return
        k=min((j for j,(_,_,q) in enumerate(frontier) if q<=g),
              key=lambda j:(gcd(mod,single[j]),frontier[j][2],-j))
        i,right,D=frontier[k]
        _,a,d=w[i]
        def put(v):enum(w[:i]+v+w[i+1:])
        if D<g or not e:put(((-1,a,2*d) if right else (-1,2*a,d),))
        divisor=gcd(common,base*D,*(x for j,x in enumerate(single) if j!=k))
        rhs=-t*single[k]
        n=base
        while divisor>1 and n%2==0:
            if rhs%2:return
            n//=2
            rhs//=2
            divisor//=2
        first=rhs*pow(n,-1,divisor)%divisor
        if divisor==1:first,divisor=1,2
        if not first%2:return
        tag=1-w[i+1 if right else i-1][0]
        assert tag in (0,1)
        room=(s-mass[tag])//(g//D)
        if room>divisor*cap:raise TimeoutError('width')
        for j in range(first,room+1,divisor):
            Z=(tag,j,D)
            if right:put(((-1,a,2),Z))
            else:put((Z,(-1,2,d)))
            if D>=max(a,d) and (not a or not d or w[i-1][0]==w[i+1][0]):
                put((Z,))
    for w in seeds():enum(w)
    return visited


def main():
    assert __debug__
    high_bound()
    h=int(os.getenv("BF_GAPS"))
    assert h>=3
    start=monotonic()
    stop=start+int(os.getenv("BF_SEC","300"))
    cap=int(os.getenv("BF_NODES","1000000"))
    total=0
    print("seeds",sum(1 for _ in seeds()),flush=True)
    for e in [0]+list(range(3,h)):
        for sg in (1,-1):
            v=check(e,h,sg,stop,cap)
            total+=v
            if v>5000 or not e or e%8==0:print("checked dyadic",e,sg,v,round(monotonic()-start,2),flush=True)
    print("Completed gaps",h,total,round(monotonic()-start,2),flush=True)
