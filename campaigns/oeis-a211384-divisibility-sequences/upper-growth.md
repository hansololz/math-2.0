# An upper bound using the least-multiple rule

Let \(\sigma\) be the unique real number greater than 1 satisfying
\[
                   \sum_{p\ {\rm odd\ prime}}p^{-\sigma}=1.
\]
The sum is continuous and strictly decreasing there, and the
[rational checks](upper_growth.py) below give \(1.224<\sigma<1.225\).
For the true [A211384](problem.md), with natural logarithms,
\[
 \boxed{\quad \log A(n)\le 28 n^\sigma\qquad (n\ge1).\quad}      \tag{1}
\]
For instance a proposed H3 value \(A(n)=r^t\) must have
\(t\log r\le 28n^\sigma\). Thus the exponent at a given index cannot
be taken arbitrarily large, as is done at the selected pairs in the
[relaxed examples](pointwise-example.md). The bound is too large
to exclude all possible exponents.

See [the primorial bound](primorial-growth.md) for an asymptotic
improvement over (1) by more than any fixed power of the logarithm.
The explicit prefix estimates below remain useful for smaller arguments.

## Dyadic increments

Put \(F(x)=\log A(\lfloor x\rfloor)\) for \(x\ge1\), zero below 1,
and \(G(x)=F(x)-F(x/2)\). These functions are constant on intervals
\([k,k+1)\) for nonnegative integers \(k\). We prove by strong
induction that
\[
           G(n)\le16n^\sigma-2\log(60n) \qquad(n\ge1).          \tag{2}
\]
In particular \(G(x)\le16x^\sigma\) below the next integer.
Summing over \(x=n,n/2,n/4,\ldots\) gives (1), since
\(2^{-\sigma}<3/7\).

