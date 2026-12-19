# How many odd 97-smooth indices can remain?

## Updated bound

Including the [7,362 further mixed progressions](joint-periods.md#adding-the-cutoff-witnesses)
and [period 43](bridges.md#period-43-for-powers-of-59)
reduces the coefficient below to **0.212737751** with the same five
families and first open exponents.

### Before the extra progressions

Among odd composite indices with no prime factor above 97, the
known exception 25 and **five families** remain after the checks.
Their count through \(X\) gives the upper bound
\[
                    J(X)\le 0.227911722\log X+O(1).
\]
Here and below \(J\) counts unit jumps and logarithms are natural.
These are computational results with informal counting arguments.
The implications **Lowell.odd_obstruction**, **Lowell.crossed_divisors**
and **Lowell.power_family** are [verified in Lean](lean-audit.md).

| \(m\) | \(p\) | First open \(k\) in \(mp^k\) | Periods | Upper fraction | Divisor cutoff missed |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 59 | 13 | 84,266 | 0.161492299 | 42,180,533,640 |
| 11 | 73 | 7 | 14,461 | 0.269393250 | 22,803,787,522 |
| 17 | 73 | 12 | 12,729 | 0.191260443 | 16,121,061,316 |
| 23 | 73 | 5 | 13,539 | 0.186013635 | 23,840,323,318 |
| 83 | 59 | 22 | 9,068 | 0.153251019 | 42,180,533,640 |

### Elimination of the \(59\cdot73^k\) row

[Reconstruction](bridges.md) gives
\(A(59\cdot73^4)\equiv24\bmod72\). Therefore 3 divides the term
at **every odd multiple** of \(59\cdot73^4\). At the preceding
even index, the term is divisible by \(A(2)=3\) as well.
Consequently the two terms cannot differ by one. This applies to
every \(k\ge4\), including the entire tail that started at 8.

### Further progressions

Use the [power period calculation](period-bank.md) for the pure
59 row. For the mixed rows, [21,595 witnesses](further-orders.csv)
supplement the earlier files. Each new row supplies \(d\mid mp^{k_0}\),
\(e>1,\ 0\le r<t\), and \(g>1\) with
\[
   p^t\equiv mp^r\equiv1\bmod e,\qquad
   g\mid A(d),\quad g\mid A(e).
\]
Here \(k_0\) is the initial exponent in the table or 8 for the
removed family. It follows that \(k\equiv r\bmod t\) excludes
a unit step at \(mp^k\) for all \(k\ge k_0\).
[Discovery](progression_search.py) used candidate periods up to
500,000, shared small factors and pruning by earlier witnesses.
[Verification](check_progressions.py) checks each congruence and
divisibility separately. The first 50 million terms are used for
the \(e\) operands. Other terms come from the earlier tables and
the [fifth power](fifth-records.json). Of the 21,595 new rows,
3,843 belong to the now-excluded family. The retained initial
exponents fail every listed exclusion. For the three rows with
\(p=73\) the larger initial divisor cutoff follows from the same
argument as below with \(u=73^5,\ v=m\cdot73^4\).

The first CRT calculation uses the shared-prime-power method below.
For the [second calculation](mixed_crt.py), group tests with
\(q=t/\gcd(t,M)>1\) a power of the same prime. Write \(h\) for
the LCM of all their \(g'=\gcd(t,M)\) and \(Q\) for the largest \(q\).
For fixed \(a\bmod h\) write \(k=a+hx\). Since \(M/h\) is coprime
to \(Q\), \(x\bmod Q\) stays uniform after fixing \(k\bmod M\).
When \(g'\mid r-a\), the forbidden residues satisfy
\[
        x\equiv ((r-a)/g')(h/g')^{-1}\pmod q.
\]
Take their union as an explicit set modulo \(Q\). Different prime
groups remain independent by CRT. The program rounds products down
at scale \(10^{26}\), adding one unit of uncertainty per multiplication
to get an upper bound. Factors in \([0,1]\) cannot amplify an earlier
absolute error. The lower and upper endpoints round up to the same
billionth for each row. Both methods give the displayed coefficient
using the unrounded mixed bounds and a rational lower bound on
each logarithm. For each row divide its fraction by \(\log p\)
since the number of exponents through \(X\) is
\(\log X/\log p+O(1)\). The coefficient before eliminating the
\(59\cdot73^k\) row was 0.273795497.

## Earlier six-family bound

The [prime-period refinement](prime-periods.md) now gives
\[
             J(X)\le0.283492\log X+O(1).
\]
It uses the exact fraction from 4760 period tests for pure 59
powers, bounded above by 0.172105834. All five mixed rows stay
unchanged. For comparison, using just the original pure-59 tests
and the [paired computation](special_records.py) with the updated
mixed progression checks gives
\[
             J(X)\le0.284619\log X+O(1).
\]
The prime factors of the odd composite index are at most 97.

* The family \(67\cdot29^k\) disappears. The term at \(29^6\)
  is \(48\bmod312\), so every odd multiple of \(29^6\) has
  a common factor of 3 with its predecessor. The old family started
  at exponent 11.
* For \(83\cdot59^k\) the [three-modulus certificate](three-moduli.md)
  treats \(k=4\). The earlier progressions cover \(5\le k\le21\)
  except 8 and 18. At 8 take \(d=83,e=6718\), both terms even.
  At 18 take \(d=59,e=227399\), both terms divisible by 13.
  Thus this row starts at 22. The actual term at \(83\cdot59^4\)
  is 16 modulo 72, so the common-factor test with 3 leaves this row.
* For the other mixed rows use the newly available values at
  \(11\cdot73^4,17\cdot73^4,23\cdot73^4\).
  [Twenty tests](additional-orders.csv) and
  [558 further exclusions](lift-orders.csv) over the mixed rows
  use the divisibility rule in the baseline argument. A
  [last test](lift-83.csv) uses 467 dividing both \(A(83\cdot59^4)\)
  and \(A(14002)\), excluding \(k\equiv5114\bmod7000\) in the
  83 row. For pure 59 powers include the 48 additional prime periods
  and use the exact CRT count in [prime periods](prime-periods.md).

| \(m\) | \(p\) | First unresolved \(k\) | Tests | Upper fraction | Divisor cutoff missed |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | 59 | 13 | 4760 | 0.172105834 | 42180533640 |
| 11 | 73 | 7 | 9955 | 0.276381 | 2073071592 |
| 17 | 73 | 12 | 6551 | 0.200710 | 2073071592 |
| 23 | 73 | 5 | 9389 | 0.191821 | 2073071592 |
| 59 | 73 | 8 | 9277 | 0.201435 | 1675496218 |
| 83 | 59 | 22 | 6150 | 0.156689 | 42180533640 |

The last column is a limitation of the method. For the displayed first
index \(n=mp^k\) no pair \(d\mid n,e\mid n-1\) with both divisors at
most the indicated \(D\) has a common term factor greater than 1.
[The arithmetic check](special_records.py) factors the predecessor
into a small \(e_0\) and primes above \(D\), and uses the two
largest available powers \(u=p^a,\ v=mp^b\) below the cutoff.
Every eligible index divisor divides \(u\) or \(v\), and every eligible
predecessor divisor divides \(e_0\). Thus one gcd test with
\(A(u)A(v),A(e_0)\) suffices. This obstruction persists on increasing
the exponent by any multiple of \(D!\). No new index divisor at most
\(D\) can appear, and \(p\) has order dividing \(D!\) modulo every
eligible predecessor divisor, which is coprime to \(p\).
Surviving a test does not imply a unit jump.

### Counting shared prime powers in the periods

Use \(M=332640\) on the five mixed rows. For a period \(t\) write
\(g=\gcd(t,M),\ q=t/g\). Each retained test has \(q=1\) or \(q\)
a power of one prime \(\ell\). First condition on \(k\bmod M\).
If this class disagrees with \(r\) modulo \(g\), the test does
nothing. When it agrees, \(q=1\) excludes the class outright.
Otherwise put \(b=v_\ell(M)\). The remaining condition fixes
\(\lfloor k/\ell^b\rfloor\equiv\lfloor r/\ell^b\rfloor\bmod q\).
Indeed \(g\) already contains the full \(\ell^b\), and the other
parts of the period are in \(g\). This also works for \(b=0\).

Within each prime take the union of these forbidden digit classes
modulo the largest \(q\) used there. Different primes are independent
by CRT after fixing the core residue. Multiply the allowed fractions,
sum over core residues and divide by \(M\). [check_lift.py](check_lift.py)
groups the fractions by periods dividing \(M\) and rounds each step
upward at scale \(10^{20}\). Four small complete-period comparisons
check the arithmetic. As below, the coefficient uses these scaled
values before rounding the table for display.

See [check_additional.py](check_additional.py), the [sparse arithmetic
checks](special_records.py) and [reproduction](reproduce.md). The
bound depends on finite term calculations and the original reduction.

## Earlier seven-family estimate

Let \(J(X)\) count odd composite indices \(n\le X\) with no prime
factor above 97 and \(A(n)=A(n-1)+1\) for [A211384](problem.md).
With natural logarithms,
\[
                  J(X)\le 0.395445\log X+O(1).
\]
This is an informal argument with independently checked numerical
inputs. The [seven-family reduction](smooth97.md) already gives
\(O(\log X)\). Here we bound how much of each family can survive.
The additive constant from the periods can be very large. This
estimate does not settle any of the infinite tails.

## Exclusions

For \(n=mp^k,\ k\ge k_0\) in the reduction, use records \((d,e,r,t)\)
with
\[
 d\mid mp^{k_0},\quad p^t\equiv1\bmod e,\quad
 mp^r\equiv1\bmod e,\quad
 0\le r<t,\quad \gcd(A(d),A(e))>1.
\]
Every \(k\equiv r\bmod t\) in the tail is excluded. In fact \(k=r+it\)
with \(i\ge0\), so \(d\mid n,\ e\mid n-1\). The terms have a common
factor by index divisibility. The same reasoning applies if \(d=n\).

For \(m>1\), [mixed_orders.py](mixed_orders.py) searches \(e\le10^6\).
It uses the multiplicative order of \(p\) and a baby-step giant-step
search for the exponent of \(m^{-1}\) modulo \(e\).
[check_mixed_orders.py](check_mixed_orders.py) checks the displayed
conditions directly on all 46,456 [retained records](mixed-orders.csv),
using 21,609 distinct hash-checked term values with the option
**--table**. An omitted order can only weaken the bound.
For \(m=1\) use the previous [base 59 bound](smooth.md#other-prime-powers).

| \(m\) | \(p\) | Progressions | Upper fraction of exponents left |
| ---: | ---: | ---: | ---: |
| 1 | 59 | 4,712 | 0.176701 |
| 11 | 73 | 9,817 | 0.303732 |
| 17 | 73 | 6,415 | 0.216087 |
| 23 | 73 | 9,282 | 0.235290 |
| 59 | 73 | 9,155 | 0.226613 |
| 67 | 29 | 5,713 | 0.274153 |
| 83 | 59 | 6,074 | 0.170761 |

## Counting without assuming independence

Put \(M=55440\). For the mixed rows each retained period either divides
\(M\) or has the form \(h\ell\) with \(h\mid M\) and \(\ell\) a prime
outside \(M\). Fix a class \(a\bmod M\). Discard it if an exclusion
with \(t\mid M\) applies. For every \(t=h\ell\) with
\(a\equiv r\bmod h\), mark \(r\bmod\ell\) as forbidden.
Let \(c_\ell(a)\) be the number of **distinct** marks. The fraction
left is
\[
  \frac1M\sum_{a\ \mathrm{not\ discarded}}
       \prod_\ell\left(1-\frac{c_\ell(a)}{\ell}\right).
\]
This is exact by CRT because the primes indexing the product are
distinct and coprime to \(M\). Each count has period dividing the
LCM of its associated \(h\)'s. The checker groups factors with equal
periods and rounds each multiplication and the final mean upward on a
scale of \(10^{20}\). Two small complete-period enumerations test the
calculation.

For each row a surviving fraction \(D\) gives at most
\(D\log X/\log p+O(1)\) candidates by splitting the exponents into
complete periods and one remainder. Sum over the seven rows, including
the single exception 25 in the constant. The coefficient uses the
unrounded integer bounds from the checker before the table's display
rounding, with \(0.176701\) for base 59 alone. To bound \(\log p\)
from below, write \(p=2^a y\) with \(1\le y<2\). For each of
\(v=2,y\) keep the first twelve terms in
\(\log v=2\sum_{j\ge1,\ j\text{ odd}}((v-1)/(v+1))^j/j\).
These terms and all omitted terms are nonnegative, so rational
arithmetic suffices.
