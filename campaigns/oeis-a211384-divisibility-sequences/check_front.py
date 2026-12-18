"""Audit additional one-exponent exclusions and recompute two CRT bounds.
write generates the local certificates. table authenticates cached terms.
check uses only campaign data and does both CRT counts.
"""
from csv import DictReader
from fractions import Fraction
from hashlib import sha256
from math import gcd
from struct import unpack_from
from sys import argv
import json

from check_tails101_orders import CASES,OUT,witnesses,billion,MOD,S,lower_log,bound,count
from front_terms import earlier,lookup
from memory_guard import check_memory,GIB
from stream_records import HERE,WORK,records,B
from wide import CACHE

FILE=HERE/'front101.csv'
VALUES=HERE/'front-values.json'


def generate():
    import sympy
    hits=json.loads((WORK/'tail-combined.json').read_text())
    data=['m,p,k,d,e,g,t,use\n']
    for m,p,k,d,e,g in hits:
        t=int(sympy.totient(e))
        for v in sympy.factorint(t):
            while t%v==0 and pow(p,t//v,e)==1:
                t//=v
        q=t//gcd(t,MOD)
        ok=q<=251 and len(sympy.factorint(q))<=1 or sympy.isprime(q)
        data.append(f'{m},{p},{k},{d},{e},{g},{t},{int(ok)}\n')
    text=''.join(data)
    if not FILE.exists():
        with FILE.open('xb') as out:
            out.write(text.encode('ascii'))
    assert FILE.read_text(encoding='ascii')==text
    needed=sorted({v for row in hits for v in row[3:5] if v<=500*B})
    terms=lookup(needed)
    small={str(n):hex(terms[n]) for n in needed}
    if not VALUES.exists():
        with VALUES.open('x',encoding='ascii',newline='') as f:
            json.dump(small,f,indent=1)
            f.write('\n')
    assert json.loads(VALUES.read_text())==small


def operands(table):
    data=earlier()
    small=json.loads(VALUES.read_text())
    refs=records('verification')
    block=-1
    for i in sorted(map(int,small)):
        assert 1<i<=500*B and i not in data
        data[i]=int(small[str(i)],16)
        if table:
            j,k=divmod(i-1,B)
            if block!=j:
                check_memory(GIB)
                buf=(CACHE/f'{j:05d}.bin').read_bytes()
                assert sha256(buf).hexdigest()==refs[j]['sha256']
                block=j
            l,h=unpack_from('<II',buf,4*k)
            assert 4*(B+1)<=l<h<=len(buf)
            assert int.from_bytes(buf[l:h],'little')==data[i]
    return data


def check(mode):
    if mode=='write':
        generate()
    data=operands(mode!='check')
    groups=witnesses(OUT)
    old={key:{k for k in range(CASES[key],101) if all(k%t!=r for r,t in pairs)}
         for key,pairs in groups.items()}
    assert sum(map(len,old.values()))==191
    seen=set()
    add=0
    with FILE.open(encoding='ascii') as f:
        for row in DictReader(f):
            m,p,k,d,e,g,t,use=map(int,row.values())
            key=m,p
            assert k in old[key] and (m,p,k) not in seen
            assert 1<d and m*p**CASES[key]%d==0 and 1<e and (m*p**k-1)%e==0
            assert data[d]>0 and data[e]>0 and g>1 and data[d]%g==data[e]%g==0
            assert t>100 and pow(p,t,e)==1 and use in (0,1)
            seen.add((m,p,k))
            if use:
                assert (k%t,t) not in groups[key]
                groups[key].add((k%t,t))
                add+=1
    assert len(seen)==83 and add==29
    print('Verified',len(seen),'including',add,'used for density',flush=True)
    total=Fraction()
    left=0
    for (m,p),pairs in sorted(groups.items()):
        check_memory(2*GIB)
        keep=[k for k in sorted(old[m,p]) if (m,p,k) not in seen]
        assert keep and all(all(k%t!=r for r,t in pairs) for k in keep)
        left+=len(keep)
        top=Fraction(bound(pairs,MOD),S)
        lo,hi=count(pairs,MOD)
        assert lo<=top and billion(top)==billion(lo)==billion(hi)
        total+=top/lower_log(p)
        print(m,p,len(pairs),min(keep),len(keep),billion(top),flush=True)
    print('Left',left,'linear contribution',billion(total),'combined',billion(total)+227911722,flush=True)


if __name__=='__main__':
    assert __debug__ and argv[1] in ('write','table','check')
    check_memory(3*GIB)
    check(argv[1])
