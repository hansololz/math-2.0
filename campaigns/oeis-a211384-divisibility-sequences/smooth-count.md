# How many odd 97-smooth indices can remain?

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
