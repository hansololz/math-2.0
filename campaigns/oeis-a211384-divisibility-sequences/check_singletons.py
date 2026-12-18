"""Check the two isolated arithmetic tests without importing the search.
Term values outside the initial literal prefix are numerical inputs.
"""
import json
from math import gcd, isqrt, lcm
from pathlib import Path

HERE=Path(__file__).resolve().parent


def prefix():
    a=[0,1,3]
    for i in range(3,102):
        m=lcm(*(a[d] for d in range(1,i) if i%d==0))
        a.append(a[-1]+m-a[-1]%m)
    assert (a[71],a[83],a[101])==(6826,18544,31249)
    return a


def check(first,a):
    n=71*83**2*101**2 if first else 83**3*101**2
    order=(71,83,101) if first else (83,101)
    q=(n-1)//2
    assert n==2*q+1
    for p in (*order,q):
        assert all(p%d for d in range(2,isqrt(p)+1))
    doc=json.loads((HERE/('singleton-1.json' if first else 'singleton-2.json')).read_text())
    t=int(doc['terms'][str(q)],16)
    assert t.bit_length()==(41638 if first else 44355)
    raw=t.to_bytes((t.bit_length()+7)//8,'little')

    def residue(m):
        r=0
        for c in reversed(raw):
            r=(256*r+c)%m
        assert r==t%m
        return r

    assert residue(72)==(61 if first else 37)
    assert residue(3)==1
    mods=[]
    for p in order:
        d=n//p
        v=int(doc['operands'][str(d)],16)
        assert v>0
        for i in range(1,102):
            if d%i==0:
                assert v%a[i]==0
        assert gcd(a[p],residue(a[p]))==(61 if first and p==83 else 1)
        assert gcd(v,residue(v))==(61 if first else 1)
        mods.append(v)
    L=lcm(*mods)
    D=3*t
    print('n, q, L bits, gcd',n,q,L.bit_length(),gcd(L,D))
    if first:
        assert gcd(L,D)==61 and n%83==a[83]%61==residue(61)==0
    else:
        assert L.bit_length()==13985 and gcd(L,D)==1
        r=pow(-D,-1,L)
        assert 0<r<L and (D*r+1)%L==0
        assert r.bit_length()==13981 and (3*r).bit_length()==13983
        assert (D*r).bit_length()==58338
        print('Bit lengths of least multiplier and least possible predecessor',r.bit_length(),(D*r).bit_length())


if __name__=='__main__':
    assert __debug__
    a=prefix()
    check(True,a)
    check(False,a)
