"""Exact checks of cyclic prime-power projection and the one-light case."""
from itertools import product
from math import gcd
from time import monotonic
import os


def times(A,B):
    a,b,c,d=A
    x,y,z,t=B
    return a*x+b*z,a*y+b*t,c*x+d*z,c*y+d*t


def matrix(word,n,q):
    mat=(1,0,0,1)
    s=1
    for r in word:
        d=gcd(r,q)
        mat=times(mat,(r//d,n//d,n//d,0))
        s*=n//d
    return mat,s


def gaps(word,q):
    i=next(j for j,r in enumerate(word) if r%q)
    v=word[i:]+word[:i]
    lights=[]
    high=[]
    for r in v:
        if r%q:
            lights.append(r)
            high.append([])
        else:
            high[-1].append(r)
    return lights,high


def continuant(w,q,T):
    u,v=1,0
    for r in w:
        u,v=r//q*u+T*T*v,u
    return u


def val(p,x):
    assert x
    i=0
    while not x%p:
        i+=1
        x//=p
    return i


def fees272(s,k,z):
    """Order 3,7,13,16,17. Simple core 17 has no mandatory discount."""
    assert 1<=s<272 and k>=1
    return [min(c,a*max(1,k-abs(z[q]))) for q,c,a in
            [(3,6,2),(7,30,6),(13,24,12)]]+[min(30,max(15,4*k-abs(z[2])+11)),0]


def credits272(r,endpoint=False):
    assert 1<=r<272
    out=[0 if r%3 else 2 if r==21 else min(6,2*r//3),
         0 if r%7 else min(30,6*r//7),
         0 if r%13 else min(24,12*r//13),
         30 if r%32==0 else 15 if r%16==0 else val(2,r),0]
    if endpoint:
        if r==39:out[0]=2
        if r%13==0:out[2]=min(48,12*r//13)
    assert sum(out)<r
    return out


def credits220(r):
    assert 1<=r<220
    out=[4 if r%8==0 else 3 if r%4==0 else 1 if r%2==0 else 0,
         0 if r%5 else (16,4,8,8,12)[r//5%5],
         0 if r%11 else (52,10,20,32,30,22,22,42,32,32,22)[r//11%11],
         0,0 if r%17 else 16]
    assert sum(out)<r
    return out


def verify_prices():
    def test(b,p,q,pay,minfee,cap):
        T=b*(b+1)//q
        assert T%p and all(pay(r)>=minfee for r in range(q,b,q))
        # Test all continuants of price strictly below the proposed pole fee.
        todo=[(1,0,0)]
        cheap=[(r//q,pay(r)) for r in range(q,b,q) if pay(r)<cap]
        count=0
        while todo:
            x,y,c=todo.pop()
            assert x%p
            count+=1
            for a,v in cheap:
                if c+v<cap:todo.append((a*x+T*T*y,x,c+v))
        print('Cyclic price',b,q,cap,'checked',count,flush=True)
    for i,(p,q,fee,cap) in enumerate([(3,3,2,6),(7,7,6,30),(13,13,12,24),(2,16,15,30)]):
        test(272,p,q,lambda r:credits272(r)[i],fee,cap)
    for r in range(1,272):
        assert credits272(r)[3]>=min(4,val(2,r))+11*(r%16==0)
        credits272(r,True)
    test(272,3,3,lambda r:credits272(r,True)[0],2,6)
    # For s=243, k<=53, the first gain from the positive end must
    # follow an initial run of 2 or 3 highs at 13.
    for d in (2,3):
        for w in product(range(13,162,13),repeat=d):
            if w[0]>102:continue
            x=y=1
            for r in w:x,y=(r//13*x+5*y)%13,5*x%13
            if x==0:assert sum(credits272(r,True)[2] for r in w)>=48
    def f(r):
        left=r-1-sum(q-1 for q in (4,3,11) if r%q==0)
        a=left if r%25==0 else 4 if r%5==0 else 0
        assert 4*min(2,val(5,r))<=a<=left
        return a
    for r in range(1,248):f(r)
    test(275,5,25,f,24,96)
    for r in range(1,220):
        assert credits220(r)[0]>=min(2,val(2,r))+(r%4==0)
    for i,(p,q,c,cap) in enumerate([(2,4,3,4),(5,5,4,16),(11,11,10,52),(17,17,16,32)]):
        test(220,p,q,lambda r:credits220(r)[i if i<3 else 4],c,cap)


def check_cuts(length):
    """Compare the credited positions before and after every linear split."""
    checks=0
    for p,q in ((2,4),(2,16),(3,3),(7,7),(13,13)):
        T=272*273//q
        def eligible(w):
            out=set()
            start=0
            for i,r in enumerate(w+(1,)):
                if r%q:
                    if start==0 or i==len(w) or not continuant(w[start:i],q,T)%p:
                        out.update(range(start,i))
                    start=i+1
            return out
        digits=(1,2,q,q*2,q*p)
        for w in product(sorted(set(digits)),repeat=length):
            target=eligible(w)
            for i in range(1,length):
                assert target<=eligible(w[:i])|{i+j for j in eligible(w[i:])}
                checks+=1
    print('Checked eligible positions at cuts',length,checks,flush=True)


def controls(limit,stop):
    total=poles=ret=single=0
    for p,q,T in [(2,2,3),(2,4,3),(3,3,2),(3,9,2),(5,5,2),(13,13,3740)]:
        n=q*T
        # Non-high residues include a nontrivial gcd when q>p.
        digits=sorted({1,p,q,q*2,q*3,q+1})
        for k in range(1,limit+1):
            for w in product(digits,repeat=k):
                if all(r%q==0 for r in w):continue
                if not total%2048 and monotonic()>stop:raise TimeoutError(total)
                (a,b,c,d),s=matrix(w,n,q)
                trace=a+d
                assert a*d-b*c==(-1)**k*s*s
                light,blocks=gaps(w,q)
                h=1
                for r,g in zip(light,blocks):
                    h*=r//gcd(q,r)*continuant(g,q,T)
                assert (trace-h)%p==0
                assert (trace%p==0)==any(continuant(g,q,T)%p==0 for g in blocks)
                if a+b==c+d:
                    u=a+b
                    assert u*trace==u*u+(-1)**k*s*s
                    assert (trace%p==0)==(u%p==0 and s*s%(p*u)==0)
                    assert (trace%p==0)==(abs(val(p,u)-val(p,s))<val(p,s))
                    ret+=1
                if q==p and val(p,s)==val(p,trace)+1:
                    single+=1
                total+=1
                poles+=int(trace%p==0)
    print('Checked cyclic',limit,total,poles,ret,single,flush=True)
    return total,poles,ret,single


def main():
    assert __debug__
    t=monotonic()
    stop=t+int(os.getenv('BF_SEC','60'))
    verify_prices()
    limit=int(os.environ['BF_CYCLIC'])
    check_cuts(min(6,limit))
    controls(limit,stop)
    print('Completed cyclic',round(monotonic()-t,3))
