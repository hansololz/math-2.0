"""Second CRT count of surviving mixed exponents, given checked witnesses.
Compute with period-specific affine changes of variables and two-sided
integer rounding. This does not need the terms or any discovery files.
"""
from collections import defaultdict
from fractions import Fraction
from math import gcd,lcm,isqrt
from sys import argv

from memory_guard import check_memory, GIB
from stream_records import records

M=332640
S=10**26
BASELINE={11:269393250,17:191260443,23:186013635,59:196862474,83:153251019}


def group_tests(pairs,mod):
    core=bytearray([1])*mod
    groups=defaultdict(list)
    for r,t in pairs:
        g=gcd(mod,t)
        if g==t:
            core[r::t]=bytes((mod-1-r)//t+1)
            continue
        q=t//g
        p=next((f for f in range(2,isqrt(q)+1) if q%f==0),q)
        u=q
        while u%p==0:
            u//=p
        assert u==1
        groups[p].append((r,t,g,q))
    return [j for j,x in enumerate(core) if x],groups


def measure(group,mod):
    # Use k=a+h*x, 0<=a<h. For a single outside prime the variable x
    # remains uniform mod Q even after fixing k mod M since (M/h,Q)=1.
    h=lcm(*(g for r,t,g,q in group))
    Q=max(q for r,t,g,q in group)
    assert mod%h==0 and gcd(mod//h,Q)==1
    counts=defaultdict(int)
    forbidden=defaultdict(set)
    for r,t,g,q in sorted(group,key=lambda item:item[-1]):
        assert Q%q==0
        inv=pow(h//g,-1,q)
        for a in range(r%g,h,g):
            x=((r-a)//g*inv)%q
            assert (a+h*x)%t==r
            if x in forbidden[a]:
                continue
            # Earlier classes have modulus dividing q. Hence they
            # either contain the whole new class or miss it entirely.
            forbidden[a].update(range(x,Q,q))
            counts[a]+=Q//q
    assert all(v==len(forbidden[a])<=Q for a,v in counts.items())
    return h,Q,counts


def count(pairs,mod=M):
    core,groups=group_tests(pairs,mod)
    weights={}
    for entries in groups.values():
        h,Q,excluded=measure(entries,mod)
        if h not in weights:
            weights[h]=[S]*h
        for a,v in excluded.items():
            weights[h][a]=weights[h][a]*(Q-v)//Q
    lo=0
    for j in core:
        x=S
        for h,row in weights.items():
            x=x*row[j%h]//S
        lo+=x
    # Every multiplicand is in [0,1]. Its inherited absolute error
    # adds at most linearly, and a new floor adds at most one unit.
    hi=lo+(len(weights)+len(groups))*len(core)
    return Fraction(lo,S*mod),Fraction(hi,S*mod)


def log_lower(p):
    def f(x):
        y=(x-1)/(x+1)
        assert 0<=y<1
        return 2*sum(y**i/i for i in range(1,38,2))
    return 5*f(Fraction(2))+f(Fraction(p,32))


def billion(x):
    return -(-x.numerator*10**9//x.denominator)


def main():
    for tests,mod in (([(2,3),(7,8),(3,16),(4,9),(11,15),(4,10)],12),
                      ([(1,4),(3,8),(5,7),(1,14),(23,28),(4,9)],4)):
        L=lcm(mod,*(t for r,t in tests))
        exact=Fraction(sum(all(j%t!=r for r,t in tests) for j in range(L)),L)
        a,b=count(tests,mod)
        assert a<=exact<=b
    rows=defaultdict(set)
    for name in ('mixed-orders','additional-orders','lift-orders','lift-83','further-orders'):
        for row in records(name):
            m,p,r,t=(int(row[k]) for k in ('m','p','r','t'))
            if m in BASELINE:
                assert p==(59 if m==83 else 73) and 0<=r<t
                rows[m].add((r,t))
    answer=Fraction(161492299,10**9)/log_lower(59)
    reduced=answer
    for m,y in BASELINE.items():
        check_memory(2*GIB)
        a,b=count(rows[m])
        print(m,len(rows[m]),billion(a),billion(b),flush=True)
        assert billion(a)==billion(b)==y
        term=b/log_lower(59 if m==83 else 73)
        answer+=term
        if m!=59:
            reduced+=term
    print('Upper coefficient per billion',billion(answer),flush=True)
    assert billion(answer)==273795497
    print('After dropping 59*73^k, per billion',billion(reduced),flush=True)


if __name__=='__main__':
    assert __debug__ and len(argv)==1
    main()
