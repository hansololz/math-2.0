"""Small local tests for prime C. Test both u=1 and v=1.

Swapping a,b while negating N would also negate and exchange u,v.
This test is exploratory. All equations are necessary, so a surviving residue
need not lift. Complete enumeration includes zero residues.
"""
from collections import defaultdict
from math import gcd
import os
from time import monotonic


def analyze(m,reverse):
    rows=defaultdict(set)
    basic=defaultdict(set)
    for a in range(m):
        for b in range(m):
            d,V=a-b,a*b
            for h in range(m):
                s=a+b+h
                U=(a+h)*(b+h)
                E=h*h-a*a-b*b
                for n in range(m):
                    if (E*n*n-U*(d*n+V))%m:continue
                    C=(E*(V-d*n)+U*d*d)%m
                    if m%2==0 and C%2:
                        assert a*b*h%2==1 and n%2==0
                        if m%8==0:assert E%8==7
                    if gcd(C,m)!=1:continue
                    u,v=(C**3,1) if reverse else (1,C**3)
                    if (C*C*((h-a)*n-a*h)-u*a**4)%m:continue
                    if (C*C*((h-b)*n+b*h)-v*b**4)%m:continue
                    basic[C].add(E%m)
                    P=E*n-U*d
                    Z=C*d*s+P*E*(h-a-b)
                    if (Z**2-C*(2*C**2+C*E**2+E**4-E*(v-u)))%m:continue
                    rows[C].add(E%m)
    return basic,rows


def main():
    assert __debug__
    t=monotonic()
    limit=int(os.environ['BF_MOD_INDEX'])
    assert 8<=limit<=65
    reverse=bool(int(os.getenv("BF_REVERSE_INDEX","0")))
    print("Testing v=1" if reverse else "Testing u=1")
    for m in (2,3,4,5,7,8,9,11,13,16,17,19,23,25,27,29,31,32,37,41,43,47,49,53,59,61,64):
        if m>limit:break
        basic,rows=analyze(m,reverse)
        # a=b=1, h=-1, N=0, U=0, E=C=-1, u=1, v=-1, Z=0.
        if not reverse:assert m-1 in rows[m-1]
        # At C=1 both orientations coincide. Check small cases independently.
        if m<=16:
            from outer_gap import witness
            assert {e for e in range(m) if witness(1,1,1,e,m)}==basic[1]
        if m%8==0:
            for r in rows.values():assert all(e%8==7 for e in r)
        possible=[c for c in range(1,m) if gcd(c,m)==1 and (m%3!=0 or c%3==1)]
        shown={c:sorted(rows[c]) for c in possible if m<=9 or c==1 or m in (32,64) and c<9}
        print(m,'C ruled out',[c for c in possible if not rows[c]],
              'E for C',shown,'counts',sum(map(len,basic.values())),
              sum(map(len,rows.values())),round(monotonic()-t,3),flush=True)
        assert monotonic()-t<int(os.environ.get('BF_SEC','60'))
