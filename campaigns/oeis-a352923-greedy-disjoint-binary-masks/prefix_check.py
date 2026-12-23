"""Verify prefix.txt using Python integer arithmetic. No optimizer or math library."""
from pathlib import Path

U=1<<100
def up(a,b):return (a+b-1)//b

def log_interval(a,b):
    # U times natural log(a/b) in [lo,hi] for 1 <= a/b <= 2.
    assert b<=a<=2*b and b>0
    y=(a-b)*U//(a+b)
    z=up((a-b)*U,a+b)
    # atanh series through power 55. Remaining terms after doubling
    # sum to at most 2*(1/3)^57/(1-1/9) < 3/3^57.
    p,q=y,z
    lo=hi=0
    for i in range(1,56,2):
        lo+=2*p//i
        hi+=up(2*q,i)
        p=p*y*y//(U*U)
        q=up(q*z*z,U*U)
    return lo,hi+up(3*U,3**57)

L,H=log_interval(2,1)
assert 0<L<=H<U

def log2upper(a,b):
    # U times log2(a/b), rounded outwards on the upper side.
    assert a>=b>0
    k=a.bit_length()-b.bit_length()
    if b<<k>a:k-=1
    return k*U+up(log_interval(a,b<<k)[1]*U,L)

def power(a,b):
    # U times 2^(a/b), rounded in both directions.
    assert a>=0 and b>0
    k,r=divmod(a,b)
    assert k<=100
    x,y=r*L//b,up(r*H,b)
    assert 0<=x<=y<=U
    p=q=lo=hi=U
    fac=1
    for j in range(1,27):
        p=p*x//(U*j)
        q=up(q*y,U*j)
        lo+=p
        hi+=q
        fac*=j
    # For z <= 1 the omitted part of exp(z) is at most 2/27!.
    return lo<<k,(hi+up(2*U,fac*27))<<k

def check():
    src=Path(__file__).with_name('prefix.txt').read_text(encoding='ascii').splitlines()
    T,Q=map(int,src[0].split())
    assert Q>0 and T>0
    a=b=0
    used=[0]*4
    for lineno,line in enumerate(src[1:],2):
        i,A,B,k=map(int,line.split())
        assert 0<i<=T and 0<=k<4 and A>a and B>=b and 0<B<A<2*Q
        j=i*i
        D=2*T*T
        entropy=j*log2upper(D,j)+(D-j)*log2upper(D,D-j)
        assert (A-a)*entropy<=(B-b)*U*D,('slope',lineno)
        r,s=power(B,A)
        u,v=power(Q,A)
        assert U+(U>>30)<r<=s<2*U and 3*U//2<u<=v<2**31*U
        assert r*u>2*U**2
        # r/U <= R <= s/U, u/U <= nu <= v/U. LAMBDA=(D+j)/j.
        l=D+j
        assert l<2**30*j
        if k==0:
            ok=r*u*j>l*U**2+j*(U**2>>64)
        if k==1:
            ok=(r**3*u*u+2*r*u*U**3)*j*j>(l+j)*(l+2*j)*U**5+j*j*(U**5>>64)
        if k==2:
            ok=(r**3*u*u+r*u*U**3-2*s*s*v*U**2)*j*j>(l*l-j*j)*U**5+j*j*(U**5>>64)
        if k==3:
            ok=(r**4*u*u+(r*U+r*r)*u*U**3-2*s**3*v*U**2)*j*j > (
                (l-j)*(l+2*j)*U+s*(l+j)*j)*U**5+j*j*(U**6>>64)
        assert ok,('growth',lineno,k)
        used[k]+=1
        a,b=A,B
    assert len(src)-1<=16384 and 100000*(a-b)>35803*Q
    print('checked',len(src)-1,'lines',used)
    print('last',a,b,Q)
    print('500*(a-b)-179*Q',500*(a-b)-179*Q)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    check()
