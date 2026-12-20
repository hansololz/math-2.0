"""Check upper exponents for isolated indices and the next predecessor.
GPU for coarse exponents, CPU/GMP for both refinement orders.
The bit table stops at half the requested endpoint, rounded up.
"""
from datetime import datetime
from hashlib import sha256
from concurrent.futures import ThreadPoolExecutor
from sys import argv,byteorder
from time import monotonic,process_time
import ctypes as ct
import json

from binary_filter import B,WORK,P,U,UTC,archive,records,lines,Lower
from confirm import primes_to
from memory_guard import GIB,check_memory
from wide import elapsed
from stream import LEDGER

FIRST=21475
NS=(71*83**2*101**2,83**3*101**2)
ENDS=tuple(((n-1)//2+B-1)//B for n in NS)
STAGES=(FIRST,ENDS[0],26114,27400,28400,28800,ENDS[1],29562,30243,35865)
PS=primes_to(55000)
HIGH_PS=primes_to(60000)
PRODUCTS={p*q for p in PS[:15] for q in PS[2:15] if p<q and p*q<=71}


def table(stop):
    base,_=archive()
    size=(stop+1)//2
    rows=base+records('continuation')[:size-len(base)]
    assert len(rows)==size and all(int(r['end'])==(i+1)*B for i,r in enumerate(rows))
    v=[1]+[int(r['bits']) for r in rows]
    assert v==sorted(v) and v[-1]<=40960
    return rows,(U*len(v))(*v)


class Blocks(Lower):
    def deps(self,i):
        if i<10740:
            return super().deps(i)
        assert FIRST<=i<35865
        return {i//d for d in PRODUCTS if i//d>=500}


def cpu_coarse(stop,until):
    """Short intervals where GPU startup exceeds the timing gain."""
    start=STAGES[STAGES.index(stop)-1]
    _,bits=table(stop)
    out=(U*(B+4))()
    work=(U*(12*B))()
    lib=ct.CDLL(str(WORK/'binary_filter3000.dll'))
    lib.shortlist.argtypes=[U,U,U,P,U,P,U,P,P,P,U,P]
    primes=(U*len(PS))(*PS)
    rows=[]
    for i in range(start,stop):
        if datetime.now(UTC)>=until or (WORK/'pause-singleton').exists():
            raise TimeoutError('pause coarse')
        assert not lib.shortlist(i*B+1,(i+1)*B,0,bits,len(bits),primes,len(PS),
                                 work,None,None,0,out)
        raw=memoryview(out).cast('B')[16:]
        rows.append([i,max(raw.cast('I')),sha256(raw).hexdigest()])
    result=dict(signature=sha256(bytes(bits)).hexdigest(),blocks=rows)
    dest=WORK/f'singleton-coarse-{stop}.json'
    if not dest.exists():
        with dest.open('x',encoding='ascii') as f:
            json.dump(result,f)
    assert json.loads(dest.read_text())==result
    print('CPU blocks',len(rows),'peak',max(b for i,b,d in rows))


def refine(stop,goal,first,until,*,last=None):
    origin=STAGES[STAGES.index(stop)-1]
    assert FIRST<=origin<=first<stop<=35865 and stop!=30243 and 38900<=goal<=60000
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=until or (WORK/'pause-singleton').exists():
            raise TimeoutError('pause singleton')
    guard()
    t,cpu=monotonic(),process_time()
    rows,bits=table(stop)
    gpu=json.loads((WORK/f'singleton-coarse-{stop}.json').read_text())
    assert gpu['signature']==sha256(bytes(bits)).hexdigest()
    dest=WORK/f'singleton-refine-{stop}-{goal}.jsonl'
    if last is None:
        last=stop
    else:
        assert first<last<=stop
        dest=WORK/f'partial-refine-{stop}-{last}-{goal}.jsonl'
    prior=list(lines(dest)) if dest.exists() else []
    if dest.exists():
        assert dest.read_bytes().endswith(b'\n')
    for j,r in enumerate(prior):
        assert r['i']==last-1-j and r['goal']==goal
        assert r['digest']==gpu['blocks'][r['i']-origin][2]
    if last-len(prior)<=first:
        print('Already covered',len(prior))
        return
    z=Blocks((stop+9)//10,guard,extra_rows=list(lines(LEDGER)),library='wide2148.dll')
    assert all(r['sha256']==rows[i]['sha256'] for i,r in enumerate(z.old[500:],500))
    tag='35865' if stop==35865 else '3000'
    lib=ct.CDLL(str(WORK/f'binary_filter{tag}.dll'))
    lib.shortlist.argtypes=[U,U,U,P,U,P,U,P,P,P,U,P]
    alt=ct.CDLL(str(WORK/f'cascade{tag}.dll'))
    alt.cascade.argtypes=[U,U,P,P,P,P,P,U,U,P]
    ps=HIGH_PS if stop==35865 else PS
    assert ps[-1]**2>stop*B
    primes=(U*len(ps))(*ps)
    work=(U*(12*B))()
    raw=(U*(4+B))()
    out=(U*(4+2*B))()
    print('Ready',len(prior),elapsed(t,cpu),flush=True)
    with ThreadPoolExecutor(1) as pool:
        for i in range(last-1-len(prior),first-1,-1):
            guard()
            low,high=i*B+1,(i+1)*B
            idx,cap,digest=gpu['blocks'][i-origin]
            assert idx==i
            assert not lib.shortlist(low,high,0,bits,len(bits),primes,len(ps),work,None,None,0,raw)
            assert sha256(memoryview(raw).cast('B')[16:]).hexdigest()==digest
            view=z.ready(i,pool)
            status=alt.cascade(i*B,B,work,ct.byref(raw,16),bits,*view.views,len(z.old),goal,out)
            if status:
                raise ArithmeticError(('ascending',i,status))
            count,size=out[:2]
            assert size<=count<=B
            pairs=[[out[2*j+2],out[2*j+3]] for j in range(size)]
            status=lib.shortlist(low,high,goal,bits,len(bits),primes,len(ps),
                                 work,*view.views,len(z.old),out)
            if status:
                raise ArithmeticError(('descending',i,status))
            assert (out[1],out[0])==(count,size)
            assert pairs==[[out[2*j+4],out[2*j+5]] for j in range(size)]
            assert all(low<=n<=high and goal<=s<=cap for n,s in pairs)
            del view
            row=dict(i=i,goal=goal,digest=digest,count=count,pairs=pairs)
            with dest.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps(row,separators=(',',':'))+'\n')
            prior.append(row)
            if i%50==0 or i==first or i==last-1:
                peak=max(((b,n) for r in prior for n,b in r['pairs']),default=None)
                print(datetime.now(UTC).isoformat(timespec='seconds'),i,'kept',
                      sum(len(r['pairs']) for r in prior),peak,elapsed(t,cpu),flush=True)


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    end=ENDS[int(argv[2])-1] if argv[2] in ('1','2') else int(argv[2])
    assert end in STAGES[1:] and end!=30243
    origin=STAGES[STAGES.index(end)-1]
    deadline=datetime.fromisoformat(argv[-1])
    if argv[1]=='gpu':
        from binary_bounds import main
        assert len(argv)==4
        high=end==35865
        main(deadline,start_block=origin,end_block=end,limit=end*B+1,primes_table=HIGH_PS if high else PS,
             table=lambda:table(end),library='binary_filter35865.dll' if high else 'binary_filter3000.dll',
             name=f'singleton-coarse-{end}.json',
             checks={origin,origin+1,end-2,end-1,*range(origin+90,end,300)})
    elif argv[1]=='cpu':
        assert len(argv)==4 and end<30000
        cpu_coarse(end,deadline)
    elif argv[1]=='partial':
        assert len(argv)==7
        refine(end,int(argv[3]),int(argv[4]),deadline,last=int(argv[5]))
    else:
        assert argv[1]=='refine' and len(argv)==6
        refine(end,int(argv[3]),int(argv[4]),deadline)
