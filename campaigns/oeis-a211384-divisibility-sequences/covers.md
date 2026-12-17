# When can the divisor tests force zero density?

Here is an exact criterion for every fixed bound on the number of
**distinct odd primes** used in one test. In particular, when the bound
is two, the remaining question can be phrased entirely in terms of
\(A(p), A(2p)\) and \(A(pq)\) at odd primes \(p,q\). The argument is
informal. The required divergence has not been established for A211384.

## Periodic tests

For \(n\ge2\) let \(E,O\) be the even and odd members of \(n,n-1\).
A test uses coprime positive integers \(d,e\), with \(e\) odd and
\(\gcd(A(d),A(e))>1\). Reject if \(d\mid E,\ e\mid O\).
By divisibility along indices, as in the [density calculation](density.md),
rejection implies that the adjacent values have a
common prime factor and so cannot differ by 1.

Fix an integer \(h\ge1\). Use all tests with at most \(h\) distinct
odd primes dividing \(de\), with arbitrary exponents. Let \(P_h\) be
the infimum of the surviving fractions in a full period over **finite**
lists of such tests. A single finite list bounds the upper density of
jumps even in intervals beginning arbitrarily far out, since at most
one extra period is needed to cover any interval. Hence \(P_h=0\)
would give density zero uniformly in translated intervals.

For a set \(\mathcal C\) of odd squarefree integers \(m>1\), call
\(\sum_{m\in\mathcal C}1/m\) its cost. It *covers* the tests if,
for every test with **squarefree** \(de\), some \(m\in\mathcal C\)
divides \(de\). Only \(m\) with at most \(h\) prime factors are needed.

**Criterion.** The following are equivalent.

1. \(P_h>0\).
2. A cover of finite cost exists.
3. The indices surviving **all** these tests at once have positive
   lower natural density.

If any of these fails, the survivors have density zero uniformly in
translated intervals. The implication from 3 to 1 follows by taking
each finite list separately. The last section proves 2 implies 3
using a result on consecutive smooth numbers.

In particular, including prime powers of arbitrarily high exponent
makes no difference to whether this infimum vanishes. The criterion
concerns the strength of the tests. A positive infimum gives no
lower bound on actual jumps.

## One and two odd primes

With \(h=1\), the condition for \(P_1>0\) is
\[
             \sum_{\substack{p\ {\rm odd\ prime}\\3\mid A(p)}}1/p<\infty .
\]
Indeed \(A(1)=1,\ A(2)=3\) leave just \(d=2,\ e=p\) as a possibility
for squarefree products with one odd prime. In fact the sum is empty.
For every odd prime \(p\), \(A(p)=A(p-1)+1\equiv1\pmod3\).

More quantitatively, **over 47.46 percent of all indices pass every
one-odd-prime test**, allowing arbitrary powers. Count only indices
where \(E\) has exactly one factor 2. A possible violation must have
\(d=2,\ e=p^j\) for some odd prime \(p\). Let \(b_p\) be the first
power \(p^j\) with \(3\mid A(p^j)\), taking \(b_p=\infty\) and
\(1/b_p=0\) if none exists. Then \(b_p\ge p^2\), and the density of
survivors with this valuation is
\[
                  \frac12\prod_{p\ {\rm odd\ prime}}(1-1/b_p).
\]
Indeed for either orientation, requiring \(E\equiv2\bmod4\)
selects one class modulo 4. The divisibilities of \(O\) by the
finite \(b_p\) are independent across distinct primes in any finite
list. To pass to the limit, for indices through \(X\) the count with
\(b_p\mid O\) is at most \(2\lfloor X/b_p\rfloor\) since each odd
number occurs at most twice. The tail is summable.

[check_covers.py](check_covers.py) computes a literal prefix through
100000 and finds 28 such first powers. Their product of avoidance
fractions, multiplied by \(1/2\), is below \(0.474860700\).
For a prime with no hit yet, bound \(1/b_p\) by the reciprocal of
the first power above 100000 of exponent at least two. Through
\(10^6\) round each reciprocal up in units of \(10^{-16}\), then
add \(10^{-6}\) for the remaining sum of inverse squares. The
result is \(0.0005071029877653\). Subtracting half this amount
from the finite product with its \(1/2\) factor leaves more than
\(0.474607147\). This lower bound uses only the computed prefix
and the prime increment identity.

