# How often can a fixed cofactor give a prime-power jump?

Write \(A\) for [A211384](problem.md). Fix an integer \(m>1\) and any
prime \(r\mid A(m)\). Define
\[
 P(x)=\sum_{\substack{s\le x,\ s\ {\rm prime}\\r\mid A(s)}}\frac1s,
 \qquad
 Q(x)=\sum_{\substack{q\le x,\ q\ {\rm odd\ prime}\\
       A(mq)=A(mq-1)+1\ {\rm a\ prime\ power}}}\frac1q .
\]
For \(x\) sufficiently large,
\[
 \boxed{\quad Q(x)\le \tfrac12\log\log\log x+O_m(1).\quad}       \tag{1}
\]
In fact, writing \(\mathcal Q\) for the primes counted by \(Q\),
\[
 \sum_{\substack{q\le x\\q\in\mathcal Q}}\frac{\exp(2P(q))}{q}
       \ll_m \log\log x.                                       \tag{2}
\]
If \(P(y)\ge (1/2+\epsilon)\log\log\log y\) eventually for any
\(\epsilon>0\), the sum of \(1/q\) over **all** of \(\mathcal Q\)
converges. We have no such lower bound for the actual sequence.

In particular the reciprocal sum over possible [H3](power-transfer.md)
counterexamples at \(n=5q\) through \(X\) is at most
\((1/10)\log\log\log X+O(1)\). Here the weight is \(1/n\).
The [general estimate](jump-mass.md) for jumps to powers of one fixed
prime does not require a fixed cofactor and has an extra iterated
logarithm. The proof here uses two forbidden nonzero residues at the
same prime.

There is a limit to this result. After **any** finite prefix of the
true sequence, one can continue by a strictly increasing divisibility
sequence \(B\) with unit steps at every odd prime such that
\[
 \sum_{\substack{q\le x,\ q\ {\rm odd\ prime}\\
          B(5q)=B(5q-1)+1\ {\rm a\ power\ of\ }7}}\frac1q
       \sim \tfrac12\log\log\log x .                            \tag{3}
\]
One can require the least-multiple rule everywhere outside a set
of upper Banach density zero. Thus (1) has the optimal leading
constant at five for these relaxed hypotheses. This does **not**
construct a counterexample to Lowell's conjecture. Every forced jump
at \(5q\) itself uses the true least-multiple rule. The construction
uses freedom at earlier steps, in particular at \(q-1\) and \(5q-1\).

