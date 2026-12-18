"""Reconcile the sparse upper estimates, both simulations and special terms.
Use bridge/fifth --write or --match with local scratch, or only the name
to check the compact archive as a numerical input.
"""
from hashlib import sha256
from math import gcd,isqrt,lcm
from mmap import mmap,ACCESS_READ
from sys import argv
import json

from archive_summary import prime_counts
from binary_bridge import PLANS,BINARY,FIFTH,MIXED,PAIR,B,archive,WORK,lines,digest,seeds,END
from stream_records import HERE

BASE=10740


def coarse_check(plan,bits):
    signature=digest(bytes(bits))
    if plan in (BINARY,MIXED):
        path=WORK/f'binary-filter-{plan.goal}-{plan.stop}.jsonl'
        end=plan.stop
    else:
        path=WORK/'cascade.jsonl'
        end=BINARY.first
        gpu=json.loads((WORK/'binary-coarse.json').read_text())
        assert gpu['signature']==signature
    touched=0
    commitment=sha256()
    expected=end-1
    peak=0
    for r in lines(path):
        i=r['i']
        assert i==expected
        expected-=1
        if i>=plan.first:
            continue
        if plan in (BINARY,MIXED):
            assert r['bits']==signature and r['goal']==plan.goal
            assert r['peak']<plan.goal and not r['pairs']
        else:
            g=gpu['blocks'][i-BASE]
            assert i==g[0] and r['digest']==g[2]
            assert r['goal']<=plan.goal
            assert all(i*B<n<=(i+1)*B and r['goal']<=b<plan.goal for n,b in r['pairs'])
            peak=max(peak,max((b for n,b in r['pairs']),default=0))
        assert len(r['pairs'])<=r['count']<=B
        touched+=r['count']
        commitment.update(json.dumps(r,sort_keys=True,separators=(',',':')).encode('ascii')+b'\n')
    assert expected==BASE-1 and path.read_bytes().endswith(b'\n')
    return dict(input=signature,checked=touched,hash=commitment.hexdigest(),peak_kept=peak)


def cached(rows,n):
    from wide import value, CACHE
    i=(n-1)//B
    with (CACHE/f'{i:05d}.bin').open('rb') as src, mmap(src.fileno(),0,access=ACCESS_READ) as buf:
        assert digest(buf)==rows[i]['sha256']
        return hex(value(buf,n))


