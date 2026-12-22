"""Independent direct digit calculation and exact comparisons on a small grid."""
from quintic import *
from itertools import product

def digits_value(m):
    s = 0
    unit = 1
    while m >= 10:
        m,t=divmod(m,10)
        s+=unit*abs(t-m%10)
        unit*=10
    return s

def expanded(A,h=13):
    x=10**h
    t=sum(v*x**i for i,v in enumerate(A))//3
    m=((t-1)//2)*((t+1)//2)//2
    z=10*digits_value(m)
    out=[]
    for i in range(10):
        z,r=divmod(z,x)
        out.append(r)
    assert z==0
    return out

def check():
    heads=(4,8,20,40,80,200,400,800,2000,4000,8000,20000,40000,80000)
    ur={i:list(uppers(i,60)) for i in heads}
    lr=list(lowers(60,31))
    stats=Counter()
    for a,b,c,d,e in product(heads,range(-31,32,2),range(-60,61,20),range(-60,61,20),range(-60,61,20)):
        if not c or (a+b+c+d+e)%3:continue
        A=[b,e,d,c,0,a]
        v=expanded(A)
        assert v==coefficients(A)
        stats['profiles']+=1
        if any(k%5 for k in v):continue
        if not sq(4*v[0]//5+1) or not sq(v[8]//5):continue
        stats['ends']+=1
        y0=isqrt(4*v[0]//5+1)
        u4=isqrt(v[8]//5)
        if (v[1]//5)%y0 or v[7]%(10*u4):continue
        us=[s for s in ur[a] if s[1:3]==(c,d) and s[4]==u4 and 10*u4*s[5]==v[7]]
        ls=[s for s in lr if s[:2]==(b,e) and s[3]==y0 and 5*y0*s[4]==v[1]]
        assert us and ls
        stats['rows']+=1
        u1=ls[0][4]
        u3=us[0][5]
        z=v[2]//5-u1**2
        if z%y0==0 and abs(v[6]//5-u3**2)==abs(2*u4*z//y0):
            assert any(cpu(s,t) for s in us for t in ls)
            stats['joined']+=1
    print(dict(stats))

if __name__=='__main__':
    check()
