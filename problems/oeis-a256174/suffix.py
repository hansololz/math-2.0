"""Balanced-word controls for the path occupation and triple inequalities."""
from itertools import combinations,groupby
from time import monotonic
import os


def counts(w):
    x=y=P=G=D=0
    for is_x in w:
        if is_x:
            x+=1; G+=y; D+=P
        else:
            y+=1; P+=x; D+=G
    return x,y,P,G,D


def check(w,s):
    _,_,F,G,d=counts(w)
    delta=F-G
    e=2*s**3-6*d
    k=1+sum(i!=j for i,j in zip(w,w[1:]))
    assert e*(k-1)**2>=2*s**3
    a=eng=0
    for j in range(2*s+1):
        x,y,p,g,m=counts(w[:j])
        h=x-y
        assert a==x*x-y*y+2*(p-g)
        assert eng==x**3+y**3-3*x*y*(x+y)+6*(x*p+y*g-m)
        l,r,I,J,v=counts(w[j:])
        assert F==p+x*r+I and d==m+p*l+g*r+x*J+y*I+v
        assert v*max(l,r)>=I*J
        t=2*min(l,r)
        u=2*delta-a-h*abs(h)
        rem=e-eng-abs(h)**3
        assert rem>=0 and 4*t*rem>=3*u*u
        assert 2*rem<=3*(h*u+2*t*l*r)
        assert t or (u,rem)==(0,0)
        if t:
            runs=sum(color==(h>=0) for color,_ in groupby(w[j:]))
            assert runs>0 and 4*runs**2*(4*t*rem-3*u*u)>=t**4
        if j<2*s:
            step=2*w[j]-1
            a+=2*h+step
            eng+=3*h*h+3*h*step+1
    assert a==2*delta and eng==e


def main():
    assert __debug__
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','60'))
    num=cuts=0
    for s in range(1,int(os.environ['BF_SUFFIX'])+1):
        for chosen in combinations(range(2*s),s):
            if num%1024==0 and monotonic()>stop:raise TimeoutError((s,num))
            word=[0]*(2*s)
            for i in chosen:word[i]=1
            check(word,s)
            num+=1
            cuts+=2*s+1
    print('Completed suffix',num,cuts,round(monotonic()-start,2),flush=True)
