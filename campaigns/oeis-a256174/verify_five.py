"""Independent checker for the 5-adic two-tail exclusion.

Generate from the word itself, using gcd rather than a valuation formula.
No candidate files or search-module imports. All test moduli are powers of 5.
"""
from fractions import Fraction
from math import gcd, prod


def block(left, right, t, modulus, ends):
    # Compute first and second columns of the word by applying to basis
    # vectors. L and R are built outwards, left in reverse list order.
    word = left[::-1] + (Fraction(1),Fraction(1)) + right

    def apply(x,y):
        for z in reversed(word):
            u,w = z.numerator,z.denominator*t
            x,y = (u*x+w*y) % modulus, (w*x) % modulus
        if ends[0]:
            return (x-y) % modulus,0
        return x,y
    c1,c2 = (apply(1,1),(0,0)) if ends[1] else (apply(1,0),apply(0,1))
    return c1[0],c2[0],c1[1],c2[1]


def check(t, modulus, bound, min_T):
    # Lower denominators are powers of 5, or zero for an exhausted side.
    pending = [((),(),5,5)]
    nodes = leaves = full = 0
    while pending:
        left,right,l,r = pending.pop()
        nodes += 1
        if nodes > 200000:
            raise RuntimeError("Safety cap reached. No conclusion.")
        a,b,c,d = block(left,right,t,modulus,(not l,not r))
        g = gcd(modulus, b*r, c*l, d*l*r)
        if a % g:
            leaves += 1
            continue
        if l==r==0:
            if prod(z.numerator for z in left+right) >= min_T:
                raise ValueError(("closed word requires checking",left,right))
            full += 1
            continue
        # Prefer the right side in a tie. No choices are discarded here.
        take_right = r and (not l or gcd(b*r,modulus) <= gcd(c*l,modulus))
        D = r if take_right else l
        if D>3125:
            raise RuntimeError("large denominator, no conclusion")
        if bound is None or 5*D<=bound:
            pending.append((left,right,l,5*r) if take_right else (left,right,5*l,r))
        # At denominator D only positive reduced digits strictly below one
        # occur. Enforce budgets directly on the interleaved word.
        for i in range(1,D):
            if gcd(i,D)!=1:
                continue
            digit = (Fraction(i,D),)
            L,R = (left,right+digit) if take_right else (left+digit,right)
            outside = L[::-1]+R
            if sum(outside[::2])>=1 or sum(outside[1::2])>=1:
                break
            if take_right:
                pending.extend([(L,R,l,0),(L,R,l,5)])
            else:
                pending.extend([(L,R,0,r),(L,R,5,r)])
    return nodes,leaves,full


def main():
    z = Fraction(2,5)
    # Positive control. N=10, q=5, digits [2/5,1,1,2/5] return 1.
    if block((z,),(z,),2,5**9,(True,True))[0] != 0:
        raise AssertionError("control")
    for e in range(1,9):
        for sign in (-1,1):
            if e==8:
                t,modulus,bound,min_T = 2*sign,5**8,None,5**8
            else:
                t = 4*5**e + 2*sign
                modulus,bound,min_T = 5**24,5**e,t
            print('5-adic check', e if e<8 else '>=8', sign, check(t,modulus,bound,min_T))


if __name__=='__main__':
    main()
