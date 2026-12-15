"""Rank lower bounds modulo a prime for multiple contact with the comparison curve."""
from itertools import product
from math import isqrt
from os import getenv
from random import Random


def rank(d,order,kind,p):
    rng=Random(91271)
    powers=[]
    for i,j,k,l in product(range(d//2+1),range(d//3+1),range(2),range(2)):
        if (k+l)%2!=kind:continue
        left=d-2*i-3*(j+k+l)
        if left>=0:powers.append((left,i,j,k,l))

    def mul(x,y):
        return [sum(x[i]*y[j-i] for i in range(j+1))%p for j in range(order)]

    one=[1]+[0]*(order-1)

    def sqrt(x,r):
        assert x[0]==(r*r)%p
        y=[r]
        inv=pow(2*r,-1,p)
        for j in range(1,order):
            y.append((x[j]-sum(y[i]*y[j-i] for i in range(1,j)))*inv%p)
        assert mul(y,y)==x
        return y

    def rows(z):
        a,b,h=1-z*z,2*z,1+z*z
        U=(a+h)*(b+h)
        V=a*b
        C=U*V**2%p
        E=U*(a-b)%p
        Z=U**2*(V*(a-b)**2*h+V**2*(h-a-b))%p
        u=U*b**6*(h+b)
        v=U*a**6*(h+a)
        R,Y=(u+v)%p,(v-u)%p
        if not R or not Z:
            return []
        y=[Y,1]+[0]*(order-2)
        y=y[:order]
        r2=mul(y,y)
        r2[0]=(r2[0]+4*C**3)%p
        t2=[(-C*E*a)%p for a in y]
        t2[0]=(t2[0]+C*(2*C*C+C*E*E+E**4))%p
        r,t=sqrt(r2,R),sqrt(t2,Z)
        rt=[one,t,r,mul(r,t)]
        yrt=[rt]
        for _ in range(d//3):
            yrt.append([mul(b,y) for b in yrt[-1]])
        m=[[pow(E,e,p)*pow(C,i,p)*a%p for a in yrt[j][2*k+l]] for e,i,j,k,l in powers]
        return zip(*m)

    pivots={}
    n=len(powers)
    for i in range(6*d+20):
        for v in rows(rng.randrange(1,p)):
            for _ in range(n+1):
                j=next((i for i,x in enumerate(v) if x),None)
                if j is None:break
                if j not in pivots:
                    a=pow(v[j],-1,p)
                    pivots[j]=[x*a%p for x in v[j:]]
                    break
                v=[0]*(j+1)+[(a-b*v[j])%p for a,b in zip(v[j+1:],pivots[j][1:])]
            else:
                raise ArithmeticError("pivot")
        if len(pivots)==n:break
    return n,n-len(pivots)


def main():
    p=65521
    assert __debug__ and all(p%i for i in range(2,isqrt(p)+1))
    for k,d,x,y in ((1,9,0,0),(1,10,1,0),(1,11,4,2)):
        assert [rank(d,k,i,p)[1] for i in range(2)]==[x,y]
    print("Reproduced exact weight 9,10,11 nullities",flush=True)
    high=int(getenv("BF_INTJET"))
    assert 2<=high<=6
    for k in range(2,high+1):
        for d in range(k*10,k*8-1,-1):
            vals=[rank(d,k,i,p) for i in range(2)]
            assert k*10!=d or vals[0][1]>=1
            print("contact",k,d,vals,flush=True)
            if all(x[1]==0 for x in vals):break
