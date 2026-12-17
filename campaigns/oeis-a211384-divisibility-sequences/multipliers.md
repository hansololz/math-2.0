# How often can a prime-power term have a small multiplier?

Let \(A\) be [A211384](problem.md). Write \(n=mq\), with \(m>1\) and
\(q\) an odd prime. Assume \(A(n)\) is a prime power. Define
\[
                 U(m,q)=\frac{A(mq)}{A(q)}.
\]
This is an integer. The results below do not require a unit jump, a prime
screen or a lower bound on the size of the prime factors of \(A(n)\).
They therefore apply to any counterexample to [H3](power-transfer.md).

1. For each fixed \(H\), only **finitely many pairs** have \(U(m,q)\le H\).
2. For every fixed \(K>0\) and every \(\epsilon>0\), there are
   \(o(X^\epsilon)\) indices \(n\le X\) with \(U(m,q)\le n^K\)
   for even one such representation. This bound uses no theorem on
   primes in arithmetic progressions beyond the inputs in the earlier
   growth proof.
3. For every \(\epsilon>0\),
   \[
       \sum_{m,q}\frac{1}{U(m,q)^\epsilon\log q}<\infty,             \tag{1}
   \]
   over all pairs satisfying the initial assumptions, counting each
   representation separately. Here and below logarithms are natural
   unless a base is specified.

In particular, if \(A(q)=7^j,\ A(5q)=7^t\), there are only finitely
many examples with \(t-j\le h\) for any fixed \(h\). For \(q\le X\)
and \(t-j\le K\log q\) the count is \(O_K((\log X)^2)\).
An isolated example with \(A(5q-1)=7^t-1\) would still refute H3.

## What has been checked

[Lean](lean-audit.md) verifies the product inequality **power_product**,
the factor of two **shared_double**, a finite count **small_multiplier_count**
and the conditional obstruction **earlier_pair_exclusion**. The count
theorem is for distinct indices with a suitable representation. Its
hypotheses are \(q<2^J,\ U\le 2^h,\ 2^h<A(M)\), and its bound is
\((M-2)Jh\) with natural subtraction. The pair count below is an
informal argument. The uniform estimate for primes, limiting statements
and convergence are also informal. The review was a self-review.

## A bound using only a finite interval

