# How prime-power values constrain all jumps

Let \(A\) denote [A211384](problem.md). Call an index *mixed* if it
has at least two different prime factors. Define
\[
 H=\sum_{\substack{n\ {\rm mixed}\\A(n)\ {\rm a\ prime\ power}}}\frac1n,
 \qquad D=\limsup_{X\to\infty}\frac1X
 \#\{2\le n\le X:\gcd(A(n),A(n-1))=1\}.
\]
Then
\[
                         D\le\frac{2}{2+H},                    \tag{1}
\]
where the right side is 0 for a divergent sum. In particular, either
all unit jumps together have density zero or the reciprocal sum over
**every mixed index with prime-power value** converges. The latter set
includes all possible counterexamples to [H3](power-transfer.md).
Even convergence would allow infinitely many counterexamples. No
divergence assumption is known for this sequence.

In the divergence criterion one can replace “mixed” by “composite.”
The extra indices have total reciprocal mass at most
\(\sum_{p\ {\rm prime}}\sum_{j\ge2}p^{-j}
\le\sum_{m\ge2}1/(m(m-1))=1\).
This last comparison and the limsup formulation of (1) are informal.

## Finite form

For every finite set \(V\) of mixed indices with \(A(n)\) a prime power,
there is a positive integer \(M\), independent of \(X\), such that for
every set \(T\subseteq\{0,\ldots,X-1\}\) of indices with coprime
adjacent values,
\[
             |T|\left(2+\sum_{n\in V}\frac1n\right)\le2(X+M).   \tag{2}
\]
Use \(X+1\) for the endpoint in (2), divide by \(X\) and let \(X\)
grow for fixed \(V\). Taking the supremum over finite partial sums
gives (1). Every unit jump is a coprime pair. See
[Proof.lean](Proof.lean) for **harmonic_transfer** and the resulting
limit **jumps_zero_of_divergent_mixed**.

## Two counts on the same primes

Set \(Y=\max(V\cup\{0\})\). Give each prime \(p\le Y\) the color
of the least prime factor of \(A(p)\). If \(n\in V\) has value \(r^j\)
with \(r\) prime, every \(p\mid n\) has color \(r\), since
\(1<A(p)\mid A(n)\). Use just the colors that occur this way. For
each such color let \(S\) be its set of primes. These sets are disjoint.

First, the sum of reciprocals of mixed positive integers supported
on \(S\) is
\[
 B_S=R_S-1-W_S,\quad
 R_S=\prod_{p\in S}\frac{p}{p-1},\quad
 W_S=\sum_{p\in S}\frac1{p-1}.
\]
Expand the geometric series and remove 1 and the positive powers of
individual primes. Thus \(\sum_{n\in V}1/n\le\sum_S B_S\).
The finite proof uses truncated sums instead. When adding \(p\)
to \(S\), a new mixed integer is \(p^j m\) with \(j\ge1\), \(m>1\)
supported on \(S\). Its class contributes at most \((R_S-1)/(p-1)\),
the exact increase in the upper bound.

Second, if one prime of \(S\) divides \(n\) and one divides \(n-1\),
their common color divides both adjacent terms. Thus to be in \(T\)
at least one side must avoid **all** the primes of \(S\).
The proportion passing this test in a full period is
\[
 P_S=2\prod_{p\in S}(1-1/p)-\prod_{p\in S}(1-2/p)
     =\frac{2-\prod_{p\in S}(1-1/(p-1))}{R_S}.
\]
This follows by inclusion-exclusion and the Chinese remainder theorem.
For \(p=2\) the last product in the numerator is zero, as required.

The elementary product inequality
\(\prod(1-x_i)\ge1-\sum x_i\) for \(0\le x_i\le1\) gives
\(P_SR_S\le1+W_S=R_S-B_S\). Also \(P_SR_S\le2\). Therefore
\[
            P_S(2+B_S)\le2P_S+2B_S/R_S\le2 .
\]
In the complete period \(M=\prod_S\prod_{p\in S}p\), the passing
proportion for all tests is \(\prod_S P_S\). Multiply the inequalities
and use \(\prod_S(1+B_S/2)\ge1+\sum_S B_S/2\).
Cover the interval by \(\lfloor X/M\rfloor+1\) periods. This gives (2).

## A weighted extension to chains

The same proof permits any choice of a prime factor of each \(A(p)\).
Choose one uniform random ordering of the finite union of these prime
factor sets and take the earliest factor of each value. For each mixed
\(n\le Y\) put \(F_p=\{\ell\ {\rm prime}:\ell\mid A(p)\}\) and define
\[
 w(n)=\frac{|\bigcap_{p\mid n} F_p|}{|\bigcup_{p\mid n} F_p|},
\]
where \(p\) ranges over primes. This is the probability all prime
divisors have the same color, since the first member of the union
must be in the intersection. For every ordering take all colors and
all mixed indices with a single color. The same period, the product
of all primes through \(Y\), works for every ordering. Average (2)
over orderings and then pass to limits as before.

Consequently (1) also holds with \(H\) replaced by
\(\sum_{n\ {\rm mixed}} w(n)/n\). When the prime-divisor terms form
a chain under divisibility, the weight is the number of distinct prime
factors of the smallest term divided by that of the largest. Every
mixed prime-power value receives weight 1. This extension does not
assume independent distributions of the terms.
