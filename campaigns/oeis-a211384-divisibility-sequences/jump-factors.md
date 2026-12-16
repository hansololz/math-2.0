# How many factors must a typical jump have?

Let \(A\) denote [A211384](problem.md), and let \(\omega(m)\) count
distinct prime factors. Write \(N_k(X)\) for the number of integers
\(2\le n<X\) with
\[
  \gcd(A(n),A(n-1))=1,\qquad \omega(A(n))\le k .
\]
Every jump to a value with at most \(k\) prime factors is included.
All logarithms below are natural. For integers \(X\ge1,\ k\ge0\) put
\(L=\log(1+\log X)\). Two bounds are
\[
\begin{aligned}
 N_k(X)(1+\log X)&\le6e(k+6)X(6+L)^k,\\
 N_k(X)(1+\log X)^{(1-t)^2}&\le6e^6(k+6)X
 &&(0<t\le1,\ k\le t^2 L).
\end{aligned}
\]

In particular, fix any \(0<c<1\). The indices \(2\le n<X\) giving a
unit jump to a value with at most \(c\log(1+\log X)\) distinct prime
factors have count \(o(X)\). Take \(k=\lfloor cL\rfloor,\ t=\sqrt c\).
The positive power of \(1+\log X\) in the denominator dominates \(k+6\).
This conclusion concerns density among **all indices**. It allows
infinitely many composite jumps. For prime-power values the earlier
[one-factor argument](sieve.md) also applies to a larger class of H3
candidates. The [qualitative factor result](factor-density.md) concerns
all terms without the coprimality restriction.

## Choosing a small set of representatives

Fix an integer \(Y\ge1\) with \(Y^{k+4}\le X\), and denote the set of
primes up to \(Y\) by \(P\). For each counted index \(n\), choose a maximal
subset \(S\subset P\) of primes dividing \(n\) with the values \(A(p)\),
\(p\in S\), pairwise coprime. Such a set exists by finiteness. Choosing a
prime factor of each value gives distinct prime factors of \(A(n)\),
so \(|S|\le k\).

Fix \(S\), and set \(d=\prod_{p\in S}p\). Then \(d\mid n\). Each
\(q\in P\setminus S\) gives a prescribed missing residue for \(n/d\).

* If \(A(q)\) is coprime to each chosen value, \(q\mid n\) would
  contradict maximality. Thus \(n/d\not\equiv0\pmod q\).
* Otherwise \(q\mid n-1\) would put a common prime factor in \(A(n-1)\)
  and \(A(n)\), by index divisibility. Hence \(n/d\not\equiv d^{-1}\pmod q\).

For \(p\in S\), average over all possible choices of one forbidden
residue for \(n/d\) modulo \(p\). Each integer survives \(p-1\) of the
\(p\) choices. Repeating this gives a surviving proportion
\(\prod_{p\in S}(p-1)/p\) on average, for an arbitrary set of integers.
This uses no independence assumption on residues of those integers.

Let \(U_S\) be the set of indices counted for this \(S\). Their quotients
are distinct and below \(\lfloor X/d\rfloor+1\). Apply the
[upper sieve](sieve.md#elementary-upper-sieve) to each choice, then
average. Since \(d\le Y^k\), we obtain
\[
 |U_S|V\le(X/d+1+Y^4)\prod_{p\in S}\frac p{p-1}
          \le 3X\prod_{p\in S}\frac1{p-1},
 \qquad V\ge\tfrac12\log(Y+1).
\]
This includes \(S=\varnothing\). For \(0<z\le1\), multiply by
\(z^k\le z^{|S|}\), sum over all possible sets, and enlarge the sum
to all subsets of \(P\). The result is
\[
 N_k(X) z^k\log(Y+1)\le6X\prod_{p\le Y}\left(1+\frac z{p-1}\right).
 \tag{1}
\]
In fact (1) holds whenever every pairwise coprime subcollection of
the small prime-divisor terms has size at most \(k\). This refinement
can apply even if \(\omega(A(n))>k\).

## An elementary bound for the product

Assume \(Y\ge2\). Chebyshev's bound \(\theta(x)\le x\log 4\) gives
\(\sum_{p\le Y}(\log p)/p\le 8\log Y\). Indeed, each interval
\(2^j<p\le2^{j+1}\) contributes at most \(4\log 2\), and at most
\(1+\lfloor\log_2 Y\rfloor\) intervals are needed.

Write \(E=\prod_{p\le Y}(1+1/p)\). This is the sum of \(1/d\) over
products of subsets of \(P\). The normalized weights \(1/(dE)\)
give mean \(\log d\) equal to
\(\sum_{p\le Y}\log p/(p+1)\le8\log Y\), since each prime appears
with total weight \(1/(p+1)\). Thus at least half the weight lies
at \(d\le Y^{16}\). All products are distinct, so the harmonic sum
gives \(E\le 2(1+16\log Y)\). The Lean proof uses the corresponding
inequality on the mean directly.

For each prime \(p\),
\[
 \frac1{p-1}\le \log(1+1/p)+2\left(\frac1{p-1}-\frac1p\right)
\]
by \(\log(1+1/p)\ge1/(p+1)\). The differences sum to at most 1,
by comparison with the telescoping sum over every integer from 2 to
\(Y\). It follows that
\[
 \sum_{p\le Y}\frac1{p-1}\le\log E+2\le 6+L.
\]
The last bound holds also at \(Y=1\), by the empty sum. Thus the product
in (1) is at most \(\exp(z(6+L))\).

## Optimizing the parameter

Take the largest admissible \(Y\). Since \(X<(Y+1)^{k+4}\) and
\(1<2\log 2\),
\[
 N_k(X)(1+\log X) z^k \le 6(k+6)X\exp(z(6+L)).
\]
Choosing \(z=1/(6+L)\) gives the first bound. For the second set
\(z=t^2\). The inequality \(\log t\ge1-1/t\) gives
\(z-z\log z\le1-(1-t)^2\). Since \(k\le zL\) and \(\log z\le0\),
\[
 z(6+L)-k\log z\le6+L(1-(1-t)^2).
\]
Exponentiating and cancelling gives the second bound.

The main results in [Proof.lean](Proof.lean) are **separated_sieve**,
**factors_moment**, **factors_count**, **factors_tail** and
**jump_factors_tail**. The two finite inequalities imply the
asymptotic corollary by the limit above. No properties of the data
from the numerical run are used.
