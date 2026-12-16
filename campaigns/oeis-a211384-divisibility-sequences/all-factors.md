# A quantitative bound for all terms with few prime factors

**Informal proof.** Let \(A\) be [A211384](problem.md), and write
\(\omega\) for the number of distinct prime divisors. Among **all**
indices \(1\le n<X\), for fixed \(k\ge0\) we have
\[
 \#\{n:\omega(A(n))\le k\}
 \ \ll_k\ \frac{X(1+\log\log X)^{2k}}{\log X}\qquad (X\ge3). \tag{1}
\]
More generally, set \(L=\log\log X\). For any fixed \(0<c<1\) and
\(X\) tending to infinity,
\[
 \#\{1\le n<X:\omega(A(n))\le cL/\log L\}
 \le \frac{X}{(\log X)^{1-c-o(1)}} .                         \tag{2}
\]
This uses the unit increment **at odd primes**. There is no assumption
that \(A(n)\) and its predecessor are coprime. For jumps, the
[formal bound](jump-factors.md) gives a higher threshold of order
\(L\). The earlier [formal density result](factor-density.md) applies
to all terms and gives a limit for each fixed \(k\).

## The reciprocal sum for a single prime factor

Let \(\mathcal P\) be any set of primes in which
\(p<q\) implies \(p\nmid q-1\). Write
\(S(X)=\sum_{p\le X,\ p\in\mathcal P}1/p\). Then uniformly in
the choice of set,
\[
                     e^{S(X)}\ll 1+\log\log X,\quad X\ge3.   \tag{3}
\]
Indeed put \(Y=\lfloor X^{1/5}\rfloor\). A prime of \(\mathcal P\)
in \((Y,X]\) avoids 0 modulo every prime \(p\le Y\) and 1 also
when \(p\in\mathcal P\) is odd. Denote the forbidden residues by
\(B_p\) and let \(b_p=|B_p|\).

Here is the two-class version of the [elementary sieve](sieve.md).
For squarefree positive \(d\le Y\), let
\[
 b_d=\prod_{p\mid d}b_p,\qquad
 w_d(n)=\prod_{p\mid d}(1-(p/b_p)\mathbf1_{n\bmod p\in B_p}),
 \qquad V=\sum_d b_d/d.
\]
A single factor has mean zero and second moment \(p/b_p-1\).
As in the one-class sieve, \(w_dw_e\) has zero complete-period
average for \(d\ne e\) and average at most \(d/b_d\) for \(d=e\).
Since \(|b_dw_d/d|\le1\), the incomplete periods in the second
moment of \(\sum_d b_dw_d/d\) contribute at most \(Y^4\) in total.
On the sifted integers that sum is \(V\). If \(T\) counts the
survivors up to \(X\), we get \(TV^2\le XV+Y^4\), and \(V\ge1\).

For sufficiently large \(X\) set \(Z=\lfloor Y^{1/32}\rfloor\).
Expand the product \(\prod_{p\le Z}(1+b_p/p)\), retaining a term
\(b_d/d\) for each subset of these primes. The weighted mean of
\(\log d\) is
\[
 \sum_{p\le Z}\frac{b_p\log p}{p+b_p}
 \le 2\sum_{p\le Z}\frac{\log p}{p}
 \le16\log Z\le\tfrac12\log Y .
\]
The penultimate inequality uses the dyadic Chebyshev estimate from
[the product calculation](jump-factors.md#an-elementary-bound-for-the-product).
Thus at least half the total mass occurs at \(d\le Y\) and contributes
to \(V\). The product factors as
\[
 \prod_{p\le Z}(1+1/p)
 \prod_{\substack{p\in\mathcal P,\ 2<p\le Z}}(1+1/(p+1)).
\]
The first factor is at least \(\tfrac12\log(Z+1)\) by including
all squarefree integers through \(Z\) and using the harmonic-sum
argument in the sieve proof. For the second use
\(\log(1+1/(p+1))\ge1/(p+2)\). The sum of differences from \(1/p\)
is bounded absolutely by the convergent sum of \(2/p^2\).
Omitting 2 costs at most another \(1/2\) in the logarithm.

Since \(Z=X^{1/160+o(1)}\), the difference
\(S(X)-S(Z)\le \sum_{p\le X}(\log p)/p\,/\,\log Z\) is bounded by
an absolute constant. This proves \(V\gg e^{S(X)}\log X\).
Writing \(\pi_{\mathcal P}\) for the counting function, we obtain
\[
 \pi_{\mathcal P}(X)\le Y+T\ll X e^{-S(X)}/\log X.
\]
The \(Y\) term can be absorbed because \(e^{S(X)}\ll\log X\)
by the [shifted prime sum](jump-factors.md). Increase the constant
to handle bounded \(X\ge3\). For \(j\ge1\),
\[
 e^{S(2^{j+1})}-e^{S(2^j)}
 \le e^{S(2^{j+1})}\pi_{\mathcal P}(2^{j+1})/2^j\ll1/j.
\]
Summing proves (3).

## Applying the bound to the sequence

Choose one prime factor of each \(A(p)>1\) as its color. If \(p<q\)
are primes with \(p\mid q-1\), then \(q\) is odd and
\(A(p)\mid A(q-1)=A(q)-1\). Thus the two colors must be different.
Each color class satisfies (3). In particular, for primes of any
one color up to \(X\),
\[
 \prod_p \frac p{p-1}\le
 \exp\left(\sum_p\frac1{p-1}\right)
 \le \exp(1+S(X))\ll 1+\log\log X ,
\]
by the telescoping differences \(1/(p-1)-1/p\).

For an integer \(k\ge0\), put \(R=\lfloor X^{1/(k+4)}\rfloor\).
For counted \(n\), choose one representative for each color among
its prime divisors up to \(R\). There are at most \(k\) representatives,
since each of their distinct colors divides \(A(n)\). Their product
\(d\mid n\) satisfies \(dR^4\le X\).
For fixed representatives, \(n/d\) avoids 0 modulo every prime up to
\(R\) outside their colors. At all the exempt primes average over
one forbidden residue as in [the proof for jumps](jump-factors.md).
This costs a factor \(p/(p-1)\) per exempt prime. Consequently this
group has size at most
\[
 \frac{6X}{d\log(R+1)}\,[C(1+L)]^k
\]
for an absolute \(C\ge1\), including the case of no representatives.
Here the quotients lie in an interval of length at most \(X/d+1\),
and \(X/d+1+R^4\le3X/d\).

Sum over all sets of at most \(k\) representatives, allowing repeated
colors in this upper bound. Since the prime reciprocal sum up to
\(R\) is at most \(L+C'\) for an absolute \(C'\), we obtain
\[
 \#\{1\le n<X:\omega(A(n))\le k\}
 \ \le\ \frac{6(k+4)X}{\log X}\,[C(1+L)]^k
              \sum_{j=0}^{k}\frac{(L+C')^j}{j!}.
\]
This proves (1). For (2) take \(k=\lfloor cL/\log L\rfloor\).
The last sum has logarithm at most
\(\log(k+1)+k\log(e(L+C')/k)=o(L)\) for large \(X\), by monotonicity
of its summands up to \(k\) and the elementary factorial bound.
The logarithm of the preceding power is \(cL+o(L)\), proving (2).
Neither estimate excludes isolated prime-power values.
