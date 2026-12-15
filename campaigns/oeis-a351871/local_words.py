"""Finite local criterion for repetitions of a fixed label word.
Only small inputs. Trial factoring and a bounded residue enumeration.
"""
from math import gcd,prod,isqrt

def primes(n):
    assert n>0
    d=2
    while d*d<=n:
        if n%d==0:
            yield d
            while n%d==0:n//=d
        d+=1
    if n>1:yield n

def lap(w):
    a,b,c,d,e,f=1,0,0,1,0,0
    for g in reversed(w):
        a,b,c,d,e,f=g*c-a,g*d-b,a,b,g*f-g*g-e,e
    return a,b,c,d,e,f

def bad(w):
    a,b,c,d,e,f=lap(w)
    assert abs(a*d-b*c)==prod(w)
    disc=(a-d)**2+4*b*c
    assert isqrt(disc)**2!=disc
    D=(1-a)*(1-d)-b*c
    x,y=(1-d)*e+b*f,c*e+(1-a)*f
    init=x,y
    S=set(primes(abs(D)*prod(w)))
    for g in reversed(w):
        S.update(primes(gcd(x,y)))
        x,y=g*y-x-g*g*D,x
    assert (x,y)==init
    return sorted(S)

def survive(w,p,limit=2000000):
    m=p
    for g in w:
        h=p
        while g*p%h==0 and h<=p*g:
            m=max(m,h)
            h*=p
    if m*m>limit:raise TimeoutError((p,m))
    def step(i):
        x,y=divmod(i,m)
        for g in reversed(w):
            x,y=(g*y-x-g*g)%m,x
            if gcd(m,x,y)!=gcd(m,g):return -1
        return x*m+y
    seen=set()
    best=0
    for i in range(m*m):
        path=set()
        while i!=-1 and i not in seen:
            if i in path:return m,True
            path.add(i)
            i=step(i)
        seen.update(path)
        best=max(best,len(path))
    return m,False

if __name__=='__main__':
    from cap_language import words
    for g in (2,20):
        for w in words(g):
            print('word',g,''.join(map(str,w)),lap(w),bad(w))
            for p in bad(w):
                try:print('prime',p,survive(w,p))
                except TimeoutError as ex:print('skipped',ex)
