"""Sequential exact greedy control. Each run lasts 3 terms, then skips one."""
from math import gcd, isqrt
from pathlib import Path
from collections import Counter
from sys import argv

def sieve(n):
    sf = bytearray([1])*(n+1)
    prime=bytearray(sf)
    sf[0]=prime[0]=prime[1]=0
    for i in range(2,isqrt(n)+1):
        if prime[i]:
            sf[i*i::i*i]=bytes(n//(i*i))
            prime[i*i::i]=bytes(n//i-i+1)
    return sf,prime

def gen(n):
    sf,prime=sieve(max(1000,n*3))
    seen=set()
    a=b=c=1
    cursors={}
    for i in range(n):
        m=a*b
        # Smallest multiplier of the mandatory part not permanently excluded.
        u=cursors.get(m,1)
        while not sf[u] or m*u in seen or gcd(m,u)!=1:
            u+=1
        cursors[m]=u
        while gcd(c,u)!=1:
            u+=1
            while not sf[u] or m*u in seen or gcd(m,u)!=1:
                u+=1
        seen.add(m*u)
        yield m*u,u
        c,a,b=a,b,u

def analyze(n):
    data=list(gen(n))
    pub=[int(line.split()[1]) for line in (Path(__file__).resolve().parents[2]/'.local/lts21/sqb').read_text().splitlines() if line and line[0].isdigit()]
    f,s=map(list,zip(*data))
    assert f[:len(pub)]==pub[:n]
    print('matched',min(n,len(pub)), 'length',n,'peak',max(f))
    sf,pr=sieve(max(max(s)+2,3*n))
    seen=set()
    starts=[]
    for i,u in enumerate(s):
        if u>1 and pr[u] and u not in seen:
            starts.append(i)
        if u>1 and not pr[u]:
            # Every prime of a composite multiplier must already have appeared.
            r=u
            for h in range(2,isqrt(u)+1):
                if r%h==0:
                    assert h in seen
                    r//=h
            assert r==1 or r in seen
        seen.add(u)
    missing=set(f)
    print('least missing',next(i for i in range(1,len(sf)) if sf[i] and i not in missing))
    print('debuts',len(starts),'AB before',Counter((s[i-2]>1,s[i-1]>1) for i in starts if i>2))
    print('last debuts')
    for i in starts[-10:]:
        print(i,s[i-3:i+5],f[i-1:i+4])

def blockcheck(n):
    f,s=map(list,zip(*gen(n)))
    sf,pr=sieve(3*n)
    seen=set()
    types=Counter()
    for i,t in enumerate(s):
        if t>3 and pr[t] and t not in seen and i+3<n:
            a,b=s[i-2:i]
            if a>1:
                u,v=1,(1 if b>1 else 3 if a==2 else 2)
            elif b==1:
                u,v=2,3
            else:
                u,v=next(j for j in range(2,len(pr)) if pr[j] and b%j!=0 and j!=t),1
            assert s[i+1:i+3]==[u,v]
            assert f[i+3]%(u*v)==0 and f[i+3]%t!=0
            types[u*v]+=1
        seen.add(t)
    print('Products forced immediately after runs of fresh primes >3',types)

if __name__=='__main__':
    analyze(int(argv[1]) if len(argv)>1 else 10000)
    blockcheck(int(argv[1]) if len(argv)>1 else 10000)
