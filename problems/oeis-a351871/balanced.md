# How long can the gcd pattern 2,1,3 last?

14 December 2026 UTC. Mathematical argument with separate finite controls. This note concerns the surviving component in [cap.md](cap.md). It does not assume the mixed conjecture.

## Theorem

Let H(k) be the smallest maximum of two positive integer seeds whose first 3k consecutive gcds are the word (2,1,3) repeated k times. For every k>=1 such seeds exist, and

    log H(k) = (k/2) log 6 + O(k/log k)   as k tends to infinity.

Equivalently the longest prefix of complete repeats among seeds at most N in each coordinate is (2+o(1)) log_6 N. These repeats are possible starting at even-even marks congruent to (0,2) modulo three. No pair can sustain this word forever. This gives a quantitative obstruction to any attempt to eliminate the remaining component using a fixed limit on consecutive 213 blocks.

## The affine lattice and a sharp lower bound

For a prescribed gcd g put F_g(X,Y)=(Y,g+(X+Y)/g) over the rationals. Its inverse is the integral affine map (Y,Z) -> (gZ-g^2-Y,Y). A 213 block sends a column (X,Y) to

    W = (X+3Y+6)/2,       U = (X+2Y+14)/3.

The fixed point of this affine map is c=(-24,-10). Its inverse is c+T(V-c), where

    T = [-4   9]
        [ 2  -3].

Thus all legal starting pairs belong to c+L_k with L_k=T^k Z^2. Conversely every point of this coset gives integer intermediate values under the prescribed updates, since it is obtained by applying integer inverses from an integer terminal pair. For positive seeds all those prescribed values are positive. We must still ensure that the gcds are exact.

The form Q(v)=det(v,Tv)=2x^2+xy-9y^2 has discriminant 73 and is nonzero on every nonzero integer vector. Furthermore Q(Tv)=-6 Q(v). Put D=6^k. Every nonzero v in L_k satisfies

    D <= |Q(v)| <= 12 ||v||_infinity^2.

A positive starting pair cannot be c. Consequently H(k)+24 >= sqrt(D/12). This also rules out an infinite repetition.

## Choosing a balanced basis

There is a basis e,f of L_k with both Euclidean lengths O(sqrt D), with absolute constants. Indeed L_k has index D. Two of the points in the square of integers from zero to floor(sqrt D) in each coordinate agree modulo L_k. Thus a shortest nonzero e has Euclidean length <=sqrt(2D), and the form bound gives length >=sqrt(D/12). Its coordinates in any lattice basis are coprime by minimality. Extend it to a basis by Bezout, and subtract an integer multiple of e from the second vector f to make its parallel component at most half the length of e in absolute value. Its perpendicular component has length D/||e||. This proves the assertion. Write E for the matrix with these basis columns.

## Avoiding small primes

Consider prescribed starting pairs c+Ew for integer parameter columns w. At every phase the input pair is integer affine in w. Its linear part is a product of the remaining inverse steps and a unimodular matrix. In particular its determinant has no prime divisor other than 2 and 3, since E=T^k times a unimodular matrix.

For the residue tests at 2 and 3 impose w=0 modulo 36. At w=0 the prescribed successive pairs are

    (-24,-10),  (-10,-15),  (-15,-24),  then back to (-24,-10).

The gcds of the absolute values are 2,5,3. These have precisely the required 2-adic and 3-adic valuations. The modulus contains both 4 and 9, excluding an unintended extra power at either prime. All intermediate pairs preserve these congruences by integrality of the affine maps. The first mark is (0,2) modulo 3. For p>=7, w=0 modulo p at every chosen small prime also works by the same three pairs.

For p=5 the center is unsuitable. Choose w so the initial pair equals (0,2) modulo 5, possible because E is invertible modulo 5. Under a full block, the successive mark residues encoded as 5X+Y (reduced coordinates) are

    2, 6, 4, 24, 7, 23, 13, 9, 11, 16, 8, 17, then 2.

Substitution into the three individual updates modulo 5 shows no intermediate pair is (0,0) either. This works for every length.

Let z=C k/log k, for a large absolute constant C and sufficiently large k. Using the Chinese remainder theorem, take a simultaneous parameter class w=w0 mod R where

    R = 36 * 5 * product of primes from 7 through z.

Here log R=O(z). For completeness, the product of primes in (n,2n] divides binomial(2n,n)<=4^n. Summing the logarithmic bound over dyadic intervals proves the estimate and also gives

    sum over primes p>z of 1/p^2 <= C0/(z log z)

for an absolute C0. Indeed in the dyadic interval (2^j,2^(j+1)] there are at most 2^(j+1)/j primes. Start with j=floor(log_2 z).

## Avoiding all remaining primes without losing the exponent

Set L=k^4. Use parameters w=w0+R(h+(i,j)) with 0<=i,j<L. Choose the integer translation h so that all these initial pairs are positive and both coordinates are O(R L sqrt D). To see this, approximate a point (P,P) in the initial plane by c+Ew0+R E h, rounding both basis coefficients. The maximum error is at most R(||e||+||f||)/2. It suffices to take P=2R(L+1)(||e||+||f||). The entire box is then in the positive quadrant.

For each of the 3k input phases the affine pair in i,j has linear determinant supported only at primes <=z. For z<p<=L it therefore vanishes simultaneously at just one residue pair modulo p. By a union bound the proportion lost in this range is at most

    3k sum_{z<p<=L} (1/p + 1/L)^2
    <= 12k C0/(z log z) < 1/2

for sufficiently large C and k.

At one phase write the pair as (a i+b j+e0, c0 i+d j+f0). All coefficients have logarithmic size O(k), using a bound on log(2+absolute value). Indeed the seeds have this bound, each forward prescribed update increases their maximum by at most a fixed factor, and linear coefficients are differences at neighboring points. A common prime p>L must divide

    (ad-bc0)i + d e0-b f0.

Its slope is nonzero. Discard the at most one i for which this expression vanishes. For each other i the number of possible large primes is O(k/log L), by the size bound. Each prime excludes at most one j in the box, since the linear part remains invertible modulo p and L<p. Across all phases the proportion lost here is O(k/L+k^2/(L log L))=o(1).

Some parameter survives. All prescribed gcds are then exact, so determinism gives a genuine positive trajectory with the required prefix. Its height is O(R L sqrt D), proving the upper bound. Existence for smaller k follows by taking a shorter prefix of a sufficiently long example. Inverting the two logarithmic bounds gives the stated longest-prefix interpretation.

## Finite controls and limitations

[Script](balanced.py), [raw trials](balanced.txt), [trials using congruences](balanced_crt.txt). The initial deterministic random search did not find examples for k>=100 among the tested lengths within its 40000 trials per length. The second search restricts parameters by small primes, then checks each gcd directly. It produced an example even at k=1000. The search filter uses 12 instead of 36 and therefore still needs an explicit check at 3, as well as all other exact gcd checks. The proof above uses 36. These tests are illustrative and do not establish the asymptotic formula.

Run with the project interpreter in this folder using balanced.py, then balanced.py crt. The columns are k, the two starting terms, and the successful trial index. No claim is made about the orbit after the prefix or optimality of a displayed example.

The [independent replay](word_audit.py) checked the full mod-5 cycle, the fixed point and form by exact symbolic arithmetic. For all 25 successful examples the ordinary Euclidean remainder algorithm confirmed every individual gcd. The endpoint form was also checked against (-6)^k times the terminal form. See [results](word_audit.txt).
