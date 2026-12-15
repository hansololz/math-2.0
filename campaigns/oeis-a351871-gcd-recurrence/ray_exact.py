from filter_rays import *
from time import perf_counter
def exact(L):
    if not ok(L):return None
    T=0
    M=1
    for w,z,g in L:
        h=gcd(M,g)
        T+=M*((-(T+w)//h*pow(M//h,-1,g//h))%(g//h))
        M=lcm(M,g)
    avoid={}
    for w,z,g in L:
        for p in factors(z//g):
            if M//g%p:
                avoid.setdefault(p,set()).add((-(T+w)//g*pow(M//g,-1,p))%p)
    k=0
    Q=1
    for p,B in avoid.items():
        if len(B)==p:return None
        while k%p in B:k+=Q
        Q*=p
    R=T+k*M or M*Q
    assert all(gcd(R+w,z)==g for w,z,g in L)
    return R,M*Q
def factors(n):
    i=2
    while i*i<=n:
        if n%i==0:
            yield i
            while n%i==0:n//=i
        i+=1
    if n>1:yield n
def scan(H,P):
    start=perf_counter()
    count=0
    for a in range(1,H+1,2):
        for b in range(1,H+1,2):
            if gcd(a,b)>1:continue
            for e in edges(a,b,H,P):
                c,d,h,G=e
                if c*d%2==0 or h%2:continue
                sol=exact(filters(a,b,e)+[(0,2,2)])
                if sol:
                    count+=1
                    print('edge',a,b,c,d,h,sol,G,flush=True)
                    if a+b<=c+d:print('rise',a,b,c,d,h,sol,G,flush=True)
        if a%50==1:print('progress',a,count,perf_counter()-start,flush=True)
    print('done',H,P,count,perf_counter()-start,flush=True)
if __name__=='__main__':scan(751,35)
