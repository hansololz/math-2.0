# The remaining odd multiples of 101

Consider an odd composite \(n\) having a unit jump in [A211384](problem.md).
Suppose \(101\mid n\) and no larger prime divides \(n\). Separate
\(n=59^i101^j,\ i,j\ge4\), treated in the [two-variable analysis](smooth101.md).
Outside this family the following list is necessary.

* \(5\,832\,799\,187=83^3\cdot101^2\).
* One of the 13 rows below, \(n=mp^k\), with the additional periodic
  restrictions in [tails101-orders.csv](tails101-orders.csv),
  [front101.csv](front101.csv), plus the [shared-divisor witnesses](outer-orders.csv)
  and [extended table](million-orders.csv).

None of the surviving cases has been shown to give a jump. The
[isolated calculation](singleton.md) excludes 4,989,502,919 by a
factor of 61. See below for the first exponents still passing.

| \(m\) | \(p\) | Initial \(k_0\) | Progressions | First passing \(k\) | Upper fraction |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 101 | 7 | 10934 | 7 | 0.296205058 |
| 11 | 101 | 11 | 6503 | 24 | 0.116333388 |
| 23 | 101 | 11 | 6667 | 16 | 0.149717409 |
| 43 | 101 | 11 | 5615 | 17 | 0.122782429 |
| 59 | 101 | 6 | 7276 | 6 | 0.137505754 |
| 407 | 101 | 4 | 7186 | 4 | 0.092216509 |
| 667 | 101 | 5 | 6736 | 5 | 0.093642672 |
| 1067 | 101 | 8 | 6972 | 8 | 0.106451612 |
| 10201 | 59 | 11 | 6158 | 13 | 0.151208832 |
| 24679 | 101 | 11 | 8140 | 15 | 0.151500244 |
| 103499 | 101 | 6 | 7536 | 6 | 0.149758742 |
| 149683 | 101 | 5 | 7412 | 5 | 0.143471311 |
| 205379 | 101 | 11 | 8263 | 18 | 0.087521309 |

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
**0.393976853**. Including [all the 97-smooth cases](smooth-count.md)
gives **0.621888575** as a linear coefficient for odd 101-smooth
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

Among the remaining 106 cases, 62 have **no** crossed-divisor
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

Including \(d\), there are 258 maximal pairs of available terms in
the extended divisor test. All 106 surviving cases fail the test
through **2,124,701,601**. The next missing term for each of the
nine cases in this row is at 2,613,873,637. These are limitations of
the divisor argument. They do not decide the jumps.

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
| 4,474,597,243 | 5 |
| 6,139,563,659 | 8 |
| 8,518,547,003 | 1 |
| 9,511,188,847 | 1 |
| 9,694,102,109 | 7 |
| 10,093,858,897 | 6 |
| At least 10,510,100,501 | 34 |

In particular, all 62 tests fail through **4,474,597,242** and
34 fail through **10,510,100,500**. These are lower bounds on
a sufficient cutoff. No new term values are assumed for the extra
interval.