With \(h=2\), form a graph on odd primes, joining \(p<q\) when
\[
  3\mid A(pq)\quad\text{or}\quad
  \gcd(A(2p),A(q))>1\quad\text{or}\quad
  \gcd(A(2q),A(p))>1.
\]
These exhaust the squarefree tests using two odd primes. If both
are on the odd side, the even side needs 2. If they are split,
one may include 2 on the even side since \(A(p)\mid A(2p)\).
Both on the even side would leave \(e=1\).

Then \(P_2>0\) exactly when one can choose a set \(V\) of odd primes
such that
\[
 \sum_{p\in V}\frac1p+
 \sum_{\substack{p<q,\ p,q\notin V\\p,q\ {\rm joined}}}\frac1{pq}
 <\infty .                                                     \tag{1}
\]
The prime members of a cover give \(V\). Every remaining edge needs
its product in the cover, and these choices suffice. Counting all
edges without allowing \(V\) would miss the possibility that even
a divergent edge sum could be concentrated at one prime.

One concrete sufficient condition for density zero is divergence of
the edge sum restricted to pairs within the same block of any
partition of odd primes with uniformly bounded reciprocal mass per
block. Indeed deleting \(V\) of finite reciprocal mass then deletes
at most that mass times the uniform bound from the restricted sum.
For example, take successive prime blocks stopped as soon as the sum
of reciprocals reaches 1. A uniform positive lower bound on the edge
sum in infinitely many of these blocks would suffice. This remains
an open condition for the sequence.

### Finite measurements

[cover_blocks.py](cover_blocks.py) sums \(1/(pq)\) over distinct
odd primes \(L<p<q\le U\). The fourth column includes only
\(3\mid A(pq)\), and the fifth includes all graph edges. All three
sums are rounded down to six places. These are illustrative bands,
chosen separately from the mass-1 construction above.

| \(L\) | \(U\) | All pairs | Multiples of 3 at \(pq\) | All edges | Edge count |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 11 | 0.204329 | 0.077922 | 0.077922 | 2 |
| 11 | 29 | 0.027854 | 0.017513 | 0.017513 | 6 |
| 29 | 97 | 0.033573 | 0.011329 | 0.014596 | 52 |
| 97 | 431 | 0.035162 | 0.011341 | 0.017017 | 776 |
| 431 | 1723 | 0.020558 | 0.006853 | 0.008886 | 7433 |
| 1723 | 7071 | 0.014583 | 0.004852 | 0.006051 | 84574 |

Each term at \(pq\) comes from a retained block with a checked
digest. Its residue test is compared with a separately stored mask.
All other terms needed here are recomputed directly from the defining
recurrence. The script brackets each sum by rounding each contribution
down in units of \(10^{-16}\) and allowing one such unit per pair.
These data do not imply divergence or independence.

## A finite cover gives a lower bound

The argument also works for an infinite cover of finite cost \(C\).
Take any finite list of tests. Keep just the finitely many cover
members needed for its squarefree tests. In the uniform residue model
enlarge the period to include the squares of all relevant primes
and condition on which index is even. By CRT the local coordinates are
independent. First require neither index to contain a relevant prime
square. The probability is at least
\[
 c_0=\tfrac12\prod_{p\ {\rm odd\ prime}}(1-2/p^2)>0 .
\]
The factor at 2 requires the even member to have valuation one.
All tests involving a nonsquarefree product are now impossible.

Odd primes are still marked independently, where a mark means the
prime divides \(EO\). The conditional marking probability at \(p\)
is \(2(p-1)/(p^2-2)\le2/p\). For a retained \(m\) the probability
that \(m\mid EO\) is therefore at most \(2^h/m\) and at most \(2/3\).
Avoid all these events. Their complements are decreasing in independent
bits and hence positively correlated. This follows by induction on
the coordinates, using the covariance of two functions of one bit,
which is the variance of that bit times the product of the increments.
The same argument gives nonpositive covariance for an increasing and
a decreasing function. Since \(\log(1-x)\ge-3x\) for \(0\le x\le2/3\),
the surviving fraction is at least \(c_0\exp(-3\cdot2^h C)\).

