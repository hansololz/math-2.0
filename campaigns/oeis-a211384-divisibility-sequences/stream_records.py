"""Link authenticated seeds and recomputed blocks from stream and auditstream.

--pilot reports the contiguous checked prefix so far without exporting.
--write exports two CSV files after checking both ledgers. --match verifies
these against local data. No arguments requires only the tracked summaries.
An optional --blocks N after the mode specifies an endpoint in 100k blocks.
"""
from collections import Counter
from hashlib import sha256
from math import gcd,isqrt
from pathlib import Path
from sys import argv
import json

from check_records import records
from wide_records import prefix,csv_text,WORK,B,HI

HERE=Path(__file__).resolve().parent
START=HI//B
MAX=5370
Q=502870481


def lines(f):
    with f.open('rb') as src:
        for s in src:
            if not s.endswith(b'\n'):
                break
            yield json.loads(s)


def gather(blocks,pilot):
    prior=list(lines(WORK/'extended.jsonl'))[-1]
    assert prior['end']==HI
    if not pilot:
        assert prior['sha256']==records('wide-extra')[-1]['sha256']
    first=list(lines(WORK/'stream.jsonl'))
    second={}
    for f in sorted(WORK.glob('audit-*-*-*.jsonl')):
        for r in lines(f):
            key=r['end']
            if key in second:
                assert second[key]==r
            second[key]=r
    print('Direct',len(first),'reviewed',len(second),'blocks after',HI)
    seed=bytes.fromhex(prior['last'])
    result,gs=[],[]
    for i,row in enumerate(first,START):
        if i>=blocks:
            break
        end=(i+1)*B
        assert row['end']==end
        if end not in second and pilot:
            break
        r=second[end]
        assert sha256(seed).hexdigest()==r['seed']
        seed=bytes.fromhex(row['last'])
        assert int.from_bytes(seed,'little').bit_length()==row['bits']
        assert sha256(seed).hexdigest()==r['last']
        for k in ('sha256','end','bits','jumps','powers','resets','primes','squares_tested',
                  'min_index','min_gap','gap_bits','families','special'):
            assert row[k]==r[k],(end,k)
        assert set(r['special'])=={str(q) for q in (Q,2**29) if end-B<q<=end}
        assert r['jumps']==r['powers']==[]
        out={k:row[k] for k in ('end','bits','primes','squares_tested','jumps','powers',
                                'bytes','sha256','resets','min_index')}
        out.update(min_gap=int(row['min_gap'],16),seed=r['seed'],last=r['last'])
        result.append(out)
        for (p,j,g),x in zip(r['families'],r['residues'],strict=True):
            assert end-B<p**j<=end and g>=1
            gs.append(dict(n=p**j,p=p,j=j,residue=x,gcd=g))
    assert result and (pilot or result[-1]['end']==blocks*B)
    return result,sorted(gs,key=lambda r:r['n'])


def validate(scan,gs,maximum=MAX):
    stop=HI+len(scan)*B
    assert HI<stop<=maximum*B
    # Sieve odd integers in just the extension, using trial division
    # for all primes up to sqrt(stop). The first bit represents HI+1.
    odd=bytearray([1])*((stop-HI)//2)
    exact=[]
    squares=Counter()
    for p in range(2,isqrt(stop)+1):
        if any(p%i==0 for i in range(2,isqrt(p)+1)):
            continue
        if p>2:
            m=max(p*p,(HI//p+1)*p)
            if m%2==0:
                m+=p
            i=(m-HI)//2
            odd[i::p]=bytes(len(range(i,len(odd),p)))
        j=2
        while p**j<=stop:
            n=p**j
            if n>HI:
                exact.append((n,p,j))
                if j==2:
                    squares[(n-1)//B]+=1
            j+=1
    assert sorted(exact)==[tuple(int(r[t]) for t in ('n','p','j')) for r in gs]
    total=Counter()
    seen=set()
    prev=None
    bits=14426
    for i,r in enumerate(scan,START):
        end=(i+1)*B
        assert int(r['end'])==end and int(r['bits'])>=bits
        prior,bits=bits,int(r['bits'])
        assert str(r['jumps'])==str(r['powers'])=='[]'
        assert 0<=int(r['resets'])<=B
        size=int(r['bytes'])-4*(B+1)
        assert B*((prior+7)//8)<=size<=B*((bits+7)//8)
        assert int(r['squares_tested'])==squares[i]
        assert int(r['primes'])==odd.count(1,(end-HI-B)//2,(end-HI)//2)
        n=int(r['min_index'])
        assert end-B<n<=end and int(r['min_gap'])>1
        assert n%2==0 or not odd[(n-HI)//2]
        assert prev is None or r['seed']==prev
        prev=r['last']
        for k in ('sha256','seed','last'):
            assert len(bytes.fromhex(r[k]))==32
        assert r['sha256'] not in seen
        seen.add(r['sha256'])
        total.update({k:int(r[k]) for k in ('primes','squares_tested','resets','bytes')})
    a=prefix(isqrt(stop))
    for r in gs:
        p,g,x=(int(r[k]) for k in ('p','gcd','residue'))
        assert 0<=x<a[p-1] and gcd(x,a[p-1])==g
    print('Range',HI+1,stop,'bits',bits,dict(total))
    print('Minimum increment and first index',min((int(r['min_gap']),int(r['min_index'])) for r in scan))
    if (HERE/'wide-extra.csv').exists():
        known={int(r['p']):int(r['j']) for r in records('all-exponents')}
        for r in records('wide-gcd')+records('wide-gcd-extra')+gs:
            if int(r['gcd'])>1:
                known.setdefault(int(r['p']),int(r['j']))
        print('Settled prime bases',len(known),sorted(Counter(known.values()).items()))
        joined=records('verification')+records('wide')+records('wide-extra')+scan
        base={int(r['end']):int(r['bits']) for r in joined}
        for j in (min((bits-1)//base[B],80),32,16,10,6,5,4,3,2):
            c=max(k for k,v in base.items() if j*v<bits)
            print('C bits h C^2 t C*B t',c,base[c],j,c*c,j+1,c*stop,j+2)


def main():
    mode=argv[1] if len(argv)>1 else '--check'
    blocks=int(argv[3]) if len(argv)==4 and argv[2]=='--blocks' else MAX
    if not __debug__ or mode not in ('--check','--write','--match','--pilot'):
        raise ValueError('See module docstring')
    assert START<blocks<=MAX
    if mode=='--check':
        out=records('stream'),records('stream-gcd')
    else:
        out=gather(blocks,mode=='--pilot')
    validate(*out)
    if mode in ('--write','--match'):
        for name,rows in zip(('stream','stream-gcd'),out):
            path=HERE/(name+'.csv')
            text=csv_text(rows)
            if mode=='--write' and not path.exists():
                with path.open('x',encoding='ascii',newline='') as f:
                    f.write(text)
            assert path.read_text(encoding='ascii')==text
            print(path.name,'matches',len(rows),'rows')


if __name__=='__main__':
    main()
