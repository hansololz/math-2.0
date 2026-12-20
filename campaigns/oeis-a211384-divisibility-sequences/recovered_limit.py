"""Update the earlier 32-bit cutoff classification with reconstructed terms.

The prime list and its product-gcd check are from outer_limit.py full.
"""
from collections import Counter
from math import gcd
from sys import argv
import json

from outer_limit import (CAP,CERT,HERE,ADDITIONAL,OUTER,LIMIT,TIP,
                         inputs,earlier,maximal)
from adjacent101 import JOBS
from shared101 import JOBS as SHARED


def terms(stage):
    data=json.loads(CERT.read_text())
    a=earlier()
    for group in [data['small'],json.loads((HERE/'front-tip.json').read_text()),
                  json.loads((HERE/'front-outer.json').read_text())]:
        a.update({int(i):int(v,16) for i,v in group.items()})
    files=[('outer-records',1526916283)]
    files.extend((f'shared-{j}',SHARED[j][2]) for j in (23,43))
    files.extend((f'adjacent-{j}',JOBS[j][0]) for j in [2510,2124][:stage])
    if stage>=3:
        files.append(('shared-2322',SHARED[2322][2]))
    if stage>=4:
        files.append(('adjacent-2956',JOBS[2956][0]))
    if stage>=5:
        files.append(('adjacent-3017',JOBS[3017][0]))
    if stage>=6:
        files.append(('shared-3574',SHARED[3574][2]))
    if stage>=7:
        files.append(('adjacent-3586',JOBS[3586][0]))
    for name,n in files:
        doc=json.loads((HERE/f'{name}.json').read_text())
        assert doc['meeting']<n and n not in a
        a[n]=int(doc['terms'][str(n)],16)
    assert all(v>0 for v in a.values())
    return a,sorted(data['primes']+ADDITIONAL)


def obstruction(a):
    # Every term below the next cutoff divides one of five terms.
    stop=59*101**4
    assert 59**6>stop
    ds={59**i*101**j for i in range(6) for j in range(6) if 59**i*101**j<stop}
    top=sorted(d for d in ds if not any(e>d and e%d==0 for e in ds))
    assert len(ds)==19 and top==[101**4,59**5,59**4*101,59**3*101**2,59**2*101**3]
    assert all(any(e%d==0 for e in top) for d in ds)
    assert [a[d]%72 for d in top]==[8,29,16,44,16]
    assert all(a[d]%3 for d in top)
    print('Factor 3 absent through',stop-1,'on',len(ds),'divisors including 1')


