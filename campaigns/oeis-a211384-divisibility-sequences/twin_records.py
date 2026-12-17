"""Cross-check twin.py and the linked prefix. No arguments uses CSVs.

Use --pilot for progress, --write to create new summaries, --match to
compare with the raw ledger. Set an optional endpoint in 100k blocks.
"""
from hashlib import sha256
from math import gcd
from sys import argv

from stream_records import lines, records, validate, B, MAX, HERE, csv_text
from twin import OUT, POINTS, LIMIT, LEDGER, N


def gather(stop, prior, *, source=OUT, first=MAX, points=POINTS):
    seed=prior[-1]['last']
    scan=[]
    gs=[]
    for i,(r,a) in enumerate(lines(source),first):
        if i>=stop:
            break
        end=(i+1)*B
        assert r['end']==end and a['seed']==seed
        last=bytes.fromhex(r['last'])
        assert r['bits']==int.from_bytes(last,'little').bit_length()
        seed=sha256(last).hexdigest()
        assert a['last']==seed
        for k in ('sha256','end','bits','primes','squares_tested','families','special',
                  'resets','min_gap','min_index','gap_bits','jumps','powers'):
            assert r[k]==a[k],(i,k)
        assert set(a['special'])=={str(q) for q in points if i*B<q<=end}
        assert r['powers']==r['jumps']==[]
        out={k:r[k] for k in ('end','bits','primes','squares_tested','jumps','powers',
                              'bytes','sha256','resets','min_index')}
        out.update(min_gap=int(r['min_gap'],16),seed=a['seed'],last=seed)
        assert out['min_gap'].bit_length()==r['gap_bits']
        scan.append(out)
        for (p,j,g),x in zip(a['families'],a['residues'],strict=True):
            assert i*B<p**j<=end
            gs.append(dict(n=p**j,p=p,j=j,residue=x,gcd=g))
    return scan,sorted(gs,key=lambda r:r['n'])


def special(stop):
    term={}
    for r in lines(LEDGER):
        term.update({int(n):int(x,16) for n,x in r['special'].items()})
    for r,a in lines(OUT):
        if r['end']>stop*B:
            break
        assert r['special']==a['special']
        term.update({int(n):int(x,16) for n,x in r['special'].items()})
    assert sorted(term)==[q for q in POINTS if q<=stop*B]
    for n,x in sorted(term.items()):
        print(n,x.bit_length(),'bits, mod 72',x%72,'gcd with A(58)',gcd(x,3756))
    if N in term:
        gap=term[N]-term[N-1]
        assert gap>2**1581 and term[N-1]-term[N-3]<=2**19805
        print('At',N,'gap bits',gap.bit_length(),'prior two increments together',
              (term[N-1]-term[N-3]).bit_length(),'bits')
    if 616318177 in term:
        for j in (29,30):
            if 2**j in term:
                x=term[2**j]
                print('2^37, j',j,'residue at 223',x%2510821,
                      'gcds',gcd(x,2510821),gcd(x,term[616318177]))


def main():
    mode=argv[1] if len(argv)>1 else '--check'
    assert mode in ('--check','--match','--write','--pilot') and len(argv)<=3
    stop=int(argv[2]) if len(argv)>2 else LIMIT
    assert MAX<stop<=LIMIT
    prior=records('stream')
    assert int(prior[-1]['end'])==MAX*B
    if mode=='--check':
        scan,gs=records('twin'),records('twin-gcd')
    else:
        scan,gs=gather(stop,prior)
    assert scan and int(scan[-1]['end'])<=B*stop
    if mode!='--pilot' and (len(argv)>2 or mode=='--write'):
        assert int(scan[-1]['end'])==stop*B
    print('Twin blocks',len(scan),'last',scan[-1]['end'])
    validate(prior+scan,records('stream-gcd')+gs,LIMIT)
    if mode!='--check':
        special(int(scan[-1]['end'])//B)
    if mode in ('--write','--match'):
        for name,rows in [('twin',scan),('twin-gcd',gs)]:
            path=HERE/(name+'.csv')
            data=csv_text(rows)
            if mode=='--write' and not path.exists():
                with path.open('x',encoding='ascii',newline='') as f:
                    f.write(data)
            assert path.read_text(encoding='ascii')==data
            print(path.name,'matches',len(rows),'rows')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('enable assertions')
    main()
