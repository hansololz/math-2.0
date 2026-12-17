"""Verify selected mixed progressions without the GPU or order search.
Use write to check the local scratch CSV against the tables and export.
Use table for a fresh check of term gcds, and check for arithmetic alone.
"""
from collections import defaultdict
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from math import gcd,prod
from struct import unpack_from
from sys import argv
import json

from check_lift import MOD,S,ceiling,lower_log,bound,controls
from check_smooth97 import TAIL,remaining
from memory_guard import GIB,check_memory
from stream_records import HERE,WORK,records,B
from wide import CACHE

DEST=HERE/'further-orders.csv'
FIRST={11:(73,7),17:(73,12),23:(73,5),59:(73,8),83:(59,22)}


def get_terms():
    rows=json.loads((HERE/'special.json').read_text())['values']
    rows.update(json.loads((HERE/'smooth-upper.json').read_text()))
    fifth=json.loads((HERE/'fifth-records.json').read_text())
    rows.update(fifth['terms'])
    rows[str(73**4)]=fifth['fourth']
    return {int(k):int(x,16) for k,x in rows.items()}


def limits(terms):
    remaining()
    for m,(p,k) in FIRST.items():
        if p!=73:
            continue
        e,large,A,_,y=TAIL[m,p,k]
        n=m*p**k
        u,v=p**(4 if m==59 else 5),m*p**(3 if m==59 else 4)
        assert n-1==e*prod(large)
        cutoff=min(u*p,v*p,*large)-1
        assert max(u,v,e)<=cutoff<n
        if m!=59:
            y=terms[v]
        assert gcd(A,y*terms[u])==1
        print('Crossed-divisor obstruction',m,p,k,cutoff)


def table_check(byblock,terms):
    archive=records('verification')
    done=0
    extra=59*73**3
    byblock[(extra-1)//B]
    for i,items in sorted(byblock.items()):
        check_memory(GIB)
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==archive[i]['sha256']
        def read(n):
            assert (n-1)//B==i
            a,b=unpack_from('<II',buf,4*((n-1)%B))
            assert 4*(B+1)<=a<b<=len(buf)
            return int.from_bytes(buf[a:b],'little')
        if (extra-1)//B==i:
            terms[extra]=read(extra)
        for e,d,g in items:
            assert read(e)%g==0
            done+=1
        del buf
    for items in byblock.values():
        for e,d,g in items:
            assert terms[d]%g==0
    print('Term divisibilities checked',done,flush=True)


def main(mode):
    check_memory(2*GIB)
    controls()
    terms=get_terms()
    assert terms[73**5]%72==1 and terms[73**5]%terms[73**4]==0
    limits(terms)
    prior=defaultdict(set)
    for name in ('mixed-orders','additional-orders','lift-orders','lift-83'):
        for row in records(name):
            m,r,t=(int(row[k]) for k in ('m','r','t'))
            if m in FIRST:
                assert int(row['p'])==FIRST[m][0]
                prior[m].add((r,t))
    path=WORK/'progression-results.csv' if mode=='write' else DEST
    byblock=defaultdict(list)
    counts=defaultdict(int)
    new=defaultdict(int)
    with path.open(encoding='ascii') as f:
        reader=DictReader(f)
        assert reader.fieldnames=='m p d e r t g'.split()
        for row in reader:
            m,p,d,e,r,t,g=(int(row[k]) for k in reader.fieldnames)
            P,K=FIRST[m]
            assert p==P and 0<=r<t<=500000 and 1<e<=50000000
            assert d in (p**5,m*p**(3 if m==59 else 4)) and m*p**K%d==0
            assert g>1 and (d==59*73**3 or terms[d]%g==0)
            assert pow(p,t,e)==1 and m*pow(p,r,e)%e==1
            assert (r,t) not in prior[m]
            prior[m].add((r,t))
            counts[m]+=1
            new[m]+=int(d==73**5 and terms[73**4]%g!=0)
            byblock[(e-1)//B].append((e,d,g))
    if mode!='check':
        table_check(byblock,terms)
    # The pure 59 upper bound was checked independently in check_density_bank.py.
    mixed=json.loads((HERE/'mixed59-records.json').read_text())
    y=int(mixed['terms'][str(59*73**4)],16)
    assert y%72==24 and FIRST[59][1]>=4
    coefficient=Fraction(161492299,10**9)/lower_log(59)
    saved=0
    for m,(p,k) in FIRST.items():
        check_memory(GIB)
        tests=prior[m]
        assert not any(k%t==r for r,t in tests)
        upper=bound(tests,MOD)
        if m==59:
            # This row is now empty by odd_obstruction. Preserve the
            # intermediate count to audit the original progression search.
            saved=Fraction(upper,S)/lower_log(p)
        else:
            coefficient+=Fraction(upper,S)/lower_log(p)
        print(m,p,'extra',counts[m],'g not dividing fourth',new[m],
              'total',len(tests),'scaled',upper,'per billion',ceiling(upper*10**9,S),flush=True)
    earlier=coefficient+saved
    assert ceiling(earlier.numerator*10**9,earlier.denominator)==273795497
    print('Excluding 59*73^k by 3 for k>=4')
    print('Coefficient per billion',ceiling(coefficient.numerator*10**9,coefficient.denominator))
    if mode=='write':
        if not DEST.exists():
            with DEST.open('xb') as f:
                f.write(path.read_bytes())
        assert DEST.read_text(encoding='ascii')==path.read_text(encoding='ascii')


if __name__=='__main__':
    assert __debug__ and len(argv)==2 and argv[1] in ('check','table','write')
    main(argv[1])
