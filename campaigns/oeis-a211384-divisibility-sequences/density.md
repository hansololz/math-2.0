# Sifting all unit jumps by consecutive divisors

The upper asymptotic density of all unit jumps in [A211384](problem.md)
is **less than 0.225735**. This uses the finite calculation at 200 million
below. It also bounds the density of all pairs with coprime adjacent terms.

Write \(E,O\) for the even and odd members of the pair \(n,n-1\), in
that order. If \(e\mid E\), \(o\mid O\) and \(\gcd(A(e),A(o))>1\),
then \(\gcd(A(n),A(n-1))>1\). This rules out any unit jump.
[The earlier modulus 27720 calculation](https://github.com/alchemist2014/left-to-solve-research/blob/b37e4f4504225555c2196c38de7f85013e7d80d0/number/A211384.md)
uses this test on two fixed gcds. The calculations below also test
divisors formed from further primes.

Every upper bound here measures the proportion of **all** positive indices.
A bound holds for every complete period of the finite congruence test.
Consequently it bounds upper asymptotic density, including for the smaller
set of composite exceptions. A bound below 1 does not imply finiteness.

## Base weights and a simple extension

Take an even modulus \(M\). Group residues by \(e=\gcd(E,M)\) and
\(o=\gcd(O,M)\). To compute the weights, first fix which index is even.
For an odd prime power \(p^h\) exactly dividing \(M\), there are

* \((p-2)p^{h-1}\) classes where neither side contains \(p\),
* \((p-1)p^{h-j-1}\) where a specified side contains exactly \(p^j\)
  for \(1\le j<h\), and
* one where a specified side contains \(p^h\).

For 2 only the even side can contain the power. Count it twice to combine
the two orientations, which have identical counts at odd primes. Multiply
the local counts by the Chinese remainder theorem. They sum to \(M\).

Fix a class. Each new prime \(q\nmid M\) gives three cases with weights
\(1/q,1/q,1-2/q\), according as it divides \(E\), divides \(O\), or divides
neither. Different primes are independent under uniform sampling of the
residues modulo the enlarged period. When \(q\mid E\) one can use the
divisor \(eq\), or just \(q\) if \(eq\) exceeds the table. Likewise
on the other side. If \(c_q\) of the two divisibility cases fail, multiply
by \(1-c_q/q\). [density.py](density.py) computes this version.

## Joint tree

[tree_bound.py](tree_bound.py) starts with \(M=2^5 3^3 5^2 7^2\).
It splits at primes \(11\le q\le Y\) in ascending order while \(eo\le H\).
A divisibility branch replaces the corresponding index by \(eq\) or
\(oq\). The restriction \(HY\le N\) keeps the final split within the
available table \(1,\dots,N\). For speed [masks.py](masks.py) records
which primes through 23 divide each term. A common bit is a certificate
of a forbidden pair. Ignoring larger common factors is conservative.

At a leaf, use fresh primes not yet split. Instead of testing \(eq\) one
may test \(dq\) with \(d\mid e\), chosen small enough to stay in the
table over a band of primes. Independent products for the two sides
give an upper bound because \(1-2/q\le(1-1/q)^2\). Each band is disjoint.
Grouping primes with identical masks merely regroups the multiplications.

## More than one new prime on a side

For fixed \(e,o\) in a leaf, let \(X_q,Y_q\) be the indicators of \(q\)
dividing \(E,O\), respectively, for the remaining primes. In each coordinate
at most one is 1. Define \(F(X)\) to be the event that **all** available
products of a divisor of \(e\) with a subset of primes present in \(X\)
pass the bit test against \(o\). Only products through \(N\) are considered.
Define \(G(Y)\) analogously. Both are decreasing functions of their own
indicator vectors. A unit jump requires both.

The separation inequality is
\[
\Pr(F\cap G)\le \Pr(F)\Pr(G).
\]
Indeed, conditional on \(X\), the \(Y_q\) are independent. If \(X_q=1\)
then \(Y_q=0\), and if \(X_q=0\) then \(Y_q=1\) with probability \(1/(q-1)\).
So the conditional mean of \(G\) increases with \(X\). Its covariance with
\(F\) under the product distribution of \(X\) is nonpositive. For one
Bernoulli coordinate the covariance is the product of the two increments
times \(p(1-p)\). The general assertion follows by conditioning on the
last coordinate, then applying this fact to the two conditional means
and induction to the remaining coordinates.

This argument applies to the full decreasing events. A cheaper algorithm
can bound each probability from above by testing only some products.
**It need not give a decreasing test itself.**

[sides.py](sides.py) uses this separation just after the base step.
[hybrid.py](hybrid.py) applies it at leaves of the joint tree. On one side,
retain a divisor \(d\) of the current index, and hold the opposite mask fixed.
Let \(L=\lfloor N/d\rfloor\). Process the unused primes through \(L\).

* If the first present prime \(p\) at most \(\sqrt L\) exists, test \(dp\).
  Upon a pass recurse with divisor \(dp\) and primes \(p<q\le L/p\).
  On the remaining interval \(L/p<q\le L\) test \(dq\) individually.
  These intervals are disjoint, so the two probabilities multiply.
* If no such \(p\) occurs, use only single-prime tests for the remaining
  primes. Primes above \(L\) may still be used with a smaller divisor of
  the original base. The program strips factors until the product fits.

The recursion averages the present and absent branches with weights
\(1/p,1-1/p\). Saving all suffixes of this average lets different leaves
start at different primes. The constraint on the retained divisor is
\(dY\le N\). Thus the additional intervals above \(L\) contain no prime
already processed by the joint tree.

## A common prime that first appears after the joint tree

The option **overlap** uses the same valuation splits as the larger
tree and also considers a small prime \(\ell\) absent from both masks
at a leaf. Choose the smallest such prime among the nine. The remaining
choices can introduce \(\ell\) on at most one side of a unit jump.
The test is useful even when neither current divisor term provides it.

For each unsplit prime \(r\), temporarily generate two independent
Bernoulli indicators, each with probability \(1/(r-1)\). Condition
on never selecting both sides at any prime. The conditioning probability
is \(Z=\prod_r(1-1/(r-1)^2)\). At each prime, the resulting probabilities
are \(1/r,1/r,1-2/r\), exactly the joint CRT law. Thus the conditional
probability of passing a necessary test is at most its unconditional
probability divided by \(Z\).

Use the full decreasing events described above. Let the two original
tests have probabilities \(x,y\), and the two tests also forbidding
\(\ell\) on the respective sides have probabilities \(u,v\). A jump
requires both original tests and at least one of the stronger tests.
This is decreasing on the full product space, so replacing both
probabilities of selection \(1/(r-1)\) by \(1/r\) can only increase
the unconditional probability. Now the sides are independent, so
with \(x,y,u,v\) evaluated at \(1/r\) the new upper bound is
\[
              \frac{xy-(x-u)(y-v)}{Z}.
\]
Take the smaller of this and the original \(xy\) upper bound. If the
two masks already contain all nine primes between them, use only the
original bound.

The numerator is coordinatewise nondecreasing on
\(0\le u\le x,\ 0\le v\le y\), as seen by its four partial derivatives.
The domain is convex, so this also holds for simultaneous increases
whose endpoints lie in the domain. It is safe to use the four cheaper
upper bounds, replacing the two stronger ones by their minima with the
corresponding weaker bounds. This step does not require the cheaper
tests themselves to be decreasing.

For \(r>100000\) a lower bound for the tail of \(Z\) is \(99999/100000\),
by telescoping over every integer above 100000. Include the factors
for the remaining unsplit primes through 100000 individually. The first
program rounds \(1/Z\) upward. The second rounds \(Z\) downward and
uses the complementary probability, adding the independent probability
of both sides failing the strengthened test while passing the original.
If the resulting unconditional rejection lower bound is \(b\), a
conditional rejection lower bound is \((b+Z-1)/Z\), increasing in both
arguments. Take the maximum with the original rejection bound.

[leaf_check.py](leaf_check.py) separately enumerates every nested
pair of decreasing tests on three coordinates, using exact rational
arithmetic. It checks three different prime triples, 14196 unordered
cases each, against the exact joint law and both rounding directions.

## Arithmetic and limitations

The first calculation uses scale \(10^{24}\). Every positive sum, product or
average is rounded upward at the division step. In particular multiplication
by \(1-1/q\) replaces \(z\) by \(z-\lfloor z/q\rfloor\). The reported
integer divided by the scale is a rigorous upper bound given the finite inputs.
All given prime lists are finite. The residue \(n\equiv1\) modulo the whole
period can never be excluded by the gcd criterion on that period alone,
since the divisor of \(n\) detected there is 1.

## Verified finite inputs and resulting bounds

The base used in all three runs is \(M=1058400=2^5 3^3 5^2 7^2\).
The computation covers all 875 pairs of gcds. A cap on \(d\) means
retaining the longest prefix of the increasing list of prime factors
of the current side, repeated with multiplicity, whose product fits.

| Archive | \(N\) | \(H\) | \(Y\) | cap on \(d\) | Upper bound rounded up |
| --- | ---: | ---: | ---: | ---: | ---: |
| [density.csv](density.csv) | 50000000 | 50000 | 997 | 500 | 0.246545 |
| [density-100m.csv](density-100m.csv) | 100000000 | 100000 | 997 | 2500 | 0.235389 |
| [density-200m.csv](density-200m.csv) | 200000000 | 100000 | 997 | 2500 | 0.225735 |

The last two runs use a refinement of the joint tree. At the split for
\(p\), take the largest \(h\) with \(eo p^h\le N\). This is at least 1
because \(eo\le H\) and \(HY\le N\). The side containing \(p\) is
split further by its valuation through \(h\), with \(h\) representing
the entire tail. The weights are the same as for an odd base prime.
For the two sides together and the neutral outcome they sum to 1.
One may use a fixed period comprising the largest powers needed along
any branch. A split reads only the current prime, and the choice of its
height depends only on earlier primes, so the conditional counts are valid.

[certify_density.py](certify_density.py) separately enumerates the base
residues, computes a second prime list, and works with lower bounds for
discarded mass on the scale \(2^{84}\). It uses a forward sum over the
first prime that occurs. For lower rejection bounds \(u,v\) on two
independent disjoint prime ranges it uses
\(u+(1-u)v\), rounded down. The same formula is conservative for the
opposite sides by the separation inequality. The recurrence on the first
prime is also accumulated by rounding discarded mass down. The prefix
flags through 50 million were reconstructed directly. The next 50 million
were checked against the hash ledger of [tail_flags.py](tail_flags.py),
which extracted masks twice during the digest-checked reconstruction.
For entries above 100 million [check_wide.py](check_wide.py) constructs
the masks using gcds and checks each by separate modular tests. Both
density programs match the mask hashes in [wide.csv](wide.csv).

[aggregate.py](aggregate.py) checks each stored class weight by enumerating
residues, then sums both bounds as exact fractions. For the second run the
lower-rejection computation gives the upper bound
\[
 \frac{25098830635962573429259673039}{106627257290010293209084723200}
 <0.235389.
\]
The other implementation gives \(235388504533109055039736/10^{24}\).
Both bounds are rounded upwards. The largest difference at the same
scale in a single class was \(190892/10^{24}\).

The 200 million run also applies the one-prime test after the joint tree.
Its two rounded upper bounds are
\[
 \frac{225734226204037166544166}{10^{24}},
 \qquad
 \frac{2310664455995448432479828028313}{10236216699840988148072133427200}.
\]
Both are below \(0.225735\). The largest per-class difference after rounding
to the common scale is \(350108/10^{24}\). The [reproduction steps](reproduce.md)
include the two independent evaluations and the exact aggregation.

The claim is a mathematical reduction with finite arithmetic evidence.
It is not Lean-verified. The heuristic simulation in [estimate.py](estimate.py)
has no role in the bound.
