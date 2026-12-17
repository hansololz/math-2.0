"""Sparse arithmetic from the two recurrence passes.

No argument uses only the archived data. Use --pilot to inspect a
contiguous live prefix, --write after twin_records.py --write, and
--match to recheck the sparse archive against both local histories.
The stored values are numerical premises unless the passes are replayed.
"""
from collections import defaultdict
from fractions import Fraction
from math import gcd, isqrt, prod
from sys import argv
import json

from check_mixed_orders import M,S,bound,ceiling,lower_log
from check_smooth97 import TAIL, prime, remaining
from stream_records import lines,records,WORK,B,HERE,MAX
from twin import POINTS,OUT,LEDGER,N
from wide_records import prefix

FILE=HERE/'special.json'
R=616318177
Q=502870481


def collect(end):
    values={}
    last=0
    audit={}
    for f in WORK.glob('audit-*-*-*.jsonl'):
        for r in lines(f):
            if r['special']:
                audit[r['end']]=r
    for a in lines(LEDGER):
        last=a['end']
        if a['special']:
            b=audit[last]
            assert a['sha256']==b['sha256'] and a['special']==b['special']
            values.update(a['special'])
    assert last==MAX*B
    for a,b in lines(OUT):
        if end and a['end']>end:
            break
        assert a['end']==b['end']==last+B and a['sha256']==b['sha256']
        assert a['special']==b['special']
        values.update(a['special'])
        last=a['end']
    assert not end or last==end
    return dict(end=last,values=values)


