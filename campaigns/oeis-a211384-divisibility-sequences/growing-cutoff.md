# Many semiprimes evade the divisor tests

**Informal proof.** For all sufficiently large \(N\), there are
\[
 \gg \frac{N\log\log N}{(\log N)^3}
\]
distinct semiprimes \(N/2<n=pq\le N\), with \(p<q\) odd primes, such that

* every positive \(d\mid q-1\) with \(d\le N^{1/16}\) divides 12,
* every positive \(e\mid n-1\) with \(e\le N^{1/16}\) divides 2.

For **each** prime \(3\le p\le N^{1/1000}\) the construction gives
\(\gg N/(p\log^3 N)\) such semiprimes. For \(p=2\) the same lower bound
holds with 2 replaced by 3 in the second condition, \(q\equiv5\bmod8\)
and \(3\mid2q-1\). The constants are absolute.

## Consequences for A211384

Let \(A\) be [the sequence](problem.md). For all the constructed \(n\),
\[
  \gcd(A(u),A(e))=1
  \qquad (u\mid n,\ 1\le u<n,\ e\mid n-1,\ 1\le e\le N^{1/16}).
\]
Indeed \(u=1,p,q\). At any odd prime \(v\), \(A(v)=A(v-1)+1\equiv1\bmod3\).
For odd \(p\), \(A(e)\mid A(2)=3\). For \(p=2\) we have
\(A(e)\mid A(3)=4\), while \(A(2)=3\) and \(A(q)\) is odd because
\(A(4)=6\mid A(q-1)\). Also \(2q-1>3\) is composite. Thus the
limitation applies even in the remaining even-index case.

For odd \(p\), take **any** integer \(r>1\) coprime to 6. For every
pair of positive even exponents \(j<t\), the same indices satisfy
\[
      A(d)\mid r^j-1,\qquad A(e)\mid r^t-1
\]
for all the indicated small divisors. This follows from \(A(12)=24\)
and \(r^2\equiv1\bmod24\). At \(p=5,\ r=7\) these are the
[simultaneous tests for H3](power-transfer.md#what-fixed-divisor-tests-can-miss).
The growing cutoff is at least \(n^{1/16}\). The earlier proof with a
fixed cutoff additionally allows odd \(j\).

These statements concern necessary tests. They give neither the
equalities \(A(q)=r^j,\ A(pq)=r^t\) nor an actual composite unit jump.
The full predecessor term, or its divisors above the cutoff, could
still exclude every listed candidate.

## Choosing the residue classes

Fix a prime \(p\le N^{1/1000}\), put \(X=N/p\), \(z=N^{1/16}\), and
seek primes \(X/2<q\le X\). Choose one reduced class modulo 72.

* For odd \(p\), choose \(pq\equiv3\bmod4\) and \(pq\not\equiv1\bmod3\).
  When \(p=3\) take \(q\equiv2\bmod3\). Lift the resulting class
  modulo 4 to one modulo 8 avoiding 1 and the class modulo 3 to one
  modulo 9 avoiding 1. Both choices are possible.
* For \(p=2\) choose \(q\equiv5\bmod8,\ q\equiv2\bmod9\).
  Then \(2q-1\equiv3\bmod9\).

For each prime \(5\le\ell\le z\) forbid 1 and, when defined,
\(p^{-1}\bmod\ell\). In case of a coincidence or a missing inverse,
forbid one further nonzero residue to make exactly two distinct
nonzero classes. Consequently neither \(q-1\) nor \(pq-1\) has a
prime factor in \([5,z]\). The class modulo 72 now gives the claimed
divisor restrictions, including the correct multiplicities at 2 and 3.

## Counting the surviving primes

Use Kevin Ford's [Sieve Methods, Spring 2023](https://ford126.web.illinois.edu/sieve2023.pdf),
condition \((\Omega)\) in Section 2 and Theorems 3.3(ii) and 3.4.
The first theorem is a dimension-two lower sieve with level \(z^{7.8}\).
The second is Bombieri–Vinogradov in the prime counting formulation.

Use the primes in the chosen progression and interval as the initial set.
Let \(g(2)=g(3)=0,\ g(\ell)=2/(\ell-1)\) for \(\ell\ge5\), extending
multiplicatively to squarefree integers. Put
\[
 X_0=\frac{\operatorname{li}(X)-\operatorname{li}(X/2)}{\varphi(72)},
 \qquad V(z)=\prod_{\ell\le z}(1-g(\ell))
\]
where products indexed by \(\ell\) are over primes. Since
\(-\log(1-g(\ell))=2/\ell+O(1/\ell^2)\), Mertens' estimate gives
\(V(z)\asymp(\log z)^{-2}\) and uniformly for \(2\le y\le w\)
\[
 V(y)/V(w)\le(\log w/\log y)^2\exp(C/\log y)
\]
for an absolute \(C\). This verifies the dimension condition.

For squarefree \(d\) coprime to 6 with prime factors at most \(z\),
the count satisfying a forbidden condition at **every** prime dividing
\(d\) is \(X_0g(d)+r_d\). Indeed CRT gives \(2^{\omega(d)}\) distinct
reduced classes modulo \(72d\). Thus \(|r_d|\le2^{\omega(d)}E_d\),
where \(E_d\) is the maximum absolute discrepancy for the interval
against the logarithmic integral divided by \(\varphi(72d)\), over
reduced classes. This includes \(d=1\). Errors with \(2\mid d\) or
\(3\mid d\) are zero.

For \(d\le z^{7.8}\), \(72d\le X^{0.49}\) eventually, since
\(7.8/16=0.4875<0.49\cdot0.999\). Bombieri–Vinogradov at the two
endpoints gives \(\sum E_d\ll X/(\log X)^{14}\) on these moduli.
Counting integers in a class gives \(E_d\ll X/\varphi(d)\). Therefore
\[
 \sum 4^{\omega(d)} E_d
 \ll X\prod_{\ell\le z}(1+4/(\ell-1))\ll X(\log X)^4.
\]
Cauchy–Schwarz gives \(\sum|r_d|\ll X/(\log X)^5\).
All estimates are uniform in \(p\). Ford's lower bound now yields at least
\[
 10^{-5}X_0 V(z)-\sum|r_d|\gg X/(\log X)^3
\]
survivors. The primes \(q\) all exceed \(p\) for large \(N\).
Summing over odd primes \(p\le N^{1/1000}\) counts each product once
and supplies the factor \(\log\log N\) by Mertens' estimate.