Write \(R(H)=\#\{m>1:A(m)\le H\}\). By the
[product inequality](product.md), \(A(m)\le U(m,q)\), so only
these \(R(H)\) cofactors can occur. This applies also when \(q\mid m\).
For fixed \(m\), any prime dividing \(A(m)>1\) must be the base of
every prime power \(A(mq)\). As a result, any two distinct such
values in increasing order differ by at least a factor of two.

For \(2^b\le q<2^{b+1}\), set \(Y=A(2^{b+1})\). Since \(m\ge2\),
\[
          Y\le A(mq)\le H A(q)< H Y.
\]
At most \(\lceil\log_2 H\rceil\) powers of a single prime fit in
this half-open interval. The case \(H=1\) gives none. Thus for \(H\ge2\)
and \(q<2^J\) the number of pairs is at most
\[
              R(H)J\lceil\log_2 H\rceil .                       \tag{2}
\]
One can use just one cofactor in place of \(R(H)\) for the \(5q\) case.
In fact for \(m=5\) use the intervals \(5^b\le q<5^{b+1}\) and a
factor of seven between values. For \(H=7^h\) each interval contributes
at most \(h\) examples.

[Superpolynomial growth](acceleration.md) implies
\(R(H)=o(H^\delta)\) for every fixed \(\delta>0\).
Indeed choose \(k>1/\delta\). Beyond a fixed threshold,
\(m^k\le A(m)\le H\) implies \(m\le H^{1/k}\).
Taking \(H=X^K\) and \(J=\lfloor\log_2 X\rfloor+1\) in (2)
proves conclusion 2. For the fixed cofactor use \(H=7^{K\log X}\).
The factor \(R(H)\) is then unnecessary.

## An obstruction from two earlier primes

There is an absolute integer \(C\ge2\) with the following property.
Suppose \(3\le d<e\) are primes with \(A(d)\mid A(e)\), and
\(2\le H<\min(A(d),e)\). Then for every integer \(x\ge e^C\),
\[
                          A(3x)>H A(x).                         \tag{3}
\]
Choose the reduced residue class of \(t\) modulo \(D=de\) given by
\(t\equiv1\bmod d,\ 2t\equiv1\bmod e\). There are at least \(e\) primes
in this class in \(x<t\le 3x/2\) if \(C\) is sufficiently large.
At each such prime, the two terms at \(2t-2,2t-1\) are distinct
multiples of \(A(d)\). Apply the [prime-step inequality](common-bound.md)
with \(y=\lfloor 3x/2\rfloor\). Its two inputs \(A(d)+1\) and
the number of primes both exceed \(H\), so it proves (3).

Here are details of the required uniform prime estimate. Use
Thorner and Zaman, [Theorem 1.1 and (1.7)–(1.8)](https://arxiv.org/pdf/2108.10878),
pp. 1–3, accessed 2026-12-17 UTC. Take upper endpoint \(z=3x/2\),
length \(h=x/2\), and \(\epsilon=1/100\). We have \(h\ge z^{0.99}\)
for large \(x\), and \(D\le z^{2/C}\). Take \(C\) large enough that
\(0.01+3/C<1-32/37-0.01\). This ensures their hypothesis even with
an exceptional zero. The error relative to the main term with the
exceptional factor included is at most
\(O_\epsilon(\exp(-c_\epsilon C/3))\) for large \(x\), since the
denominator of the exponent is \(\log D+o(\log z)\).
Fix \(C\) so this is less than one half. Equations (1.2) with exponent
\(1/2\) and (1.7) give \(\lambda\gg D^{-1/2}\) in their notation,
also valid when \(\lambda=1\). Dividing the weighted lower bound
by \(\log z\) gives a prime count
\[
             \gg \frac{x}{D^{3/2}\log x}
             \ge \frac{x^{1-3/C}}{\log x}.
\]
This exceeds \(x^{1/C}\ge e\) for sufficiently large \(x\).
Increasing the final exponent \(C\) enforces this threshold uniformly
since \(e\ge5\). All thresholds here are independent of \(m,d,e,H\).

## From the obstruction to a convergent series

Fix \(H\ge2\) and an eligible cofactor \(m\). We can assume \(m\ge3\).
For \(m=2\), the odd prime increment gives \(A(q)\equiv1\bmod3\),
so the two divisors \(3,A(q)>1\) of \(A(2q)\) are coprime.

For \(q>H\) in this family, suppose there are at least two choices.
Take the first two, \(d<e\). Both \(A(d)\) and \(A(e)\) are powers of
the same prime divisor of \(A(m)\), so \(A(d)\mid A(e)\).
Also \(A(d)\ge d>H\). Hence by (3), every such \(q\) except possibly
\(d\) lies in
\[
                              [e,e^C).
\]
This proves conclusion 1 after summing over the finitely many cofactors.
The endpoints may depend on the first two examples. This is **not an
explicit cutoff** for finding them.

Regardless of how large \(e\) is, the sum of \(1/b\) over dyadic
blocks \([2^b,2^{b+1})\) meeting \([e,e^C)\) is \(O_C(1)\).
Indeed \(b\ge\lfloor\log_2 e\rfloor\ge(\log_2 e)/2\) and
\(b<C\log_2 e\). The first prime costs at most \(1/\log 3\),
and this also handles the case of just one prime.
The analogous sum over blocks containing \(3\le q\le H\) is
\(O(1+\log\log(2H))\). By the per-block bound in (2),
\[
        \sum_{U(m,q)\le H}\frac{1}{\log q}
          \ll R(H)\log(2H)(1+\log\log(2H)).                     \tag{4}
\]
Here the sum now includes all eligible \(m\) as well as all \(q\).
The right side is \(o(H^\delta)\) for each \(\delta>0\).
Group the summands of (1) by \(2^l<U\le2^{l+1}\) and take
\(\delta=\epsilon/2\) in (4). A convergent geometric series proves (1).

As an equivalent way to apply the obstruction, at any odd prime \(q\)
with \(A(q)=7^j\) and \(A(5q)=7^t\), write \(H=7^{t-j}\).
There can be at most one earlier prime \(d\) with
\(H<d\le q^{1/C}\) and \(A(d)\) a power of seven. In fact (3) only
needs the two prime-index terms. Neither earlier prime has to give a
solution at its multiple by five.
