"""Exact controls for OEIS A087597. No network calls."""
from math import isqrt
from random import Random
from itertools import product
from collections import Counter

def digit_diff(m):
    d = str(m)
    return int('0'+''.join(str(abs(int(x)-int(y))) for x,y in zip(d,d[1:])))

def sq(n):
    return n>=0 and isqrt(n)**2==n

def eval_poly(u,x):
    s=0
    for c in reversed(u):
        s=s*x+c
    return s

def square(u):
    c=[0]*(2*len(u)-1)
    for j,s in enumerate(u):
        for k,t in enumerate(u):
            c[j+k]+=s*t
    return c

def remainder(z,below):
    """Long division by 9. Negative remaining part borrows one unit."""
    return 9 if z%9==0 and below<0 else z%9

def transition(n,p,r):
    # Nine times a decimal word has signed boundary digits.
    # If l is the lower adjoining digit, the next one is (l-n)%10.
    # Once the word stabilizes, the remaining carry is zero.
    assert (p+n-r)%9==0 and 0<=r<=9 and 0<=p<=9
    x=n
    l=r
    pos=1
    total=0
    while x:
        digit=(l-x)%10
        step=l-digit
        total+=abs(step)*pos
        x=(x-step)//10
        l=digit
        pos*=10
        if pos>1000*(abs(n)+1):
            raise ArithmeticError((n,p,r))
    assert l==p, (l,p,n,r)
    return total

def tail(b):
    n=(b*b-9)//8
    r=remainder(-n,n)
    m=(r*10**(len(str(abs(n)))+2)+n)//9
    return digit_diff(m) if r else int("0"+"".join(str(abs(int(u)-int(w))) for u,w in zip("0"+str(m),str(m))))

def coefficients(A):
    """Return coefficients of 10 D((A(X)^2-9)/72), in ascending order."""
    assert A[0]%2 and all(a%4==0 for a in A[1:]) and sum(A)%3==0
    q=square(A)
    q[0]-=9
    assert all(i%8==0 for i in q)
    q=[i//8 for i in q]
    assert str(q[-1]).rstrip('0') in ('2','5','8')
    v=[10*tail(A[0])]
    acc=q[0]
    sign=acc
    for n in q[1:-1]:
        r=remainder(-acc,sign)
        acc+=n
        if n:sign=n
        p=remainder(-acc,sign)
        # p is the digit repeated immediately above this block
        v.append(transition(n,p,r))
    return v

def direct(A,s):
    x=10**s
    root=eval_poly(A,x)
    assert root%6==3
    m=(root**2-9)//72
    return 10*digit_diff(m)

def root_if_square(A):
    v=coefficients(A)
    c=[4*n//5 for n in v]
    assert all(n%5==0 for n in v)
    c[0]+=1
    if not sq(c[0]):return
    y=[isqrt(c[0])]
    for j in range(1,len(A)-1):
        t=c[j]-sum(y[k]*y[j-k] for k in range(1,j))
        if t%(2*y[0]):return
        y.append(t//(2*y[0]))
    if square(y)==c[:-1] and c[-1]==0:return y

def control():
    assert digit_diff(371)==46 and digit_diff(171)==66 and digit_diff(1001)==101
    assert [n for n in range(1000) if sq(8*n+1) and sq(8*digit_diff(n)+1)]==[0,1,3,6,10,21,28,36,45,55,66,78,105,171,465,528,561,666]
    rnd=Random(87597)
    for i in range(1500):
        d=rnd.randint(2,12)
        a=rnd.choice([4,8,20,40,80,200,400,800,2000,4000,8000])
        A=[rnd.randrange(-999,1001,2)]+[rnd.choice([0,20*rnd.randint(-100,100)]) for _ in range(d-1)]+[a]
        A[0]+=2*(sum(A)%3)
        v=coefficients(A)
        for s in [12,19]:
            assert direct(A,s)==eval_poly(v,10**s),(A,v,s)
    print('passed direct decimal controls, 0..999 and 1500 profiles at widths 12,19')

if __name__=='__main__':
    control()
