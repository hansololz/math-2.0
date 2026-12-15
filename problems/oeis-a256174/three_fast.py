"""Cofactor 3, single resonant block. Direct integer bounds for finite q."""
from collections import Counter
from math import gcd, prod
from time import monotonic
from sympy import factorint
from cofactor import mat, sole, finish, Limit


def test(p, e, sign, typ, w, seconds=30, nodes=10**7, prec=128, trace=False, relax=False, limiting=False, light=False, firstonly=True,cofactor=3, reserve=None):
    assert sole(cofactor,p,sign,typ,w) or relax
    q=p**e
    least=cofactor*(cofactor*q+sign)
    t=cofactor*sign if limiting else least
    B=cofactor*q-(sign<0)
    assert q>=3 and t%p
    P=q if limiting else p**prec
    Z=cofactor*q
    primes=[] if limiting or cofactor!=3 else [int(s**f) for s,f in factorint(t).items()]
    # Every maximal prime power must divide a run, via the rank-one test.
    missing=tuple(a for a in primes if all((u*q)%a for u in w))
    K=mat(w,t)
    l=r=p
    if typ!='I':
        K=finish(K,int(typ=='R'))
        l,r=(0,p) if typ=='L' else (p,0)
    A=q*sum(w[::2])
    C=q*sum(w[1::2])
    U=sum(q*q*w[i]*w[j] for i in range(0,len(w),2) for j in range(i+1,len(w),2))
    V=A*C-U
    start=monotonic()
    path=[]
    counts=Counter()
    trail=[]
    if reserve:
        assert not limiting and all(q*u % reserve[0] for u in w)
        assert t%reserve[0]==0
        P2,weight,*prices=reserve
        # If the cheaper class has i units, the other needs this much.
        quota=[max([weight-i]+[c-k*i for k,c in prices])
               for i in range(Z//P2+1)]
    def rec(a,b,c,d,l,r,A,C,U,V,n,missing,depth):
        counts['nodes']+=1
        if depth>counts['depth']:
            counts['depth']=depth
        if (counts['nodes']&8191)==0:
            if monotonic()-start>=seconds or counts['nodes']>nodes:
                raise Limit('timeout or node cap')
        if (max(l,r)>q and not limiting) or a%gcd(P,c*l,b*r,d*l*r):
            counts['mod']+=1
            return
        runs=n+bool(l)+bool(r)
        s=Z if limiting else B-max(1,(runs-1)//2)
        if max(A,C)>=Z or max(A,C)>s or (missing and (max(missing)>s-min(A,C)
                or sum(missing)>2*s-A-C)):
            counts['size']+=1
            return
        if not l and not r:
            if A==C and not a%P and (not limiting or
                    prod(w)*prod(u for _,u,_ in path)>=least):
                counts['front']+=1
                if firstonly:
                    raise Limit('terminal')
            return
        lim=(2*s*s+s-1)//4
        if max(U,V)>lim or (not l and max(A*s-V,C*s-U)>lim) or (
                not r and max(C*s-V,A*s-U)>lim):
            counts['order']+=1
            return
        if reserve:
            # The distinguished seed contains no P2-multiple, so all
            # unseen terms of a single P2-block must be on the same side.
            i,j=(s-A)//P2,(s-C)//P2
            x0,x1=(lim-U)//(C*P2),(lim-V)//(A*P2)
            y0,y1=(lim-V)//(C*P2),(lim-U)//(A*P2)
            x0,x1=min(i,x0),min(j,x1)
            y0,y1=min(i,y0),min(j,y1)
            if not ((l and x1>=quota[x0] and x0>=quota[x1]) or
                    (r and y1>=quota[y0] and y0>=quota[y1])):
                # At least one P2-multiple must already be present if
                # the block does not fit in either individual gap.
                free=max(x0+x1 if l else 0,y0+y1 if r else 0)
                credit=0
                for _,j0,d0 in path:
                    if j0%P2==0:
                        credit+=(j0//P2)*(q//d0)
                if not credit or free+credit<weight:
                    counts['charge']+=1
                    return
        if not a%P or depth>300:
            counts['prec']+=1
            if firstonly:
                raise Limit('precision or depth')
            return
        def allowance(right):
            X,Y,F,G=(C,A,V,U) if right and n%2==0 else (A,C,U,V)
            bound=s-Y
            if l and r:
                bound=min(bound,(lim-(F if right else G))//X)
            elif s>X:
                bound=min(bound,(lim-Y*s+(F if right else G))//(s-X))
            return bound
        # Tighten denominators if even 1/D would cost too much.
        if l:
            bl=allowance(False)
            if bl<=0 and not limiting:
                return
            while l<=q and bl*l<q:
                l*=p
        if r:
            br=allowance(True)
            if br<=0 and not limiting:
                return
            while r<=q and br*r<q:
                r*=p
        if a%gcd(P,c*l,b*r,d*l*r):
            return
        right=not l or (r and gcd(b*r,P)<gcd(c*l,P))
        if r and l:
            # If the leading terms include a, also consider exposing
            # the cheaper side to force a longer residue on the other.
            if gcd(a,P)==gcd(b*r,P)==gcd(c*l,P):
                right=br*r<bl*l
        bound=br if right else bl
        D,R,x,y=(r,l,b,c) if right else (l,r,c,b)
        counts['D']=max(counts['D'],D)
        assert D<=q
        if D<q or limiting:
            rec(a,b,c,d,l if right else l*p,r*p if right else r,A,C,U,V,n,missing,depth+1)
        h=gcd(P,D*t*a,R*y,R*D*t*d)
        g=gcd(a,h)
        if D*t*x%g:
            return
        step=h//g
        first=(-D*t*x//g*pow(a//g,-1,step))%step
        # Add to the side whose current total is Y, with X opposite.
        X,Y,F,G=(C,A,V,U) if right and n%2==0 else (A,C,U,V)
        # bound was computed before choosing a side.
        unit=q//D
        if step==1 and bound//unit>counts['width']:
            counts['width']=bound//unit
        if reserve and trace:
            counts['widest']=max(counts['widest'],bound//unit//step)
            counts[D,step]+=1
        for u in range(first or step,bound//unit+1,step):
            if not u%p:
                continue
            z=unit*u
            miss=tuple(t0 for t0 in missing if z%t0)
            m=(u*a+D*t*x)%P
            j=(u*y+D*t*d)%P
            k=(D*t*a)%P
            h0=(D*t*y)%P
            path.append((int(bool(right)),u,D))
            if right:
                AA,CC,UU,VV=(X,Y+z,F+X*z,G) if n%2 else (Y+z,X,G,F+X*z)
                rec((m+k)%P,0,(j+h0)%P,0,l,0,AA,CC,UU,VV,n+1,miss,depth+1)
                rec(m,k,j,h0,l,p if light else 1,AA,CC,UU,VV,n+1,miss,depth+1)
            else:
                rec((m-k)%P,(j-h0)%P,0,0,0,r,C+z,A,V+A*z,U,n+1,miss,depth+1)
                rec(m,j,k,h0,p if light else 1,r,C+z,A,V+A*z,U,n+1,miss,depth+1)
            path.pop()
    try:
        rec(*K,l,r,A,C,U,V,len(w),missing,0)
    except Limit as ex:
        counts['limit']+=1
        trail=[str(ex),path.copy()]
    if trace:
        print(p,e,sign,w,counts,round(monotonic()-start,2),trail,flush=True)
    return counts,trail
