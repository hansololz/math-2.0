# Reciprocal sums of jumps to terms with few prime factors

Write \(A\) for [A211384](problem.md), \(\omega\) for the number of
distinct prime factors, and \(L=2+\log\log X\) for \(X\ge3\).
For every fixed integer \(h\ge1\),
\[
 \sum_{\substack{2\le n\le X\\ (A(n),A(n-1))=1\\
                   \omega(A(n))\le h}}\frac1n \ll_h L^h.       \tag{1}
\]
In particular the reciprocal sum for **all jumps to prime powers**
is \(O(L)\). This includes possible counterexamples to [H3](power-transfer.md).
Summing the [pointwise estimate](interval-sieve.md) instead gives
\(O_h(L^{h+1})\). The improvement is for a sum across scales. It
does not give a pointwise bound of \(O(X/\log X)\) for H3.
Two constructions show the limits of the structural assumptions.
When larger multiples are allowed at earlier composite steps, mixed
prime-power jumps can attain the [reciprocal order](mixed-example.md)
or, in a different extension, the [pointwise order](pointwise-example.md).

There is a stronger estimate for **one specified base** \(r\), uniformly
in the prime \(r\). For every \(\epsilon>0\) the sum over jumps
to powers of \(r\) is \(O_\epsilon(L^\epsilon)\). We give a bound
in terms of iterated logarithms below. The [recursive sieve](recursive-mass.md)
improves the unrestricted fixed-base estimate by conditioning on
small residues. The [ranked cofactor argument](ranked-cofactors.md)
improves this further for bounded numbers of distinct index factors,
including all mixed semiprimes. None of these estimates rules out
individual examples or even infinitely many.

## The prime classes

