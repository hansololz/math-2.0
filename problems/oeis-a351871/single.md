# A density theorem for gcds supported on one prime

**Theorem.** Fix a prime p and a positive integer B. Of the ordered pairs of positive seeds at most N in each coordinate, at most O_(p,B)(N^(2-epsilon)) have both properties below, for some epsilon>0 depending only on p,B.

1. Every adjacent gcd belongs to {1,p,...,p^B}.
2. Infinitely many adjacent gcds exceed one.

This applies to either parity. In particular it bounds the number of starting states belonging to cycles with this gcd restriction. For p=2 or 3, condition 2 may be replaced by the existence of a single nonunit gcd. For p>=5 one must distinguish permanent gcd-one tails. The theorem does not rule out individual cycles or a fixed finite alphabet with several primes.

## Reduction to a one-prime model

Ignore all other primes by replacing each gcd by p^a with a=min(v_p(X),v_p(Y)) for the current pair (X,Y). Kill the process if a>B. On seeds satisfying condition 1 this agrees with the actual recurrence. Call a pair divisible by p in both coordinates a mark. Between marks the step is (X,Y) -> (Y,X+Y+1). This is a permutation modulo p, so a first mark, if any, occurs within p^2 steps.

At a mark let g=p^a with 1<=a<=B, and Z=g+(X+Y)/g. The state just after the step is (Y,Z), congruent to (0,d) modulo p where d=Z mod p. Thus d determines whether a next mark occurs, and the number of intermediate unit steps. We consider transitions from mark to mark, with failure if there is no next mark.

All distribution statements can be read as uniform counting of residues modulo arbitrarily high powers of p. Equivalently use the normalized uniform measure on pairs of p-adic integers, meaning that specifying both coordinates modulo p^m costs p^(-2m). Any finite number of steps needs only a finite input precision. A branch with given a,d and a next mark is injective, being a composition of invertible affine maps over the rationals. Its inverse on a terminal pair first undoes the unit steps and then takes

    (Y,Z) -> (p^a Z - Y - p^(2a), Y).

The image of any terminal residue cylinder under this inverse has measure p^(-a) times the original measure. Indeed the unit maps are unimodular, and the last map is a permutation of coordinates and shears with a single multiplication by p^a. Requiring the correct branch can only decrease that upper bound.

## The primes p>=5

For a next mark, (1,1+d) must reach (1,1) under (u,v)->(v,u+v) modulo p. The form u^2+uv-v^2 changes sign, so 1-d-d^2 equals 1 or -1 modulo p. Thus d is among 0,-1,1,-2. For each a there are at most four inverse branches. Pulling any set of terminal marks back through all branches multiplies measure by at most

    rho = 4 sum_(a=1)^B p^(-a) < 1.

This includes p=5 because B is finite. Hence the measure surviving k returns is at most rho^k. For p>5 one can also sum over all a for this measure estimate, though the finite-precision argument at the end uses the fixed cap.

## The primes 2 and 3

For p=2, d=0 gives an immediate mark and d=1 gives two intervening unit steps. For p=3, d=0,2,1 give respectively zero, two, seven intervening steps. These statements follow by iterating (0,d) modulo p. In particular marks recur as long as the cap is respected. The three return formulas, according to the number of intervening steps, are

    0     (Y,Z)
    2     (Y+Z+1, Y+2(Z+1))
    7     (8Y+13Z+20, 13Y+21Z+33).

For the fixed cap put M=p^(B+1). Mark residues modulo M determine a and d, or detect failure. Conditional on a surviving state with uniform lifts, Z ranges uniformly over the p^a residues modulo M fixed modulo M/p^a. For each choice, the lifts of (Y,Z) in that new class are uniform again. Indeed for a fixed Y lift and a fixed allowed Z lift the inverse above gives exactly the required X class, and the inverse volume multiplier is constant. The subsequent unit steps preserve uniform lifts. This gives a finite Markov chain on mark residues with a failure state. In particular, a closed set avoiding failure must contain **all** possible successors of each of its members.

We prove by induction on B that there is no nonempty such set. At cap zero every mark fails. If a closed set at B contains no mark of exponent B, starting uniformly in any one of its classes would give positive measure surviving forever at cap B-1, impossible by induction. Indeed absence of a closed live set in a finite chain implies exponentially decreasing survival: from every live state a positive-probability path to failure exists, and one can take the maximum path length and minimum positive path probability over these finitely many choices. Thus take a state of exponent B in the proposed closed set. Write g=p^B and Y=g u. Here Z may be freely prescribed modulo M subject only to Z=d modulo p.

