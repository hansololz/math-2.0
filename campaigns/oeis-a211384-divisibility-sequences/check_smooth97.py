"""Independent finite reduction for odd 97-smooth indices.

With no arguments use the recorded divisibilities, residues and jump
ledgers as numerical premises. With a UTC deadline, recompute the needed
terms from hash-checked local data, including the earlier single tail
obstruction. Also require the independent sparse term at 225926579 and
its shifted reconstruction (skip the latter only with --pilot).
"""
from csv import reader
from datetime import datetime
from hashlib import sha256
from math import gcd,isqrt,prod
from pathlib import Path
from struct import unpack_from
from sys import argv
import json

from check_records import records
from check_smooth import verify_values
from wide_records import WORK,B,HI

HERE=Path(__file__).resolve().parent
CACHE=HERE.parents[1]/'.local'/'a211384-run'/'table'
# (m,p,k) -> (e,large prime factors of (m*p^k-1)/e,
#              A(e), A(p^b) mod A(e), A(m*p^(b-1)) mod A(e))
# Here b is the largest integer with p^b <= HI.
TAIL={
    (1,59,13):(58,(1809873235795386729241,),3756,2063,2243),
    (67,29,11):(2,(408717077151145271,),3,2,2),
    (11,73,7):(2,(60760691855033,),3,1,2),
    (17,73,12):(16,(16121061317,1509418367123),72,13,59),
    (23,73,5):(2,(23840323319,),3,1,2),
    (59,73,8):(6658,(7146462214141,),144047090714756194277258613,
               51926727570960982653048817,101684050110729701275257547),
    (83,59,4):(2,(502870481,),3,2,1),
}
# Lucas certificates. All prime divisors in these factorizations
# of q-1 are small enough for deterministic trial division.
LUCAS={
    60760691855033:(3,(2,13,1158923,504121)),
    16121061317:(2,(2,31,2927,44417)),
    1509418367123:(2,(2,439969,1715369)),
    23840323319:(7,(2,7,349,4879313)),
    7146462214141:(2,(2,3,5,119107703569)),
    408717077151145271:(11,(2,5,89,293,1153,1359364267)),
    502870481:(3,(2,5,7,897983)),
    1809873235795386729241:(23,(2,3,5,7,13,59,163,1741,3541,931837)),
}


def prime(p):
    return p>=2 and all(p%d for d in range(2,isqrt(p)+1))


def remaining(get=None):
    for q,(a,fs) in LUCAS.items():
        assert q>HI and pow(a,q-1,q)==1
        rem=q-1
        for p in fs:
            assert prime(p) and rem%p==0 and gcd(pow(a,(q-1)//p,q)-1,q)==1
            while rem%p==0:
                rem//=p
        assert rem==1
    for (m,p,k),(e,ps,A,x,y) in TAIL.items():
        assert m==1 or (prime(m) and m!=p)
        assert prime(p) and all(q in LUCAS for q in ps)
        assert 0<e<=HI and m*p**k==1+e*prod(ps)
        u=p
        while u*p<=HI:
            u*=p
        assert u<=p**k and (m==1 or m*u>HI)
        w=m*(u//p)
        assert w<=HI and gcd(A,x*y)==1
        if get:
            assert get(e)==A and get(u)%A==x and get(w)%A==y
    print('Escaping indices',sorted(m*p**k for m,p,k in TAIL))


def logic(rows,archive):
    assert [int(r['end']) for r in archive]==list(range(B,200_000_001,B))
    assert [n for r in archive for n in json.loads(r['jumps'])]==[10,25]
    assert all(d>0 and e>0 and prime(r) for d,e,r in rows)
    blocked={d for d,e,r in rows if e==2}
    pairs={(d,e) for d,e,r in rows if e!=2}
    # Form products in reverse prime order. A forbidden divisor,
    # once attained, stays a divisor after all further multiplications.
    caps={29:5,37:4,59:4,73:4}
    keep={1}
    for p in reversed(range(3,98,2)):
        if not prime(p):
            continue
        top=caps[p] if p in caps else next(i for i in range(1,17) if p**i in blocked)-1
        keep={n for v in keep for j in range(top+1) for n in (v*p**j,)
              if not any(n%d==0 for d in blocked)}
    fixed=free=singles=initial=0
    left=set()
    for n in keep:
        active=[p for p,j in caps.items() if n%(p**j)==0]
        if not active:
            if n<=200_000_000:
                fixed+=1
            elif n==451853159:
                assert n%71==0 and 2*225926579==n-1
                # A(71) and A(225926579) even, checked in numeric().
                singles+=1
            else:
                assert any(n%d==0 and (n-1)%e==0 for d,e in pairs),n
                singles+=1
            continue
        p,=active
        m=n//p**caps[p]
        targets=[k for a,b,k in TAIL if (a,b)==(m,p)]
        if targets:
            k,=targets
            assert k>=caps[p]
            for j in range(caps[p],k):
                v=m*p**j
                assert any(v%d==0 and (v-1)%e==0 for d,e in pairs)
                initial+=1
            left.add((m,p,k))
        else:
            for r in range(2):
                assert any(n%d==0 and (n*p**r-1)%e==0 and (p*p-1)%e==0
                           for d,e in pairs),(n,p,r)
            free+=1
    assert left==set(TAIL)
    print('Blocked',len(blocked),'pairs',len(pairs),'surviving products',len(keep))
    print('Direct',fixed,'singletons',singles,'variable pairs',free,
          'deferred',len(left),'additional initial cases',initial)


def numeric(rows,old,pilot):
    verify_values(rows,old,datetime.fromisoformat(argv[1]))
    cache={}

    def get(n):
        i,j=divmod(n-1,B)
        assert i<500
        if i not in cache:
            raw=(CACHE/f'{i:05d}.bin').read_bytes()
            assert sha256(raw).hexdigest()==old[i]['sha256']
            cache[i]=raw
        buf=cache[i]
        l,r=unpack_from('<II',buf,4*j)
        return int.from_bytes(buf[l:r],'little')

    remaining(get)
    q=225926579
    i=(q-1)//B
    h=json.loads((WORK/f'sparse-{i}.json').read_text())[str(q)]
    assert get(71)%2==int(h,16)%2==0
    first=json.loads((WORK/'extended.jsonl').read_text().splitlines()[i-500])
    second=json.loads((WORK/'independent.jsonl').read_text().splitlines()[i-1000])
    assert first['sha256']==second['sha256']
    if not pilot:
        other=json.loads((WORK/'shifted.jsonl').read_text().splitlines()[i])
        assert h==other['special'][str(q)]
        assert first['sha256']==other['sha256']==records('wide-extra')[i-2000]['sha256']
    print('Checked parity pair 71,225926579 and seven residue tests')


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Assertions required')
    with (HERE/'smooth97.csv').open() as f:
        rows=[tuple(map(int,r)) for r in list(reader(f))[1:]]
    old=records('verification')
    logic(rows,old+records('wide'))
    if len(argv)>1:
        numeric(rows,old,argv[2:]==['--pilot'])
    else:
        remaining()
