"""Combine the old exact conditional masses with the new primes,
keeping the dependence on the pair modulo 60. The new tests use at
most one line per prime and core class. Check against the uniform bound.
"""
from collections import defaultdict
from fractions import Fraction

from audit_pairs101 import exact
from check_more101 import verify,DEST,ceiling,lower_log
from memory_guard import check_memory,GIB

D=10**30


def estimate(groups):
    weights=[D]*900
    for q,mods in groups.items():
        mark=bytearray(900)
        for ell in mods:
            h=(ell-1)//q
            assert 60%h==0 and h%2==0
            x,y=pow(59,q,ell),pow(101,q,ell)
            assert pow(x,h,ell)==pow(y,h,ell)==1
            # Iterate on pairs (2a+1,2b) modulo h. Extend a matched
            # residue to 60 by repeating both coordinates.
            v=x
            for a in range(h//2):
                w=v
                for b in range(h//2):
                    if w==1:
                        for i in range(a,30,h//2):
                            mark[30*i+b:30*i+30:h//2]=bytes([1])*(60//h)
                    w=w*y*y%ell
                v=v*x*x%ell
        for i,bit in enumerate(mark):
            if bit:
                weights[i]-=weights[i]//q
    assert ceiling(max(weights)*10**9,D)==948044555
    return weights


if __name__=='__main__':
    assert __debug__
    check_memory(GIB)
    new=estimate(verify(DEST,False))
    print('Largest conditional survival confirmed',flush=True)
    coords,nums,den=exact()
    prior=defaultdict(int)
    for (u,v),n in zip(coords,nums,strict=True):
        assert u%2==1 and v%2==0
        prior[30*((u%60)//2)+(v%60)//2]+=n
    mass=Fraction(sum(n*new[j] for j,n in prior.items()),den*D)
    bound=mass/(2*lower_log(59)*lower_log(101))
    print('Combined fraction per billion',ceiling(mass.numerator*10**9,mass.denominator))
    print('Upper coefficient per billion',ceiling(bound.numerator*10**9,bound.denominator))
    assert ceiling(bound.numerator*10**9,bound.denominator)<=2235166
