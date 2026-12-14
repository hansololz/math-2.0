"""Check local algebra, residue table and example controls. Does not certify
infinite arguments. Only uses exact rational, polynomial and integer operations.
"""
from math import gcd
from sympy import symbols,Matrix,cancel,eye,expand,isprime
from proof_checks import scale,marks

def zero(f):
    assert cancel(f)==0,f
def equations():
    x,y,g,X,Y,S,k=symbols('x y g X Y S k',positive=True)
    z=(x+y)/g
    Z=g+(X+Y)/g
    D=x*Y-y*X
    zero(y*Z-z*Y-(g*y-D/g))
    zero((g+(X+k*x+Y+k*y)/g)-Z-k*z)
    zero(Z/z-(x*(X/x)+y*(Y/y))/(x+y)-g/z)
    zero(y*(S+x+y)-1*(y*S)-y*(x+y))
    zero(g*Z-g**2-Y-X)
    zero((g*(g*y-D/g)-g*g*y)+D)
    # In the basis (primitive slope, complementary vector), a full inverse
    # lap is upper triangular. Check the projection and translation formula.
    a,h,b,d=symbols('a h b d')
    B=Matrix([[1,h],[0,a]])
    c=Matrix([b,d])
    P=(B-a*eye(2))/(1-a)
    for C in (P*P-P,B*P-P,P*B-P,B*(eye(2)-P)-a*(eye(2)-P)):
        for item in C:zero(item)
    j,A=symbols('j A')
    # A stands for a^j, so a*A stands for a^(j+1).
    V=Matrix([X,Y])
    def power(j,A):
        return (P+A*(eye(2)-P))*V+j*P*c+((A-1)/(a-1))*(eye(2)-P)*c
    for item in power(0,1)-V:zero(item)
    for item in B*power(j,A)+c-power(j+1,a*A):zero(item)
    for item in power(j,1)-V-j*P*c:zero(item)
    # Inverse scalar maps at neighboring phases, U_{i+1}=f_i U_i f_i^-1.
    f=lambda t:g*y-t/g
    inv=lambda t:g*g*y-g*t
    u=lambda t:a*t+d
    zero(inv(f(X))-X)
    d2=f(u(inv(0)))
    zero(f(u(inv(X)))-a*X-d2)
    zero(f(d/(1-a))-d2/(1-a))
    # Anisotropic quadratic form and the large-prime elimination identity.
    A,B,C,D,E,F,i,j=symbols('A B C D E F i j')
    T=Matrix([[A,B],[C,D]])
    Q=lambda v:v.row_join(T*v).det()
    zero(Q(T*V)-(A*D-B*C)*Q(V))
    zero(D*(A*i+B*j+E)-B*(C*i+D*j+F)-((A*D-B*C)*i+D*E-B*F))
    print('symbolic determinant, reset, shift, ratio, projection, power, conjugacy, lattice identities passed')

def examples():
    # A primitive slope lap [1,1,2] with prescribed labels [1,3,3].
    # Only an algebraic control. No assumption of actual gcd feasibility.
    for r in range(3):
        slopes=[1,1,2]*2
        labels=[1,3,3]*2
        v=Matrix(slopes[r:r+2])
        T=eye(3)
        for g in labels[r:r+3]:
            T=T*Matrix([[-1,g,-g*g],[1,0,0],[0,0,1]])
        A=T[:2,:2];c=T[:2,2];a=A.det()
        assert A*v==v and a==-9
        d=v.row_join(c).det()
        P=(A-a*eye(2))/(1-a)
        assert P*c!=Matrix([0,0])
        print('phase',r,'a',a,'d',d,'stationary',d/(1-a))
        seen=0
        for p in range(5,32):
            if not isprime(p) or (a*(a-1))%p==0:continue
            order=next(i for i in range(1,p) if a**i%p==1)
            B=T**order
            assert (B[:2,:2]-eye(2))%p==Matrix.zeros(2)
            if not any(B[:2,2]%p):continue
            assert ((1-a)*B[:2,2]-order*(A-a*eye(2))*c)%p==Matrix.zeros(2,1)
            for t in range(p):
                Z=Matrix([t*v[0],t*v[1],1])
                hits=0
                for _ in range(p):
                    hits+=int(Z[0]%p==Z[1]%p==0)
                    Z=B*Z%p
                assert hits==1
            seen+=1
        assert seen>=3
    print('modular translations checked')
    for t,(a,b,c,d) in enumerate([(10,13641,11,-6159),(5,358,7,-361),(1,403768,8,-370330)]):
        assert (a*t+b)%3==(c*t+d)%3==0
    print('three-residue obstruction checked')

if __name__=='__main__':
    assert __debug__
    equations()
    examples()
    scale()
    marks()
