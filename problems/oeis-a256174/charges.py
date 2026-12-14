"""Directional p-adic run charges, for screening rational eigenvalues."""
from collections import deque
from itertools import combinations
from sympy import factorint


def factors(B):
    return {int(p):(int(e),int(p**e)) for p,e in factorint(B*(B+1)).items()}


def push(bucket,z):
    if any(all(a<=b for a,b in zip(t,z)) for t in bucket):
        return False
    bucket[:]=[t for t in bucket if not all(a<=b for a,b in zip(z,t))]
    bucket.append(z)
    return True


def killing(p,q,T,sign,s,cap,fee,all_possible=False):
    """Pairs of lower costs in the two parities and an endpoint flag."""
    t=T*sign%p
    assert t
    inv=pow(t,-1,p)
    out=[]
    if all_possible:
        # All high, enough to charge one digit of size q in each parity.
        push(out,(q-1,q-1,0,2))
    # x = bottom / top, orientation from the required endpoint toward center.
    # A surviving light always resets x to zero.
    states={}
    work=deque()
    for z in (0,1):
        for side in (0,1):
            work.append((z,side,0,0,z,0))
    while work:
        x,side,a,b,bound,h=work.popleft()
        for u in range(1,(s//(2 if bound and h==0 else 1))//q+1):
            cost=fee(u*q)
            if cost>cap-(b if side else a):
                continue
            A,B=(a,b+cost) if side else (a+cost,b)
            key=(x+u*inv)%p
            if key==0:
                push(out,(A,B,bound,h+1))
            else:
                y=pow(key,-1,p)
                seen=states.setdefault((y,1-side,bound),[])
                if push(seen,(A,B,h+1)):
                    work.append((y,1-side,A,B,bound,h+1))
    return out


def add_costs(sets,cap,limit):
    # At most one block can use each endpoint when charges are disjoint.
    group=[(0,0,0,0)]
    for sign,choices in sets:
        new=[]
        for a,b,left,right in group:
            for x,y,bd,h in choices:
                l=left+bd*(sign>0)
                r=right+bd*(sign<0)
                if l<=1 and r<=1 and a+x<=cap and b+y<=cap and a+b+x+y<=limit:
                    push(new,(a+x,b+y,l,r))
        group=new
    return group


def screen(b,s,z,kmin,kmax,trace=False):
    N=b*(b+1)
    fs=factors(b)
    assert len(fs)==len(z)
    items=[(p,e,q,exp) for (p,(e,q)),exp in zip(fs.items(),z)]
    cap=s-kmin//2
    limit=2*s-kmin
    base=sum(q-1 for p,e,q,exp in items)
    out=[]
    for p,e,q,exp in items:
        sign=1 if exp>=0 else -1
        all_possible=exp==0 and s%q==0 and all(q*t<=s for r,f,t,d in items if r!=p)
        # Choose large prime powers first. Each selected block pays the
        # actual cost for now. Other requirements are charged separately.
        opts=killing(p,q,N//q,sign,s,cap,lambda w:w-1,all_possible)
        if not opts:
            return 'no block',p
        # Each maximal q-multiple costs all e valuation steps.
        newmin=(abs(exp)+e-1)//e+min(h for a,b,t,h in opts)
        kmin=max(kmin,newmin)
        if kmin>kmax:
            return 'valuation',p
        out.append((p,q,sign,opts,all_possible))
        if trace:
            print(p,q,sign,'min',min(a+b for a,b,t,h in opts),min(h for a,b,t,h in opts),
                  'options',len(opts))
    cap=s-kmin//2
    limit=2*s-kmin
    out.sort(key=lambda it:-it[1])
    for n in range(len(out),0,-1):
        for sub in combinations(out,n):
            if n>=2 and sub[-1][1]*sub[-2][1]<=s:
                continue
            selected={p for p,q,sign,opts,all_possible in sub}
            other=[q for p,e,q,a in items if p not in selected]
            # Those not in the subset require one occurrence each. A
            # selected run may already cover them. Deduct their charges.
            net=0
            actual=[]
            for p,q,sign,opts,all_possible in sub:
                actual.append((sign,opts))
                if other and min(other)*q<=s:
                    def fee(r):
                        return r-1-sum(u-1 for u in other if r%u==0)
                    opts=killing(p,q,N//q,sign,s,cap,fee,all_possible)
                net+=min(a+b for a,b,bd,h in opts)
            net+=sum(u-1 for u in other)
            if net>limit:
                return 'total',sorted(selected)
            if not add_costs(actual,cap,limit):
                return 'parity',sorted(selected)
    return None

def quotas(B,s,exponents,kmin,kmax,core=None,trace=False):
    """Split each run's excess into nonnegative fees for its prime powers.
    Lower bound fees still needed outside any trial substring.
    """
    N=B*(B+1)
    items=sorted(((q,p,e,exponents[p]) for p,(e,q) in factors(B).items()),reverse=True)
    alloc={}
    for q,p,e,exp in items:
        f=[0]*(s+1)
        for r in range(q,s+1,q):
            if any(z>q and r%z==0 for z,*_ in items):
                f[r]=q-1
            else:
                f[r]=r-1-sum(z-1 for z,*_ in items if z<q and r%z==0)
            assert f[r]>=q-1
        alloc[p]=f
    assert all(sum(f[r] for f in alloc.values())<=r-1 for r in range(1,s+1))
    need={}
    for q,p,e,exp in items:
        t=N//q
        opts=killing(p,q,t,1 if exp>=0 else -1,s,s-kmin//2,alloc[p].__getitem__)
        allok=exp==0 and s%q==0 and all(q*z<=s for z,r,_,_ in items if r!=p)
        minimum=min([a+b for a,b,d,h in opts]+([kmin*(q-1)] if allok else [2*s+1]))
        need[p]=minimum
    if trace:
        print('quotas',need,flush=True)
    # Capacity loss of each run to each prime, incl. units.
    caps=[e*kmax-abs(exp) for q,p,e,exp in items]
    valuation=[]
    for q,p,e,exp in items:
        vals=[0]*(s+1)
        for j in range(e):
            t=p**(j+1)
            for r in range(t,s+1,t):
                vals[r]+=1
        valuation.append(vals)
    n=abs(exponents[core]) if core else 0
    checks=[(v,c) for v,c in zip(valuation,caps) if c<=2*s]
    allowance=2*s-kmin
    def simple(w):
        loss=sum(w)-len(w)
        if loss>allowance:
            return False
        for q,p,e,exp in items:
            f=alloc[p]
            charge=need[p]
            if loss+charge>allowance or not charge:
                if not charge:
                    continue
            fee=sum(f[r] for r in w)
            loss+=max(0,charge-fee)
            if loss>allowance:
                return False
        for v,c in checks:
            if sum(v[r] for r in w)>c:
                return False
        return True
    return simple,need,alloc
