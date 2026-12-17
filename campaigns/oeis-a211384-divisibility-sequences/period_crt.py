"""CRT on all retained periods for binary and pure-59 exponents."""
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import prod, isqrt
from sys import argv
import json

from check_orders import bound, S
from stream_records import HERE, records
from memory_guard import check_memory,GIB

CORE = (2,3,5,7,13,17,19,29,37,43)


def factor(n):
    factors = {}
    for p in range(2,isqrt(n)+1):
        if p*p>n:
            break
        if n%p:
            continue
        u = 1
        while n%p==0:
            n //= p
            u *= p
        factors[p] = u
    if n>1:
        factors[n] = n
    return factors


def graph_mass(single,edges):
    # A vertex records whether q divides the exponent. A singleton
    # condition q^a not dividing it may leave some nonzero valuation.
    vs = sorted(set(single).union(*(set(e) for e in edges)))
    zero,positive = {},{}
    den = 1
    for p in vs:
        u = single.get(p,p)
        den *= u
        zero[p] = u-u//p
        positive[p] = u//p-int(p in single)
    linked = set().union(*map(set,edges))
    free = prod(zero[p]+positive[p] for p in set(vs)-linked)
    adj = {p:set() for p in linked}
    for p,q in edges:
        adj[p].add(q)
        adj[q].add(p)

    @lru_cache(maxsize=200000)
    def weight(nodes):
        if not nodes:
            return 1
        p = max(nodes,key=lambda x:(len(adj[x]&nodes),x))
        rest = nodes-{p}
        near = rest&adj[p]
        if not near or not positive[p]:
            return (zero[p]+positive[p])*weight(rest)
        # Factor disconnected components before branching on p.
        done,front = {p},{p}
        while front:
            v = front.pop()
            new = (adj[v]&nodes)-done
            front.update(new)
            done.update(new)
        if len(done)<len(nodes):
            return weight(frozenset(done))*weight(nodes-done)
        return (zero[p]*weight(rest)
                +positive[p]*prod(zero[v] for v in near)*weight(rest-near))

    result = Fraction(free*weight(frozenset(linked)),den)
    weight.cache_clear()
    return result


def full(periods):
    heights = dict.fromkeys(CORE,1)
    tests = []
    seen = set()
    for t in sorted(periods):
        if any(t%u==0 for u in seen):
            continue
        seen.add(t)
        f = factor(t)
        assert prod(f.values())==t
        g = 1
        for p in CORE:
            u = f.pop(p,1)
            heights[p] = max(heights[p],u)
            g *= u
        assert len(f)<=1 or (len(f)==2 and all(p==u for p,u in f.items()))
        tests.append((g,f))
    choices = []
    for p,u in heights.items():
        a = 1
        options = []
        while a<u:
            options.append((a,u//a-u//(p*a)))
            a *= p
        options.append((u,1))
        choices.append(options)
    acc,weights = Fraction(),0
    for state in product(*choices):
        m = prod(d for d,w in state)
        w = prod(w for d,w in state)
        weights += w
        single,edges = {},set()
        for g,f in tests:
            if m%g:
                continue
            if not f:
                break
            if len(f)==1:
                p,u = next(iter(f.items()))
                single[p] = min(single.get(p,u),u)
            else:
                edges.add(tuple(sorted(f)))
        else:
            check_memory(GIB)
            acc += w*graph_mass(single,edges)
    assert weights==prod(heights.values())
    return acc/weights


def controls():
    for periods in ({11*23,11*31,23*31,2*11,3*23},
                    {11**2,11*23,2*23*31,6,3*31},
                    {2,9,11,11*23,31**2,3*23}):
        from math import lcm
        m = lcm(*periods)
        expected = Fraction(sum(all(x%u for u in periods) for x in range(m)),m)
        assert full(periods)==expected


def calculate(tests):
    controls()
    values = {}
    for p in (2,59):
        periods = {int(r['t']) for r in records('orders') if int(r['p'])==p}
        if p==2:
            periods.update((37,53,73))
        periods.update(t for b,t,d,x in tests if b==p)
        v = full(periods)
        assert 0<=v<=Fraction(bound(periods)[0],S)
        print('Base',p,'periods',len(periods),'denominator bits',v.denominator.bit_length(),
              'upper per billion',-(-v.numerator*10**9//v.denominator),flush=True)
        values[p] = v
    return values


if __name__=='__main__':
    if not __debug__ or argv[1:] not in ([],['--combined'],['--pilot']):
        raise ValueError('Use assertions and optionally --combined or --pilot')
    if '--pilot' in argv:
        from check_prime_periods import from_ledger
        alltests = from_ledger()
    else:
        alltests = json.loads((HERE/'prime-periods.json').read_text())
    from check_prime_periods import validate
    validate(alltests)
    answers = calculate(alltests)
    if '--combined' in argv:
        from check_lift import main
        main(False,False,answers[59])
