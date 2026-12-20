"""Continuous extension past 1,074,000,000 with paired prime screens.

The two paths share authenticated operands and the seed ledger. The
proper-divisor table to B suffices for an extension to any point <=2B.
Use whole blocks and stop safely at an earlier cutoff if necessary.
"""
from concurrent.futures import ThreadPoolExecutor
from contextlib import ExitStack
from datetime import datetime
from hashlib import sha256
from sys import argv,byteorder
from time import monotonic,process_time
import json

from auditstream import Review
from binary_bridge import Prefix,archive,seeds,WORK,B,lines,UTC
from memory_guard import check_memory,GIB
from twin import direct,second,prime_powers,elapsed,LIMIT,OUT,POINTS
from twin_records import gather,csv_text,validate,records,HERE

LOG=WORK/'continuation.jsonl'
M=59**4*101
CHECKPOINTS=tuple(M+j for j in (-2,-1,0,1))
# The last eligible block is authenticated independently by bridge-records.
# All recursive dependencies through here fit Prefix's original operand pool.
MAX_BLOCK=21475
DIVISORS=(1833439859,1850633683)
EXTRA=tuple(n+j for n in DIVISORS for j in (-2,-1,0,1))
TRACKED=POINTS+CHECKPOINTS+EXTRA


def extend(mode,stop,deadline,screen=''):
    start,cpu=monotonic(),process_time()
    def guard():
        check_memory(3*GIB)
        if datetime.now(UTC)>=deadline or (WORK/'pause-binary').exists():
            raise TimeoutError('continuation')

    guard()
    rows,_=archive()
    seed,_=seeds(rows)
    first=LIMIT
    if mode=='pilot':
        assert stop==LIMIT
        baseline=list(lines(OUT))[-4:]
        seed=bytes.fromhex(baseline[0][0]['last'])
        first=LIMIT-3
    elif LOG.exists():
        assert LOG.read_bytes().endswith(b'\n')
        for r,a in lines(LOG):
            assert a['end']==r['end']==(first+1)*B and a['sha256']==r['sha256']
            assert a['seed']==sha256(seed).hexdigest()
            seed=bytes.fromhex(r['last'])
            assert a['last']==sha256(seed).hexdigest()
            first+=1
        assert first<=stop
        if first==stop:
            print('Done previously',first)
            return
    assert first<stop<=(MAX_BLOCK if screen else 12500)
    z=Prefix(rows,guard,stop)
    library='auditstream40960.dll' if screen else 'auditstream2148.dll'
    review=Review(guard,maximum=stop,library=library,targets=TRACKED,operands=z)
    powers=prime_powers(stop*B)
    print('Prefix ready',first,stop,elapsed(start,cpu),flush=True)

    def finish(pair):
        if pair is None:
            return
        r,future=pair
        a=future.result()
        assert r['bits']<=32*review.digits
        assert r['end']==a['end'] and r['sha256']==a['sha256']
        if mode=='pilot':
            old,checked=baseline[r['end']//B-LIMIT-1]
            assert r==old and a==checked
        else:
            with LOG.open('a',encoding='ascii',newline='') as f:
                f.write(json.dumps([r,a],separators=(',',':'))+'\n')
        print(datetime.now(UTC).isoformat(timespec='seconds'),mode,r['end'],r['bits'],
              r['gap_bits'],r['families'],elapsed(start,cpu),flush=True)

    pair=None
    with ExitStack() as stack, ThreadPoolExecutor(1) as helper, ThreadPoolExecutor(1) as prep, ThreadPoolExecutor(1) as check:
        if screen=='--gpu':
            from prime_screen import Batch
            review.batch_filter=Batch(review)
            stack.callback(review.batch_filter.close)
        pending=prep.submit(z.ready,first,helper)
        for i in range(first,stop):
            guard()
            view=pending.result()
            if i+1<stop:
                pending=prep.submit(z.ready,i+1,helper)
            r=direct(z,i,view,seed,powers,TRACKED)
            finish(pair)
            pair=r,check.submit(second,review,i,view,seed,r)
            seed=bytes.fromhex(r['last'])
        finish(pair)
    print('Done',stop*B,elapsed(start,cpu),flush=True)


def checkpoint(mode,stop,scan):
    from math import lcm
    from bridge_records import cached
    path=HERE/'continuation-101.json'
    if mode!='check':
        raw={}
        for r,a in lines(LOG):
            if r['end']>stop*B:
                break
            assert r['special']==a['special']
            raw.update((k,v) for k,v in a['special'].items() if int(k) in CHECKPOINTS)
        rows,_=archive()
        data=dict(terms=raw,operands={str(p):cached(rows,M//p) for p in (59,101)})
        if mode=='write' and not path.exists():
            with path.open('x',encoding='ascii',newline='') as f:
                json.dump(data,f,indent=1)
                f.write('\n')
        if mode=='match' or mode=='write':
            assert data==json.loads(path.read_text())
    else:
        data=json.loads(path.read_text())
    terms={int(k):int(v,16) for k,v in data['terms'].items()}
    assert tuple(sorted(terms))==CHECKPOINTS
    assert set(data['operands'])=={'59','101'}
    modulus=lcm(*(int(v,16) for v in data['operands'].values()))
    assert terms[M]==modulus*(terms[M-1]//modulus+1)
    assert terms[M-2]<terms[M-1]<terms[M]<terms[M+1]
    block=(M-1)//B-LIMIT
    assert int(scan[block-1]['bits'])<=terms[M].bit_length()<=int(scan[block]['bits'])
    print(M,terms[M].bit_length(),'bits, residue mod 72',terms[M]%72,
          'step bits',(terms[M]-terms[M-1]).bit_length())


def divisor_terms(mode,stop,scan):
    from math import isqrt
    for n in DIVISORS:
        if n+1>stop*B:
            continue
        path=HERE/f'operand-{n}.json'
        if mode!='check':
            r,a=next((r,a) for r,a in lines(LOG) if r['end']>=n)
            assert r['special']==a['special']
            assert r['end']==a['end']==((n-1)//B+1)*B
            data=dict(sha256=r['sha256'],terms=r['special'])
            if mode in ('append','write') and not path.exists():
                with path.open('x',encoding='ascii',newline='') as f:
                    json.dump(data,f,indent=1)
                    f.write('\n')
            if mode!='progress':
                assert data==json.loads(path.read_text())
        else:
            data=json.loads(path.read_text())
        vals={int(k):int(v,16) for k,v in data['terms'].items()}
        assert data['sha256']==scan[(n-1)//B-LIMIT]['sha256']
        assert sorted(vals)==list(range(n-2,n+2))
        assert vals[n-2]<vals[n-1]<vals[n]<vals[n+1]
        assert all(n%p for p in range(2,isqrt(n)+1))
        assert vals[n]==vals[n-1]+1 and vals[n]%3==1
        print('Divisor',n,'bits',vals[n].bit_length(),'residue mod 72',vals[n]%72)


def summary(mode,stop):
    assert LIMIT<stop<=MAX_BLOCK
    prior=records('stream')+records('twin')
    earlier=records('stream-gcd')+records('twin-gcd')
    if mode=='check':
        scan,gs=records('continuation'),records('continuation-gcd')
    else:
        scan,gs=gather(stop,prior,source=LOG,first=LIMIT,points=CHECKPOINTS+EXTRA)
    assert len(scan)==stop-LIMIT
    validate(prior+scan,earlier+gs,stop)
    if stop*B>M:
        checkpoint(mode,stop,scan)
    divisor_terms(mode,stop,scan)
    print('New blocks',len(scan),'prime indices',sum(int(r['primes']) for r in scan),
          'prime squares',sum(int(r['squares_tested']) for r in scan))
    print('Minimum new composite gap and location',
          min((int(r['min_gap']),int(r['min_index'])) for r in scan))
    if mode in ('write','match','append'):
        for name,rows in [('continuation',scan),('continuation-gcd',gs)]:
            path=HERE/(name+'.csv')
            data=csv_text(rows)
            if mode=='append':
                old=path.read_text(encoding='ascii')
                assert old.endswith('\n') and data.startswith(old)
                with path.open('a',encoding='ascii',newline='') as f:
                    f.write(data[len(old):])
            if mode=='write' and not path.exists():
                with path.open('x',encoding='ascii',newline='') as f:
                    f.write(data)
            assert path.read_text(encoding='ascii')==data
            print(path.name,'matches',len(rows),'rows')


if __name__=='__main__':
    assert __debug__ and byteorder=='little'
    if argv[1] in ('pilot','extend'):
        assert len(argv)==4 or (len(argv)==5 and argv[1]=='extend' and argv[4] in ('--gpu','--long'))
        try:
            extend(argv[1],int(argv[2]),datetime.fromisoformat(argv[3]),*argv[4:])
        except TimeoutError as exc:
            if argv[1]!='extend' or exc.args!=('continuation',):
                raise
            done=sum(1 for _ in lines(LOG)) if LOG.exists() else 0
            print('Planned pause after',done,'blocks, endpoint',(LIMIT+done)*B,flush=True)
    else:
        assert argv[1] in ('check','write','match','progress','append') and len(argv)==3
        summary(argv[1],int(argv[2]))
