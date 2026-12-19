# A limitation of fixed-base estimates without minimality

Use \(H(X)=\log(2+\log\log X),\ h_0=H,\ h_{j+1}=\log\log\log h_j\)
as in the [upper bound](recursive-mass.md). After **any** finite
prefix of A211384, for **any** fixed prime \(r\ge5\), there is
a strictly increasing divisibility sequence \(B\) with a unit step
at every odd prime, such that for every fixed \(d\ge0\) along one sequence
of endpoints \(X\to\infty\),
\[
 \sum_{\substack{n\le X,\ \omega(n)\ge2\\
           B(n)=B(n-1)+1=r^t,\ t\ge1}}\frac1n
                    \gg_d h_0 h_1\cdots h_d .                  \tag{1}
\]
Here \(\omega\) counts distinct prime factors. All the designated
jumps are minimal multiples at those steps. Larger multiples are
needed only at composite indices in a set of upper Banach density
zero. This is an informal construction in a relaxed problem. It gives no example of a new
jump for the genuine sequence.

## What to maintain

Extend the prescribed prefix by the actual recurrence to an odd
endpoint \(K\ge5\). Put \(Q_0=72\prod_{5\le p\le K}p\) over primes. We construct a
set \(S\) of odd primes above \(K+2\), and marked integers \(n\)
supported on \(S\) such that
\[
         s\nmid n-1\quad(s\in S),\qquad
         \text{every prime in }S\text{ is marked}.             \tag{2}
\]
At an endpoint \(T\) keep a **finite** set of such primes and
marks through \(T\). Keep some of the marks active with weight
\(A_0=\sum 1/n>0\) over just those marks. Start with a single
sufficiently large prime \(T\equiv-1\bmod Q_0\), marked and active.
Such primes exist by the prime distribution theorem used below
for this fixed reduced class. Call all primes from prior batches,
including this first prime, old.

Number the batches by \(l=1,2,\ldots\). Let \(Q\) be the LCM of
\(Q_0\), the product of all old primes of \(S\), and the product of
all primes through \(K+l-1\). The new primes will be \(-1\bmod Q\).
They obey (2) at every old prime, since all are odd. Future batches
use primes larger than every current mark. If \(K+l\) is a prime
outside \(Q\), let \(F=\{K+l\}\), otherwise \(F=\varnothing\).
We impose up to two extra nonzero residue exclusions at this one
prime to ensure every new mark \(n\) has \(n-1\) coprime to it.
Here \(K+l<T\) by the growth of successive endpoints.

Inductively every mark is \(-1\bmod Q_0\), and each active mark
\(u\) at the start of the batch has \(u-1\) coprime to all odd
primes in \(Q\). Only new mixed targets will be active at the next
endpoint. Older marks keep their designated jumps.

Let \(N=\lceil\exp(T^2)\rceil\), \(M_i=2^{4096^i}\), and
\(X=M_N^2\). Use the stages \(\lceil N/2\rceil\le i\le N\) in order,
taking new primes \(q\) in \((M_i,M_i^{3/2}]\). Thus
\[
              H(X)=\log N+O(1)\sim T^2,\qquad
              Q\le\exp(T\log T).
\]
In stage \(i\), abbreviate \(M=M_i\). Write \(E\) for the primes
selected in this batch at **earlier** stages, excluding the old primes,
and \(D=\sum_{p\in E}1/p\). Each \(p\in E\) is at most \(M^{3/8192}\).

## Prime counts in one stage

Use the primes \(q\equiv-1\bmod Q\) in this stage with
\(q\not\equiv1\bmod p\) for all \(p\in E\cup F\) as candidates.
Their total reciprocal weight is
\[
                     \asymp e^{-D}/\varphi(Q).                 \tag{3}
\]
If for each \(p\in E\cup F\) we also exclude at most one further
nonzero residue, the remaining weight is at least
\[
                         c e^{-2D}/\varphi(Q)                  \tag{4}
\]
with an absolute \(c>0\), uniformly in the extra residues.