## Building a cover from a positive fraction

Take any finite list of squarefree tests. Keep one test for each
distinct set \(U\) of odd primes of \(de\). These sets are nonempty
since \(A(1)=1\). Record the prescribed side of each prime in the
chosen test. Let \(w(S)=\prod_{p\in S}p^{-1}\) and \(D=2^h-1\).

Starting from zero, increase one variable \(x_U\) at a time as far
as possible, once in any order, subject to
\[
  \sum_{U\supseteq S}x_U w(U)\le w(S)
         \qquad(\varnothing\ne S\subseteq U\text{ for some }U).  \tag{2}
\]
In particular \(0\le x_U\le1\). At least one subset of each \(U\)
attains equality, and tight constraints stay tight. Thus products
of the primes of tight sets cover the list. Their cost is at most
\(D W\), where \(W=\sum_U x_U w(U)\), by summing the tight equalities.

Choose a preferred side for each odd prime so that the tests agreeing
on every prime have total weight at least \(2^{-h}W\). This is possible
by averaging independent fair choices. Keep only these tests.
For either parity of \(n\), the events of primes landing on their
preferred sides are independent bits of probabilities \(1/p\).
The factor 2, when required, is automatic. Independently retain each
kept test with probability \(x_U/(2D)\). Write \(B_U\) for the event
that it is retained and all its primes land on their preferred sides.
Its probability is \(x_U w(U)/(2D)\). Ignore zero weights.

Given \(B_U\), the sum of probabilities of other \(B_V\) meeting
\(U\) is at most \(1/2\). Indeed the conditional probability for
\(V\ne U\) is \(x_V w(V)/(2D w(U\cap V))\). Group by the exact
nonempty intersection \(S=U\cap V\), then use (2) to bound each
group by \(1/(2D)\).

Order the remaining tests. Let \(F\) say that none of the earlier
events disjoint in prime support from \(U\) occurred. This is
independent of \(B_U\). For each earlier overlapping \(V\),
\(\Pr(B_U\cap B_V\mid F)\le\Pr(B_U\cap B_V)\) by the opposite
monotonicities in the independent bits, including the retention bits.
Thus given \(F\), the probability of \(B_U\) and no earlier overlapping
event is at least \(\Pr(B_U)/2\), by subtraction. Conditioning further
on no earlier overlapping event can only raise this last lower bound,
since it divides the joint probability by a number at most 1.
All these conditionings have positive denominators by thinning.

Multiply the resulting conditional bounds on avoidance. Survival of
the original tests implies avoidance of all \(B_U\), so
\[
 P_h\le\Pr(\text{no }B_U)
       \le\exp\big(-W/(4D\,2^h)\big).
\]
If \(P_h>0\), every finite list therefore has a cover of cost at most
\(4D^2 2^h\log(1/P_h)\). Enumerate the squarefree tests, take covers
of the initial segments and pass to a diagonal subsequence along
which membership of each odd squarefree integer stabilizes. Every
test has only finitely many possible covering divisors, so it remains
covered in the limit. Every finite partial cost obeys the same bound,
which completes the proof.

The dependence on \(h\) matters. This argument does not interchange
the fixed bound on the number of primes with an unrestricted family
of tests, or establish that (1) fails for this sequence.

## From a finite-cost cover to actual consecutive integers

We prove a general fact. If \(\mathcal C\) is as above with finite
cost and at most \(h\) primes per member, **a positive lower natural
density of integers \(s\)** have \(s(s+1)\) squarefree and divisible
by no member of \(\mathcal C\). For such \(s\), the pair at \(n=s+1\)
passes all tests under consideration. In fact any test rejecting it
would have squarefree product dividing \(s(s+1)\), hence would
provide a forbidden member of the cover.

The difficulty is that \(m\mid s(s+1)\) can hold with \(m>x\) even
for \(s\le x\). One cannot sum the incomplete-period errors for all
such \(m\). We keep only pairs for which **both** integers are smooth,
so all relevant products contain few enough small primes.

