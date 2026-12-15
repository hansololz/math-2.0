"""First hits for opposite signs at B=220 using audit_words, no C# code."""
from time import monotonic
import os
from audit_words import Alphabet,tables
from batch import rows


def attempt(N,s,p,target,limit,slack,sign,E,stop):
    # Any integral gap (or an intermediate constituent of it) has
    # mass at most limit and length at most slack. Independently allow
    # a single light after it to be as large as limit+1.
    A=Alphabet(p,1,N,s)
    # Relax paths of at most slack high runs, stopping when top vanishes.
    # For each ray use bottom/top mod p. The first vanishing block in a
    # resonant gap is no more expensive than the whole gap.
    best={0:0}
    rho=limit+1
    for _ in range(slack):
        for key,fee in list(best.items()):
            for r,(a,t,_,_) in A.high.items():
                den=(a+t*key)%p
                cost=fee+r-1
                if not den:rho=min(rho,cost)
                else:
                    y=t*pow(den,-1,p)%p
                    best[y]=min(best.get(y,limit+1),cost)
    tab,ct=tables(A,s,0,2*s-limit,slack,E,lambda w:True,rho,stop,mass_limit=limit)
    print('p',p,'table',ct,flush=True)
    # top coordinate normalized modulo p must vanish just before a
    # nondecreasing nonhigh. Sort integral gaps by the required ray.
    buckets=[[] for _ in range(p+1)]
    def ray(x,y):
        assert x%p or y%p
        return p if y%p==0 else x*pow(y,-1,p)%p
    for w,m,_,(a,b,c,d) in tab+[((),0,0,(1,0,0,1))]:
        assert m==2*sum(w)
        buckets[ray(-b,a)].append((m//2,len(w),a,b,c,d))
    for group in buckets:group.sort()
    steps=0
    record=0
    stack=[(0,0,0,1,sign)]
    while stack:
        h,cost,loss,x,y=stack.pop()
        steps+=1
        if steps%4096==0 and monotonic()>stop:raise TimeoutError(p)
        if h>=target:raise ValueError(('surviving prefix',h,cost))
        record=max(record,h)
        for m,n,a,b,c,d in buckets[ray(x,y)]:
            if m+cost>limit:break
            if loss+n>slack:continue
            u,v=a*x+b*y,c*x+d*y
            assert u%p==0 and v%p!=0
            # Direct matrix multiplication using A(r) multiplied by N.
            for r in range(1,limit-cost-m+2):
                if r%p==0:continue
                j,k=r*u+N*v,N*u
                assert j%p==k%p==0
                g=int(j%(p*p)==0)
                fac=p**(1+g)
                assert j%fac==k%fac==0
                if loss+n+1-g<=slack and cost+m+r-g<=limit:
                    stack.append((h+g,cost+m+r-g,loss+n+1-g,j//fac,k//fac))
    print('max height',record,'target',target,'steps',steps,flush=True)
    return target+limit+1


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    [(b,s,exps,mi,ma,E,op)]=[r for r in rows(220,220) if r[1]==180]
    n=exps[13]
    m=-exps[11]
    assert ma==82 and n==69 and m==70
    h=n-ma//2
    g=m-ma//2
    assert h>0 and g>0 and (n-h)+(m-g)>=ma
    N=b*(b+1)
    left=attempt(N,s,13,h,155,ma-n,1,E,stop)
    right=attempt(N,s,11,g,147,ma-m,-1,E,stop)
    assert left+right>2*s
    print('Completed opposing prefixes',left,right,2*s,round(monotonic()-start,3))
