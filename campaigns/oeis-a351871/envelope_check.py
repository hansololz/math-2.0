# Independent overestimate, x/(x+y) bins and 64-bit fixed-point units (bigint intermediate).
from functools import cache
from collections import defaultdict
from bisect import bisect_left,bisect_right
B=sorted(set(range(0,10001,100))|{2490,2510,3330,6660,7490,7510,4999,5001,6666,6667,3750,3840,3830,6250,6150,6520,6470,6450,6670,6550,6610,6620,6630,6640,6650,3820})
H=10000
def ceil(n,d):return -(-n//d)
@cache
def moves(state):
    i,U,V,lock=state
    l=B[i]
    h=B[i+1]
    R=[]
    def add(a,b,move,vals,rest=0):
        for j in range(max(0,bisect_left(B,a)-1),min(len(B)-1,bisect_right(B,b))):
            R.append((move,j,[(j,V,k%3,rest) for k in vals]))
    for g in (1,3,5,6):
        if lock and g!=1:continue
        if not (U or V):
            if g in (1,5):continue
            c=[0,1,2]
        else:
            if g==3:continue
            c=[1+U+V] if g==1 else [-1-U-V] if g==5 else [1+U+V,-1-U-V]
        low=Fraction(H*g*(H-h),g*(H-h)+H+g*g)
        high=H if g==6 else Fraction(H*g*(H-l),g*(H-l)+H)
        add(low,high,g,c,max(0,lock-1))
    if not lock:
        for a,b,steps in [(1,1,2),(3,1,1),(1,3,0)]:
            if l*(a+b)<=a*H<=h*(a+b):
                vals=[m+a+b for m in range(3) if m*a%3==U and m*b%3==V]
                if vals:add(Fraction(H*H*b,H*(1+b)+(a+b)**2),Fraction(H*b,1+b),(a,b),vals,steps)
    return R

from fractions import Fraction
from json import load
def audit():
    S=10**22
    assert 597**27*1301**53>1000**80
    with open('envelope.json') as f:
        T={(len(B)-2-i,x,y,m):L for (i,x,y,m),L in load(f)}
    for i in range(len(B)-1):
        for x in range(3):
            for y in range(3):
                assert any(a>=S and b>=S for a,b in T[i,x,y,0])
    c=0
    for key,L in T.items():
        for x,y in L:
            assert 0<x<=4*S and 0<y<=4*S
            for g,j,targets in moves(key):
                if isinstance(g,tuple):
                    a,b=g
                    d=min(Fraction(x,a),Fraction(y,b))*Fraction(1301,1000)
                    X=b*d
                    Y=d*Fraction(H+(a+b)**2,H)
                else:
                    w=Fraction(597 if g==1 else 1301,1000)
                    X=w*y
                    Y=w*(x+y)*Fraction(H+g*g,H*g)
                if B[j+1]<H:X=min(X,Y*B[j+1]/(H-B[j+1]))
                if B[j]>0:Y=min(Y,X*(H-B[j])/B[j])
                for t in targets:
                    c+=1
                    assert any(u>=X and v>=Y for u,v in T[t]), (key,t,g,X,Y)
    print('closed',len(T),sum(map(len,T.values())),c)
if __name__=='__main__':audit()
