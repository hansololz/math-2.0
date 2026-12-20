# The remaining odd multiples of 101

Consider an odd composite \(n\) having a unit jump in [A211384](problem.md).
Suppose \(101\mid n\) and no larger prime divides \(n\). Separate
\(n=59^i101^j,\ i,j\ge4\), treated in the [two-variable analysis](smooth101.md).
Outside this family the following list is necessary.

* \(5\,832\,799\,187=83^3\cdot101^2\).
* One of the 13 rows below, \(n=mp^k\), with the additional periodic
  restrictions in [tails101-orders.csv](tails101-orders.csv),
  [front101.csv](front101.csv), plus the [shared-divisor witnesses](outer-orders.csv)
  and the [first](million-orders.csv), [second](longer-orders.csv)
  and [third](shared-orders.csv) extensions, followed by the
  [joint tests](joint-periods.md).

None of the surviving cases has been shown to give a jump. The
[isolated calculation](singleton.md) excludes 4,989,502,919 by a
factor of 61. See below for the first exponents still passing.

| \(m\) | \(p\) | Initial \(k_0\) | Progressions | First passing \(k\) | Upper fraction |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 101 | 7 | 19458 | 7 | 0.290526416 |
| 11 | 101 | 11 | 11526 | 24 | 0.113309451 |
| 23 | 101 | 11 | 11947 | 16 | 0.146916941 |
| 43 | 101 | 11 | 10074 | 17 | 0.120726474 |
| 59 | 101 | 6 | 12944 | 6 | 0.135002156 |
| 407 | 101 | 4 | 12745 | 4 | 0.090377589 |
| 667 | 101 | 5 | 11854 | 5 | 0.091715291 |
| 1067 | 101 | 8 | 12266 | 8 | 0.104584395 |
| 10201 | 59 | 11 | 11017 | 13 | 0.148339186 |
| 24679 | 101 | 11 | 14419 | 15 | 0.148569757 |
| 103499 | 101 | 6 | 13430 | 6 | 0.146466957 |
| 149683 | 101 | 5 | 13337 | 5 | 0.140694033 |
| 205379 | 101 | 11 | 14809 | 18 | 0.085386877 |

