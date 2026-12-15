"""Compute later gcds exactly using the transported quadratic constraint."""
from batch_order import pair,Q,P
from math import gcd
from time import perf_counter
J=249580077006
def run(n,seed=J,check=False):
    start=perf_counter()
    a,b,c,d,e,f=1,0,1,0,1,1
    if check:
        x,y=pair(seed-3773,1<<20000)
        x-=1;y-=1
    for j in range(seed,seed+n):
        # starting shifted terms = [[a,b],[d,e]] * current unshifted + (c,f)
        D=a*e-b*d
        K=abs(c*c+c*f-f*f-(-1)**(seed-3773)*Q)
        assert K
        M=K*abs(D)
        U,V=pair(seed-3773,M)
        u,v=(e*(U-c)-b*(V-f))%M,(a*(V-f)-d*(U-c))%M
        assert u%D==v%D==0
        g=gcd(u//D,v//D,K)
        if check:
            assert gcd(x,y)==g
            x,y=y,g+(x+y)//g
        if j==J:assert g==P
        if g>1 or (j-seed)%500==0:print(j,g,D.bit_length(),K.bit_length(),round(perf_counter()-start,3),flush=True)
        a,b,c,d,e,f=b-a,g*a,c-a*g*g,e-d,g*d,f-d*g*g
    print('complete',seed,n,perf_counter()-start)
if __name__=='__main__':
    import sys
    run(100,3773,True)
    run(int(sys.argv[1]))
