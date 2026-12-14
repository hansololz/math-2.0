"""Replay the reported gcds using forward matrices and direct Fibonacci powers."""
from pathlib import Path
from math import gcd, prod
from time import perf_counter
def verify():
    j0=249580077006
    total=15000
    text=Path('after.txt').read_text(encoding='utf16').splitlines()
    assert text[-1].startswith('complete 249580077006 15000 ')
    G=[1]*total
    for line in text:
        if line.startswith('24958'):
            i,g=map(int,line.split()[:2])
            assert 0<=i-j0<total and g>0
            G[i-j0]=g
    x=y=1
    for j in range(3,3775):
        d=gcd(x,y);x,y=y,d+(x+y)//d
    x+=1;y+=1
    q=y*y-x*y-x*x
    def evaluate(m):
        # linearized matrix exponentiation from the most significant bit
        u,v=1,0
        for bit in bin(j0-3773)[2:]:
            u,v=(u*u+v*v)%m,((u+u+v)*v)%m
            if bit=='1':u,v=v,(u+v)%m
        return (u*x+v*y)%m,(v*x+(u+v)*y)%m
    start=perf_counter()
    M=prod(G)
    U,V=evaluate(M)
    U-=1;V-=1
    for g in G:
        assert U%g==V%g==0
        U,V=V,(U+V)//g+g
        M//=g
        U%=M;V%=M
    print('divisibility verified',sum(g>1 for g in G),max(G[1:]),flush=True)
    # current pair times D equals two linear forms in the shifted start at j0
    a,b,c,d,e,f=1,0,-1,0,1,-1
    D=1
    for i,g in enumerate(G):
        det=a*e-b*d
        assert abs(det)==D
        assert (b*f-e*c)%det==0 and (d*c-a*f)%det==0
        l,r=(b*f-e*c)//det,(d*c-a*f)//det
        K=abs(l*l+l*r-r*r-q)
        assert K and K%g==0
        u,v=evaluate(K*D)
        X=a*u+b*v+c
        Y=d*u+e*v+f
        assert gcd(X,Y,K*D)==D*g
        a,b,c,d,e,f=g*d,g*e,g*f,a+d,b+e,c+f+D*g*g
        D*=g
        if (i+1)%1000==0:print(i+1,D.bit_length(),perf_counter()-start,flush=True)
    print('verified',total)
if __name__=='__main__':verify()
