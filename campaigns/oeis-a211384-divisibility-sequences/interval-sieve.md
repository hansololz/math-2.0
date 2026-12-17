# Estimates for jumps in finite intervals

Write \(\omega(m)\) for the number of distinct prime divisors of \(m\).
All the bounds below use only \(A(p)>1\) at primes and
\(d\mid n\Rightarrow A(d)\mid A(n)\) for positive indices. They
apply to [A211384](problem.md) without any finite screen.

## Results

Let \(I\) be any interval of \(X\ge3\) consecutive integers. Count only
\(n\in I,\ n\ge2\) with \(\gcd(A(n),A(n-1))=1\). Denote this count by
\(J(I)\) and the part with \(\omega(A(n))\le k\) by \(J_k(I)\).
Every unit jump satisfies the coprimality condition. Put
\(L=\sum_{p\le X}1/(p-1)\) over primes. In particular
\(L\le6+\log(1+\log X)\) by [the elementary estimate](jump-factors.md).
Uniformly for all integers \(k\ge0\),
\[
 J_k(I)\ll \frac{X}{\log X}\sum_{i=0}^{k}\frac{L^i}{i!}.          \tag{1}
\]
In particular **the interval can start arbitrarily far from the origin**.
A bound for a fixed initial segment alone would not give this.

For an interval beginning at 1 we also obtain a bound on losses of
prime factors on **both** sides. Write
\(d(m)=\max\{0,\omega(m)-\omega(A(m))\}\). Then
\[
 \sum_{\substack{2\le n\le X\\\gcd(A(n),A(n-1))=1}}
       2^{d(n)+d(n-1)}\ll X.                                    \tag{2}
\]
Thus the proportion with combined loss at least \(h\) is \(O(2^{-h})\).
The [earlier estimate](deficit.md) had a much slower exponential rate
for the loss on one side.

Finally let \(\Omega(n)\) count prime factors with multiplicity. For
each fixed \(k\ge1\),
\[
 \frac{J(I)}{X}
 \sum_{\substack{1\le m\le X\\ \Omega(m)>k,\ \omega(A(m))\le k}}
       \frac1m\ \ll_k\ (1+L)^{k-1}.                              \tag{3}
\]
At \(k=1\) the sum includes **all composite indices with prime-power
values**, whether or not a unit jump occurs. Compare the
[finite harmonic inequality](harmonic.md), which has an explicit
multiplier and an additive period cost. Here the interval can be as
short as the cutoff used in the reciprocal sum.

## A comparison with independent residue classes

At each prime \(p\le X\) mark the index \(n\) with \(+\) if \(p\mid n\),
with \(-\) if \(p\mid n-1\), and leave it blank otherwise. In the model
the choices are independent at different primes, with probabilities
\(1/p,1/p,1-2/p\) respectively. The model is the exact uniform law
modulo the product of the primes.

