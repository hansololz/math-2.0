"""Projective charges after normalizing the full matrix of a subword."""
from random import Random
from itertools import product
from time import monotonic
from cyclic import credits220

N=48620
PARAM=((5,1,16,22),(11,2,52,12),(17,4,32,13))


def digit(r):
    return r,N,N,0


def mul(X,Y):
    a,b,c,d=X
    x,y,u,v=Y
    return a*x+b*u,a*y+b*v,c*x+d*u,c*y+d*v


class Charge:
    def __init__(self,p,i,b,n):
        self.p,self.b,self.n=p,b,n
        self.eta=(b+37-n)//(38-n)
        self.states=[(1,k) for k in range(p)]+[(0,1)]
        dist=[0]+[10**8]*p
        for _ in range(p):
            nxt=dist[:]
            for x in range(p+1):
                for r in range(p,197,p):
                    y=self.act((r//p,N//p,N//p,0),x)
                    nxt[y]=min(nxt[y],dist[x]+credits220(r)[i])
            dist=nxt
        assert dist[p]==b and max(dist[:-1])<10**8
        d=[min(b,t) for t in dist]
        self.cost=[b+d[x]-d[self.perp(x)] for x in range(p+1)]
        print('Prime, distances, twice potentials',p,d,self.cost)
        for x in range(p+1):
            assert self.cost[x]+self.cost[self.perp(x)]==2*b
            for r in range(p,197,p):
                y=self.act((r//p,N//p,N//p,0),x)
                assert self.cost[y]<=self.cost[x]+2*credits220(r)[i]
        for r in range(1,197):
            assert self.evaluate(digit(r))<=credits220(r)[i]

    def ray(self,x,y):
        if x%self.p==0:
            assert y%self.p
            return self.p
        return y*pow(x,-1,self.p)%self.p

    def perp(self,x):
        a,b=self.states[x]
        return self.ray(-b,a)

    def act(self,A,x):
        a,b,c,d=A
        u,v=self.states[x]
        return self.ray(a*u+b*v,c*u+d*v)

    def value(self,A):
        a,b,c,d=A
        p=self.p
        if (a*d-b*c)%p:
            return max(self.cost[self.act(A,i)]-z for i,z in enumerate(self.cost))
        i=self.ray(a,c) if a%p or c%p else self.ray(b,d)
        j=self.ray(a,b) if a%p or b%p else self.ray(c,d)
        return self.cost[i]+self.cost[j]

    def evaluate(self,X,k=None):
        p=self.p
        D=0
        while all(t%p==0 for t in X):
            X=tuple(t//p for t in X)
            D+=1
        z=min(self.b,max((self.value(X)+1)//2,D*self.eta))
        if k is not None and k>=38:
            v=k-self.n-D
            if v>=0 and (X[0]+X[3])%p**v==0:
                assert z==self.b
        return z


def main():
    assert __debug__
    start=monotonic()
    rng=Random(220197)
    identity=(1,0,0,1)
    for param in PARAM:
        c=Charge(*param)
        p=c.p
        rays=c.states
        lines=[(x*u,x*v,y*u,y*v) for (x,y),(u,v) in product(rays,repeat=2)]
        # Every rank-one pair, including zero products.
        for A in lines:
            a=c.value(A)
            if not (A[0]+A[3])%p:assert a==2*c.b
            for B in lines:
                R=mul(B,A)
                v=c.value(R) if any(r%p for r in R) else 2*c.b
                assert v<=a+c.value(B)
        # Check every invertible matrix up to scalar against all digit maps.
        inv=[(1,j,u,v) for j,u,v in product(range(p),repeat=3) if (v-u*j)%p]
        inv.extend((0,1,u,v) for u in range(1,p) for v in range(p))
        assert len(inv)==p*(p*p-1)
        for A in inv:
            a,b,j,d=A
            z=c.value(A)
            assert z==c.value((a,j,b,d))
            for t in range(p):
                B=t,N//p,N//p,0
                assert c.value(mul(B,A))<=c.value(B)+z
        # Actual integer rays on random digit lists, including long pole chains.
        def word(n):
            A=identity
            for _ in range(n):
                r=rng.choice([1,p,2*p,3*p,rng.randint(1,196)])
                A=mul(digit(r),A)
            return A
        for _ in range(5000):
            k=rng.randrange(38,51)
            j=rng.randint(0,k)
            x,y=word(j),word(k-j)
            assert c.evaluate(mul(y,x),k)<=c.evaluate(x)+c.evaluate(y)
        print('Completed',p,len(lines)**2,len(inv),round(monotonic()-start,3),flush=True)
