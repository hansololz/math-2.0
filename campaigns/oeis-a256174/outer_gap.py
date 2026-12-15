"""Enclose the endpoint ratio and then the integer |E| for fixed C."""
from math import isqrt, hypot
from time import monotonic
import os

B=1<<52


def divisors(c):
    n=c
    d=2
    ds=[1]
    while n>1:
        if d*d>n:d=n
        e=0
        while n%d==0:
            n//=d
            e+=1
        if e:
            ds=[t*d**j for j in range(3*e+1) for t in ds]
        d+=1
    return ds


def upper_f(R):
    # (R/B)^6 times a decreasing function of H, with H/B = sqrt(1+(R/B)^2)
    H=isqrt(R*R+B*B)
    return R**6*(R+H),B**6*(B+H)


def lower_f(R):
    H=isqrt(R*R+B*B)+1
    return R**6*(R+H),B**6*(B+H)


def ratio(u,v,c,w,error=None):
    # K=v/u, w=S^2, K/lambda <= K0 <= K*lambda.
    if error is None:error=500*c
    j=v/u
    r=j**(1/6)
    for _ in range(10):
        t=hypot(1,r)
        r=(j*(1+t)/(r+t))**(1/6)
    R=int(B*r)
    delta=(R*error+w-1)//w+10
    while True:
        lo,hi=max(B,R-delta),R+delta
        a,b=upper_f(lo)
        p,q=lower_f(hi)
        if (lo==B or a*u*(w+error)<b*v*w) and p*u*w>q*v*(w+error):
            return lo,hi
        delta*=2
        assert delta < 10000*B


def bound_e(c,w,lo,hi,error=None):
    # Outward integer rounding at both endpoints. The first term increases in r.
    h=isqrt(lo*lo+B*B)
    k=isqrt(hi*hi+B*B)+1
    low=(lo-B)*isqrt(c*(lo+h)*(B+h))//lo
    high=(hi-B)*(isqrt(c*(hi+k)*(B+k))+1)//hi+1
    if error is None:error=352*c*c
    err=(B*error+w-1)//w
    return max(1,(low-err+B-1)//B), (high+err)//B


def witness(c,u,v,e,mod):
    # Signed e, A assigned to u and D to v.
    sq=[[] for _ in range(mod)]
    for h in range(mod):
        sq[h*h%mod].append(h)
    for a in range(mod):
        for b in range(mod):
            V=a*b
            d=a-b
            for h in sq[(a*a+b*b+e)%mod]:
                U=(h+a)*(h+b)
                for n in range(mod):
                    if (c*c*((h-a)*n-a*h)-u*a**4)%mod:continue
                    if (c*c*((h-b)*n+b*h)-v*b**4)%mod:continue
                    if (c-e*(V-d*n)-U*d*d)%mod:continue
                    if (e*n*n-U*(d*n+V))%mod:continue
                    return a,b,h,n
    return None


def reject(c,u,v,e):
    for p in (2,3,5,7,8,9,11,13,16,17,19,23,25,29,31):
        if witness(c,u,v,e,p) is None:return p
    return 0


def run(start,limit,S):
    assert 1<=start<=limit and S>=100 and 384*80*limit<=36*S*S
    count=0
    saved=[]
    for c in range(start,limit+1):
        for u in divisors(c):
            v=c**3//u
            assert u*v==c**3
            if u>=v:continue
            count+=1
            lo,hi=ratio(u,v,c,S*S)
            a,b=bound_e(c,S*S,lo,hi)
            for e in range(a,b+1):
                saved.append((c,u,v,e))
                if len(saved)<=20:print('candidate',saved[-1],flush=True)
    return count,saved


def main():
    assert __debug__
    start=monotonic()
    limit=int(os.environ['BF_OUTER_GAP'])
    first=int(os.getenv('BF_FROM','1'))
    S=int(os.getenv('BF_SMALL_S','40000000'))
    for i in range(1,25):
        assert sorted(divisors(i))==[d for d in range(1,i**3+1) if i**3%d==0]
    # With u=1,v=8 the root r is between 1 and 2.
    lo,hi=ratio(1,8,2,40000000**2)
    assert B<lo<hi<2*B
    assert bound_e(2,40000000**2,lo,hi)==(2,1)
    assert bound_e(2,100**2,B,2*B)[0]==1
    count,remaining=run(first,limit,S)
    print('outer gap',first,limit,S,count,len(remaining),round(monotonic()-start,3),flush=True)
    for p in (2,3,5,7,8,9,11,13,16,17,19,23,25,29,31):
        assert witness(4,4,16,1,p) is not None   # a=b=2, h=3, n=10
    pending=[]
    counts={}
    for c,u,v,e in remaining:
        if isqrt(2*c)**2==2*c:
            counts['square']=counts.get('square',0)+2
            continue
        R=int((4*v/u)**(1/6))+1
        Z=(isqrt(c)+1)*R
        assert R>0 and R**6*u>=4*v and 40*192*Z<=18*S*S
        lo,hi=ratio(u,v,c,S*S,250*Z)
        low,high=bound_e(c,S*S,lo,hi,96*c*R**2)
        if not low<=e<=high:
            counts['sharper']=counts.get('sharper',0)+2
            continue
        for i,j,t in ((u,v,e),(v,u,-e)):
            k=reject(c,i,j,t)
            if k:counts[k]=counts.get(k,0)+1
            else:pending.append((c,i,j,t))
    print("discard",counts,"pending",len(pending),pending[:20])
    assert 2*len(remaining)==sum(counts.values())+len(pending)
    if pending and os.getenv('BF_SAVE')=='1':
        from pathlib import Path
        import json
        name=f'index-pending-{first}-{limit}-{S}.json'
        with Path(__file__).with_name(name).open('x',encoding='ascii') as out:
            json.dump(pending,out)
    assert not pending
