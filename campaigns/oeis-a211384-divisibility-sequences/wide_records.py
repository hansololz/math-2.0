"""Compact second-hundred-million audit for A211384.

Without options, use only tracked files. --match additionally checks the
local ledgers and sparse terms. --write creates/compares the tracked files
after both passes, never silently replacing a differing archive.
--pilot checks the currently finished prefix without writing an archive.
--extra adds the range above 200M, keeping its two separate output files.
Keep assertions enabled. Recompute both passes to validate the hashes.
"""
from collections import Counter, defaultdict
from csv import DictReader, DictWriter
from hashlib import sha256
from io import StringIO
import json
from math import gcd, isqrt, lcm
from pathlib import Path
from sys import argv

from check_records import allowed, records

HERE = Path(__file__).resolve().parent
WORK = HERE.parents[1]/'.local'/'a211384-dec16'
B, LO, MID, HI = 100_000, 100_000_000, 200_000_000, 268_500_000


def prefix(limit):
    """Apply the literal recurrence over every positive proper divisor."""
    mod = [1]*(limit+1)
    a = [0,1,3]
    for n in range(2,limit+1):
        if n>2:
            a.append((a[-1]//mod[n]+1)*mod[n])
        for j in range(n+n,limit+1,n):
            mod[j]=lcm(mod[j],a[n])
    return a


def csv_text(rows):
    buf = StringIO()
    out = DictWriter(buf,fieldnames=list(rows[0]),lineterminator='\n')
    out.writeheader()
    out.writerows(rows)
    return buf.getvalue()


def gather(a,pilot,limit):
    def ledger(stem):
        return [json.loads(s) for s in (WORK/(stem+'.jsonl')).read_text().splitlines()]

    first,second = ledger('extended'),ledger('independent')
    assert 1500<=len(first)<=2185 and 1<=len(second)<=1685
    assert [r['end'] for r in first]==list(range(501*B,(501+len(first))*B,B))
    second=second[:(limit-LO)//B]
    assert pilot or len(second)==(limit-LO)//B
    old=records('verification')
    assert len(old)==1000
    for i in range(500,1000):
        assert first[i-500]['sha256']==old[i]['sha256']
    output,gcds=[],[]
    for i,right in enumerate(second,1000):
        left=first[i-500]
        end=(i+1)*B
        assert left['end']==right['end']==end
        assert left['sha256']==right['sha256']
        val=int.from_bytes(bytes.fromhex(left['last']),'little')
        assert val.bit_length()==left['bits']
        assert left['jumps']==left['powers']==[]
        test=right['tested']
        assert test==sorted(set(test)) and all(i*B<n<=end and n%2 for n in test)
        mask=(WORK/f'{i:05}.flags').read_bytes()
        assert len(mask)==2*B and sha256(mask).hexdigest()==right['flags_sha256']
        sparse={int(k):int(v,16) for k,v in json.loads(
            (WORK/f'sparse-{i}.json').read_text()).items()}
        extras={d for d in (216690473,225926579) if i*B<d<=end}
        assert set(sparse)=={n-1 for n in test}|{p**j for p,j,g in left['families']}|extras
        for p,j,g in left['families']:
            n=p**j
            assert i*B<n<=end
            res=sparse[n]%a[p-1]
            assert g==gcd(res,a[p-1])
            gcds.append(dict(n=n,p=p,j=j,residue=res,gcd=g))
        entry={key:left[key] for key in ('end','bits','primes','squares_tested','jumps',
                                          'powers','bytes','sha256','resets','min_index')}
        entry.update(min_gap=int(left['min_gap'],16),basic=right['basic'],
                     before_power=len(test),hits=0,flags_sha256=right['flags_sha256'])
        output.append(entry)
    return output,sorted(gcds,key=lambda r:r['n'])


def check(scan,families,a,pilot,limit):
    """Count indices independently with a global odd-only prime sieve."""
    stop=LO+B*len(scan)
    assert LO<stop<=limit and (pilot or stop==limit)
    odd=bytearray([1])*(stop//2)
    odd[0]=0
    for p in range(3,isqrt(stop)+1,2):
        if odd[p//2]:
            start=p*p//2
            odd[start::p]=bytes(1+(len(odd)-1-start)//p)
    powers=defaultdict(list)
    for p in range(2,isqrt(stop)+1):
        if p>2 and (p%2==0 or not odd[p//2]):
            continue
        j=2
        while p**j<=stop:
            n=p**j
            if n>LO:
                powers[(n-1)//B].append((n,p,j))
            j+=1
    expected=sorted(item for row in powers.values() for item in row)
    assert expected==[tuple(int(r[k]) for k in ('n','p','j')) for r in families]
    totals=Counter()
    seen=set()
    previous=9217
    for i,r in enumerate(scan,1000):
        lo,end=i*B,(i+1)*B
        assert int(r['end'])==end and previous<=int(r['bits'])
        size=int(r['bytes'])-4*(B+1)
        assert B*((previous+7)//8)<=size<=B*((int(r['bits'])+7)//8)
        previous=int(r['bits'])
        for k in ['flags_sha256','sha256']:
            digest=bytes.fromhex(r[k])
            assert len(digest)==32 and digest not in seen
            seen.add(digest)
        count=odd.count(1,lo//2,end//2)
        sq=sum(j==2 for _,_,j in powers[i])
        basic=allowed(end)-allowed(lo)-count-sum(p>2 for _,p,_ in powers[i])
        assert count==int(r['primes']) and sq==int(r['squares_tested'])
        assert basic==int(r['basic']) and 0==int(r['hits'])<=int(r['before_power'])<=basic
        assert str(r['jumps'])==str(r['powers'])=='[]'
        n=int(r['min_index'])
        assert lo<n<=end and (n%2==0 or not odd[n//2]) and int(r['min_gap'])>1
        totals.update({k:int(r[k]) for k in ['primes','squares_tested','basic','before_power',
                                                'resets','bytes']})
    old=records('all-exponents')
    known={int(r['p']):int(r['j']) for r in old}
    assert len(known)==962
    for r in families:
        p,j,res,g=(int(r[k]) for k in ('p','j','residue','gcd'))
        assert 0<=res<a[p-1] and gcd(res,a[p-1])==g
        if g>1 and p not in known:
            known[p]=j
    gap=min((int(r['min_gap']),int(r['min_index'])) for r in scan)
    print('Range',LO+1,stop,'bits',previous,'counts',dict(totals))
    print('Minimum composite increment and first index',gap)
    print('New powers',len(families),'full families including old',len(known),Counter(known.values()))
    if not pilot and stop==MID:
        assert len(scan)==1000 and len(families)==460
        assert totals['primes']==5317482 and totals['squares_tested']==434
        assert totals['resets']==154 and totals['bytes']==138177131679 and previous==12858
        assert gap==(16316030857296383443375870147,109265209)
        assert len(known)==1299 and known[107]==4 and known[569]==3
        assert 2 not in known and 59 not in known
    if not pilot:
        bits={int(r['end']):int(r['bits']) for r in records('verification')+scan}
        for h in (45,32,16,10,6,5,4,3,2):
            c=max(c for c,b in bits.items() if h*b<previous)
            assert ((1<<bits[c])-1)**h < 1<<(previous-1)
            print('C bits h C^2 h+1 C*B h+2',c,bits[c],h,c*c,h+1,c*stop,h+2)


def main(mode,extra):
    if not __debug__ or mode not in ('--match','--write','--pilot','--check'):
        raise ValueError('See module docstring. Use Python with assertions.')
    a=prefix(isqrt(HI))
    pilot=mode=='--pilot'
    limit=HI if extra else MID
    if mode=='--check':
        data=records('wide'),records('wide-gcd')
        if extra:
            data=(data[0]+records('wide-extra'),data[1]+records('wide-gcd-extra'))
    else:
        data=gather(a,pilot,limit)
    check(*data,a,pilot,limit)
    if mode in ('--match','--write'):
        for name,rows in zip(('wide','wide-gcd'),data):
            if extra:
                prior=[r for r in rows if int(r.get('end',r.get('n')))<=MID]
                assert (HERE/(name+'.csv')).read_text(encoding='ascii')==csv_text(prior)
                name+='-extra'
                rows=rows[len(prior):]
            dest=HERE/(name+'.csv')
            expect=csv_text(rows)
            if mode=='--write' and not dest.exists():
                with dest.open('x',encoding='ascii',newline='') as f:
                    f.write(expect)
            assert dest.read_text(encoding='ascii')==expect
            print(dest.name,'matches',len(rows),'rows')


if __name__=='__main__':
    options=argv[1:]
    extra='--extra' in options
    if extra:
        options.remove('--extra')
    if len(options)>1:
        raise ValueError('Unexpected arguments')
    main(options[0] if options else '--check',extra)