### p=2

For d=1 take Z=-1 modulo M. Both coordinates at the next mark are Y modulo M. This gives failure if u is even, and otherwise exponent B with d=0. For d=0 take Z=0 modulo M. Unless this fails it gives exponent B with d=1 and second coordinate zero modulo M. Taking Z=-1 now forces failure.

### p=3, reaching a useful family

At d=0 take Z=0 modulo M. Unless this fails it gives exponent B with second coordinate zero and new d equal to 1 or 2.

At d=2 take Z=-1+g t. The next pair divided by g is (u+t,u+2t) modulo 3. For u=0 take t=0 to fail. For u=1 choose t to make u+2t=2. This yields another d=2 with u now 2. For u=2 choose t to make u+2t=0, which gives d=1 with second coordinate zero modulo M. Thus a d=0 or 2 at the top exponent either leads to failure or reaches d=1 with 9 dividing Y.

If d=1 and 9 does not divide Y, then B=1. For the seven-step formula denote the next mark by (X',Y'). One has

    13Y'=Y+9+21X'.

As Z runs over 1 modulo 3, X' runs over all multiples of 3 modulo M. Here Y'/3=Y/3 modulo 3, a unit. Choose X'/3 opposite to it, giving a top-exponent d=0. This reduces to the previous case.

We may therefore assume d=1 at a top-exponent state with 9 dividing Y. The same seven-step formula now shows that the closed set contains the entire family

    (X',Y')=3(x,b+s x) modulo M,   x arbitrary modulo 3^B,
    b=(Y/3+3)/13,   s=21/13.

Here and below divisions by units are modular, and b,s are multiples of 3. A family that already contains a failing state is a contradiction.

### p=3, moving the family

For any such family restrict to x=1 modulo 3. Those inputs have exponent exactly 1 and d=1. With y=b+s x, one has Z=3+x+y. Dividing the seven-step output by 3 gives

    x'=(13x+37y+59)/3,     13y'=y+3+21x'.

Every x' modulo 3^B is possible. To see this, choose lifts of b,s modulo 3^(B+1), solve

    x=(3x'-37b-59)/(13+37s),

and observe that x=1 modulo 3. The resulting lifted input belongs to the original family modulo M, so its output must belong to the closed set. Substitution yields a whole new family with

    s'=(21+3s/(13+37s))/13,
    b'=(b+s(-37b-59)/(13+37s)+3)/13.

These are well-defined modulo 3^B and preserve divisibility by 3. At B=1 the original family already contains (0,0). Otherwise the slope map increases the 3-adic divisibility of a difference by at least one, by subtraction. Thus after B steps s becomes constant modulo 3^B. Its fixed value is 3 modulo 9, since the term containing 3s vanishes there.

From then on b maps to U b+V where U=1 modulo 3 and V=6 modulo 9. Indeed U=1/(13+37s) and V=(3-59s/(13+37s))/13. This affine permutation is transitive on the multiples of 3 modulo 3^B. For any b there, the first displacement (U-1)b+V has valuation 1. The displacement after 3^j iterations is the first displacement times the geometric sum of 3^j powers of U. That sum has valuation j by factoring it into j factors 1+w+w^2 with w=1 modulo 3, each equal to 3 modulo 9. Taking integer lifts justifies this also when the displacement vanishes modulo 3^B. Hence the orbit length is exactly 3^(B-1), the full size of the set.

Eventually b=0, so x=0 yields a failing mark. This contradicts closure and completes the induction.

## From measures to seed counts

In all cases surviving the first k mark returns has probability O(rho^k) for some rho<1, allowing the bounded initial unit steps to a first mark. Their inverse maps preserve uniform measure, so a union over the at most p^2+1 possible first-hit times suffices. A precision of p^(B+1+kB) in the starting pair suffices to decide these k returns: each nonunit step loses at most B digits, and unit steps lose none. Detecting no next mark uses only the residues modulo p.

For large N choose k=floor((log_p N-B-1)/B). The modulus is at most N, so each pair of residues occurs in the seed box at most four times its average frequency. The bound follows with any sufficiently small positive epsilon less than -log(rho)/(B log p).

This is an informal proof. The one-prime model was deliberately enlarged, so no independence of gcds in the original recurrence is assumed.
