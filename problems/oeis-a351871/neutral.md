# Escape with repeating gcds

Claim with finite computational component. If at least one seed is even or the eventual gcd word has product >1, and the gcd sequence is eventually periodic with a period at most 10, the positive term sequence is eventually periodic. The all-one word is excluded below. This is a special case relevant to the drift obstruction at https://lefttosolve.com/p/oeis-a351871.R1.H2.R1.H2 . The tracker already contains an affine-drift reduction. No priority claim.

First, if the gcd is always 1 on a tail, the shifted pair (x+1,y+1) follows the Fibonacci matrix. Modulo 3 the nonzero pairs form one eight-cycle (start at (1,1) and iterate), so a pair (1,1) occurs unless both shifted coordinates vanish mod 3. The latter exception must be considered separately. For a mixed/even start it is simpler to work modulo 2: the shifted pair is nonzero and cycles through all three nonzero pairs, producing two even terms. For odd starts with shifted terms divisible by 3 one needs an additional argument. Accordingly the claim above is restricted to product of gcds >1 OR at least one even seed.

Discard the preperiod, and let p be the least period of the gcd word. Let G be its product, assumed >1. Use P from finiteness.md. The differences u_k of consecutive states sampled every p steps satisfy u_{k+1}=P u_k. Consecutive difference determinants are integers and are multiplied by (-1)^p/G, hence vanish. If u_0 is zero we are done. Otherwise u_0 is a rational eigenvector with rational eigenvalue r. All r^k u_0 are integral, so r is integral. Also P has integral inverse (each one-step inverse has rows (-1,g),(1,0)), so 1/r is a rational algebraic integer and therefore integral. The value -1 gives repetition after 2p. The only escape possibility is r=1.

Thus at each phase the pair increments after p steps by a fixed vector (v_i,v_{i+1}), necessarily nonnegative by positivity forever. These velocities are periodic and satisfy g_i v_{i+2}=v_i+v_{i+1}, hence are all positive, since a zero propagates backwards. Their adjacent gcds are constant D because gcd(v_{i+1},v_{i+2}) divides v_i and v_{i+1} and the chain is cyclic. Also g_i divides D by taking differences of the original terms at that phase. Write w_i=v_i/D. The adjacent w pairs are coprime.

## Exhaustive enumeration

The neutral condition is H=1 with H as in finiteness.md. For p>=2, multiplying by G gives

    product(g) + (-1)^p = sum over independent index sets S of product(g_i for i in S).

Indeed in the trace expansion for matrices [[0,g],[1,1]] each visit to the top row forces a bottom row on either side. Include the empty set. For p=1 the equation is g=2. H increases strictly in each reciprocal on the positive orthant (for even p the all-bottom term cancels, but the single-top terms still cover every variable).

Both searches assign denominators from smallest upward. For a partial word the limiting value at zero remaining reciprocals must be strictly below 1. Otherwise discard. Raise the common minimum of the remaining entries until H falls below 1, then stop since all larger entries only decrease H. This always terminates by the limit test. Equality forces all remaining entries equal to that minimum. The last free denominator can be solved linearly. Retain only strictly lexicographically least rotations, excluding proper powers. The least gcd period permits this exclusion.

* neutral.py uses scaled two by two products and breaks ties by index. It recovers primitive w from the positive fixed eigenvector. Indeed a cyclic rational eigenvector scaled to a primitive initial integral pair remains primitive integral: applying the integral inverse around a period gives integral intermediate pairs, and the adjacent gcd chain is constant. Define L_i=w_i x_{i+1}-w_{i+1} x_i. This must be integral and periodic, and satisfies L_{i+1}=g_i w_{i+1}-L_i/g_i by substitution. The periodic solution is unique since G>1. Summing differences of x_i/w_i gives D=sum L_i/(w_i w_{i+1}). See drift.py, neutral.txt, longer.txt.
* audit.py independently enumerates subsets attaining each minimum, using path independent-set polynomials. A zero placeholder means take the leading coefficient in that denominator. For each surviving word it composes the inverse affine steps to x=U(x+D w)+c for the starting column x and primitive starting velocity w. Thus a left eigenvector l of U for 1 gives D=-lc/(lw). The other eigenvalue is (-1)^p G so the simple eigenvalue guarantees nonzero pairing. This check only requires D integral and divisible by all g_i. It may keep extra integral D values where L fails integrality.

The respective primitive rotation counts for p=1 through 10 are 1, 0, 3, 10, 22, 111, 565, 1885, 10299, 65159. No candidate passed all necessary tests in the first search. The independent inverse calculation in audit.txt matched all counts and excluded every candidate as well.


## Extension for mixed orbits

neutral_mixed.py starts with g_0=1, possible by Return.returns and the least rotation convention. It applies the necessary parity, adjacent valuation and mod 3 filters of short.md, then the neutral polynomial recursion and inverse formula above. There is also a cheap bound D<=sum g_i. In fact x_(i+2)/w_(i+2) is the weighted average of the preceding two ratios with weights w_i,w_(i+1), plus g_i/w_(i+2). Thus the maximum increases by at most g_i at each step, and after a lap it increases by exactly D. As lcm(g_i) divides D and D>0 this gives an early rejection. In neutral_mixed.txt keys 0,1,2 count words after viability, after this lcm test, and after requiring an integral D. A printed check line would require review.
The mixed enumeration completed through period 13. At length 12 the counts were 11575, 61, 0, and at 13 they were 48435, 98, 0. No growing mixed orbit with a repeating gcd tail of least period at most 13 survived these tests.

## Formal result

On 13 December 2026, Drift.alternative in Proof.lean compiled with only propext, Classical.choice and Quot.sound (lean-report.txt). It assumes a positive natural sequence satisfying the actual recurrence, a positive p, a p-periodic sequence of gcds, and at least one gcd greater than one. Its conclusion is that 2p is a period of the terms or that the integer differences a(i+p)-a(i) have period p. Apply to the tail for an eventually periodic gcd word. The subsequent slope and search arguments are separate.

The formal proof avoids rational eigenvalues. Denote a(i+p)-a(i) by v_i. The determinants of consecutive pairs of v and its p-shift vanish by descent of absolute value. Among all nonzero integer combinations of any neighboring v entries choose one of minimum absolute value m. Transfer its coefficients forward by p steps via the integral inverse. Apply the original coefficients at the later pair and the transferred coefficients at the original pair. The two values multiply to m squared by vanishing of the determinant. Each has absolute value at least m, hence exactly m. This forces the two pairs to agree up to a common sign, which propagates by the recurrence.
