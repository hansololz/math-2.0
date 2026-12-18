"""Reconstruct the shared index divisor of the 149683 * 101^k family.
Use the verified binary sieve inputs through block 10740 for all moduli.
Only the 32233-bit starting bound requires the extended continuation.
"""
from collections import Counter
from datetime import datetime
from hashlib import sha256
from math import lcm
from sys import argv
import json

from binary_bridge import Plan, PLANS, archive, main, seeds, lines, B, WORK
from bridge_records import audit_suffix, trajectory
from front_terms import lookup
from stream_records import HERE, records

BASE, END, GOAL=14582,15270,32500
TARGET=43*59**2*101**2
PATH=HERE/'outer-records.json'


def plan(first,summary):
    assert BASE<=first<END and (END-1)*B<TARGET<=END*B
    row=next(r for r in records('continuation') if int(r['end'])==BASE*B)
    assert int(row['end'])==BASE*B and int(row['bits'])==32233
    count=(first-BASE)*B
    assert summary['skipped']==count and summary['checked']<=count
    hist=summary['histogram']
    assert all(b>=GOAL and c>0 for b,c in hist)
    total=sum(c for b,c in hist)
    assert total<=summary['checked']
    upper=2**32233+((count-total)<<(GOAL-1))+sum(c<<b for b,c in hist)
    exponent=upper.bit_length()
    print('Checked',summary['checked'],'kept',total,'upper exponent',exponent,flush=True)
    # The generic bridge interprets goal+31 as a power of two.
    result=Plan(first,END,exponent-31,WORK/f'outer-{first}.jsonl',
                tuple(TARGET+j for j in (-2,-1,0,1)))
    assert 2**result.bound>upper
    return result


def compare(first):
    _,bits=archive()
    gpu=json.loads((WORK/'binary-coarse.json').read_text())
    sig=sha256(bytes(bits)).hexdigest()
    assert gpu['signature']==sig
    a=WORK/f'binary-filter-{GOAL}-{END}.jsonl'
    b=WORK/'outer-cascade.jsonl'
    assert a.read_bytes().endswith(b'\n') and b.read_bytes().endswith(b'\n')
    h=sha256()
    checked=0
    hist=Counter()
    for i,r,s in zip(range(END-1,BASE-1,-1),lines(a),lines(b),strict=True):
        j,cap,key=gpu['blocks'][i-10740]
        assert r['bits']==sig and s['digest']==key
        assert i==j==r['i']==s['i'] and r['goal']==s['goal']==GOAL
        assert r['pairs']==s['pairs'] and r['count']==s['count']
        assert len({n for n,v in r['pairs']})==len(r['pairs'])<=r['count']<=B
        assert all(i*B<n<=(i+1)*B and GOAL<=v<=cap for n,v in r['pairs'])
        if i<first:
            h.update(json.dumps(s,sort_keys=True,separators=(',',':')).encode('ascii')+b'\n')
            checked+=r['count']
            hist.update(v for n,v in r['pairs'])
    return dict(skipped=(first-BASE)*B,checked=checked,input=sig,hash=h.hexdigest(),
                histogram=sorted([v,c] for v,c in hist.items()))


def factors():
    return [TARGET//p for p in (43,59,101)]


def audit(first,doc):
    p=plan(first,doc['bounds'])
    t=audit_suffix(p,doc)
    a={int(k):int(x,16) for k,x in doc['operands'].items()}
    assert sorted(a)==sorted(factors()) and all(v>0 for v in a.values())
    modulus=lcm(*a.values())
    assert t[TARGET]==t[TARGET-1]+modulus-t[TARGET-1]%modulus
    print('Target',TARGET,'bits',t[TARGET].bit_length(),'mod 72',t[TARGET]%72)


def run(mode,first):
    if mode=='check':
        return audit(first,json.loads(PATH.read_text()))
    summary=compare(first)
    p=plan(first,summary)
    if mode=='bounds':
        return
    if mode=='recover':
        PLANS['outer']=p
        return main('outer',datetime.fromisoformat(argv[3]))
    assert mode in ('write','match')
    rows,_=archive()
    doc=trajectory(p,*seeds(rows,p),summary)
    a=lookup(factors())
    doc['operands']={str(i):hex(a[i]) for i in factors()}
    audit(first,doc)
    if mode=='write' and not PATH.exists():
        with PATH.open('x',encoding='ascii',newline='') as f:
            json.dump(doc,f,indent=1)
            f.write('\n')
    assert doc==json.loads(PATH.read_text())


if __name__=='__main__':
    assert __debug__
    run(argv[1],int(argv[2]))
