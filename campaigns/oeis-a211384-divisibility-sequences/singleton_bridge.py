"""Recover prime predecessor factors after the original binary bridge.
Use collect on individual leading candidates before choosing a start.
The optional stored operands lower an upper bound only after hash checks.
"""
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from hashlib import sha256
from itertools import islice
from math import lcm
from sys import argv,byteorder
from time import monotonic,process_time
import json

from binary_bridge import Plan,Reverse,check_pair,digest
from continuation import LOG
from memory_guard import check_memory,GIB
from singleton_bounds import B,NS,FIRST,WORK,UTC,Lower,lines,table,STAGES,ENDS
from confirm import primes_to
from twin import LEDGER,OUT
from wide import HERE,elapsed,value,reblock

CAP=4*(B+1)+6200*B
MAX_STOP=38635
PS=primes_to(62200)


def suffix(stop):
    assert stop<=MAX_STOP
    if stop>35865:
        return '38635'
    if stop>30243:
        return '35865'
    return '30243' if stop>30178 else '30178' if stop>30000 else '3000'


def factors(n):
    assert 1<n<=MAX_STOP*B and PS[-1]**2>n
    ans=[]
    for p in PS:
        if n<p*p:
            break
        if n%p==0:
            ans.append(p)
            while n%p==0:
                n//=p
    if n>1:
        ans.append(n)
    return ans


def parameters(which):
    n=NS[which-1]
    q=(n-1)//2
    assert n==2*q+1 and factors(q)==[q]
    return n,q,(q+B-1)//B


