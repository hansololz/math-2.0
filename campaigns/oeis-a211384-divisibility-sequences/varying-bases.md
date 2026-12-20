# Growth at mixed indices with two large coprime divisors

Write \(A\) for [A211384](problem.md), \(u_n=\log\log n\) and
\(I_i=\{n:i\le u_n<i+1\}\). All logarithms are natural.
The [five-prime proof](sparse-scales.md) treats one base at a time.
Here a **single set of exceptional intervals works for every base**.
We need two large coprime divisors of the index.

Fix \(K>0\). Consider large integers \(n\) with
\[
 A(n)=r^t,\quad b,c\mid n,\quad (b,c)=1,\qquad
 \min(b,c)\ge n^{1/u_n^K},                                     \tag{1}
\]
where \(r\) is any prime and \(t\ge1\). Outside a set of intervals
meeting \(I_1,\ldots,I_J\) in \(O_K((\log(2J))^2)\) intervals,
every such \(n\) satisfies, for all integers \(1\le x\le n\exp(-u_n^K)\),
\[
 \log\frac{A(n)}{A(x)}
  \ge \frac{1-O_K(u_n^{-K})}{2\log 2}
                \big((\log n)^2-(\log x)^2\big).               \tag{2}
\]
There is no jump assumption. For example take \(n=pq\), \(p<q\)
primes, \(p\ge n^{1/u_n^K}\). Then \(A(q)=r^j\) by divisibility.
Since \(\log p\ge(\log n)/u_n^K\ge u_n^K\) eventually, take \(x=q\)
to get
\[
 (t-j)\log r\ge(1-O_K(u_n^{-K}))
        \frac{(\log p)(2\log q+\log p)}{2\log 2}.              \tag{3}
\]
Taking \(x=1\) gives an absolute lower bound on \(t\log r\).
This leaves isolated examples and small factors such as \(5q\) open.

## Two earlier indices supply two pairs

Consider the integer indices \(i\in[B,3B/2)\) for large \(B\).
Call \(i\) occupied when \(I_i\) contains an integer satisfying (1).
Set \(\rho=(2B)^{-K}\). Choose an integer \(L=O_K(1+\log B)\)
with \(\exp(1-L)\le\rho^2/100\). Choose the first occupied index,
then the first one at least \(L\) later, whenever these exist.
For each choice discard it and the next \(L-1\) positions.

For any remaining occupied index take a qualifying integer \(n\).
At the two earlier choices take qualifying integers \(m_1,m_2\).
All three values of \(u\) lie in \([B,2B]\). By spacing,
\[
 \log m_1\le (\rho^2/100)\log m_2,\qquad
 \log m_2\le (\rho^2/100)\log n.
\]
Write \(d<e\) for the coprime divisors at \(m_1\) and \(f<g\)
for those at \(m_2\). Within each pair the terms are increasing
powers of one prime. Thus \(A(d)\mid A(e)\) and \(A(f)\mid A(g)\).
The two primes need not be the same.

The [earlier estimate (4)](sparse-scales.md#the-estimate-at-a-single-scale)
applies to odd coprime divisors greater than one. The two
congruences still define a reduced class modulo their product,
and the finite inequality does not assume prime divisors.
Indeed the indices in (1) are odd. An even index with odd prime
factor \(p\) would give coprime divisors \(3=A(2)\) and
\(A(p)\equiv1\bmod3,\ A(p)>1\), in its term. A power of two
cannot supply the two coprime divisors.

We have \(\log f\ge\rho\log m_2\), so \(e\le f^{\delta/2}\)
eventually for the fixed \(\delta\) of
[(5) in the earlier proof](sparse-scales.md#growth-between-two-widely-separated-primes).
That estimate, obtained by iterating from \(\lceil\sqrt f\rceil\),
gives
\[
 \log A(f)\gg(\log d)(\log f)\ge\rho^2\exp(2B),
 \qquad \log n\le\exp(3B/2+1).
\]
Consequently \(A(f)>n\) for large \(B\).

## The second iteration with a shrinking interval

For \(n^\rho\le y\le n\) integral, take
\(v=\lfloor(1+\rho)y\rfloor\). The count of primes
\(y<s\le v\) with \(s\equiv1\bmod f,\ 2s\equiv1\bmod g\)
is at least
\[
               c\,\frac{\rho y}{g^3\log y}\ge y^{1-\rho}.       \tag{4}
\]
Here \(D=fg\) satisfies \(\log D\le2\log m_2\le(\rho/50)\log y\)
and \(v-y\ge\rho y/2\ge v^{0.99}\) eventually. In
[Thorner and Zaman, Theorem 1.1 and (1.2), (1.7), (1.8)](https://arxiv.org/pdf/2108.10878),
v2 pp. 1–3, checked 2026-12-19 UTC, take \(\epsilon=0.01\).
The modulus exponent is eventually below \(0.01\) and
\(0.01+1.5(0.01)<1-32/37-0.01\).
The denominator in the exponent of their relative error is
\(o(\log v)\) uniformly since \(\log(v/(v-y))=O_K(1+\log B)\)
and \(\log v\ge\rho\exp B\). The exceptional factor is
\(\gg D^{-1/2}\) as before. Divide the resulting weighted
bound by \(\log v\). The second inequality follows from
\(3\log g\le(3\rho/100)\log y\) and
\(\log\log y+\log(1/\rho)+O(1)=o(\rho\log y)\).
The [prime-step inequality](common-bound.md#unbounded-common-factors)
at \(f,g\) and \(A(f)>n\) now give
\[
                     A(2v)\ge y^{1-\rho}A(y).                  \tag{5}
\]

Start with \(y_0=\max(x,\lceil n^\rho\rceil)\), put
\(a=\log(2(1+\rho)),\ N=\log n,\ Y=\log y_0\) and take
\(k=\lfloor(N-Y)/a\rfloor\) steps
\(y_{i+1}=2\lfloor(1+\rho)y_i\rfloor\).
All endpoints are at most \(n\). The rounding errors give
\(\log y_i\ge Y+ia-O(i/n^\rho)\). Since \(k=O(N)\)
and \(N^2/n^\rho=o(1)\), (5) yields
\[
 \log\frac{A(n)}{A(x)}
  \ge (1-\rho)\left(kY+a\frac{k(k-1)}2-o(1)\right)
  \ge (1-\rho)\frac{N^2-Y^2}{2a}-O(N).
\]
The last step uses \(0\le N-Y-ka<a\).
When \(y_0>x\), replacing \(Y\) by \(\log x\) costs
\(O(\rho^2 N^2)\) and \(N^2-(\log x)^2\gg N^2\).
Always \(N^2-(\log x)^2\ge Nu_n^K\), so the additive \(O(N)\)
costs \(O(u_n^{-K})\) relatively. Since \(\rho\le u_n^{-K}\)
and \(a=\log 2+O(\rho)\), this proves (2).

Sum the at most \(2L\) discarded indices over \(B=B_0(3/2)^j\),
counting the bounded initial segment separately. This gives the
claimed exceptional set count independently of the bases.

This argument is informal and self-reviewed. The
[finite iteration](lean-audit.md#two_pair_growth) uses constant
integer factors. The varying real factors in (5), analytic bounds
and exceptional set count are outside that formalization.
