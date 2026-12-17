"""Numerical inputs to the prime-power transfer and effective AP bounds."""
from check_records import records
from wide_records import prefix


def main():
    pages = [records(f) for f in ('verification','wide','wide-extra','stream','twin')]
    rows = sum(pages,[])
    B = 1074000000
    assert [int(r['end']) for r in rows]==list(range(100000,B+1,100000))
    bits = {int(r['end']):int(r['bits']) for r in rows}
    assert bits[B]==28255 and all(a<=b for a,b in zip(list(bits.values()),list(bits.values())[1:]))
    target = 2**(bits[B]-1)
    print('B, B^2, 3B^2, B^3',B,B**2,3*B**2,B**3)
    for h in (100,32,16,10,6,5,4,3,2):
        c = max(k for k,b in bits.items() if h*b<bits[B])
        assert (2**bits[c]-1)**h<target
        print('C, bits, h, C^2, t, CB, t',c,bits[c],h,c*c,h+1,c*B,h+2)
    a = prefix(19)
    for p,r,i,b in ((5,7,1,2),(7,13,1,2),(13,5,2,3),(17,73,1,3),(19,11,2,3)):
        assert a[p]==r**i and 2234**b <= p*1000**b
        j = 1
        x = r
        while x<target:
            x *= r
            j += 1
        gap = 1
        while r**gap<2521**b:
            gap += 1
        assert r**(j-1)<target<=r**j
        assert r**(gap-1)<2521**b<=r**gap
        print('p, r, j, difference, t',p,r,j,gap,j+gap)


if __name__=='__main__':
    if not __debug__:
        raise ValueError('Use assertions')
    main()