These counts and upper fractions describe the first 169,826 classes.
See [the additional joint count](joint-periods.md#larger-set) for
16,917 further classes and the resulting smaller fractions.

## Finite reduction

Use the [97-smooth witnesses](smooth97.csv), the support rows of
[pairs101.csv](pairs101.csv), the [term at \(59\cdot73^4\)](bridges.md)
and [136 further triples](tails101.csv). A triple \((d,e,z)\)
has \(z>1\) dividing both \(A(d)\) and \(A(e)\).
It excludes \(d\mid n,\ e\mid n-1\), since a common divisor greater
than one is impossible at a unit jump. With \(e=2\) this forbids
all odd multiples of \(d\).

For each odd prime through 101 except \(29,37,59,73,101\) there is
such a forbidden pure power. Enumerate up to the exponent immediately
below it. For the five specified primes truncate the actual exponents
to \(5,4,4,4,4\), respectively. Require a positive exponent for 101.
Each resulting representative divides the original index. Discarding
multiples of the forbidden divisors at each multiplication is safe
since those divisors persist. There are **255** representatives left.

* With no truncated exponent at its cap there are 219 fixed indices.
  All at most 1,074,000,000 are settled by the original scan. This
  includes the prime 101, which is outside the question. Of the 25
  larger indices, the triples exclude 23 directly. The other two,
  4,989,502,919 and 5,832,799,187, have predecessors twice the primes
  2,494,751,459 and 2,916,399,593 respectively.
* The only representative with multiple caps is \((59\cdot101)^4\).
* For the remaining 35 representatives \(v\) with a single cap at
  \(p\), write \(n=vp^a,\ a\ge0\). In 21 cases both parities
  \(b=0,1\) have a triple with \(d\mid v,\ e\mid vp^b-1,\ e\mid p^2-1\).
  This excludes every \(a\equiv b\bmod2\). For the 14 remaining
  rows, 56 early exponents in total are covered by the original
  scan or individual triples. The row \(1587\cdot101^k,\ k\ge5\)
  disappears because \(529\cdot101^3=545\,029\,229\) divides each
  index and its [term](extra101.json) is divisible by 3.

[tails101.py](tails101.py) finds witnesses. [check_tails101.py](check_tails101.py)
enumerates independently, checks the counts and tests the two prime
factors of the predecessors by trial division. Its table mode also
checks the triples using 116 terms in 36 earlier blocks and the
larger operands in [extra101.json](extra101.json).
[extra101.py](extra101.py) regenerated the 18 additional values
from recurrence blocks and checked their hashes against the scans.

## Periodic exclusions

For each remaining row [the search](tails101_orders.py) supplies
progressions \(k\equiv a\bmod t\), with \(0\le a<t\), satisfying
\[
 d\mid mp^{k_0},\quad 1<e\le100000,\quad
 p^t\equiv mp^a\equiv1\bmod e,\quad \gcd(A(d),A(e))>1.
\]
Thus every exponent at least \(k_0\) in that progression is excluded.
[The checker](check_tails101_orders.py) verifies all 15,157
progressions. It uses the literal recurrence through 100,000 and
the larger archived terms, including the [paired reconstruction](pair101-records.json).
No completeness assumption on the search is needed.

Of the 191 exponents still passing from \(k_0\) through 100 across
the 13 rows, [83 further witnesses](front101.csv) exclude 83.
Each row has \(d\mid mp^{k_0},\ e\mid mp^k-1,\ p^t\equiv1\bmod e\)
and \(g>1\) dividing \(A(d),A(e)\). Thus it excludes all exponents
at least \(k_0\) congruent to \(k\bmod t\).
For example \(43\cdot101^{11}-1\) is divisible by 304571, and
4 divides both \(A(304571)\) and \(A(101^4)\). Also
\(24679\cdot101^{13}-1\) is divisible by 30878 and both corresponding
terms are even. The first passing exponents in these rows rise
from 11 to 17 and from 13 to 15.

[check_front.py](check_front.py) checks the 83 additional witnesses.
The first passing exponents use every exclusion. For counting, take
the 15,157 original progressions and the 29 rows marked `use=1`,
selected so the conditional count below applies. Retaining only
these gives an initial linear coefficient of 0.428214784 for the 13
rows. Dropping the other 54 only enlarges this bound.

The new shared divisor below adds [49 progressions](outer-orders.csv)
for the 149683 row using predecessor divisors through 100,000. This
gives the intermediate coefficient 0.427953286. Searching through
1,000,000 then gave [80,163 more](million-orders.csv) across the
13 rows, bringing the table to **95,398** progressions. Each
witness uses an index divisor already present at the row's initial
exponent. [million_orders.py](million_orders.py) independently
recomputes the terms through one million by updating the LCM at
all proper multiples, tests every added gcd and congruence and
runs the two counts below. Larger divisor terms are numerical
inputs. None of these extra progressions removes another one
of the 108 cases through exponent 100.

The [two new shared terms](bridges.md#two-more-index-divisors)
allow a further extension. [longer_orders.py](longer_orders.py)
retains [74,421 progressions](longer-orders.csv), including 13,242
using \(23\cdot101^4\). It adds [seven more](shared-orders.csv)
using \(43\cdot59\cdot101^3\). For example the latter index
divides \(149683\cdot101^5\), and its term shares a nontrivial
factor with \(A(82457)\). Since \(101^{7496}\equiv1\bmod82457\)
and \(149683\cdot101^{5361}\equiv1\bmod82457\), this excludes
all exponents \(5361\bmod7496\) in that row. The table above uses
**169,826** progressions. The additional checks reach predecessor
divisors of ten million, restricting the search above two million
to periods at most 50,000. Only positive exclusions are used.
The checker verifies both congruences and all new gcds, reading
78 authenticated blocks. None removes another of the 106 cases
left after the two larger exclusions below.

Use the [conditional count](smooth-count.md) with modulus 332640.
For each period \(t\), put \(g=\gcd(t,332640)\). The quotient
\(t/g\) is 1 or a prime power. After fixing the core residue,
group the forbidden extra digits by prime, taking their union
at each prime before combining different primes by CRT.
[check_lift.py](check_lift.py) rounds upward at scale \(10^{20}\).
[mixed_crt.py](mixed_crt.py) instead uses affine changes of variables
and rounds in both directions at scale \(10^{26}\). Both methods
give the table after upward rounding to nine places.

A surviving fraction \(D\) contributes at most
\(D\log X/\log p+O(1)\) indices through \(X\). Using rational
lower estimates for the natural logarithms and the bounds before
display rounding, the sum of the 13 coefficients is at most
**0.386159488**. Including [all the 97-smooth cases](smooth-count.md)
gives **0.614071210** as a linear coefficient for odd 101-smooth
composites outside the joint family. The fixed indices affect only
the constant. These are numerical checks and an informal counting
proof. The general divisor implications are [verified in Lean](lean-audit.md).

## How far the divisor tests reach on the early exponents

After the 83 exclusions, 108 cases with \(k_0\le k\le100\) remain.
**Two more are excluded** using larger divisors of \(n-1\).
For the first take
\[
  n=1067\cdot101^{70},\quad d=11\cdot101^4=1144664411,\quad
  e=1410894614=2\cdot705447307.
\]
Then \(d\mid n,\ e\mid n-1\). The
[term at d](eleven101.json) and [term at e](front-tip.json)
have gcd 5387195. The common factor 5 alone excludes the jump.
Since \(101^{352723653}\equiv1\bmod e\), the same argument
excludes every \(1067\cdot101^k\) with \(k\ge8\) and
\(k\equiv70\bmod352723653\). This additional progression leaves
the table's first exponents unchanged and was omitted from the
upper fraction calculation. The [local Lean proof](lean-audit.md)
**tail_progression** verifies the whole progression assuming only
the two divisibilities of sequence terms by 5.

For this \(n\), the smallest cutoff \(C\) allowing a test
\[
 d'\mid n,\quad e'\mid n-1,\quad 1<d',e'\le C,\quad
 \gcd(A(d'),A(e'))>1
\]
is **1,410,894,614**. For each of the other **107** cases, including
all 13 first exponents in the table, every such test with
\(C\le1\,458\,200\,000\) fails. These are finite computations.
The second exclusion below requires a larger cutoff.

Here is the completeness check in [front_limit.py](front_limit.py).

1. Factor each \(mp^k\) using the primes through 101, checking that
   division leaves 1. For \(mp^k-1\), remove every copy of each prime
   in the [candidate list](front-limit.json). The product of the
   108 residual integers has 38627 bits.
2. Sieve all 72,746,024 primes through 1,458,200,000 in segments.
   For each batch of at most 2048 primes check that its product is
   coprime to the residual product. Therefore all prime factors usable
   below the cutoff have been found, with their multiplicities.
3. Enumerate the divisors up to the cutoff. Keep only the maximal ones
   under divisibility on each side. This suffices since a factor shared
   by two terms persists at any two multiples of their indices.
   The 286 pairs give just two nonunit gcds, both for the case above
   and both at the same \(e\). The second uses \(d'=1099331167\)
   and has gcd 156228655.
4. For that case, reducing the cutoff to \(e-1\) can expose proper
   divisors of \(e\). Its only nontrivial proper divisors are 2 and
   705447307, the latter prime by trial division. Both terms are
   coprime to both maximal terms on the \(n\) side. The two maximal
   \(d'\) are below \(e\), giving the stated exact threshold.

The [GPU search](tail_front.py) was used for discovery. The prime sieve
and gcd checks are separate. The saved terms are numerical premises.
See [reproduction](reproduce.md) for block authentication and the
independent arithmetic checks.

## A second exact threshold

Take \(n=23\cdot101^{54},\ e=2138539682=2\cdot1069269841\).
Then \(e\mid n-1\), and for **both**
\(d=23\cdot101^3=23696923\) and \(d=101^4=104060401\) we have
\[
                  \gcd(A(d),A(e))=1640.
\]
The [term at e](front-outer.json) was recovered in an earlier
[binary range](bridges.md) by replaying its 100,000-term block
with [Python integers](replay101.py) against the saved hash.
The congruence \(101^{1069269840}\equiv1\bmod e\) excludes every
\(23\cdot101^{54+1069269840j}\) for \(j\ge0\). This progression
also leaves the table's first exponents unchanged. Its saving is
omitted from the fraction bound.

The minimum sufficient cutoff is **2,138,539,682**. To verify this
and bound the other cases, [outer_limit.py](outer_limit.py) enlarged
the candidate list of predecessor primes by four primes and repeated
the division and product test. The 38,501-bit residual product was
coprime to all 203,280,221 primes through \(2^{32}-1\). Thus the
divisor lists are complete through this endpoint, whether or not the
term at a particular divisor has been computed. For this \(n\),
every divisor on either side below \(e\) is already at most
1,458,200,000. The smaller test ruled them out.

In this first calculation, 62 of the remaining 106 had **no** crossed-divisor
witness through \(2^{32}-1\). For each side, it suffices to compare
the maximal available terms under index divisibility when every
divisor in the claimed range divides some tested index on that
side. The checker verifies these inclusions explicitly. In the
other cases the first unavailable term limits this argument. A
missing term does not imply a jump.

Two smaller index divisors also suffice for the positive tests.
The literal recurrence gives \(A(11)=22\) and
\(A(10201)=3042493721933775234238181379253\).
Their gcds with the terms at 1,410,894,614 and 2,138,539,682
respectively are **11** and **41**. In the [local Lean
audit](lean-audit.md), **periodic_exclusion** gives a general
implication. **eleven_progression** requires only the divisibility
by 11 of the first large term, and **square_progression** uses
the divisibility by 41 of the latter pair of terms. The
[arithmetic checker](outer_limit.py) verifies these inputs.

## The divisor shared by nine cases

For \(m=149683=43\cdot59^2\), every \(m\cdot101^k\) with \(k\ge2\)
is divisible by \(d=1\,526\,916\,283=m\cdot101^2\). The
[term at d](outer-records.json) has 33,402 bits and is \(8\bmod72\).
In particular 3 does not divide it, so the even predecessor alone
cannot settle this family. The gcd with \(A(1646)\) is also 1.

For the reconstruction, apply the [two-seed method](bridges.md)
with the continuous endpoint at 1,458,200,000 and the earlier
1,074,000,000 terms as the available operands. In the 63,100,000
skipped steps, 6,067,846 coarse estimates needed refinement and
27,391 refined bounds met the threshold 32,500. Both orders
gave the same list. The [sum](singleton.md) using 32,233 starting
bits is less than \(2^{33327}\). Starting at 1,521,300,000 with
\(A(1074000000)\) and \(2^{33327}\), the two recurrences meet
at 1,525,032,600. The complete blocks **1,525,100,001 through
1,527,000,000** contain 1,810,176 composite indices. Their minimum
gap has 355 bits. The [checker](outer_bridge.py) verifies the step
at \(d\) using the three proper cofactors and stored predecessor.

Including \(d\), the first extension had 258 maximal pairs of
available terms. All 106 surviving cases failed the test
through **2,124,701,601**. The first missing term for each of the
nine cases in this row was at 2,613,873,637. This term is now
[available](shared-43.json) and congruent to 32 modulo 72.
It does not supply a factor of 3.

## Testing beyond the 32-bit cutoff

For the 62 cases with no missing divisor through \(2^{32}-1\),
[next_limit.py](next_limit.py) tests the next primes through
\(101^5-1=10\,510\,100\,500\). The previous sieve already accounts
for every smaller prime. After removing the known factors of the 62
predecessors, the product of their residuals has 22,148 bits.
Only 8,518,547,003 and 9,511,188,847 among the 273,898,947 additional
primes divide this product. The calculation sieves four disjoint
intervals and checks each batch of primes by a product gcd. Counts
agree with a separate sieve of floor quotients.

Enumerate all divisors through the new limit on both sides using
these primes and the earlier list, including all multiplicities.
The table gives the smallest additional index on either side
above \(2^{32}-1\) and the number of cases where it occurs.
The final row includes cases with a still larger next index.

| First new divisor | Cases |
| ---: | ---: |
| 4,474,597,243 | 14 |
| 5,912,397,094 | 1 |
| 6,139,563,659 | 15 |
| 8,518,547,003 | 1 |
| 9,511,188,847 | 1 |
| 9,694,102,109 | 7 |
| 10,093,858,897 | 6 |
| At least 10,510,100,501 | 34 |

In particular, all 62 tests fail through **4,474,597,242** and
34 fail through **10,510,100,500**. These are lower bounds on
a sufficient cutoff. No new term values are assumed for the extra
interval.

## A third exact threshold

At \(n=3\cdot101^{48}\), take \(e=2\,510\,298\,074\).
The [reconstruction](adjacent-2510.json) gives a 41,638-bit term
\(A(e)\equiv6\bmod72\). Since \(e\mid n-1\) and \(A(3)=4\),
both adjacent terms are even. The [arithmetic checks](recovered_limit.py)
also give
\[
 101^{627574518}\equiv1\bmod e,\qquad
 3\cdot101^{48}\equiv1\bmod e.
\]
Consequently **no exponent** \(48+627574518j\), for \(j\ge0\),
gives a unit jump in the \(m=3,\ p=101\) row.
The period is the exact order, by testing division by each prime
factor of \(627574518=2\cdot3^2\cdot4663\cdot7477\).
Removing this extra progression is unnecessary for the upper
fraction in the table.

The threshold **2,510,298,074** is minimal for the two-divisor
test. The complete divisor lists below it have a single maximal
divisor \(312181203=3\cdot101^4\) on the index side. On the
predecessor side the nontrivial possibilities are 2 and
1,255,149,037. Their terms are each coprime to the one at
312,181,203. At \(e\) itself the gcd becomes 2. This checks
minimality using the earlier complete prime sieve, with no
assumption that the candidate index is within the continuous scan.

## A fourth exact threshold

For \(n=101^2\cdot59^{55}\) the first successful cutoff is
\(e=2\,124\,701\,602\). The [term](adjacent-2124.json) there
has 38,405 bits and is a multiple of 17. Already \(A(59)=3757\)
is a multiple of 17. As
\[
      101^2\cdot59^{55}\equiv59^{53117540}\equiv1\bmod e,
\]
the terms at \(101^2\cdot59^{55+53117540j}\) and its predecessor
are both divisible by 17 for every \(j\ge0\).
The [checker](recovered_limit.py) divides the period
\(2^2\cdot5\cdot7\cdot19^2\cdot1051\) by each of its distinct
prime factors in turn and verifies that none of the quotients
is a period.

Below \(e\) the maximal divisors of \(n\) within range are
714,924,299, 1,223,853,461 and 2,095,071,179. For \(n-1\)
they are 862 and 1,062,350,801. All six crossed gcds equal 1.
At \(e\) the three gcds are respectively 17, 68 and 68.
This establishes minimality for the same test as above.

## A fifth exact threshold

For \(n=101^2\cdot59^{75}\) take \(e=2\,322\,682\,889\).
The [reconstructed term](shared-2322.json) is divisible by 17.
This gives
\[
  101^2\cdot59^{75}\equiv59^{1161341444}\equiv1\bmod e,\qquad
  17\mid A(59),\quad17\mid A(e).
\]
Thus all exponents \(75+1161341444j,\ j\ge0\) are excluded.
The [checker](recovered_limit.py) verifies the exact order by
testing both prime factors of \(1161341444=4\cdot290335361\).
The same three maximal index divisors as for exponent 55 have
terms coprime to \(A(2)\), which is the only nontrivial predecessor
divisor term below \(e\). Each gcd with \(A(e)\) is 17.
The smallest sufficient cutoff is therefore **2,322,682,889**.

For the last three thresholds the [Lean audit](lean-audit.md)
checks the implications **three_progression**, **seventeen_progression**
and **seventeen_prime_progression**. Each assumes the indicated
divisibility of the large term. The small values and modular powers
are evaluated within Lean. The lower cutoffs are computational
statements about the two-divisor test.

## All 108 cases after reconstruction

The [longer sieve](long_sieve.py) starts with the list checked
through \(2^{32}-1\) by [outer_limit.py](outer_limit.py). It uses
the entire residual product of 38,501 bits for the first band.
The 273,898,947 primes from \(2^{32}\) through \(101^5-1\) yield
only 5,888,910,889, 7,489,473,139, 8,518,547,003 and 9,511,188,847
as divisors. For the 14 cases with base 59 the residual product
has 4,321 bits. Of the 1,324,000,375 primes from \(101^5\) through
\(59^6-1\), only 20,911,900,673 divides this product. The segmented
GPU and CPU calculations agree, including the checks by product gcd.
The counts also agree with an independent prime-counting algorithm.

Using these factors, enumerate the two divisor lists in each case.
Within each side replace available divisors by the maximal available
ones under divisibility. A smaller divisor of one of these has a
term dividing its term. Hence when all tested gcds equal 1, this
rules out success below the first uncovered divisor on either side.
The [updated calculation](recovered_limit.py) makes 266 maximal
comparisons across the 108 cases. Five cases give the thresholds
above. For the other **103** the table gives the first uncovered
divisor, or the end of the sieve plus one when none is missing.

| First uncovered index or lower bound | Cases |
| ---: | ---: |
| 3,850,234,837 | 13 |
| 4,107,063,943 | 1 |
| 4,474,597,243 | 14 |
| 5,912,397,094 | 1 |
| 6,139,563,659 | 15 |
| 7,489,473,139 | 1 |
| 8,518,547,003 | 1 |
| 9,511,188,847 | 1 |
| 9,694,102,109 | 7 |
| 10,093,858,897 | 6 |
| At least 10,510,100,501, base 101 | 31 |
| 20,911,900,673 | 1 |
| At least 42,180,533,641, base 59 | 11 |

The [two later operands](bridges.md#two-divisors-above-35-billion)
were coprime. With these included, the test fails through
3,850,234,836 in all 103 remaining cases, through 4,474,597,242
in 89 cases and through 10,510,100,500 in 43 cases. The first
unknown is the index divisor \(37\cdot101^4=3\,850\,234\,837\),
needed for 13 tests, including \(407\cdot101^4\).
For \(667\cdot101^{51}\) the next missing divisor is now twice
2,956,198,547. The table gives no positive evidence for a unit jump.
