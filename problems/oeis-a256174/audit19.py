"""Second small-exponent certificate at 19. No calls to cert19."""
import os
from math import gcd, isqrt
from time import monotonic
from audit5 import isprime
from cofactor import table
from three_fast import test

def check_large(N):
    # Reconstruct the known part of the order from independent prime powers.
    D=1
    for r in (2,5,1999,65991151,6620805277043):
        assert isprime(r)
        assert (N-1)%r==0
        assert gcd(N,pow(2,(N-1)//r,N)-1)==1
        D*=r
        t=(N-1)//r
        while not t%r:
            D*=r
            t//=r
    assert pow(2,N-1,N)==1 and (N-1)%D==0
    # Any proper factor and cofactor are both 1 mod D. Enumerate
    # products a*b instead of possible sums a+b, using a weaker cap.
    H=(N-1)//D
    cap=H//D
    assert cap<=10**34
    modulus=11*13*17*19
    ok={x*x%modulus for x in range(modulus)}
    count=0
    for z in range(cap//D+2):
        v=cap-z
        if v<=0:break
        u=H-v*D
        if u>cap+1:break
        # u=a+b <= ab+1 <= cap+1
        disc=u*u-4*v
        if disc>=0 and disc%modulus in ok:
            count+=1
            assert isqrt(disc)**2!=disc
    print('Prime via order and nonsquares',D,count,flush=True)

def direct(P,m,a,b):
    # Unrestricted recursion with fixed parity budgets and right multiplication.
    stack=[(a,b,1,0,0,1)]
    n=0
    while stack:
        x,y,u,v,r,s=stack.pop()
        for j in range(1,x+1):
            h,k,l,d=(u*j+v*m)%P,u*m%P,(r*j+s*m)%P,r*m%P
            assert h and (h-k)%P and (h+k)%P and (h-l)%P and (h+l)%P
            stack.append((y,x-j,h,k,l,d))
            n+=1
    return n

def exhaustive(P,m,stop):
    # Every positive list of sum <= m-1 by prefix extension.
    stack=[(1,0,0,1,0)]
    n=0
    while stack:
        x,y,z,w,t=stack.pop()
        if t:
            assert all(v%P for v in [x,x-y,x+y,x-z,x+z])
            n+=1
        if not n%1024 and monotonic()>stop:raise TimeoutError('mass')
        for i in range(1,m-t):
            stack.append((x*i+m*y,m*x,z*i+m*w,m*z,t+i))
    assert n==2**(m-1)-1
    return n

def main():
    assert __debug__
    t=monotonic()
    stop=t+int(os.getenv('BF_SEC','60'))
    for signed,m in [(67,7),(-27,15),(30,5),(-7,15),(6,25)]:
        if monotonic()>stop: raise TimeoutError('unfinished')
        q=19**abs(signed)
        b=q*4-int(signed<0)
        p,r=divmod(2*b+1-4*q,m)
        assert not r and 4*q*m*p==b*(b+1)
        if signed==67:check_large(p)
        else:assert isprime(p)
        if abs(signed)>=27:
            a,c=1,1
            for _ in range(2*m-2):a,c=a+m*c,m*a
            assert p>a
        else:
            sg=1 if signed>0 else -1
            spec=table(4,sg)[19]
            assert len(spec)==4
            assert all(sum(w)>=4 and all(j*q%p for j in w) for _,w in spec)
            if signed==-7:
                assert 2*b-2-4*q<m*p
                print('All small weights',exhaustive(p,m,stop),flush=True)
            if signed==6:
                for typ,w in spec:
                    if typ=='I':
                        assert sorted(w)==[1,3]
                        assert b-3*q<=7*p and b-q<=19*p
                    else:
                        c,trail=test(19,6,1,typ,w,seconds=stop-monotonic(),cofactor=4)
                        assert not trail and not c['limit'] and not c['prec'] and not c['front']
                print('Ordered strings',direct(p,m,18,6),direct(p,m,6,18),flush=True)
        print('Checked',signed,flush=True)
    print('Completed independent opposite-factors audit',round(monotonic()-t,3))