def generate(plan):
    rows,bits=archive()
    x,y=seeds(rows,plan)
    if plan==PAIR:
        assert x==y
        bounds=dict(previous=digest(x))
    else:
        bounds=coarse_check(plan,bits)
        assert int.from_bytes(x,'little')+(plan.first-BASE)*B*2**(plan.goal-1)<=int.from_bytes(y,'little')
    doc=trajectory(plan,x,y,bounds)
    if plan in (FIFTH,MIXED):
        doc['fourth']=cached(rows,73**4)
    if plan==MIXED:
        doc['other']=cached(rows,59*73**3)
    if plan==PAIR:
        doc['operands']={str(p):cached(rows,plan.points[2]//p) for p in (59,101)}
    return doc


def trajectory(plan,x,y,bounds):
    actual={}
    blocks=[]
    meeting=None
    for i,row in enumerate(lines(plan.file),plan.first):
        r,a=row['direct'],row['reverse']
        assert i==row['i'] and r['end']==a['end']==(i+1)*B
        assert r['seed']==digest(x) and a['seed']==digest(y)
        assert r['jumps']==r['powers']==[]
        assert r['primes']==a['primes'] and r['squares_tested']==a['squares_tested']
        if x==y:
            assert all(a[k]==r[k] for k in a) and row['meet']==i*B+1
        nx,ny=bytes.fromhex(r['last']),bytes.fromhex(a['last'])
        assert int.from_bytes(nx,'little').bit_length()==r['bits']
        assert int.from_bytes(x,'little')<int.from_bytes(nx,'little')<=int.from_bytes(ny,'little')
        assert int.from_bytes(y,'little')<int.from_bytes(ny,'little')
        if nx==ny and not meeting:
            meeting=row['meet']
            assert i*B<meeting<=(i+1)*B
        assert bool(meeting)==bool(row['meet'])==(nx==ny)
        for k,v in row['special'].items():
            assert meeting and i*B<int(k)<=(i+1)*B and int(k)>=meeting and k not in actual
            assert int.from_bytes(x,'little')<int(v,16)<=int.from_bytes(nx,'little')
            actual[k]=v
        for rec in (r,a):
            assert i*B<rec['min_index']<=(i+1)*B and int(rec['min_gap'],16)>1
        blocks.append([i,r['primes'],r['squares_tested'],r['sha256'],digest(nx),
                       a['sha256'],digest(ny),r['bits'],r['min_index'],r['min_gap'],a['resets']])
        x,y=nx,ny
    assert len(blocks)==plan.stop-plan.first and meeting and plan.file.read_bytes().endswith(b'\n')
    return dict(bounds=bounds,meeting=meeting,blocks=blocks,terms=actual)


def compare_sieves():
    # Same analytical bound, different directions, ordered hashes and intersections.
    prior=list(lines(WORK/'binary-filter-38830-21475.jsonl'))
    assert len(prior)==END-BASE
    seen=0
    for r in lines(WORK/'cascade.jsonl'):
        i=r['i']
        old=prior[END-1-i]
        assert old['i']==i==BINARY.first-1-seen
        assert old['pairs']==[p for p in r['pairs'] if p[1]>=BINARY.goal]==[]
        if r['goal']==BINARY.goal:
            assert old['count']==r['count']
        seen+=1
    assert seen==BINARY.first-BASE
    print('Agreement on all',seen,'skipped blocks at',BINARY.goal)


def compare_fifth():
    sig=digest(bytes(archive()[1]))
    order=FIFTH.first-1
    path=WORK/f'binary-filter-{FIFTH.goal}-{FIFTH.first}.jsonl'
    seen=0
    refined=0
    other=(r for r in lines(WORK/'cascade.jsonl') if r['i']<FIFTH.first)
    for r,a in zip(lines(path),other,strict=True):
        assert r['i']==a['i']==order
        assert r['bits']==sig and r['goal']==FIFTH.goal and a['goal']<=FIFTH.goal
        assert r['peak']<FIFTH.goal and r['count']<=a['count']
        assert r['pairs']==[x for x in a['pairs'] if x[1]>=FIFTH.goal]==[]
        order-=1
        seen+=1
        refined+=r['count']
    assert order==BASE-1 and path.read_bytes().endswith(b'\n')
    print('Agreement on',seen,'skipped blocks at',FIFTH.goal,'reverse refinements',refined)


def compare_mixed():
    path=WORK/f'binary-filter-{MIXED.goal}-{MIXED.stop}.jsonl'
    check=WORK/'mixed59-cascade.jsonl'
    gpu=json.loads((WORK/'binary-coarse.json').read_text())
    sig=digest(bytes(archive()[1]))
    assert gpu['signature']==sig
    i=MIXED.stop
    count=kept=0
    for r,a in zip(lines(path),lines(check),strict=True):
        i-=1
        assert i==r['i']==a['i']
        assert r['bits']==sig and r['goal']==a['goal']==MIXED.goal
        assert a['digest']==gpu['blocks'][i-BASE][2]
        assert a['count']==r['count'] and r['pairs']==a['pairs']
        assert i>=MIXED.first or not r['pairs']
        count+=r['count']
        kept+=len(a['pairs'])
    assert i==BASE and all(f.read_bytes().endswith(b'\n') for f in (path,check))
    print('Agreement on',MIXED.stop-i,'blocks at',MIXED.goal,'refined',count,'retained',kept)


def audit(plan,doc):
    rows,bits=archive()
    if plan==PAIR:
        prior=json.loads((HERE/'fifth-records.json').read_text())['blocks'][-1]
        assert prior[0]==plan.first-1 and prior[4]==prior[6]==doc['bounds']['previous']
        assert doc['meeting']==plan.first*B+1
    else:
        assert doc['bounds']['input']==digest(bytes(bits))
        assert bits[-1]<plan.bound and plan.first*B-BASE*B<2**30
        assert 2**bits[-1]+(plan.first-BASE)*B*2**(plan.goal-1)<=2**plan.bound
        assert doc['bounds']['peak_kept']<plan.goal
    terms=audit_suffix(plan,doc)
    n=plan.points[2]
    audit_examples(plan,doc,terms,n)


def audit_suffix(plan,doc):
    n0=doc['meeting']
    data=doc['blocks']
    assert len(data)==plan.stop-plan.first and plan.first*B<n0<=plan.points[0]
    for i,rec in enumerate(data,plan.first):
        j,p,s,h,x,g,y,b,loc,step,reset=rec
        assert i==j and all(len(bytes.fromhex(v))==32 for v in (h,x,g,y))
        assert (x==y)==((i+1)*B>=n0)
        if i*B>=n0 or plan==PAIR:
            assert h==g
        assert 0<p<B and 0<=s<B and i*B<loc<=(i+1)*B and int(step,16)>1
        assert b>0 and 0<=reset<=B
    # Limit all jump-count claims to full blocks after the meeting.
    start=plan.first*B if plan==PAIR else ((n0-1)//B+1)*B
    last=plan.stop*B
    proven=[r for r in data if r[0]*B>=start]
    assert len(proven)*B==last-start
    k0,_=prime_counts(start)
    k1,_=prime_counts(last)
    assert sum(r[1] for r in proven)==k1-k0
    assert sum(r[2] for r in proven)==prime_counts(isqrt(last))[0]-prime_counts(isqrt(start))[0]
    print('Meeting',n0,'complete suffix',start+1,last,'composites',last-start-k1+k0,
          'min gap bits',min(int(r[9],16) for r in proven).bit_length())
    terms={int(k):int(v,16) for k,v in doc['terms'].items()}
    assert sorted(terms)==list(plan.points)
    n=plan.points[2]
    assert terms[n-2]<terms[n-1]<terms[n]<terms[n+1]
    return terms


def audit_examples(plan,doc,terms,n):
    spec=json.loads((HERE/'special.json').read_text())
    if plan==BINARY:
        d=int(spec['values'][str(2**30)],16)
        other=json.loads((HERE/'binary.json').read_text())
        assert n==2**31 and terms[n-1]==terms[n-2]+1
        assert 2**41-1==13367*164511353
        print('Gcds at 41',[(p,gcd(terms[n],int(other[str(p)],16))) for p in (13367,164511353)])
    elif plan==FIFTH:
        assert n==73**5
        d=int(doc['fourth'],16)
    elif plan==PAIR:
        assert n==59**3*101**2 and set(doc['operands'])=={'59','101'}
        d=lcm(*(int(v,16) for v in doc['operands'].values()))
    else:
        assert plan==MIXED and n==59*73**4
        assert doc['fourth']==json.loads((HERE/'fifth-records.json').read_text())['fourth']
        d=lcm(int(doc['fourth'],16),int(doc['other'],16))
        print('Gcd at 59*73^8 with A(6658)',gcd(terms[n],144047090714756194277258613))
    assert terms[n]==d*(terms[n-1]//d+1)
    print(n,terms[n].bit_length(),'bits, residue mod 72',terms[n]%72,
          'step bits',(terms[n]-terms[n-1]).bit_length())


def main(name,mode):
    plan=PLANS[name]
    dest=HERE/(name+'-records.json')
    if mode in ('--write','--match'):
        doc=generate(plan)
        if mode=='--write' and not dest.exists():
            with dest.open('x',encoding='ascii',newline='') as f:
                json.dump(doc,f,indent=1)
                f.write('\n')
        assert doc==json.loads(dest.read_text())
        if plan==FIFTH:
            compare_sieves()
            compare_fifth()
        if plan==MIXED:
            compare_mixed()
    audit(plan,json.loads(dest.read_text()))


if __name__=='__main__':
    assert __debug__ and len(argv) in (2,3)
    main(argv[1],argv[2] if len(argv)>2 else None)
