# A fixed base and many possible cofactors

Take a prime \(r\). Consider all mixed indices \(n\le X\) with
\(A(n)=A(n-1)+1=r^t\) for some positive integer \(t\). Mixed means
at least two distinct prime divisors, as in the [H3 reduction](power-transfer.md).
Write \(q\) for the largest prime divisor and \(m=n/q\). Define
\[
 L=2+\log\log X,\qquad H=\log L,\qquad
 S=\{s\text{ prime}:r\mid A(s)\},\qquad
 D(y)=\sum_{s\in S,\ s\le y}1/s .
\]
List in increasing order the odd \(m>3\) with \(A(m)\) a positive
power of \(r\), writing them as \(m_1,m_2,\ldots\). The list can
be finite or empty. Put
\[
                       C_r=\sum_i\frac1{(i+1)m_i}.
\]
For each fixed \(h\), uniformly in \(r\),
\[
 \boxed{\quad
 \sum_{\substack{n\text{ as above}\\ \omega(n)\le h}}\frac1n
          \ \le\ C_r H + O_h((\log H)^2).\quad}                 \tag{1}
\]
Here \(\omega\) counts distinct prime factors. This includes the
sum over **all semiprimes** with the specified jump and base.
It improves the [general fixed-base bound](jump-mass.md) on these
indices. The cofactor is allowed to grow with \(X\).

There is a stronger form. Even the **union** of the following four
conditions in place of \(\omega(n)\le h\) satisfies (1) for large \(X\).

* \(\omega(n)\le h\).
* \(D(q)\le 10000\log H\).
* \(|\omega(n)-D(q)|>30\sqrt{D(q)\log H}\).
* The sum of \(1/s\) over \(s\le q\) in \(S\) for which \(A(s)\)
  is **not** a power of \(r\) exceeds \(20\log H\).

