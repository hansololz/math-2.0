"""Verify the additional four-prime exclusions. Use replay for a second
factorization and rounding path, table to verify the period inputs and
arithmetic with exact fractions, or gpu to check the fixed-point bound.
Requires the earlier witness checks documented in high-powers.md.
"""
from concurrent.futures import ThreadPoolExecutor
from csv import DictReader
from datetime import datetime
from fractions import Fraction
from hashlib import sha256
from math import prod
from struct import unpack_from
from sys import argv, byteorder
import json

from audit_quartic import supersets, lower
from check_quartic60 import cases, inputs, GPU, mass, lower_log, ceiling
from memory_guard import check_memory, GIB
from quartic60 import families, prime, guard
from quartic_extend import BASE, FILE, B, HERE, LOCAL, Inputs, references, previous, lines
from wide import reblock, term
from singleton_bridge import Reverse, PS, WORK


def supplement(z,helper,until):
    """A further mixed product in the subsequently extended interval."""
    guard(until)
    d=131**2*401*523
    assert d==3599056403
    i=(d-1)//B
    doc=json.loads((HERE/'adjacent-3667.json').read_text())
    rows={r[0]:r for r in doc['blocks']}
    assert doc['meeting']<=i*B and rows[i][3:5]==rows[i][5:7]
    record=next(r for r in lines(WORK/'adjacent-3667.jsonl') if r['i']==i-1)
    seed=bytes.fromhex(record['direct']['last'])
    assert sha256(seed).hexdigest()==rows[i-1][4]==rows[i-1][6]
    data=z.ready(i,helper)
    cap=4*(B+1)+7400*B
    buf,r=reblock(z.lib,i,data.views,z.s,seed,1,cap)
    assert not r['jumps'] and r['sha256']==rows[i][3]
    raw=term(buf,d)
    del buf
    buf,r=Reverse('auditstream38635.dll',PS,cap).run(i,data,seed)
    assert r['sha256']==rows[i][5] and term(buf,d)==raw
    residue=int.from_bytes(raw,'little')%72
    assert residue%3==sum(raw)%3
    print('Supplement',d,'mod 72',residue,'block digest',r['sha256'],flush=True)


def witnesses():
    refs=references()
    ds={}
    with FILE.open(encoding='ascii') as f:
        for r in DictReader(f):
            n=int(r['d'])
            assert 2000*B<n<=35865*B and n%2 and n not in ds
            assert r['residue']=='0' and r['block_sha256']==refs[(n-1)//B][0]
            ds[n]=r['block_sha256']
    assert len(ds)==37 and BASE in ds
    return refs,ds


def replay(until):
    check_memory(47*GIB)
    refs,ds=witnesses()
    by_block={}
    for d in ds:
        by_block.setdefault((d-1)//B,[]).append(d)
    seeds=previous(by_block,refs)
    saved={}
    for i,sig,terms in lines(LOCAL):
        for d in by_block.get(i,[]):
            assert sig==ds[d] and d not in saved
            saved[d]=bytes.fromhex(terms[str(d)])
    assert saved.keys()==ds.keys()
    guard(until)
    z=Inputs(36669,lambda:guard(until),True)
    count=0
    with ThreadPoolExecutor(1) as helper:
        for i in sorted(by_block):
            guard(until)
            seed=seeds[i] if i in seeds else bytes.fromhex(z.old[i-1]['last'])
            sig,start,_=refs[i]
            assert not start or sha256(seed).hexdigest()==start
            data=z.ready(i,helper)
            buf,row=reblock(z.lib,i,data.views,z.s,seed,1,4*(B+1)+6800*B)
            assert not row['jumps'] and row['sha256']==sig
            for d in by_block[i]:
                a,b=unpack_from('<II',buf,4*(d-1-i*B))
                assert 4*(B+1)<=a<b<=len(buf)
                assert buf[a:b]==saved[d] and sum(buf[a:b])%3==0
                count+=1
            del buf,data
            print('Replayed',i,'confirmed',count,'of',len(ds),flush=True)
        supplement(z,helper,until)
    assert count==len(ds)


def count(mode,until):
    guard(until)
    _,ds=witnesses()
    old=list(map(int,(HERE/'high-powers.txt').read_text().split()))
    ps=[p for p in range(3,998,2) if prime(p)]
    caps,sets=supersets(old+list(ds),ps)
    fam=cases()
    assert fam==families()
    # The previous coefficient already handled outside factors m.
    # Retain a subset of those cases rather than enlarging their caps.
    keep=[i for i,(s,m) in enumerate(fam)
          if all(m*prod(s)**20%d for d in ds)]
    assert max(caps.values())<=20
    assert {tuple(sorted(s)) for s in sets}=={fam[i][0] for i in keep}
    print('Four-prime sets',len(sets),'minimum maximum',min(map(max,sets)),
          'remaining cases',len(keep),flush=True)
    if mode=='sets':
        return
    tests=inputs(fam,until,mode=='table')
    dev=GPU() if mode=='gpu' else None
    total=Fraction()
    active=0
    sig=sha256()
    try:
        for index,i in enumerate(keep):
            guard(until)
            s,m=fam[i]
            left,y=mass(s,m,tests[i],dev,index==0)
            active+=bool(left)
            total+=y/(24*prod((lower if dev else lower_log)(p) for p in s))
            sig.update(f'{i} {left} {ceiling(y.numerator*10**12,y.denominator)}\n'.encode())
    finally:
        if dev:
            dev.g.close()
    print('Active',active,'per billion',ceiling(total.numerator*10**9,total.denominator))
    print('Case digest',sig.hexdigest())


if __name__=='__main__':
    assert __debug__ and byteorder=='little' and argv[1] in ('sets','replay','table','gpu','check')
    until=datetime.fromisoformat(argv[2])
    if argv[1]=='replay':
        replay(until)
    else:
        count(argv[1],until)
