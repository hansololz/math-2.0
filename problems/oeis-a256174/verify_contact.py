"""Independent exact verifier for prime-contact.json. Python standard library only.

A polynomial is an array in w, each coefficient a rational combination
of 1, alpha, alpha^2 with alpha^3=2. No series truncation is used.
"""
import json
from fractions import Fraction as F
from hashlib import sha256
from math import gcd,lcm
from pathlib import Path


class Poly:
    def __init__(self,x,den=1):
        self.a=x
        self.den=den

    def __neg__(self):
        return Poly([(-a,-b,-c) for a,b,c in self.a],self.den)

    def __add__(self,other):
        y=polynomial(other)
        den=lcm(self.den,y.den)
        v=[[0,0,0] for i in range(max(len(self.a),len(y.a)))]
        for p in (self,y):
            z=den//p.den
            for dst,src in zip(v,p.a):
                for j in range(3):dst[j]+=src[j]*z
        return Poly(v,den)

    __radd__=__add__

    def __sub__(self,y):
        return self+(-y)

    def __rsub__(self,x):
        return x+(-self)

    def __mul__(self,other):
        y=polynomial(other)
        r=[[0,0,0] for i in range(len(self.a)+len(y.a)-1)]
        for i,(a,b,c) in enumerate(self.a):
            if not (a or b or c):continue
            for j,(d,e,f) in enumerate(y.a):
                if not (d or e or f):continue
                row=r[i+j]
                row[0]+=a*d+2*(b*f+c*e)
                row[1]+=a*e+b*d+2*c*f
                row[2]+=a*f+b*e+c*d
        return Poly(r,self.den*y.den)

    __rmul__=__mul__

    def __pow__(self,k):
        assert type(k) is int and k>=0
        if k==0:return polynomial(1)
        v=self
        for _ in range(k-1):v=v*self
        return v


def polynomial(y):
    if isinstance(y,Poly):return y
    f=F(y)
    return Poly([(f.numerator,0,0)],f.denominator)


def read_curve(x,length=19):
    rows=[[F(z) for z in row] for row in x]
    assert all(len(row)==3 for row in rows) and len(rows)==length
    d=lcm(*(u.denominator for row in rows for u in row))
    return Poly([[int(z*d) for z in row] for row in rows],d)


def check(p,k,B,label,radius=440):
    # Prove |p| <= B w^k on [0,1/radius] by exact coefficient bounds.
    assert radius>=1
    assert all(not any(row) for row in p.a[:k]),label
    N=125992104989487316476
    D=10**20
    assert N**3<2*D**3<(N+1)**3
    s=0
    j=0
    for a,b,c in reversed(p.a[k:]):
        t=a*D**2+b*N*D+c*N**2
        # D alpha-N in (0,1), D² alpha²-N² in (0,2N+1).
        s=s+radius**j*(abs(t)+abs(b)*D+abs(c)*(2*N+1))
        j+=1
    den=radius**max(j-1,0)*D**2*p.den
    print(label,'order',k,'absolute upper bound × 1000000 rounded up',(s*10**6+den-1)//den,flush=True)
    assert s*B.denominator<=B.numerator*den,label


def main():
    assert __debug__
    path=Path(__file__).with_name("prime-contact.json")
    data=json.loads(path.read_bytes())
    form=data["form"]
    R,D,U,V=map(read_curve,data["curves"])
    w=Poly([(0,0,0),(1,0,0)])
    alpha=Poly([(0,1,0)])
    assert (alpha**3).a==[[2,0,0]]
    assert (w**3).a[3]==[1,0,0]
    check(R-F(5,4),0,F(1,40),"R")
    check(D-F(5,4),0,F(1,40),"D")
    check(U-F(63,100),0,F(1,200),"U")
    check(V-F(2,5),0,F(1,100),"V")
    check(D**2-R**2-4*w**2,19,1000,"D residual")
    check(R**6*(R+D)-8*(2*w+D),19,1000,"R residual")
    check(8*R**2*U**2-(R-2*w)**2*(R+D)*(D+2*w),19,1000,"U residual")
    check(V**2-(2*U**4-F(1,4)*U+w**2*U**2+w**4+2*w**6*U),19,1000,"V residual")
    Q=2*U**2-2*w**2*U+2*w**4
    Q1=4*U-2*w**2
    V1=32*U**3-1+8*w**2*U+8*w**6 # 8V times derivative of the true square root
    H=J=polynomial(0)
    norm=0
    for i,j,k,r,m in form:
        assert all(type(y) is int for y in (i,j,k,r,m))
        assert min(i,j,k,r)>=0 and r<=1
        d=2*(i+j+k)+3*r
        assert d<=10
        norm+=abs(m)
        h=F(m,2**i)*w**(10-d)
        H+=h*U**j*Q**k*V**r
        if j:J+=8*V*h*j*U**(j-1)*Q**k*V**r
        if k:J+=8*V*h*U**j*k*Q**(k-1)*Q1*V**r
        if r:J+=h*U**j*Q**k*V1
    assert norm==16998
    check(H-F(8157,5)*w**10,10,F(1,10),"value")
    check(J,4,26,"derivative")
    print("All checks passed",len(form),sha256(path.read_bytes()).hexdigest())
