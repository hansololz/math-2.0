"""Four runs. Recover endpoint residues from the large gcds, then the middle."""
from collections import Counter
from math import gcd,isqrt
from time import monotonic
import os
from check import replay


def leastprime(hi):
    table=list(range(hi+1))
    for i in range(2,isqrt(hi)+1):
        if table[i]==i:
            for j in range(i*i,hi+1,i):
                if table[j]==j:
                    table[j]=i
    return table


def divisors(n,f):
    d=[1]
    while n>1:
        p=f[n]
        q=1
        a=len(d)
        while n%p==0:
            n//=p
            for _ in range(2):
                q*=p
                d.extend(q*d[j] for j in range(a))
    d.sort(reverse=True)
    return d


def pairs(B,ds):
    # F=gcd(N^2,N-a), G=gcd(N^2,N+b). FG>2N. At least one
    # is larger than sqrt(2N), so that endpoint is a unique residue.
    N=B*(B+1)
    limit=(B-1)//2
    R=N*N
    for F in ds:
        if F*F<=2*N:
            break
        if F>limit*limit:
            continue
        a=N%F
        if a==0 or min(a,F-a)>limit:
            continue
        h=1 if a<=limit else -1
        if h<0:
            a=F-a
        if gcd(N-h*a,R)!=F:
            continue
        threshold=2*N//F
        for G in ds:
            if G<=threshold:
                break
            if G>=F:
                continue
            b=(-h*N)%G or G
            if b==0 or b>limit:
                continue
            for t in range(b,limit+1,G):
                if gcd(N+h*t,R)==G:
                    if h==1:
                        yield a,t,F,G
                    else:
                        yield t,a,G,F


def controls():
    f=leastprime(201)
    for B in range(2,201):
        N=B*(B+1)
        R=N*N
        all4=[a*b for a in divisors(B,f) for b in divisors(B+1,f)]
        ds=divisors(N,leastprime(N)) if B<30 else sorted(all4,reverse=True)
        assert sorted(all4,reverse=True)==ds and all(R%d==0 for d in ds)
        expected=set()
        for a in range(1,(B+1)//2):
            for b in range(1,(B+1)//2):
                F=gcd(R,N-a)
                G=gcd(R,N+b)
                if F*G>2*N:
                    expected.add((a,b,F,G))
        actual=list(pairs(B,ds))
        assert len(expected)==len(actual) and set(actual)==expected,(B,len(actual),len(expected))
    print('Endpoint controls 2..200 passed',flush=True)


def investigate(lo,hi,wall):
    assert 2<=lo<=hi<=3000000
    f=leastprime(hi+1)
    start=monotonic()
    c=Counter()
    examples=[]
    a=divisors(lo,f)
    for B in range(lo,hi+1):
        if B%1024==0 and monotonic()-start>wall:
            raise TimeoutError(('completed through',B-1,c))
        b=divisors(B+1,f)
        ds=sorted((u*v for u in a for v in b),reverse=True)
        a=b
        N=B*(B+1)
        R=N*N
        anypair=False
        for x,y,F,G in pairs(B,ds):
            anypair=True
            c['pairs']+=1
            t=x*x+y*y
            h=isqrt(t)+(x>y)
            s=x+y+h
            D=h*h-t
            if s>=B or not D or 2*abs(D)>abs(x-y):
                continue
            c['near']+=1
            U=(x+h)*(y+h)
            V=x*y
            if U*F*G<R:
                continue
            c['size']+=1
            if U*V%N:
                continue
            c['multiple']+=1
            if U*(N-x)*(N+y)%R:
                continue
            c['double']+=1
            if len(examples)<15:
                examples.append((B,x,y,h,s,F,G,U,D))
            if D*R==U*((x-y)*N+V):
                assert replay(N,s,s-y,s-x)==1
                raise ArithmeticError(('return',B,x,y,h,s))
        c['B']+=anypair
        if B%25000==0 or B==hi:
            print(lo,B,c,round(monotonic()-start,2),flush=True)
    print('first survivors',examples,flush=True)


def main():
    assert __debug__
    if os.getenv('BF_DIRECT'):
        controls()
    investigate(int(os.getenv('BF_FROM','2')),int(os.environ['BF_ENDPOINTS']),int(os.getenv('BF_SEC','60')))