The asymptotic proofs and constructions are informal, with self-review.
The finite sieve step [Lowell.cofactor_sieve](lean-audit.md#cofactor_sieve)
is Lean-verified locally for the true sequence. All logarithms are natural.

## Upper bound for the true recurrence

All that is needed here is strict increase from 1, index divisibility
and the jump by one at odd primes. For any \(q\in\mathcal Q\), both
\(A(m)\) and \(A(q)>1\) divide the same prime power. Thus \(r\mid A(q)\)
and \(Q\le P\). For every prime \(s\) counted by \(P\),
\[
               s\nmid q-1,\qquad s\nmid mq-1 .                 \tag{4}
\]
Otherwise \(r\) divides one of the two predecessors, although it
divides the corresponding successor.

For \(Y<q\le2Y\), put \(z=Y^{1/256}\). Sieve out zero modulo each
prime \(s\le z\) and also \(1,m^{-1}\) modulo the primes counted by
\(P(z)\) with \(s>3\) and \(s\nmid m(m-1)\). These two residues
are distinct and nonzero. If \(b_s\) denotes the number of forbidden
residues, the finite [missing-set inequality](jump-mass.md#scope-and-checks)
gives, with \(D=\lfloor Y^{1/5}\rfloor\), an upper bound
\[
  \frac{2Y+1+D^4}
       {\displaystyle\sum_{\substack{d\le D,\ d\ {\rm squarefree}\\
                        s\mid d\Rightarrow s\le z\ (s\ {\rm prime})}}
                         \prod_{s\mid d} b_s/s}.
\]
For the Lean application take integer \(Y>m\), the counting endpoint
\(2Y+1\), the formal sieve cutoff \(D\), and select exactly the primes
through \(z\) with the two additional exclusions. The theorem uses
one class also at primes between \(z\) and \(D\). Dropping all terms
in its denominator involving those primes only weakens the estimate.
In the full product \(\prod_{s\le z}(1+b_s/s)\)
the weighted mean of \(\log d\) is at most \(24\log z\) by the
[Chebyshev estimate](jump-factors.md). This is less than
\((\log Y)/10\), so the denominator retains at least half the
product. Taking logarithms and using \(\sum_s s^{-2}<\infty\),
the product is \(\gg_m \log Y\exp(2P(2Y))\). Indeed all the excluded
small or exceptional primes cost \(O_m(1)\) in the logarithm, and
\(\sum_{z<s\le2Y}1/s=O(1)\) by Mertens' estimate. We obtain
\[
 Q(2Y)-Q(Y)\ll_m \frac{\exp(-2P(2Y))}{\log Y}.                 \tag{5}
\]
This is also a bound for the count after multiplication by \(2Y\).
Summing (5) on dyadic intervals with weight \(\exp(2P(2Y))\)
proves (2). Since \(e^{2b}-e^{2a}\le2(b-a)e^{2b}\) for \(a\le b\),
summing over the jumps of \(Q\) gives \(e^{2Q(x)}\ll_m\log\log x\).
This proves (1). Under the stated lower bound on \(P\), (5) at
\(Y=2^j\) is \(O_{m,\epsilon}(1/(j(\log j)^{1+2\epsilon}))\),
which proves convergence.

## Building the primes for the matching example

Extend the given true prefix to an odd endpoint \(K\ge25\) using
the actual recurrence. Set
\[
 W(d)=K+\lceil\log\log(d+3)\rceil,\qquad
 R=\{d>K:\gcd(d,\operatorname{lcm}(1,\ldots,W(d)))\mid6\}.
\]
If \(d\in R\), then any divisor greater than \(K\) belongs to \(R\),
and every divisor at most \(K\) divides 6. The monotonicity of \(W\)
is important here. For any fixed \(w\), all sufficiently large
members of \(R\) avoid divisibility by every prime from 5 to \(w\).
These periodic conditions have density \(\prod_{5\le p\le w}(1-1/p)\)
over primes, which tends to zero. For fixed \(w\) the error in counting
on any interval is bounded by a constant depending on \(w,K\).
It follows that \(R\cup(R-1)\) has upper Banach density zero, meaning
its proportion in intervals of length \(H\) tends to zero uniformly in
the starting point as \(H\to\infty\).

We construct a set \(S\) of odd primes above \(K+2\) such that
\[
 q-1,\ 5q-1\in R,\qquad
 p\nmid(q-1)(5q-1)\quad(p,q\in S).                            \tag{6}
\]
Take \(M_i=2^{32^i}\) for large integers \(i\). Choose primes in
\((M_i,M_i^{3/2}]\) in successive stages. Let \(D_{i-1}\) denote
the reciprocal sum already chosen. All earlier selected primes are
at most \(M_i^{3/64}\). A prime in the new stage exceeds \(5p\) for
every earlier \(p\), so it cannot divide \(p-1\) or \(5p-1\).

For the current stage write \(M=M_i,\ w=W(\lceil5M^{3/2}\rceil)\).
Take primes \(q\equiv-1\bmod72\). At each prime \(s\ge5\) up to \(w\)
and at each earlier selected prime, exclude \(q\equiv1,5^{-1}\bmod s\).
At 5 use 1 and 2 instead. The modulus 72 ensures \(q-1\) has exactly
one factor of 2 and no factor of 3, and \(5q-1\) has exactly one
factor each of 2 and 3. This enforces the two \(R\) conditions.

Here are details of the uniform lower bound used for this sieve.
For each dyadic \((Y,2Y]\) in the stage apply the
[earlier dimension-two argument](growing-cutoff.md#counting-the-surviving-primes)
with \(z=(2Y)^{1/16}\). For large \(i\) all the sieving primes are
at most \(z\). The function \(g(s)\) is \(2/(s-1)\) at those primes
and zero elsewhere. Its product satisfies condition \((\Omega)\)
with the same constants as for all primes from 5 to \(z\), because
deleting factors decreases the product of reciprocals of \(1-g(s)\).
In particular the lower bound
\[
 V(z)=\prod_{s\le z}(1-g(s))
          \gg \frac{\exp(-2D_{i-1})}{(\log w)^2}
\]
follows by expanding the logarithms. Repeated restrictions cost
only once. Also \(V(z)\gg1/\log^2(2Y)\) from the full product.

Use [Ford, Sieve Methods, Theorems 3.3(ii) and 3.4](https://ford126.web.illinois.edu/sieve2023.pdf#page=32)
(rechecked 2026-12-18 UTC). For squarefree \(d\) supported on the
sieving primes the error is bounded by \(2^{\omega(d)}E_d\),
where \(E_d\) is the maximum discrepancy over reduced classes
modulo \(72d\) for this interval against the logarithmic integral
difference divided by \(\varphi(72d)\). For \(d\le z^{7.8}\) we have
\(72d\le(2Y)^{0.49}\) eventually. Bombieri–Vinogradov gives
\(\sum E_d\ll Y/(\log Y)^{14}\). Trivially \(E_d\ll Y/\varphi(d)\),
so \(\sum4^{\omega(d)}E_d\ll Y(\log Y)^4\) by the Euler product.
Cauchy–Schwarz now gives a total error \(O(Y/(\log Y)^5)\).
This is smaller than the lower sieve's main term of order
\(YV(z)/\log Y\). Thus the total reciprocal mass of candidate primes
in the stage is \(\gg \exp(-2D_{i-1})/(\log w)^2\), by summing
over the dyadic intervals. Their sum of \(1/\log Y\) is bounded below
by a positive absolute constant.

For each candidate \(q\), at most two candidates \(p\) in the same
stage divide \((q-1)(5q-1)\), since each factor is below \(M^2\).
Choose each candidate independently with probability \(1/2\), and
keep it only if chosen and none of its at most two obstructing primes
were chosen. Each survives with probability at least \(1/8\), so
some choice retains at least that fraction of the mass. This enforces
(6) in both directions, even when the obstructing prime is larger.

With \(D_i\) the new cumulative mass and \(w=O_K(i)\), we have
\[
 e^{2D_i}-e^{2D_{i-1}}\ge 2e^{2D_{i-1}}(D_i-D_{i-1})
               \gg_K 1/(\log i)^2.
\]
Summing over just the last half of the stages gives
\(D_i\ge\tfrac12\log i-\log\log i-O_K(1)\).
Between \(M_i\) and \(M_{i+1}\) one already has \(D_{i-1}\), and
\(\log\log\log x=\log i+O(1)\) throughout that range. This proves
the desired lower estimate for \(S\).

## Realizing the powers

Continue in pairs of consecutive indices \(a,b=a+1\), with \(a\)
even. At each index \(d\) write \(L_d\) for the LCM of terms at its
positive proper divisors. Every term will be a multiple of \(L_d\).
Maintain the invariant
\[
 d\in R,\quad q\nmid d\ \text{for all }q\in S
               \quad\Longrightarrow\quad 7\nmid B(d).          \tag{7}
\]
Call such \(d\) protected. For a protected index all its proper
divisor terms are coprime to 7. Those at indices up to \(K\) divide
\(A(6)=12\), and the others satisfy (7) by induction.

* If \(b=q\) or \(5q\) for \(q\in S\), then \(a\) is protected by (6).
  Choose \(j\ge2\) a sufficiently large multiple of
  \(\varphi(L_a)\) so that \(7^j-1>B(a-1)\). Put
  \(B(a)=7^j-1,\ B(b)=7^j\). Euler's theorem gives the required
  divisibility at \(a\). At \(b=q\) there is only the divisor 1.
  At \(b=5q\) the terms at 5 and \(q\) are powers of 7 below \(7^j\),
  so \(L_b\mid7^j\). In both cases the unit step is minimal.
* Otherwise take the first multiple of \(L_a\) above \(B(a-1)\)
  avoiding zero modulo 7 if \(a\) is protected and avoiding \(-1\)
  if \(b\) is a protected prime. If \(7\mid L_a\) the first
  restriction is absent and the second is automatic. In all other
  cases one of the first three multiples works. At a prime \(b\)
  use \(B(b)=B(a)+1\). At a composite \(b\) take the first multiple
  of \(L_b\) above \(B(a)\) avoiding zero modulo 7 if protected.
  At worst the second multiple works.

The two kinds of forced pairs never collide. The construction gives
strict increase, (7) and the required index divisibilities at every
step. Nonminimal choices are confined to \(R\cup(R-1)\).
Equations (1) and (6) and the lower estimate for \(S\) now prove (3).
For these \(5q\) the two proper prime terms and the final term form
a divisibility chain, and the predecessor is coprime to all of them.
The exclusions at 15 and 33 hold as well.

The upper bound is a consequence for the genuine sequence. The lower
example shows why even a density-one version of the least-multiple
rule, combined with the other structural properties, cannot lower its
leading constant. A separate [construction with varying bases](mixed-example.md)
tests the general reciprocal-sum estimate.
