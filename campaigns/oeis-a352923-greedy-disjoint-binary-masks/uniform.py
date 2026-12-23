"""Integer certificate for the projected diagonal bound, including arbitrary masks.
Run without -O. All logs used for verification have integer interval bounds.
"""
from math import comb
from prefix_check import U,up,log2upper
import sys
P=4459
R=12500
D0=2048
K0=3200

def step(d,v):
    # Independent small check via edge counting in every rank.
    import fractions
    s=fractions.Fraction(1)
    left=v
    for r in range(d+1):
        m=min(left,comb(d,r))
        s+=fractions.Fraction(m*(d-r),r+1)
        left-=m
        if not left:break
    assert not left
    return 2*v+int(s)

def small(k):
    t=P*k//R
    if not t:return 0
    d=k-t+1
    a,b,r=1,d,1
    v=2
    while d<k:
        while v>=a+b:
            assert r<d
            a+=b
            b=b*(d-r)//(r+1)
            r+=1
        assert a<=v<a+b
        w=2*v+a+b+(v-a)*(d-r)//(r+1)
        if k<=60:
            assert a==sum(comb(d,j) for j in range(r)) and b==comb(d,r)
            assert w==step(d,v)
        v=w
        c=b*r//(d-r+1)
        a,b=2*a-c,b+c
        d+=1
    return v

def finite():
    assert (R-P)*K0>=D0*R
    print('diagonal interpolation, independent Fraction check through 60')
    worst=0;where=0
    for k in range(2,K0):
        v=small(k)
        assert 2*v<1<<k,(k,v)
        ratio=2000000*v//(1<<k)
        if ratio>worst:worst,where=ratio,k
        if k in (3,5,32,100,300,600,900,1600,2400,K0-1):
            print('k',k,'t cutoff',P*k//R,'final size in ppm of target',ratio)
    print('all k 2 through',K0-1,'passed, peak ppm',worst,'at',where)

def lines(T=65536,emit=None):
    # a,b,c are scaled by Q. Start with the constant -1/16.
    Q=1<<64
    a=b=0;c=-Q//16
    d=2*T*T
    count=0
    bonus=0
    for i in range(1,T+1):
        j=i*i
        g=log2upper(d+j,j)
        h=up(j*log2upper(d,j)+(d-j)*log2upper(d,d-j),d)
        assert 2*j<=d and g>h
        A=((Q+b)*U-a*h)//(g-h)
        if A<=a:continue
        B=b+up((A-a)*h,U)
        gain=2 if 32*j>=d and 8*j<=3*d else 0
        C=c+gain*(A-a)
        assert 0<=a<A and 0<=b<=B
        assert A*g<=(Q+B)*U
        assert (A-a)*h<=(B-b)*U
        assert 2*C+A<=2*B*D0,('end',i,A,B,C)
        if emit is not None:emit(i,A,B,C)
        count+=1
        bonus+=bool(gain)
        a,b,c=A,B,C
    print('scale',Q,'grid',T,'lines',count,'improved',bonus)
    print('A B C scaled',a,b,c)
    assert (a-b)*R>P*Q
    assert 8*a<5*(Q+c)
    print('last slope times 10^10 rounded down',(a-b)*10**10//Q)
    print('additive margin times 10^6 rounded down',(5*(Q+c)-8*a)*10**6//(5*Q))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required')
    if len(sys.argv)<2 or sys.argv[1]=='finite':finite()
    if len(sys.argv)<2 or sys.argv[1]=='lines':lines()
