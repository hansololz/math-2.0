from boxes import cover,gcd
from small import small
from functools import lru_cache
from time import perf_counter
from sympy import divisors
@lru_cache(maxsize=4096)
def divs(n):
    return divisors(n)
def cycle(x,y,p):
    a,b=x,y
    for _ in range(p):
        g=gcd(a,b)
        a,b=b,g+(a+b)//g
    return a==x and b==y
def force(p,m,X,Y):
    def rec(k,A,B,U,V,Q):
        # x_k,x_{k+1}. Need x_p=XM
        if k==p-1:
            den=X*Q-B
            if den>0 and V%den==0 and V//den>=m:
                M=V//den
                if cycle(X*M,Y*M,p):yield M
            return
        if k==p-2:
            # h = last gcd. x_(p-1)=(hY-X) M - h^2
            lim=(X+(B*m+V)//(Q*m))
            lim=lim//(Y-1) if Y>1 else lim*(X+1)
            for h in range(X//Y+1,lim+1):
                den=(h*Y-X)*Q-B
                if den<=0:continue
                M,r=divmod(V+Q*h*h,den)
                if not r and M>=max(m,h) and X*M%h==0 and cycle(X*M,Y*M,p):yield M
            return
        z,r=divmod(abs(A*V-B*U),Q)
        if r:return
        if not z:
            d=gcd(A,B)
            yield from rec(k+1,A*B,d*A,A*V,d*U+A*Q*((A+B)//d),A*Q)
            return
        for g in divs(z):
            if U%gcd(A,g*Q) or V%gcd(B,g*Q):continue
            # h divides determinant / Q

            if k==p-2:
                den=X*g*Q-A-B
                if den<=0:continue
                M,r=divmod(U+V+Q*g*g,den)
                if not r and M>=max(m,g) and cycle(X*M,Y*M,p):yield M
            else:
                yield from rec(k+1,g*B,A+B,g*V,U+V+Q*g*g,g*Q)
    yield from rec(1,Y,1,0,X+Y,1)
def limits(rows):
    v=[r[0] for r in rows]
    assert all(x is not None for x in v)
    return max((x for x,y in v),default=0),max((y for x,y in v),default=0)
def solve(p,m=100):
    start=perf_counter()
    out=set()
    cnt=0
    for M in range(2,m):
        l,r=limits(small((M,)+(0,)*(p-1),M))
        cnt+=l*r
        for X in range(1,l+1):
            for Y in range(1,r+1):
                if gcd(X,Y)==1 and cycle(X*M,Y*M,p):
                    out.add((X*M,Y*M))
    print('small',p,cnt,out,perf_counter()-start,flush=True)
    l,r=limits(cover((0,)*p,m))
    for X in range(1,l+1):
        for Y in range(1,r+1):
            if gcd(X,Y)==1:
                for M in force(p,m,X,Y):out.add((X*M,Y*M))
    print('all',p,l,r,out,perf_counter()-start,flush=True)
    return out
if __name__=='__main__':
    assert solve(3)=={(32,60),(60,32)}
    for p in (4,5,6):solve(p)



