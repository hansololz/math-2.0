"""Search for a finite set of exclusions at indices divisible by 101.

Only the positive triples are inputs for check_tails101.py. The two still
larger indices are handled separately. Capped exponent means at least the
cap and does not assert the availability of higher operand terms.
"""
from math import gcd
from sys import argv
from sympy import divisors
from check_smooth97 import prime
from masks import masks,SMALL
from stream_records import records,HERE
from memory_guard import GIB,check_memory


def find():
    check_memory(GIB)
    f=masks(2000)
    H=len(f)-1
    P=[p for p in range(3,102,2) if prime(p)]
    blocked={int(r['divisor']) for r in records('smooth97') if int(r['predecessor_divisor'])==2}
    blocked.update(int(r['d']) for r in records('pairs101') if r['q']=='0')
    blocked.add(59*73**4)
    caps={29:5,37:4,59:4,73:4,101:4}
    made=set()
    seen={1:[1]}
    for p in reversed(P):
        top=caps[p] if p in caps else next(j for j in range(1,20) if p**j in blocked)-1
        out={}
        for t,ds in seen.items():
            acc=ds[:]
            for j in range(top+1):
                n=t*p**j
                if p==101 and not j:
                    continue
                if any(n%d==0 for d in blocked):
                    break
                if j:
                    add=[d*p**j for d in ds if d*p**j<=H]
                    bad=next((d for d in add if f[d]&2),None)
                    if bad:
                        made.add((bad,2,3))
                        break
                    acc.extend(add)
                out[n]=acc[:]
        seen=out

    def pair(ds,z):
        for e in divisors(z):
            if e>H:
                break
            if e>1:
                for d in sorted(ds):
                    w=f[e]&f[d]
                    if w:
                        return d,e,SMALL[(w&-w).bit_length()-1]

    singles=[]
    fixed=[]
    for n,ds in sorted(seen.items()):
        active=[p for p,j in caps.items() if n%p**j==0]
        if len(active)==1:
            p,=active
            w=[pair(ds,gcd(n*p**j-1,p*p-1)) for j in (0,1)]
            if all(w):
                made.update(w)
                continue
            # Try a small initial batch of fixed exponents.
            m=n//p**caps[p]
            k=caps[p]
            while k<11:
                index=m*p**k
                if index>1074000000:
                    v=pair(ds,index-1)
                    if v is None:
                        break
                    made.add(v)
                k+=1
            singles.append((m,p,k))
        elif not active and n>1074000000:
            v=pair(ds,n-1)
            if v is None:
                fixed.append(n)
            else:
                made.add(v)
        elif len(active)>=2:
            assert n==(59*101)**4
    print('Representatives',len(seen),'fixed',fixed,'families',sorted(singles))
    print('New witnesses',len(made),'largest operand',max(max(a,b) for a,b,c in made))
    return 'd,e,z\n'+''.join(f'{a},{b},{c}\n' for a,b,c in sorted(made))


if __name__=='__main__':
    assert __debug__ and argv[1:] in (['pilot'],['write'],['match'])
    text=find()
    if argv[1]!='pilot':
        path=HERE/'tails101.csv'
        if argv[1]=='write' and not path.exists():
            with path.open('x',encoding='ascii',newline='') as f:
                f.write(text)
        assert text==path.read_text(encoding='ascii')