The case \(n=1\) is immediate. For \(n\ge2\), choose \(2\le m\le n\)
maximizing the LCM \(L(m)\) of terms at proper divisors. The rule
gives \(A(n)\le3+(n-2)L(m)\le(n+1)L(m)\), including the exceptional
start \(A(2)=3\). Consequently
\[
          G(n)\le \log(n+1)+\log L(m)-F(n/2).                  \tag{3}
\]
Write \(a\) for the least prime divisor of \(m\). Begin the LCM with
\(A(m/a)\) and adjoin \(A(m/p)\) for the other primes \(p\mid m\).
These suffice since all proper divisors divide at least one such
index. At each addition the overlap includes \(A(m/(ap))\).
As \(m/a\le n/2\), the part after the logarithm in (3) satisfies
\[
 \log L(m)-F(n/2)
 \le\sum_{\substack{p\mid m,\ p>a\\p\ {\rm prime}}}
                 [F(m/p)-F(m/(ap))].                           \tag{4}
\]
Only index divisibility and monotonicity are used in (4).
The [local Lean proof](lean-audit.md#anchor_product) checks
**anchor_product** and **growth_product**. The first gives the
modulus divisibility before taking logarithms. The second bounds
\(A(n)\) by \((n+1)A(\lfloor n/2\rfloor)\) times the product of
the ratios in (4) for a single \(m\in[2,n]\) and every prime
factor \(a\) of that \(m\).

## When the least prime is odd

We claim the right hand side of (4) is at most
\(0.994\cdot16m^\sigma\) when \(a\ge3\). Write \(r=2^{-\sigma}\).
Each summand can be covered by \(\lceil\log_2 a\rceil\) successive
dyadic increments starting at \(m/p\), by telescoping and
monotonicity. All arguments are smaller than \(n\). For \(a=5\)
the cost in units of \(16m^\sigma\) is at most
\[
             (1+r+r^2)(1-3^{-\sigma}-5^{-\sigma})<0.968.
\]
For \(a\ge7\) even the infinite dyadic sum gives at most
\[
             (1-3^{-\sigma}-5^{-\sigma}-7^{-\sigma})/(1-r)<0.889.
\]

For \(a=3\) two increments for each prime separately would cost
too much. Cover the intervals \([p,3p)\) for \(3<p\le512\)
prime by dyadic intervals \([u,2u)\), **with multiplicity**.
At each integer from 1 through 1536, start enough new intervals
to make up any shortfall. This gives a multiset \(U\) of 160 starts.
The checker directly compares the two multiplicity functions at
each integer, which suffices since all endpoints are integers.

To see the implication, expand each \(F\)-difference as a sum of
the nonnegative jumps \(F(j)-F(j-1)\), \(j\ge1\). Its summand at
\(j\) occurs exactly when \(m/j\in[p,3p)\). For \(G(m/u)\) the
condition is \(m/j\in[u,2u)\). This proves the required comparison
including the boundary cases. For primes above 512 use two increments
per prime. The cost is at most
\[
     \sum_{u\in U}u^{-\sigma}
       +(1+r)\Big(1-\sum_{3\le p\le512,\ p\ {\rm prime}}p^{-\sigma}\Big)
         <0.994 .                                               \tag{5}
\]

## Closing the induction

For \(a=2\), (4) is exactly a sum of \(G(m/p)\) for the odd
primes dividing \(m\). Its cost is at most 1 by the definition
of \(\sigma\). This is why the correction in (2) is useful.

* If \(n\le256\), an even \(m\) has at most three distinct odd
  prime factors. An odd \(m\) has at most two prime factors other
  than its least one, counting distinct factors only. The costs
  are therefore bounded respectively by
  \(3^{-\sigma}+5^{-\sigma}+7^{-\sigma}\) and
  \((5^{-\sigma}+7^{-\sigma})/(1-r)\), both below 0.6.
  This suffices since \(2\log(60n)+\log(n+1)<6.4n\) for \(n\ge2\).
* For \(n>256\) a cost at most 0.994 in units of \(16n^\sigma\)
  suffices. Indeed \(n^\sigma\ge2n\) and
  \(2\log(60n)+\log(n+1)<0.192n\). Both elementary logarithmic
  inequalities follow by checking the left endpoint and comparing
  derivatives. This treats odd \(m\), and also even \(m\) when
  \(m<n/2\) or one of 3 and 5 is missing from the sum.
* For the remaining even \(m\ge n/2\) divisible by both 3 and 5,
  retain the negative corrections of (2) at \(m/3,m/5\). Their
  total magnitude satisfies
  \[
   2\log(60m/3)+2\log(60m/5)\ge2\log(60n)+\log(n+1)
  \]
  since \((4m^2/n)^2\ge n^2\ge n+1\).

In each case (3) gives (2). This proves the upper estimate
independently of the numerical recurrence archive.

## Rational checks

For \(s=153/125,49/40\) the [checker](upper_growth.py) encloses
each \(d^{-s}\) on a grid of spacing \(10^{-12}\) by taking integer
powers. At \(N=512\), bound the tail of \(\zeta(s)\) by the two
integrals starting at \(N+1,N\). Multiply by
\(\prod_{p\le N}(1-p^{-s})\) with outward rounding, giving an
interval for \(Z=\prod_{p>N}(1-p^{-s})^{-1}\) inside \((1,2)\).
The Euler product follows by expanding the absolutely convergent
series. Use
\[
 (1-N^{-s})\log Z\le\sum_{p>N}p^{-s}\le\log Z
\]
and the alternating series at \(Z-1\) through degrees 6 and 7.
The resulting bounds for the odd-prime sum are
\([1.001152,1.001304]\) and \([0.997934,0.998085]\), respectively.
Taking the worse endpoint separately for each positive or
subtracted power gives upper costs 0.993340, 0.967508 and
0.888651 for \(a=3,5,\ge7\). All finite controls use rational
or integer arithmetic.

## Limit of this particular inequality

For every \(1<\tau<\sigma\) choose finitely many odd primes
whose reciprocal \(\tau\)-powers sum to more than 1.
Take \(m\) the largest multiple of twice their product up to \(n\).
Then \(m/n\to1\). For \(F(x)=\lfloor x\rfloor^\tau\) the sum on the
right of (4) just over those primes, divided by \(n^\tau\), tends to
\((1-2^{-\tau})\sum p^{-\tau}>1-2^{-\tau}\). Thus the inequality
for \(G(n)\) obtained by maximizing the right hand side of (4)
over all \(m\le n\) and adding \(\log(n+1)\) admits this growth rate
for every large \(n\). Subtracting 1 from \(F(x)\) for \(x\ge1\)
and scaling down by a positive constant handles all earlier \(n\)
as well. A smaller exponent would require further information about
the sequence. This comparison concerns an inequality for real
functions, with no assertion that they arise from integer sequences.

The argument beyond the product inequalities is informal and
self-reviewed. The numerical bounds concern finite sums and
multiplicities. There is no Lean claim for (1).

## A smaller constant from the prefix

Using the 15,000 block endpoint bit lengths through
\(B=1\,500\,000\,000\) as numerical premises gives
\[
             \log A(n)\le 10^{-6} n^\sigma\qquad(n\ge B).        \tag{6}
\]
This version adds a finite computation to the proof above. Put
\(c=1/2000000\). We show
\[
 G(x)\le c x^\sigma+600,\qquad
 F(x)\le(7/4)c x^\sigma+2500.                                  \tag{7}
\]
For \(x\le B\) the [prefix check](upper_prefix.py) uses the bit
length \(b_i\) at \(i\cdot10^5\), with \(b_0=1\).
For \(i\cdot10^5\le x\le(i+1)\cdot10^5\), use
\[
 F(x)\le0.7 b_{i+1},\qquad
 G(x)\le0.7 (b_{i+1}-b_{\lfloor i/2\rfloor}+1).
\]
These follow from monotonicity and \(\log 2<0.7\). Integer powers
at the left endpoint verify (7) even with \(\sigma\) replaced
by \(153/125\).

For \(n>B\), assume (7) up to the previous integer and use (3)
and (4) to show \(G(n)\le c n^\sigma\). Then
\(F(n)=G(n)+F(n/2)\) gives (7) since \(r<3/7\).
Taking integer parts extends both bounds to real arguments.
Here are the costs for this induction.

* For \(B<n\le10^{12}\), the product of the first twelve primes
  exceeds \(n\). In (4) there are at most ten summands. For
  \(a=2,3,5\) use respectively one, two and three dyadic increments
  per prime. For \(a\ge7\) use \(F(m/p)\) alone. The respective
  coefficients in units of \(c n^\sigma\) are below
  \(0.71,0.66,0.53,0.43\), using the ten smallest eligible
  primes in each case. The additive costs are at most
  \(6000,12000,18000,25000\) respectively, plus
  \(\log(n+1)<40\). Each fits its available margin since
  \(c B^\sigma>85000\).
* For \(n>10^{12}\) and odd \(m\), use the same 160 intervals
  as before when \(a=3\), with two intervals per larger prime.
  Use three intervals per prime for \(a=5\) and the \(F\) bound
  for \(a\ge7\). There are at most \(\log_2 n\) distinct prime
  factors. Thus the coefficient is at most 0.994, using the
  \(7/4\) multiplier in the last case, which gives cost
  \((7/4)(1-3^{-\sigma}-5^{-\sigma}-7^{-\sigma})<0.891\).
  All additive costs including \(\log(n+1)\) are at most
  \(4000(32+\log_2 n)\), smaller than \(0.006 c n^\sigma\).
* For \(n>10^{12}\) and even \(m\), some odd prime at most
  \(n^{1/4}\) is missing from \(m\), as proved below. Therefore
  at least \(c n^{3\sigma/4}\) is saved in the sum over all odd
  primes. This exceeds \(600\log_2 n+\log(n+1)\).

For the last two numerical comparisons it suffices to check
\(n=10^{12}\), since \(n^b/(1+\log_2 n)\) is increasing on this
range for \(b\ge0.9\). At that endpoint \(\log_2 n<40\),
\(c n^\sigma>200000000\) and \(c n^{3\sigma/4}>50000\).
Finally \(2500\le c n^\sigma/4\) for \(n\ge B\), so (7) implies (6).

To prove the omitted-prime fact, write \(k=\lfloor n^{1/4}\rfloor\),
so \(k\ge1000\). In the central binomial coefficient of row \(k\)
the valuation at each prime \(p\) is at most \(\lfloor\log_p k\rfloor\).
Indeed the contribution from each power of \(p\) in the factorial
formula is 0 or 1. If every prime through \(k\) divided \(m\),
this would give
\[
   2^k/(k+1)\le {k\choose\lfloor k/2\rfloor}
       \le m^{\log_2 k}\le n^{\log_2 k}.
\]
This is impossible because
\(k-\log_2(k+1)>4\log_2(k+1)\log_2 k\).
For example \(\log_2(k+1)<\sqrt{k}/3\) at 1000 and thereafter
by differentiation. Since \(m\) is even, the missing prime is odd.
