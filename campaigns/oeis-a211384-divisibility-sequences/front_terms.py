"""Find individual exceptions to the old first-passing exponent table.
Assume only earlier stored terms, including each authenticated new block.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from math import gcd
from sys import argv
from time import monotonic
import json

from check_tails101 import CASES,LARGE
from eleven101 import D,FILE
from memory_guard import check_memory,GIB
from singleton_bridge import Inputs,Reverse,PS,CAP,UTC,B,WORK,HERE,value,digest
from stream_records import records

EXTRA=HERE/'front-terms.json'
TARGETS={60787759,99939197,95981209,586707241,1173414482}
REST=HERE/'front-rest.json'
MORE={252081602,1062350801,101755694,433654514,55472618,836527114,
      56571862,79512218,197457934,81067066,1255149037,549950642,507587554,
      1069269841,868391830,1061917966,705447307,1192103098,80529758,206573386}


def generate(until,mode):
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until:
            raise TimeoutError
    start=monotonic()
    targets,path={'terms':(TARGETS,EXTRA),'more':(MORE,REST),
                  'tip':({1410894614},HERE/'front-tip.json')}[mode]
    z=Inputs(2*((max(targets)-1)//B+1),guard,False)
    rev=Reverse('auditstream3000.dll',PS,CAP)
    data={}
    with ThreadPoolExecutor(1) as helper:
        for n in sorted(targets,reverse=True):
            guard()
            i=(n-1)//B
            if i<1343:
                buf=z.produce(i)
            else:
                view=z.ready(i,helper)
                seed=bytes.fromhex(z.old[i-1]['last'])
                buf,r=rev.run(i,view,seed)
                assert r['sha256']==z.rows[i]['sha256']
                del view
            assert digest(buf)==z.rows[i]['sha256']
            data[str(n)]=hex(value(buf,n))
            del buf
            print('Matched',n,round(monotonic()-start,2),flush=True)
    if not path.exists():
        with path.open('x',encoding='ascii',newline='') as f:
            json.dump(data,f,indent=1)
            f.write('\n')
    assert json.loads(path.read_text())==data


def earlier():
    terms={int(j):int(v,16) for j,v in json.loads(LARGE.read_text()).items()}
    for name,key,d in [('special.json','values',59**5),('continuation-101.json','terms',59**4*101),
                       (FILE.name,'terms',D),('pair101-records.json','terms',59**3*101**2)]:
        terms[d]=int(json.loads((HERE/name).read_text())[key][str(d)],16)
    extra=json.loads(EXTRA.read_text())
    assert set(map(int,extra))==TARGETS
    terms.update({int(d):int(v,16) for d,v in extra.items()})
    if REST.exists():
        more=json.loads(REST.read_text())
        assert set(map(int,more))==MORE
        terms.update({int(d):int(v,16) for d,v in more.items()})
    return terms


def lookup(wanted):
    from wide import CACHE
    terms=earlier()
    block=defaultdict(list)
    for n in set(wanted)-terms.keys():
        assert 1<n<=500*B,n
        block[(n-1)//B].append(n)
    ref=records('verification')
    for i,ns in sorted(block.items()):
        check_memory(GIB)
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert digest(buf)==ref[i]['sha256']
        for n in ns:
            terms[n]=value(buf,n)
        del buf
    return terms


def search(more=False):
    ds={}
    for m,p in CASES:
        if m==1587:
            continue
        pool=[d*p**j for d in range(1,m+1) if m%d==0 for j in range(6)
              if 1<d*p**j<=1458200000]
        if m==10201:
            pool.append(59**3*101**2)
        ds[m,p]=[d for d in pool if not any(v>d and v%d==0 for v in pool)]
    tests=[]
    for cap in (50000000,1370000000):
        tests+=json.loads((WORK/f'tail-front-{cap}.json').read_text())
    if more:
        for p,k,m,e in json.loads((WORK/'tail-rest.json').read_text()):
            assert any(v%e==0 and (m*p**k-1)%v==0 for v in MORE)
            if e in MORE:
                tests.append([p,k,m,e])
    terms=lookup({d for group in ds.values() for d in group}|{e for p,k,m,e in tests})
    hits={}
    for p,k,m,e in sorted(tests):
        assert k>=CASES[m,p] and (m*p**k-1)%e==0
        for d in ds[m,p]:
            g=gcd(terms[d],terms[e])
            assert m*p**k%d==0
            if g>1:
                hits.setdefault((m,p,k),(d,e,g))
    rows=[list(key+hits[key]) for key in sorted(hits)]
    print('Distinct exclusions',len(rows),rows[:8],flush=True)
    path=WORK/('tail-combined.json' if more else 'tail-hits.json')
    if not path.exists():
        path.write_text(json.dumps(rows)+'\n',encoding='ascii')
    assert json.loads(path.read_text())==rows


if __name__=='__main__':
    assert __debug__ and argv[1] in ('terms','search','more','combined','tip')
    if argv[1] in ('terms','more','tip'):
        generate(datetime.fromisoformat(argv[2]),argv[1])
    else:
        search(argv[1]=='combined')
