"""Continue two already determined intervals to the next missing predecessors."""
from datetime import datetime
from math import gcd, lcm
from sys import argv,byteorder
import json

from bridge_records import audit_suffix,trajectory
from front_terms import lookup
from singleton_bridge import B,HERE,WORK,Plan,factors,lines,digest,recover

# target divisor, exponent case, previous checked endpoint and seed ledger
JOBS={
    2124:(2124701602,10201*59**55,'pair101-records','pair101'),
    2510:(2510298074,3*101**48,'singleton-1','singleton-bridge-24948-24698-40900')
}


def setup(k):
    n,case,source,ledger=JOBS[k]
    assert (case-1)%n==0 and factors(n)==[2,n//2]
    doc=json.loads((HERE/(source+'.json')).read_text())
    last=doc['blocks'][-1]
    assert doc['meeting']<=last[0]*B and last[3:5]==last[5:7]
    plan=Plan(last[0]+1,(n+B-1)//B,0,WORK/f'adjacent-{k}.jsonl',
              tuple(n+j for j in (-2,-1,0,1)))
    return plan,last[4],WORK/(ledger+'.jsonl')


def seeds(plan,sig,path):
    row=list(lines(path))[-1]
    assert row['i']==plan.first-1 and row['direct']['last']==row['reverse']['last']
    seed=bytes.fromhex(row['direct']['last'])
    assert digest(seed)==sig
    return seed,seed,dict(previous=sig)


def audit(k,plan,sig,doc):
    assert doc['bounds']==dict(previous=sig)
    assert doc['meeting']==plan.first*B+1
    assert all(r[3:5]==r[5:7] for r in doc['blocks'])
    # audit_suffix conservatively drops the block of first equality.
    # Here the seed was already known, so check that first block as well.
    from archive_summary import prime_counts
    from math import isqrt
    r=doc['blocks'][0]
    lo,hi=plan.first*B,(plan.first+1)*B
    for a,b,count in [(lo,hi,r[1]),(isqrt(lo),isqrt(hi),r[2])]:
        assert prime_counts(b)[0]-prime_counts(a)[0]==count
    t=audit_suffix(plan,doc)
    n,case=JOBS[k][:2]
    u=lookup([n//2])[n//2]
    assert doc['half']==hex(u)
    m=lcm(3,u)
    assert t[n]==(1+t[n-1]//m)*m
    keys=([714924299,1223853461,2095071179] if k==2124 else [312181203])
    terms=lookup(keys)
    assert all(case%d==0 for d in keys)
    print('Index',n,'half bits',u.bit_length(),'term bits',t[n].bit_length(),
          'mod 72',t[n]%72,'gcds',[(d,gcd(t[n],terms[d])) for d in keys])
    print('Including first block',lo+1,plan.stop*B,'composites',
          sum(B-r[1] for r in doc['blocks']))


def main(mode,k):
    plan,sig,file=setup(k)
    path=HERE/f'adjacent-{k}.json'
    if mode=='check':
        return audit(k,plan,sig,json.loads(path.read_text()))
    initial=seeds(plan,sig,file)
    if mode=='seed':
        print(plan.first,plan.stop,sig)
        return
    if mode=='recover':
        return recover(plan,datetime.fromisoformat(argv[3]),initial)
    assert mode in ('write','match')
    doc=trajectory(plan,*initial)
    d=plan.points[2]//2
    doc['half']=hex(lookup([d])[d])
    audit(k,plan,sig,doc)
    if mode=='write' and not path.exists():
        with path.open('x',encoding='ascii',newline='') as f:
            json.dump(doc,f,indent=1)
            f.write('\n')
    assert doc==json.loads(path.read_text())


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    main(argv[1],int(argv[2]))