Here are the level and uniformity details for (3) and (4).
For each dyadic \((Y,2Y]\) in the stage apply
[Ford, Sieve Methods, Theorems 3.3(ii) and 3.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=32)
(dimension-two lower sieve and Bombieri–Vinogradov, checked
2026-12-19 UTC). Put \(z=(2Y)^{1/16}\).
There are \(b_p=1\) or 2 forbidden reduced classes at each
\(p\in E\cup F\), all below \(z\) and coprime to \(Q\).
The single possible factor from \(F\) changes all product estimates
by at most an absolute constant.
Take \(g(p)=b_p/(p-1)\) there and zero elsewhere. Condition
\((\Omega)\) holds with absolute constants by comparison with
\(2/(p-1)\) on all primes above 3, as in the
[dimension-two calculation](growing-cutoff.md#counting-the-surviving-primes).
The product \(\prod(1-g(p))\) is comparable to
\(\exp(-\sum_{p\in E} b_p/p)\), and is \(\gg1/(\log Y)^2\).

For squarefree \(d\) supported on \(E\cup F\), the residue conditions
select at most \(2^{\omega(d)}\) reduced classes modulo \(Qd\).
Use main term
\((\operatorname{li}(2Y)-\operatorname{li}(Y))g(d)/\varphi(Q)\),
where \(g\) is extended multiplicatively. For \(d\le z^{7.8}\),
\(Qd\le(2Y)^{0.49}\) since \(Q\le \log Y\) uniformly in the batch.
The moduli are distinct. For \(E_d\) the maximal discrepancy
of a reduced class modulo \(Qd\) on this interval, the cited
prime distribution theorem gives \(\sum E_d\ll Y/(\log Y)^{18}\).
Also \(E_d\ll Y/\varphi(d)\), so the Euler product bounds
\(\sum4^{\omega(d)} E_d\ll Y(\log Y)^4\).
Cauchy–Schwarz bounds the total error by \(O(Y/(\log Y)^7)\).
The lower main term is \(\gg Y/(\log Y)^4\) even allowing for
\(\varphi(Q)\). This yields the lower bounds for (3) and (4)
after division by \(2Y\) and summation. The sum of \(1/\log Y\)
over the dyadic intervals is bounded above and below by positive
constants.

For the upper bound in (3) sieve the progression parameter of
\(q\equiv-1\bmod Q\). Exclude zero for primes up to \(Y^{1/256}\)
outside \(Q\), also excluding 1 for all \(p\in E\), which lie below
this cutoff. The [progression sieve](lean-audit.md#progression_missing_sets)
with cutoff
\(\lfloor Y^{1/5}\rfloor\) has numerator \(O(Y/Q+Y^{4/5})\)
and denominator \(\gg(\log Y)(\varphi(Q)/Q)e^D\). Indeed the
mean logarithm of a divisor in the full squarefree product is
at most \(16(\log Y)/256\), so a constant fraction survives.
This proves (3) by the same summation.

## Making many marks

Until \(D\ge1\), retain a subset of the candidates with no
\(q'\mid q-1\) between them and with at least a quarter of the
candidate weight. Choose candidates independently with probability
\(1/2\), retaining a chosen \(q\) if no candidate dividing \(q-1\)
was chosen. There is at most one such divisor since \(q-1<M^2\).
The expected weight proves existence. Mark these retained primes.
By (3) this initial phase takes \(O(\varphi(Q))=o(N)\) stages,
ending with \(D=O(1)\).

Now \(D\ge1\). Use integers \(m\) supported on \(E\) with an **odd**
number of prime factors counted with multiplicity, and \(m\le M^{1/4}\).
Their reciprocal mass is \(\gg e^D\). To see this, write
\(R=\prod_{p\in E}(1-1/p)^{-1}\). Before the size restriction
the odd part has mass
\[
 \tfrac12 R\left(1-\prod_{p\in E}\frac{1-1/p}{1+1/p}\right)
               \ge \tfrac12 R(1-e^{-2D}).
\]
With probabilities \(1/(mR)\) on all supported integers the
mean of \(\log m\) is \(\sum_{p\in E}\log p/(p-1)\le
16(3/8192)\log M\) by the [prime sum bound](jump-mass.md).
Thus the discarded mass divided by \(R\) is at most \(192/8192\).

For each active old mark \(u\) and each such \(m\), target
\[
                         n=u m q .
\]
It has at least two distinct prime factors and is below \(M^2\)
because \(u\le T<M^{1/4}\). Since the number of new prime factors
is even, \(n\equiv u\bmod Q\), which handles the old primes in
(2). This congruence also preserves the conditions at \(Q_0\)
and at all other odd primes dividing \(Q\). For \(p\in E\cup F\) exclude \((um)^{-1}\bmod p\) for \(q\)
when that inverse exists. Otherwise \(p\mid n\) already.
By (4) the weight of these targets before the current stage's
internal restrictions is at least
\[
                 c' A_0\, e^{-D}/\varphi(Q).
\]
There are no duplicate products. The largest prime \(q\) identifies
the stage and the factor supported on the old primes recovers \(u\).

Again choose candidates independently with probability \(1/2\).
Retain \(q\) if chosen and no candidate dividing \(q-1\) is chosen.
Mark every retained prime. Also mark a target if its \(q\) is
retained and no candidate dividing \(n-1\) is chosen. There is at
most one candidate dividing each of \(q-1\) and \(n-1\), and
neither can be \(q\). Thus a target survives with probability at
least \(1/8\). Choose a realization retaining at least this fraction
of the target weight. This enforces (2) within the stage. All later
primes exceed \(M^2\), so (2) persists. The new marks used as
targets in this batch always use the same active set from its start.

After the initial phase write \(D_j\) for \(D\) before the \(j\)-th
remaining stage, starting with \(j=0\). By (3) its increase is
\(O(e^{-D_j}/\varphi(Q))\), even if all candidates are retained.
It follows that \(e^{D_j}\ll1+j/\varphi(Q)\).
There are at least \(N/3\) stages left. Their mixed marks alone
have reciprocal weight
\[
 \gg A_0\sum_{0\le j<N/3}\frac1{\varphi(Q)+j}
       \gg A_0\log N\asymp A_0 H(X).
\]
Here \(\log\varphi(Q)\le T\log T=o(\log N)\).
Pass to the next batch with \(T=X\), keeping all the marks and
taking exactly the mixed targets just retained in this batch as
active. They satisfy the claimed induction conditions by (2)
and the exclusions at \(F\).
Since \(H(T)\sim\log\log\log H(X)\) for consecutive endpoints,
iteration proves the lower bounds in (1) for the marked integers,
since the active weight eventually exceeds one. Indeed each
successive active weight is at least an absolute positive constant
times the previous one times \(H(X)\), and \(H(X)\) tends to infinity.

## Realizing all the marks in one sequence

Take the union of the finite sets from all batches. Call an index
protected when it divides \(n-1\) for some marked \(n\). By (2)
it has no prime factor in \(S\). Since \(n\equiv-1\bmod Q_0\),
the only possible protected indices through \(K\) are 1 and 2.
Their terms 1 and 3 are coprime to \(r\). Maintain \(r\nmid B(a)\)
at protected indices and take \(B(a)\) to be a positive power of
\(r\) at every \(a>1\) supported entirely on \(S\). The two
requirements are disjoint and consistent with the prefix and
\(B(1)=1\). Process pairs \(a,b=a+1\), \(a\) even, above \(K\).
Let \(L_j\) denote the LCM of terms at proper divisors of \(j\).

* If \(b\) is marked, \(a\) is protected by definition, so \(r\nmid L_a\).
  Choose a sufficiently large positive multiple \(t\) of
  \(\varphi(L_a)\) and set \(B(a)=r^t-1,\ B(b)=r^t\).
  Euler's theorem handles \(a\). Every proper divisor of \(b\)
  has term 1 or an earlier power of \(r\), so the step at \(b\)
  is valid and minimal.
* Otherwise choose the first multiple of \(L_a\) above the preceding term
  avoiding zero modulo \(r\) if \(a\) is protected and avoiding
  \(-1\) if \(b\) is a protected prime. For \(r\mid L_a\) the
  first condition is absent and the second automatic. Otherwise
  \(r>2\) makes the choice possible. No even index above \(K\)
  is supported on \(S\).
* For such unmarked \(b\), use a unit step if it is prime.
  No such prime belongs to \(S\). If it is protected, the choice
  at the preceding index ensures the required coprimality.
  If \(b\) is supported on \(S\), it is composite and we can take
  any sufficiently large power of \(r\). At other composites take the
  least multiple of \(L_b\) above \(B(a)\) subject to avoiding zero modulo \(r\)
  when protected, possible since all proper divisors are then
  protected.

This verifies strict increase, divisibility along indices and the
claim about prime steps. Let \(R_0\) be the protected indices and
\(R_1\) the indices supported on \(S\). Nonminimal choices above
the prefix occur only in \(R_0\cup(R_0-1)\cup R_1\). For each odd
prime \(p\), only finitely many marked predecessors are divisible
by \(p\), since once it enters the running modulus all new marks
avoid 1 there. Thus \(R_0\) has only finitely many multiples of
each odd prime. Sieving out any fixed finite set of odd primes
bounds its upper Banach density by the product of \(1-1/p\)
over that set, by counting full periods and then letting interval
length tend to infinity. These products tend to zero. For \(R_1\)
sieve by primes outside \(S\), whose reciprocal sum diverges by
(3) of [the upper estimate](recursive-mass.md) and the reciprocal
sum over all primes. A translate and a finite union preserve upper
Banach density zero. This proves the claimed sparsity.
