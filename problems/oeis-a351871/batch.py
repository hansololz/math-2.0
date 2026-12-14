"""Exact product certificates for the proposed A355898 tail."""
from math import gcd
from decimal import Decimal,localcontext,MAX_EMAX,MIN_EMIN,Inexact,Rounded
import sys,time
P=195318521017
def seed():
    x=y=1
    for i in range(3,3775):
        g=gcd(x,y)
        x,y=y,g+(x+y)//g
    return x+1,y+1
A,B=seed()
Q=A*A+A*B-B*B
def data(par):
    return abs(Q-(-1)**par), ((2*A-B,B-A) if not par else (B-A,A))
def batch(N,V,m,L,start=0,check=False):
    t=time.perf_counter()
    def stage(tag):print(tag,round(time.perf_counter()-t,3),flush=True)
    def mul(a,b):
        x,y=a;u,v=b
        h=x*u
        return (h+y*v)%N,((x+y)*(u+v)-h)%N
    one=(1,0)
    def inv(a):
        x,y=a
        h=pow((x*x+x*y-y*y)%N,-1,N)
        return ((x+y)*h%N,-y*h%N)
    def power(a,n):
        b=one
        while n:
            if n&1:b=mul(a,b)
            n//=2;a=mul(a,a)
        return b
    def shift(a):
        x,y=a
        return (x+y)%N,(x+2*y)%N
    V=mul(V,power((1,1),start))
    r=one;D=[];prefix=[one]
    for i in range(m):
        r=shift(r)
        d=(1-r[0],-r[1])
        D.append(d);prefix.append(mul(prefix[-1],d))
    q=r
    try:h=inv(prefix[-1])
    except ValueError:
        for i,(x,y) in enumerate(D):
            g=gcd(x*x+x*y-y*y,N)
            if g>1:print('factor',i+1,g);break
        raise
    for i in reversed(range(m)):
        prefix[i],h=mul(h,prefix[i]),mul(h,D[i])
    C=[one];z=(-V[0],-V[1])
    iq=inv(q)
    for i in range(m):
        C.append(mul(mul(C[-1],z),mul(D[m-i-1],prefix[i])))
        z=shift(mul(z,iq))
    del D,prefix
    H=[];a=b=one
    for i in range(m+L):
        H.append(a)
        a,b=mul(a,b),mul(b,q)
    stage('coeff')
    w=2*len(str(N))+len(str(m+1))+1
    def conv(j):
        def pack(v):
            return Decimal(''.join(str(a[j] if j<2 else sum(a)%N).zfill(w) for a in v))
        with localcontext() as c:
            c.prec=w*(2*m+L+2);c.Emax=MAX_EMAX;c.Emin=MIN_EMIN
            c.traps[Inexact]=c.traps[Rounded]=True
            s=str(pack(C)*pack(reversed(H)))
        stage('conv'+str(j))
        return [int(s[max(0,len(s)-(i+1)*w):max(0,len(s)-i*w)] or '0')%N for i in range(m,m+L)]
    X,Y,Z=map(conv,range(3))
    prod=one
    for l,(x,y,z) in enumerate(zip(X,Y,Z)):
        f=((x+y)%N,(z-x)%N)
        if check:
            h=one
            for i in range(m):
                h=mul(h,(1-V[0],-V[1]))
                V=shift(V)
            assert mul(h,H[l])==f
        prod=mul(prod,f)
    a,b=prod
    g=gcd(a*a+a*b-b*b,N)
    stage('done')
    print('range',start,start+m*L,'gcd',g,flush=True)
    return g
if __name__=='__main__':
    par,m,L,start,remove,check=map(int,sys.argv[1:])
    N,V=data(par)
    assert N%remove==0
    print('parity',par,'bits',N.bit_length(),'removed',remove,'m,L',m,L,flush=True)
    batch(N//remove,V,m,L,start,check)

