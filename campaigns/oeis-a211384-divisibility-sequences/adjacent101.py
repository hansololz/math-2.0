"""Continue from verified block endpoints to selected divisors or predecessors."""
from datetime import datetime
from math import gcd, lcm
from sys import argv,byteorder
import json

from bridge_records import audit_suffix,trajectory
from front_terms import lookup
from singleton_bridge import B,HERE,WORK,Plan,factors,lines,digest,recover

# target divisor, exponent case, previous checked endpoint and seed ledger
JOBS={
    3586:(59**2*101**3,59**2*101**3,'shared-3574',None),
    2348:(2348595131,59**29,'shared-2322','shared-2322-22907-39700'),
    2661:(2661218842,11*73**74,'shared-43','shared-43-25935-41700'),
    2124:(2124701602,10201*59**55,'pair101-records','pair101'),
    2510:(2510298074,3*101**48,'singleton-1','singleton-bridge-24948-24698-40900'),
    2514:(2514653074,59**43,'adjacent-2510','adjacent-2510'),
    2515:(2515865158,59**43,'adjacent-2514','adjacent-2514'),
    2956:(2956198547,667*101**51,'singleton-2','singleton-bridge-29164-28539-43500'),
    3017:(29*101**4,667*101**51,'adjacent-2956','adjacent-2956'),
    3024:(67*45138343,23*73**62,'adjacent-3017','adjacent-3017')
}


def setup(k):
    n,case,source,ledger=JOBS[k]
    if k==3586:
        assert n==3586477781 and factors(n)==[59,101]
    elif k==2348:
        assert (case-1)%n==0 and factors(n)==[29,80986039]
    elif k==3024:
        assert (case-1)%n==0 and factors(n)==[67,45138343]
    elif k==3017:
        assert case%n==0 and factors(n)==[29,101]
    else:
        assert (case-1)%n==0 and factors(n)==([n] if k==2956 else [2,n//2])
    doc=json.loads((HERE/(source+'.json')).read_text())
    if k==3586:
        ledger=f"shared-3574-{doc['blocks'][0][0]}-48000"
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
    if k==3586:
        prev=json.loads((HERE/'shared-3574.json').read_text())
        e=3574057633
        a=lookup([n//p for p in (59,101)])
        modulus=lcm(a[n//59],a[n//101])
        assert (149683*101**97)%n==0 and (149683*101**97-1)%e==0
        assert t[n]==modulus*(1+t[n-1]//modulus)
        print('Index',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'gcd at',e,gcd(t[n],int(prev['terms'][str(e)],16)),
              'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
    if k in (2348,2661):
        from audit_cutoffs import terms
        a=terms()
        modulus=lcm(*(a[n//p] for p in factors(n)))
        assert t[n]==modulus*(1+t[n-1]//modulus) and (case-1)%n==0
        ds=[59**5] if k==2348 else [73**5,11*73**4]
        assert all(case%d==0 for d in ds)
        print('Predecessor divisor',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'gcds',[(d,gcd(t[n],a[d])) for d in ds],
              'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
    if k in (2514,2515):
        from check_progressions import get_terms
        half=int(json.loads((HERE/'cutoff97-upper.json').read_text())[str(n//2)],16)
        mod=lcm(3,half)
        assert half%3==1 and t[n]==(1+t[n-1]//mod)*mod
        x=get_terms()[59**5]
        assert gcd(x,mod)==1 and (case-1)%n==0 and pow(59,43,n)==1
        print('Predecessor divisor',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'gcd at 59^5',gcd(x,t[n]),'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
    if k==3024:
        from check_progressions import get_terms
        a=lookup([67,45138343])
        mod=lcm(a[67],a[45138343])
        assert t[n]==(1+t[n-1]//mod)*mod
        terms=get_terms()
        ds=[73**5,23*73**4]
        assert all(case%d==0 for d in ds)
        print('Predecessor divisor',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'gcds',[(d,gcd(t[n],terms[d])) for d in ds],
              'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
    if k==3017:
        a=lookup([n//29,n//101])
        m=lcm(a[n//29],a[n//101])
        assert t[n]==(1+t[n-1]//m)*m
        e=JOBS[2956][0]
        prior=json.loads((HERE/'adjacent-2956.json').read_text())
        assert (case-1)%e==0
        print('Index',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'gcd at',e,gcd(t[n],int(prior['terms'][str(e)],16)),
              'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
    if k==2956:
        assert factors(n)==[n] and t[n]==t[n-1]+1 and t[n]%3==1
        print('Prime',n,'bits',t[n].bit_length(),'mod 72',t[n]%72,
              'including first block',lo+1,plan.stop*B,
              'composites',sum(B-r[1] for r in doc['blocks']))
        return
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
    if k not in (2348,2514,2515,2661,2956,3017,3024,3586):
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
