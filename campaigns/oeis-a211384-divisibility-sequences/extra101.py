"""Recover the larger divisibility witnesses for the 101-smooth reduction.
Use collect UTC, then write and match. Reuse the prefix and the paired
continuation through 1.13 billion. Store only the selected terms.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from sys import argv
from time import monotonic,process_time
import json

from binary_bridge import Prefix,Reverse,UTC,WORK,archive,lines,B,elapsed
from check_tails101 import extra_indices,LARGE,TOP
from continuation import LOG
from memory_guard import check_memory,GIB
from wide import value

OUT=WORK/'extra101.jsonl'


def source():
    rows,_=archive()
    prior=rows[-1]['last']
    late={}
    for i,(r,a) in enumerate(lines(LOG),len(rows)):
        if i>=TOP//B:
            break
        assert r['end']==a['end']==(i+1)*B and a['seed']==prior
        assert r['sha256']==a['sha256']
        prior=sha256(bytes.fromhex(r['last'])).hexdigest()
        assert a['last']==prior
        late[i]=r
    assert len(late)==TOP//B-len(rows)
    return rows,late


def audit(rows,late):
    seen={}
    if OUT.exists():
        assert OUT.read_bytes().endswith(b'\n')
        for i,key,points in lines(OUT):
            assert i not in seen and key==(rows[i] if i<len(rows) else late[i])['sha256']
            assert points and all((int(k)-1)//B==i and int(x,16)>0 for k,x in points.items())
            seen[i]=points
    return seen


def collect(deadline):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    rows,late=source()
    seen=audit(rows,late)
    byblock=defaultdict(list)
    for n in sorted(extra_indices()):
        i=(n-1)//B
        assert 500<i<TOP//B
        if i not in seen:
            byblock[i].append(n)
    if not byblock:
        print('Done previously')
        return
    z=Prefix(rows,guard,TOP//B)
    rev=Reverse()
    print('Prefix ready',len(byblock),elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as helper:
        for i,ns in sorted(byblock.items(),reverse=True):
            guard()
            view=z.ready(i,helper)
            prev=z.old[i-1] if i-1<len(rows) else late[i-1]
            seed=bytes.fromhex(prev['last'])
            ref=rows[i] if i<len(rows) else late[i]
            if 'seed' in ref:
                assert sha256(seed).hexdigest()==ref['seed']
            data,rec=rev.run(i,view,seed)
            assert rec['sha256']==ref['sha256']
            pts={str(n):hex(value(data,n)) for n in ns}
            del data,view
            with OUT.open('a',encoding='ascii',newline='') as dest:
                dest.write(json.dumps([i,rec['sha256'],pts],separators=(',',':'))+'\n')
            print('Matched',i,[(n,int(pts[str(n)],16)%3) for n in ns],elapsed(start,cpu),flush=True)
    print('Done',elapsed(start,cpu),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('collect','write','match')
    if argv[1]=='collect':
        collect(datetime.fromisoformat(argv[2]))
    else:
        seen=audit(*source())
        result={k:x for i,r in sorted(seen.items()) for k,x in r.items()}
        assert set(map(int,result))==extra_indices()
        if argv[1]=='write' and not LARGE.exists():
            with LARGE.open('x',encoding='ascii',newline='') as dst:
                json.dump(result,dst,indent=1)
                dst.write('\n')
        assert json.loads(LARGE.read_text())==result
        print('Terms confirmed',len(result))
