"""Integral consecutive token words for p^2 exactly dividing N."""
from collections import defaultdict,Counter
from time import monotonic
from excursions import mult,join,costs
from climb import energy,variance_energy
from charges import quotas,killing


def light(p,T,t):
    if t<0:
        r=-t
        return r*r,0,p*r*T,-T*T
    if t%p:
        return t,p*T,0,t
    assert t%(p*p)
    return t//p,T,T,0


def split(p,w):
    return tuple(t for r in w for t in ((r,-r) if r%p else (r,)))


def body(z):
    return (abs(z[0]),)+tuple(t for t in z[1:] if t>0) if z else ()


def partial(t,p):
    return t>0 and t%p!=0


def fit(t,u,p):
    return u==-t if partial(t,p) else u>0


def apply(p,L,h):
    a,b,c,d=L
    x,y,z,w=h
    return a*x+b*y,a*z+b*w,c*x+d*y,c*z+d*w


def atomplan(B,s,p,n,kmin,kmax,filt,wall=30,cap=400000,trace=False):
    q=p*p
    N=B*(B+1)
    T=N//q
    assert N%q==0 and T%p
    stop=monotonic()+wall
    atom=defaultdict(list)
    integ=defaultdict(list)
    res=defaultdict(list)
    plateau=defaultdict(list)
    count=Counter()
    budget=2*(2*s-kmin)
    depth=2*kmax-n
    def check(z):
        count['checked']+=1
        if not count['checked']%4096 and monotonic()>stop:
            raise TimeoutError('table time')
        w=body(z)
        a,b=costs(w)
        rest=(max(0,n-(z[0]<0)-partial(z[-1],p))+1)//2
        if len(w)+rest>kmax or a+b+rest>2*s or max(a,b)+max(0,(rest-1)//2)>s:
            return False
        return filt(w)
    def save(tab,z,M,c):
        count['saved']+=1
        if count['saved']>cap:
            raise OverflowError('table budget')
        tab[len(z)].append((c,z,M))

    for r in range(q,s+1,q):
        if check((r,)):
            save(atom,(r,),(r//q,T,T,0),2*(r-1))
    start=[r for r in range(1,s+1) if r%q]
    end=[-r if r%p else r for r in start]
    for t in end+[r for r in start if r%p]:
        r=abs(t)
        save(plateau,(t,),light(p,T,t),(r-1)*(1+(r%p==0)))

    for d in range(1,depth+1):
        for i in range(1,d-1):
            if not plateau[i] or not res[d-i-1]:
                continue
            for a,w,M in plateau[i]:
                for b,v,K in res[d-i-1]:
                    if a+b>budget:
                        break
                    if not fit(w[-1],v[0],p):
                        continue
                    if not check(w+v):
                        continue
                    h=join(p,T,M,K)
                    for r in ([-v[-1]] if partial(v[-1],p) else start):
                        c=a+b+(abs(r)-1)*(1+(r%p==0))
                        if c>budget:
                            continue
                        z=w+v+(r,)
                        if not check(z):
                            continue
                        A,D,C,F=apply(p,light(p,T,r),h)
                        if A%p:
                            save(plateau,z,(A,D,C,F),c)
                        else:
                            save(atom,z,(A//p,D,C,p*F),c)
        integ[d].extend(atom[d])
        for i in range(1,d):
            if not atom[i] or not integ[d-i]:
                continue
            for a,w,M in atom[i]:
                for b,v,K in integ[d-i]:
                    if a+b>budget:
                        break
                    if fit(w[-1],v[0],p) and check(w+v):
                        save(integ,w+v,mult(K,M),a+b)
        integ[d].sort(key=lambda row:row[0])
        res[d]=[row for row in integ[d] if row[2][0]%p==0]
        if trace and (integ[d] or plateau[d]):
            print('sizes',d,len(atom[d]),len(integ[d]),len(res[d]),len(plateau[d]),
                  count,round(monotonic()+wall-stop,2),flush=True)
    return integ,count

def direct(z,p,T):
    D=1
    M=(1,0,0,1)
    for t in z:
        if t%(p*p):
            a,b,c,d=light(p,T,t)
            M=mult((a,p*b,p*c,p*p*d),M)
            D*=p
        else:
            M=mult((t//(p*p),T,T,0),M)
    return tuple(x//D for x in M) if not any(x%D for x in M) else None


def controls():
    from itertools import product
    for B,p,s,k in [(4,2,6,6),(9,3,11,5),(20,2,8,5),(27+8,3,10,5)]:
        T=B*(B+1)//(p*p)
        tab,count=atomplan(B,s,p,0,0,k,lambda w:True)
        found={z:M for lst in tab.values() for c,z,M in lst}
        assert len(found)==sum(map(len,tab.values()))
        brute={}
        for d in range(1,k+1):
            for w in product(range(1,s+1),repeat=d):
                if max(costs(w))>s:
                    continue
                z=split(p,w)
                for i in range(1+int(w[0]%p!=0)):
                    for j in range(1+int(w[-1]%p!=0)):
                        v=z[i:len(z)-j]
                        if not v:
                            continue
                        M=direct(v,p,T)
                        if M:
                            brute[v]=M
        assert brute==found,(len(brute),len(found),list(brute.keys()-found.keys())[:5])
        print('square controls',B,s,k,len(brute),flush=True)

def walk(tab,B,s,p,sign,n,kmin,kmax,filt,rmin,wall=30,trace=False,improve=True,tie=False):
    T=B*(B+1)//(p*p)
    stop=monotonic()+wall
    indexes=defaultdict(list)
    minimum={}
    for lst in tab.values():
        for c,z,M in lst:
            a,b,_,_=M
            x=(-b*pow(a,-1,p))%p if a%p else p
            indexes[x,min(z[0],0)].append((c,z,M))
            length=sum(1+(t%p==0) for t in z)
            minimum[length]=min(c,minimum.get(length,c))
    room=2*(2*s-kmin)
    best=[0]*(room+1)
    assert all(a>0 for a in minimum.values())
    for i in range(1,room+1):
        best[i]=max([best[i-1]]+[d+best[i-a] for d,a in minimum.items() if a<=i])
    zeros=2+(2*s-kmin)//rmin
    target=max(n,(2*kmin+2*n-best[-1]-2*zeros+3)//4) if improve else n
    if trace:
        print('peak',B,s,minimum,'length twice',best[-1],'zeros',zeros,'target',target,flush=True)
    stats=Counter()
    def valid(z,m):
        if not z:
            return True
        w=body(z)
        more=max(0,m-partial(z[-1],p)+1)//2
        if len(w)+more>kmax or 2*w[0]>s or sum(w)+more>2*s or max(costs(w))+more//2>s:
            return False
        return filt(w)
    def extend(x,y,z,m,gained):
        if tie and not m:
            assert (B,s,p,sign,n,rmin)==(175,120,5,-1,3,48)
            w=body(z)
            a,b=1,-1
            for r in w:
                a,b=r*a+30800*b,30800*a
            v=-len(w)
            while not a%7 and not b%7:
                a,b=a//7,b//7
                v+=1
            remain=abs(23-v)
            low=max(kmin,len(w)+remain)
            spare=2*(2*s-low)-sum((abs(t)-1)*(1+(t%p==0)) for t in z)
            if spare<0 or low>kmax:
                return None
            length=2*(low-len(w))+partial(z[-1],p)
            free=2+spare//(2*rmin)
            m=max(0,(length-best[spare]-2*(gained-n+free)+3)//4)
            stats['raised']+=bool(m)
            if m and not valid(z,m):
                return None
        if not m:
            return z
        stats['visits']+=1
        stats['gains']=max(stats['gains'],gained)
        if monotonic()>stop:
            raise TimeoutError('square walk')
        key=x*pow(y,-1,p)%p if y%p else p
        then=-z[-1] if z and partial(z[-1],p) else 0
        from itertools import chain
        empty=[] if key else [(0,(),(1,0,0,1))]
        for _,v,(a,b,c,d) in chain(empty,indexes[key,then]):
            ww=z+v
            if v and not valid(ww,m):
                continue
            X,Y=a*x+b*y,c*x+d*y
            assert X%p==0 and Y%p
            X//=p
            for t in ([-ww[-1]] if ww and partial(ww[-1],p) else range(1,s+1)):
                if not t%(p*p):
                    continue
                i,j,k,h=light(p,T,t)
                A,C=i*X+j*Y,k*X+h*Y
                gain=int(A%p==0)
                z1=ww+(t,)
                stats['test']+=1
                if not gain and 2*s-kmin-sum(abs(u)-1 for u in z1 if u>0)<rmin:
                    continue
                if not valid(z1,m-gain):
                    continue
                out=extend(A//p,C,z1,m-1,gained+1) if gain else extend(A,p*C,z1,m,gained)
                if out is not None:
                    return out
        return None
    out=extend(1,sign,(),target,0)
    if trace:
        print('walk',B,s,p,sign,n,stats,out,round(monotonic()+wall-stop,2),flush=True)
    return out


def pilot(B,s,p,es,mn,mx,D3,wall=30,trace=True):
    q=p*p
    n=abs(es[p])
    assert n
    T=B*(B+1)//q
    sign=1 if es[p]>0 else -1
    fee,need,alloc=quotas(B,s,es,mn,mx,p,trace)
    level=2*s**3-6*D3
    rmin=min([a+b for a,b,bd,h in killing(p,q,T,1,s,s,lambda w:w-1) if not bd]+[2*s+1])
    tab,stats=atomplan(B,s,p,n,mn,mx,lambda w:variance_energy(w)<=level and fee(w),
                       wall=wall,trace=trace)
    return walk(tab,B,s,p,sign,n,mn,mx,lambda w:energy(w)<=level and fee(w),rmin,
                wall=wall,trace=trace)


def walk_controls():
    from itertools import product
    checks=found=0
    for B,p,s,k in [(4,2,7,5),(8+1,3,10,4),(20,2,9,5),(35,3,12,4)]:
        T=B*(B+1)//(p*p)
        N=B*(B+1)
        for sign in [1,-1]:
            best=0
            for d in range(1,k+1):
                for w in product(range(1,s+1),repeat=d):
                    if 2*w[0]>s or max(costs(w))>s or energy(w)>2*s**3:
                        continue
                    X,Y=1,sign
                    for r in w:
                        X,Y=r*X+N*Y,N*X
                    n=-2*d
                    while X%p==0 and Y%p==0:
                        X//=p
                        Y//=p
                        n+=1
                    best=max(best,n)
            # A valid prefix may end at a partial run, which can force the
            # next token to lose. Compare at the first token attaining a
            # height, not just at completed runs.
            partial_best=0
            for d in range(1,k+1):
                for w in product(range(1,s+1),repeat=d):
                    if 2*w[0]>s or max(costs(w))>s or energy(w)>2*s**3 or not w[-1]%p:
                        continue
                    X,Y=1,sign
                    for r in w[:-1]:
                        X,Y=r*X+N*Y,N*X
                    X,Y=w[-1]*X+p*p*T*Y,p*p*w[-1]*Y
                    n=-2*(d-1)-1
                    while X%p==0 and Y%p==0:
                        X//=p
                        Y//=p
                        n+=1
                    partial_best=max(partial_best,n)
            for n in range(1,2*k+1):
                tab,_=atomplan(B,s,p,n,0,k,lambda w:True)
                z=walk(tab,B,s,p,sign,n,0,k,lambda w:energy(w)<=2*s**3,1,improve=False)
                checks+=1
                found+=bool(z)
                assert bool(z)==(max(best,partial_best)>=n),(B,s,p,sign,best,partial_best,n,z)
    print('square climb comparisons',checks,'positive',found,flush=True)


def main():
    import json,os
    from pathlib import Path
    from charges import factors
    from moments import initial
    if os.getenv('BF_DIRECT'):
        controls()
        walk_controls()
    for key in os.environ['BF_SQUARE'].split(';'):
        B,p=map(int,key.split(','))
        rows=Path(__file__).with_name('spectrum-121-200.jsonl')
        for row in map(json.loads,rows.read_text().splitlines()):
            if row['b']==B:
                for s,u,v,z,mi,mx,sur in row['open']:
                    es=dict(zip(factors(B),z))
                    min3=min(r[0] for r in initial(B,s,u,v))
                    print('square',B,s,p,es,mi,mx,'D3>=',min3,flush=True)
                    pilot(B,s,p,es,mi,mx,min3,wall=int(os.getenv('BF_SEC','45')))
