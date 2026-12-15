"""Construct controls for long genuine 213 stretches. All arithmetic is exact."""
from math import gcd
from random import Random
from time import perf_counter

def T(v):
    x,y=v
    return -4*x+9*y,2*x-3*y
def dot(v,w):return v[0]*w[0]+v[1]*w[1]
def norm(v):return dot(v,v)
def form(v):
    x,y=v
    return 2*x*x+x*y-9*y*y
def basis(k):
    a,b=(1,0),(0,1)
    for _ in range(k):
        a,b=T(a),T(b)
        while True:
            if norm(a)>norm(b):a,b=b,a
            if 2*abs(dot(a,b))<=norm(a):break
            q=(2*dot(a,b)+norm(a))//(2*norm(a))
            b=(b[0]-q*a[0],b[1]-q*a[1])
    assert abs(a[0]*b[1]-a[1]*b[0])==6**k
    assert all(form(v)!=0 and form(v)%6**k==0 for v in (a,b))
    return a,b

def verify(x,y,k):
    assert x>0 and y>0
    for i in range(3*k):
        g=gcd(x,y)
        if g!=(2,1,3)[i%3]:return False
        x,y=y,g+x//g+y//g
    return True

def generate(k,limit=200000,crt=False):
    a,b=basis(k)
    rng=Random(213+k)
    if crt:
        modulus=12
        for p in range(7,max(13,k//6)+1):
            if all(p%d for d in range(2,p)):modulus*=p
        (r,u),=[(r,u) for r in range(5) for u in range(5)
                if (modulus*(r*a[0]+u*b[0])-24)%5==0
                and (modulus*(r*a[1]+u*b[1])-10)%5==2]
    for i in range(1,limit+1):
        h=10+i.bit_length()**2
        s,t=rng.randrange(-h,h+1),rng.randrange(-h,h+1)
        if crt:s,t=modulus*(5*s+r),modulus*(5*t+u)
        x=s*a[0]+t*b[0]-24
        y=s*a[1]+t*b[1]-10
        if min(x,y)<=0 or y%2 or x%2:continue
        if verify(x,y,k):
            assert (x%3,y%3)==(0,2)
            print(k,x,y,i,flush=True)
            return
    print('unfinished',k,limit,flush=True)

if __name__=='__main__':
    assert __debug__
    import sys
    if len(sys.argv)==1:
        for k in [1,2,4,8,12,16,20,25,30,40,50,64,80,100,125,150,180,200]:
            generate(k,40000)
    else:
        assert sys.argv[1:]==['crt']
        for k in [8,20,50,80,100,125,150,180,200,300,500,1000]:
            generate(k,1000,True)
