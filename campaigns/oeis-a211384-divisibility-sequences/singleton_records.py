"""Export and check the two prime-factor reconstructions for the isolated cases."""
from collections import Counter
from hashlib import sha256
from math import gcd,lcm
from sys import argv
import json

from bridge_records import audit_suffix,trajectory
from singleton_bridge import (B,HERE,previous,table,read_bounds,make_plan,
                              read_terms,seeds)


def expand(plan):
    rows,_=table(plan.stop)
    _,terms=read_terms(rows)
    x,y,summary=seeds(plan)
    doc=trajectory(plan,x,y,summary)
    _,ps=read_bounds(plan.stop,plan.goal,plan.first)
    summary['histogram']=sorted([b,c] for b,c in Counter(b for _,b in ps).items())
    q=plan.points[2]
    n=2*q+1
    keys={d//p for d in (n,q-1) for p in prime_divisors(d)}
    doc['operands']={str(i):hex(terms[i]) for i in sorted(keys)}
    return doc


def prime_divisors(n):
    ans=[]
    p=2
    while p*p<=n:
        if n%p==0:
            ans.append(p)
            while n%p==0:
                n//=p
        p+=1
    if n>1:
        ans.append(n)
    return ans


def audit(plan,doc):
    _,bits=table(plan.stop)
    summary=doc['bounds']
    assert summary['input']==sha256(bytes(bits)).hexdigest()
    assert len(bytes.fromhex(summary['hash']))==32
    hist=summary['histogram']
    assert all(plan.goal<=b and c>0 for b,c in hist)
    origin,base_bits=previous(plan.stop)
    count=(plan.first-origin)*B
    k=sum(c for b,c in hist)
    assert k==summary['kept']<=summary['checked']<=count==summary['skipped']
    upper=(1<<base_bits)+((count-k)<<(plan.goal-1))+sum(c<<b for b,c in hist)
    assert upper==int(summary['upper'],16)
    t=audit_suffix(plan,doc)
    q=plan.points[2]
    n=2*q+1
    assert prime_divisors(q)==[q] and t[q]==t[q-1]+1 and t[q]%3==1
    a={int(k):int(x,16) for k,x in doc['operands'].items()}
    assert set(a)=={d//p for d in (n,q-1) for p in prime_divisors(d)}
    for i,x in a.items():
        assert bits[(i-1)//B]<=x.bit_length()<=bits[(i+B-1)//B]
    base=lcm(*(a[(q-1)//p] for p in prime_divisors(q-1)))
    assert t[q-1]==(t[q-2]//base+1)*base
    order=prime_divisors(n)
    modulus=lcm(*(a[n//p] for p in order))
    g=gcd(modulus,3*t[q])
    assert gcd(modulus,3)==1
    assert any(gcd(a[n//p],t[q])>1 for p in order)==(g>1)
    print('Upper seed bits',upper.bit_length(),'prime',q,'bits',t[q].bit_length(),
          'mod 72',t[q]%72,'gcd at',n,g)
    for p in order:
        print('Divisor',n//p,'gcd',gcd(a[n//p],t[q]))


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','write','match') and argv[2] in ('1','2')
    which=int(argv[2])
    plan=make_plan(which,int(argv[3]),int(argv[4]))
    path=HERE/f'singleton-{which}.json'
    if argv[1]!='check':
        doc=expand(plan)
        audit(plan,doc)
        if argv[1]=='write' and not path.exists():
            with path.open('x',encoding='ascii',newline='') as f:
                json.dump(doc,f,indent=1)
                f.write('\n')
        assert doc==json.loads(path.read_text())
    else:
        audit(plan,json.loads(path.read_text()))
