"""Check the additional periodic exclusions and bound their union.
Supported modes: check witnesses, measure over the baseline, or test.
All count arithmetic is integral or rational.
"""
from collections import defaultdict
from datetime import datetime
from fractions import Fraction
from itertools import combinations
from math import gcd,lcm
from sys import argv
from time import monotonic

from followup_count import added,collect,guard,MOD,CASES,lower_log,billion
from check14243 import records,split
from check_lift import bound,S
from mixed_crt import group_tests,measure
from check_front import operands
from recovered_limit import terms
from hashlib import sha256
from struct import unpack_from
from wide import CACHE, B
from wide_records import prefix

SCALE=10**26
BITS=26


def predecessor_values(indices,end):
    stop=min(1000000,end)
    a=prefix(stop)
    refs=records("verification")
    block=-1
    out={}
    for e in sorted(indices):
        assert 1<e<=end<=50000000
        if e<=stop:
            out[e]=a[e]
            continue
        i,j=divmod(e-1,B)
        if i!=block:
            guard()
            buf=(CACHE/f"{i:05}.bin").read_bytes()
            assert sha256(buf).hexdigest()==refs[i]["sha256"]
            block=i
        u,v=unpack_from("<II",buf,4*j)
        assert 4*(B+1)<=u<v<=len(buf)
        out[e]=int.from_bytes(buf[u:v],"little")
        assert out[e]>0
    return out


def get_cases(top,end):
    groups,extra=collect(False)
    a,_=terms(5)
    other=operands(False)
    assert all(a[d]==other[d] for d in other.keys()&a.keys())
    a.update(other)
    rows=records(f"joint-{top}-{end}")
    low=predecessor_values({int(x["e"]) for x in rows},end)
    bins=defaultdict(set)
    origin={}
    for row in rows:
        m,p,r,t,d,e,k=map(int,row.values())
        key=m,p
        assert 100<k<=top and 1<e<=end and 0<=r<t and k%t==r
        assert 1<d and m*p**CASES[key]%d==0 and gcd(a[d],low[e])>1
        assert m*pow(p,r,e)%e==1 and pow(p,t,e)==1
        assert (r,t) not in bins[key]
        bins[key].add((r,t))
        origin[key,r,t]=k
    print('Verified',len(origin),'classes. Direct recurrence through',min(1000000,end),'and archive through',end,flush=True)
    before=after=0
    for key,pairs in groups.items():
        mask=bytearray([1])*(top+1)
        for tests in (pairs|extra[key],bins[key]):
            for r,t in tests:
                if r<=top:
                    mask[r::t]=bytes(1+(top-r)//t)
            if tests is not bins[key]:
                before+=sum(mask[101:])
                assert all(mask[origin[key,r,t]] for r,t in bins[key])
        after+=sum(mask[101:])
        extra[key].update(bins[key])
    print('Exponents 101 through',top,'before',before,'after',after,flush=True)
    return groups,extra


def baseline(pairs,mod):
    live,classes=group_tests(pairs,mod)
    weights={}
    for entries in classes.values():
        period,q,excluded=measure(entries,mod)
        if period not in weights:
            weights[period]=[SCALE]*period
        row=weights[period]
        for i,c in excluded.items():
            assert 0<=c<=q
            row[i]=row[i]*(q-c)//q
    digits=[0]*mod
    lo=0
    for i in live:
        v=SCALE
        for period,row in weights.items():
            v=v*row[i%period]//SCALE
        lo+=v
        digits[i]=(v<<BITS)//SCALE
    hi=Fraction(lo+len(live)*(len(classes)+len(weights)),SCALE*mod)
    top=Fraction(bound(pairs,mod),S)
    assert lo<=top*SCALE*mod and abs(top-hi)<Fraction(1,10**14)
    return min(top,hi),digits


def plane(values,bit):
    data=bytearray((len(values)+7)//8)
    for i,v in enumerate(values):
        if (v>>bit)&1:
            data[i//8]|=1<<(i%8)
    return int.from_bytes(data,'little')


def joint(pairs,extra,mod=MOD):
    upper,digits=baseline(pairs,mod)
    masks=[plane(digits,j) for j in range(BITS+1)]
    live=0
    for x in masks:
        live|=x
    unit={}
    def coset(r,g):
        if g not in unit:
            b=1
            s=g
            while s<mod:
                b|=b<<s
                s*=2
            unit[g]=b&((1<<mod)-1)
        return unit[g]<<(r%g)
    blocked=defaultdict(list)
    for r,t in pairs:
        g=gcd(t,mod)
        for p in split(t//g):
            blocked[p].append((r,t,g))
    saving=0
    penalty=0
    active=[]
    for r,t in sorted(extra,key=lambda x:x[::-1]):
        g=gcd(mod,t)
        b=t//g
        use=coset(r,g)&live
        for p in split(b):
            for a,h,d in blocked[p]:
                if (r-a)%gcd(t,h)==0:
                    use&=~coset(a,d)
        if not use:
            continue
        mass=sum((use&x).bit_count()<<j for j,x in enumerate(masks))
        saving+=(mass*SCALE)//(b<<BITS)
        for u,v,c,other in active:
            if (r-u)%gcd(t,v)==0:
                both=(use&other).bit_count()
                if both:
                    penalty+=-(-both*SCALE//lcm(b,c))
        active.append((r,t,b,use))
    gain=Fraction(max(0,saving-penalty),SCALE*mod)
    assert upper>=gain
    return upper-gain, upper, len(active),saving//mod,penalty//mod


def test():
    def verify(mod,old,new):
        k=lcm(mod,*(t for r,t in old|new))
        actual=Fraction(sum(all(i%t!=r for r,t in old|new) for i in range(k)),k)
        first=Fraction(sum(all(i%t!=r for r,t in old) for i in range(k)),k)
        cap,base,*_=joint(old,new,mod)
        assert actual<=cap<=base and first<=base
        return cap<base
    import random
    rng=random.Random(211384)
    wins=0
    for i in range(300):
        mod=rng.choice((4,6,12,18,24))
        old={(rng.randrange(t),t) for t in rng.sample([2,3,4,6,8,9,12,18,24,36],3)
             if len(split(t//gcd(mod,t)))<=1}
        new={(rng.randrange(t),t) for t in rng.sample([5,7,10,15,20,21,28,30,35,42,63,70,90,105],7)}
        wins+=verify(mod,old,new)
    print('Direct full periods',300,'improved',wins)


if __name__=='__main__':
    assert __debug__
    if argv[1]=='test':
        test()
    else:
        assert argv[1] in ('check','measure')
        added.until=datetime.fromisoformat(argv[2])
        guard()
        assert len(argv) in (3,5)
        top,end=map(int,argv[3:]) if len(argv)==5 else (20000,1000000)
        assert 100<top<=50000 and 1000<=end<=50000000
        groups,extra=get_cases(top,end)
        if argv[1]=='measure':
            total=Fraction()
            start=monotonic()
            for (m,p),pairs in sorted(groups.items()):
                guard()
                caps,base,n,save,cost=joint(pairs,extra[m,p])
                print(m,p,len(extra[m,p]),n,billion(base),billion(caps),save,cost,round(monotonic()-start,2),flush=True)
                total+=caps/lower_log(p)
            print('Total',billion(total),'combined',billion(total)+227911722,flush=True)
