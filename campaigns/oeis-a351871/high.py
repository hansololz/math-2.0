from fractions import Fraction as F
from functools import cache
from collections import defaultdict
from time import perf_counter
import sys
H=int(sys.argv[1])
# bands for share y/(x+y), complementary orientation to half.py
E=sorted({F(i,100) for i in range(101)} | {1-F(i,10000) for i in
 [2490,2510,3330,6660,7490,7510,4999,5001,6666,6667,3750,3840,3830,6250,6150,6520,6470,6450,6670,6550,6610,6620,6630,6640,6650,3820]})
bands=list(zip(E,E[1:]))
@cache
def options(idx,a,b,h):
    l,u=bands[idx]
    T=[]
    def put(g,lo,hi,c,k=0):
        for j,(i,o) in enumerate(bands):
            if i<=hi and o>=lo:T.append((g,(j,b,c%3,k),i.numerator,i.denominator-i.numerator,o.numerator,o.denominator-o.numerator))
    def standard(g,c,exact=True):
        put(g,1/(1+g*u) if exact else 0,(H+g*g)/(H+g*g+g*H*l),c,max(0,h-1))
    if (a,b)!=(0,0):
        standard(1,1+a+b)
        if h:return T
        standard(5,-1-a-b)
        for e in (1,-1):standard(6,e*(1+a+b),False)
    else:
        if h:return T
        for c in range(3):
            standard(3,c)
            standard(6,c,False)
    for x,y in [(1,1),(3,1),(1,3)]:
        if not l<=F(y,x+y)<=u:continue
        for m in range(3):
            if x*m%3==a and y*m%3==b:
                put((x,y),F(1,y+1),F(H+(x+y)**2,H*(1+y)+(x+y)**2),m+x+y,2 if x==y else 1 if x==3 else 0)
    return T
def verify(r=771,n=400):
    start=perf_counter()
    scale=10**22
    U={(i,a,b,0):[(scale,scale)] for i in range(len(bands)) for a in range(3) for b in range(3)}
    for k in range(1,n+1):
        V=defaultdict(set)
        for key,rects in U.items():
            for kind,q,A,B,C,D in options(*key):
                for x,y in rects:
                    if kind==1:
                        X=y*r*r//1000000+1
                        Y=(x+y)*r*r*(H+1)//(1000000*H)+1
                    elif type(kind)==int:
                        X=y*1000//r+1
                        Y=(x+y)*1000*(H+kind**2)//(kind*r*H)+1
                    else:
                        j,h=kind
                        Y=min(x*1000//(j*r),y*1000//(h*r))+1
                        X=h*Y
                        Y=Y*(H+(j+h)**2)//H+1
                    V[q].add((min(X,Y*B//A+1) if A else X,min(Y,X*C//D+1) if D else Y))
        U={}
        for key,pairs in V.items():
            top=-1
            U[key]=L=[]
            for x,y in sorted(pairs,reverse=True):
                if y>top:L.append((x,y));top=y
        if True:
            z=max(max(pair) for L in U.values() for pair in L)
            assert z<=4*scale
            if k==n:assert 2*z<=scale
            print(k,r,z,scale,perf_counter()-start,flush=True)
if __name__=='__main__':verify()

