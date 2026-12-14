"""Exact finite audit of the tuple injection, varying the chosen prime freely."""
from math import gcd,lcm,prod
from sympy import primerange
def test(B,K,H,k):
    R=1
    for p in primerange(2,B+1):
        a=p
        while a<=K:a*=p
        R*=a
    P=set(primerange(K+1,H+k*(K+1)+1))
    table={}
    def visit(n,s,m,a,b):
        if len(a)==k:
            r=n%R
            key=(r,a)
            assert table.setdefault(key,(b,n%m))==(b,n%m)
            assert m==prod(a)
            return 1
        h=gcd(n+s,m)
        u=gcd(n+s,R)
        z=0
        for q in range(1,K+1):
            p,rem=divmod(n+s,q)
            if rem or p not in P:continue
            t,left=divmod(q,u*h)
            assert left==0 and gcd(t,R)==1 and m*t==lcm(m,q//u)
            z+=visit(n,s+q+1,m*t,a+(t,),b+(q,))
        return z
    z=sum(visit(n,0,1,(),()) for n in range(2,H+1))
    print(B,K,H,k,R,z,len(table),flush=True)
    assert z>len(table)>0
if __name__=='__main__':
    for B in (1,2,3,5):
        test(B,12,50000,3)