class Inputs(Lower):
    def cache_indices(self,i):
        need=set()
        todo=self.deps(i)
        while todo:
            j=todo.pop()
            need.add(j)
            if j>=1343:
                todo.update(self.deps(j)-need)
        return need

    def can_prefetch(self,i):
        # Do not hold two large snapshots across a cache transition.
        both=self.cache_indices(i) | self.cache_indices(i+1)
        return sum(self.old[j]['bytes'] for j in both)<=10*GIB+GIB//2

    def deps(self,i):
        assert 0<=i<MAX_STOP
        return {i//p for p in PS[:21] if i//p>=500}

    def __init__(self,stop,guard,full):
        assert stop<=MAX_STOP and PS[-1]**2>stop*B
        assert PS[20]==73 and PS[21]*500>=MAX_STOP
        self.rows,_=table(stop)
        extra=list(lines(LEDGER))+[r for r,_ in lines(OUT)]
        extra.extend(r for r,_ in islice(lines(LOG),len(self.rows)-10740))
        lib='wide'+suffix(stop if full else len(self.rows))+'.dll'
        super().__init__(stop if full else len(self.rows),guard,extra_rows=extra,library=lib)
        assert len(self.old)==len(self.rows)
        for i,row in enumerate(self.old[500:],500):
            assert row['end']==(i+1)*B and row['sha256']==self.rows[i]['sha256']
            if i>=10740:
                assert digest(bytes.fromhex(row['last']))==self.rows[i]['last']
        assert self.s[-1]==2


def read_terms(rows):
    terms={}
    file=WORK/'singleton-terms.jsonl'
    if file.exists():
        assert file.read_bytes().endswith(b'\n')
        for i,s,pts in lines(file):
            assert all((int(k)-1)//B==i and int(x,16)>0 for k,x in pts.items())
            if i>=len(rows):
                continue
            assert s==rows[i]['sha256']
            for n,x in pts.items():
                a=int(x,16)
                assert terms.setdefault(int(n),a)==a
    return file,terms


def collect(which,ns,until,probe=False):
    n,q,stop=parameters(which)
    if probe:
        assert which==2 and ns and all(1<x<=MAX_STOP*B for x in ns)
        stop=next(limit for limit in (28800,29562,35865,MAX_STOP) if max(ns)<=limit*B)
    indices=ns if probe else ns+[q-1]
    rows,_=table(stop)
    file,terms=read_terms(rows)
    want=defaultdict(set)
    for x in indices+[n]:
        ps=factors(x) if x!=n else ([71,83,101] if which==1 else [83,101])
        for p in ps:
            y=x//p
            assert x%p==0 and 1<=y<=len(rows)*B
            if y not in terms:
                want[(y-1)//B].add(y)
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-singleton').exists():
            raise TimeoutError('collect')
    start,cpu=monotonic(),process_time()
    if want:
        guard()
        z=Inputs(stop,guard,False)
        # Only proper cofactors are reconstructed, hence at most half
        # the chosen endpoint and still within the 3000 library.
        assert len(rows)<=30000
        rev=Reverse('auditstream3000.dll',PS,CAP)
        print('Requested blocks',len(want),elapsed(start,cpu),flush=True)
        with ThreadPoolExecutor(1) as helper:
            for i,targets in sorted(want.items(),reverse=True):
                guard()
                if i<500:
                    buf=z.raw[i]
                else:
                    view=z.ready(i,helper)
                    if i<1343:
                        buf=z.produce(i)
                    else:
                        seed=bytes.fromhex(z.old[i-1]['last'])
                        buf,r=rev.run(i,view,seed)
                        assert r['sha256']==rows[i]['sha256']
                    del view
                points={str(y):hex(value(buf,y)) for y in sorted(targets)}
                del buf
                with file.open('a',encoding='ascii',newline='') as f:
                    f.write(json.dumps([i,rows[i]['sha256'],points],separators=(',',':'))+'\n')
                print('Collected',i,len(points),elapsed(start,cpu),flush=True)
    _,terms=read_terms(rows)
    for x in indices:
        v=lcm(*(terms[x//p] for p in factors(x)))
        print('Modulus',x,v.bit_length(),'bits',flush=True)


def band(stop,goal,first,h):
    origin=STAGES[STAGES.index(stop)-1]
    _,bits=table(stop)
    coarse=json.loads((WORK/f'singleton-coarse-{stop}.json').read_text())
    assert digest(bytes(bits))==coarse['signature']
    file=WORK/f'singleton-refine-{stop}-{goal}.jsonl'
    records=list(lines(file))
    assert file.read_bytes().endswith(b'\n') and len(records)==stop-origin
    pairs=[]
    count=0
    for j,row in enumerate(records):
        i=stop-1-j
        idx,peak,key=coarse['blocks'][i-origin]
        assert i==idx==row['i'] and goal==row['goal'] and row['digest']==key
        if i>=first:
            continue
        points=row['pairs']
        assert all(i*B<n<=(i+1)*B and goal<=b<=peak for n,b in points)
        assert len({n for n,b in points})==len(points)<=row['count']<=B
        h.update(json.dumps(row,sort_keys=True,separators=(',',':')).encode('ascii')+b'\n')
        pairs.extend(points)
        count+=row['count']
    return coarse['signature'],count,pairs


def previous(stop):
    assert stop in ENDS
    origin,name=(FIRST,'bridge-records.json') if stop==ENDS[0] else (ENDS[0],'singleton-1.json')
    base=json.loads((HERE/name).read_text())['blocks'][-1]
    assert base[0]+1==origin and base[4]==base[6]
    return origin,base[7]


def read_bounds(stop,goal,first):
    origin,_=previous(stop)
    assert origin<=first<stop
    count=0
    pairs=[]
    h=sha256()
    for end in STAGES:
        if origin<end<=stop:
            sig,n,p=band(end,goal,first,h)
            count+=n
            pairs.extend(p)
    return dict(input=sig,checked=count,hash=h.hexdigest()),pairs


def seeds(plan):
    summary,pairs=read_bounds(plan.stop,plan.goal,plan.first)
    origin,base_bits=previous(plan.stop)
    # Full upper sum for all skipped steps. No yield from any planned
    # or sampled exact modulus is assumed in either initial seed.
    extra=(plan.first-origin)*B-len(pairs)
    y=2**base_bits+(extra<<(plan.goal-1))+sum(1<<b for n,b in pairs)
    x=1
    summary.update(skipped=extra+len(pairs),kept=len(pairs),upper=hex(y))
    return x.to_bytes(1,'little'),y.to_bytes((y.bit_length()+7)//8,'little'),summary


def make_plan(which,goal,first):
    n,q,stop=parameters(which)
    file=WORK/f'singleton-bridge-{stop}-{first}-{goal}.jsonl'
    return Plan(first,stop,goal,file,tuple(q+j for j in (-2,-1,0,1)))


def recover(plan,until,initial=None):
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-singleton').exists():
            raise TimeoutError('recover')
    guard()
    t,cpu=monotonic(),process_time()
    x,y,_=seeds(plan) if initial is None else initial
    assert 0<int.from_bytes(x,'little')<=int.from_bytes(y,'little')
    first=plan.first
    if plan.file.exists():
        assert plan.file.read_bytes().endswith(b'\n')
        for r in lines(plan.file):
            assert first==r['i'] and digest(x)==r['direct']['seed'] and digest(y)==r['reverse']['seed']
            x,y=(bytes.fromhex(r[k]['last']) for k in ('direct','reverse'))
            assert bool(r['meet'])==(x==y)
            first+=1
    if first==plan.stop:
        print('Already recovered',plan.stop)
        return
    # The Inputs ledger includes at least the original 10740 blocks.
    z=Inputs(max(plan.stop,21500),guard,True)
    capacity=CAP if plan.stop<=30243 else 4*(B+1)+6800*B
    if plan.stop>35865:
        capacity=4*(B+1)+7400*B
    rev=Reverse('auditstream'+suffix(plan.stop)+'.dll',PS,capacity)
    print('Ready',first,'through',plan.stop,'upper seed bits',int.from_bytes(y,'little').bit_length(),
          elapsed(t,cpu),flush=True)
    # Snapshot pins every input buffer until both algorithms finish.
    # Prepare at most one block ahead. Only the preparation worker
    # modifies the cache, and each reader gets a copied pointer table.
    with (ThreadPoolExecutor(1) as helper, ThreadPoolExecutor(1) as other,
          ThreadPoolExecutor(1) as prep):
        pending=prep.submit(z.ready,first,helper)
        for i in range(first,plan.stop):
            guard()
            view=pending.result()
            pending=None
            assert view.i==i
            guard()
            if i+1<plan.stop and z.can_prefetch(i):
                pending=prep.submit(z.ready,i+1,helper)
            job=other.submit(rev.run,i,view,y)
            lower,r=reblock(z.lib,i,view.views,z.s,x,1,capacity)
            r['seed']=digest(x)
            upper,a=job.result()
            entry=check_pair(i,lower,upper,r,a,x==y,plan)
            del lower,upper,job,view
            if i+1<plan.stop and pending is None:
                pending=prep.submit(z.ready,i+1,helper)
            with plan.file.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(entry,separators=(',',':'))+'\n')
            x,y=bytes.fromhex(r['last']),bytes.fromhex(a['last'])
            print(datetime.now(UTC).isoformat(timespec='seconds'),i,r['bits'],
                  int.from_bytes(y,'little').bit_length(),'meet',entry['meet'],
                  elapsed(t,cpu),flush=True)
    print('Complete',plan.stop,elapsed(t,cpu))


if __name__=='__main__':
    assert __debug__ and byteorder=='little' and argv[2] in ('1','2')
    which=int(argv[2])
    if argv[1] in ('collect','probe'):
        collect(which,list(map(int,argv[4:])),datetime.fromisoformat(argv[3]),argv[1]=='probe')
    elif argv[1]=='recover':
        recover(make_plan(which,int(argv[3]),int(argv[4])),datetime.fromisoformat(argv[5]))
    else:
        assert argv[1]=='bounds'
        plan=make_plan(which,int(argv[3]),int(argv[4]))
        _,y,summary=seeds(plan)
        print('Bits',int.from_bytes(y,'little').bit_length(),summary['kept'],summary['checked'])
