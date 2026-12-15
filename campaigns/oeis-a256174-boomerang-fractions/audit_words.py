"""Exhaustive p-integral subwords and height prefixes, ordered by total mass."""
from collections import defaultdict,Counter
from math import isqrt
from time import monotonic


def multiply(A,B):
    a,b,c,d=A
    x,y,z,t=B
    return a*x+b*z,a*y+b*t,c*x+d*z,c*y+d*t


def energy(w,anchored):
    # Linear interpolation along a path of axis steps (durations r).
    # Subtract the mean if the vertical translation is unknown.
    value=six=area=0
    sign=1
    for r in w:
        new=value+r*sign
        six+=sign*(new**3-value**3)
        area+=r*(value+new)
        value=new
        sign=-sign
    return six+abs(value)**3 if anchored else six-3*area**2//(4*sum(w))


class Alphabet:
    def __init__(self,p,e,N,s):
        assert e in (1,2)
        q=p**e
        T=N//q
        assert N==T*q and T%p
        self.p=p
        self.e=e
        self.high={}
        self.light={}
        self.wt={}
        self.start=[]
        self.follow={}
        for r in range(1,s+1):
            self.wt[r]=2
            self.follow[r]=0
            if not r%q:
                self.high[r]=(r//q,T,T,0)
                continue
            self.start.append(r)
            # Light matrices are stored after multiplication by p.
            if e==1 or r%p==0:
                self.light[r]=(r//(q//p),p*T,p*T,0)
            else:
                self.wt[r]=self.wt[-r]=1
                self.follow[r]=-r
                self.follow[-r]=0
                self.light[r]=(r,p*p*T,0,p*p*r)
                self.light[-r]=(r*r,0,p*p*r*T,-p*p*T*T)
                assert multiply(self.light[-r],self.light[r])==(r**3,q*T*r*r,q*T*r*r,0)
        self.mass={t:abs(t)*w for t,w in self.wt.items()}

    def actual(self,z):
        if self.e==1:
            return z
        return tuple(abs(t) for i,t in enumerate(z) if not i or t>0)

    def missing(self,z):
        return int(z[0]<0)+int(bool(self.follow[z[-1]]))


def tables(A,s,n,kmin,kmax,level,extra,rmin,stop,cap=1600000,*,mass_limit=None):
    # Activate candidates by increasing doubled mass, strictly greater
    # than that of each immediate constituent. Pair every compatible
    # atom and integral word, and every plateau and resonant separator.
    p,e=A.p,A.e
    maxmass=4*s-(2 if e==1 else 1)*n
    if mass_limit is not None:
        maxmass=min(maxmass,2*mass_limit)
    maxcost=2*(2*s-kmin)
    agenda=[[] for _ in range(maxmass+1)]
    atoms=defaultdict(list)
    ints=defaultdict(list)
    pending=defaultdict(list)
    gaps=defaultdict(list)
    stats=Counter()
    def offer(z,mass,cost,mat,kind):
        if mass>maxmass or cost>maxcost:
            return
        if kind==2 and (cost+2*rmin>maxcost or mass+2*rmin+1>maxmass):
            return
        stats['trial']+=1
        if stats['trial']%8192==0 and monotonic()>stop:
            raise TimeoutError('unfinished integral table')
        w=A.actual(z)
        outside=max(0,n-A.missing(z)+e-1)//e
        if len(w)+outside>kmax or sum(w)+outside>2*s:
            return
        if max(sum(w[::2]),sum(w[1::2]))+max(0,(outside-1)//2)>s:
            return
        if energy(w,False)>level or not extra(w):
            return
        stats['saved']+=1
        if stats['saved']>cap:
            raise OverflowError('integral word capacity')
        agenda[mass].append((z,cost,mat,kind))

    for t,M in A.high.items():
        offer((t,),2*t,2*t-2,M,1)
    for t,M in A.light.items():
        offer((t,),A.mass[t],A.mass[t]-A.wt[t],M,2)

    def concat(x,y):
        w,m,c,H=x
        v,l,h,K=y
        if c+h<=maxcost:
            offer(w+v,m+l,c+h,multiply(K,H),0)

    def wrap(x,y):
        w,m,c,H=x
        v,l,h,K=y
        total=m+l
        loss=c+h
        if loss>maxcost or total>=maxmass:
            return
        F=multiply(K,H)
        assert F[0]%p==0 and F[2]%p
        forced=A.follow[v[-1]]
        room=maxmass-total
        if e==1 and (loss+2*rmin>maxcost or room<=2*rmin):
            # Only an immediate closure could fit. Test the required
            # residue of the final digit from the (1,1) entry.
            a=F[0]//p
            if a%p==0:
                return
            first=(-A.light[1][1]//p*F[2]*pow(a,-1,p))%p
            assert first
            choices=range(first,min(s,room//2)+1,p)
        else:
            choices=(forced,) if forced else A.start
        for t in choices:
            delta=A.mass[t]
            if delta>room:
                if e==1:
                    break
                continue
            newcost=loss+delta-A.wt[t]
            if newcost>maxcost:
                continue
            L=A.light[t]
            a=L[0]*F[0]+L[1]*F[2]
            if a%(p*p):
                if newcost+2*rmin>maxcost or total+delta+2*rmin>=maxmass:
                    continue
                scale,kind=p,2
            else:
                scale,kind=p*p,1
            C=multiply(L,F)
            assert all(b%scale==0 for b in C)
            offer(w+v+(t,),total+delta,newcost,tuple(b//scale for b in C),kind)

    def register(row,left,right,fun,storeleft):
        z,mass,cost,M=row
        key=A.follow[z[-1]] if storeleft else min(0,z[0])
        if monotonic()>stop:
            raise TimeoutError('pair search')
        for a in (right if storeleft else left)[key]:
            if mass+a[1]>maxmass:
                break
            if storeleft:
                fun(row,a)
            else:
                fun(a,row)
        (left if storeleft else right)[key].append(row)

    for mass,lst in enumerate(agenda):
        for z,cost,M,kind in lst:
            row=(z,mass,cost,M)
            if kind==2:
                register(row,pending,gaps,wrap,True)
                continue
            stats['integral']+=1
            # Insert as a left atom before inserting as a right word so
            # that pairing an atom with itself is covered exactly once.
            if kind==1:
                register(row,atoms,ints,concat,True)
            register(row,atoms,ints,concat,False)
            if M[0]%p==0:
                register(row,pending,gaps,wrap,False)
        lst.clear()
    return [row for lst in ints.values() for row in lst],stats


def controls():
    from itertools import product
    compared=0
    for B,p,e,s,kmax in ((6,3,1,8,5),(14,7,1,9,5),(4,2,2,8,5),
                          (20,2,2,9,5),(9,3,2,11,4),(10,5,1,8,5)):
        N=B*(B+1)
        A=Alphabet(p,e,N,s)
        tab,_=tables(A,s,0,0,kmax,2*s**3,lambda w:True,1,monotonic()+10)
        expected={}
        for k in range(1,kmax+1):
            for w in product(range(1,s+1),repeat=k):
                if max(sum(w[::2]),sum(w[1::2]))>s:
                    continue
                z=tuple(t for r in w for t in ((r,-r) if e==2 and r%p else (r,)))
                for i in range(1+(z[0] in A.follow and bool(A.follow[z[0]]))):
                    for j in range(1+(z[-1]<0)):
                        v=z[i:len(z)-j]
                        if not v:
                            continue
                        x,y,u,t=1,0,0,1
                        den=1
                        for r in v:
                            if r in A.light:
                                a,b,c,d=A.light[r]
                                den*=p
                            else:
                                a,b,c,d=A.high[r]
                            x,y,u,t=a*x+b*u,a*y+b*t,c*x+d*u,c*y+d*t
                        compared+=1
                        if all(h%den==0 for h in (x,y,u,t)):
                            expected[v]=tuple(h//den for h in (x,y,u,t))
        assert len(tab)==len(expected) and expected=={z:M for z,m,c,M in tab},(B,s)
    print('Independent subword comparisons',compared,flush=True)


def exclude(A,tab,B,s,exps,kmin,kmax,level,extra,rmin,stop):
    p=A.p
    n=abs(exps[p])
    assert n
    sign=1 if exps[p]>0 else -1
    matches=defaultdict(list)
    cheapest={}
    for z,mass,cost,M in tab:
        a,b,c,d=M
        key=(-b*pow(a,-1,p))%p if a%p else p
        matches[key,min(z[0],0)].append((z,mass,M))
        assert cost>0
        length=mass-cost
        cheapest[length]=min(cheapest.get(length,cost),cost)
    for data in matches.values():
        data.sort(key=lambda row:row[1])
    allowed=2*(2*s-kmin)
    cover=[0]*(allowed+1)
    for j in range(1,allowed+1):
        cover[j]=max([cover[j-1]]+[l+cover[j-c] for l,c in cheapest.items() if c<=j])
    def necessary(g,k,amount,length):
        remaining=2*(2*s-k)-(amount-length)
        if remaining<0 or k>kmax:
            return 2*kmax+1
        zero=2+remaining//(2*rmin)
        # Remaining length <= cover + 2*(2*peak-g-n+zero).
        return max(n,(2*k-length-cover[remaining]+2*(g+n-zero)+3)//4)
    target=necessary(0,kmin,0,0)
    stats=Counter(target=target)
    empty=[((),0,(1,0,0,1))]

    def good(z,rest):
        if not z:
            return True
        w=A.actual(z)
        more=(max(0,rest-A.missing(z))+A.e-1)//A.e
        if len(w)+more>kmax or sum(w)+more>2*s:
            return False
        if max(sum(w[::2]),sum(w[1::2]))+more//2>s or 2*w[0]>s:
            return False
        return energy(w,True)<=level and extra(w)

    def steps(x,y,z,g,mass,goal):
        stats['nodes']+=1
        stats['max']=max(stats['max'],g)
        if monotonic()>stop:
            raise TimeoutError('unfinished height search')
        if g==goal:
            if (B,s)!=(175,120):
                return z
            a,b=1,-1
            w=A.actual(z)
            for r in w:
                a,b=r*a+30800*b,30800*a
            need=23+len(w)
            while a%7==0 and b%7==0:
                a//=7
                b//=7
                need-=1
            k=max(kmin,len(w)+abs(need))
            goal=necessary(g,k,mass,sum(map(A.wt.__getitem__,z)))
            if goal<=g:
                return z
            if not good(z,goal-g):
                return None
            stats['extended']+=1
        key=x*pow(y,-1,p)%p if y%p else p
        forced=A.follow[z[-1]] if z else 0
        for group in ([empty] if key==0 else [])+[matches[key,forced]]:
            for v,cost,(a,b,c,d) in group:
                if mass+cost+goal-g>4*s:
                    break
                w=z+v
                if v and not good(w,goal-g):
                    continue
                u,vv=a*x+b*y,c*x+d*y
                assert not u%p and vv%p
                required=A.follow[w[-1]] if w else 0
                for t in ((required,) if required else A.start):
                    i,j,k,l=A.light[t]
                    X,Y=i*u+j*vv,k*u+l*vv
                    assert not X%p and not Y%p
                    gain=int(X%(p*p)==0)
                    if not gain and mass+cost+A.mass[t]+2*rmin>4*s:
                        continue
                    scale=p**(gain+1)
                    assert not Y%scale and (X%(scale*p) or Y%(scale*p))
                    if not good(w+(t,),goal-g-gain):
                        continue
                    out=steps(X//scale,Y//scale,w+(t,),g+gain,mass+cost+A.mass[t],goal)
                    if out is not None:
                        return out
        return None
    ans=steps(1,sign,(),0,0,target)
    return ans,stats


def height_controls():
    # Direct prefix search, without using the grammar or the peak bound.
    # Compare completed edges as well as allowable intermediate cuts.
    from itertools import product
    tested=positive=0
    for B,p,e,s,k in ((5,2,1,6,6),(6,3,1,8,5),(10,5,1,7,5),
                       (20,2,2,9,5),(4,2,2,8,5),(35,3,2,12,4)):
        N=B*(B+1)
        A=Alphabet(p,e,N,s)
        def direct(w,sign,half):
            u,v=1,sign
            depth=0
            for r in (w[:-1] if half else w):
                u,v=r*u+N*v,N*u
                depth-=e
            if half:
                r=w[-1]
                u,v=r*u+N*v,p*p*r*v
                depth-=1
            while not u%p and not v%p:
                depth+=1
                u//=p
                v//=p
            return depth
        for sign in (1,-1):
            top=0
            for j in range(1,k+1):
                for w in product(range(1,s+1),repeat=j):
                    if 2*w[0]>s or max(sum(w[::2]),sum(w[1::2]))>s:
                        continue
                    if energy(w,True)>2*s**3:
                        continue
                    top=max(top,direct(w,sign,False))
                    if e==2 and w[-1]%p:
                        top=max(top,direct(w,sign,True))
            for n in range(1,e*k+1):
                opts=(2*s**3,lambda w:True,1,monotonic()+10)
                tab,_=tables(A,s,n,0,k,*opts)
                z,stats=exclude(A,tab,B,s,{p:sign*n},0,k,*opts)
                tested+=1
                assert (z is not None)==(top>=n),(B,p,s,k,sign,n,top,z)
                if z:
                    positive+=1
                    assert direct(A.actual(z),sign,A.follow[z[-1]])==n
    assert positive
    print('Direct prefix height checks',tested,'positive',positive,flush=True)
