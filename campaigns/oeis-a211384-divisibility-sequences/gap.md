# Bounding a gap before computing either term

Let \(L(n)\) be the LCM used to generate [A211384](problem.md).
This argument gives individual lower bounds for \(A(n)-A(n-1)\)
from terms at indices no larger than half of \(n\), rounded up to
a block boundary. It can apply even when **no** pair of proper divisors
of \(n,n-1\) has terms with a common prime factor.

| \(n\) | Bits of \(L(n)\) | Bits of \(L(n-1)\) | Gcd of the two moduli | Lower bound for the gap |
| ---: | ---: | ---: | ---: | ---: |
| 380,273,043 | 10,681 | 12,327 | 1 | \(2^{1478}\) |
| 451,853,159 | 8,717 | 13,391 | 2 | \(2^{579}\) |

The general implications below are [Lean-verified locally](lean-audit.md).
The numerical bounds use finite computational premises. In particular the
first row rules out a jump where the common-factor test is inconclusive.
In the second row parity alone rules out a unit gap.

## A sharp bound for two multiples

Write \(A(n)=Cx,\ A(n-1)=Dy\) for positive \(C,D\), and suppose
\(Dy\le U\). Put \(Y=\lfloor U/D\rfloor\). Find nonnegative
\(h,v,k,l\) satisfying
\[
 v>0,\quad vk-hl=1,\quad hC\le vD,\quad lD<kC,\quad l\le Y<l+v .
\]
Then
\[
                       Cx-Dy\ \ge\ kC-lD.                       \tag{1}
\]
Indeed \(a=vx-hy\) is positive, since \(vCx>vDy\ge hCy\).
Writing \(b=ky-lx\), the determinant gives \(y=la+vb\), hence \(b\le0\).
Also \(x=ka+hb\), so
\[
 Cx-Dy=a(kC-lD)+b(hC-vD)\ge kC-lD .
\]
The bound is attained by \(x=k,y=l\) among arbitrary nonnegative pairs
with \(Cx>Dy,\ y\le Y\). Actual sequence terms may be much farther apart.

Start with \((h,v)=(0,1)\), \((k,l)=(1,0)\).
While \(l+v\le Y\), replace one vector by their sum, replacing the
first if \((h+k)C\le(v+l)D\) and the second otherwise. This preserves
the determinant and the side inequalities. The pair
\((Y-l,vD-hC)\) decreases lexicographically, so the algorithm terminates.
[gap_bound.py](gap_bound.py) batches identical steps. The independent
checkers only need the displayed inequalities. In Lean these are
**neighbor_exists** and **neighbor_gap**.

## Bounding the previous term

Take \(S=226000000,\ N=451853159\). All proper divisors through \(N\)
are at most \(S\). Each step increases the term by at most its modulus.
If \(M\) bounds all moduli on \(S<i<N\), then for \(S<n\le N\)
\[
 A(n-1)\le A(S)+(n-1-S)M .
\]
This is **interval_moduli**. We use \(M=2^{21500}>A(S)\) and
\((N-S)M<2^{21528}=U\). In **certified_gap** this supplies the upper
bound needed in (1). We take \(C=L(n)\), \(D=L(n-1)\). Alternatively,
when \(C,D\) are coprime a jump must lie in one progression \(C(v+Dt)\)
where \(Cv\equiv1\bmod D\). See **inverse_interval**.

## Checking all 225,853,158 intermediate moduli

Let \(p_1<\cdots<p_s\) be the distinct prime divisors of \(i\). Write
\(a_j=A(i/p_j)\) and
\[
 b_j=\operatorname{lcm}_{r<j} A(i/(p_rp_j)).
\]
The empty LCM is 1. Then
\[
                   L(i)\le\prod_{j=1}^s a_j/b_j .
\]
Indeed it suffices to use the maximal proper divisors \(i/p_j\).
The common part of \(a_j\) and the LCM already accumulated is a multiple
of \(b_j\). The Lean lemmas are **cofactor_modulus** and **shared_lcm**.

For the first bound, round each input index up to the next available
multiple of 100000 and use the recorded bit length for an upper exponent.
For \(j>1\) deduct just the lower exponent of \(A(i/(p_1p_j))\),
using the bit length at the preceding block boundary minus one.
At an index below the first boundary the lower exponent is zero.
If this bound has exponent at least 21500, use the full \(b_j\)
for \(j\ge3\) and deduct its actual bit length minus one instead.
These intersections require only indices at most \(N/10<50000000\).

* [gap_bound.py](gap_bound.py) searches by intervals and prime supports.
  If the smallest prime is at least 41, there are at most five primes
  and the five upper estimates already suffice. Otherwise, after fixing
  the smallest prime, bound the contribution of each possible next prime
  using the right endpoint for numerators and the left for denominators.
  A suffix maximum bounds the contribution at each rank. The smallest
  possible primes bound how many ranks still fit. Beyond 2000 use 2001
  for every remaining factor with no overlap deduction. Any uncertain
  branch includes all multiples of its partial product in the interval.
  This gives 569566 candidate indices before evaluating their first bound.
* [check_gap.c](check_gap.c) and [check_gap.py](check_gap.py) use a
  segmented sieve of **every** index in the stated interval and reverse
  the order of the exact LCM calculations. Both methods identified
  329194 indices for refinement and matched the SHA-256 of the sorted
  list. Every final exponent estimate was below 21500.

The first row uses \(380273043=3\cdot283\cdot447907\) and
\(380273042=2\cdot13789^2\). The second uses
\(451853159=43\cdot47^2\cdot67\cdot71\) and
\(451853158=2\cdot225926579\).
[coprime_gap.py](coprime_gap.py) checks [gap-coprime.json](gap-coprime.json).
[check_gap.py](check_gap.py) checks [gap.json](gap.json).
Without local tables these check the determinant arithmetic, taking
the exact LCM values and the common upper bound as inputs.
See [reproduce.md](reproduce.md) for the full checks.