Give a prime \(p\) the color of any one prime divisor of \(A(p)\).
A color class \(S\) has no primes \(p<q\) with \(p\mid q-1\).
Indeed \(A(p)\mid A(q-1)=A(q)-1\) in this case. Put
\[
 D_S(y)=\sum_{p\in S,\ p\le y}1/p,\qquad
 R_S(y)=\prod_{p\in S,\ p\le y}(1-1/p)^{-1}.
\]
By the [elementary two-class sieve](all-factors.md),
\[
  e^{D_S(y)}\le R_S(y)\ll e^{D_S(y)}\ll 2+\log\log y
                  \quad(y\ge3).                               \tag{2}
\]
The constants are absolute. In particular \(D_S(2X)\ll\log L\).
Use the same notation for a union \(T\) of at most \(h\) classes.
Then \(R_T(2X)\ll_h L^h\). We also use
\[
 \sum_{p\le y}1/p=\log\log y+O(1),\qquad
 \sum_{p\le y}(\log p)/p\le 8\log y \quad (y\ge2).
\]
For the first estimate the reciprocal Euler product dominates
the harmonic sum through \(y\). It is \(O(\log y)\) by changing
the exponent 1 to \(1+1/\log y\), using the second estimate to
bound the change in its logarithm and the integral test for the
new product. The second estimate follows from [Chebyshev's bound](jump-factors.md).

For \(n\) counted by (1), let \(q\) be its largest prime factor.
Select the largest prime divisor of each other color, with product
\(b\). There are at most \(h-1\) such primes, since every color
used divides \(A(n)\). Write \(n=bqm\), allowing repeated factors
in \(m\). Let \(T\) be the union of all the selected classes,
including the class of \(q\). Every prime factor of \(m\) lies
in \(T\) and is at most \(q\). Moreover
\[
                   bmq\not\equiv1\pmod s \quad(s\in T).         \tag{3}
\]
Otherwise a color of \(n\) divides \(A(n-1)\). We use this
restriction even for primes which do not divide \(n\).

## A bound for collisions of two residues

Assume \(X\) sufficiently large depending only on \(h\). Set
\(W=L^{10h+20}\). For \(2\le Y\le X\) let \(\mathcal M\)
consist of all positive integers supported on primes of \(T\)
through \(2Y\). The weights \(1/m\) have total mass \(R=R_T(2Y)\).
For every prime \(s>W\) we claim
\[
 \sum_{\substack{m,a\in\mathcal M\\m\ne a,\ m\equiv a\bmod s}}
             \frac1{ma}
 \ll \frac{R^2 L+R(\log s)^2}{s}.                              \tag{4}
\]

First consider pairs where one member, say \(m\), has a prime
factor \(v>s^2\). Write \(m=uv\), so \(u\in\mathcal M\).
If \(s\mid u\), its mass is at most \(R/s\), and the sum of
\(1/v\) over primes through \(2Y\) is \(O(L)\). Otherwise \(v\)
is restricted to one residue class modulo \(s\). Its reciprocal
sum over \(s^2<v\le2Y\) is \(O(L/s)\). For clarity, the zero
class gives nothing. In a dyadic interval \((z,2z]\) starting
at \(z\ge s^2\), sieve the progression parameter in an interval
of length \(\le 2z/s\) by one forbidden class for each prime
through \((z/s)^{1/5}\) except \(s\). The [one-class sieve](sieve.md)
gives \(O(z/(s\log z))\) primes, since \(\log(z/s)\ge(\log z)/2\).
Omitting \(s\) costs at most two by averaging its forbidden class.
Sum the dyadic bounds. This proves the first contribution after
summing over \(a\) and allowing both orientations.

Otherwise take \(m>a\). Then \(m>s\) and all its prime factors
are at most \(s^2\). For fixed \(a\), even ignoring the support,
the mass of \(s<m\le s^{4\log s}\) in its class is
\(O((\log s)^2/s)\) by the harmonic sum. Above that cutoff take
\(\eta=1/(2\log s)\). The mass of all such smooth numbers is at most
\[
        s^{-2}\prod_{p\le s^2}(1-p^{-1+\eta})^{-1}
               \ll s^{-2}\log s .
\]
Indeed the logarithm of the product differs from the one at
exponent 1 by \(O(1)\), since
\(p^\eta-1\le(e-1)\log p/(2\log s)\) and the higher powers
are absolutely bounded for \(\eta\le1/4\). This proves (4).

## Many simultaneous restrictions on the largest prime

Fix \(b\) and \(T\) as above, held constant as \(q\) ranges over
primes of \([Y,2Y)\). Include all such primes in upper bounds.
Let \(F(q)\) be the sum of \(1/m\) over \(m\in\mathcal M\)
satisfying (3) for \(s\in T,\ s\le 2Y\).
Set \(B=R_T(W)\). For any integer \(1\le k\le K=\lceil 4\log L\rceil\)
put \(Z=Y^{1/(512k)}\). We will prove
\[
 \sum_{\substack{Y\le q<2Y\\q\ {\rm prime}}}\frac{F(q)^k}{q}
 \ \le\ \frac{\big(C_h B
        \exp(D_T(2Y)-D_T(Z))\big)^k}{\log Y}.                   \tag{5}
\]
Constants are independent of \(k,X,T,b\).

The \(m\)'s with no prime factor above \(W\) cost at most \(B\).
For the others at a prime \(q\), denote the total allowed mass by
\(U\). When \(U\ge1\), draw \(k\) of these \(m_i\)'s independently
with probabilities \(1/(U m_i)\). With probability at least \(1/2\)
they are distinct and satisfy
\[
 \sum_{s>W,\ s\ {\rm prime}}\frac{1}{s}
  \left(\sum_i {\bf1}_{s\mid m_i}
      +\sum_{i<j}{\bf1}_{s\mid m_i-m_j}\right)\le1 .           \tag{6}
\]
Indeed the probability of a repetition is \(O(k^2/W)\) since
each \(m_i>W\). In the second sum temporarily count only unequal
pairs. The expectation of this modified left side is
\[
 \ll \sum_{s>W}
 \frac{kR+k^2(R^2L+R(\log s)^2)}{s^2}=o(1)
\]
by (4), the mass bound \(R/s\) for multiples of \(s\), and
\(R\ll_h L^h\). This proves the probability assertion by Markov's
inequality, uniformly even for restricted sets of mass at least 1.

Fix any such good tuple. At a prime \(s\in T,\ W<s\le Z,\ s\nmid b\),
the possible \(q\)'s avoid zero and \(c_s\) distinct nonzero
classes \((bm_i)^{-1}\bmod s\) from invertible \(m_i\).
The deficit \(k-c_s\) is at most the expression in parentheses
in (6). Define \(c_s=0\) at all other primes. Since \(b\) has at
most \(h-1\) prime divisors,
\[
 \sum_s c_s/s\ \ge\
       k(D_T(Z)-D_T(W))-1-kh/W .                               \tag{7}
\]
This also holds when \(Z\le W\).

Here are details ensuring a uniform sieve constant as \(k\) grows.
For primes through \(Y^{1/512}\) forbid \(b_s=1+c_s\) classes
including zero. All \(b_s<s\) since \(W>K+1\).
Use the [second-moment sieve](all-factors.md) with
\(d\le Y^{1/5}\) supported on these primes. The proof there uses
only \(1\le b_s<s\), since each normalized factor has absolute
value at most one. The weighted mean of \(\log d\) in the full
product \(\prod_s(1+b_s/s)\) over this range is at most
\[
          8\log Y/512 +8k\log Z\le (\log Y)/32 .
\]
Thus at least half the weight is retained. The product is
\(\gg (\log Y)\exp(\sum c_s/s)\), by factoring out
\(\prod(1+1/s)\) and bounding the logarithmic error by
\(O(\sum_{s>W}(k+k^2)/s^2)=O(1)\). As the incomplete periods
cost at most \(Y^{4/5}\), the number of possible primes is
\[
             \ll \frac{Y}{\log Y}
                     \exp\big(-k(D_T(Z)-D_T(W))\big)
\]
by (7). The constants cover small \(Y\) too.

For \(U\ge1\), at least \(U^k/2\) of the tuple weight satisfies
(6) with distinct entries. Sum over good tuples first, bounding
their total weight by \(R^k\), and use \(1/q\le1/Y\).
Combining with \(F(q)\le B+U\), the trivial case \(U<1\), and
\(R\ll\exp(D_T(2Y))\), proves (5).

## Summing over colors and scales

Use dyadic \(Y=2^j\le X,\ j\ge1\). Call a class exceptional if
\(D_S(W)>1\). There are \(O_h(1+\log\log L)\) exceptional classes,
and their combined prime reciprocal mass through \(2X\) is
\(O_h((1+\log\log L)\log L)\) by (2).

First fix \(b\), and let \(T_0\) consist of the classes selected
by \(b\), possibly none. Write \(B_0=R_{T_0}(W)\).
For any single class \(S\) of \(q\), take \(T=T_0\cup S\) and
\(k=K\) in (5). The bound for the reciprocal sum over all primes
gives
\[
        \exp(D_T(2Y)-D_T(Z))\ll K
\]
also when \(Z<2\), since then \(\log Y\ll K\). The sum of
\(1/\log Y\) over the dyadic scales is \(O(L)\).
By Hölder's inequality restricted to \(q\in S\), using
\(L^{1/K}=O(1)\) and \(D_S(2X)\ll\log L\),
\[
       \sum_{q\in S,\ q\le X}\frac{F(q)}q
          \ll_h B_0 R_S(W)(\log L)^2 .                          \tag{8}
\]
Here and below \(F(q)\) uses the dyadic block of \(q\).
For all exceptional classes together (8) costs \(O_h(B_0 L)\).

For \(h=1,\ b=1\) and \(S\) the class of a specified base,
one can sharpen (8) to
\[
                   O((1+\log\log L)\log L).
\]
Indeed the dyadic difference estimate in the [proof of (2)](all-factors.md)
gives \(e^{D_S(2Y)}-e^{D_S(Z)}\ll 1+\log K\) when \(Z\ge W\).
Sum the bound \(O(1/j)\) on the blocks from
\(\lfloor\log_2 Z\rfloor\) through \(\lceil\log_2(2Y)\rceil\).
As \(B\ll e^{D_S(W)}\ll_h 1+\log\log L\), the base of the power
in (5) is now \(O(1+\log\log L)\).
When \(Z<W\), use \(F(q)\le R_S(2Y)\ll 2+\log\log(2Y)\)
and \(\log Y<512K\log W\), giving the same bound.
Apply Hölder as above.

For nonexceptional \(S\), fix a dyadic block and put
\[
 \Delta_i(V)=D_V(2Y)-D_V(Y^{1/(512i)}),\qquad
 P_0=B_0\exp(\Delta_K(T_0)).
\]
For each \(S\) choose the largest \(1\le k\le K\) such that
\(\Delta_k(S)\le C\), with \(C\ge1\) an absolute constant large
enough that \(k=1\) always qualifies. Thus the base of the power
on the right of (5) is \(O_h(P_0)\). For a given \(k<K\) there
are \(O(1+\log(k+1))\) such classes since each has
\(\Delta_{k+1}(S)>C\), and the sum of those differences over
all classes is at most \(\log(k+1)+O(1)\).

Split the mass \(F(q)\) according as \(m\) does or does not
have a prime factor from \(S\). The part without one is bounded
by the same function for \(T_0\) alone, omitting all the tests
from \(S\). Sum this once over all primes of the block by (5)
at \(k=1\), at cost \(O_h(P_0/\log Y)\). Here \(S\) is always
disjoint from \(T_0\), by the selection of representatives.

For the part with a factor from \(S\), let \(U_S(q)\) count
its reciprocal mass after also requiring a factor above \(W\).
Terms with all factors at most \(W\) cost at most \(B\ll P_0\)
per prime, and each prime belongs to only one class.
The proof of (5), restricted to these \(m\)'s and \(U_S(q)\ge1\),
gives
\[
 \sum_{\substack{Y\le q<2Y,\ q\ {\rm prime}\\ U_S(q)\ge1}}
       \frac{U_S(q)^k}{q}
 \le\frac{(C_h' P_0)^k}{\log Y}\min(1,D_S(2Y))^k .
\]
In fact the total mass for tuples before sieving is at most
\((R\min(1,D_S(2Y)))^k\), by summing the mass \(R/p\)
of multiples of each \(p\in S\) through \(2Y\). The conditioning
argument for (6) is unchanged.

Take \(M\ge1\) with \(M\ge 2C_h'P_0\) and \(M\ll_h P_0\).
The contribution for \(U_S(q)\le M\), summed over \(q\in S\)
and then over these classes, is \(O_h(P_0/\log Y)\).
For larger values use \(U_S(q)\le U_S(q)^k/M^{k-1}\).
The total contribution of the tails is at most
\[
 \frac{M}{\log Y}
 \left(\sum_{1\le k<K} O(1+\log(k+1))\,2^{-k}
     +2^{-K}\sum_S D_S(2Y)\right)
 \ll_h \frac{P_0}{\log Y},
\]
since the last sum is \(O(L)\). This argument avoids multiplying
a separate unweighted sieve estimate by the number of colors.

Finally sum with weights \(1/b\). Uniformly on each dyadic block
\[
                       \sum_b P_0/b\ll_h L^{h-1}.               \tag{9}
\]
Indeed \(P_0\) factors over the at most \(h-1\) selected classes.
For one representative prime \(v\le X\) with class \(V\), its
factor \(R_V(W)\exp(\Delta_K(V))\) is \(O(1)\) unless
\(D_V(W)>1\) or \(\Delta_K(V)>1\). There are
\(O_h(1+\log\log L+\log K)\) such classes, each with prime mass
\(O(\log L)\) and factor \(O_h((1+\log\log L)K)\).
Their combined weighted contribution is \(o(L)\).
All remaining primes cost \(O(L)\), proving (9) by allowing
ordered choices and dropping the distinctness constraint on
those choices. The same bound holds for \(B_0\le P_0\) alone.

For the exceptional classes of \(q\) use (8) summed with the
\(B_0\) bound. For all others sum (9) divided by \(\log Y\)
over the dyadic blocks. Both totals are \(O_h(L^h)\).
Every selected \(n\) contributes \(1/(bqm)\) in these sums.
Using all supported \(m\), even above the original cutoff, only
increases the upper bound. This completes the argument.

## Scope and checks

The proof actually counts every coprime pair using at most \(h\)
colors among the prime divisors of \(n\), for **any fixed choice**
of a prime divisor of each \(A(p)\). This enlarged count already
contains every odd prime when \(h=1\), so its reciprocal sum has
order at least \(\log\log X\). That lower bound need not apply to
jumps whose final value is a prime power.

For example, partial summation shows that for every \(\epsilon>0\)
\[
 \sum_{\substack{n\ge 16,\ A(n)=A(n-1)+1\\A(n)\ {\rm a\ prime\ power}}}
 \frac1{n(\log\log n)(\log\log\log n)^{1+\epsilon}}<\infty .
\]
Group the terms by \(2^j\le\log\log n<2^{j+1}\), treating bounded
indices separately. Then (1) bounds each group by \(O_\epsilon(j^{-1-\epsilon})\).
For any fixed prime base the denominator can instead be
\(n(\log\log n)^\epsilon\), by the stronger estimate following (8).

This is an informal proof with a self-review. The [Lean theorem](lean-audit.md)
**Lowell.missing_sets** checks the underlying finite inequality
\[
 |T|\sum_{\substack{1\le d\le Y\\d\ {\rm squarefree}}}
         \prod_{p\mid d} b_p/p \ \le\ X+Y^4
\]
for a subset \(T\) of the integers from 0 through \(X-1\)
missing specified sets of \(b_p\) residues at each prime \(p\le Y\),
with \(Y\ge1\). A prime outside the desired support is assigned
the empty set. The dyadic application in (5) uses \(2Y\) for
the counting endpoint and \(\lfloor Y^{1/5}\rfloor\) for the sieve
cutoff. The remaining estimates are outside Lean. In particular the
unbounded moment order in (5) requires the uniform constants in the
sieve and the removal of the small supported numbers before sampling.
The bounds use no conjecture on the distribution of sequence residues
and no numerical screen. There is no novelty or formal verification
claim for (1).
