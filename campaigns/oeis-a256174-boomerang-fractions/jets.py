"""Orders of homogeneous integer forms on the four-run quartic, modulo a prime.

Put N=1. Reduce h^j as a formal series with h-exponents at most one.
The h^2 relation is monic after division by 1-a+b-ab, a unit at the origin.
"""
import os
from time import monotonic
from random import Random

BITS=19
P=2**BITS-1
STRIDE=3*BITS+2


def series(limit,d):
    cols=[{(0,0,0):1},{(0,0,1):1}]
    t=((1,0,1),(0,1,-1),(1,1,1))
    for j in range(2,d+1):
        coeff={}
        def add(poly,r,s,c):
            for (x,y,h),v in poly.items():
                if x+y+r+s+h<=limit:
                    k=x+r,y+s,h
                    coeff[k]=coeff.get(k,0)+c*v
        add(cols[-2],2,0,1)
        add(cols[-2],0,2,1)
        for x,y,c in t:
            add(cols[-2],x+1,y+1,c)
            add(cols[-1],x+1,y,c)
            add(cols[-1],x,y+1,c)
        # (1-t)^(-1), by increasing degree.
        for k in range(j,limit):
            for h in (0,1):
                for x in range(k-h+1):
                    y=k-h-x
                    v=coeff.get((x,y,h),0)
                    if v:
                        for r,s,c in t:
                            if k+r+s<=limit:
                                key=x+r,y+s,h
                                coeff[key]=coeff.get(key,0)+v*c
        cols.append({k:v for k,v in coeff.items() if v})
    return cols


class Echelon:
    def __init__(self,n):
        self.n=n
        self.pivots={}
        self.ones=((1<<(n*STRIDE))-1)//((1<<STRIDE)-1)
        self.mask=P*self.ones

    def reduce(self,w):
        mask=self.mask
        v=(w&mask)+((w>>BITS)&mask)+((w>>(2*BITS))&self.ones)
        v=(v&mask)+((v>>BITS)&self.ones)
        return v-P*(((v+self.ones)>>BITS)&self.ones)

    def push(self,row):
        v=sum((a%P)<<(i*STRIDE) for i,a in enumerate(row) if a)
        while v:
            i=((v&-v).bit_length()-1)//STRIDE
            q=(v>>(STRIDE*i))&P
            if i in self.pivots:
                v=self.reduce(v+(P-q)*self.pivots[i])
            else:
                self.pivots[i]=self.reduce(v*pow(q,-1,P))
                return

    def nullvector(self):
        r=[0]*self.n
        for i in range(self.n-1,-1,-1):
            if i not in self.pivots:
                r[i]=1
            else:
                v=self.pivots[i]
                r[i]=-sum(r[j]*((v>>(STRIDE*j))&P)
                          for j in range(i+1,self.n) if r[j])%P
        return r


def matrix_rows(cols,terms,k):
    for h in (0,1):
        for x in range(k-h+1):
            y=k-h-x
            yield [cols[j].get((x-a,y-b,h),0) for a,b,j in terms]


def kernel(cols,d,limit,show=False):
    # Eliminate every column of h-degree <=1 via the jets of total degree <=d.
    # A relation with leading homogenized term N^2*h^2 eliminates high h-powers
    # of total degree <=d-2. Keep exactly the last two total degrees.
    terms=[(x,s-j-x,j) for s in (d-1,d) for j in range(2,s+1)
           for x in range(s-j+1)]
    n=len(terms)
    assert n==(d-1)**2
    M=Echelon(n)
    report=[]
    for k in range(d+1,limit+1):
        dim=n-len(M.pivots)
        report.append(dim)
        if not dim:break
        if show and 2*k>=3*d and dim==1:
            v=M.nullvector()
            for j in range(d+1,k):
                for row in matrix_rows(cols,terms,j):
                    assert sum(i*r for i,r in zip(v,row))%P==0
            print('kernel',d,k,[(t,(r+P//2)%P-P//2) for t,r in zip(terms,v) if r][:24])
        for row in matrix_rows(cols,terms,k):
            M.push(row)
    print('Degree',d,'last',d+len(report)-int(not report[-1]),'nullities',report,flush=True)
    return report


def main():
    assert __debug__
    start=monotonic()
    r=Random(7421)
    for n in (1,20,129):
        m=Echelon(n)
        for _ in range(20):
            z=[r.randrange(P*P+1) for _ in range(n)]
            assert m.reduce(sum(a<<(i*STRIDE) for i,a in enumerate(z)))==sum(
                (a%P)<<(i*STRIDE) for i,a in enumerate(z))
        for j in range(n):
            m.push([0]*j+[1]+[r.randrange(P) for _ in range(n-1-j)])
        assert len(m.pivots)==n
    d=int(os.environ['BF_JETS'])
    assert 6<=d<=45
    cols=series(2*d+2,d)
    for j in range(2,d+1):
        dims=kernel(cols,j,2*j+2,os.getenv("BF_SHOW")=="1")
        if j==2:assert dims==[1,0]
        if j==4:assert dims[1]>=2
        if j==6:assert dims[2]>=4
    print('Completed rank scan',P,round(monotonic()-start,3))
