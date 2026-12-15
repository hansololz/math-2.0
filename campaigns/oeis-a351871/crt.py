from classify import cycle,divs
from boxes import cover,gcd
from small import small
from time import perf_counter

def search(G,t,m,X,Y):
    p=len(G)
    def rec(k,A,B,U,V,Q,r,R=0,S=1):
        # r is a lower bound on M
        # Enclose the remainder of the normalized sequence
        a,b=A*r,B*r
        c,d=a+U,b+V
        q=Q*r
        for i in range(k,p):
            g=G[i]
            if g:
                a,b,c,d,q=b*g,a+b,d*g,c+d+g*g*(q//r),q*g
            else:
                bound=min(c+d+q*t, max(min(c,d)*t,c+d)+t*t*(q//r))
                a,b,c,d,q=b*t,0,d*t,bound,q*t
        if not (a<=X*q<=c and b<=Y*q<=d):return
        if k==p-2:
            lim=X+(B*r+V)//(Q*r)
            lim=lim//(Y-1) if Y>1 else lim*(X+1)
            for h in ([G[-1]] if G[-1] else range(max(t,X//Y+1),lim+1)):
                den=(h*Y-X)*Q-B
                if den<=0:continue
                M,s=divmod(V+Q*h*h,den)
                if not s and M>=max(r,h) and X*M%h==0 and cycle(X*M,Y*M,p):yield M
            return
        if k==p-3:
            # Last two gcds h,j in reverse order
            q=Q*r
            T=(A+B)*r+U+V
            u=G[k] or t
            # x_(p-1)/M <= 1+T/(u*q)
            lim=X+1+T//(u*q)
            lim=lim//(Y-1) if Y>1 else lim*(X+1)
            fallback=False
            for h in ([G[-1]] if G[-1] else range(max(t,X//Y+1),lim+1)):
                H=h*Y-X
                if H<=0:continue
                Z=H*V+B*h*h
                if G[-2]:
                    choices=[G[-2]]
                elif X>1:
                    choices=range(t,((B*r+V)//q+H)//(X-1)+1)
                else:
                    choices=divs(Z)
                for j in choices:
                    if Z%j or (not G[-2] and j<t):continue
                    den=(j*X-H)*Q-B
                    num=V+(j*j-h*h)*Q
                    if not den:
                        if not num:fallback=True
                        continue
                    M,s=divmod(num,den)
                    if not s and M>=max(r,h,j) and X*M%h==0 and cycle(X*M,Y*M,p):yield M
            if not fallback:return
        z,s=divmod(abs(A*V-B*U),Q)
        if s:return
        if not z:
            d=gcd(A,B)
            yield from rec(k+1,A*B,d*A,A*V,d*U+A*Q*((A+B)//d),A*Q,r,R,S)
            return
        for g in ([G[k]] if G[k] else divs(z)):
            if not G[k] and g<t:continue
            if z%g or U%gcd(A,g*Q) or V%gcd(B,g*Q):continue
            m0,s0=R,S
            for a0,u0 in ((A,U),(B,V)):
                # M=m0+s0*j
                h=gcd(a0*s0,g*Q)
                rhs=-a0*m0-u0
                if rhs%h:break
                modulus=g*Q//h
                m0+=s0*((rhs//h*pow(a0*s0//h,-1,modulus))%modulus)
                s0*=modulus
            else:
                lo=max(r,g)
                low=lo+(m0-lo)%s0
                yield from rec(k+1,g*B,A+B,g*V,U+V+Q*g*g,g*Q,low,m0,s0)
    yield from rec(1,Y,1,0,X+Y,1,m)
def large(p,m):
    start=perf_counter()
    out=set()
    for (l,r),G,t in cover((0,)*p,m):
        for X in range(1,l+1):
            for Y in range(1,r+1):
                if gcd(X,Y)>1:continue
                for M in search(G,t,m,X,Y):out.add((M*X,M*Y))
    print(p,m,out,perf_counter()-start,flush=True)
    return out
if __name__=='__main__':
    for p,m in [(4,20),(5,40),(6,100),(7,1000)]:large(p,m)
