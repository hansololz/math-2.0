from raybound import coverR
from math import gcd
from filter_rays import ok
from functools import lru_cache
from collections import Counter
from time import perf_counter
from sympy import divisors
@lru_cache(maxsize=100000)
def divs(n):
    return divisors(n)
def check(w):
    a,b=w[-2:]
    if gcd(a,b)!=1:return
    u,v=0,0
    tests=[]
    for x,y,z in zip((a,)+w,w,w[1:]):
        L=x*v-y*u
        if L:
            g=(x+y)//z
            if L%g or (u+v)%g:return
            r=pow(x,-1,y)
            s=(1-r*x)//y
            tests.append((r*u+s*v,abs(L),g))
            u,v=v,g+(u+v)//g
        else:
            if z!=1 or u%x or v%y:return
            u,v=v,u//x+x+y
    if a*v!=b*u or not ok(tests):return
    return (a,b,v//b),tests
def run(p):
    tic=perf_counter()
    B=max(y for (x,y),G,t in coverR((0,)*p))
    F=[0,1]
    for _ in range(p):F.append(F[-2]+F[-1])
    L={}
    n=0
    def rec(w,j):
        nonlocal n
        b=w[0]
        x,y=w[-2:]
        if j==1:
            if (x+y)%b or gcd(y,b)>1:return
            n+=1
            out=check(w+(b,))
            if out:L.setdefault(out[0],[]).append(out[1])
            return
        for z in divs(x+y):
            if F[j-1]*y+F[j]*z<b:continue
            if gcd(y,z)==1:rec(w+(z,),j-1)
    for b in range(1,B+1):rec((b,1),p-1)
    pairs=[]
    for k,tests in L.items():
        for e in tests:
            for f in tests:
                if ok(e+[(r+k[2],z,g) for r,z,g in f]):pairs.append((k,e,f))
    print(p,B,n,len(L),len(pairs),pairs[:1],perf_counter()-tic,flush=True)
if __name__=='__main__':
    for p in range(2,10):run(p)
