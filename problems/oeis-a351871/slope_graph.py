"""Test bounded primitive affine slopes on mixed escape paths."""
from math import gcd
from functools import cache
from time import perf_counter
@cache
def div(n):
    return tuple(x for x in range(1,n+1) if n%x==0)
def step(x,y,L,H):
    S=x+y
    if not L:
        if S%2==0:yield y,1,y*S,0
        return
    for g in div(gcd(S,L)):
        if g%2!=S%2:continue
        z=S//g
        if z>H:continue
        R=g*y-L//g
        if (R-y-z)%2:continue
        yield y,z,R,g
def links(state,H):
    for a,b,c,g in step(*state,H):
        if b%2:
            yield (a,b,c),(g,)
        else:
            for d,e,f,h in step(a,b,c,H):
                for i,j,k,r in step(d,e,f,H):
                    yield (i,j,k),(g,h,r)
def solve(H):
    assert H<100
    start=perf_counter()
    bound=8*H*H
    # Encode visited in one byte, colors 0 white 1 gray 2 black
    B=bound+1
    q=H//2+1
    color=bytearray(q*q*B)
    def ix(x,y,L):return (x//2*q+y//2)*B+(L+bound)//2
    cycles=0
    path=[]
    def visit(v):
        nonlocal cycles
        i=ix(*v)
        if color[i]==2:return
        if color[i]==1:
            cycles+=1
            if cycles<=15:print('cycle',path[path.index(v):],flush=True)
            return
        color[i]=1
        path.append(v)
        for w,G in links(v,H):
            x,y,L=w
            assert x%2 and y%2 and L%2==0 and abs(L)<=bound
            visit(w)
        path.pop()
        color[i]=2
    for x in range(1,H+1,2):
        for y in range(1,H+1,2):
            if gcd(x,y)>1 or (x+y)%4:continue
            for L in range(-bound,bound+1,2):
                if not L or (L&-L)>=((x+y)&-(x+y)):continue
                visit((x,y,L))
    print('done',H,cycles,color.count(2),perf_counter()-start,flush=True)
if __name__=='__main__':solve(19)
