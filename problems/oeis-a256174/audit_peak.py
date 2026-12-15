"""Read peak records, verify primitive heights and replay balanced joins."""
from collections import defaultdict
from fractions import Fraction
from time import monotonic
from struct import unpack
from cyclic import val, matrix


def verify(path,b,p,row,seconds):
    stop=monotonic()+seconds
    s,mi,ma,n,*_=row
    N=b*(b+1)
    got=defaultdict(set)
    got[1,0].add(())
    got[-1,0].add(())
    records=0
    with path.open('rb') as data:
        while True:
            side,g,k=unpack('<iii',data.read(12))
            if side==3:
                assert g==records and k==0 and not data.read(1)
                break
            if not records%2048 and monotonic()>stop:raise TimeoutError(records)
            records+=1
            assert -2<=side<=2 and 0<=g<=k<=ma
            w=unpack(f'<{k}H',data.read(2*k))
            m=sum(w)
            assert all(0<r<=s for r in w) and m<=2*s
            (a,c,d,e),den=matrix(w,N,p)
            v=val(p,den)
            if side==0:
                assert g==0 and all(z%p**v==0 for z in [a,c,d,e])
                got[0,m].add(w)
            else:
                # Matrix is in input order, apply transpose.
                u=1 if side>0 else -1
                X=a+d*u
                Y=c+e*u
                assert X and Y and min(val(p,X),val(p,Y))==g+v
                if abs(side)==2:assert X%p**(g+v+1)==0
                got[side,g].add(w)
    assert got[0,0]=={()}
    print('Audited',records,'unique',sum(map(len,got.values())),flush=True)
    tests=fits=balanced=0
    for kind in [1,2]:
        for j,h in list(got):
            if j!=kind or (-j,h-n) not in got:continue
            for lo in got[j,h]:
                if monotonic()>stop:raise TimeoutError(tests)
                for hi in got[-j,h-n]:
                    m=2*s-sum(lo)-sum(hi)
                    if not 0<=m<=2*s:continue
                    if kind==2:
                        if m> s or m%p==0:continue
                        centers=[(m,)]
                    else:
                        centers=got[0,m]
                    for gap in centers:
                        tests+=1
                        if not tests%65536 and monotonic()>stop:raise TimeoutError(tests)
                        w=lo+gap+hi[::-1]
                        if not mi<=len(w)<=ma:continue
                        fits+=1
                        if sum(w[::2])!=s:continue
                        balanced+=1
                        assert sum(w[1::2])==s
                        r=Fraction(1)
                        for length in w:r=1/r+Fraction(length,N)
                        assert r!=1,(N,w)
    print('Completed peak audit',b,s,tests,fits,balanced,'returns 0',flush=True)
