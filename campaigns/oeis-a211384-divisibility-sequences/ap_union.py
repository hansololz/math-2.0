"""Effective growth from three progressions. No precomputed terms needed.
Check finite prime counts by a sieve and by trial-product gcds. Check
the arithmetic after substituting the quoted BMOR error bounds.
"""
from bisect import bisect_right
from fractions import Fraction as F
from math import factorial, gcd, isqrt, prod
from sys import argv
from time import monotonic

from memory_guard import check_memory, GIB
from wide_records import prefix

# modulus, residue, phi, even index, odd index, common factor, theta bound
ROWS = {
    'P': (4320,3713,1152,64,135,5040,F(1074,10**6)),
    'Q': (8640,3713,2304,128,135,10080,F(1074,10**6)),
    'R': (9405,5891,4320,190,99,27720,F(884,10**6))
}
M=10**6
HI=16000*M
# name, permitted progressions, start in millions, relative endpoint,
# required prime count. Where applicable, the analytic tail uses just
# the first progression of each union.
TESTS=[
    ('A','P',1200,1105,5041),
    ('B','QR',1200,1280,10081),
    ('C','QR',2650,1131,10081),
    ('D','QR',2650,1220,10081),
    ('E','R',3070,1370,11500),
    ('F','R',8400,1350,27721)
]


def basic():
    a=prefix(190)
    for name,(q,b,phi,d,e,g,c) in ROWS.items():
        assert gcd(q,b)==1 and q==d//2*e
        assert sum(gcd(j,q)==1 for j in range(q))==phi
        assert (2*b-2)%d==(2*b-1)%e==0
        assert gcd(a[d],a[e])==g
        print(name,d,a[d],e,a[e],g)
    # The tail of the series beginning at 1/8! has ratio at most 1/9.
    s=sum(F(1,factorial(i)) for i in range(8))
    L,U=F(2718,1000),F(2719,1000)
    assert L<s and s+F(9,8*factorial(8))<U
    assert 126000**2<HI and 630000**2<4*10**11
    assert F(137,100)<F(6,5)**2 and 137*HI<100*L**24
    assert U**267 < (4*10**11)**10 and 137*4*10**11<100*L**28
    assert U**67 < (4*10**14)**2 and 120*4*10**14<100*L**34
    for name,group,lo,u,h in TESTS:
        assert all(ROWS[ch][5]+1>=h for ch in group)
        phi,_,_,_,c=ROWS[group[0]][2:]
        s=F(u,1000)
        # b_theta <= 1.82 at both ends until the upper endpoint hits 10^12.
        x=HI
        short=F(x,24)*((s-1)/phi-F(182,100)*F(22,10)/126000)
        assert short>h
        # Theorem 1.2 at both endpoints for x>=4*10^11, except for C
        # which uses the square root estimate at x and stops at 10^12.
        x=4*10**11
        rhs=c/F(267,10)
        lhs=F(182,100)/630000 if name=='C' else rhs
        long=F(x,28)*((s-1)/phi-lhs-s*rhs)
        assert long>h
        print(name,'lower bounds beyond sieve',int(short),int(long))
    for name,s,h in [('P',F(1077,1000),5041),('Q',F(11605,10000),10081)]:
        phi,_,_,g,c=ROWS[name][2:]
        large=F(4*10**14,34)*((s-1)/phi-(1+s)*c/F(67,2))
        assert g+1>=h and large>h
        print(name,'large x lower bound',int(large))
    assert 4*10770*11605<5*10**8 and 4*1105*1131<5*10**6
    assert 2210*1200*M//1000-2>=2650*M and 2210*2650*M//1000<10**12
    assert 5041*10081>7**9
    for p,r,names,k in ((7,13,'BB',8),(13,5,'AAD',17),(17,73,'BBB',7),(19,11,'BEF',13)):
        start=1200*M
        ratio=F(1)
        factor=1
        for letter in names:
            name,_,lo,u,h=TESTS[ord(letter)-65]
            assert name==letter and start>=lo*M
            start=2*(u*start//1000)
            ratio*=F(2*u,1000)
            factor*=h
        assert ratio<=p and r**(k-1)<factor<=r**k
        print(p,names,ratio,factor,'minimum gap',k,flush=True)


def sieve(q,b,high):
    x=1200*M
    i=(x-b)//q+1
    n=(high-b)//q+1-i
    yes=bytearray([1])*n
    N=isqrt(high)
    small=bytearray([1])*(N+1)
    for p in range(2,N+1):
        if not small[p]:
            continue
        if p*p<=N:
            small[p*p::p]=bytes((N-p*p)//p+1)
        if q%p:
            j=-(i+b*pow(q,-1,p))%p
            if j<n:
                yes[j::p]=bytes((n-j-1)//p+1)
    return [q*(i+j)+b for j,v in enumerate(yes) if v]


def finite():
    start=monotonic()
    check_memory(GIB)
    limit=137*HI//100
    # Trial division to generate the test product, separate from sieve().
    divisors=[]
    for p in range(2,isqrt(limit)+1):
        if all(p%r for r in range(2,isqrt(p)+1)):
            divisors.append(p)
    test=prod(divisors)
    ps={}
    for name,(q,b,phi,d,e,g,c) in ROWS.items():
        top=HI*max(u for _,chars,_,u,_ in TESTS if name in chars)//1000
        values=sieve(q,b,top)
        # Nothing about the completeness of the sieve enters this check.
        assert 1200*M<values[0]<=values[-1]<=limit
        assert all(x<y for x,y in zip(values,values[1:]))
        for i in range(0,len(values),20000):
            check_memory(GIB)
            assert all(t%q==b and (2*t-2)%d==(2*t-1)%e==0 and gcd(t,test)==1
                       for t in values[i:i+20000])
        ps[name]=values
        print(name,'primes certified',len(values),'seconds',round(monotonic()-start,2),flush=True)
    for name,chars,lo,u,h in TESTS:
        check_memory(GIB)
        a=sorted(set().union(*(ps[ch] for ch in chars)))
        low=lo*M
        i=bisect_right(a,low)
        j=i
        x=low
        best=len(a),0
        while x<=HI:
            while j<len(a) and a[j]*1000<=u*x:
                j+=1
            best=min(best,(j-i,x))
            x=a[i]
            i+=1
        assert best[0]>=h
        blocks=0
        common=len(a)
        while low<=HI:
            high=min(HI,low+low//2000)
            count=bisect_right(a,low*u//1000)-bisect_right(a,high)
            assert count>=h
            common=min(common,count)
            low=high+1
            blocks+=1
        print(name,'event minimum',best,'common minimum',common,'blocks',blocks,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1:] in ([],['short'])
    basic()
    if len(argv)==1:
        finite()