def check(stage,extended=False):
    a,known=terms(stage)
    if stage==7:
        obstruction(a)
    rows,rem=inputs(known,CAP,False)
    assert len(rows)==108 and rem.bit_length()==38501
    if extended:
        from long_sieve import FACTORS,STOP,LAST
        from front_limit import divisors
        from math import isqrt,prod
        fs=[p for p in range(2,102) if all(p%i for i in range(2,p))]
        more=FACTORS[0]+FACTORS[1]
        assert all(all(v%i for i in range(2,isqrt(v)+1)) for v in more)
        assert all(CAP<v<=STOP and rem%v==0 for v in FACTORS[0])
        subset=prod(divisors(m*p**k-1,known,CAP,False)[0] for m,p,k,ds,es in rows if p==59)
        assert subset.bit_length()==4321
        assert all(STOP<v<=LAST and subset%v==0 for v in FACTORS[1])
        cases=[]
        for m,p,k,ds,es in rows:
            limit=LAST if p==59 else STOP
            add=more if p==59 else FACTORS[0]
            n=m*p**k
            v,left=divisors(n,fs,limit,False)
            _,right=divisors(n-1,known+add,limit,False)
            assert v==1 and ds==[d for d in left if d<=CAP] and es==[e for e in right if e<=CAP]
            if k>=(6 if p==59 else 5):
                assert (n%(limit+1))==0
            cases.append((m,p,k,left,right))
        rows=cases
    earlier_hits={(23,101,54),(1067,101,70)}
    unknown=Counter()
    tests=0
    hits=[]
    first={}
    for m,p,k,ds,es in rows:
        n=m*p**k
        assert all(n%d==0 for d in ds) and all((n-1)%e==0 for e in es)
        left,right=[maximal([d for d in indices if d in a]) for indices in [ds,es]]
        def covered(d,vals):
            return any(t%d==0 for t in vals)
        missing=[d for d in ds if not covered(d,left)]+[e for e in es if not covered(e,right)]
        end=(LAST if p==59 else STOP) if extended else CAP
        cut=min([end+1]+missing)
        assert cut>LIMIT
        assert all(covered(d,left) for d in ds if d<cut)
        assert all(covered(e,right) for e in es if e<cut)
        tests+=len(left)*len(right)
        pos=[(d,e,gcd(a[d],a[e])) for d in left for e in right if gcd(a[d],a[e])>1]
        if stage>=4 and (m,p,k)==(667,101,51):
            e=2956198547
            assert (n-1)%e==0 and e in es and a[e]%72==1
            assert all(gcd(a[d],a[e])==1 for d in (687210767,2393389223))
            if stage==4:
                assert not pos and cut==3017751629
        if stage>=1 and (m,p,k)==(3,101,48):
            e=2510298074
            assert pos==[(312181203,e,2)] and a[e]%72==6
            assert 3*101**4==312181203 and n%3==0 and (n-1)%e==0
            assert es==[2,e//2,e] and maximal([v for v in ds if v<e])==[312181203]
            assert all(gcd(a[312181203],a[v])==1 for v in es if v<e)
            t=627574518
            assert t==2*3**2*4663*7477 and pow(p,t,e)==1
            assert all(pow(p,t//q,e)!=1 for q in (2,3,4663,7477))
            assert all(q%d for q in (4663,7477) for d in range(2,87))
            earlier_hits.add((m,p,k))
        if stage>=2 and (m,p,k)==(10201,59,55):
            from wide_records import prefix
            e=2124701602
            assert pos==[(714924299,e,17),(1223853461,e,68),(2095071179,e,68)]
            assert a[e]%72==60 and a[e]%17==0 and prefix(59)[59]==3757==17*221
            assert n%59==0 and (n-1)%e==0
            assert maximal([v for v in ds if v<e])==[d for d,_,_ in pos]
            assert maximal([v for v in es if v<e])==[862,e//2]
            assert all(gcd(a[d],a[v])==1 for d,_,_ in pos for v in (862,e//2))
            t=53117540
            assert t==4*5*7*19**2*1051 and pow(p,t,e)==1
            assert all(pow(p,t//q,e)!=1 for q in (2,5,7,19,1051))
            assert all(1051%d for d in range(2,33))
            earlier_hits.add((m,p,k))
        if stage>=3 and (m,p,k)==(10201,59,75):
            from math import isqrt
            from wide_records import prefix
            e=2322682889
            assert es==([2,e,2*e] if extended else [2,e])
            assert pos==[(d,e,17) for d in (714924299,1223853461,2095071179)]
            assert a[e]%72==55 and a[e]%17==0 and prefix(59)[59]==17*221
            assert n%59==0 and (n-1)%e==0
            assert maximal([v for v in ds if v<e])==[d for d,_,_ in pos]
            assert all(gcd(a[d],a[2])==1 for d,_,_ in pos)
            t=1161341444
            assert t==4*290335361 and pow(p,t,e)==1
            assert all(pow(p,t//q,e)!=1 for q in (2,290335361))
            assert all(290335361%d for d in range(2,isqrt(290335361)+1))
            earlier_hits.add((m,p,k))
        if pos:
            hits.append((m,p,k,pos))
        else:
            unknown[cut]+=1
            first.setdefault(cut,(m,p,k))
    print('Maximal pairs',tests,'hits',hits)
    print('First missing or endpoint + 1',sorted(unknown.items()))
    print('Examples',sorted(first.items()))
    if stage<=5:
        assert earlier_hits=={row[:3] for row in hits}
    else:
        assert earlier_hits<={row[:3] for row in hits}
        for m,p,k,pos in hits:
            if (m,p,k) not in earlier_hits:
                for d,e,g in pos:
                    assert d==3586477781 or e==3574057633
                    assert (m*p**k)%d==0 and (m*p**k-1)%e==0
                    assert g>1 and a[d]%g==a[e]%g==0
    assert len(hits)+sum(unknown.values())==108
    if stage in (3,4,5):
        expected={2956198547:1,3017751629:7,3574057633:1,3586477781:15,
                  3850234837:9,4107063943:1}
        if extended:
            expected.update({4474597243:5,6139563659:8,7489473139:1,8518547003:1,
                             9511188847:1,9694102109:7,10093858897:6,STOP+1:28,
                             20911900673:1,LAST+1:11})
        else:
            expected[CAP+1]=69
        if stage>=4:
            del expected[2956198547]
            expected[3017751629]+=1
        if stage==5:
            del expected[3017751629]
            expected[3850234837]+=4
            if extended:
                expected[5912397094]=1
                expected[STOP+1]+=3
            else:
                expected[CAP+1]+=4
            assert a[3017751629]%72==64 and gcd(a[3017751629],a[2956198547])==1
        assert unknown==expected and tests=={3:242,4:244,5:253}[stage]


if __name__=='__main__':
    assert __debug__ and argv[1:2] in ([],['0'],['1'],['2'],['3'],['4'],['5'],['6'],['7'])
    assert argv[2:] in ([],['extended'])
    check(int(argv[1]) if len(argv)>1 else 2,argv[2:]==['extended'])
