"""Exact alternating-subsequence tests for proposed spectral multipliers."""
from fractions import Fraction as F
from math import ceil, floor, isqrt


def initial(b,s,u,v):
    N=b*(b+1)
    L=F(u,v)
    A=N**4*(L+1/L-2)-N**2*s**2
    B=N**3*(L-1/L)-2*s*N**2
    if not (A>=0 and B>=0):
        return
    g=1-F(s*s,N*N)
    for d in range(ceil((B-s*A/(2*N*N*g))/2)*2,floor(B)+1,2):
        lo=max(0,ceil(4*g*A-4*s*d+s**4))
        hi=floor(4*A-4*s*d+s**4)
        if hi<0:
            continue
        for delta in range(isqrt(lo-1)+1 if lo else 0,min(isqrt(hi),(s-1)//2)+1):
            if (delta-s)%2:
                continue
            h=s*d+(delta**2-s**4)//4
            assert g*A<=h<=A and h>=0
            U=(A-h)*N*N
            W=(B-d)*N*N
            yield d,delta,h,U,W


def bound6(b,s,d,delta,h,U,W):
    N=b*(b+1)
    g=1-F(s*s,N*N)
    E=F(h,s*s)
    Q=F(d,s)-2*E
    if h==0 or Q<0:
        return
    min6=max(ceil(g*U),ceil(U/(1+E/(3*g*N**2))))
    max6=min(floor(U),floor(s*s*E**2/2))
    for D6 in range(min6,max6+1):
        Z=F(D6,s*s)
        Mlo=(U-D6)*N**2*g/s**2
        Mhi=min((U-D6)*N**2/s**2,E*Z/3)
        if Mlo>Mhi:
            continue
        low5=max(ceil(W-s*(2*Mhi+Q*Z)/(g*N**2)),ceil(2*s*Z))
        high5=min(floor(W),floor(s*(2*Z+Q*E)))
        for D5 in range(2*((low5+1)//2),high5+1,2):
            yield D5,D6,Mlo,Mhi


def signed(b,s,d,delta,h,U,W,D5,D6):
    N=b*(b+1)
    # d2>=0 by exchange. j=d3+N*d2.
    eps=U/N+W-D5
    J=(h+(D5+eps)/N)/N
    for j in range(ceil(-J),floor(J)+1):
        d3=j-N*delta
        if abs(d3)>d or (d-d3)%(4 if s%2 else 2):
            continue
        rhs=4*D6+2*s*s*h-4*s*D5-d*d+d3*d3
        if not delta:
            if rhs:
                continue
            d4s=range(max(-h,ceil(-N*j-(D5+eps)/N)),min(h,floor(-N*j+(D5+eps)/N))+1)
        elif rhs%(2*delta):
            continue
        else:
            d4s=[rhs//(2*delta)]
        for d4 in d4s:
            if abs(d4)>h or (d4-h)%2:
                continue
            G=-N*(d4+N*j)
            if abs(G)<=D5+eps:
                yield j,d3,d4,G,eps

def root_hi(x):
    assert x>=0
    scale=10**7
    return F(isqrt((x.numerator*scale**2)//x.denominator)+1,scale)


def spectral(E,Z,ml,mh):
    """Contain any largest mode in [L,R], all others in [0,m]."""
    P2=E**2-2*Z
    if P2<=0 or E<=0:
        return
    lo=E**3-3*E*Z+3*ml
    hi=E**3-3*E*Z+3*mh
    if hi*E<P2*P2 or lo*lo>P2**3 and lo>0:
        return
    L=max(P2/E,lo/P2,F(0))
    R=min(root_hi(P2),E)
    if L>R:
        return
    if 2*L>E:
        # z is the second elementary function of all smaller modes.
        # z>=0, l*z<=M<=(2*l+E)*z/3, z=Z-l*(E-l).
        low=L
        high=R
        def notsmall(x):
            z=Z-x*(E-x)
            return z>=0 and (2*x+E)*z>=3*ml
        if not notsmall(high):
            return
        for _ in range(24):
            mid=(low+high)/2
            if notsmall(mid):
                high=mid
            else:
                low=mid
        L=low
        if L*(Z-L*(E-L))>mh:
            return
        low=L
        high=R
        for _ in range(24):
            mid=(low+high)/2
            if mid*(Z-mid*(E-mid))<=mh:
                low=mid
            else:
                high=mid
        R=high
    if L*L>P2:
        return
    m=min(R,E-L,root_hi(P2-L*L))
    return L,R,m


def variance_ok(s,d,delta,d3):
    # Centered monotone quantile, using both choices of letter.
    for j in [d3,-d3]:
        variance=F(s**4-delta**2,4*s**2)-F(d+j,2*s)
        if 4*variance*s*s*(s*s-1)<3*(d-j)**2:
            return False
    return True


def rank_test(s,d,delta,E,Z,D5,d3,d4,G,eps,L,R,m,A,Klo,Khi):
    x=F(d+d3,2*s)-E
    y=F(d-d3,2*s)-E
    if x<0 or y<0:
        return False
    C=abs(d4-delta*E)/(2*s)
    al=max(F(0),E*x+Z-(D5+G+eps)/(2*s))
    bl=max(F(0),E*y+Z-(D5-G+eps)/(2*s))
    if al>R*x or bl>R*y or A<al+bl or C**2>min((A-bl)*y,(A-al)*x):
        return False
    if L<=m:
        return True
    # First-moment tail r<= (R*A-K)/(R-m). Bound each leading
    # component separately and use Cauchy for their cross term.
    cap=(R*A-Klo)/(R-m)
    if cap<0 or (L+m)*A-L*m*(x+y)>Khi:
        return False
    # Tighten a bound assuming at least a specified amount of the
    # combined tail sum is spent on the other component.
    def feasible(r1,r2):
        xx=max(0,(al-r1)/R,(al-m*x)/(R-m))
        yy=max(0,(bl-r2)/R,(bl-m*y)/(R-m))
        if xx>x or yy>y:
            return False
        t=min(r1*(y-yy), r2*(x-xx), m*(x-xx)*(y-yy))
        h=L*xx*yy
        return h<=C*C+t or (h-C*C-t)**2<=4*C*C*t
    rmax=min(cap,m*x,m*(R*x-al)/(R-m))
    tmax=min(cap,m*y,m*(R*y-bl)/(R-m))
    if not feasible(rmax,tmax):
        return False
    # Disjointness of tail charges. Cover [0,rmax] by closed intervals.
    for i in range(64):
        if feasible(rmax*(i+1)/64,min(tmax,cap-rmax*i/64)):
            return True
    return False


def refined(b,s,r,stats):
    N=b*(b+1)
    g=1-F(s*s,N*N)
    d,delta,h,U,W=r
    if not h:
        # Circular rank zero requires at most two runs after circular merging,
        # hence at most three linear runs. Excluded by the balanced cases.
        return
    E=F(h,s*s)
    Q=F(d,s)-2*E
    if 2*g*U>E*h or Q<0:
        return
    stats['initial']+=1
    if U<E*h-F(h*s*s,16):
        return
    # |d3+N*d2| <= D4/N + D5/N^2 + ... = trace and off-diagonal tails.
    lim=F(h,N)+U/N**3+W/N**2
    if not variance_ok_bound(s,d,delta,N,lim):
        return
    stats['variance']+=1
    modes={}
    for D5,D6,ml,mh in bound6(b,s,*r):
        Z=F(D6,s*s)
        if D6 not in modes:
            modes[D6]=spectral(E,Z,ml,mh)
        spec=modes[D6]
        if spec is None:
            continue
        L,R,m=spec
        A=E*Q+2*Z-F(D5,s)
        if not 0<=A<=Q*R:
            continue
        Klo=max(g*(W-D5)*N**2/s-2*mh-Z*Q+E*A,A*A/Q if Q else 0)
        Khi=min((W-D5)*N**2/s-2*ml-Z*Q+E*A,R*A)
        if Klo>Khi:
            continue
        stats['unsigned']+=1
        for j,d3,d4,G,eps in signed(b,s,*r,D5,D6):
            stats['signed']+=1
            if variance_ok(s,d,delta,d3) and rank_test(s,d,delta,E,Z,D5,d3,d4,G,eps,L,R,m,A,Klo,Khi):
                stats['rank']+=1
                yield d,delta,h,D5,D6,j


def variance_ok_bound(s,d,delta,N,lim):
    for z in [-N*delta,N*delta]:
        vmax=F(s**4-delta**2,4*s*s)-(d+z-lim)/(2*s)
        if 4*vmax*s*s*(s*s-1)<3*max(0,d-z-lim)**2:
            return False
    return True

def modes_exclude(s,h,U,b,k,budget=20000,scale=2**16):
    """Discard closed boxes by two truncated Fourier inequalities."""
    N=b*(b+1)
    V=F(h,s**4)
    T=V**2-2*(1-F(s*s,N*N))*U/s**6
    if T<0 or 12*V>1:
        return True,0
    pi=F(22,7)
    # Clear all denominators, preserving closed boxes.
    from math import lcm
    c=lcm(*range(1,k+1))**2
    weights=[0]+[c//(i*i) for i in range(1,k+1)]
    cap1=floor(2*pi**2*(F(1,12)-V)*c*scale**2)
    cap2=floor(8*pi**4*T*c**2*scale**4)
    terms=[(i,j,t,weights[i]*weights[j]*(1 if i==j else 2))
           for i in range(1,k+1) for j in range(i,k+1)
           for t in (j-i,i+j) if t<=k]
    count=0
    def walk(l,h):
        nonlocal count
        count+=1
        if count>budget:
            return False
        if sum(w*a*a for w,a in zip(weights,l))>cap1:
            return True
        total=0
        for i,j,t,w in terms:
            dist=max(0,l[t]*scale-h[i]*h[j],l[i]*l[j]-h[t]*scale)
            total+=w*dist*dist
            if total>cap2:
                return True
        i=max(range(1,k+1),key=lambda i:(h[i]-l[i])*(c//i))
        if h[i]-l[i]<=1:
            return False
        mid=(h[i]+l[i])//2
        a=h[:]
        a[i]=mid
        if not walk(l,a):
            return False
        a=l[:]
        a[i]=mid
        return walk(a,h)
    result=walk([scale]+[0]*k,[scale]*(k+1))
    return result,count
