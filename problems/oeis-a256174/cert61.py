"""Small direct checks on four exceptional signed exponents of base 61."""
from math import prod
from functools import cache
from sympy import factorint


@cache
def certify(n):
    # Pocklington with a single full-order witness, factoring all of n-1.
    if n<10000:
        return n>=2 and not any(n%i==0 for i in range(2,n))
    factors={int(t):int(e) for t,e in factorint(n-1).items()}
    assert all(t>=2 and e>=1 and certify(t) for t,e in factors.items())
    assert prod(t**e for t,e in factors.items())==n-1
    for a in range(2,500):
        if pow(a,n-1,n)==1 and all(pow(a,(n-1)//t,n)!=1 for t in factors):
            print('Order',n,a,sorted(factors.items()),flush=True)
            return True
    raise ValueError(('missing witness',n))


def check_small_mass(P,m):
    count=0
    top=0
    # Check every string of positive digits with sum at most eight, including
    # all the strings that would not fit the endpoint constraints.
    def visit(a,b,c,d,total):
        nonlocal count,top
        if total:
            count+=1
            for x in (a,a-b,a+b,a-c,a+c):
                assert x%P
                top=max(top,abs(x))
        for j in range(1,9-total):
            visit(a*j+b*m,a*m,c*j+d*m,c*m,total+j)
    visit(1,0,0,1,0)
    assert count==255
    return count,top


def main():
    assert __debug__
    for r,m in [(6,5),(10,5),(-5,3),(-7,9)]:
        q=61**abs(r)
        R=4*q+(1 if r>0 else -1)
        P,v=divmod(R,m)
        assert not v and R==m*P and certify(P)
        b=min(R,4*q)
        assert R in (b,b+1)
        print('Input',r,b,m,P,flush=True)
        if r!=-7:
            assert P>(2*m)**(2*(m-1))
        else:
            assert P==1396774593787 and q%P and m==9
            assert 2*(b-1)-4*q<9*P and 18**8<P
            assert (b*(b+1)//P)%P==9
            print('Mass test',check_small_mass(P,m),flush=True)
    print('Completed exceptional bases')
