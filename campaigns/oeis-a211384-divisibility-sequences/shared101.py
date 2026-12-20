"""Reconstruct two shared divisors and selected predecessor primes.

Run bounds, recover (with an absolute UTC cutoff), write, match or check,
followed by the key 23, 43, 2322 or 2956 and first block. The upper seed
depends on completed partial refinements with the stated parameters.
"""
from collections import Counter
from datetime import datetime
from hashlib import sha256
from math import lcm
from sys import argv,byteorder
import json

from bridge_records import audit_suffix,trajectory
from front_terms import lookup
from singleton_bridge import (B,HERE,WORK,Plan,table,read_terms,recover,
                              factors,lines)
from singleton_bounds import STAGES

# Origin, upper exponent threshold, target and bound ledgers.
JOBS={
    3574:(30243,48000,3574057633,[(35865,35850)]),
    23:(21475,39700,23*101**4,[(24948,23934)]),
    43:(24948,41700,43*59*101**3,[(26114,26114),(27400,26139)]),
    2322:(21475,39700,2322682889,[(24948,23934)]),
    2956:(29164,44300,2956198547,[(29562,29562)]),
}
REFINE={43:42010,2322:40050,2956:44700}


def make_plan(key,first):
    origin,goal,n,stages=JOBS[key]
    stop=(n+B-1)//B
    assert origin<=first<stop<=stages[-1][1]
    return Plan(first,stop,goal,WORK/f'shared-{key}-{first}-{goal}.jsonl',
                tuple(n+j for j in (-2,-1,0,1)))


def upper(key,plan,summary):
    origin,goal,_,stages=JOBS[key]
    source={43:'singleton-1',2956:'singleton-2',3574:'adjacent-3024'}.get(key,'bridge-records')
    row=json.loads((HERE/(source+'.json')).read_text())['blocks'][-1]
    assert row[0]+1==origin and row[4]==row[6]
    hist=summary['histogram']
    assert all(v>=goal and c>0 for v,c in hist)
    count=(plan.first-origin)*B
    k=sum(c for v,c in hist)
    assert k<=summary['checked']<=count==summary['skipped']
    assert len(bytes.fromhex(summary['hash']))==32
    for (stop,last),sig in zip(stages,summary['signatures'],strict=True):
        assert sha256(bytes(table(stop)[1])).hexdigest()==sig
    y=(1<<row[7])+((count-k)<<(goal-1))+sum(c<<v for v,c in hist)
    if key in REFINE:
        peaks=summary['peaks']
        assert len(set(n for n,_,_,_ in peaks))==len(peaks)
        assert Counter(b for _,b,_,_ in peaks)==Counter({v:c for v,c in hist if v>=REFINE[key]})
        for n,b,exact,digest in peaks:
            assert origin*B<n<=plan.first*B and 0<exact<=b
            assert len(bytes.fromhex(digest))==32
            y+=(1<<exact)-(1<<b)
    return y


def exact_peaks(plan,pairs):
    rows,_=table(plan.stop)
    _,terms=read_terms(rows)
    peaks=[]
    for n,b in sorted(pairs):
        keys=[n//p for p in factors(n)]
        assert all(1<=d<=len(rows)*B for d in keys)
        a=[terms[d] for d in keys]
        m=lcm(*a)
        assert m.bit_length()<=b
        data=''.join(f'{d} {v:x}\n' for d,v in zip(keys,a,strict=True))
        peaks.append([n,b,m.bit_length(),sha256(data.encode('ascii')).hexdigest()])
    return peaks


def seeds(key,plan):
    origin,goal,_,stages=JOBS[key]
    sigs=[]
    h=sha256()
    checked=0
    hist=Counter()
    peaks=[]
    start=origin
    for stop,last in stages:
        assert STAGES[STAGES.index(stop)-1]==start<last<=stop
        gpu=json.loads((WORK/f'singleton-coarse-{stop}.json').read_text())
        sigs.append(gpu['signature'])
        file=WORK/f'partial-refine-{stop}-{last}-{goal}.jsonl'
        assert file.read_bytes().endswith(b'\n')
        for i,r in zip(range(last-1,start-1,-1),lines(file),strict=True):
            j,peak,digest=gpu['blocks'][i-start]
            assert i==j==r['i'] and goal==r['goal'] and r['digest']==digest
            pairs=r['pairs']
            assert len({n for n,v in pairs})==len(pairs)<=r['count']<=B
            assert all(i*B<n<=(i+1)*B and goal<=v<=peak for n,v in pairs)
            if i<plan.first:
                checked+=r['count']
                hist.update(v for n,v in pairs)
                if key in REFINE:
                    peaks.extend((n,v) for n,v in pairs if v>=REFINE[key])
                h.update(json.dumps(r,sort_keys=True,separators=(',',':')).encode('ascii')+b'\n')
        start=last
    assert start>=plan.stop
    s=dict(histogram=sorted([v,c] for v,c in hist.items()),signatures=sigs,
           skipped=(plan.first-origin)*B,checked=checked,hash=h.hexdigest())
    if key in REFINE:
        s['peaks']=exact_peaks(plan,peaks)
    y=upper(key,plan,s)
    s['upper']=hex(y)
    print('Skipped',s['skipped'],'checked',checked,'retained',sum(hist.values()),
          'upper bits',y.bit_length(),flush=True)
    return b'\x01',y.to_bytes((y.bit_length()+7)//8,'little'),s


def operands(plan):
    n=plan.points[2]
    keys=[n//p for p in factors(n)]
    if keys==[1]:
        return {'1':hex(1)}
    found=lookup(keys)
    return {str(d):hex(found[d]) for d in keys}


def audit(key,plan,doc):
    y=upper(key,plan,doc['bounds'])
    assert y==int(doc['bounds']['upper'],16)
    t=audit_suffix(plan,doc)
    n=plan.points[2]
    a={int(i):int(v,16) for i,v in doc['operands'].items()}
    assert set(a)=={n//p for p in factors(n)}
    _,bits=table(plan.stop)
    assert all(bits[(i-1)//B]<=v.bit_length()<=bits[(i+B-1)//B] for i,v in a.items())
    m=lcm(*a.values())
    if key in (2322,2956,3574):
        target={2322:10201*59**75,2956:667*101**51,3574:149683*101**97}[key]
        assert (target-1)%n==0 and factors(n)==[n]
        assert a=={1:1} and t[n]==t[n-1]+1
    assert t[n]==(1+t[n-1]//m)*m
    print('Upper bits',y.bit_length(),'index',n,'term bits',t[n].bit_length(),
          'modulus bits',m.bit_length(),'gap bits',(t[n]-t[n-1]).bit_length(),
          'mod 72',t[n]%72)


def main(mode,key,first):
    plan=make_plan(key,first)
    path=HERE/f'shared-{key}.json'
    if mode=='check':
        return audit(key,plan,json.loads(path.read_text()))
    initial=seeds(key,plan)
    if mode=='bounds':
        return
    if mode=='recover':
        return recover(plan,datetime.fromisoformat(argv[4]),initial)
    assert mode in ('write','match')
    doc=trajectory(plan,*initial)
    doc['operands']=operands(plan)
    audit(key,plan,doc)
    if mode=='write' and not path.exists():
        with path.open('x',encoding='ascii',newline='') as f:
            json.dump(doc,f,indent=1)
            f.write('\n')
    assert doc==json.loads(path.read_text())


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    main(argv[1],int(argv[2]),int(argv[3]))
