"""Second derivation, centered polynomial and scalar projection. Run with assertions."""
from decimal import Decimal,localcontext,Inexact,Rounded,MAX_EMAX
from math import gcd
from time import monotonic
import sys
def replay(e,m,L,offset=0,direct=False):
    assert m%2==1
    t=monotonic()
    x=y=1
    for n in range(3772):
        d=gcd(x,y)
        x,y=y,(x+y+d*d)//d
    a,b=x+1,y+1
    for i in range(e):a,b=b,a+b
    N=abs(a*a-(b-a)*b-1)
    small=(34501,151)[e]
    assert N%small==0
    N//=small
    print('start',e,m,L,offset,N.bit_length(),flush=True)
    def mult(u,v):
        a,b=u;c,d=v
        return (a*c+b*d)%N,(b*c+(a+b)*d)%N
    def fp(k):
        if k==0:return (1,0)
        if k<0:
            u,v=fp(-k)
            return (((u+v)*(-1 if k%2 else 1))%N,(v*(1 if k%2 else -1))%N)
        a,b=fp(k//2)
        p,q=(a*a+b*b)%N,b*(2*a+b)%N
        return (q,(p+q)%N) if k%2 else (p,q)
    def chirp(first,last,c,z):
        u=mult(fp(c*first*first), (1,0)) if first==0 or z==(1,0) else None
        assert u is not None
        v=mult(z,fp(c*(2*first+1)))
        step=fp(2*c)
        for i in range(first,last+1):
            yield u
            u,v=mult(u,v),mult(v,step)
    B=[0]
    a0,b0=0,1
    for k in range(1,m+1):
        B.append((2*a0+b0)%N if k%2 else b0)
        a0,b0=b0,(a0+b0)%N
    pref=[1]
    for v in B[1:]:pref.append(pref[-1]*v%N)
    p=pow(pref[-1],-1,N)
    reciprocals=[0]*(m+1)
    for k in range(m,0,-1):
        reciprocals[k]=pref[k-1]*p%N
        p=p*B[k]%N
    D=[1]
    for i in range(1,m+1):
        D.append(-D[-1]*B[m+1-i]*reciprocals[i]%N)
    assert D[-1]==N-1 and all((D[i]+D[m-i])%N==0 for i in range(m+1))
    del B,pref
    del reciprocals
    W=mult((2*a-b,b-a),fp(m-1+2*offset))
    C=[]
    for i,(s,t0) in enumerate(chirp(0,m,m,W)):
        d=D[i]
        C.append((d*s%N,d*t0%N))
    del D
    H=list(chirp(-m,L-1,-m,(1,0)))
    def report(msg):print(msg,monotonic()-t,flush=True)
    report('packed inputs ready')
    w=len(str(N*N*(m+1)))+1
    def con(j):
        with localcontext() as ctx:
            ctx.Emax=MAX_EMAX
            ctx.prec=(len(C)+len(H))*w
            ctx.traps[Inexact]=True
            ctx.traps[Rounded]=True
            def pack(a):return Decimal(''.join(str(v[j]).rjust(w,'0') for v in a))
            raw=str(pack(C)*pack(H)).zfill(ctx.prec)
        report('multiplied '+str(j))
        return [int(raw[i*w:(i+1)*w])%N for i in range(m+1,m+1+L)]
    s0=con(0);s1=con(1)
    ans=1
    for l in range(L):
        u=(s0[l]+s1[l])%N
        if direct:
            X=mult((2*a-b,b-a),fp(2*(offset+l*m)))
            prod=fp(-m*l*l)
            for j in range(m):
                prod=mult(prod,(1-X[0],-X[1]))
                X=mult(X,(1,1))
            assert prod[0]==u
        ans=ans*u%N
    print('scalar gcd',gcd(ans,N),'end exclusive',offset+L*m,flush=True)
    report('finish')
if __name__=='__main__':replay(*map(int,sys.argv[1:]))