Let \(F\ge0\) be any function of these marks. Assume adding one sign at
a blank place multiplies \(F\) by at most \(K\ge1\), in the sense that
the new value is at most \(K\) times the old one. We claim
\[
 \sum_{\substack{n\in I\\n\ge2}} F(n)\ll_K X\,\mathbb E F           \tag{4}
\]
for \(K=1\) on every such interval, and for any fixed \(K\) on
\(I=[1,X]\). We give details because a comparison with an additive
error can be too weak for a rare event. Related general estimates
include [Nair and Tenenbaum's bound as stated by Henriot, Theorem 1](https://arxiv.org/pdf/1102.1643).
Their no-fixed-prime-divisor hypothesis would need attention for
\(n(n-1)\). We use the elementary argument below, including the prime 2.

It suffices to handle large \(X\). On bounded ranges each possible
configuration has positive probability bounded below, since 2 is
always marked. Set \(Y=X^{1/256}\). First keep only the primes through
\(Y\), setting the rest blank, and write \(F_Y\) for this restriction.
For \(K=1\) this majorizes the original weight. Otherwise at most 512
primes larger than \(Y\) divide \(n(n-1)<X^2\), so a constant factor
suffices. In the model the probability that all primes above \(Y\)
are blank is bounded below by an absolute positive constant. Indeed
\(\sum_{Y<p\le X}1/p\le8\log X/\log Y\), using
\(\sum_{p\le z}(\log p)/p\le8\log z\) from the
[Chebyshev estimate](jump-factors.md). Hence
\(\mathbb E F_Y\ll\mathbb E F\).

### Counting a specified initial pattern

Reveal the primes through \(y\le Y\) for some \(y\ge2\). Suppose
the marked ones have product \(d\le X^{1/4}\). The number of integers
in \(I\) with this pattern is
\[
 \ll X\,d^{-1}\!\!\prod_{\substack{p\le y\\p\nmid d}}(1-2/p),     \tag{5}
\]
a constant times \(X\) times its model probability. If 2 is blank
the assertion is immediate. Otherwise the signs prescribe a single
class modulo \(d\). Its progression parameter runs over at most
\(N=X/d+1\) integers and has two forbidden residues at each remaining
prime.

For completeness take \(U=\lfloor X^{1/8}\rfloor\) and consider the
squarefree products \(e\le U\) of remaining primes. The
[two-class sieve](all-factors.md) gives
\(T V^2\le N V+U^4\), where \(T\) is the count and
\(V=\sum_e 2^{\omega(e)}/e\). Indeed use the centered local function
\(1-(p/2)\mathbf1_{\rm forbidden}\), multiply over primes of \(e\)
and weight by \(2^{\omega(e)}/e\). The weighted functions have absolute
value at most 1. Off-diagonal products have complete-period sum zero
and the diagonal means are at most \(2^{\omega(e)}/e\).
At most \(U^2\) incomplete periods of length at most \(U^2\)
account for the error, also on a translated interval.

In the full product \(\prod(1+2/p)\) over remaining primes, the
weighted mean of \(\log e\) is at most \(16\log Y=(\log X)/16\).
At least half the total weight is at \(e\le U\), since \(e>U\)
implies \(\log e>(\log X)/8\). Moreover \(\prod(1-4/p^2)\)
over all odd primes is positive by convergence of \(\sum p^{-2}\).
So \(V\gg\prod(1-2/p)^{-1}\). Since \(U^4\le X/d\) and \(V\ge1\),
this proves (5).

### Stopping before the product gets too large

Read the primes through \(Y\) in order. Stop just when the marked
product reaches \(X^{1/8}\), or at the end if it never does. At a stop
the product is at most \(X^{1/8}Y<X^{1/4}\). Patterns that never
reach the threshold are handled by (5) with \(y=Y\), giving altogether
\(O(X\,\mathbb E F_Y)\).

For a threshold crossing at prime \(q\), set \(u=\log X/\log q\).
Use \(F_q\) with the later primes blank. In the integer sum the
remaining signs cost at most \(K^{2u}\) by the product bound on
\(n(n-1)\), or 1 for arbitrary intervals when \(K=1\). The probability
in the model that all primes in \((q,Y]\) are blank is at least
\(\exp(-48u)\), since \(-\log(1-2/p)\le6/p\) for odd primes and
\(\sum_{q<p\le Y}1/p\le8u\). Therefore, by (5), the contribution from
all stopping patterns at this \(q\) is at most
\[
 C X \exp((48+2\log K)u)\,
        \mathbb E[F_Y\,\mathbf1_{\rm stop\ at\ q}].
\]
Here the event inside the expectation specifies only the prefix. The
comparison uses the subevent with the later primes blank and positivity.

For integer \(j\le u<j+1\), group the disjoint stopping events.
They imply the marked product \(D_z\) through \(z=X^{1/j}\) is at
least \(X^{1/8}\). Here \(j\ge256\), hence \(2\le z\le Y\) whenever
the group is nonempty. For any fixed \(t>0\),
\[
 \mathbb E[F_Y D_z^{t/\log z}]\ll_{K,t}\mathbb E F_Y.
\]
Indeed condition on all other coordinates. For \(p\ge3\) the
contribution from signs to the conditional expectation of \(F_Y\)
is at most \(2K/(p-2)\le6K/p\) times the full conditional mean.
Thus inserting \(p^{t/\log z}\) on the marked event costs a factor
at most \(1+(6K/p)(p^{t/\log z}-1)\). These bounds multiply by
integrating one coordinate at a time, since the other inserted
factors do not depend on this coordinate. The product is bounded
using \(p^{t/\log z}-1\le(e^t-1)\log p/\log z\) and the Chebyshev
estimate. The prime 2 costs at most \(e^t\).

Consequently the weighted expectation on the group is
\(O_{K,t}(e^{-tj/8}\mathbb E F_Y)\). Choose
\(t>8(49+2\log K)\) and sum a geometric series. This proves (4).
The constants from this proof are large. It is an asymptotic estimate.

## Applying the comparison

Give each prime \(p\le X\) a color, any prime divisor of \(A(p)\).
In each color class \(S\) require that at most one of the signs
occurs. Call this event \(E\) over all classes. It is necessary
for coprimality. Write
\[
 A_S=\prod_{p\in S}(1-1/p),\quad B_S=\prod_{p\in S}(1-2/p),
 \quad W_S=\sum_{p\in S}1/(p-1).
\]

For (1), require \(E\) and at most \(k\) colors carrying \(+\).
This is decreasing under addition of signs, and every counted index
passes. Its probability is the sum through degree \(k\) of the
coefficients of
\[
 \prod_S\big(A_S+(A_S-B_S)z\big).
\]
Indeed no plus has probability \(A_S\), and plus without minus has
probability \(A_S-B_S\). We have
\(1-B_S/A_S\le W_S\) by the product inequality. Also
\(\prod A_S\le1/\log X\) by including the harmonic sum through \(X\)
in the reciprocal Euler product. The coefficient bound
\([z^i]\prod_S(1+W_S z)\le L^i/i!\) and (4) prove (1).

For (2), let \(b_S\) count the marked primes in \(S\). Use
\(F=\mathbf1_E\prod_S2^{\max(0,b_S-1)}\). This satisfies (4) with
\(K=2\). On a coprime pair with \(2\le n\le X\), each nonempty class
contributes all its primes to one index, where its color supplies
one prime divisor of the corresponding term. All prime factors of
both indices are present. The exponent therefore dominates
\(d(n)+d(n-1)\). The model mean is **exactly one**. Conditional on
which primes of a class are marked, the \(b_S>0\) independent signs
all agree with probability \(2^{1-b_S}\). This cancels the weight,
also giving 1 for an empty class. Apply (4).

For (3) use (4) with \(\mathbf1_E\), giving
\(J(I)/X\ll\prod_S P_S\) where \(P_S=2A_S-B_S\). Define
\(R_S=1/A_S\) and \(C_S=R_S-1-W_S\). The calculation in
[harmonic.md](harmonic.md) gives \(P_S C_S\le2(1-P_S)\) and
\(P_S R_S\le2\). A counted \(m\) uses at most \(k\) colors,
and either some prime divides it twice or some color contains at
least two of its distinct prime divisors. The reciprocal mass in
one color from powers of a single prime with exponent at least two
is \(U_S=\sum_{p\in S}1/(p(p-1))\), with \(\sum U_S\le1\).
For a distinguished repeated color use \(C_S+U_S\), and for each
other used color the entire mass \(R_S-1\).

To bound the contributions without losing a factor of \(L\), split
the colors into two groups. A color is large if \(R_S\ge4\) and
small otherwise. For large colors \(P_S\le1/2\). If there are \(h\)
large colors and at least one is used, the total weighted contribution
from selecting \(1\le i\le k\) large colors is bounded by
\(\binom hi 2^i 2^{-(h-i)}\), uniformly bounded for fixed \(k\).
Here we allow arbitrary nontrivial factors of each used color and use
\(P_S\) alone for unused colors. Small colors satisfy
\(R_S-1\le4W_S\) by \(1-A_S\le\sum_{p\in S}1/p\).
The at most \(k-i\) remaining choices thus cost \(O_k((1+L)^{k-1})\).

If only small colors are used, the repetition gives a distinguished
color \(S\). Summing \((C_S+U_S)\prod_R P_R\) over \(S\) costs at
most 3. Indeed \(\sum_S(1-P_S)\prod_{R\ne S}P_R\le1\) is the
probability of exactly one failed class. The other at most \(k-1\)
small colors again cost \(O_k((1+L)^{k-1})\), using unweighted
reciprocal masses for those choices. This proves (3).
