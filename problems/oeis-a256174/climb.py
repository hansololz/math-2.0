"""Search for the first positive p-adic gains. Exact integer representatives."""
from collections import Counter
from time import monotonic

from excursions import plan
from charges import quotas,killing


def energy(w):
    x=0
    t=0
    for r in w:
        y=r-x
        t+=x**3+y**3
        x=y
    return t+abs(x)**3


def variance_energy(w):
    # Six times the integral of z^2 along this subpath, minimized over
    # vertical translations. z=X-Y and t=(X+Y)/2.
    x=t=u=0
    for i,r in enumerate(w):
        y=r-x
        t+=x**3+y**3
        u+=(1 if i%2==0 else -1)*r*(y-x)
        x=y
    return t-(3*u*u)//(4*sum(w))


def index(table,p):
    buckets=[[] for i in range(p+1)]
    def add(row):
        a,b,w,(x,y,z,t)=row
        key=(-y*pow(x,-1,p))%p if x%p else p
        buckets[key].append(row)
    add((0,0,(),(1,0,0,1)))
    for lst in table.values():
        for row in lst:
            add(row)
    for tab in buckets:
        tab.sort(key=lambda row:row[0]+row[1])
    return buckets


def climb(table,B,s,p,sign,n,kmin,kmax,D3min,fee,rmin,wall=30,nodecap=10**7,trace=False):
    T=B*(B+1)//p
    stop=monotonic()+wall
    buckets=index(table,p)
    counts=Counter()
    level=2*s**3-6*D3min
    def check(w):
        return 2*w[0]<=s and energy(w)<=level and fee(w)

    def walk(x,y,A,C,w,m):
        counts['walk']+=1
        counts['gain']=max(n-m,counts['gain'])
        if counts['walk']>nodecap or monotonic()>stop:
            raise TimeoutError('climb budget')
        if not m:
            return w
        key=x*pow(y,-1,p)%p if y%p else p
        # Each chosen integral word is followed by an ordinary light digit.
        for a,b,z,(i,j,k,h) in buckets[key]:
            if a+b+A+C+m>2*s:
                break
            counts['integral']+=1
            d=len(w)+len(z)
            if d+m>kmax:
                continue
            U,V=(A+b,C+a) if len(w)%2 else (A+a,C+b)
            if U+(m+1-d%2)//2>s or V+(m+d%2)//2>s:
                continue
            ww=w+z
            if z and not check(ww):
                continue
            counts['match']+=1
            X,Y=i*x+j*y,k*x+h*y
            assert not X%p and Y%p
            X//=p
            room=s-(V if d%2 else U)
            room=min(room-(m-1)//2,s//2 if d==0 else s)
            if room<=0:
                continue
            # All r that increase the common valuation by one.
            if X%p:
                start=(-T*Y*pow(X,-1,p))%p
                assert start
                for r in range(start,room+1,p):
                    top=(r*X+T*Y)//p
                    bot=T*X
                    if m>1 and top%p and (d+m==kmax or U+V+r+p+m-1>2*s):
                        continue
                    total=ww+(r,)
                    if not check(total):
                        continue
                    ans=walk(top,bot,U+r*(d%2==0),V+r*(d%2),total,m-1)
                    if ans is not None:
                        return ans
            # A zero step resets the direction to (unit,0), so the next
            # integral block must have top-left divisible by p.
            if d+1+m>=kmax or U+V+1+m+rmin>=2*s:
                continue
            room=min(room,2*s-U-V-1-m-rmin)
            for r in range(1,room+1):
                if not r%p:
                    continue
                top=r*X+T*Y
                if not top%p:
                    continue
                total=ww+(r,)
                if not check(total):
                    continue
                ans=walk(top,p*T*X,U+r*(d%2==0),V+r*(d%2),total,m)
                if ans is not None:
                    return ans
        return None
    try:
        found=walk(1,sign,0,0,(),n)
    except TimeoutError:
        counts['incomplete']+=1
        found='timeout'
    if trace:
        print('climb',B,s,p,sign,n,counts,found,round(monotonic()+wall-stop,2),flush=True)
    return counts,found


def pilot(B,s,p,exps,kmin,kmax,D3min,wall=30,budget=1500000,trace=True):
    N=B*(B+1)
    n=abs(exps[p])
    assert n>0
    sign=1 if exps[p]>0 else -1
    fee,need,fs=quotas(B,s,exps,kmin,kmax,p,trace)
    rmin=min([a+b for a,b,bd,h in killing(p,p,N//p,1,s,s,lambda w:w-1) if not bd]+[2*s+1])
    def filt(w):
        return variance_energy(w)<=2*s**3-6*D3min and fee(w)
    atom,integ,R,cen=plan(B,s,p,n,kmin,kmax,extra=filt,trace=trace,wall=wall,budget=budget,rmin=rmin)
    if trace:
        print('table',cen,flush=True)
    return peak(integ,B,s,p,sign,n,kmin,kmax,D3min,fee,rmin,wall=wall,trace=trace)

def main():
    from moments import initial
    from charges import factors
    from pathlib import Path
    import json
    import os
    from excursions import control
    if os.getenv("BF_DIRECT"):
        control()
    for key in os.environ['BF_CLIMB'].split(';'):
        B,S,p=map(int,key.split(','))
        rows=Path(__file__).with_name('spectrum-121-200.jsonl')
        for row in map(json.loads,rows.read_text().splitlines()):
            if row['b']!=B:
                continue
            for s,u,v,z,mi,mx,sur in row['open']:
                if s!=S:
                    continue
                exps=dict(zip(factors(B),z))
                min3=min(r[0] for r in initial(B,s,u,v))
                print('testing',B,s,p,exps,mi,mx,'D3>=',min3,flush=True)
                pilot(B,s,p,exps,mi,mx,min3,wall=int(os.getenv('BF_SEC','45')))

def controls():
    from itertools import product
    from excursions import costs
    count=positive=0
    for B,s,p,kmax in [(5,5,2,6),(6,6,3,6),(10,7,5,5),(12,7,3,6),
                        (14,8,7,5),(20,9,5,5),(22,8,11,5)]:
        N=B*(B+1)
        T=N//p
        assert N%p==0 and T%p
        for sign in (1,-1):
            highest=0
            for k in range(1,kmax+1):
                for w in product(range(1,s+1),repeat=k):
                    if 2*w[0]>s or max(costs(w))>s or energy(w)>2*s**3:
                        continue
                    x,y=1,sign
                    for r in w:
                        x,y=r*x+N*y,N*x
                    v=-k
                    while x%p==0 and y%p==0:
                        x//=p
                        y//=p
                        v+=1
                    highest=max(highest,v)
            for n in range(1,kmax+1):
                _,tab,_,_=plan(B,s,p,n,0,kmax,verify=True)
                c,w=climb(tab,B,s,p,sign,n,0,kmax,0,lambda w:True,0)
                assert not c['incomplete'] and bool(w)==(highest>=n),(B,s,sign,n,w,highest)
                if w:
                    x,y=1,sign
                    for r in w:
                        x,y=r*x+N*y,N*x
                    assert x%p**(len(w)+n)==y%p**(len(w)+n)==0
                    positive+=1
                count+=1
    print('first-gain brute-force comparisons',count,'including',positive,'positive')

def peak(table,B,s,p,sign,n,kmin,kmax,D3min,fee,rmin,wall=30,trace=False):
    # Bound how many positions can be covered by disjoint integral blocks,
    # after charging one unit per run. Actual k>=kmin.
    mins=[(d,min(a+b-d for a,b,w,M in lst)) for d,lst in table.items() if d and lst]
    allowance=2*s-kmin
    best=[0]*(allowance+1)
    for i in range(1,len(best)):
        best[i]=max([best[i-1]]+[d+best[i-c] for d,c in mins if 0<c<=i])
    assert all(c>0 for d,c in mins)
    zeros=2+allowance//rmin
    target=max(n,(kmin+n-best[-1]-zeros+1)//2)
    if trace:
        print('peak',B,s,'integral costs',mins,'length bound',best[-1],'zeros',zeros,
              'target',target,flush=True)
    return climb(table,B,s,p,sign,target,kmin,kmax,D3min,fee,rmin,wall=wall,trace=trace)
