# Almost all terms have many distinct prime factors

Let \(A(n)\) denote [OEIS A211384](https://oeis.org/A211384), and let
\(\omega(m)\) count the distinct prime divisors of \(m\). For **every fixed**
integer \(k\ge0\),

\[
\lim_{X\to\infty}\frac1X
\#\{1\le n\le X:\ \omega(A(n))<k\}=0.
\]

In particular the indices with \(A(n)\) a prime power have natural density
zero. A unit jump to a prime power must occur at one of those indices.
This conclusion has no finite cutoff and does not exclude a single specified
exception. The full conjecture would also have to exclude jumps whose value
has arbitrarily many prime factors.

## The argument

At an odd prime index \(q\) the only proper divisor is 1, so
\(A(q)=A(q-1)+1\). If \(d\mid q-1\), then \(A(d)\mid A(q-1)\), hence
\(A(d)\) and \(A(q)\) are coprime. When \(d,q\mid n\), both terms divide
\(A(n)\). Since \(A(q)>1\), this proves
\(\omega(A(n))\ge\omega(A(d))+1\). This observation also gives a direct
obstruction to a prime-power jump whenever \(d>1\).

Take \(k>0\) and \(\varepsilon>0\). Choose \(k\) finite sets of primes in
order. In each new set require every prime to equal 1 modulo twice the
product of all primes previously chosen. For the first set the modulus is
2. Use the divergence of the sum of reciprocals of primes in this
progression to arrange

\[
\prod_{p\text{ in the new set}}(1-1/p)<\varepsilon/k.
\]

Indeed the reciprocal product is at least \(1+\sum_p 1/p\).
The density of integers divisible by none of the primes in one set is the
displayed product by the Chinese remainder theorem. By the union bound,
apart from a set of upper density at most \(\varepsilon\), \(n\) has a
prime divisor \(q_i\) from each set. For \(i<j\), \(q_i\mid q_j-1\).
The terms \(A(q_i)>1\) are pairwise coprime divisors of \(A(n)\), as
required. The case \(k=0\) is empty.

## Formal details

[Proof.lean](Proof.lean) works directly with the array definition. The
local Lean 4.36.0 proof uses the equivalent induction with
\(d=\gcd(n,M)\), where \(M\) is the earlier product. The finite bound
for the numbers missing a block of product \(D\) is
\(\varphi(D)(\lfloor X/D\rfloor+1)\). Only the density-zero conclusion is
asymptotic. No hypotheses from the numerical screens enter this proof.

The analytic input is the lower bound for the von Mangoldt series in
[Mathlib's PrimesInAP](https://github.com/leanprover-community/mathlib4/blob/v4.36.0/Mathlib/NumberTheory/LSeries/PrimesInAP.lean).
The library's divergent weighted sum alone would not justify removing
the logarithm. Suppose ordinary reciprocals of the primes in the class
had finite sum. For \(1<x\le2\), multiply its restricted von Mangoldt
series by \(x-1\). At a prime in the class the resulting summand is at most
\(1/p\), since \((x-1)\log p\le p^{x-1}\). Nonprime summands are dominated
by the summable nonprime part at \(x=1\). Each summand tends to zero,
so dominated convergence gives zero. The library lower bound after
multiplication tends to \(1/\varphi(m)>0\) for modulus \(m\), a contradiction.

| Declaration in namespace Lowell | Statement |
| --- | --- |
| reciprocal_diverges | Ordinary prime reciprocals diverge in each invertible residue class. |
| prime_block | Finite products with arbitrarily small totient ratio exist in the class 1. |
| growth_at_link | A divisor of \(q-1\) gains at least one prime factor in a term indexed by a common multiple with \(q\). |
| link_obstruction | The same condition gives the cofactor conclusion in the prime-power case. |
| finite_sieve | A single finite modulus works for each \(k\) and positive error tolerance. |
| few_prime_factors | The displayed density theorem. |
| prime_power_density_zero | Prime-power terms have density zero. |
| prime_power_jumps_density_zero | Unit jumps to a prime power have density zero. |

The resemblance to [cyclic numbers](https://arxiv.org/abs/2007.09734)
is useful for recognizing the forbidden pair of primes. No cyclic-number
counting asymptotic is used. No claim of priority is made.

## A quantitative consequence for prime powers

Here is a separate informal bound using the literature. It applies to
all prime-power terms, including prime-indexed ones. Let \(R(X)\)
count \(n\le X\) whose distinct prime divisors never satisfy \(p\mid q-1\).
The link obstruction gives
\[
 \#\{n\le X:A(n)\text{ is a prime power}\}
 \le R(X) \sim e^{-\gamma} X/\log\log\log X.
\]
The asymptotic on the right is for the containing set only.

For squarefree \(n\), the no-pair condition is exactly
\(\gcd(n,\varphi(n))=1\) by the product formula for the totient.
Write \(C(X)\) for the number of such cyclic numbers. The asymptotic
for \(C(X)\) is the theorem of Erdős described in
[Pollack, 2020, version 2](https://arxiv.org/abs/2007.09734v2).
The no-pair condition for general \(n\) just says that its radical is
cyclic. To justify that removing squarefreeness leaves the leading
term unchanged, write \(n=s m\), where \(s\) collects the full prime
powers occurring to exponent at least two. Then \(s\) is squarefull
and \(m\) is cyclic.

The reciprocal sum over squarefull \(s>H\) is \(O(H^{-1/2})\).
Write \(s=a^2 b^3\) with \(b\) squarefree. For \(b\le H^{1/3}\)
sum \(a^{-2}\) above \((H/b^3)^{1/2}\), and for larger \(b\)
use the whole convergent sum over \(a\). Thus \(s>\sqrt X\)
contributes \(O(X^{3/4})\). For \(H<s\le\sqrt X\), the bound
\(C(X/s)\ll X/(s\log\log\log X)\) holds uniformly once \(X\)
is large, giving \(O(X/(\sqrt H\log\log\log X))\).

For each **fixed** \(1<s\le H\), choose a prime \(p\mid s\).
No prime \(q\equiv1\bmod p\) can divide \(m\). Sieve with just such
primes through \(y=\sqrt{\log X}\). Their product is at most \(y^y=X^{o(1)}\),
so this also bounds the error from an incomplete last period. By
[Williams, 1974, Theorem 1](https://people.math.carleton.ca/~williams/papers/pdf/057.pdf#page=4)
the surviving fraction is \(O_p((\log y)^{-1/(p-1)})\), which is
\(o_p(1/\log\log\log X)\). Take \(X\to\infty\) for fixed \(H\) and
then \(H\to\infty\). Only \(s=1\) contributes to the leading term.
This argument requires no uniform progression estimate in \(p\).
