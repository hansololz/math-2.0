"""Rebuild m<=11 backward windows and verify the finite forward partition.
Independent code using direct congruence trials and two-point interpolation.
Run with Python assertions enabled in the campaign folder.
"""
from math import gcd
from collections import Counter
from pathlib import Path
from hashlib import sha256

def records(name):
    with open(name) as src:
        for s in src:yield tuple(map(int,s.split()))

def reconstruct(m,u):
    # The list of conditions consists of pairs of integer affine expressions
    # (x/h,y-h) required to be relatively prime. The first is the unit step.
    origin=next(t for t in range(1000000//m,1000000//m+3) if t%2 and t*m>1000000)
    todo=[(m-u,-1,u,0,origin,2,[(m-u,-1,1,u,0)])]
    K=m*(m+u)
    primes=[p for p in range(2,K+1) if K%p==0 and all(p%j for j in range(2,p))]
    while todo:
        A,a,B,b,t,s,conditions=todo.pop()
        # Admissibility for the second gcd via prime factors.
        if not any(s%p or (t+m+u)%p==0 for p in primes):continue
        def forbidden():
            for X,x,d,Y,y in conditions:
                assert (X*t+x)%d==(X*(t+s)+x)%d==0
                left=gcd((X*t+x)//d,Y*t+y)
                right=gcd((X*(t+s)+x)//d,Y*(t+s)+y)
                if gcd(left,right)>1:return True
            return False
        if forbidden():continue
        limit=abs(a)+4*m*abs(b)+16*m*m
        if A==0:limit=max(limit,(a*a//4+a+1-b)//B)
        if B==0:limit=max(limit,b*b+abs(a))
        if t<=limit:
            n=1+(limit-t)//s
            yield m,u,t,s,n
            t+=n*s
        if min(A,B)==0:continue
        for h in range(1,4*m+1,2):
            C=h*B-A
            c=h*b-h*h-a
            if not 0<=C<=m or (C==0 and c<=0) or (C==m and c>0):continue
            # Collect all solutions in one complete period of h indices.
            roots=[i for i in range(h) if (A*(t+s*i)+a)%h==0]
            if roots:
                jump=h//len(roots)
                assert roots==list(range(roots[0],h,jump))
                todo.append((C,c,A,a,t+s*roots[0],s*jump,conditions+[(A,a,h,B,b-h)]))
        for j in range(1,4*m+1,2):
            if j*B!=A:continue
            for k in range(j+1,4*m+1,2):
                if j*(b-k)!=a or gcd(j,k)!=1:continue
                if (k-j)*B<=m:
                    todo.append(((k-j)*B,(k-j)*(b-k),A,a,t,s,conditions))

def advance(state):
    x,y,m=state
    g=gcd(x,y)
    return y,x//g+y//g+g,m

def split(start,delta,n,depth=0):
    x,y,m=start
    a,b,c=delta
    def value(j):return x+j*a,y+j*b,m+j*c
    assert n>0 and min(start)>0 and min(delta)>0
    if y>m and value(n-1)[1]>value(n-1)[2]:return
    g=gcd(a,b)
    d=abs((b//g)*x-(a//g)*y)
    if d==0:
        period=1
    else:
        period=d//gcd(d,a,b)
        if n<20000 or depth>=31 or period>300:
            yield a,x,b,y,c,m,n
            return
        assert a*period%d==b*period%d==0
    for i in range(period):
        v=advance(value(i))
        w=advance(value(i+period))
        slope=tuple(w[j]-v[j] for j in range(3))
        yield from split(v,slope,len(range(i,n,period)),depth+1)

if __name__=='__main__':
    assert __debug__
    for line in Path('windows.sha256').read_text(encoding='utf16').splitlines():
        digest,file=line.split()
        with open(file,'rb') as f:
            h=sha256()
            for data in iter(lambda:f.read(1<<20),b''):h.update(data)
        assert h.hexdigest().upper()==digest
    raw=list(records('windows2.txt'))
    expected=Counter(row for m in range(3,12,2) for u in range(1,m,2)
                     if gcd(m,u)==1 for row in reconstruct(m,u))
    assert expected==Counter(raw)
    print('verified backwards',len(raw),sum(r[-1] for r in raw),flush=True)
    data=records('todo.txt')
    l=total=0
    for m,u,r,D,n in raw:
        for item in split((m*r,r+m+u,m*r),(m*D,D,m*D),n):
            assert item==next(data)
            l+=1
            total+=item[-1]
    assert next(data,None) is None and (l,total)==(3346748,4702883092)
    print('verified forwards',l,total)

