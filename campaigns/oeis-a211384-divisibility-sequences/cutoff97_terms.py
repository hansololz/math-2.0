"""Recover missing operands inside the complete ranges only.
The replay verifies full-block hashes using archived seeds.
Write to scratch one complete target at a time, then compare on export.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from sys import argv
from time import monotonic
import json

from cutoff97 import (HERE,WORK,UPPER,put,operands,cases,lists,report,
                      added,guard,records)
from singleton_bridge import Inputs,Reverse,PS,CAP,B,lines,digest,value,LOG
from memory_guard import check_memory,GIB
from shared101 import make_plan

SCRATCH=WORK/'cutoff97-upper.jsonl'
PAIRED={2105009086:'adjacent-2124',2601338672:'shared-43'}


def targets(ins,a):
    # For a first-success cutoff we need smaller representatives too.
    chosen={e for m,p,k,ds,es in ins for e in es if e not in a
            and (e<=16500*B or e in PAIRED)}
    assert all(500*B<n<=16500*B or n in PAIRED for n in chosen)
    return chosen


def isolated(n):
    name=PAIRED[n]
    doc=json.loads((HERE/(name+'.json')).read_text())
    path=WORK/(name+'.jsonl') if name.startswith('adjacent') else make_plan(43,doc['blocks'][0][0]).file
    i=(n-1)//B
    a,b=doc['blocks'][i-1-doc['blocks'][0][0]:i+1-doc['blocks'][0][0]]
    assert doc['meeting']<i*B and a[0]==i-1 and b[0]==i
    assert a[4]==a[6] and b[3:5]==b[5:7]
    prev=next(row for row in lines(path) if row['i']==i-1)
    assert prev['direct']['last']==prev['reverse']['last']
    seed=bytes.fromhex(prev['direct']['last'])
    assert digest(seed)==a[4]
    return seed,b[3]


def fetch(chosen,mode):
    def safe():
        guard()
        check_memory(3*GIB)
    extension=records('continuation')
    assert len(extension)>=16500-10740
    paired={n:isolated(n) for n in chosen if n in PAIRED}
    saved={}
    if mode=='write' and SCRATCH.exists():
        assert SCRATCH.read_bytes().endswith(b'\n')
        for n,s,x in lines(SCRATCH):
            assert n in chosen and n not in saved
            saved[n]=(s,x)
    safe()
    start=monotonic()
    z=Inputs(26114,safe,False)
    rev=Reverse('auditstream3000.dll',PS,CAP)
    early={i-1 for n in chosen if n not in paired and (i:=(n-1)//B)>=len(z.old)}
    seeds={i:bytes.fromhex(row['last']) for i,(row,_) in enumerate(lines(LOG),10740) if i in early}
    assert seeds.keys()==early
    data={}
    with ThreadPoolExecutor(1) as helper:
        for n in sorted(chosen,reverse=True):
            safe()
            i=(n-1)//B
            assert i//2<len(z.rows)
            if n in paired:
                seed,sig=paired[n]
            elif i>=len(z.old):
                row=extension[i-10740]
                seed=seeds[i-1]
                assert int(row['end'])==(i+1)*B and row['seed']==digest(seed)
                sig=row['sha256']
            else:
                sig=z.rows[i]['sha256']
                if i>=1343:
                    seed=bytes.fromhex(z.old[i-1]['last'])
            if n in saved:
                assert sig==saved[n][0]
                data[str(n)]=saved[n][1]
                continue
            if i<1343:
                buf=z.produce(i)
            else:
                view=z.ready(i,helper)
                buf,r=rev.run(i,view,seed)
                del view
            assert digest(buf)==sig
            x=hex(value(buf,n))
            del buf
            if mode=='write':
                with SCRATCH.open('a',encoding='ascii') as out:
                    out.write(json.dumps([n,sig,x])+'\n')
            data[str(n)]=x
            print('Matched',n,sig,round(monotonic()-start,2),flush=True)
    if mode=='write':
        put(UPPER,data)
    assert data==json.loads(UPPER.read_text())
    return {int(n):int(x,16) for n,x in data.items()}


if __name__=='__main__':
    assert __debug__ and argv[1] in ('plan','write','match')
    added.until=datetime.fromisoformat(argv[2])
    guard()
    ins,_=lists(cases())
    a=operands(ins,'check',False)
    chosen=targets(ins,a)
    print('Target count',len(chosen),sorted(chosen),flush=True)
    if argv[1]=='plan':
        for n in chosen&PAIRED.keys():
            print(n,isolated(n)[1])
    else:
        a.update(fetch(chosen,argv[1]))
        report(ins,a)
