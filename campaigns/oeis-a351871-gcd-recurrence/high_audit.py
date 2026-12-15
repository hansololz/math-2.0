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
        low=H*g*(H-h)//(g*(H-h)+H+g*g)
        high=H if g==6 else ceil(H*g*(H-l),g*(H-l)+H)
        add(low,high,g,c,max(0,lock-1))
    if not lock:
        for a,b,steps in [(1,1,2),(3,1,1),(1,3,0)]:
            if l*(a+b)<=a*H<=h*(a+b):
                vals=[m+a+b for m in range(3) if m*a%3==U and m*b%3==V]
                if vals:add(H*H*b//(H*(1+b)+(a+b)**2),ceil(H*b,1+b),(a,b),vals,steps)
    return R
def audit():
    S=2**64
    T={(i,x,y,0):[(S,S)] for i in range(len(B)-1) for x in range(3) for y in range(3)}
    peak=0
    for length in range(1,401):
        nxt=defaultdict(list)
        for state,values in T.items():
            for x,y in values:
                for g,j,targets in moves(state):
                    if isinstance(g,tuple):
                        a,b=g
                        den=771*H*a*b
                        M=min(x*b,y*a)*1000
                        X=ceil(M*b*H,den)
                        Y=ceil(M*(H+(a+b)**2),den)
                    else:
                        u,v=(594441,1000000) if g==1 else (1000,771)
                        X=ceil(y*u,v)
                        Y=ceil((x+y)*u*(H+g*g),v*g*H)
                    if B[j+1]<H:X=min(X,ceil(Y*B[j+1],H-B[j+1]))
                    if B[j]>0:Y=min(Y,ceil(X*(H-B[j]),B[j]))
                    for target in targets:nxt[target].append((X,Y))
        T={}
        for state,L in nxt.items():
            R=[]
            m=-1
            for x,y in sorted(L,key=lambda z:(-z[1],-z[0])):
                if x>m:
                    R.append((x,y))
                    m=x
            T[state]=R
        bound=max(max(u) for L in T.values() for u in L)
        peak=max(peak,bound)
        if length%50==0:print(length,bound,peak,S,flush=True)
    assert peak<=4*S and 2*bound<=S
if __name__=='__main__':audit()
