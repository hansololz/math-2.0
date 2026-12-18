"""Additional 149683 * 101^k progressions and independent residue counts."""
from csv import DictReader
from fractions import Fraction
from math import gcd
from sys import argv
import json

from check_front import FILE,OUT,HERE,MOD,S,billion,witnesses,count,bound,lower_log
from memory_guard import check_memory,GIB
from mixed_orders import order,logs,smallest_factors
from wide_records import prefix

M,P=149683,101
D=M*P**2
PATH=HERE/'outer-orders.csv'


def discover(base,x,y):
    spf=smallest_factors(100000)
    result={}
    known=set(base)
    for e in range(2,len(y)):
        if e%P==0 or gcd(M,e)>1:
            continue
        t=order(P,e,spf)
        if pow(M,t,e)!=1:
            continue
        q=t//gcd(t,MOD)
        if spf[q]:
            if q>251:
                continue
            p=spf[q]
            while q%p==0:
                q//=p
            if q!=1:
                continue
        for _,r in logs(P,e,t,[M]):
            if (r,t) not in known and gcd(x,y[e])>1:
                result[t,r]=e
                known.add((r,t))
    data=['e,r,t\n']
    for (t,r),e in sorted(result.items()):
        if not any(t%u==0 and r%u==s for s,u in base):
            base.add((r,t))
            data.append(f'{e},{r},{t}\n')
    return ''.join(data)


def run(mode):
    check_memory(3*GIB)
    groups=witnesses(OUT)
    with FILE.open() as f:
        for row in DictReader(f):
            if int(row['use']):
                m,p,k,t=(int(row[a]) for a in ('m','p','k','t'))
                groups[m,p].add((k%t,t))
    x=int(json.loads((HERE/'outer-records.json').read_text())['terms'][str(D)],16)
    assert x>0 and x%72==8 and M==43*59**2 and D==1526916283
    y=prefix(100000)
    tests=groups[M,P]
    before=len(tests)
    assert before==1132
    if mode=='write':
        data=discover(set(tests),x,y)
        if not PATH.exists():
            with PATH.open('x',encoding='ascii',newline='') as f:
                f.write(data)
        assert data==PATH.read_text()
    with PATH.open() as f:
        for row in DictReader(f):
            e,r,t=map(int,row.values())
            assert 1<e<len(y) and 0<=r<t and (r,t) not in tests
            assert pow(P,t,e)==1 and M*pow(P,r,e)%e==1
            assert gcd(x,y[e])>1
            tests.add((r,t))
    print('New and total',len(tests)-before,len(tests),flush=True)
    total=Fraction()
    for key,pairs in sorted(groups.items()):
        check_memory(2*GIB)
        if key!=(M,P) and mode!='all':
            continue
        hi=Fraction(bound(pairs,MOD),S)
        total+=hi/lower_log(key[1])
        if key==(M,P):
            a,b=count(pairs,MOD)
            assert a<=hi and billion(a)==billion(b)==billion(hi)
            assert all(5%t!=r for r,t in pairs)
            print('Fraction per billion',billion(hi),flush=True)
    if mode=='all':
        print('Linear contribution',billion(total),'combined',billion(total)+227911722)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('check','write','all')
    run(argv[1])
