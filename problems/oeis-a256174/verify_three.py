r"""Independent exact checker. No import of the discovery search or its data.

Usage from the root: $env:BF_CERT='all' then .\lab.cmd Run oeis-a256174
Set BF_CERT to one of the listed prime bases for a smaller batch.
"""
from itertools import product
from math import gcd,prod
from os import getenv
from time import monotonic

# First exponent in the infinite family for each base.
CUTOFF = {7:4, 11:18, 13:5, 17:3, 19:13, 53:3, 109:7}


def multiply(w,t):
    # Compute columns separately, including empty matrix.
    def col(v,z):
        for n in reversed(w):
            v,z=n*v+t*z,t*v
        return v,z
    a,c=col(1,0)
    b,d=col(0,1)
    return a,b,c,d


def allowed(w):
    # Check the whole prefix. Shorter prefixes can only tighten it.
    for i in (0,1):
        # Count all later opposite-class runs up to a total of 3,
        # i.e. subtract earlier opposite-class mass from 3.
        pairs=sum(w[j]*(3-sum(w[1-i:j:2])) for j in range(i,len(w),2))
        if 2*pairs>9:
            return False
    return True


def cases(sign):
    out={}
    for k in range(1,5):
        for w in product((1,2),repeat=k):
            if any(sum(w[i::2])>2 for i in (0,1)):
                continue
            a,b,c,d=multiply(w,3*sign)
            for kind,value,admissible in (('left',a-c,allowed(w)),
                                          ('middle',a,True),
                                          ('right',a+b,allowed(w[::-1]))):
                if not admissible:
                    continue
                x=abs(value)
                assert x>0
                for j in range(2,x+1):
                    if x%j:
                        continue
                    while not x%j:
                        x//=j
                    if j>=7:
                        out.setdefault(j,[]).append((kind,w))
                assert x==1
    assert set(out)==set(CUTOFF)
    for arrangements in out.values():
        for (i,w),(j,v) in product(arrangements,repeat=2):
            if i==j and i!='middle':
                continue
            assert sum(w)+sum(v)>4
    return out


