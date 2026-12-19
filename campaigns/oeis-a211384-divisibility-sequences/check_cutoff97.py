"""For each exponent certify either a positive exclusion or failure
of every pair through a specified bound. Use the independent factor
coverage checks in cutoff97.py full and long97.py cpu before this.
"""
from collections import Counter
from datetime import datetime
from math import gcd
from sys import argv
import json

from cutoff97 import HERE,guard,added,cases,lists,put,lookup,operands,maximal
from long97 import extended,LAST
from check14243 import split
from mixed_tail import period
from wide_records import prefix

SMALL=HERE/'cutoff97-index.json'
TABLE=HERE/'cutoff97-results.csv'


def indices(ins,a,table):
    want={d for _,_,_,ds,_ in ins for d in ds if d<=50000000 and d not in a}
    if table:
        terms=lookup(want)
        put(SMALL,{str(i):hex(terms[i]) for i in sorted(want)})
    data={int(i):int(x,16) for i,x in json.loads(SMALL.read_text()).items()}
    assert data.keys()==want and all(x>1 for x in data.values())
    a.update(data)


def classify(ins,a):
    limits=Counter()
    successes=0
    exact=0
    calls=0
    text='m,p,k,failed_through,d,e,g,t\n'
    for m,p,k,ds,es in ins:
        guard()
        n=m*p**k
        assert LAST<n-1 and all(n%d==0 for d in ds) and all((n-1)%e==0 for e in es)
        left=[d for d in ds if d in a]
        right=[e for e in es if e in a]
        pairs=[(max(d,e),d,e,gcd(a[d],a[e])) for d in left for e in right]
        calls+=len(pairs)
        best=min([z for z in pairs if z[3]>1]+[(LAST+1,0,0,0)])
        v,d,e,g=best
        # For failure use a bounding term only if its own index
        # divides the required side and its gcds are all one.
        if d:
            left_ok=[x for x in left if x<v]
            right_ok=[y for y in right if y<v]
        else:
            left_ok,right_ok=left,right
        missing=[x for side,ok in [(ds,left_ok),(es,right_ok)] for x in side
                 if not any(h%x==0 for h in ok)]
        cap=min(missing+[v])-1
        assert p**(k+1)>cap
        assert all(any(h%x==0 for h in ok) for side,ok in [(ds,left_ok),(es,right_ok)]
                   for x in side if x<=cap)
        assert all(gcd(a[x],a[y])==1 for x in maximal(left_ok) for y in maximal(right_ok))
        t=0
        if d:
            assert g>1 and n%d==0 and (n-1)%e==0 and a[d]%g==a[e]%g==0
            t=period(e,p)
            assert t>0 and pow(p,t,e)==1 and m*pow(p,k,e)%e==1
            assert all(pow(p,t//q,e)!=1 for q in split(t))
            print('Exclusion',m,p,k,'failed through',cap,'witness',d,e,g,'period',t,flush=True)
            successes+=1
            exact+=int(cap+1==v)
        else:
            limits[cap]+=1
        text+=','.join(map(str,(m,p,k,cap,d,e,g,t)))+'\n'
    print('Comparisons',calls,'excluded',successes,'exact',exact,'unresolved',sum(limits.values()))
    print('Failed through',sorted(limits.items()))
    return text


if __name__=='__main__':
    assert __debug__ and argv[1] in ('pilot','write','check','table')
    added.until=datetime.fromisoformat(argv[2])
    guard()
    ins,_=lists(cases())
    a=operands(ins,'table' if argv[1]=='table' else 'check')
    indices(ins,a,argv[1] in ('pilot','table'))
    if argv[1]!='pilot':
        e=67*45138343
        assert a[1679]==prefix(1679)[1679]==284428312960772
        assert a[e].bit_length()==45258 and a[e]%72==32
        assert gcd(a[e],a[1679])==4 and 1679==23*73
        assert (23*73**62-1)%e==0 and pow(73,496521762,e)==1
        assert all(pow(73,496521762//p,e)!=1 for p in split(496521762))
    all_rows=extended(ins)
    if argv[1]!='pilot':
        for key,e in [(2514,2514653074),(2515,2515865158)]:
            data=json.loads((HERE/f'adjacent-{key}.json').read_text())
            assert e not in a and pow(59,43,e)==1
            a[e]=int(data['terms'][str(e)],16)
            assert a[e]>a[e//2] and a[e]%a[e//2]==0 and a[e]%3==0
        assert a[59]==prefix(59)[59]==3757 and a[59]%17==0
        assert gcd(a[59**5],a[2514653074])==1
        assert gcd(a[59],a[2515865158])==17
    text=classify(all_rows,a)
    if argv[1]=='write' and not TABLE.exists():
        with TABLE.open('x',encoding='ascii',newline='') as f:
            f.write(text)
    if argv[1]!='pilot':
        assert TABLE.read_text()==text
