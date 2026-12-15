"""Center-out residue search at q=5^e. Integer arithmetic only."""
from collections import Counter
from fractions import Fraction
from functools import cache


@cache
def val(n):
    if not n:
        return 10**6
    ans = 0
    while n % 5 == 0:
        n //= 5
        ans += 1
    return ans


def left(M, u, w):
    a,b,c,d = M
    return (u*a+w*c, u*b+w*d, w*a, w*b)


def right(M, u, w):
    a,b,c,d = M
    return (u*a+w*b, w*a, u*c+w*d, w*c)


def close(M, side):
    a,b,c,d = M
    return (a-c,b-d,0,0) if side==0 else (a+b,0,c+d,0)


class Search:
    def __init__(self, t, precision, cap=100000, e=100):
        self.e=e
        self.t = t
        self.precision = precision
        self.nodes = 0
        self.counts = Counter()
        self.cap = cap
        self.borders = []
        self.maxa = 0
        self.maxj = 0

    def run(self):
        t = self.t
        self.visit((1+t*t,t,t,t*t), (1,1), ((),()), (Fraction(0),Fraction(0)))
        print(self.t,self.precision,self.nodes,self.counts,self.maxa,self.maxj,flush=True)
        for example in self.borders[:8]:
            print('survivor',example)

    def visit(self, M, lower, paths, used):
        self.nodes += 1
        if self.nodes > self.cap:
            raise RuntimeError('pilot cap')
        if any(j != 10000 and self.e < j for j in lower):
            self.counts['budget']+=1
            return
        a,b,c,d = map(val,M)
        self.maxa=max(self.maxa,a)
        if a>=self.precision:
            self.counts['unresolved']+=1
            self.borders.append((M,lower,paths,used))
            return
        l,r=lower
        if a < min(c+l,b+r,d+l+r):
            self.counts['contradiction']+=1
            return
        # Branch on one side. Exactness is independent of this heuristic.
        side = 0 if c+l<=b+r else 1
        if not (l if side==0 else r)<1000:
            side=1-side
        j=lower[side]
        assert 1<=j<=a
        self.maxj=max(self.maxj,j)
        ix=(side+len(paths[side]))%2
        den=5**j
        if j>7:
            raise RuntimeError(('pilot j',M,lower,paths,used))
        def update(k):
            return (k,r) if side==0 else (l,k)
        for u in range(1,den):
            if not u%5:
                continue
            z=Fraction(u,den)
            if used[ix]+z>=1:
                break
            v=tuple(used[i]+(z if i==ix else 0) for i in range(2))
            P=tuple(paths[i]+((z,) if side==i else ()) for i in range(2))
            A=(left,right)[side](M,u,den*self.t)

            self.visit(close(A,side),update(10**4),P,v)
            self.visit(A,update(1),P,v)
        self.visit(M,update(j+1),paths,used)


if __name__=='__main__':
    for sign in (1,-1):
        for e in range(1,8):
            s=Search(4*5**e+sign*2,22,e=e)
            s.run()
            assert not s.borders
        # The limiting rows allow all j: e=100 would not be a justified
        # cutoff for this purpose. Set e to infinity (no exponent pruning).
        s=Search(sign*2,8,e=float('inf'))
        s.run()
        for M,lower,paths,used in s.borders:
            assert lower == (10000,10000)
            from math import prod
            product=prod(z.numerator for side in paths for z in side)
            assert 0 < product < 5**8