def arithmetic(doc,pilot):
    top=doc['end']
    a={int(k):int(v,16) for k,v in doc['values'].items()}
    assert top>MAX*B and top%B==0
    assert sorted(a)==[i for i in POINTS if i<=top]
    if not pilot:
        archive={int(row['end']):int(row['bits']) for name in ('stream','twin')
                 for row in records(name)}
        assert max(archive)==top
        for i,x in a.items():
            start=(i-1)//B*B
            assert archive[start]<=x.bit_length()<=archive[start+B]
        gs={int(row['n']):row for name in ('stream-gcd','twin-gcd')
            for row in records(name)}
        low=prefix(223)
        for n,x in a.items():
            if n in gs:
                row=gs[n]
                p=int(row['p'])
                assert p**int(row['j'])==n
                assert x%low[p-1]==int(row['residue'])
                assert gcd(x,low[p-1])==int(row['gcd'])
    print('Checked through',top)
    for i,x in sorted(a.items()):
        print(i,x.bit_length(),'bits, mod 72',x%72)
    if 29**6 in a:
        assert a[29**6]%312==48 and a[29**6]%3==0
    if R in a:
        low=prefix(223)
        assert low[223]==2510821 and 223*R==2**37-1
        assert all(R%j for j in range(2,isqrt(R)+1))
        for j in (29,30):
            if 2**j in a:
                x=a[2**j]
                print('2^37 test',j,'residue at 223',x%low[223],
                      'gcds',gcd(x,low[223]),hex(gcd(x,a[R])))
    if 59**5 in a:
        x=a[59**5]
        assert prefix(58)[58]==3756 and x%3756==113 and gcd(x,3756)==1
        print('59^5 mod A(58)',x%3756,'gcd',gcd(x,3756))
    if N in a:
        assert 2*Q+1==N
        cert=json.loads((HERE/'triple.json').read_text())
        c,d,f,G=[int(cert[key],16) for key in ('C','D','F','G')]
        assert a[N]%c==a[N-1]%d==a[N-3]%f==0
        assert a[N]==(a[N-1]//c+1)*c
        assert a[N-1]==(a[N-2]//d+1)*d
        assert a[N-1]-a[N-3]<=2**19805 and a[N-1]<=2**28500
        assert a[N]-a[N-1]>G>=2**1581
        print('Direct gap at',N,(a[N]-a[N-1]).bit_length(),'bits')
    return a


def families(a,additional=()):
    # Start with the prior independent reduction and progression checks.
    # A divisible-by-three divisor covers an odd tail. For pure powers,
    # the additional predecessor divisor p-1 is available at every k.
    pairs=defaultdict(list)
    for row in records('mixed-orders')+list(additional):
        m,p,r,t=[int(row[k]) for k in ('m','p','r','t')]
        pairs[m,p].append((r,t))
    c=Fraction()
    keep=[]
    for m,p,k in sorted(TAIL):
        if (m,p)==(83,59):
            # triple.json at k=4, earlier progressions, and two direct checks.
            assert k==4 and all(any(j%t==r for r,t in pairs[m,p])
                                for j in range(5,22) if j not in (8,18))
            low=prefix(227399)
            for j,d,e,r in ((8,83,6718,2),(18,59,227399,13)):
                assert m*p**j%d==0 and (m*p**j-1)%e==0
                assert low[d]%r==low[e]%r==0
            k=22
        d=next((n for n,x in a.items() if m*p**k%n==0 and x%3==0),None)
        if d is not None:
            print('Excluded',m,p,'from',k,'by 3 at',d)
            continue
        if m==1:
            assert p==59
            if 59**5 in a and gcd(a[59**5],3756)>1:
                print('Excluded pure 59 powers by predecessor divisor 58')
                continue
            mass=Fraction(176701,10**6)
        else:
            mass=Fraction(bound(pairs[m,p],M),S)
        c+=mass/lower_log(p)
        keep.append((m,p,k))
    print('Remaining',keep)
    print('Log coefficient per million',ceiling(c.numerator*10**6,c.denominator))
    if 59**5 in a:
        obstructions(a,keep)


def obstructions(a,keep):
    # Lucas witnesses for the two large prime factors at the new exponent 22.
    remaining()
    factors={24724838780069:(2,(2,7,13967,1290257)),
             1526366706096306623937885169:(11,(2,3,7,23,73,97,663463,3947,1521651863))}
    for q,(b,ps) in factors.items():
        assert pow(b,q-1,q)==1
        rem=q-1
        for p in ps:
            assert prime(p) and rem%p==0 and gcd(q,pow(b,(q-1)//p,q)-1)==1
            while rem%p==0:
                rem//=p
        assert rem==1
    upper={int(n):int(x,16) for n,x in json.loads((HERE/'smooth-upper.json').read_text()).items()}
    for m,p,k in keep:
        if m==83:
            assert (p,k)==(59,22)
            e,ps,A,x,y=2,tuple(factors),3,a[59**5],a.get(N,1)
            u,v=59**5, N if N in a else 83*59**3
            if N not in a:
                y=TAIL[83,59,4][-1]
        else:
            e,ps,A,x,y=TAIL[m,p,k]
            if m==1:
                u=v=p**5
                x=y=a[u]
            elif m==59:
                u,v=p**4,m*p**3
            else:
                assert p==73 and m in (11,17,23)
                u,v=p**4,m*p**4
                y=upper[v] if v in upper else a[v]
        assert m*p**k-1==e*prod(ps) and gcd(A,x*y)==1
        cutoff=min(u*p,v*p,*ps)-1
        assert max(e,u,v)<=cutoff<m*p**k
        print('No crossed pair',m,p,k,'through',cutoff)


def main():
    if not __debug__ or argv[1:] not in ([],['--pilot'],['--write'],['--match']):
        raise ValueError('Require assertions and a supported mode')
    pilot=argv[1:]==['--pilot']
    if pilot:
        doc=collect(None)
    elif argv[1:]:
        doc=collect(int(records('twin')[-1]['end']))
    else:
        doc=json.loads(FILE.read_text())
    a=arithmetic(doc,pilot)
    families(a)
    if not pilot:
        if argv[1:]==['--write'] and not FILE.exists():
            with FILE.open('x',encoding='ascii',newline='') as f:
                f.write(json.dumps(doc,indent=2)+'\n')
        assert json.loads(FILE.read_text())==doc


if __name__=='__main__':
    main()
