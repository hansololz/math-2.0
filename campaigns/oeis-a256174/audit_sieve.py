"""Independent exact enumeration of rational multipliers for A256174.

See finite.md. No campaign caches or pilot modules needed.
"""
from collections import Counter
from fractions import Fraction as F
from math import prod, lcm, isqrt, ceil, floor
from time import monotonic
from sympy import Matrix


def factors(x):
    res={}
    p=2
    while p*p<=x:
        while x%p==0:
            res[p]=res.get(p,0)+1
            x//=p
        p+=1
    if x!=1:
        res[x]=1
    return res


def scalar(a,b):
    return sum(x*y for x,y in zip(a,b))


def vectors(rows,limit):
    # The only trusted property of the reduction is this integral equality
    # with determinant +-1. Recover coefficients from the first n columns.
    n=len(rows)
    m=Matrix(rows)
    reduced,change=m.lll_transform()
    t=[list(map(int,w)) for w in change.tolist()]
    assert abs(Matrix(t).det())==1 and Matrix(t)*m==reduced
    A=[list(map(int,w)) for w in reduced.tolist()]
    # Gram-Schmidt by rational orthogonal projection. Turn each square
    # into an integer square times a rational weight.
    orth=[]
    squares=[]
    for i,v in enumerate(A):
        x=v[:]
        for u in orth:
            c=F(scalar(u,v),scalar(u,u))
            x=[a-c*b for a,b in zip(x,u)]
        orth.append(x)
        weight=scalar(x,x)
        assert weight>0
        forms=[F(scalar(x,a),weight) for a in A]
        den=lcm(*(f.denominator for f in forms))
        coeff=[int(den*f) for f in forms]
        assert coeff[i]==den and not any(coeff[:i])
        squares.append((F(weight,den**2),coeff))
    k=lcm(*(w.denominator for w,c in squares))
    terms=[(int(k*w),c) for w,c in squares]
    # Verify the quadratic form independently before enumeration.
    for i in range(n):
        for j in range(n):
            assert k*scalar(A[i],A[j])==sum(w*c[i]*c[j] for w,c in terms)
    def enum(i,tail,room):
        if i<0:
            yield tuple(scalar(col,tail) for col in zip(*t))
            return
        w,c=terms[i]
        h=scalar(c[i+1:],tail)
        d=c[i]
        bound=isqrt(room//w)
        for z in range(-((bound+h)//d),(bound-h)//d+1):
            yield from enum(i-1,[z]+tail,room-w*(d*z+h)**2)
    yield from enum(n-1,[],limit*k)


S=10**22


def log_int(p):
    # A rational lower approximation with error <1 after scaling.
    def pair(a,b):
        t=F(a-b,a+b)
        assert 0<=t<=F(1,3)
        x=2*sum(t**j/j for j in range(1,71,2))
        return x,x+3*t**71
    m=p.bit_length()-1
    a,b=pair(2,1)
    x,y=pair(p,2**m)
    z=floor(S*(x+m*a))
    assert S*(y+m*b)<z+1
    return z


def enclosure(B,N,fs,k):
    # |48 N^2 (N log lambda - s) + (B-1)^2 s| <= (B-1)^3.
    m=B-1
    H=48*N**2
    widths=[(k-1)*e for e in fs.values()]+[m]
    E=H*N*sum(widths[:-1])
    R=S*m**3+E
    logs=[H*N*log_int(p) for p in fs]+[(m*m-H)*S]
    basis=[[int(i==j)*(R//a) for j,a in enumerate(widths)]+[v] for i,v in enumerate(logs)]
    for w in vectors(basis,R*R*(len(widths)+1)):
        s=w[-1]
        if not 0<s<=m or any(abs(x)>a for x,a in zip(w,widths)):
            continue
        # Exact interval refinement before constructing the multipliers.
        z=scalar(logs,w)-m*m*S*s
        if -2*S*s**3-E<=z<=E:
            yield s,dict(zip(fs,w[:-1]))


def moment(N,s,r):
    # L is an eigenvalue of the shear product. Use only weak inequalities
    # here, and reserve directional and higher-order tests for later stages.
    if r<=1:
        return
    a=N**4*(r+1/r-2)-s*s*N**2
    b=N**3*(r-1/r)-2*s*N**2
    g=1-F(s*s,N*N)
    if a<0 or b<0:
        return
    for d in range(max(0,ceil(b*g)),min(s**3//3,floor(b))+1):
        if d%2:
            continue
        left=ceil(s**4+4*(g*a-s*d))
        right=floor(s**4+4*(a-s*d))
        if right<0:
            continue
        for t in range(0 if left<=0 else isqrt(left-1)+1,min(s*s,isqrt(right))+1):
            if (t-s)%2:
                continue
            h=(t*t+4*s*d-s**4)//4
            assert g*a<=h<=a
            if h<=0:
                continue
            U=(a-h)*N*N
            if 2*g*U*s*s>h*h or 16*s*s*U<16*h*h-h*s**4:
                continue
            # d3 is close to -Nt. Take an outer interval and apply
            # Cauchy-Schwarz to the opposite-letter counts both ways.
            margin=a/N+b-d
            lo=max(-d,ceil(-N*t-margin))
            hi=min(d,floor(-N*t+margin))
            if lo>hi:
                continue
            def possible(x,y):
                v=s**4-t*t-2*s*(d+x)
                return v*(s*s-1)>=3*(d-y)**2
            if possible(lo,hi) and possible(-hi,-lo):
                yield d,t,h,U,(b-d)*N*N


def coarse(lo,hi,stop,trace=False):
    stats=Counter()
    for B in range(lo,hi+1):
        if monotonic()>stop:
            raise TimeoutError('unfinished lattice run')
        N=B*(B+1)
        fs=factors(N)
        largest=max(p**e for p,e in fs.items())
        if largest>=B:
            continue
        fee=sum((p**e-1)*(1+int(2*p*p>3*B+1)) for p,e in fs.items())
        k=(2*B+2-fee)//2
        if k<4:
            continue
        for s,es in enclosure(B,N,fs,k):
            stats['window']+=1
            mn=max(4,1+max(ceil(F(abs(es[p]),e)) for p,e in fs.items()))
            mx=min(2*B+2-2*s,2*s-fee)
            if s<largest or mn>mx:
                continue
            u=prod(p**e for p,e in es.items() if e>0)
            v=prod(p**(-e) for p,e in es.items() if e<0)
            r=F(u,v)
            stats['tested']+=1
            rows=list(moment(N,s,r))
            if rows:
                stats['pending']+=1
                yield B,s,u,v,es,mn,mx,rows
        if trace and B%10==0:
            print('through',B,stats,flush=True)
    if trace:
        print('coarse totals',stats,flush=True)


def special(B,s,U,V,rows):
    """Exact exceptional check adapting Left to Solve notes 2517109..2517132."""
    assert (B,s,U,V)==(104,83,7032571875,6979321856)
    N=B*(B+1)
    g=1-F(s*s,N*N)
    assert len(rows)==1
    d,t,h,u,w=rows[0]
    assert (d,t,h)==(170752,7,2307848)
    E=F(h,s*s)
    Q=F(d,s)-2*E
    assert Q>0
    # Track outward global bounds for each discrete pair (D5,D6).
    bounds={}
    for b in range(ceil(g*u),floor(u)+1):
        Z=F(b,s*s)
        m3=(u-b)*N*N/s**2
        if g*m3>E*Z/3:
            continue
        P=E*E-2*Z
        assert F(290)<P/E and P<314**2
        # Enclose largest mode by monotonic intervals.
        low=P/E
        high=F(314)
        def z(x):
            return Z-x*(E-x)
        assert 2*low>E
        # M <= z(l) * (l+(E-l)/3), M >= l*z(l)
        if (2*high+E)*z(high)<3*g*m3 or low*z(low)>m3:
            continue
        a1,a2=low,high
        for _ in range(32):
            x=(a1+a2)/2
            if (2*x+E)*z(x)<3*g*m3:
                a1=x
            else:
                a2=x
        if a1*z(a1)>m3 or a1*a1>P:
            continue
        low=a1
        for _ in range(32):
            x=(low+high)/2
            if x*z(x)>m3:
                high=x
            else:
                low=x
        L,R=a1,high
        m=F(isqrt(floor(10**12*(P-L*L)))+1,10**6)
        assert L>m
        for a in range(ceil(w-s*(2*m3+Q*Z)/(g*N*N)),floor(w)+1):
            if a%2:
                continue
            A=E*Q+2*Z-F(a,s)
            if not 0<=A<=R*Q:
                continue
            d7=(w-a)*N*N/s
            K0=g*d7-2*m3-Z*Q+E*A
            K1=d7-2*g*m3-Z*Q+E*A
            if K0>R*A or K1<(L+m)*A-L*m*Q:
                continue
            bounds[a,b]=R,m,(R*A-K0)/(R-m)
    checked=0
    for (a,b),(R,m,tail) in bounds.items():
        err=u/N+w-a
        lim=floor(h/F(N)+(a+err)/N**2)
        for j in range(-lim,lim+1):
            d3=j-N*t
            if (d-d3)%4 or abs(d3)>d:
                continue
            d4=F(4*b+2*s*s*h-4*s*a-d*d+d3*d3,2*t)
            if d4.denominator>1 or (h-d4)%2:
                continue
            G=-N*(d4+N*j)
            if abs(G)>a+err:
                continue
            checked+=1
            x=F(d+d3,2*s)-E
            y=Q-x
            alpha=E*x+F(b,s*s)-(a+G+err)/(2*s)
            beta=E*y+F(b,s*s)-(a-G+err)/(2*s)
            if alpha>R*x or beta>R*y:
                continue
            c2=((d4-t*E)/(2*s))**2
            # Split the actual tail sum for the x direction. Over each
            # interval lower-bound the leading term and upper-bound the rest.
            end=min(tail,m*(R*x-alpha)/(R-m))
            for i in range(128):
                left=end*i/128
                right=end*(i+1)/128
                X=(alpha-right)/R
                Y=(beta-tail+left)/R
                assert 0<X<=x and 0<Y<=y
                leading=(alpha-right)*Y
                rest=(x-X)*(tail-left)
                assert leading>c2+rest and (leading-c2-rest)**2>4*c2*rest
    print('104 checked pairs and signed cases',list(bounds),checked,flush=True)
