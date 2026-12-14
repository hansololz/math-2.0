"""All scales exclusion of small reduced peak denominators."""
from math import gcd
from time import perf_counter
def test(m,u,cut=1000000,cap=500000,depth=150):
    hit=m*(m+u)
    count=0;levels=0;checked=0;largest=0
    def finite(t):
        nonlocal checked,largest
        M=m*t
        if M<=cut:return
        if gcd(M,t+m+u)==1:return
        checked+=1
        largest=max(largest,M)
        a,b=u*t,M
        for i in range(2000):
            g=gcd(a,b)
            a,b=b,g+(a+b)//g
            if b>M:return
        raise ArithmeticError((m,u,t))
    def go(A,a,B,b,r,D,level):
        nonlocal count,levels
        count+=1;levels=max(levels,level)
        if count>cap or level>depth:raise TimeoutError(('limit',m,u,level,count,checked))
        if all(gcd(m*t,t+m+u)==1 for t in range(r,r+D*(hit//gcd(hit,D)),D)):return
        T=abs(a)+4*m*(abs(b)+4*m)+1
        if not A:T=max(T,a*a+abs(b)+a+2)
        if not B:T=max(T,b*b+abs(a)+1)
        if r<T:
            n=(T-r+D-1)//D
            if n>50000:raise TimeoutError(('many',m,u,level,count,n,A,a,B,b,r,D))
            for t in range(r,T,D):finite(t)
            r+=n*D
        if not A or not B:return
        for h in range(1,(m+A)//B+1,2):
            H=h*B-A;c=h*(b-h)-a
            if H<0 or H==0 and c<=0 or H==m and c>0:continue
            d=gcd(A*D,h)
            if (A*r+a)%d:continue
            q=h//d
            R=r+D*((-(A*r+a)//d*pow(A*D//d,-1,q))%q)
            S=D*q
            if gcd(gcd((A*R+a)//h,A*S//h),gcd(B*R+b-h,B*S))>1:continue
            go(H,c,A,a,R,S,level+1)
        if A%B==0:
            j=A//B
            if a%j==0:
                k=b-a//j
                if k>j and j%2 and k%2==0 and gcd(k,j)==1 and (k-j)*B<=m:
                    go((k-j)*B,(k-j)*(a//j),A,a,r,D,level+1)
    go(m-u,-1,u,0,(cut//m+1)|1,2,0)
    return count,levels,checked,largest
if __name__=='__main__':
    import sys
    start=perf_counter()
    for m in range(3,int(sys.argv[1])+1,2):
        for u in range(1,m,2):
            if gcd(m,u)==1:
                try:print(m,u,*test(m,u),round(perf_counter()-start,3),flush=True)
                except TimeoutError as e:print('undecided',e,flush=True)

