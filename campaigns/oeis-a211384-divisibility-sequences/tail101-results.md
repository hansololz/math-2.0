# The remaining odd multiples of 101

Consider an odd composite \(n\) having a unit jump in [A211384](problem.md).
Suppose \(101\mid n\) and no larger prime divides \(n\). Separate
\(n=59^i101^j,\ i,j\ge4\), treated in the [two-variable analysis](smooth101.md).
Outside this family the following list is necessary.

* \(4\,989\,502\,919=71\cdot83^2\cdot101^2\) or
  \(5\,832\,799\,187=83^3\cdot101^2\).
* One of the 13 rows below, \(n=mp^k\), with the additional periodic
  restrictions in [tails101-orders.csv](tails101-orders.csv).

None of the surviving cases has been shown to give a jump. The two
individual predecessors are twice the primes 2,494,751,459 and
2,916,399,593, respectively. The only nontrivial predecessor divisor
below the corresponding prime is 2.

| \(m\) | \(p\) | Initial \(k_0\) | Progressions | First passing \(k\) | Upper fraction |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 3 | 101 | 7 | 1738 | 7 | 0.320818782 |
| 11 | 101 | 11 | 1008 | 24 | 0.128904334 |
| 23 | 101 | 11 | 1054 | 16 | 0.162215306 |
| 43 | 101 | 11 | 907 | 11 | 0.132143429 |
| 59 | 101 | 6 | 1159 | 6 | 0.149060907 |
| 407 | 101 | 4 | 1146 | 4 | 0.100205818 |
| 667 | 101 | 5 | 1080 | 5 | 0.101971112 |
| 1067 | 101 | 8 | 1106 | 8 | 0.115546074 |
| 10201 | 59 | 11 | 996 | 13 | 0.164845103 |
| 24679 | 101 | 11 | 1312 | 13 | 0.164224673 |
| 103499 | 101 | 6 | 1182 | 6 | 0.162478137 |
| 149683 | 101 | 5 | 1129 | 5 | 0.158097329 |
| 205379 | 101 | 11 | 1340 | 18 | 0.096722465 |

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
  larger indices, the triples exclude 23 directly, leaving the two
  displayed above.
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
**0.428800647**. Including [all the 97-smooth cases](smooth-count.md)
gives **0.656712369** as a linear coefficient for odd 101-smooth
composites outside the joint family. The fixed indices affect only
the constant. These are numerical checks and an informal counting
proof. The general divisor implications are [verified in Lean](lean-audit.md).
