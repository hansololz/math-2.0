"""Independent numerical controls for Uniform.md.
Use a direct lower rank estimate, going forwards along all chains at once.
Verify the proposed rational lines via directed binary squaring on integers.
"""
from bisect import bisect_left
import uniform
import sys

def lower(cuts_mode=False):
    states={}
    best=1<<60
    checked=0
    for d in range(3199,1,-1):
        t=(4459*d)//12500
        if t and not (cuts_mode and d==3):
            states[d]=(1<<d,t) if cuts_mode else (1<<(d-1),t-1)
        # Prefixes of rank capacities for words of d bits. The threshold
        # is d times the number of words plus their total rank.
        cuts=[];positive=[]
        s=r=0;m=1
        for j in range(d+1):
            positive.append(j*s-r)
            s+=m;r+=j*m
            cuts.append(d*s+r)
            if d*s+r>=d<<d:break
            m=m*(d-j)//(j+1)
        todo={}
        for k,(w,remaining) in states.items():
            if not remaining:
                assert w>2,(k,w)
                best=min(best,w);checked+=1
                continue
            if cuts_mode:
                w=max(0,w+1-(2<<remaining))
            j=bisect_left(cuts,d*w)
            assert j<=d and j<len(positive)
            next_w=-((positive[j]-j*w)//(d+j))
            assert 0<next_w<=w
            todo[k]=next_w,remaining-1
        states=todo
    assert not states and checked==3197-int(cuts_mode)
    print('cuts' if cuts_mode else 'neighbours','forward rank bounds passed',checked,'minimum terminal requirement',best)

def ceiling(a,b):
    return -(-a//b)

# Invariant for exact z in [1,2): lo/M <= z <= hi/M.
# The binary digits of log2(z) are determined by comparing its square
# with 2 after each renormalization. On an ambiguous threshold we can
# still enclose the logarithm by the remaining dyadic interval.
N=122
M=1<<272
unit=1<<N

def upper(a,b):
    h=0
    while a>=2*b:h+=1;b*=2
    assert b<=a<2*b
    lo,hi=a*M//b,ceiling(a*M,b)
    value=h
    for j in range(N):
        l,u=lo*lo,hi*hi
        if l>=2*M*M:
            value=2*value+1
            lo=l//(2*M);hi=ceiling(u,2*M)
        elif u<2*M*M:
            value*=2
            lo=l//M;hi=ceiling(u,M)
        else:
            return (value+1)<<(N-j)
    return value+1

class Audit:
    def __init__(self):
        self.i=0
        self.a=self.b=0
        self.c=-(1<<60)
    def __call__(self,i,A,B,C):
        assert self.i+1==i and 0<=self.a<A and 0<=self.b<=B
        self.i=i
        j=i*i
        d=1<<33
        assert 0<2*j<=d
        h=j*upper(d,j)+(d-j)*upper(d,d-j)
        assert (A-self.a)*h<=(B-self.b)*d*unit
        assert A*upper(j+d,j)<=(B+(1<<64))*unit
        g=2 if d<=32*j<=12*d else 0
        assert C==self.c+g*(A-self.a)
        assert A+2*C<=4096*B
        assert 2*A+C-(3<<60)<=2048*B
        if 32*j>=d:assert A>=1<<61 and C+(1<<60)<=2048*B
        self.a,self.b,self.c=A,B,C
    def finish(self):
        assert self.i==65536
        assert (self.a-self.b)*12500>4459<<64
        assert (1<<64)+self.c>0
        assert 8*self.a<5*((1<<64)+self.c)
        assert 1000000*(self.a-self.b)>356725*(1<<64)
        assert 100*(self.c+(1<<60))>108*(1<<64)
        assert 100*(5*((1<<64)+self.c)-8*self.a)>130*(1<<64)
        assert 5*((1<<64)+self.c-(3<<60))>8*self.a
        print('all line transitions checked by binary squaring, including endpoints')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions are required')
    if len(sys.argv)<2 or sys.argv[1]=='finite':lower()
    if len(sys.argv)<2 or sys.argv[1]=='cuts':lower(True)
    if len(sys.argv)<2 or sys.argv[1]=='lines':
        check=Audit()
        uniform.lines(emit=check)
        check.finish()
