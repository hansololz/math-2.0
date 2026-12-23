"""Finite inequalities for the bound on the forced sum at every ideal cut."""
from uniform import P,R,lines,step

def small(k):
    T=P*k//R
    d=k-T
    a,b,r=1,d,1
    v=2
    for q in reversed(range(T)):
        assert d==k-q-1
        while a+b<=v:
            assert r<d
            a+=b;b=b*(d-r)//(r+1);r+=1
        assert a<=v<a+b
        w=2*v+a+b+(v-a)*(d-r)//(r+1)
        if k<=60:assert w==step(d,v)
        v=w+(2<<(T-q))-1
        c=b*r//(d-r+1)
        a,b=2*a-c,b+c
        d+=1
    return v

def check(i,A,B,C):
    # Shift all constants down by 3/16, making the initial constant -1/4.
    assert 2*A+C-(3<<60)<=2048*B,(i,A,B,C)
    if i==65536:
        assert 5*((1<<64)+C-(3<<60))>8*A
        assert R*(A-B)>P*(1<<64)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required')
    worst=where=0
    for k in range(4,3200):
        v=small(k)
        assert v<1<<k,(k,v)
        ppm=1000000*v//(1<<k)
        if ppm>worst:worst,where=ppm,k
    print('k=4..3199 passed, peak ppm',worst,'at',where)
    lines(emit=check)
    print('endpoint with six words, shifted constants and final inequality passed')
