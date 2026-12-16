# Growth of the divisor sequence

**Claim.** For every fixed \(C>0\), \(A(n)/n^C\to\infty\), where
\(A\) denotes [A211384](https://oeis.org/A211384).

The argument only uses strict increase, \(A(1)=1,\ A(2)=3\),
divisibility of the values whenever the indices divide, and
\(A(p)=A(p-1)+1\) for odd primes \(p\). These hold by the defining
recursion. Growth does not by itself rule out a composite unit jump.

The only prime-distribution input needed for the limit argument is the
[ordinary prime number theorem](https://github.com/leanprover-community/mathlib4/blob/v4.36.0/Mathlib/NumberTheory/LSeries/WeakPNT.lean#L142).
It implies that any large positive real number can be approximated by a
prime with relative error tending to zero. Indeed for fixed \(\varepsilon>0\)
the number in \([x,(1+\varepsilon)x]\) is asymptotic to
\(\varepsilon x/\log x\).

## 1. More than linear growth

The positive multiples of \(d\) give a strictly increasing sequence of
multiples of \(A(d)\). Thus \(A(md)\ge mA(d)\), and
\(A(n)\ge\lfloor n/d\rfloor A(d)\) for \(n\ge d\). It follows that
\(A(n)/n\) tends to \(\sup_d A(d)/d\), allowing infinity.

For an odd prime \(p\), \(A(p)\equiv1\bmod3\) since \(2\mid p-1\).
Both \(A(p)\) and 3 divide \(A(2p)\), hence \(A(2p)\ge3A(p)\).
A finite positive limit of \(A(n)/n\) would be at least \(3/2\) times
itself. So \(A(n)/n\to\infty\).

This step develops the abstract growth observation recorded in the
[public attempt notes](https://lefttosolve.com/p/oeis-a211384/agent.txt).

### An explicit power law checked in Lean

The local theorem `Lowell.growth_thirteen` proves
\(A(n)^{12}\ge n^{13}\) for **every** \(n\ge19\).
Here is an independent quantitative argument for this first stage.
Call \(d\) good if \(36d(2d)^{12}\le A(d)^{12}\).
Direct evaluation gives \(A(19)=121\), so 19 is good.
Choose a prime \(9d<p\le18d\) by Bertrand's theorem, and put \(e=2p\).
Since \(\lfloor p/d\rfloor\ge9\), this floor is at least \(9p/(10d)\).
The multiples bound and \(A(2p)\ge3A(p)\) give
\[
 \frac{A(e)}e\ge\frac{27}{20}\frac{A(d)}d .
\]
Since \((27/20)^{12}\ge36\) and \(d<e\le36d\), this makes \(e\)
good as well. For any \(n\ge19\), let \(d\) be the largest good
integer in \([19,n]\). Then \(n<36d\), and
\(\lfloor n/d\rfloor\ge n/(2d)\). Consequently
\(A(n)^{12}\ge n^{12}A(d)^{12}/(2d)^{12}\ge n^{13}\).

### A prime-counting argument for cubic growth

There is a shorter route to a useful part of the claim. For \(2\le k\le n\le m\),
the local theorem `Lowell.growth_primes` gives
\[
 A(km)\ \ge\ \min\{A(k),\pi(m)-\pi(n)\}\,A(n).
\]
If \(A(km)\ge A(k)A(n)\) this is immediate. Otherwise at every prime
\(n<p\le m\) write
\[
 A(kp)=uA(p), \qquad A(k(p-1))=vA(p-1).
\]
Here \(0<u<A(k)\le A(p-1)\). If \(v\ge u+1\), then
\(vA(p-1)\ge u(A(p-1)+1)=uA(p)\), contradicting strict increase.
If \(v=u\), the difference between the left sides is \(u\), which
would have to be a multiple of \(A(k)\). Hence \(u\ge v+1\).
The increase at this step is at least \(A(p-1)\ge A(n)\). Sum over
the distinct prime steps and use positivity at the remaining steps.

For fixed \(k\), the prime number theorem gives
\(\pi(2n)/\pi(n)\to2\). Thus the prime count in \((n,2n]\) eventually
exceeds \(A(k)\). In particular \(A(2kn)\ge A(k)A(n)\) eventually
(`Lowell.growth_scale`). The exact recurrence gives
\(A(625)=5\,904\,632\,496>2\cdot1375^3\).
For \(d=\lfloor n/1250\rfloor\ge10\) we have \(n\le1375d\), whence
for all sufficiently large \(n\)
\[
 \frac{A(n)}{n^3}\ge\frac{A(1250d)}{(1375d)^3}
                  \ge 2\,\frac{A(d)}{d^3}.
\]
Iterate until the index is below a fixed cutoff. The ratio is positive
on the finite interval of possible final indices and the number of
iterations tends to infinity. This proves \(A(n)/n^3\to\infty\).
The exact local Lean statement `Lowell.growth_cubic` is that for every
natural \(C\), eventually \(C n^3\le A(n)\). This proof uses the computed
value at 625. Sections 2 through 4 do not require it.

## 2. A polynomial subsequence gives a scaling limit

Suppose the claim fails. Then for some constant \(C>0\) there are
arbitrarily large integers \(X\) with \(A(X)\le X^C\), increasing \(C\)
if necessary. Fix an integer \(B>4C\). Choose \(N\) maximizing
\(A(n)/n^B\) for \(\lceil\sqrt X\rceil\le n\le X\). By comparison
with the left endpoint,
\(N\le \lceil\sqrt X\rceil X^{C/B}\).
Thus \(N\to\infty\) and \(X/N\to\infty\), and
\[
 1\le \frac{A(\lfloor Nt\rfloor)}{A(N)}\le t^B
      \qquad (1\le t\le X/N).
\]
By a diagonal subsequence on rationals above 1 and monotonicity, there is
a nondecreasing right-continuous function \(F\) on \((1,\infty)\)
with \(1\le F(t)\le t^B\) such that these ratios converge at every
continuity point of \(F\). Indeed, take the right-limit extension of the
limiting rational values and squeeze from both sides. This also gives
convergence for varying arguments tending to a continuity point.

Fix any positive integer \(k\). For \(t>1\) such that \(t,kt\) are continuity
points choose odd primes \(p\) with \(p/N\to t\). Both
\[
  A(kp)/A(p),\qquad A(k(p-1))/A(p-1)
\]
are positive integers by index divisibility and converge to the same
positive real \(F(kt)/F(t)\). They are eventually equal to the same integer
\(R\). Subtracting the numerator identities gives
\(A(kp)-A(k(p-1))=R\), since \(A(p)-A(p-1)=1\).
Both terms on the left are divisible by \(A(k)\). Therefore
\[
 \frac{F(kt)}{F(t)}\in A(k)\,\mathbb Z_{>0}.                 \tag{1}
\]
The possible ratios form a closed discrete set. Approximating \(t\)
from the right, avoiding the countably many bad points for \(t\) and \(kt\),
proves (1) for every \(t>1\). This statement now holds for every \(k\),
with no estimate on primes uniform in \(k\).

## 3. Rigidity on an interval

Let \(f(x)=\log F(2e^x)\), \(a=\log2,\ b=\log3,\ h=a+b\). For shifts
\(a,b\), the differences \(f(x+s)-f(x)\) take values in the logarithms
of positive integers by (1). They have bounded variation on compact
intervals and finite range there, so are step functions with finitely
many breaks on each compact interval. In fact every change between two
different values costs at least the minimum spacing of that finite range.

On \([0,h)\) rotate by \(a\) modulo \(h\). This is an irrational rotation
since no positive powers of 2 and 3 coincide. It sends \(x\) to \(x+a\)
or \(x-b\). The jump size \(f(x)-f(x-)\) agrees with that at the new
point except possibly at a finite set of breaks of the differences
and the endpoints of the two pieces. Thus only finitely many points
can have a positive jump. Indeed, along any unbroken half-orbit a
positive jump would be repeated infinitely often, contradicting the
finite total increase. Every positive jump outside the breaks must
therefore lie between a backward and a forward break on its orbit.
Each ordered pair of breaks is joined by at most one positive number
of rotation steps. There are only finitely many such finite segments.

Subtracting the cumulative jumps on \((0,h]\) from \(f\) leaves a continuous
function \(g\) on \([0,h]\). Each of its differences for shifts \(a,b\)
is continuous with finite range on its interval of definition, hence constant.
Write them as \(U,V\). Subtract the line of slope \(s=(U+V)/h\).
The new function agrees at the two endpoints, and its increment under the
rotation is the same on both pieces, since \(U-sa=-V+sb\).
This increment must be zero by boundedness. A continuous function invariant
under an irrational rotation is constant by density of every orbit.
Consequently on some open interval \((\alpha,\beta)\subset(2,12)\),
\[
 F(t)=c\,t^s,\qquad c>0,\quad s\ge0.
\]

For a large real \(T\), all consecutive integers \(k\) in
\((T/\beta,T/\alpha)\) now satisfy
\[
 A(k)\mid W_T k^s,\qquad W_T=F(T)/(c T^s),
\]
where in particular \(W_T k^s\) is an integer by (1). Choose a positive
integer \(r>B\). The \(r\)-th forward differences on any \(r+1\)
consecutive such integers have size \(O(T^{B-r})\). This follows by
integrating the \(r\)-th derivative of \(W_T x^s\) over a unit
\(r\)-cube, with argument \(x\) between the first and last integer.
Thus those differences vanish for large \(T\), being integers of absolute
value below one. Unless \(s\) belongs to \(\{0,\ldots,r-1\}\), that
derivative has a strict constant sign, a contradiction.

Hence \(s\) is a nonnegative integer. Consecutive values of \(k\) have
coprime \(s\)-th powers, so \(W_T\) is itself a positive integer.
Fix a sufficiently small \(\delta>0\), say
\((1/\alpha-1/\beta)/4\). For every integer \(1\le d\le X=\lfloor\delta T\rfloor\)
the interval contains \(dj,d(j+1)\) for some positive integer \(j\).
Taking the gcd at these two multiples shows
\[
 A(d)\mid W d^s\quad (1\le d\le X),\qquad
 W=W_T\in\mathbb Z_{>0},\quad W\le X^{C_1}                 \tag{2}
\]
for a fixed \(C_1\) and all sufficiently large \(T\).

## 4. The finite obstruction

In fact (2) is impossible for arbitrarily large \(X\). This step is
[Lean-verified locally](Proof.lean) as `Lowell.no_polynomial_multiplier`.
The limiting and rigidity arguments in sections 2 and 3 are informal.

Write \(\tau(n)\) for the number of positive divisors of \(n\). For any
odd prime \(q\le X\), (2) allows a decomposition
\[
   A(q)=w q^j,\qquad w\mid W,\quad 0\le j\le s.
\]
To obtain it, assign factors of \(A(q)\) to the two factors of \(Wq^s\).
There is no requirement that \(q\nmid w\).

We use the following elementary rule. If \(x\mid Wb^s\) and \(x\equiv c\bmod b\),
then \(x\mid Wc^s\). In fact \(x\mid W\gcd(x,b^s)\), as seen at each prime,
and \(\gcd(x,b^s)\mid\gcd(x,b)^s\mid c^s\).

* If \(w>1\), use \(x=A(q-1)=wq^j-1\) and \(b=q-1\).
  By (2) and the rule, \(x\mid W(w-1)^s\). For each fixed \(w\),
  the terms \(A(q-1)\) are distinct as \(q\) varies.
* If \(w=1\), then \(j\ge2\) since \(A(q)>q\). Put
  \(R=1+q+\cdots+q^{j-1}\). It divides \(A(q-1)=q^j-1\) and is
  \(j\bmod(q-1)\). Thus \(R\mid W j^s\). For each fixed \(j\ge2\),
  \(R\) is strictly increasing in \(q\).

Consequently the number of odd primes up to \(X\) is at most
\[
 \sum_{\substack{w\mid W\\w>1}}\tau(W(w-1)^s)+
 \sum_{j=2}^s\tau(Wj^s).
\]
Both sums together are \(X^{o(1)}\) since all the arguments, including
\(W\), are bounded by fixed powers of \(X\). This contradicts the prime
number theorem. The formalization only needs the weaker Chebyshev bound
\(X\le (4\pi(X))^2\) for \(X\ge4\).

For completeness, for each fixed positive integer \(k\) the elementary
divisor bound used here is
\[
 \tau(n)^k\le (k!\,2^k)^{2^k}n.
\]
For each exact prime power \(p^e\) contributing to \(n\), if \(p\ge 2^k\)
use \((e+1)^k\le2^{ek}\le p^e\). Otherwise use
\((e+1)^k\le k!\binom{e+k}{k}\le k!2^{e+k}\le k!2^k p^e\).
Fewer than \(2^k\) primes need the extra constant. Taking \(k\) large
gives the required uniform subpower bound.

This finishes the informal growth proof. In particular for a composite
index \(n\) the modulus defining the next term exceeds every fixed
power of \(n\) eventually, since a proper divisor is at least \(\sqrt n\).
The reciprocal moduli over composite indices are summable. This estimate
gives no distribution theorem for the specific residues \(A(n-1)\)
modulo those moduli. A single residue of \(-1\) would still produce
a unit jump.

### Convergent series for the actual moduli

Let \(L_n=\operatorname{lcm}_{d\mid n,\ d<n}A(d)\), with positive divisors.
[Proof.lean](Proof.lean) also establishes the following two consequences.

* **modulus_lower** gives \(L_n^2\ge C^2n^3\) for all sufficiently large
  composite \(n\), for each natural \(C\). The divisor
  \(d=n/\operatorname{minFac}(n)\) is proper and satisfies \(d^2\ge n\).
  Use \(L_n\ge A(d)\ge Cd^3\).
* **summable_moduli** gives \(\sum_{n\ \text{composite}}1/L_n<\infty\)
  by comparison with \(\sum n^{-3/2}\).

Both are Lean-verified. A [second proof](acceleration.md) now establishes
superpolynomial growth in Lean and gives the following stronger estimates.

* **modulus_superpolynomial** gives \(L_n\ge Cn^k\) eventually on the
  composite indices, for every pair of natural numbers \(k,C\). Indeed
  \(A(d)\ge Cd^{2k}\) eventually at the same divisor \(d\).
* **summable_weighted_moduli** gives
  \(\sum_{n\ \text{composite}}n^k/L_n<\infty\) for each natural \(k\).
  Apply the preceding estimate with exponent \(k+2\) and \(C=1\).

A unit jump requires \(A(n-1)\equiv -1\pmod{L_n}\). No probability
assumption on that residue enters any of these statements.
