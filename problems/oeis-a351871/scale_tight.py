"""All scales exclusion of small reduced peak denominators."""
from math import gcd
from time import perf_counter
def test(m,u,cut=0,cap=500000,depth=150):
    hit=m*(m+u)
    count=0;levels=0;checked=0;largest=0
    def go(A,a,B,b,r,D,level,rules):
        nonlocal count,levels,largest,checked
        count+=1;levels=max(levels,level)
        if count>cap or level>depth:raise TimeoutError(('limit',m,u,level,count,checked))
        # A possible prime factor must divide hit and be attainable on this progression.
        reach=hit
        while True:
            rem=gcd(reach,D)
            if rem==1:break
            reach//=rem
        if reach==1 and gcd(hit,r+m+u)==1:return
        for p,q,v,w,h0 in rules:
            if gcd(gcd((p*r+q)//h0,p*D//h0),gcd(v*r+w,v*D))>1:return
        T=abs(a)+4*m*(abs(b)+4*m)+1
        if not A:T=max(T,(a*a//4+a+1-b)//B+1)
        if not B:T=max(T,b*b+abs(a)+1)
        if r<T:
            n=(T-r+D-1)//D
            
            largest=max(largest,m*(r+(n-1)*D))
            checked+=n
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
            go(H,c,A,a,R,S,level+1,rules+[(A,a,B,b-h,h)])
        if A%B==0:
            j=A//B
            if a%j==0:
                k=b-a//j
                if k>j and j%2 and k%2==0 and gcd(k,j)==1 and (k-j)*B<=m:
                    go((k-j)*B,(k-j)*(a//j),A,a,r,D,level+1,rules)
    go(m-u,-1,u,0,(cut//m+1)|1,2,0,[(m-u,-1,u,0,1)])
    return count,levels,checked,largest
if __name__=='__main__':
    import sys

    start=perf_counter()
    for m in range(3,int(sys.argv[1])+1,2):
        for u in range(1,m,2):
            if gcd(m,u)==1:
                try:print(m,u,*test(m,u,cut=1000000),round(perf_counter()-start,3),flush=True)
                except TimeoutError as e:print('undecided',e,flush=True)

