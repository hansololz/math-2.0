"""Use arbitrary additional periods after the prime-power CRT count."""
from datetime import datetime
from fractions import Fraction
from itertools import combinations
from math import gcd, lcm
from sys import argv

import check14243 as added
from check_front import operands
from check_tails101 import CASES
from recovered_limit import terms
from check14243 import (old_groups, certificates, records, MOD, S, count, bound,
                        billion, lower_log, guard, restrict)


def previously_omitted(archive):
    a=operands(archive)
    for item in records('front101'):
        m,p,k,d,e,g,t,use=map(int,item.values())
        if not use:
            assert g>1 and a[d]%g==a[e]%g==0
            yield m,p,k,d,e,t
    a,_=terms(5)
    extra=[(1067,101,70,1144664411,1410894614,352723653),
           (23,101,54,2393389223,2138539682,1069269840),
           (3,101,48,312181203,2510298074,627574518),
           (10201,59,55,714924299,2124701602,53117540),
           (10201,59,75,714924299,2322682889,1161341444)]
    for m,p,k,d,e,t in extra:
        assert gcd(a[d],a[e])>1
        yield m,p,k,d,e,t


def collect(archive):
    g=old_groups()
    x=certificates('check',g)
    out={key:set() for key in g}
    for m,cs in x.items():
        out[m,101].update(cs)
    n=0
    for m,p,k,d,e,t in previously_omitted(archive):
        assert CASES[m,p]<=k<t and d>1 and m*p**CASES[m,p]%d==0
        assert e>1 and m*pow(p,k,e)%e==1 and pow(p,t,e)==1
        assert (k,t) not in out[m,p]
        out[m,p].add((k,t))
        n+=1
    assert n==59 and sum(map(len,out.values()))==79
    print('Verified 54 omitted, 5 large, 20 new classes',flush=True)
    return g,out


def estimate(pairs,mod):
    guard()
    lo,hi=count(pairs,mod)
    cap=Fraction(bound(pairs,mod),S)
    assert 0<=lo<=hi and lo<=cap and cap-lo<Fraction(1,10**14)
    return lo,cap


def measure(groups,extras):
    base=total=Fraction()
    for (m,p),pairs in sorted(groups.items()):
        guard()
        old,upper=estimate(pairs,MOD)
        base+=upper/lower_log(p)
        active=[]
        saved=Fraction()
        for r,t in sorted(extras[m,p]):
            if any(r%h==s and t%h==0 for s,h in pairs):
                continue
            sub=restrict(pairs,r,t)
            mod=MOD//gcd(MOD,t)
            lo,hi=estimate(sub,mod)
            if lo:
                saved+=lo/t
                active.append((r,t))
        loss=sum((Fraction(1,lcm(t,h)) for (r,t),(b,h) in combinations(active,2)
                  if (r-b)%gcd(t,h)==0),Fraction())
        assert upper>saved>=loss
        new=upper-saved+loss
        print(m,p,len(extras[m,p]),len(active),billion(upper),billion(new),
              'gain at least',10**12*(saved-loss)//1,flush=True)
        total+=new/lower_log(p)
    assert billion(base)==386159488
    print('Linear',billion(total),'combined',billion(total)+227911722,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','measure')
    added.until=datetime.fromisoformat(argv[2])
    guard()
    g,x=collect(argv[1]=='check')
    if argv[1]=='measure':
        measure(g,x)
