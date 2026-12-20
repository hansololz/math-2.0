# Counting extra progressions for the thirteen families

For the [odd 101-smooth indices](smooth101.md) outside
\(59^i101^j,\ i,j\ge4\), use the [thirteen rows](tail101-results.md)
\(n=mp^k,\ k\ge k_0\), together with the isolated index and the
[97-smooth estimate](smooth-count.md). The following is an informal
count using finite computations. All terms in the checks are
numerical premises. No lower bound on the number of jumps follows.

## How the new term helps

The [recovery](adjacent-3017.json) at \(D=29\cdot101^4=3017751629\)
gave \(A(D)\equiv64\bmod72\). This misses the test with factor 3.
Instead \(14243\mid A(D)\). For example \(14243\mid A(616961)\) too,
and
\[
  667\cdot101^{192675}\equiv101^{616960}\equiv1\pmod{616961}.
\]
Consequently the index \(667\cdot101^{192675+616960j}\) is a multiple
of \(D\) and its predecessor is a multiple of 616961 for every integer
\(j\ge0\). Both terms are divisible by 14243. The same reasoning
works for all [twenty records](witnesses14243.csv), thirteen for
\(m=667\) and seven for \(m=24679\). The fields \(r,t\) give
\(k=r+tj\), and the column \(k\) in the file records a representative
used in discovery. The [checker](check14243.py) reads \(A(D)\) and
18 distinct predecessor operands from 16 earlier authenticated
blocks. The [general implication](lean-audit.md#periodic_exclusion) and
[these twenty progressions](lean-audit.md#twenty_progressions)
are verified in Lean. The latter theorem checks the two modular
powers and index divisibility for every row, assuming the two
sequence divisibilities by 14243.

More generally the other files supply \(d\mid mp^{k_0}\),
\(e>1,\ \gcd(A(d),A(e))>1\), with \(mp^r\equiv p^t\equiv1\bmod e\).
Thus **every** \(k\ge k_0\) with \(k\equiv r\bmod t\) is excluded,
even if \(r<k_0\). Minimality of \(t\) is unnecessary.

## Counting a few progressions directly

Start with the 169,826 earlier exclusions. In each row let \(M=332640\).
For every earlier period \(h\), the part \(h/\gcd(h,M)\) is 1 or
a prime power. This is the condition for the earlier [CRT count](mixed_crt.py).
On an added progression \(k=r+tj\) an old forbidden class \(a\bmod h\)
is impossible if \(\gcd(t,h)\nmid a-r\), and otherwise removes one
residue modulo \(h/\gcd(t,h)\) from \(j\). With the new core modulus
\(M/\gcd(t,M)\), the part of the reduced period outside the core
divides \(h/\gcd(h,M)\), by taking prime valuations. This permits
the same exact grouping on each progression. Divide the lower fraction
surviving the earlier tests on the progression by \(t\). Sum these
savings, subtracting \(1/\operatorname{lcm}(t,t')\) for every
compatible pair of new progressions in the row to allow for overlap.

Including the 20 records gives 0.386158755 as an upper coefficient
of \(\log X\) for the thirteen rows. Include also the 54 unused
records of [front101.csv](front101.csv) and the
[five later exclusions](tail101-results.md). With 79 additional
classes [this count](followup_count.py) gives 0.385865758.

## Counting many progressions together

For the larger search retain the 79 and use one of the following sets.

| Range of discovery exponents | Largest allowed \(e\) | Extra records | Before | After |
| --- | ---: | ---: | ---: | ---: |
| 101 to 20,000 | 1,000,000 | [4,668](joint-20000-1000000.csv) | 35,049 | 29,907 |
| 101 to 50,000 | 5,000,000 | [16,838](joint-50000-5000000.csv) | 88,076 | 69,531 |

Before and after count the pairs of a row and an exponent still passing
the specified tests in that range. The larger run starts afresh from
the 79. The [search](mixed_tail.py) uses [direct modular multiplication](tail_front.cu)
on the GPU. Only the positive witnesses enter the proof. The
[checker](joint_bound.py) verifies their modular powers, divisibilities
and common factors on the CPU. It evaluates the original recurrence on
every proper divisor through a million, then reads the additional
predecessor operands from authenticated blocks. It also checks the
representatives against the preceding tests.

Fix a row. Work in a uniform full period of the tests and condition
on the residue \(a\bmod M\) of \(k\). Write \(k=a+Mx\). An earlier
test \(k\equiv s\bmod h\) becomes impossible, automatic or a single
condition on \(x\) modulo a prime power. Group these conditions by
prime, counting the size of each union over the highest power used.
The remaining fractions multiply by CRT. Call the result \(W_a\),
the probability of passing the earlier tests in this residue.

For each new class \(i=(r,t)\) put \(g_i=\gcd(t,M),\ b_i=t/g_i\).
The condition requires \(a\equiv r\bmod g_i\) and then specifies
\(x\) modulo \(b_i\). Form a subset \(U_i\) of those residues \(a\)
with positive lower weight by deleting \(a\equiv s\bmod\gcd(M,h)\)
whenever an earlier test \((s,h)\) satisfies both
\[
 \gcd(b_i,h/\gcd(h,M))>1,\qquad
 r\equiv s\bmod\gcd(t,h).
\]
On the remaining residues the new condition implies avoidance of
every earlier test sharing a prime of \(b_i\). All other earlier
tests are independent of the new condition at fixed \(a\). Hence
the probability of passing all earlier tests and satisfying the
new condition is at least \(W_a/b_i\) there. This includes \(b_i=1\).

Restrict the event for each new test to its \(U_i\). Incompatible
pairs have zero intersection. For compatible pairs the intersection
probability at fixed \(a\in U_i\cap U_j\) is at most
\(1/\operatorname{lcm}(b_i,b_j)\), dropping all earlier tests.
Thus a lower bound on the further fraction excluded is
\[
 \frac1M\left(
  \sum_i\frac{\sum_{a\in U_i}W_a}{b_i}
   -\sum_{i<j\ \mathrm{compatible}}
      \frac{|U_i\cap U_j|}{\operatorname{lcm}(b_i,b_j)}
         \right).
\]
Indeed at any point belonging to \(v\) restricted events,
\(v-\binom v2\) is at most the indicator of \(v>0\).
The program uses bit sets for the \(U_i\).

### Rounding and checks

Compute \(W_a\) rounding down after each multiplication on a grid
of step \(10^{-26}\). Since every factor is in \([0,1]\), the error
is bounded by one grid step per multiplication, including those used
to group factors by common period. Add this error for an upper bound
on the mean. Compare with the independent upward rounding of
[check_lift.py](check_lift.py) and take the smaller upper bound.
For the lower bound on the saving round the individual weights down
again to multiples of \(2^{-26}\). Round savings down and pair costs
up at scale \(10^{26}\) before dividing by \(M\).

For each row divide the resulting upper fraction by a rational lower
bound on \(\log p\), then sum before rounding up to nine places.
Indeed the allowed exponents form a periodic set up to a finite initial
segment, and \(k\le(\log X-\log m)/\log p\). As a control the checker
enumerates the full periods of 300 small systems with seed 211384
and compares the count with the directed bound. The smaller witness
set gives 0.365512106 in the thirteen rows, hence 0.593423828 including
the 97-smooth contribution 0.227911722. See [reproduction instructions](reproduce.md#extra-exponent-progressions).

### Larger set

With the larger file and the 79 initial additions the bound for
the thirteen rows is **0.356538923**. With the earlier 97-smooth
coefficient this gives **0.584450645**. The individual upper fractions
below are rounded up for display.

| \(m\) | \(p\) | Additional classes | Upper fraction |
| ---: | ---: | ---: | ---: |
| 3 | 101 | 2497 | 0.268438435 |
| 11 | 101 | 1279 | 0.102105632 |
| 23 | 101 | 1378 | 0.136562603 |
| 43 | 101 | 980 | 0.112137134 |
| 59 | 101 | 1215 | 0.125624973 |
| 407 | 101 | 957 | 0.084459409 |
| 667 | 101 | 945 | 0.084969667 |
| 1067 | 101 | 1068 | 0.096519389 |
| 10201 | 59 | 1360 | 0.135854320 |
| 24679 | 101 | 1443 | 0.138406516 |
| 103499 | 101 | 1454 | 0.133928853 |
| 149683 | 101 | 1350 | 0.129543651 |
| 205379 | 101 | 991 | 0.079008467 |

## Four further families

Apply the same count to the four mixed rows from the
[97-smooth classification](smooth-count.md). Here the initial
exponents \(k_0\) are 7, 12, 5 and 22 respectively. The discovery
range starts at \(k_0\) and ends at 50,000 inclusive. Use
\(e\le 5\,000\,000\). The [7,344 additional classes](joint97-50000-5000000.csv)
reduce the number of passing exponents across those ranges
from 40,092 to 31,775. In each case the least passing exponent is
unchanged. The [checker](joint97.py) reuses the directed bound above,
with the earlier operand list of [check_progressions.py](check_progressions.py).

| \(m\) | \(p\) | Added | Newly excluded \(k\le100\) | Upper fraction |
| ---: | ---: | ---: | --- | ---: |
| 11 | 73 | 2545 | 10, 26, 27, 38, 54, 61, 83, 94 | 0.247681010 |
| 17 | 73 | 1773 | 24, 40, 100 | 0.174426539 |
| 23 | 73 | 1698 | 8, 17, 18, 68 | 0.173305647 |
| 83 | 59 | 1328 | 52, 58, 64, 94 | 0.142389327 |

Retaining the [pure 59 upper fraction](period-bank.md) of
0.161492299 gives at most **0.213301865** times \(\log X\), up to
a bounded error, for odd 97-smooth composite jumps. Adding the
thirteen rows gives
\[
       \boxed{0.569840788\log X+O(1)}
\]
for odd 101-smooth composite jumps outside \(59^i101^j,\ i,j\ge4\).
The separate two-exponent estimate is unchanged.

## Second arithmetic check

[audit_joint.py](audit_joint.py) assembles the 243,884 rows used for
these two linear estimates from their original files. Of the 80,866
different sequence operands, it reads 80,826 from 456 blocks authenticated
against the earlier hashes. The other 40 come from the earlier numerical
records above 50 million. It checks the required common factor and the
three divisibility or congruence conditions on every row. The pure 59
fraction and the reduction to the families remain separate premises.

The second count groups the old tests by higher prime digits using
[check_lift.py](check_lift.py). It rounds both up and down at scale
\(10^{31}\), orders the core residues by their negatives, builds the
residue sets by geometric sums and uses the full joint period
\(\operatorname{lcm}(M,t,h)\) for each pair. This equals
\(M\operatorname{lcm}(t/\gcd(M,t),h/\gcd(M,h))\) by prime valuations.
An independent logarithm estimate sums the positive series for
\(2\operatorname{arctanh} x\) through degree 53, separating off
\(5\log 2\) for each prime base. The two counts agree in all seventeen
displayed fractions and both summed coefficients. They use the same
underlying sequence terms and the same inclusion-exclusion inequality.

## Adding the cutoff witnesses

The [19 later exclusions](cutoff97.md#results) include 18 mixed rows.
They are additional to the 7,344 above. Taking their union with the
earlier classes gives the following bounds. The column headed
“Added” counts all additions to the original 49,797 mixed rows.

| \(m\) | \(p\) | Added | Upper fraction |
| ---: | ---: | ---: | ---: |
| 11 | 73 | 2551 | 0.247680731 |
| 17 | 73 | 1778 | 0.174425893 |
| 23 | 73 | 1704 | 0.173304449 |
| 83 | 59 | 1329 | 0.142389319 |

Both [joint97.py](joint97.py) and [audit_joint.py](audit_joint.py)
give the same fractions rounded up to nine decimal places. The second
check uses 40,921 distinct operands, including 19 above 50 million.
The new [period 43](bridges.md#period-43-for-powers-of-59) gives
0.159194131 for powers of 59 by [two counts](period43.py).
Dividing the unrounded mixed fraction bounds by lower bounds on
\(\log p\) and adding the contribution of powers of 59 gives
\[
     J_{97}(X)\le 0.212737751\log X+O(1).
\]
The thirteen other rows still contribute at most
\(0.356538923\log X+O(1)\). Thus the number of odd 101-smooth
composite jumps **outside** \(59^i101^j,\ i,j\ge4\) is at most
\[
              0.569276674\log X+O(1).
\]
The quadratic estimate including that family stays unchanged.

## Adding exponent 74

The [new parity test](cutoff97.md#the-exponent-74) adds one class
for \(11\cdot73^k\), namely \(k\equiv74\bmod665304710\).
There are now 2,552 additions for that row and 7,363 across the
four mixed rows. Both counting scripts in extended mode give
0.247680731 for the first row at nine decimal places. The aggregate
upper coefficients remain 0.212737751 and 0.569276674 at the same
precision. The second check used 57,160 rows and 40,922 distinct
operands, including 20 above 50 million.
