"""Independent small controls of the two subword completion inequalities."""
from itertools import combinations
from functools import lru_cache
from time import monotonic
import os

def words(a,b):
    for pos in combinations(range(a+b),a):
        s=['Y']*(a+b)
        for j in pos:s[j]='X'
        yield ''.join(s)

@lru_cache(None)
def alternating(w):
    x=[1,0,0,0,0]
    y=x[:]
    for t in w:
        u,v=(x,y) if t=='X' else (y,x)
        for i in range(1,5):
            u[i]+=v[i-1]
    return x[2]-y[2],x[3]+y[3],x[3]-y[3],x[4]+y[4]

@lru_cache(None)
def stats(s,w):
    m=len(w)
    z=area=eng=lin=0
    for i,t in enumerate(w):
        sign=1 if t=='X' else -1
        y=z+sign
        area+=z+y
        eng+=sign*(y**3-z**3)
        lin+=3*(y+z)*(2*i+1-m)+sign
        z=y
    u=s-w.count('X')
    v=s-w.count('Y')
    assert min(u,v)>=0
    t0=8*s*(eng+2*v**3-z**3)-3*(area+2*v*v-z*z)**2
    t1=8*s*(eng+z**3+2*u**3)-3*(area+z*z-2*u*u)**2
    assert 4*s**4-t0==48*alternating(w+'X'*u+'Y'*v)[3]
    assert 4*s**4-t1==48*alternating(w+'Y'*v+'X'*u)[3]
    return area,eng,lin,max(t0,t1)

def main():
    top=int(os.getenv('BF_ARC'))
    assert __debug__ and 1<=top<=8
    start=monotonic()
    total=cuts=0
    for s in range(1,top+1):
        for w in words(s,s):
            total+=1
            dd,d,d3,h=alternating(w)
            A,E,L,_=stats(s,w)
            assert (A,E,L)==(-2*dd,2*s**3-6*d,-12*d3)
            for i in range(len(w)):
                for j in range(i+1,len(w)+1):
                    area,eng,lin,score=stats(s,w[i:j])
                    m=j-i
                    assert score>=4*s**4-48*h
                    assert m*(12*d3+lin)**2<=(4*m*(E-eng)+3*area**2)*((2*s)**3-m**3)
                    cuts+=1
    print('Balanced words',total,'subwords',cuts,'s<=',top,round(monotonic()-start,2),flush=True)
