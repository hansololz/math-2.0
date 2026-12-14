from math import gcd
from crt import search
from classify import cycle
from boxes import box
# Lower and upper linear bounds x_p/M and x_(p+1)/M
def constraints(G,t):
    out=[]
    for eps in (1,-1):
        a,b,c,d,e,f,Q=1,0,0,1,0,0,1
        for i,g in enumerate(G):
            if eps==1:
                j=g or t
                z=g or t
                a,b,c,d,e,f,Q=c*j,d*j,a+c,b+d,f*j,e+f+z*j*Q,Q*j
            elif g:
                a,b,c,d,e,f,Q=c*g,d*g,a+c,b+d,f*g,e+f,Q*g
            else:
                a,b,c,d,e,f=c,d,0,0,f,t*Q if not i else 0
        out.extend([(eps*t*(a-Q),eps*t*b,eps*e),(eps*t*c,eps*t*(d-Q),eps*f)])
    return out
def middle(G):
    # forward x_(i+1) Q = a YM + b(M+X+Y) + c
    i=G.index(0,1)
    r,s,t,a,b,c,Q=1,0,0,0,1,0,1
    for g in G[1:i]:
        r,s,t,a,b,c,Q=a*g,b*g,c*g,r+a,s+b,t+c+Q*g*g,Q*g
    d,e,f,u,v,w=1,0,0,0,1,0
    for g in reversed(G[i+1:]):
        d,e,f,u,v,w=g*u-d,g*v-e,g*w-f-g*g,d,e,f
    return (Q*d,Q*e-a,-b),(b,b,c-Q*f)
def halves(G,t,odd):
    H=constraints(G,t)
    if G.count(0)!=2:
        yield H,None
        return
    D,N=middle(G)
    for s in (1,-1):
        yield H+[tuple(s*x for x in D),tuple(s*(y-t*x) for x,y in zip(D,N))],(D,N)
def candidates(v,G,t,odd=False):
    for H,L in halves(G,t,odd):
        l,r=v
        if l>r:l,r=r,l;H=[(b,a,c) for a,b,c in H]
        for x in range(1,l+1,2 if odd else 1):
            lo,hi=1,r
            for a,b,c in H:
                q=a*x+c
                if b>0:lo=max(lo,-(q//b))
                elif b<0:hi=min(hi,q//(-b))
                elif q<0:hi=0
                if hi<lo:break
            if odd and lo%2==0:lo+=1
            for y in range(lo,hi+1,2 if odd else 1):
                if gcd(x,y)!=1:continue
                X,Y=(x,y) if v[0]<=v[1] else (y,x)
                if L:
                    (a,b,c),(d,e,f)=L
                    den,num=a*X+b*Y+c,d*X+e*Y+f
                    if den:
                        M,z=divmod(num,den)
                        if not z and M>=t and (not odd or M%2) and cycle(X*M,Y*M,len(G)):
                            yield X*M,Y*M
                        continue
                for M in search(G,t,t,X,Y):
                    if not odd or M%2:yield X*M,Y*M
