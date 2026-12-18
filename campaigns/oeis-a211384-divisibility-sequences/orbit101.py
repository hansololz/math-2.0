"""Additional witness lines and a count modulo 2520 using scalar orbits."""
from collections import defaultdict
from datetime import datetime,timezone
from fractions import Fraction
from hashlib import sha256
from itertools import product
from math import gcd,prod
from sys import argv
from time import monotonic

from audit_more101 import estimate,verify,DEST
from check_pairs101 import prime
from check_mixed_orders import lower_log,ceiling
from front_terms import lookup
from stream_records import HERE,B,records
from wide import CACHE,value
from memory_guard import check_memory,GIB

MOD=2520
DS=(59**4*101,59**3*101**2,59*101**3,101**4)
PATH=HERE/'orbit101.csv'


def guard(until):
    check_memory(2*GIB)
    if datetime.now(timezone.utc)>=until:
        raise TimeoutError


def core():
    # Quotient by the simultaneous action of the units, separately at
    # the four prime powers, then combine representatives and weights.
    parts=[]
    for n in (8,9,5,7):
        units=[i for i in range(n) if gcd(i,n)==1]
        local=[]
        seen=set()
        c=(MOD//n)*pow(MOD//n,-1,n)
        for i,j in product(range(n),repeat=2):
            if (i,j) in seen:
                continue
            orb={(i*u%n,j*u%n) for u in units}
            assert not seen.intersection(orb)
            seen.update(orb)
            local.append((i*c,j*c,len(orb)))
        assert len(seen)==n*n
        parts.append(local)
    es=[int(r['e']) for r in records('pairs101') if r['q']=='1']
    assert all(pow(59,MOD,e)==pow(101,MOD,e)==1 for e in es)
    out=[]
    for v in product(*parts):
        i,j,c=zip(*v)
        a,b=sum(i)%MOD,sum(j)%MOD
        if all(pow(59,a,e)!=pow(101,-b,e) for e in es):
            assert a%2 and not b%2
            out.append((a,b,prod(c)))
    assert sum(c for a,b,c in out)==931392
    print('Core orbits',len(out),'total before filtering',prod(map(len,parts)),flush=True)
    return out


def find(until):
    # Retain only tests giving a proper line or excluding a whole fibre.
    known={int(r['q'])*int(r['h'])+1 for r in records('pairs101') if int(r['q'])>1}
    terms=lookup(DS)
    assert all((59*101)**4%d==0 for d in DS)
    out=defaultdict(list)
    todo=defaultdict(list)
    for q in range(11,5001,2):
        if not prime(q):
            continue
        for h in range(2,MOD+1,2):
            if MOD%h:
                continue
            ell=h*q+1
            if ell in known or not prime(ell) or ell in (59,101):
                continue
            if pow(59,(ell-1)//2,ell)!=1:
                continue
            for e in (ell,2*ell):
                todo[(e-1)//B].append((q,h,e))
    archive=records('verification')
    used=set()
    for i,tests in sorted(todo.items()):
        guard(until)
        buf=(CACHE/f'{i:05d}.bin').read_bytes()
        assert sha256(buf).hexdigest()==archive[i]['sha256']
        for q,h,e in tests:
            if (q,h) in used:
                continue
            y=value(buf,e)
            for d in DS:
                z=gcd(y,terms[d])
                if z>1:
                    used.add((q,h))
                    out[q].append((h,e,d,z))
                    break
        del buf
    data='q,h,e,d,z\n'+''.join(f'{q},{h},{e},{d},{z}\n' for q in sorted(out)
                               for h,e,d,z in sorted(out[q]))
    if not PATH.exists():
        with PATH.open('x',encoding='ascii',newline='') as f:
            f.write(data)
    assert PATH.read_text()==data
    print('Checked blocks',len(todo),'new witnesses',len(used),flush=True)


def large_count(until,coords,weights,den):
    from large_orbits import MAX,Test,prior,cpu,idle
    rows=list(prior())
    rows.extend((int(r['q']),int(r['h']),int(r['e'])) for r in records('large-orbits'))
    rows.sort()
    scale=10**24
    high=[scale]*len(coords)
    combined=defaultdict(int)
    device=Test(coords)
    try:
        for i in range(0,len(rows),MAX):
            guard(until)
            batch=rows[i:i+MAX]
            if idle():
                masks=device.run(batch)
                assert masks[::127]==cpu(coords,batch[::127])
            else:
                masks=cpu(coords,batch)
            for (q,h,e),m in zip(batch,masks,strict=True):
                assert q>5000 and MOD%h==0 and e in (h*q+1,2*(h*q+1))
                combined[q]|=m
    finally:
        device.g.close()
    # Ascending order. Round once per active prime, never per witness.
    factors=defaultdict(lambda:scale)
    for q,m in combined.items():
        factors[m]-=factors[m]//q
    for m,factor in factors.items():
        while m:
            bit=m&-m
            j=bit.bit_length()-1
            high[j]=ceiling(high[j]*factor,scale)
            m-=bit
    print('Active',sum(bool(m) for m in combined.values()),'distinct masks',len(factors))
    mass=Fraction(sum(a*b for a,b in zip(high,weights,strict=True)),den*scale)
    coefficient=mass/(2*lower_log(59)*lower_log(101))
    values=[ceiling(x.numerator*10**9,x.denominator) for x in (mass,coefficient)]
    print('Full mass and coefficient per billion',values)
    assert values==[73360128,1949168]


def count(until,full=False):
    coords=core()
    groups=defaultdict(set)
    for name in ('pairs101','orbit101'):
        for row in records(name):
            q,h=int(row['q']),int(row['h'])
            if q<=1:
                continue
            assert h not in groups[q] and MOD%h==0 and 7<q<=5000
            groups[q].add(h)
    weights=[c for a,b,c in coords]
    den=MOD**2
    active=0
    for q,hs in sorted(groups.items()):
        guard(until)
        assert prime(q)
        hits=defaultdict(set)
        for h in hs:
            p=q*h+1
            assert prime(p) and p not in (59,101)
            # Nonzero kernel witness for the q-part of the congruence.
            v,w=pow(59,h,p),pow(101,h,p)
            if v==1:
                line=-1 if w==1 else q
            else:
                line=next(i for i in range(q) if pow(v,i,p)*w%p==1)
            l=[pow(59,q*i,p) for i in range(h)]
            r=[pow(101,-q*j,p) for j in range(h)]
            for index,(i,j,_) in enumerate(coords):
                if l[i%h]==r[j%h]:
                    hits[index].add(line)
                    active+=1
        den*=q*q
        for i in range(len(coords)):
            lines=hits.get(i)
            weights[i]*=q*q if not lines else 0 if -1 in lines else (q-1)*(q+1-len(lines))
    print('Small outside primes',len(groups),'active orbit tests',active,flush=True)
    first=Fraction(sum(weights),den)
    if full:
        assert ceiling(first.numerator*10**9,first.denominator)==81830986
        return large_count(until,coords,weights,den)
    prior=verify(DEST,False)
    high=estimate(prior)
    num=sum(w*high[30*((a%60)//2)+(b%60)//2] for (a,b,_),w in zip(coords,weights,strict=True))
    second=Fraction(num,den*10**30)
    ratio=10**30
    safe=[int(r['q']) for r in records('safe101')]
    assert len(safe)==len(set(safe))==50329 and min(safe)>400000>=max(prior)
    for q in safe:
        ratio-=ratio//q
    final=second*Fraction(ratio,10**30)
    coeff=final/(2*lower_log(59)*lower_log(101))
    print('Ceilings per billion',*(ceiling(x.numerator*10**9,x.denominator)
          for x in [first,second,final,coeff]),flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('find','count','full')
    t=monotonic()
    until=datetime.fromisoformat(argv[2])
    if argv[1]=='find':
        find(until)
    else:
        count(until,argv[1]=='full')
    print('Seconds',monotonic()-t)
