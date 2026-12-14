"""Generate and test necessary multipliers for all-length short returns."""
from collections import Counter
from hashlib import sha256
from itertools import product
from math import prod
from os import getenv
from pathlib import Path
from random import Random
from time import monotonic
import json
from sympy import factorint

from lattice import ball,candidates,spectral
from moments import initial,refined,modes_exclude


def controls():
    rng=Random(256174)
    # Small arbitrary ellipsoids. The diagonal is positive and the last
    # coordinate is integral, so the brute search in [-5,5]^n is exhaustive.
    for n in (2,3,4):
        for _ in range(4):
            rows=[[rng.randrange(1,5)*int(i==j) for j in range(n)]+[rng.randrange(-15,16)]
                  for i in range(n)]
            direct={a for a in product(range(-5,6),repeat=n)
                    if sum(sum(u*x for u,x in zip(a,c))**2 for c in zip(*rows))<=25}
            short=list(ball(rows,25,Counter(),monotonic()+5))
            assert len(short)==len(direct) and set(short)==direct
    # Include a known nonempty spectral box, before run-length screening.
    primes=(2,3,5,7)
    caps=(4,47,11,16)
    direct=set()
    for a in product(*(range(-c,c+1) for c in caps)):
        u=prod(p**x for p,x in zip(primes,a) if x>0)
        v=prod(p**(-x) for p,x in zip(primes,a) if x<0)
        s=1260*(u-v)//v
        if 0<s<35 and spectral(1260,s,u,v):
            direct.add((s,u,v,a))
    found=set(candidates(1260,34,primes,caps,Counter(),monotonic()+5))
    assert found==direct and any(row[-1]==(-4,47,-11,-16) for row in found)
    print('Controls passed: 12 ellipsoids and',prod(2*x+1 for x in caps),'exponent vectors',flush=True)


def cost(B,N,primes,exponents):
    # Every maximal prime power occurs. For the large primes (necessarily
    # of exponent one), large_neighbor forces at least two occurrences.
    return sum((p**e-1)*(1+(2*p*p>3*B+1)) for p,e in zip(primes,exponents))


def evaluate(b,stop,reference=None,trace=None):
    N=b*(b+1)
    f=factorint(N)
    primes=tuple(int(p) for p in f)
    exps=tuple(int(e) for e in f.values())
    P=cost(b,N,primes,exps)
    cap=(2*b+2-P)//2
    stats=Counter()
    left=[]
    sig=sha256()
    if cap<4 or max(p**e for p,e in zip(primes,exps))>=b:
        stats['direct']=1
        return stats,left,sig.hexdigest()
    caps=tuple(e*(cap-1) for e in exps)
    for s,u,v,z in candidates(N,b-1,primes,caps,stats,stop):
        if reference is not None:
            reference.discard((b,s,u,v))
        mx=min(2*b+2-2*s,2*s-P)
        mn=max(4,max((abs(a)+e-1)//e+1 for a,e in zip(z,exps)))
        if mn>mx or max(p**e for p,e in zip(primes,exps))>s:
            continue
        stats['runs']+=1
        sig.update(f'{s},{u},{v}\n'.encode())
        if trace is not None:
            trace.append((b,s,u,v))
        for r in initial(b,s,u,v):
            if monotonic()>stop:
                raise TimeoutError('moment check incomplete')
            survivor=next(refined(b,s,r,stats),None)
            if survivor is None:
                continue
            if b==114:
                from check_moments import special_114
                if special_114(s,u,v):
                    stats['p23']+=1
                    continue
            if any(modes_exclude(s,r[2],r[3],b,k)[0] for k in (3,4)):
                stats['Fourier']+=1
                continue
            left.append((s,u,v,z,mn,mx,survivor))
            stats['open']+=1
            break
    return stats,left,sig.hexdigest()


def main():
    assert __debug__
    start=monotonic()
    here=Path(__file__).resolve().parent
    if getenv('BF_CONTROL')=='1':
        controls()
    lo=int(getenv('BF_FROM','2'))
    hi=int(getenv('BF_SPECTRUM'))
    assert 2<=lo<=hi
    stop=start+int(getenv('BF_SEC','120'))
    ref=None
    if getenv('BF_COMPARE')=='1':
        data=here.parents[1]/'.local/bf-dec14/pub120.jsonl'
        ref={(row['b'],s,u,v) for row in map(json.loads,data.read_text().splitlines())
             if lo<=row['b']<=hi for s,u,v,k in row['candidates']}
        print('Comparison with published candidates',len(ref),flush=True)
    target=here/f'spectrum-{lo}-{hi}.jsonl'
    allstats=Counter()
    with target.open('w') as out:
        for b in range(lo,hi+1):
            if monotonic()>stop:
                raise TimeoutError('incomplete batch')
            stats,left,sig=evaluate(b,stop,ref)
            allstats.update(stats)
            out.write(json.dumps(dict(b=b,stats=stats,open=left,digest=sig),separators=(',',':'))+'\n')
            out.flush()
            if left or b%25==0 or b==hi or stats['leaves']>200000:
                print(b,'leaves',stats['leaves'],'spectral',stats['spectral'],
                      'run cap',stats['runs'],'open',len(left),'elapsed',
                      round(monotonic()-start,2),flush=True)
    print('Finished',lo,hi,dict(allstats))
    if ref is not None:
        print('Published tuples absent even before per-s cap',len(ref),sorted(ref)[:1])
