"""Numerical inputs to the prime-power transfer and effective AP bounds."""
from sys import argv
from check_records import records
from wide_records import prefix


def main():
    pages = [records(f) for f in ('verification','wide','wide-extra','stream','twin')]
    assert len(argv)<=2
    B = 1074000000
    if len(argv)==2:
        B=int(argv[1])*100000
        assert 1074000000<B<=1250000000
        pages.append(records('continuation'))
    rows = sum(pages,[])
    assert [int(r['end']) for r in rows]==list(range(100000,B+1,100000))
    bits = {int(r['end']):int(r['bits']) for r in rows}
    assert bits[1074000000]==28255 and all(a<=b for a,b in zip(list(bits.values()),list(bits.values())[1:]))
    target = 2**(bits[B]-1)
    print('B, B^2, 3B^2, B^3',B,B**2,3*B**2,B**3)
    for h in (100,32,16,10,6,5,4,3,2):
        c = max(k for k,b in bits.items() if h*b<bits[B])
        assert (2**bits[c]-1)**h<target
        print('C, bits, h, C^2, t, CB, t',c,bits[c],h,c*c,h+1,c*B,h+2)
    a = prefix(19)
    if B>=1200000000:
        from ap_bounds import ITER,ROWS
        cases=[(p,r,i,2*ROWS[j][-2],ROWS[j][-1],b) for p,r,i,j,b,k in ITER]
    else:
        cases=[(p,r,i,2234,2521,b) for p,r,i,b in
               ((5,7,1,2),(7,13,1,2),(13,5,2,3),(17,73,1,3),(19,11,2,3))]
    for p,r,i,u,h,b in cases:
        assert a[p]==r**i and u**b <= p*1000**b
        j = 1
        x = r
        while x<target:
            x *= r
            j += 1
        gap = 1
        while r**gap<h**b:
            gap += 1
        assert r**(j-1)<target<=r**j
        assert r**(gap-1)<h**b<=r**gap
        print('p, r, j, difference, t',p,r,j,gap,j+gap)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Use assertions')
    main()
