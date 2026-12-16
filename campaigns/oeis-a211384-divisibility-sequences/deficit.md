# A comparison with the prime factors of the index

**Informal proof.** Write \(\omega\) for the number of distinct prime
factors. For every positive integer \(m\) and integer \(X\ge1\),
\[
 \frac1X\#\{2\le n\le X:
    \gcd(A(n),A(n-1))=1,\ \omega(n)-\omega(A(n))\ge64m\}
 \ \le\ 2(11/12)^m.                                      \tag{1}
\]
Thus the frequency of unit jumps with a given loss of prime factors
relative to the index falls at least exponentially in that loss. The
constants are loose. This gives control even for indices with many
more prime factors than typical. It does not bound the frequency of
jumps with no loss.

Only \(A(p)>1\) at primes, positivity, and divisibility along indices
are used. In particular (1) requires neither the numerical run nor
the prime increment identity. All proportions in this proof use
\(1\le n\le X\) as the sample space, even when we count only \(n\ge2\).

## Small primes and shared factors

If \(X<2^{64m}\), the set in (1) is empty. Otherwise let
\(Y=\lfloor X^{1/(8m)}\rfloor\ge256\). At most \(8m\) prime divisors
of any \(n\le X\) exceed \(Y\), by multiplying them.

Assign each prime \(p\le Y\) a color, chosen to be any prime divisor
of \(A(p)\). The number of distinct colors among the small primes
dividing \(n\) is at most \(\omega(A(n))\). Give each prime mass
\(1/p\). Within each color, take primes in increasing order until
their combined mass reaches 1, start a new piece and repeat. Every
completed piece has mass \(1\le s<3/2\), and each color has at most
one leftover piece of mass \(s<1\).

Join two primes by an edge precisely when they belong to the same
piece. Its weight is \(1/(pq)\). A piece contributes
\[
 \tfrac12\left(s^2-\sum_{p\text{ in piece}}p^{-2}\right)<9/8
\]
to the total edge weight \(M\). A completed piece contributes at least
\(s/4\), since \(\sum p^{-2}\le s/2\).

## If \(M<2m\)

Consider two kinds of witnesses, each weighted by the reciprocal of
the product of its primes. These are singletons from completed pieces
and edges from leftover pieces. Their total weight \(W\) is at most
\(4M<8m\).

For any counted index the number of small prime divisors minus the
number of distinct colors among them is at least \(56m\). Take as
witnesses all the selected singletons in completed pieces, and make
as many disjoint pairs as possible among the selected primes of each
leftover piece. In a color with \(a\) selected in completed pieces
and \(b\) in the leftover, this gives \(a+\lfloor b/2\rfloor\)
witnesses, at least half of \(\max(0,a+b-1)\). This argument uses
the fact that there is only one leftover per color.

Consequently at least \(28m\) disjoint witnesses divide \(n\).
For any fixed set of them, the proportion of such multiples is at
most the product of the weights by the floor formula. Sum over all
unordered sets, bounding the answer by the expanded power with
repetitions allowed, divided by the factorial. With \(h=28m\),
\[
 W^h/h!\le(eW/h)^h\le(6/7)^{28m}\le(11/12)^m .
\]
The factorial bound follows by integrating \(\log x\) from 1 to \(h\).

## If \(M\ge2m\)

Make \(m\) bins of whole pieces, stopping each bin as soon as its
edge weight reaches \(1/2\). Every bin has weight \(1/2\le u<2\)
by the upper bound \(9/8\) per piece, so there is enough total weight.
Different bins involve disjoint primes.

For each bin let \(C\) count its edges \(p<q\) with \(p\mid n\)
and \(q\mid n-1\). At a counted index \(C=0\), since otherwise a
common color divides both adjacent terms. First take uniform independent
residues at the primes up to \(Y\). In this model \(\mathbb E C=u\).
Disjoint edges have zero covariance. For a fixed edge with probability
\(1/(pq)\), the sum of joint probabilities with other edges at one
of its endpoints is at most \(1/(pq)\) times the mass of the piece,
since each extra prime imposes one residue and an incompatible
requirement gives zero. Counting both endpoints and using ordered
pairs in the variance gives
\[
 \operatorname{Var}C\le u+3u=4u.
\]
In particular
\[
 \mathbb E(1-C/6)^2
 \le1-u/3+(4u+u^2)/36\le1-u/6\le11/12 .
\]
The product of these squares over the \(m\) bins has expectation at
most \((11/12)^m\) by independence. It is nonnegative and equals 1
on all the indices we need to count.

Finally expand this product in the edge indicators. The sum of
absolute coefficients is at most
\((1+Y^2/6)^{2m}\le Y^{4m}\).
Each monomial is either impossible or prescribes one residue class
modulo the product of its distinct primes, by the Chinese remainder
theorem. This includes repeated prime requirements and the empty
product. Its average on the actual interval differs from the model
average by at most \(1/X\). The total error is therefore at most
\(Y^{4m}/X\le X^{-1/2}\le 2^{-32m}\), proving (1).

## A sufficient condition for density zero of all jumps

Keep the color choices fixed as \(Y\) grows. If \(M(Y)\) is unbounded,
then for every \(m\) one can select \(m\) bins at a fixed finite
cutoff. The preceding argument gives an upper asymptotic density of
at most \((11/12)^m\) for **all** coprime adjacent pairs, since the
fixed discrepancy tends to zero. Let \(m\) grow. This requires no
hypothesis on the number of prime factors in the jump.

For example, a divergent reciprocal sum over primes \(p\) with
\(r\mid A(p)\), for a single fixed prime \(r\), would suffice by
selecting that color wherever possible. Unbounded \(M\) also allows
many different colors with small individual contributions. Neither
sufficient condition has been proved here for [A211384](problem.md).
This argument is separate from the [formal counting bounds](jump-factors.md).