Thus any extra mass beyond (1) must have a large number of distinct
index factors close to \(D(q)\), and nearly all the reciprocal mass
of \(S\) up to \(q\) must come from prime indices with pure powers.
The proof is informal and uses the [finite missing-set sieve](lean-audit.md#missing_sets)
through the estimates in [jump-mass.md](jump-mass.md).
The [simultaneous cofactor theorem](lean-audit.md#simultaneous_sieve)
verifies the finite bound with one extra class per distinct nonzero
multiplier residue at each selected prime. Include 1 among the
multipliers when using the unit step at the odd prime itself.
The argument makes no
prediction about the actual distribution of the residues of \(A\).

## Numerical consequences

The mixed index \(n\) is odd by the [prime-power reduction](power-transfer.md).
The cofactor \(m>1\) has \(A(m)\mid A(n)\), so its value is a
positive power of \(r\). It cannot be 3 as an index. Indeed at
\(n=3q\), \(q>3\), the base would be 2 since \(A(3)=4\).
The odd predecessor value \(A(q)-1\) forces \(4\nmid q-1\)
since \(A(4)=6\). Then \(q\equiv3\bmod4\), so \(4\mid n-1\),
impossible for the odd predecessor value \(A(n)-1\).
Consequently every cofactor occurs in the list.

Always \(m_i\ge 2i+3\), so \(C_r\) is bounded absolutely.
The [prime and prime-square checks](power-transfer.md#updated-numerical-bounds)
through \(B=1\,500\,000\,000\) give much more.
At most one listed index is at most \(B\), and it must be prime.
Indeed two distinct prime factors through \(B\) cannot have their
terms positive powers of the same prime. Among indices through 19
this follows by the small table, and for larger primes the screen
leaves only first powers, whose strictly increasing values exceed
the earlier ones. A prime square through \(B\) cannot have a term
which is a prime power by the square screen and strict increase
from the term at its prime divisor. This rules out repeated factors.

For \(i\ge2\), \(m_i\ge B+i-1\). With \(H_B=\sum_{a=1}^B1/a\),
\[
 \sum_{i\ge2}\frac1{(i+1)(B+i-1)}
     =\frac{H_B-3/2}{B-2}
     \le\frac{\log B-1/2}{B-2}<0.000000014.
\]
The equality follows by partial fractions. For the last inequality
one can use \(\log B<21.2\), obtained by summing the exponential
series through degree 40 at 21.2. Hence
\[
       C_r<0.100000014,\qquad
       C_r<1/14+0.000000014\quad(r\ne7).
\]
The first contribution \(1/10\) for \(r=7\) comes from \(m=5\).
This agrees with the upper bound and the relaxed example for
[the single cofactor five](fixed-cofactor.md). The example makes
no assertion of attained growth in the true recurrence.

## Restrictions on the largest prime

Index divisibility implies that every prime factor of \(n\)
lies in \(S\), and its term is a positive power of \(r\). For
each \(s\in S\),
\[
                      q\not\equiv1,\qquad mq\not\equiv1\pmod s.
                                                               \tag{2}
\]
Indeed \(q\) is an odd prime with a unit step, and the step at
\(mq\) is also a unit. Neither predecessor term can have factor \(r\).

We recall the bounds used below. As no two \(s<q\) in \(S\)
satisfy \(s\mid q-1\), the [two-residue estimate](all-factors.md)
gives \(D(2X)\le H+O(1)\). The total weight \(1/m\) of integers
supported on \(S\) through \(2Y\), allowing all powers, is
\[
                  R=\prod_{s\in S,\ s\le2Y}(1-1/s)^{-1}
                        \ll e^{D(2Y)}\ll L \qquad(Y\le X).
\]
These estimates have absolute constants. In applying the
[earlier moment proof](jump-mass.md#many-simultaneous-restrictions-on-the-largest-prime)
choose \(r\) as the color whenever possible, use just \(S\), and
take \(b=1,\ W=L^{30}\). Use dyadic intervals \(Y\le q<2Y\),
\(Y=2^j,\ j\ge1\). Thus \(\sum_{Y\le X}1/\log Y\ll L=e^H\)
where this sum runs over the dyadic starts only.

Here is the particular sieve bound needed. For a fixed tuple of
\(k\le H^4+1\) positive multipliers, use primes \(s\in S\) with
\(W<s\le Z=Y^{1/(512k)}\). Suppose their invertible inverses
occupy \(c_s\) classes, with
\(\sum_{W<s\le Z,\ s\in S}(k-c_s)/s\le1\). The primes \(q\) in
the block avoiding those classes have reciprocal mass at most
\[
   \frac{C}{\log Y}\exp\{-k(D(2Y)-C_0\log H)\}.                 \tag{3}
\]
Indeed sieve zero at every prime through \(Y^{1/512}\) in addition
to the \(c_s\) classes. In the product with factors
\(1+(1+c_s)/s\), setting \(c_s=0\) elsewhere, the mean of \(\log d\)
is at most \(8\log Y/512+8k\log Z=(\log Y)/32\).
At least half the weight has \(d\le Y^{1/5}\). The error in the
logarithm from the extra classes is \(O((k+k^2)/W)=o(1)\).
Using the finite missing-set inequality as in (7) of the moment
proof gives the bound with \(D(Z)-D(W)\) in place of
\(D(2Y)-C_0\log H\). The comparison follows from
\(D(W)\le\log\log W+O(1)\) and
\(D(2Y)-D(Z)\le\log(1024k)+O(1)\), by summing over all primes.
The latter also holds when \(Z<2\), by \(\log Y<512k\log 2\).
In particular **\(C_0=8\)** works for all sufficiently large \(X\),
uniformly for this enlarged range of \(k\). An empty sieve interval
causes no difficulty.

## Ranking the small cofactors

For each \(q\) let \(J(q)\) count the distinct cofactors \(m\le H^4\)
giving any mixed jump to a power of \(r\) in range, without
restrictions on \(\omega\). If \(J(q)\ge i\), apply (3) to
1 and \(i\) distinct such cofactors. For \(s>W\) all \(i+1\)
inverses exist and are distinct. There are at most \(H^{4i}\)
choices. By (2) and (3), the total mass \(1/q\) with \(J(q)\ge i\)
and
\[
                  D(q)>H/(i+1)+20\log H
\]
is \(O(H^{-8})\) uniformly for \(1\le i\le H^4\). In fact the
sum over blocks costs at most
\(C H^{4i} e^H e^{-H} H^{-12(i+1)}\).
All other such primes \(q\) belong to \(S\) and have cumulative
mass \(D(q)\) below the displayed threshold, so their combined
mass is at most that threshold.

Ordering the successful cofactors at \(q\) by size, the \(i\)-th
one is at least \(m_i\). Thus the contribution for \(m\le H^4\)
is at most
\[
        \sum_{i\le H^4}\frac1{m_i}
             \left(\frac H{i+1}+O(\log H)\right)
                  \le C_r H+O((\log H)^2),                    \tag{4}
\]
summing only over existing entries. This is where simultaneous
exclusions matter, since treating the cofactors one at a time
would give \(H/2\) in every summand.

## Large cofactors

First discard all \(q\in S\) with \(D(q)\le10000\log H\).
Their total \(1/q\) weight is at most \(10000\log H\).
Write \(F(q)\) for the total \(1/m\) weight in the unrestricted
[earlier estimate (5)](jump-mass.md#many-simultaneous-restrictions-on-the-largest-prime).
It includes every successful cofactor in the present problem.
With \(k=\lceil H\rceil\), the sharpened fixed-base estimate
following (8) there gives
\[
              \sum_{q\le X,\ q\ {\rm prime}} F(q)^k/q
                     \ \ll\ L(C\log H)^k .
\]
To recall the sharpening, for \(Z\ge W\) the two-residue bound
summed over dyadic blocks gives
\(e^{D(2Y)}-e^{D(Z)}\ll1+\log k\).
Thus \(R_S(W)e^{D(2Y)-D(Z)}\ll R_S(W)+1+\log k\ll\log H\),
using \(R_S(W)\ll 2+\log\log W\).
For \(Z<W\), \(F(q)\le R_S(2Y)\ll\log H\) follows from
\(\log Y<512k\log W\). By Hölder and \(L^{1/k}\le e\),
the discarded contribution is \(O((\log H)^2)\).

Now \(D(q)>10000\log H\). Put \(T=D(2Y)\) and note
\(0\le T-D(q)\le1\). All cofactors under consideration satisfy
at least one of the following conditions in their block.

1. \(|\omega(m)-T|\ge20\sqrt{T\log H}\).
2. The mass through \(2Y\) of \(s\in S\) with \(A(s)\) not a
   power of \(r\) is greater than \(20\log H\), and none of
   these primes divides \(m\).

Indeed \(\omega(n)-\omega(m)\) is either 0 or 1. For fixed \(h\)
and sufficiently large \(X\), \(\omega(n)\le h\) also implies
condition 1 in this range.

Over all \(m\) supported on \(S\) through \(2Y\) satisfying either
condition, the total weight is
\[
                            \ll e^T H^{-19}.                  \tag{5}
\]
For the second condition, delete the prohibited primes in the Euler
product. For the first, put \(\lambda=\sqrt{\log H/T}\le1/100\).
For \(v=\lambda,-\lambda\) the weighted sum of
\(\exp(v(\omega(m)-T))\) is
\[
           e^{-vT}\prod_{s\in S,\ s\le2Y}(1+e^v/(s-1))
             \ll \exp((e^v-1-v)T)\le e^{\lambda^2 T}=H .
\]
On the corresponding tail the weight multiplier is at least
\(H^{20}\). This proves (5).

Let \(U(q)\) denote the \(1/m\) mass from the desired jumps with
\(m>H^4\) in these remaining blocks, taking it to be zero for
discarded primes. Where \(U(q)<1/H\) the total contribution is
at most \(D(X)/H=O(1)\). Otherwise draw \(k=\lceil H\rceil\)
independent cofactors with probabilities \(1/(m U(q))\).
The probability of repetition is \(O(k^2 H/H^4)=o(1)\).
For unequal pairs the [collision bound (4)](jump-mass.md#a-bound-for-collisions-of-two-residues)
and the mass bound \(R/s\) for multiples of \(s\) give
\[
 \mathbb E\!\sum_{s>W,\ s\ {\rm prime}}\frac1s
 \left(\sum_i{\bf1}_{s\mid m_i'}
     +\sum_{i<j}{\bf1}_{m_i'\ne m_j',\ s\mid m_i'-m_j'}\right)
 \ll\sum_{s>W}
   \frac{kHR+k^2H^2(R^2L+R(\log s)^2)}{s^2}=o(1),
\]
where the draws are denoted by \(m_i'\). This use of the collision
bound allows any restriction of the cofactor set, since its terms
are nonnegative. The estimate follows from \(W=L^{30}, R\ll L\).

At least half the tuple weight \(U(q)^k\) therefore has distinct
entries and total displayed loss at most 1. Such a tuple satisfies
the hypothesis for (3), as an unavailable inverse requires a
multiple of \(s\), and a repeated inverse requires an equal pair of
residues. Sum over these tuples first. Each is drawn from a common
set of total weight bounded by (5) on the block. Equations (2)
and (3) give
\[
 \sum_{\substack{Y\le q<2Y\\U(q)\ge1/H}} \frac{U(q)^k}q
 \ll\frac{(C e^T H^{-19})^k e^{-k(T-8\log H)}}{\log Y}
 \le\frac{(C H^{-11})^k}{\log Y}.
\]
In this sum \(q\) is prime and in range. Using
\(U(q)\le H^{k-1}U(q)^k\) on it and summing the dyadic blocks
costs \(O(H^{k-1}e^H(C H^{-11})^k)=o(1)\). Together with (4)
this proves the stated bound.

The argument is self-reviewed. The asymptotic estimates and
coefficient are outside Lean. In particular (1) still allows
individual mixed jumps, and removing all four restrictions remains
open.
