"""Independent verifier for power-check.md. Conservative integer arithmetic."""
from math import isqrt
from collections import Counter
from time import monotonic
import os


def small(limit,stop):
    # Use the nearest possible inner run, including imprimitive triples.
    # Allow either sign of N. A square discriminant would require review.
    checked=0
    assert (91*75)*((91*75)*(91-75)**2+4*(2*91*75-117**2)*(117-91)*(117-75))==103740**2
    for s in range(2,limit+1):
        if s%100==0 and monotonic()>stop:
            raise TimeoutError('small subtotals')
        t=s*s
        for x in range((s+1)//2,s):
            y=(t+x)//(2*x)
            if y>=x or y+y<s:
                continue
            d=x-y
            u=x*y
            D=2*u-t
            if not D or 2*abs(D)>d:
                continue
            checked+=1
            c=u*(u*d*d+4*D*(s-x)*(s-y))
            if c>=0 and isqrt(c)**2==c:
                raise ArithmeticError(('check discriminant',s,x,y,c))
    print('small s through',limit,'discriminants',checked,flush=True)


def power_table(M):
    # For each nonzero projected constant include *all* dividing powers.
    limit=3*M*M
    at=[[] for _ in range(limit+1)]
    for p in range(2,limit+1):
        if at[p]:
            continue
        t=p
        while t<=limit:
            for i in range(t,limit+1,t):
                at[i].append((p,t))
            t*=p
    return at


def shifted(i,m):
    return (-m,0,0,m)[i]


def top(i,m):
    return (m-1)//2 if i in (0,3) else m-1


def data(m,cut,at):
    # Both denominator-one runs. Derive the coefficients by applying
    # the projected matrices literally to the four possible input runs.
    def proj(i,j,a,b):
        x=y=1
        for k in (3,2,1,0):
            if k==i or k==j:
                x,y=(a if k==i else b)*x+m*y,m*x
            else:
                y=0
        return x-y
    for j in range(1,4):
        for i in range(j):
            for a in range(1,top(i,m)+1):
                for b in range(1,top(j,m)+1):
                    z=abs(proj(i,j,a,b))
                    assert 0<z<len(at)
                    for p,D in at[z]:
                        if m%p and m*D>cut:
                            yield p,D,i,a*D,j,b*D
    # Only one denominator-one run. Independently solve the linear
    # congruence for the second numerator at every possible upper level.
    for i in range(4):
        for a in range(1,top(i,m)+1):
            h=a+shifted(i,m)
            assert h
            for p,J in at[abs(h)]:
                if m%p==0 or h%(p*J)==0:
                    continue
                for j in range(4):
                    if abs(i-j)!=1:
                        continue
                    k=p
                    while k<=3*m*m:
                        D=J*k
                        if m*D>cut:
                            b0=(-m*m*pow(h//J,-1,k)-shifted(j,m*J))%k
                            assert b0%p
                            for b in range(b0,top(j,m*J)+1,k):
                                yield p,D,i,a*D,j,b*k
                        k*=p


def coefficients(i,a,j,b):
    # Use one missing run t as parameter, determine the other by balance.
    indices=[k for k in range(4) if k not in (i,j)]
    r,l=indices
    w=[0]*4
    w[i]=a
    w[j]=b
    def eval_at(t):
        w[r]=t
        w[l]=-sum(w[h] if h%2==l%2 else -w[h] for h in (i,j,r))
        left,x,y,right=w
        return 2*x*y-(left+y)**2,x*y*(y-x),-left*x*y*right
    # Columns of the quadratic in t, scaled by 2. Each signed N
    # substitutes into the three coefficients by Horner's rule.
    return [(d-2*b+a,4*b-3*a-d,2*a) for a,b,d in zip(eval_at(0),eval_at(1),eval_at(2))]


def has_integer_root(a,b,c):
    if not a:
        return c%b==0 if b else c==0
    z=b*b-4*a*c
    if z<0:
        return False
    d=isqrt(z)
    return d*d==z and ((b+d)%(2*a)==0 or (b-d)%(2*a)==0)


def check_large(M,cut,stop):
    for s,x,y,n in ((117,91,75,-2730),(7,5,5,10),(28,24,21,12),(12,8,9,12)):
        w=[s-y,x,y,s-x]
        for i in range(4):
            for j in range(i):
                z=coefficients(i,w[i],j,w[j])
                assert has_integer_root(*(n*n*a+n*b+c for a,b,c in zip(*z)))
    print('Integer root controls passed at 24 placements',flush=True)
    at=power_table(M)
    seen=cases=high=0
    start=monotonic()
    for m in range(1,M+1):
        for p,D,i,a,j,b in data(m,cut,at):
            seen+=1
            if seen%4096==0 and monotonic()>stop:
                raise TimeoutError('unfinished cofactor check')
            high=max(high,D)
            L=m*D
            if (i+j)%2==0 and not cut<a+b<L:
                continue
            (A,B,C),(E,F,G),(H,I,K)=coefficients(i,a,j,b)
            g=1
            while g*13<L:
                step=L*L*g
                for n in (L-step,L+step):
                    cases+=1
                    if has_integer_root((A*n+E)*n+H,(B*n+F)*n+I,(C*n+G)*n+K):
                        raise ArithmeticError(('unresolved',m,p,D,i,a,j,b,n))
                g*=p
        if m%25==0 or m==M:
            print('large, m through',m,'pairs',seen,'max D',high,'quadratics',cases,
                  'seconds',round(monotonic()-start,2),flush=True)
    if M==100 and cut==20000:
        assert (seen,high,cases)==(1717540,3307949,20169670)


def main():
    assert __debug__
    M=int(os.environ['BF_VERIFY_POWER'])
    cut=int(os.getenv('BF_CUT','20000'))
    assert 1<=M<=1000 and cut>=2*M*M
    start=monotonic()
    stop=start+int(os.getenv('BF_SEC','120'))
    small(cut,stop)
    check_large(M,cut,stop)
    print('Finished cofactor range 1..',M,'seconds',round(monotonic()-start,2),flush=True)
