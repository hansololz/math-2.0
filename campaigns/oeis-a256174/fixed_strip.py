"""Dyadic check of intermediate subtotals for fixed B-s. Integer arithmetic only."""
from verify_top import curve, controls
from os import environ


def bounds(a,b,h):
    """All k with a <= h*k <= b, h nonzero."""
    if h < 0:
        return bounds(-b,-a,-h)
    return -((-a)//h), b//h


def sweep(A,B,D,C,low,end):
    # Consecutive approximants give a unimodular basis. Each iteration
    # checks the determinant and hence the coverage without using any
    # estimate on continued fractions.
    assert A and C>0 and abs(A)<D and end>low
    r,u,q,p=0,1,1,0
    v,e=D,-A
    if e<0:
        u,v=-u,-v
    for j in range(low,end):
        Z=1<<j
        H=(C*D)//Z
        if (v<0) != (e<0):
            r,u,v=-r,-u,-v
        while abs(e)*Z>D:
            k=v//e
            r,u,q,p = q,p,r-k*q,u-k*p
            v,e=e,v-k*e
        if q<0:
            q,p,e=-q,-p,-e
        det=q*v-r*e
        assert v==D*u-A*r and e==D*p-A*q
        assert abs(det)==D and 0<q<=Z and abs(e)*Z<=D
        # s=m*q+n*r, E=m*p+n*u, m*e+n*v in [B-H,B+H].
        # n*det=q*(m*e+n*v)-s*e
        x,y=Z*e,(2*Z-1)*e
        start,stop=bounds(q*(B-H)-max(x,y),q*(B+H)-min(x,y),det)
        for n in range(start,stop+1):
            l,h=bounds(Z-n*r,2*Z-1-n*r,q)
            if e:
                i,k=bounds(B-H-n*v,B+H-n*v,e)
                l,h=max(l,i),min(h,k)
            elif abs(n*v-B)>H:
                continue
            for m in range(l,h+1):
                yield m*q+n*r,m*p+n*u


def subs(poly,A,B,D,C):
    # D^4 poly(T, (A + B*T + C*D*T²)/D), as a list.
    powers=[[1]]
    for j in range(4):
        a=powers[-1]
        b=[0]*(len(a)+2)
        for i,v in enumerate(a):
            b[i]+=v*A
            b[i+1]+=v*B
            b[i+2]+=v*C*D
        powers.append(b)
    val=[0]*15
    for (i,j),coef in poly.items():
        h=coef*D**(4-j)
        for k,v in enumerate(powers[j]):
            val[i+k]+=h*v
    return val


def line(n,c,L,cap):
    f,M=curve(n,c,L)
    # F(0,z) and its two derivatives at (0,a/D).
    D=1<<(2*cap.bit_length()+8)
    def above(a):
        x=4*a*a-4*n*a*D+(3+2*L)*D**2
        return x>=0 and x*x>=(8*D**2+16*a*a)*D**2
    l,h=-D//3,D//3
    assert above(l) and not above(h)
    # Bisect the leading equation. Only the later sign tests are needed.
    while l+1<h:
        a=(l+h)//2
        if above(a):
            l=a
        else:
            h=a
    A=l
    fz=sum(j*v*A**(j-1)*D**(4-j) for (i,j),v in f.items() if i==0 and j)
    ft=sum(v*A**j*D**(4-j) for (i,j),v in f.items() if i==1)
    B=(-ft)//fz
    base=60000000
    def ok(C):
        q=subs(f,A,B,D,C)
        eps=abs(q[0])*cap**2+abs(q[1])*cap
        # Divide by T². Each term of order >=3 has T <= 1/base.
        eps+=sum((abs(v)+base**j-1)//base**j for j,v in enumerate(q[3:],1))
        if (q[2] if C<0 else -q[2])<=eps:
            return False
        a=subs(M,A,B,D,C)
        return a[0]>sum((abs(v)+base**j-1)//base**j for j,v in enumerate(a[1:],1))
    C=1
    while not (ok(-C) and ok(C)):
        C*=2
        assert C<=10**6,(n,c,L,A,B,D)
    assert 3*(abs(A)*base**2+abs(B)*base+C*D)<D*base**2
    return A,B,D,C


def direct():
    for A in (-341,-73,3,91,207):
        for B in (-2275,0,5643):
            for C in (1,7,18):
                D=1024
                naive=[(s,E) for s in range(1,128) for E in range(-75,76)
                       if abs(D*E-A*s-B)*(1<<(s.bit_length()-1))<=C*D]
                assert sorted(sweep(A,B,D,C,0,7))==naive


def check(t,L,cap):
    if cap<=60000000:
        return 0,0,0
    n,c=2*t+1,t*(t+1)
    A,B,D,C=line(n,c,L,cap)
    count=more=0
    for s,E in sweep(A,B,D,C,25,cap.bit_length()):
        if s<=60000000 or s>cap or abs(4*E)>=s:
            continue
        count+=1
        if E*(n*n*E+2*c*(L-2*c))%s:
            continue
        more+=1
        N=(s+t)*(s+t+1)
        w=s*s+E
        val=w*(3*s*s+E+2*L*N)-4*N*E*(N-w)
        rhs=(2*s*w)**2*(2*w+(2*E+L)**2)
        if val>=0 and val*val==rhs:
            raise AssertionError((t,L,s,E))
    return C,count,more


def main():
    assert __debug__
    controls()
    direct()
    first=int(environ.get('BF_FIRST_TOP','1'))
    last=int(environ['BF_STRIP'])
    assert 1<=first<=last<=100
    total=extra=0
    for t in range(first,last+1):
        cap=(8*(2*t+1))**104
        rates=[]
        count=more=0
        for L in range(-t,t+1):
            C,r,h=check(t,L,cap)
            rates.append(C)
            count+=r
            more+=h
        total+=count
        extra+=more
        print('strip',t,min(rates),max(rates),sum(rates),count,more,flush=True)
    print('Completed strip',first,last,total,extra)
