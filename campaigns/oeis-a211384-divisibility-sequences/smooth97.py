"""Find small crossed divisors for the odd 97-smooth reduction.
The proof check is check_smooth97.py. Uses the first 50M masks and one
previously certified obstruction above 50M.
"""
from csv import writer,reader
from math import gcd,isqrt
from pathlib import Path
from sys import argv

from masks import masks, SMALL
from density import primes


def find():
    F=masks(500)
    H=len(F)-1
    P=primes(97)[1:]
    cap={29:5,37:4,59:4,73:4}
    residual={(1,59):13,(67,29):11,(11,73):7,(17,73):12,
              (23,73):5,(59,73):8,(83,59):4}
    proof={(7*59**4,2,3)}
    base={}

    def pair(ds,z,period=0):
        # A predecessor divisor must work for the full progression.
        m=gcd(z-1,period)
        found=None
        for e in range(2,min(H,isqrt(m))+1):
            if m%e==0:
                for d in sorted(ds):
                    w=F[d]&F[e]
                    if w:
                        found=(d,e,SMALL[(w&-w).bit_length()-1])
                        break
            if found:
                break
        if not found:
            for e in (m//j for j in range(isqrt(m),0,-1) if m%j==0 and m//j<=H):
                for d in sorted(ds):
                    w=F[d]&F[e]
                    if w:
                        found=(d,e,SMALL[(w&-w).bit_length()-1])
                        break
                if found:
                    break
        assert found,(z,period)
        proof.add(found)

    def visit(n,start,ds):
        if n%84821527==0:
            return
        active=[p for p,k in cap.items() if n%(p**k)==0]
        assert len(active)<=1
        if active:
            p=active[0]
            m=n//p**cap[p]
            if (m,p) in residual:
                base[m,p]=n
                for k in range(cap[p],residual[m,p]):
                    pair(ds,m*p**k)
            else:
                for r in range(2):
                    pair(ds,n*p**r,p*p-1)
        elif n>200_000_000 and n!=451853159:
            pair(ds,n)

        for i in range(start,len(P)):
            p=P[i]
            if p in active:
                continue
            new={d*p for d in ds if d*p<=H}
            bad=next((d for d in sorted(new) if F[d]&2),None)
            if bad is not None:
                proof.add((bad,2,3))
            else:
                visit(n*p,i,ds|new)

    visit(1,0,{1})
    assert set(base)==set(residual)
    print('Obstructions',len(proof),'maximum index',max(max(row[:2]) for row in proof))
    return sorted(proof)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Assertions required')
    rows=find()
    target=Path(__file__).with_name('smooth97.csv')
    if argv[1:]==['--export']:
        with target.open('x',encoding='ascii',newline='') as f:
            out=writer(f,lineterminator='\n')
            out.writerow(('divisor','predecessor_divisor','common_prime'))
            out.writerows(rows)
    else:
        with target.open() as f:
            assert rows==[tuple(map(int,row)) for row in list(reader(f))[1:]]
