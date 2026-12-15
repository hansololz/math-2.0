"""Independent arithmetic-progression replay of the top strip search."""
from math import isqrt, gcd
from os import environ
from fixed_strip import line


def cover(A, B, D, C, low, high):
    # The progression parameter is w=qE-ps. Choose (p,q) near the
    # slope with denominator roughly Z/sqrt(C); coverage uses only gcd.
    a,b,p,q=1,0,0,1
    u,v=D,abs(A)
    root=isqrt(C)
    for j in range(low.bit_length()-1,high.bit_length()):
        Z=1<<j
        left=max(low,Z)
        right=min(high,2*Z-1)
        H=C*D//Z
        while v and b+(u//v)*q<=Z//root:
            k,r=divmod(u,v)
            a,b,p,q=p,q,a+p*k,b+q*k
            u,v=v,r
        h=p if A>0 else -p
        assert q>0 and gcd(h,q)==1
        r=q*A-h*D
        shift=q*B
        pad=q*H
        # D*w lies in r*s+shift+[-pad,pad].
        lo=min(r*left,r*right)+shift-pad
        hi=max(r*left,r*right)+shift+pad
        inv=pow(-h,-1,q) if q!=1 else 0
        for w in range(-((-lo)//D),hi//D+1):
            z=D*w-shift
            if r>0:
                start=max(left,-((pad-z)//r))
                stop=min(right,(z+pad)//r)
            elif r<0:
                start=max(left,-((pad+z)//(-r)))
                stop=min(right,(pad-z)//(-r))
            else:
                start,stop=left,right
            if start<=stop:
                first=start+(w*inv-start)%q
                if first<=stop:
                    yield w,h,q,first,stop


def check(n,c,L,cap):
    A,B,D,C=line(n,c,L,cap)
    low=60000001
    # Prove 4|E|<s throughout, or its opposite, using Z > s/2.
    margin=4*(abs(B)*low+2*C*D)
    width=(D-4*abs(A))*low**2
    assert abs(width)>margin
    if width<0:
        return 0
    count=0
    k=2*c*(L-2*c)
    for w,h,q,first,last in cover(A,B,D,C,low,cap):
        count+=(last-first)//q+1
        # Multiply the test E(n²E+k)=0 mod s by q².
        value=w*(n*n*w+k*q)
        for s in range(first,last+1,q):
            if value%s:
                continue
            E=(w+h*s)//q
            assert q*E==w+h*s and E*(n*n*E+k)%s
    return count


def controls():
    for A in (-310,-1,0,74,413):
        for B in (-5120,-41,1,607):
            for C in (1,3,15):
                D=1024
                seen=[]
                for w,h,q,f,l in cover(A,B,D,C,5,93):
                    for s in range(f,l+1,q):
                        assert (w+h*s)%q==0
                        seen.append((s,(w+h*s)//q))
                direct=[(s,E) for s in range(5,94) for E in range(-55,56)
                        if abs(D*E-A*s-B)*(1<<(s.bit_length()-1))<=C*D]
                assert sorted(seen)==direct


def main():
    assert __debug__
    controls()
    last=int(environ['BF_REPLAY_STRIP'])
    first=int(environ.get('BF_FIRST_TOP','1'))
    assert 1<=first<=last<=100
    total=0
    for t in range(first,last+1):
        n,c=2*t+1,t*(t+1)
        cap=(8*n)**104
        subtotal=sum(check(n,c,L,cap) for L in range(-t,t+1))
        print('replay',t,subtotal,flush=True)
        total+=subtotal
    print('Completed replay',first,last,total)
