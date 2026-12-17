"""Finite controls for harmonic.md. No table required."""
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import prod, gcd
from wide_records import prefix


def partitions(xs):
    if not xs:
        yield ()
        return
    p,*rest=xs
    for tail in partitions(rest):
        yield ((p,),)+tail
        for i,s in enumerate(tail):
            yield tail[:i]+((p,)+s,)+tail[i+1:]


def totals(group):
    D=prod(group)
    E=prod(p-1 for p in group)
    count=2*E-prod(p-2 for p in group)
    B=F(D,E)-1-sum(F(1,p-1) for p in group)
    assert B>=0 and 0<count<=D and count*(2+B)<=2*D
    return count,B


def supports(values):
    for k in range(2,len(values)+1):
        for s in combinations(values,k):
            yield s,F(1,prod(p-1 for p in s))


def factors(n):
    out=set()
    d=2
    while d*d<=n:
        if n%d==0:
            out.add(d)
            while n%d==0:
                n//=d
        d+=1
    if n>1:
        out.add(n)
    return out


def sign_model(primes):
    # Exact uniform mass, scaled by the product of primes. The value 0
    # means that neither index is marked, 1 and -1 denote the two sides.
    D=prod(primes)
    hit=[0,0]
    moment=0
    for marks in product((0,1,-1),repeat=len(primes)):
        if 1 in marks and -1 in marks:
            continue
        ways=prod(p-2 for p,x in zip(primes,marks,strict=True) if x==0)
        hit[int(1 in marks)]+=ways
        moment+=ways*2**max(0,len(marks)-marks.count(0)-1)
    assert moment==D
    E=prod(p-1 for p in primes)
    assert hit==[E,E-prod(p-2 for p in primes)]
    assert hit[1]<=E*sum(F(1,p-1) for p in primes)


def main():
    if not __debug__:
        raise ValueError
    # All set partitions for the first six primes. Count a complete
    # period directly and sum geometric masses by exact support.
    ps=(2,3,5,7,11,13)
    for k in range(len(ps)+1):
        for s in combinations(ps,k):
            sign_model(s)
    print(2**len(ps),'classes checked for sign moments')
    D=prod(ps)
    number=0
    for classes in partitions(ps):
        blocks=[prod(c) for c in classes]
        count=sum(all(gcd(n,b)==1 or gcd(n-1,b)==1 for b in blocks)
                  for n in range(D))
        assert count==prod(totals(c)[0] for c in classes)
        B=sum(totals(c)[1] for c in classes)
        assert B==sum(w for c in classes for s,w in supports(c))
        assert count*(2+B)<=2*D
        number+=1
    assert number==203
    print(number,'partitions, each with period',D)

    # Actual terms plus overlapping test sets where different orderings
    # lead to different groupings. No independence between the choices.
    a=prefix(10000)
    assert [n for n in range(4,len(a)) if factors(n)!={n} and
            a[n]==a[n-1]+1]==[10,25]
    for sets in ({p:factors(a[p]) for p in ps},
                 dict(zip(ps,({2,3},{3,5},{2,5},{2,3,5},{3},{3,5,7}),strict=True))):
        labels=sorted(set.union(*sets.values()))
        exact=0
        for s,w in supports(ps):
            fs=[sets[p] for p in s]
            exact+=w*F(len(set.intersection(*fs)),len(set.union(*fs)))
        acc=[]
        for order in permutations(labels):
            groups={}
            for p in ps:
                color=next(x for x in order if x in sets[p])
                groups.setdefault(color,[]).append(p)
            acc.append(sum(totals(c)[1] for c in groups.values()))
        assert sum(acc)/len(acc)==exact
        print(len(acc),'orderings, weighted mass',exact)
    assert min(acc)<max(acc)


if __name__=='__main__':
    main()
