"""Independent checks of local proof steps only, not a proof of A351871."""
from math import gcd
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from z3 import Reals, SolverFor, unsat
from sympy import Matrix, symbols, expand, eye

def inequality(name, hypotheses, conclusion):
    s=SolverFor("QF_NRA")
    s.set(timeout=20000)
    s.add(*hypotheses)
    s.add(~conclusion)
    r=s.check()
    print(name,r,flush=True)
    assert r==unsat

def scale():
    m,h,k,t,b,L,x,j=Reals('m h k t b L x j')
    inequality('nonunit distinct update below maximum',
               [h>=3,L>=3*h], h*h+2*L-2*h<h*L)
    base=[m>=3,b>=0,t>4*m*(b+4*m),h+k>=t-b,h>0,k>0]
    inequality('small factor',base+[h>4*m,k>4*m],h*k>2*m*t)
    inequality('large factor yields small quotient',base+[h>k,x<=m*t,x==j*h],j<4*m)
    inequality('maximum of predecessor sum',[k>=0,h>=0],4*h*k<=(h+k)**2)
    inequality('large-gcd majorant',[h>=6,L>=6*h],6*h*h+6*L<=36*h+L*h)
    inequality('general update upper bound',[x>=1,L>=1, h>=1, h<=x+L],
               h*h+x+L<=h*(x+L+1))
    # An explicit replay of the primitive reset rise.
    t=74170469706765250130
    a,b=155*t,91*t
    for q in [t,2,1,1,2,1,1,2,1,17,2,1,5,2,1,1]:
        assert gcd(a,b)==q
        a,b=b,q+(a+b)//q
    assert (a,b)==(287*(t+6),473*(t+6))
    print('reset rise verified')

def marks():
    # For three-step blocks the labels h,k are either 1 or 3. Test quotient
    # residues at full precision modulo 3 after division by 2,3,3.
    seen=set()
    ranks={(2,0):0,(2,2):1,(0,2):2}
    for x,y in product(range(2,217,2),repeat=2):
        if gcd(gcd(x,y),12)!=2:continue
        r=ranks[x%4,y%4]
        z=2+x//2+y//2
        if z%2==0:
            assert r==1
            if gcd(gcd(y,z),12)==2:
                assert ranks[y%4,z%4]<=r
                assert 2*(3*(z-y)-4)==-(3*(y-x)-4)
            continue
        h=gcd(gcd(y,z),3)
        w=h+(y+z)//h
        k=gcd(gcd(z,w),3)
        u=k+(z+w)//k
        if gcd(gcd(w,u),12)!=2:continue
        assert ranks[w%4,u%4]<=r
        seen.add((10*(x%3)+y%3,10*(w%3)+u%3,h,k))
    wanted={(1,2,1,1),(2,1,1,3),(2,2,1,3),(10,21,1,1),(11,20,1,1),
            (12,22,1,1),(20,1,3,3),(20,2,3,3),(20,12,3,1),
            (20,20,3,1),(21,11,1,1),(22,10,1,1)}
    assert seen==wanted,(seen-wanted,wanted-seen)
    print('residue types',len(seen))
    X,Y=symbols('X Y')
    v=Matrix([X,Y,1])
    def step(d):return Matrix([[0,1,0],[F(1,d),F(1,d),d],[0,0,1]])
    q=lambda x,y:2*x*x+3*x*y-3*y*y
    x,y,_=step(1)*step(1)*step(2)*v
    assert expand(q(X+3,Y+3)+2*q(x+3,y+3))==0
    for h,k in [(1,1),(1,3),(3,1)]:
        T=step(k)*step(h)*step(2)
        delta=Matrix([[1,2,0]])*(6*T-7*eye(3))
        assert min(delta)>=0 and delta[2]>0
        A=T[:2,:2]
        if h*k==3:
            assert A.trace()==F(7,6) and A.det()==F(-1,6)
    print('symbolic block descent and growth verified')

def constants():
    # Bound tail of 1.4^i/i! at odd i>=7 using the ratio at i=7.
    p=F(7,5)
    err=F(41,10)*(4*p**5/120+p**7/5040/(1-p**2/72))
    assert err<F(4,5)
    assert sum(F(1,i*i) for i in range(1,7))+F(1,6)<F(5,3)
    assert 597**27*1301**53>1000**80
    assert 551**3*6>1000**3 and 437**3*12>1000**3
    assert 551+437<1000
    print('sieve error bound',err,'and counting constants checked')
    raw=Path('tight_scale.txt').read_bytes()
    rows=raw.decode('utf16' if raw.startswith(b'\xff\xfe') else 'utf-8-sig').splitlines()
    for m0,e in [(13,17),(17,24),(19,26),(21,32),(27,39),(31,54),(33,61),(35,65),(37,70),(39,73),(41,75),(43,87)]:
        table=[list(map(int,row.split()[:6])) for row in rows[:199] if int(row.split()[0])<=m0]
        assert [(a,b) for a,b,*_ in table]==[(m,u) for m in range(3,m0+1,2)
                                            for u in range(1,m,2) if gcd(m,u)==1]
        assert max(t[5] for t in table)<10**e
        print('tight',m0,len(table),sum(t[2] for t in table),max(t[3] for t in table),max(t[5] for t in table))

if __name__=='__main__':
    assert __debug__
    scale()
    marks()
    constants()

