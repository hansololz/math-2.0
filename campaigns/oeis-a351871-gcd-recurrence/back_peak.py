"""Backward slopes over arbitrarily large odd peak scales."""
from math import gcd
def scan(m,u,depth=12,limit=100000):
    # x=A t+a, y=B t+b. Initial x=m-u, offset -1 as peak output gcd=1.
    hit=m*(m+u)
    count=0
    def go(A,a,B,b,r,D,seq):
        nonlocal count
        count+=1
        if count>limit:return 'timeout'
        if not A or not B:return None
        if len(seq)>=depth:return seq
        def child(h,H,c,R,S): # h constant or symbolic r value
            if H>m or H<0 or H==0 and c<=0 or H==m and c>0:return None
            return go(H,c,A,a,R,S,seq+(h,))
        # bounded h with positive candidate, force x=0 mod h
        for h in range(1,(m+A)//B+1,2):
            H=h*B-A;c=h*(b-h)-a
            if H<0:continue
            p=gcd(A*D,h)
            if (A*r+a)%p:continue
            q=h//p
            R=r+D*((-(A*r+a)//p*pow(A*D//p,-1,q))%q)
            S=D*q
            # require gcd(x/h,y-h)=1, at least on common progression
            if gcd(gcd((A*R+a)//h,A*S//h),gcd(B*R+b-h,B*S))>1:continue
            if gcd(hit,S)>1 and all(gcd(m*t,t+u+m)==1 for t in range(R,R+hit*S//gcd(hit,S),S)):continue
            out=child(h,H,c,R,S)
            if out:return out
        if A%B==0:
            j=A//B
            if a%j==0:
                k=b-a//j
                if k>j and j%2 and k%2==0 and gcd(k,j)==1:
                    out=child(-j,(k-j)*B,(k-j)*(a//j),r,D)
                    if out:return out
    return go(m-u,-1,u,0,1,2,()),count
if __name__=='__main__':
    for m in range(3,36,2):
        for u in range(1,m,2):
            if gcd(u,m)==1:print(m,u,scan(m,u),flush=True)

