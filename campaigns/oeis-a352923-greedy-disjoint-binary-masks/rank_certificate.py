"""Exact rank certificate. No sequence generation. Default CPU mode needs only Python."""
from math import log, floor
from time import perf_counter
import sys
from rank_bound import growth

# L = 2^15. With the integral estimate the finite range is 2..L-1.
L = 32768
S = 1<<30

def lower_integral():
    # alpha(j/D) >= k/P iff ((D-j)/j)^P >= (D/j)^k.
    # float provides an initial guess only. All accepted entries are checked as integers.
    D,P = 8192,8192
    total = 0
    for j in range(1,D//2+1):
        k = max(0, floor(P*log((D-j)/j)/log(D/j)))
        while not ((D-j)**P >= (j**(P-k) << (13*k))):
            k -= 1
        assert 0<=k<=P
        total += k
    print('lower sum',total,'/',P*D,flush=True)
    assert 10000*total>3505*P*D

def upper_steps(n):
    """Lower bound on the number of the first threshold from which B_1 can be reached."""
    k=1
    a=y=(S+n-1)//n
    t=1
    while k<n//2 or y<(S if n%2 else S//2):
        assert 0<=y<=S and 0<=a<=(n+1)*S
        num,den=k+1,n-k
        y+=((a+y)*num+den-1)//den
        a=((a+S)*num+den-1)//den
        k+=1
        while k<n//2 and y>S:
            num,den=k+1,n-k
            y=((y-S)*num+den-1)//den
            a=((a+S)*num+den-1)//den
            k+=1
        t+=1
    return t

def check(n,t):
    if 20*t<7*n: raise ArithmeticError((n,t))
    if n<=512 or n in (1000,2000,4096,8192,16384,32767):
        exact=len(growth(n,2))
        if t>exact:raise ArithmeticError(('unsafe',n,t,exact))

def run(lo,hi,calc=upper_steps):
    worst=(10**9,0)
    for n in range(lo,hi):
        t=calc(n)
        check(n,t)
        worst=min(worst,(20*t-7*n,n))
    print('n in',lo,hi-1,'minimum 20t-7n and index',*worst,flush=True)

if __name__=='__main__':
    start=perf_counter()
    if len(sys.argv)==1: lower_integral()
    if len(sys.argv)>1 and sys.argv[1]=='integral':
        lower_integral()
    else:
        lo,hi=map(int,sys.argv[1:3]) if len(sys.argv)>1 else (2,L)
        for j in range(lo,hi,1024):
            run(j,min(j+1024,hi))
    print('seconds',perf_counter()-start)
