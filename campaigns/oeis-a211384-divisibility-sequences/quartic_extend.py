"""Test further divisors for the four large exponents in high-powers.md.
Uses only complete blocks. Partial runs have no exclusion effect unless
a positive witness is checked. Replay the selected blocks in reverse
factor order, comparing whole blocks to the earlier paired hashes.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from math import gcd, lcm, prod
from sys import argv, byteorder
from time import monotonic, process_time
import json

from binary_filter import archive
from check_quartic60 import cases
from continuation import LOG
from memory_guard import GIB, check_memory
from quartic60 import families
from singleton_bridge import Inputs, PS, Reverse, factors
from stream_records import HERE, WORK, B, lines, records
from wide import term, elapsed

LOCAL = WORK/'quartic-replay.jsonl'
FILE = HERE/'quartic-extra.csv'
BASE = 197**4
LATER = {
    'singleton-2':'singleton-bridge-29164-28539-43500',
    'shared-43':'shared-43-25935-41700',
    'shared-2322':'shared-2322-22907-39700',
    'shared-3574':'shared-3574-35280-48000',
    **{f'adjacent-{j}':f'adjacent-{j}' for j in (2348,2661,2956,3024,3209,3586)}
}


def references():
    base,_=archive()
    prefix=base+records('continuation')[:21475-len(base)]
    assert len(prefix)==21475
    refs={}
    for i,r in enumerate(prefix):
        assert int(r['end'])==(i+1)*B
        refs[i]=r['sha256'],r.get('seed'),None
    for label,ledger in LATER.items():
        doc=json.loads((HERE/(label+'.json')).read_text())
        rows=doc['blocks']
        for prev,r in zip(rows,rows[1:]):
            i=r[0]
            if i*B<doc['meeting']:
                continue
            assert prev[0]==i-1 and prev[4]==prev[6] and r[3:5]==r[5:7]
            assert i not in refs
            refs[i]=r[3],prev[4],ledger
    return refs


def members(s,m,refs):
    # Divisors of m*prod(s)^20 with arbitrary large exponents on s.
    # Only use divisors within the available numerical range.
    cap=35865*B
    ds={1}
    for p in range(3,998,2):
        if m%p and p not in s:
            continue
        prior=tuple(ds)
        a=p
        while a<=cap and (p in s or m%a==0):
            ds.update(k*a for k in prior if k*a<=cap)
            a*=p
        while m%p==0:
            m//=p
    assert m==1
    return {d for d in ds if d>2000*B and (d-1)//B in refs}


def plan(refs):
    fam=cases()
    assert fam==families()
    pool=defaultdict(set)
    for j,(s,m) in enumerate(fam):
        if prod(s)**20*m%BASE==0:
            pool[BASE].add(j)
        else:
            for d in members(s,m,refs):
                pool[d].add(j)
    assert len(pool[BASE])==13
    for d,js in pool.items():
        # Recheck the finite positive condition independently of generation.
        assert all(prod(fam[j][0])**20*fam[j][1]%d==0 for j in js)
    return fam,pool


def read(refs,pool,path):
    values={}
    if path.exists():
        for i,sig,data in lines(path):
            assert sig==refs[i][0]
            for key,raw in data.items():
                d=int(key)
                assert d in pool and (d-1)//B==i and d not in values
                x=bytes.fromhex(raw)
                y=int.from_bytes(x,'little')
                assert y>0 and y%3==sum(x)%3 and len(x)==(y.bit_length()+7)//8
                values[d]=y
    return values


def previous(req,refs):
    ledgers=defaultdict(set)
    for i in req:
        if (name:=refs[i][2]):
            ledgers[name].add(i)
    seeds={}
    # Inputs holds only through ceil(35865/2) blocks. Obtain the high
    # part of the prefix independently from the two-pass continuation.
    high={i for i in req if 17933<=i<21475}
    if high:
        for direct,reverse in lines(LOG):
            i=direct['end']//B
            if i in high:
                assert direct['end']==reverse['end']==i*B
                assert direct['sha256']==reverse['sha256']==refs[i-1][0]
                seed=bytes.fromhex(direct['last'])
                assert sha256(seed).hexdigest()==reverse['last']==refs[i][1]
                seeds[i]=seed
        assert high<=seeds.keys()
    for name,indices in ledgers.items():
        for row in lines(WORK/(name+'.jsonl')):
            i=row['i']+1
            if i in indices:
                assert row['direct']['last']==row['reverse']['last']
                seed=bytes.fromhex(row['direct']['last'])
                assert sha256(seed).hexdigest()==refs[i][1]
                seeds[i]=seed
        assert indices<=seeds.keys()
    return seeds


def known():
    # Read the earlier residue for the one newly detected pure power.
    a=[0,1,3]
    for n in range(3,197):
        b=lcm(*(a[j] for j in range(1,n) if n%j==0))
        a.append((a[-1]//b+1)*b)
    r,=[r for r in records('continuation-gcd') if int(r['n'])==BASE]
    assert factors(197)==[197]
    assert int(r['residue'])==449715<a[196]
    assert gcd(a[196],449715)==int(r['gcd'])==105
    return a[196]


def search(mode,until):
    def guard():
        check_memory(3*GIB)
        if datetime.now(timezone.utc)>=until or (WORK/'pause-quartic').exists():
            raise TimeoutError('quartic extension')
    guard()
    start,cpu=monotonic(),process_time()
    refs=references()
    fam,pool=plan(refs)
    values=read(refs,pool,LOCAL)
    gone=set().union(*(pool[d] for d,v in values.items() if v%3==0))
    print('A(196)',known(),'Targets',len(pool),'done',len(values),'excluded',len(gone),flush=True)
    always={j for j,(_,m) in enumerate(fam) if m==1}
    todo=defaultdict(list)
    for d,js in pool.items():
        if d not in values and js-gone:
            todo[(d-1)//B].append(d)
    if mode=='plan':
        print('Blocks',len(todo),'later',sum(i>=21475 for i in todo),
              'pure supports',sum(bool((js-gone)&always) for js in pool.values()))
        return
    if mode in ('write','check'):
        assert values[BASE]%known()==449715
        assert not todo
        data='d,residue,block_sha256\n'+''.join(
            f'{d},0,{refs[(d-1)//B][0]}\n' for d in sorted(values) if values[d]%3==0)
        if mode=='write' and not FILE.exists():
            with FILE.open('x',encoding='ascii',newline='') as out:
                out.write(data)
        assert data==FILE.read_text()
        print('New witnesses',len(data.splitlines())-1,'remaining pairs',len(fam)-len(gone))
        return
    assert mode=='run'
    if not todo:
        return
    check_memory(47*GIB)
    seeds=previous(todo,refs)
    z=Inputs(35865,guard,True)
    rev=Reverse('auditstream35865.dll',PS,4*(B+1)+6800*B)
    def priority(i):
        involved=set().union(*(pool[d] for d in todo[i]))
        return (BASE in todo[i],len(involved&always),len(involved),-i)
    with ThreadPoolExecutor(1) as helper:
        for i in sorted(todo,key=priority,reverse=True):
            guard()
            if all(pool[d]<=gone for d in todo[i]):
                continue
            sig,seedhash,_=refs[i]
            seed=seeds[i] if i in seeds else bytes.fromhex(z.old[i-1]['last'])
            assert not seedhash or sha256(seed).hexdigest()==seedhash
            view=z.ready(i,helper)
            buf,r=rev.run(i,view,seed)
            assert r['end']==(i+1)*B and r['sha256']==sig==sha256(buf).hexdigest()
            data={}
            hits=[]
            for d in sorted(todo[i]):
                raw=term(buf,d)
                data[str(d)]=raw.hex()
                residue=int.from_bytes(raw,'little')%3
                assert residue==sum(raw)%3
                if not residue:
                    gone.update(pool[d])
                    hits.append(d)
            del buf,view
            with LOCAL.open('a',encoding='ascii',newline='') as out:
                out.write(json.dumps([i,sig,data],separators=(',',':'))+'\n')
            print(datetime.now(timezone.utc).isoformat(timespec='seconds'),i,'hits',hits,
                  'excluded',len(gone),elapsed(start,cpu),flush=True)


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    search(argv[1],datetime.fromisoformat(argv[2]))
