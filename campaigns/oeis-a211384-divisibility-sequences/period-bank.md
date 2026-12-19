# Further exclusions at bases 2 and 59

Adding [period 43](bridges.md#period-43-for-powers-of-59) gives
84,267 periods for 59. The [two calculations](period43.py) use
the same earlier bank and give an upper fraction of **0.159194131**
after this addition. There are 83,556 minimal periods under divisibility.
The bound for 2 remains 0.134567286.

## Earlier bank

For a prime \(p\) and fixed \(j\), the witnesses here consist of
integers \(t,d,g\) with
\[
    p^t\equiv 1\bmod d,\qquad g>1,\quad g\mid A(d),\quad g\mid A(p^j).
\]
Every exponent \(k\ge j\) divisible by \(t\) is excluded. Indeed
\(g\) would divide both \(A(p^k)\) and \(A(p^k-1)\).
See **Lowell.power_family** in [Proof.lean](Proof.lean).
The order need not be minimal and \(g\) need not be prime.

| \(p\) | \(j\) | Earlier periods | Added | Total | Upper density of exponents left |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 2 | 31 | 2,607 | 47,067 | 49,674 | 0.134567286 |
| 59 | 5 | 4,760 | 79,506 | 84,266 | 0.161492299 |

The last column bounds the fraction of positive integer exponents
surviving necessary conditions. Any fixed initial segment can be set
aside. The first open cases 41 and 13 both survive. The earlier
witnesses remain valid at the larger binary exponent by divisibility.

## Witness checks

The [new file](bridge-orders.csv) uses \(d\le200\,000\,000\) and
\(t\le5\,000\,000\). The [GPU search](order_scan.cu) reduces
Euler's totient of \(d\) by prime division and modular powers.
The [driver](order_scan.py) first screens for a shared small factor
using stored divisibility masks. It tries uncovered small periods
through 200,000 again without the masks. False negatives would only
lose opportunities. The actual selection uses [exact gcds](bridge_periods.py)
from the archived first 50 million terms and reconstructed later
blocks, then [removes redundant rows](period_bank.py).

[check_period_bank.py](check_period_bank.py) can verify the CSV
without the GPU, its factorization data, masks or candidate ledgers.
It squares and multiplies to check every congruence and tests the
divisibility by \(g\) on [the binary term](bridge-records.json)
and [the base-59 term](special.json) as appropriate. For \(A(d)\)
it authenticates the first 500 blocks and regenerates the next
1,500 by segmented factorization and the remainder algorithm. It
checks the block digests and the exact gcds. This uses common earlier
operand and seed data. The base terms and the [earlier period checks](prime-periods.md)
are separate numerical premises.

## Counting

The [first count](density_bank.py) and [second count](check_density_bank.py)
use only the periods. A period divisible by another in the same set may
be dropped. The remaining set sizes are 49,284 and 84,137 respectively.
Use the [earlier CRT decomposition](prime-periods.md#counting-every-selected-period)
with central primes \(2,3,5,7,13,17,19,29,37,43\). For \(M\) the
central part of the LCM of the remaining periods, group \(k\) by
\(m=\gcd(k,M)\). The class weight is \(\varphi(M/m)/M\).
For every period with central part dividing \(m\), forbid divisibility
by the remaining part. Remainder 1 eliminates this class. Seven and
seventeen classes respectively survive this first step.

For the outside primes use only powers of one prime and products
of two distinct primes as remainders. Dropping the other 166 and
100 conditions respectively can only increase the answer. For each
prime \(q\) with a forbidden power take the smallest such \(u=q^a\).
The fraction avoiding all these powers is the product of \((u-1)/u\).
Conditional on this, the indicators that \(q\mid k\) are independent
by CRT, with probabilities
\[
    w_q=\frac{u/q-1}{u-1}
    \quad\text{or}\quad w_q=1/q\ \text{if no power was forbidden}.
\]
Forbid simultaneous occurrences along each of the remaining edges.
We need the probability that no edge occurs.

For four levels, split on a vertex \(v\) maximizing
\(w_v\sum_{q\sim v}w_q\), breaking ties toward smaller primes.
If absent remove it. If present all its neighbors must be absent,
with probability \(\prod_{q\sim v}(1-w_q)\). Delete it and those
neighbors in that branch. Ignore vertices of weight zero.

On the residual simple graph let \(a_{pq}=w_pw_q\) and
\(\mu=\sum_e a_e\). An upper bound by the first two
inclusion-exclusion terms for failures is
\[
 1-\mu+\frac{\mu^2-\sum_e a_e^2}{2}
   +\sum_p w_p(1-w_p)\sum_{\{q,r\}\subseteq N(p)}w_qw_r .
\]
Indeed a sample with \(z\) failed edges contributes
\(1-z+\binom z2\), which majorizes the indicator of \(z=0\).
Disjoint pairs of edges are independent. For adjacent edges the
last sum replaces the repeated probability \(w_p^2\) by \(w_p\).
Cap the result at one.

All estimates use integers. Round the probabilities \(w_q\)
**down** on a grid before splitting. Coupling the indicators by
independent uniform random variables shows that this can only
increase the probability that no edge occurs. Apply the polynomial
bound to these modified probabilities using exact integer arithmetic
before rounding its result up. Round all nonnegative products of
survival probabilities and branch totals up. Combine CRT class
weights exactly. The first program uses grid spacing \(10^{-20}\)
and sums the squares of the neighbor weights and of their sums.
The second uses \(10^{-25}\), enumerates divisors of each period
with a sieve, uses complementary divisors for class weights, and
counts edge intersections by adding each edge against previous ones.
Both give the upper bounds in the table after rounding up to
billionths. This counting argument is informal with computational
checks. The congruence implication is separate from the counting.
