"""Reconstruct a selected smooth or predecessor block with Python integers.
The previous seed and authenticated proper-divisor data remain shared.
"""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from math import isqrt,lcm
from struct import pack_into
from sys import argv
from time import monotonic,process_time
import json

from binary_bridge import Prefix,archive,elapsed,UTC
from continuation import M,B,LOG,HERE,WORK,lines,records,LIMIT,DIVISORS
from memory_guard import check_memory,GIB
from reset59 import get,splits


def replay(until,paired,outer=False,shared=False,new=None,last=False,block=None):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory((2 if new else 3)*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-binary').exists():
            raise TimeoutError
    guard()
    target=59**3*101**2 if paired else M
    if last:
        saved=records('continuation')
        if block is None:
            block=LIMIT+len(saved)
        assert LIMIT+2<=block<=LIMIT+len(saved)
        target=int(saved[block-LIMIT-1]['end'])
        assert target==block*B
    if outer:
        target=2138539682
    if shared:
        from outer_bridge import TARGET,PATH,plan as shared_plan
        target=TARGET
    if new:
        if new in (23,43,2322,3574):
            from shared101 import make_plan
            doc=json.loads((HERE/f'shared-{new}.json').read_text())
            plan=make_plan(new,doc['blocks'][0][0])
        else:
            from adjacent101 import setup
            plan,initial_hash,initial_ledger=setup(new)
            doc=json.loads((HERE/f'adjacent-{new}.json').read_text())
        target=plan.points[2]
    selected=new is not None and block is not None
    if selected:
        assert new in (2465,2473,3209,3263,3667) and plan.first<block<=plan.stop
        target=block*B
    i=(target-1)//B
    if paired or outer or shared or new:
        from binary_bridge import PAIR,BINARY
        if shared:
            doc=json.loads(PATH.read_text())
            plan=shared_plan(15213,doc['bounds'])
        elif not new:
            plan=BINARY if outer else PAIR
            doc=json.loads((HERE/('bridge-records.json' if outer else 'pair101-records.json')).read_text())
        if selected and i==plan.first:
            from adjacent101 import seeds
            assert doc['meeting']==i*B+1 and doc['bounds']['previous']==initial_hash
            seed,_,_=seeds(plan,initial_hash,initial_ledger)
            sig=initial_hash
        else:
            assert doc['meeting']<i*B
            previous=next(r for r in lines(plan.file) if r['i']==i-1)
            assert previous['direct']['last']==previous['reverse']['last']
            seed=bytes.fromhex(previous['direct']['last'])
            a=doc['blocks'][i-plan.first-1]
            assert a[0]==i-1 and a[4]==a[6]
            sig=a[4]
        b=doc['blocks'][i-plan.first]
        assert b[0]==i and b[3:5]==b[5:7]
        record=dict(seed=sig,last=b[4],sha256=b[3],primes=b[1],
                    min_index=b[8],min_gap=int(b[9],16),bits=b[7])
    else:
        record=records('continuation')[i-LIMIT]
        assert int(record['end'])==(i+1)*B
        previous=next(r for r,_ in lines(LOG) if r['end']==i*B)
        seed=bytes.fromhex(previous['last'])
        doc={} if last else json.loads((HERE/'continuation-101.json').read_text())
    assert sha256(seed).hexdigest()==record['seed']
    x=int.from_bytes(seed,'little')
    if selected:
        terms={int(k):int(v,16) for k,v in doc['terms'].items() if i*B<int(k)<=target}
    elif outer or last:
        terms={}
        if last:
            for n in DIVISORS:
                if i*B<n<=target:
                    saved=json.loads((HERE/f'operand-{n}.json').read_text())
                    assert saved['sha256']==record['sha256']
                    terms={int(k):int(v,16) for k,v in saved['terms'].items()}
                    assert sorted(terms)==list(range(n-2,n+2))
    else:
        terms={int(k):int(v,16) for k,v in doc['terms'].items()}
        assert sorted(terms)==list(range(target-2,target+2))
    rows,_=archive()
    high=(i+1)*B
    primes=[p for p in range(2,isqrt(high)+1) if all(p%j for j in range(2,isqrt(p)+1))]
    if new:
        from singleton_bridge import Inputs
        # The final block uses Python factorization. Only reconstructed
        # operands through half the endpoint need the native factor table.
        z=Inputs(max(i+1,21500),guard,False)
    else:
        z=Prefix(rows,guard,i+1)
    print('Prefix ready',i,elapsed(start,cpu),flush=True)
    with ThreadPoolExecutor(1) as pool:
        view=z.ready(i,pool)
        if new:
            # The final block reads only direct cofactors. No further
            # native reblocking calls occur after this point.
            del view
            del z.s
            for j in z.cache.keys()-z.deps(i):
                del z.cache[j]
            view=None
        data=bytearray(4*(B+1))
        best=None
        seen=set()
        count=0
        for n,ps in splits(i*B+1,high,primes):
            if n%10000==0:
                guard()
                print('Through',n-1,elapsed(start,cpu),flush=True)
            modulus=lcm(*(get(z,n//p) for p in ps))
            gap=modulus-x%modulus
            if ps==[n]:
                assert gap==1
                count+=1
            else:
                assert gap>1
                best=min(best or (gap,n),(gap,n))
            x+=gap
            if outer and target-2<=n<=target+1:
                terms[n]=x
            if n in terms:
                assert x==terms[n]
                seen.add(n)
            pack_into('<I',data,4*((n-1)%B),len(data))
            raw=x.to_bytes((x.bit_length()+7)//8,'little')
            data.extend(raw)
        pack_into('<I',data,4*B,len(data))
        assert sha256(data).hexdigest()==record['sha256']
        assert sha256(raw).hexdigest()==record['last']
        assert seen==terms.keys()
        if last or selected:
            assert high==target and x.bit_length()==int(record['bits'])
        else:
            assert sorted(terms)==list(range(target-2,target+2))
        if not outer and not new and not last:
            assert terms[target]%72==(8 if shared else 44 if paired else 16)
        assert count==int(record['primes'])
        assert best==(int(record['min_gap']),int(record['min_index']))
        if last or selected:
            print('Minimum gap and index',*best,flush=True)
        if outer:
            path=HERE/'front-outer.json'
            data={str(j):hex(x) for j,x in terms.items()}
            if not path.exists():
                with path.open('x',encoding='ascii',newline='') as f:
                    json.dump(data,f,indent=1)
                    f.write('\n')
            assert data==json.loads(path.read_text())
        print('Done',high,count,'primes',len(seen),'selected terms',elapsed(start,cpu),flush=True)
        del view


if __name__=='__main__':
    assert __debug__
    if len(argv)==5 and argv[2]=='--range':
        replay(datetime.fromisoformat(argv[1]),False,new=int(argv[3]),block=int(argv[4]))
        raise SystemExit(0)
    if len(argv)==4 and argv[2]=='--block':
        replay(datetime.fromisoformat(argv[1]),False,last=True,block=int(argv[3]))
        raise SystemExit(0)
    assert argv[2:] in ([],['--pair'],['--outer'],['--shared'],['--last'],
                                     ['23'],['43'],['2124'],['2510'],['2322'],['2956'],['3017'],['3024'],
                                     ['2348'],['2465'],['2473'],['2514'],['2515'],['2661'],['3209'],
                                     ['3263'],['3574'],['3586'],['3667'])
    new=int(argv[2]) if len(argv)==3 and argv[2].isdigit() else None
    replay(datetime.fromisoformat(argv[1]),'--pair' in argv,'--outer' in argv,'--shared' in argv,
           new,'--last' in argv)
