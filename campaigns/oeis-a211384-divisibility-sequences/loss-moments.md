# Large losses of distinct prime factors among all terms

Let \(A\) be [A211384](problem.md), and write
\[
 d(n)=\max(0,\omega(n)-\omega(A(n))).
\]
Here \(\omega\) counts distinct prime factors, with \(\omega(1)=0\).
Let \(D\) be the upper Banach density of the indices \(n\ge2\) with
coprime adjacent terms. Thus \(D\) is the limsup as \(X\to\infty\) of
the supremum of their proportions in intervals of length \(X\).
Every unit jump is included. The following are informal results.

If \(D>0\), then
\[
 \lim_{h\to\infty}\sqrt{h\log h}\,
 \left(\sup_{X\in\mathbb N,\ X\ge1}
      \frac{\#\{1\le n\le X:d(n)\ge h\}}X\right)^{1/h}=0.       \tag{1}
\]
The proportion here counts **all indices**, even if adjacent terms
have a common factor. In particular, for each fixed \(z\ge2\) all
initial averages of \(z^{d(n)}\) are bounded. This is conditional.
The [unconditional estimate](interval-sieve.md) bounds a base-two
moment on the coprime pairs only.

Also, if \(D>0\), for a constant \(C_D\) and all integers \(k\ge2\),
\[
 \sum_{\substack{\omega(n)=k\\A(n)\ {\rm a\ prime\ power}}}
           \frac1n \le \frac{C_D^k}{k!}.                       \tag{2}
\]
This treats all bases at once, with no jump requirement. It refines
the [convergence statement](harmonic.md) by giving an entire
generating function for the mixed part. Conversely, failure of either
(1) or (2) for every possible constant in (2) would force zero upper
Banach density for all jumps. We do not know which outcome occurs.

## A consequence without a density assumption

For a positive length \(X\ge3\), let \(J(I)\) count coprime adjacent
pairs ending in an arbitrary interval \(I\) of \(X\) consecutive
integers, at indices at least 2. For all real \(z\ge2\),
\[
 \frac{J(I)}X
 \left(\frac1X\sum_{n=1}^X z^{d(n)}\right)^{\log z/(16z^2)}
                         \ll 1.                               \tag{3}
\]
The constant is absolute. This compares an interval anywhere with
the first \(X\) terms. Only (3) needs the [finite interval
comparison](interval-sieve.md) beyond the elementary argument below.

## What survival implies for the prime classes

Choose once and for all a prime factor of \(A(p)>1\) at each prime
\(p\). Partition the primes by this choice, as in the
[harmonic argument](harmonic.md). First restrict to primes through
\(Y\). For each nonempty class \(S\) write
\[
 t_S=\sum_{p\in S}1/p,\quad b_S=\sum_{p\in S}1/p^2,\quad
 P_S=2\prod_{p\in S}(1-1/p)-\prod_{p\in S}(1-2/p).
\]
In a full period, \(P_S\) is the probability that at least one of
the two adjacent indices has no prime factor from \(S\). This is
necessary for coprime terms by index divisibility. The Chinese
remainder theorem gives the product \(P=\prod_S P_S\) for passing
all classes. At fixed \(Y\), incomplete periods contribute a
vanishing proportion uniformly in the start of an interval as its
length grows, so \(D\le P\).

For the finite set of classes,
\[
             \sum_S\min(t_S^2,t_S)\le 1+8\log(1/P).             \tag{4}
\]
Indeed for \(t=t_S\ge1\), \(P_S\le2e^{-t}\) gives
\(-\log P_S\ge(1-\log2)t\ge t/4\).
For \(t\le1\), let \(R=\prod_{p\in S}(1-1/p)^{-1}\) and
\(B=R-1-\sum_{p\in S}1/(p-1)\). The elementary inequality
\(P_S(2+B)\le2\) from [harmonic.md](harmonic.md) and expansion
of \(R\) give \(B\ge(t^2-b_S)/2\). Thus
\[
  -\log P_S\ge\log(1+(t^2-b_S)/4)\ge(t^2-b_S)/8 .
\]
The diagonal terms cost at most \(\sum_{j\ge2}1/(j(j-1))=1\).
This proves (4), including the class containing 2.

If \(D>0\), increasing \(Y\) now gives
\(T=\sum_S t_S^2<\infty\) over the full classes. Indeed at most
\(M=1+8\log(1/D)\) classes can have mass greater than 1, their
combined mass is at most \(M\), and \(T\le M+M^2\).

## Counting prime divisors within each class

Take \(Y=X\). If \(n\le X\) has \(c_S\) distinct prime divisors in
\(S\), every class present supplies a different prime dividing \(A(n)\).
Hence \(d(n)\le\sum_S(c_S-1)_+\). Bound \(z^{(c_S-1)_+}\) by
\[
             1+\sum_{j=2}^{c_S}\binom{c_S}j z^{j-1}.
\]
When \(c_S\ge2\) the last term alone suffices. Expand the product over
classes. Each term specifies a squarefree divisor \(m\) of \(n\),
with a nonnegative coefficient. Its frequency is at most \(1/m\).
Using distinct prime subsets of size \(j\) costs at most \(t_S^j/j!\),
since each subset occurs in \(j!\) orders in the power expansion.
Consequently
\[
  \frac1X\sum_{n\le X}z^{d(n)}
      \le\prod_S\left(1+\frac{e^{zt_S}-1-zt_S}{z}\right).       \tag{5}
\]
For \(u=zt\) the logarithm of one factor is at most \(u\). If
\(u\le(\log z)/2\), it is at most \(u^2 e^u/(2z)\le u^2/\log z\).
If \(u>(\log z)/2\), use \(u\le2u^2/\log z\).
For \(t\ge1\) use \(u\le z^2 t/\log z\) directly. Thus (4) and
(5) bound the log of the average by
\[
                \frac{2z^2}{\log z}\left(1+8\log(1/P)\right).
\]
The [interval comparison (4)](interval-sieve.md), with \(K=1\)
and the indicator of passing the classes, gives \(J(I)/X\ll P\)
at \(Y=X\). Adding either sign can only turn a pass into a failure.
This proves (3).

For (1) take the full classes instead on the right of (5), under
\(D>0\). After dividing the log by \(z^2/\log z\), each summand
tends to zero by the bound \(zt_S\) and is at most \(2t_S^2\).
Truncate the summable series and then let the truncation grow.
The log of the average is therefore \(o(z^2/\log z)\) uniformly
in \(X\). For any fixed \(a>0\) take \(z=a\sqrt{h\log h}\).
The log is \(o_a(h)\), so the proportion in (1) is at most
\(z^{-h}\exp(o_a(h))\). The limsup in (1) is at most \(1/a\)
for every \(a>0\).

Finally, a prime-power term at \(n\) forces every prime divisor
of \(n\) to lie in one class. The reciprocal weight of arbitrary
positive powers of \(p\) is \(1/(p-1)\le2/p\). Thus for \(k\ge2\)
the left side of (2) is at most
\[
         \frac{2^k}{k!}\sum_S t_S^k
                   \le \frac{(2\sqrt T)^k}{k!},
\]
using \(t_S^{k-2}\le T^{(k-2)/2}\). This argument does not cover
\(k=1\).

The proofs use self-review. In (5) the interval starts at 1 so that
there is no rounding loss for any divisor. In (4) large classes have
a linear cost, which is why (3) uses the linear bound for their
logarithms. No hypothesis about the distribution of the terms modulo
a prime is used. Neither conditional estimate excludes an isolated
counterexample to [H3](power-transfer.md).
