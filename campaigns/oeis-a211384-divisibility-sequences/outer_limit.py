"""Classify crossed-divisor cutoffs for the first 108 candidates.
The full check also proves completeness of the factor lists up to CAP.
"""
from collections import Counter
from datetime import datetime
from math import gcd
from sys import argv
import json

from front_limit import CERT,HERE,TIP,LIMIT,inputs,sieve
from front_terms import earlier
from wide_records import prefix

CAP=2**32-1
OUTER=2138539682
ADDITIONAL=[2322682889,2956198547,3574057633,4107063943]


def maximal(vals):
    return [v for v in vals if not any(w>v and w%v==0 for w in vals)]


def check():
    data=json.loads(CERT.read_text())
    rows,rem=inputs(sorted(data['primes']+ADDITIONAL),CAP,False)
    terms=earlier()
    for extra in [data['small'],json.loads((HERE/'front-tip.json').read_text()),
                  json.loads((HERE/'front-outer.json').read_text())]:
        terms.update({int(d):int(v,16) for d,v in extra.items()})
    assert terms[OUTER]%terms[OUTER//2]==terms[OUTER]%3==0
    shared=1526916283
    terms[shared]=int(json.loads((HERE/'outer-records.json').read_text())['terms'][str(shared)],16)
    assert terms[shared]>0 and terms[shared]%72==8
    unknown=Counter()
    new=[]
    all_pairs=0
    for m,p,k,ds,es in rows:
        n=m*p**k
        assert all(n%d==0 for d in ds) and all((n-1)%e==0 for e in es)
        for group in ds,es:
            assert all(v in terms for v in maximal([i for i in group if i<=LIMIT]))
        miss=min([CAP+1]+[i for i in ds+es if i>LIMIT and i not in terms])
        a,b=[maximal([i for i in group if i in terms]) for group in (ds,es)]
        assert all(any(x%d==0 for x in a) for d in ds if d<miss)
        assert all(any(x%e==0 for x in b) for e in es if e<miss)
        all_pairs+=len(a)*len(b)
        hits=[(d,e,gcd(terms[d],terms[e])) for d in a for e in b if gcd(terms[d],terms[e])>1]
        if hits:
            new.append((m,p,k,hits))
        else:
            unknown[miss]+=1
        if OUTER in b:
            print('New predecessor',m,p,k,a,b,hits)
    print('Residual bits',rem.bit_length(),'maximal pairs',all_pairs,'hits',new)
    print('First missing operand or CAP+1',sorted(unknown.items()))
    assert new==[
        (23,101,54,[(23696923,OUTER,1640),(104060401,OUTER,1640)]),
        (1067,101,70,[(1099331167,TIP,156228655),(1144664411,TIP,5387195)])]
    assert rem.bit_length()==38501 and all_pairs==258
    assert unknown=={2613873637:9,2124701602:1,2322682889:1,2393389223:15,
                     2510298074:1,3586477781:7,3850234837:9,4107063943:1,CAP+1:62}
    a=prefix(10201)
    assert a[11]==22 and gcd(a[11],terms[TIP])==11
    assert a[10201]==3042493721933775234238181379253
    assert gcd(a[10201],terms[OUTER])==41
    assert (1067*101**70)%11==(23*101**54)%10201==0
    period=1069269840
    assert pow(101,period,OUTER)==1 and (23*101**54-1)%OUTER==0
    assert 101**4==104060401 and 23*101**3==23696923
    # The original cutoff already tests all smaller divisors here.
    _,_,_,ds,es=next(r for r in rows if r[:3]==(23,101,54))
    assert all(v<=LIMIT for v in ds+es if v<OUTER)
    assert all(gcd(terms[d],terms[e])==1
               for d in maximal([d for d in ds if d<OUTER])
               for e in maximal([e for e in es if e<OUTER]))
    return rem


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','full')
    rem=check()
    if argv[1]=='full':
        assert sieve(rem,datetime.fromisoformat(argv[2]),CAP)==203280221
