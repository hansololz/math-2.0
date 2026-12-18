"""Forward shared-intersection check and 73^5 bound.

Start exactly at the end of the skipped interval of binary_bridge.py
and work backwards. Recheck each entire coarse block against the GPU.
Set first=10740 to finish. Use pilot to look near the second target.
"""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
from sys import argv,byteorder
from time import monotonic,process_time
from datetime import datetime
import ctypes as ct
import json

from binary_filter import Shared, UTC, WORK, PS, U, P, B, archive, independent, lines
from binary_bridge import FIRST, GOAL, MIXED
from memory_guard import GIB, check_memory
from wide import elapsed

TARGET=73**5
STOP=(TARGET+B-1)//B
LOW=36900
DEST=WORK/'cascade.jsonl'


def main(mode,first,deadline):
    assert __debug__ and byteorder=='little' and mode in ('pilot','check','mixed59','outer')
    end={'pilot':STOP,'check':FIRST,'mixed59':MIXED.stop,'outer':15270}[mode]
    dest=WORK/'mixed59-cascade.jsonl' if mode=='mixed59' else DEST
    if mode=='outer':
        dest=WORK/'outer-cascade.jsonl'
    def target(i):
        if mode=='outer':
            return 32500
        if mode=='mixed59':
            return MIXED.goal
        return LOW if i<STOP else GOAL
    assert 10740<=first<end
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    rows,bits=archive()
    gpu=json.loads((WORK/'binary-coarse.json').read_text())
    assert sha256(bytes(bits)).hexdigest()==gpu['signature']
    prior=[] if mode=='pilot' or not dest.exists() else list(lines(dest))
    if mode!='pilot' and dest.exists():
        assert dest.read_bytes().endswith(b'\n')
    assert all(r['i']==end-j-1 and r['digest']==gpu['blocks'][r['i']-10740][2]
               and r['goal']==target(r['i']) for j,r in enumerate(prior))
    if end-len(prior)<=first:
        print('Done previously',len(prior))
        return
    z=Shared(2148,guard,library='wide1074.dll')
    assert all(r['sha256']==rows[i]['sha256'] for i,r in enumerate(z.old[500:],500))
    base=ct.CDLL(str(WORK/'binary_filter.dll'))
    base.shortlist.argtypes=[U,U,U,P,U,P,U,P,P,P,U,P]
    lib=ct.CDLL(str(WORK/'cascade.dll'))
    lib.cascade.argtypes=[U,U,P,P,P,P,P,U,U,P]
    primes=(U*len(PS))(*PS)
    work=(U*(12*B))()
    coarse=(U*(4+B))()
    out=(U*(2+2*B))()
    print('Prefix ready',len(prior),elapsed(start,cpu),flush=True)
    total=sum(len(r['pairs']) for r in prior)
    high=max((b for r in prior for n,b in r['pairs']),default=0)
    with ThreadPoolExecutor(1) as pool:
        for i in range(end-1-len(prior),first-1,-1):
            guard()
            idx,cap,digest=gpu['blocks'][i-10740]
            goal=target(i)
            assert idx==i
            code=base.shortlist(i*B+1,(i+1)*B,0,bits,len(bits),primes,len(PS),
                                work,None,None,0,coarse)
            assert not code and sha256(memoryview(coarse).cast('B')[16:]).hexdigest()==digest
            pairs=[]
            count=0
            if cap>=goal:
                view=z.ready(i,pool)
                status=lib.cascade(i*B,B,work,ct.byref(coarse,16),bits,
                                   *view.views,len(z.old),goal,out)
                if status:
                    raise ArithmeticError((i,status))
                count,size=out[:2]
                assert size<=count<=B
                pairs=[[out[2*j+2],out[2*j+3]] for j in range(size)]
                if mode=='pilot' or i%100==0:
                    assert all(independent(z,n,bits)==b for n,b in pairs)
                    for n in range((i+1)*B,i*B,-997):
                        b=independent(z,n,bits)
                        if b>=goal:
                            assert [n,b] in pairs
                del view
            r=dict(i=i,digest=digest,goal=goal,count=count,pairs=pairs)
            if mode!='pilot':
                with dest.open('a',encoding='ascii',newline='') as f:
                    f.write(json.dumps(r,separators=(',',':'))+'\n')
            total+=len(pairs)
            high=max(high,max((b for n,b in pairs),default=0))
            if i%25==0 or i==end-1 or i==first:
                print(datetime.now(UTC).isoformat(timespec='seconds'),i,'candidates',total,
                      'peak',high,elapsed(start,cpu),flush=True)
    print('Done',mode,first,total,high,elapsed(start,cpu),flush=True)


if __name__=='__main__':
    main(argv[1],int(argv[2]),datetime.fromisoformat(argv[3]))