Use [Teräväinen, *On binary correlations of multiplicative functions*,
Theorem 1.4 and formula (4.2)](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/BF5B3E00B641B08FE535146B82585AA6/S2050509418000105a.pdf/on-binary-correlations-of-multiplicative-functions.pdf)
(2018, accessed 2026-12-17 UTC). Put \(a=1/(3h)\) and
\[
 f_x(t)=\mathbf1_{P^+(t)\le x^a},\qquad r=\rho(1/a)>0 ,
\]
where \(P^+\) is the largest prime factor, \(P^+(1)=1\), and
\(\rho\) is the Dickman function. This real indicator is completely
multiplicative for each fixed \(x\). By (4.2) its mean on \([x,2x]\)
is \(r+o(1)\), equally distributed over the classes of each fixed
modulus. This verifies the uniformity assumption of Theorem 1.4 for
the first function, since for each fixed error tolerance only finitely
many moduli occur.

Fix an integer \(K\ge3\) for now. Impose \(s+1\equiv3\bmod4\) and
require \(s+1\) to be a quadratic nonresidue at every odd prime
through \(K\). Denote this indicator on \(s+1\) by \(R(s+1)\).
Its modulus \(M=4\prod_{3\le p\le K}p\) uses only primes in the
product, and its periodic mean \(b\) is positive. These choices give
\(s\equiv2\bmod4\) and exclude **both** residues 0 and 1 for \(s+1\)
at those odd primes. In particular no such prime divides \(s(s+1)\).
Each local indicator is half the principal character minus half
the nonprincipal real quadratic character, including at modulus 4.
Thus \(R\) is a finite real linear combination of real Dirichlet
characters. This allows the entire restriction to be placed on the
second function, leaving the first uniform.

For **every** function \(1\le w(x)\le\log(3x)\) tending to infinity
write
\[
 L_x(g)=\frac1{\log w(x)}\sum_{x/w(x)\le s\le x}\frac{g(s)}s .
\]
Apply Theorem 1.4 at shift 1 with first function \(f_x\) and second
function \(f_x\chi\) for each character in the expansion. Both are
real multiplicative functions bounded in absolute value by 1.
Summing the finitely many asymptotics gives
\[
 L_x\big(f_x(s)f_x(s+1)R(s+1)\big)=b r^2+o(1).                \tag{3}
\]
Indeed (4.2) gives mean \(br+o(1)\) for \(f_x R\) on \([x,2x]\).
We hold \(K\) and \(w\) fixed when taking this limit.

For pairs counted on the left, any forbidden divisor \(m\) present
has all primes above \(K\) and is at most \(x^{ah}=x^{1/3}\).
Every prime square present is \(p^2\) with \(K<p\le x^a\).
For any of these moduli \(d\), the relation \(d\mid s(s+1)\)
selects at most \(2^h\) residues modulo \(d\), by CRT and
\(\gcd(s,s+1)=1\). Also \(d\) is coprime to \(M\). Ignoring smoothness
at this stage gives
\[
 L_x\big(R(s+1)\mathbf1_{d\mid s(s+1)}\big)
 \le 2b\,2^h/d
\]
uniformly for large \(x\). In fact each residue modulo \(Md\) has
weight \(1/(Md)+O(w(x)/(x\log w(x)))\), by partial summation of
the counting error of at most one. Since \(Md\le M x^{2/3}\), this
is at most \(2/(Md)\) eventually, and there are at most \(bM2^h\)
residues.

Choose \(K\) large enough that
\[
 2^{h+1}\left(\sum_{m\in\mathcal C,\ m>K}1/m+
                 \sum_{j>K}1/j^2\right)<r^2/2.
\]
The same \(b\) multiplies both the main term and the error bound.
By subtraction in (3) the desired set has lower logarithmic average
at least \(br^2/2>0\) on these intervals for every admissible \(w\).

Finally, if its lower natural density were zero, take an increasing
sequence \(x_j\to\infty\) with at most \(x_j/j^2\) elements through
\(x_j\) and \(\log(3x_j)\ge j\). Take \(w(x)=j\) on
\([x_j,x_{j+1})\), and 1 before \(x_1\) on \(x\ge1\). At \(x_j\)
the logarithmic average for \(j\ge2\) is at most \(1/(j\log j)\),
a contradiction. This proves the claimed lower natural density.
