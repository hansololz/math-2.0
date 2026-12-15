"""Replay via separate cutoff tests. Preserve the association between labels."""
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from sympy import factorint,isprime
from math import prod
from time import perf_counter
def rows():
    data=Path('deep.txt').read_bytes()
    L=data.decode('utf16' if data.startswith(b'\xff\xfe') else 'utf8').splitlines()
    R=[tuple(map(int,line.split()[1:4])) for line in L if line.strip()]
    assert R[0]==(0,100000038598036395,100000997972310891)
    assert R[-1]==(6444037,1000025844920236615,1000000983047613877)
    return list(zip(R,R[1:]))
def replay(block):
    (j,x,y),(k,X,Y)=block
    a=b=0
    while x<X or y<Y:
        assert x!=y and x<=X and y<=Y and a+b<k-j
        n=min(x,y)
        assert n<=10**18
        F=factorint(n)
        assert all(isprime(p) and p<2**64 and h>0 for p,h in F.items())
        assert prod(p**h for p,h in F.items())==n
        inc=n//max(F)+1
        if n==x:a+=1;x+=inc
        else:b+=1;y+=inc
    assert (x,y)==(X,Y) and x!=y and a+b==k-j
    return k,a,b
if __name__=='__main__':
    t=perf_counter()
    A=4160864
    B=4214983
    with ProcessPoolExecutor(5) as pool:
        for k,a,b in pool.map(replay,rows()):
            A+=a;B+=b
            print(k,A,B,perf_counter()-t,flush=True)
    print('verified',A,B)