def verify(p,sign,kind,w,exp,cutoff,deadline,*,rate=3000,only_light=False,needed=(),cofactor=3,rent=()):
    """exp=0 denotes all exp>=cutoff. Any unsupported leaf fails."""
    grid=p**(exp or cutoff)
    modulus=p**((384 if p in (2,5) else 96) if exp else cutoff)
    least=cofactor*(cofactor*grid+sign)
    t=least if exp else cofactor*sign
    assert gcd(t,p)==1
    a,b,c,d=multiply(w,t)
    L=R=p
    if kind=='left':
        a,b,c,d,L=a-c,b-d,0,0,0
    if kind=='right':
        a,b,c,d,R=a+b,0,c+d,0,0
    n=len(w)
    x=grid*sum(w[::2])
    y=grid*sum(w[1::2])
    u=sum(w[i]*w[j] for i in range(0,n,2) for j in range(i+1,n,2))*grid**2
    v=x*y-u
    count=0
    peak=0

    def walk(a,b,c,d,L,R,x,y,u,v,n,orientation,nums,depth,reserves,owed):
        # The distinguished first class contains the leftmost run.
        # orientation=-1 means the left endpoint is the original left.
        nonlocal count,peak
        count+=1
        if not count%16384 and monotonic()>deadline:
            raise TimeoutError('Incomplete verification, no exclusion')
        if depth>peak:
            peak=depth
        if exp and max(L,R)>grid:
            return
        if a%gcd(modulus,L*c,R*b,L*R*d):
            return
        length=n+bool(L)+bool(R)
        s=cofactor*grid
        if exp:
            s-=int(sign<0)+max(1,(length-1)//2)
        s=min(s,(grid*rate+999)//1000)
        if max(x,y)>s or max(x,y)>=cofactor*grid:
            return
        if owed and 2*s-x-y<owed:
            return
        if reserves:
            # A remaining pair denotes a base and a bit mask of parities.
            # For "either", an occurrence in any parity suffices.
            for q,mask in reserves:
                if mask==0:
                    if q>s-min(x,y):return
                elif (mask&1 and q>s-x) or (mask&2 and q>s-y):return
        if not L and not R:
            if reserves:return
            if x==y and nums>=least:
                raise ArithmeticError('Unresolved terminal')
            return
        H=(2*s*s+s-1)//4
        if max(u,v)>H:
            return
        if (not L and max(x*s-v,y*s-u)>H) or (not R and max(x*s-u,y*s-v)>H):
            return
        # Only positive remaining runs are allowed. The order test for
        # an open substring is also valid for every one-digit extension.
        ll=s-y
        rr=s-(x if n%2==0 else y)
        if L:
            ll=min(ll,(H-v)//x)
            # In limiting rows a still-unseen run can be smaller than
            # one grid unit. Even ll=0 only forces D>grid in that case.
            if exp and ll<=0:
                return
            while L<=grid and L*ll<grid:
                L*=p
        if R:
            rr=min(rr,(H-u)//x if n%2 else (H-v)//y)
            if exp and rr<=0:
                return
            while R<=grid and R*rr<grid:
                R*=p
        if a%gcd(modulus,L*c,R*b,L*R*d):
            return
        if not a%modulus:
            raise ArithmeticError('Insufficient precision',p,sign,kind,w,exp,L,R,x,y,u,v,n)
        # Transpose for the right end. In odd length the first class
        # stays the same, in even length the two classes swap.
        if not L or (R and (gcd(modulus,b*R),R*rr)<(gcd(modulus,c*L),L*ll)):
            b,c=c,b
            L,R=R,L
            if n%2:
                u,v=v,u
            else:
                x,y=y,x
                reserves=swap(reserves)
            orientation=-orientation
            ll=rr
        assert L and L<=grid and grid%L==0
        # In the limiting row a larger bound than the grid means zero
        # contribution modulo the grid. Such a side is never selected.
        walk(a,b,c,d,p*L,R,x,y,u,v,n,orientation,nums,depth+1,reserves,owed)
        if not R and s>x:
            ll=min(ll,(H-y*s+v)//(s-x))
        unit=grid//L
        maximum=ll//unit
        if maximum<=0:
            return
        # With next digit j/L, a*j+c*L*t must vanish modulo
        # gcd(modulus,L*a,R*b,L*R*d). Remove p factors from both
        # sides until the coefficient of j is invertible.
        h=gcd(modulus,L*a,R*b,L*R*d)
        coeff=a
        rhs=-c*L*t
        while h>1 and coeff%p==0:
            if rhs%p:
                return
            coeff//=p
            rhs//=p
            h//=p
        first=(rhs*pow(coeff,-1,h))%h
        for j in range(first or h,maximum+1,h):
            if j%p==0:
                continue
            z=j*unit
            a1=(j*a+L*t*c)%modulus
            b1=(j*b+L*t*d)%modulus
            c1=(L*t*a)%modulus
            d1=(L*t*b)%modulus
            nn=min(nums*j,least)
            more=consume(reserves,z)
            debt=max(0,owed-z) if owed and z%rent[0]==0 else owed
            walk(a1,b1,c1,d1,p if only_light else 1,R,y+z,x,v+x*z,u,n+1,orientation,nn,depth+1,more,debt)
            walk(a1+orientation*c1,b1+orientation*d1,0,0,0,R,
                 y+z,x,v+x*z,u,n+1,orientation,nn,depth+1,more,debt)

    def swap(items):
        if not items:return ()
        return tuple((q,((mask&1)<<1)|(mask>>1)) for q,mask in items)
    def consume(items,z):
        if not items:return ()
        tmp=[]
        for q,mask in swap(items):
            if z%q:tmp.append((q,mask))
            elif mask&2:tmp.append((q,2))
        return tuple(tmp)
    assert not needed or exp and all(grid*j%q for q,_ in needed for j in w)
    assert not rent or exp and all(grid*j%rent[0] for j in w)
    walk(a,b,c,d,L,R,x,y,u,v,n,-1,prod(w),0,needed,prod(rent) if rent else 0)
    return count,peak


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    assert multiply((1,2),3)==(11,3,6,9)
    assert allowed((1,2,1)) and not allowed((1,1,1))
    start=monotonic()
    rows=nodes=0
    deadline=start+int(getenv("BF_BUDGET","300"))
    for sign in (1,-1):
        batches=cases(sign)
        for p,H in CUTOFF.items():
            if getenv("BF_CERT") not in ('all',str(p)):
                continue
            for kind,w in batches[p]:
                total=high=0
                for e in range(H):
                    n,d=verify(p,sign,kind,w,e,H,deadline)
                    rows+=1
                    total+=n
                    high=max(high,d)
                nodes+=total
                print('checked',p,sign,kind,w,'cutoff',H,'nodes',total,
                      'depth',high,'sec',round(monotonic()-start,2),flush=True)
    if getenv("BF_CERT")=='all':
        assert rows==162
    print('Verified rows',rows,'nodes',nodes)
