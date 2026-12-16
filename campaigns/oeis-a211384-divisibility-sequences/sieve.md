# Counting candidates for the prime-power step

Let \(A\) be [A211384](problem.md) and let \(X\ge1\) be an integer. Say that an
index \(2\le n<X\) satisfies the **overlap condition** if

* for each prime \(p\mid n\), \(A(p)\) and \(A(n-1)\) are coprime, and
* for every pair of prime divisors \(p,q\mid n\), the terms \(A(p),A(q)\)
  have a common prime factor.

Write \(N(X)\) for the number of such indices. The bound is
\[
  N(X)\log X \le X\big(240+80\log(1+\log X)\big).
\]
It holds for every subset of these indices. Two applications are of interest.

1. If \(A(n)=A(n-1)+1\) is a prime power, all \(A(p)\) with \(p\mid n\)
   are divisors of that power greater than one, and are coprime to its
   predecessor. For jumps to powers of one specified prime \(r\), we
   obtain the stronger upper bound \(20X/\log X\) when \(X>1\).
2. The divisibility chain and coprimality assumptions alone in the
   [H3 step](problem.md) imply the condition for its mixed indices \(n\ge26\).
   Every prime divisor of a mixed index is proper. The chain implies that
   the smaller term divides the larger one.

These are upper bounds. They allow infinitely many composite examples and
do not establish H3. The constants make the bounds of asymptotic interest
only. In particular, every prime \(n\ge3\) satisfies the overlap condition,
since \(A(n)=A(n-1)+1\) there.

## One forbidden class per prime

Fix a prime \(p\mid n\). For every other prime \(q\), one of the following
restrictions holds uniformly for all such candidates.

* If \(A(p),A(q)\) are coprime then \(q\nmid n\).
* Otherwise \(q\nmid n-1\), since \(q\mid n-1\) implies \(A(q)\mid A(n-1)\).

Consequently \(m=n/p\) misses the class \(0\) or the class \(p^{-1}\)
modulo \(q\), respectively. At \(q=p\) split into two sets according as
\(p\mid m\) or \(p\nmid m\). They miss 1 or 0 modulo \(p\), respectively.

For the fixed base \(r\) there is a simpler rule on \(n\) itself. For every
prime \(q\) with \(r\mid A(q)\) we have \(q\nmid n-1\). For every other
prime \(q\), we have \(q\nmid n\) because \(A(q)>1\) could not divide
\(r^t\).

## Elementary upper sieve

Let \(T\subseteq\{0,\ldots,X-1\}\) miss one prescribed class \(b_p\)
at every prime \(p\le Y\), for an integer \(Y\ge1\). Put
\[
 V=\sum_{\substack{d\le Y\\ d\text{ squarefree}}}1/d,\qquad
 w_d(m)=\prod_{p\mid d}\big(1-p\,\mathbf1_{m\equiv b_p\bmod p}\big).
\]
All sums over \(d,e\) below use positive squarefree integers up to \(Y\).
For \(d\ne e\) the average of \(w_dw_e\) over a full period of length
\(\operatorname{lcm}(d,e)\) is zero. A prime appearing in just one
factor has local mean zero, and the Chinese remainder theorem separates
the local means. For \(d=e\) the average is \(\prod_{p\mid d}(p-1)\le d\).
Also \(|w_d|\le d\). Each incomplete period contributes at most
\(de\) to the sum of \(w_dw_e/(de)\), so
\[
 |T|V^2 \le \sum_{0\le m<X}\left(\sum_d w_d(m)/d\right)^2
 \le XV+Y^4 .
\]
The first inequality uses \(w_d=1\) on \(T\). Since \(V\ge1\),
\(|T|V\le X+Y^4\). Writing each positive integer as \(dt^2\) with
\(d\) squarefree and using \(\sum_{t\ge1}1/t^2\le2\) gives
\(\log(Y+1)\le\sum_{j=1}^Y1/j\le2V\).

This is a direct second-moment argument in the spirit of the
[classical upper sieve](https://personal.science.psu.edu/rcv4/571s25/Class571-04.pdf).
No distributional hypothesis on sequence residues enters the argument.

## Summation

Count the indices with no prime divisor up to \(Y\) by missing the zero
class at each such prime. For the others sum over each possible prime
\(p\le Y\) dividing \(n\), using both sets of quotients above in an
interval of length at most \(X/p+1\). With \(P(Y)=\sum_{p\le Y}1/p\),
\[
 N(X)\log(Y+1)
 \le 2\big[X+Y^4+2\big(XP(Y)+Y(1+Y^4)\big)\big].
\]
To see the prime sum bound, separate 2 and split the remaining primes
into \(2^j<p\le2^{j+1}\). Chebyshev's bound
\(\theta(x)\le x\log 4\) gives a contribution at most \(4/j\) in each
interval. A harmonic sum gives \(P(Y)\le9+4\log(1+\log Y)\).
Take \(Y=\lfloor X^{1/5}\rfloor\), so \(Y^5\le X\) and
\(\log X\le5\log(Y+1)\). Substitution proves the claimed bound.
For a fixed \(r\) a single application of the upper sieve suffices.

See [Proof.lean](Proof.lean) and the [bound for jumps with several prime factors](jump-factors.md).
