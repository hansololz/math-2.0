# Odd indices with no prime factor above 101

For [A211384](problem.md), the count of odd composite unit jumps up
to \(X\) supported on primes at most 101 satisfies
\[
              J_{101}(X)\le 0.001949168\,(\log X)^2+O(\log X).
\]
All logarithms are natural. Only \(59^i101^j\) with \(i,j\ge4\)
can contribute at quadratic order. This is an upper bound based on
finite computations. No positive lower bound on jumps is implied.
For comparison see the [97-smooth bound](smooth-count.md).

## The support reduction

If \(d\mid n,\ e\mid n-1\), any common divisor of \(A(d),A(e)\)
greater than one rules out a unit jump. This follows from divisibility
along indices. For odd \(n\) the choice \(e=2\) always works if
\(3\mid A(d)\).

The 49 rows with \(q=0\) in [pairs101.csv](pairs101.csv) certify the
following restrictions using just this test.

1. For every odd prime \(p\le101\) outside \(29,37,59,73,101\),
   some forbidden \(d\) divides \(p^{20}\).
2. For each pair of distinct primes \(p,r\) among the five, other
   than \(59,101\), some forbidden \(d\) divides \((pr)^4\).
3. For each odd prime \(p\le101\) other than 59 or 101, some
   forbidden \(d\) divides \(p(59\cdot101)^4\).

Consequently there is at most one exponent above a fixed bound
unless the index is exactly \(59^i101^j\) with \(i,j\ge4\).
All possibilities outside this family contribute \(O(\log X)\),
since the bounded exponents have only finitely many choices.
The [explicit list for multiples of 101](tail101-results.md)
and the [97-smooth count](smooth-count.md), with the
[additional progressions](joint-periods.md#adding-the-cutoff-witnesses), bound that contribution
by \(0.569276674\log X+O(1)\).

## A sieve in two exponents

Each remaining row gives \(d\mid(59\cdot101)^4\), \(z>1\) with
\(z\mid A(d),A(e)\). It therefore excludes \(59^i101^j\equiv1\bmod e\).
The ten rows with \(q=1\) have
\(59^{2520}\equiv101^{2520}\equiv1\bmod e\).
Together they leave 931392 out of \(2520^2\) pairs.
In particular the tests at \(e=3,4\) require \(i\) odd and \(j\) even.

There are 2233 more tests, grouped by 654 distinct primes \(q>7\).
Each row uses a prime \(\ell=hq+1\) with \(h\mid360\) and
\(e=\ell\) or \(2\ell\). Since the index is odd the two choices
are equivalent. Put \(w=59^i101^j\bmod\ell\).
Fermat's theorem gives \(w^{hq}=1\). Since \(\gcd(h,q)=1\),
the condition \(w=1\) is exactly the conjunction
\(w^q=1,\ w^h=1\).

* The first condition depends only on \(i,j\bmod h\), hence is
  determined by their residues modulo 2520.
* For the second condition the map
  \((i,j)\mapsto (59^h)^i(101^h)^j\bmod\ell\)
  is a homomorphism on \(\mathbb F_q^2\) with image of order \(q\).
  Indeed both generators have order dividing \(q\), at least one
  is nontrivial, and a polynomial of degree \(q\) has at most \(q\)
  roots over a field. The kernel is a line through the origin. Each
  row provides a nonzero vector \((x,y)\) in that line, normalized
  to \((1,0)\) or \((x,1)\).

Fix a surviving pair modulo 2520. For each \(q\), retain the rows with
\(w^q=1\) and count the distinct normalized directions, say \(c_q\).
Different lines meet only at the origin, so the number of residue pairs
left modulo \(q\) is \(q^2\) if \(c_q=0\) and
\[
                    q^2-1-c_q(q-1)
\]
otherwise. Divide by \(q^2\) and multiply these fractions over \(q\)
by CRT. Sum over surviving pairs modulo 2520, then divide by \(2520^2\).
The resulting fraction is at most **0.088734368**. This treats shared
primes in the periods jointly. Multiplying individual exclusion
fractions as though all rows were independent would be unsound.

The region \(i\log59+j\log101\le\log X\) in the nonnegative quadrant
is a triangle of area \((\log X)^2/(2\log59\log101)\). For the fixed
joint period \(L=2520\prod q\), complete \(L\)-by-\(L\) squares contribute
the fraction computed above. The boundary squares contain only
\(O_L(1+\log X)\) lattice points and imposing \(i,j\ge4\) changes
only a strip of similar size. This proves the stated bound using
[lower estimates for the logs](smooth-count.md). The constants in
the error term can be very large.

## Further exclusions from the term at \(59^3\cdot101^2\)

The [paired reconstruction](pair101-records.json) gives a
38,269-bit value at \(d=59^3\cdot101^2=2\,095\,071\,179\).
It is \(44\bmod72\). While this leaves the factor-of-three test
inconclusive, the divisibility \(A(d)\mid A(59^i101^j)\)
for \(i,j\ge4\) gives more lines to exclude.

[more101.csv](more101.csv) supplies 14,589 rows \((q,h,e,z)\)
for 12,366 primes \(5000<q\le400000\). Each \(h\) divides 60,
\(\ell=hq+1\) is prime, \(e=\ell\) or \(2\ell\), and \(z>1\)
divides both \(A(d)\) and \(A(e)\). All indices under consideration
are odd, so divisibility of the predecessor by \(\ell\) suffices
for divisibility by \(e\). The [search](more101.py) uses masks.
[check_more101.py](check_more101.py) checks the primes, divisibilities
and parameters, reading 475 authenticated recurrence blocks for
the \(A(e)\) values in table mode.

Fix \(a=i\bmod60,\ b=j\bmod60\). Only odd \(a\) and even \(b\)
need be considered. For each new \(q\), mark the class active if
at least one of its rows satisfies
\[
                  (59^a101^b)^q\equiv1\bmod\ell .
\]
This is equivalent to \(w^q=1\) since \(h\mid60\). As before, also
requiring \(w^h=1\) excludes a line of \(q\) pairs modulo \(q\),
or the whole plane when both generators are trivial. Either way,
the surviving fraction is at most \((q-1)/q\). Use this just once
per active prime, even if several rows would work. These CRT
variables are independent of each other and of all the preceding
tests since \(q>5000\) and 60 divides 2520.

Multiply the earlier weights in each class by the product of these
fractions, then sum. The maximum multiplier is at most 0.948044555.
Keeping the dependence on \(a,b\) gives the better overall upper
fraction **0.083753304**. [check_more101.py](check_more101.py) uses
upward rounding on a grid of spacing \(10^{-24}\) for the new weights
and the original line calculation. [audit_more101.py](audit_more101.py)
generates active residues by direct multiplication modulo each prime
and repetition from \(h\) to 60. It uses the original exact masses
and rounds up on the finer grid \(10^{-30}\). Both checks give
0.002225313 for the quadratic coefficient. The earlier result using
only primes through 5000 was 0.002357659.

## The term at \(59^4\cdot101\)

At \(m=59^4\cdot101=1\,223\,853\,461\), the
[paired computation](continuation-101.json) gives a 29,929-bit
term and a 6,989-bit step. Its residue is 16 modulo 72.
In particular the factor 3 is absent. The term is divisible by
2, 5, 7, 13, 17 and 431. The last factor is absent at
\(59^3\cdot101^2\).

A [further list](safe101.csv) gives 50,329 distinct primes \(q\)
between 400,331 and 24,999,389 inclusive. In each case
\(\ell=2q+1\) is prime, \(e=\ell\) or \(2\ell\), and a supplied
factor \(z>1\) divides both \(A(m)\) and \(A(e)\). In 223 rows
the witness is 431, for instance \(q=408959,\ e=1635838\).

Every earlier surviving pair has even \(j\). Since \(59^q=1\bmod\ell\)
and \(101^{2q}=1\bmod\ell\), the element \(w=59^i101^j\bmod\ell\)
has \(w^q=1\). Thus \(w=1\) is equivalent to \(w^2=1\). The latter
condition excludes a line modulo \(q\) as above, with nontrivial
generator \(59^2\bmod\ell\). Each of these new primes is coprime
to all earlier periods, so multiply the previous bound 0.083753304
by \(\prod_q(q-1)/q\). This gives an upper fraction **0.082869748**
and the intermediate coefficient 0.002201837.

[safe101.py](safe101.py) checks primality by trial division, the
residues, disjointness and the products. In table mode it also
verifies the smaller operands in 492 authenticated recurrence
blocks. A calculation with upward rounding at scale \(10^{24}\),
two-sided rounding in reverse order at \(10^{30}\) and an exact
integer product give the same displayed bounds. The unreduced
numerator and denominator each have 1,156,084 bits.

## Counting by simultaneous multiplication

Allow every even \(h\mid2520\) in the tests \(e=\ell,2\ell\),
\(\ell=hq+1\) prime. The [small-prime search](orbit101.py)
adds [1,312 rows](orbit101.csv) for \(7<q\le5000\).
The [large-prime search](large_orbits.py) adds
[111,299 rows](large-orbits.csv) for \(q>5000\).
Their index divisors \(d\) belong to
\[
  \{59^4\cdot101,\ 59^3\cdot101^2,\ 59\cdot101^3,\ 101^4\}.
\]
Each new row gives \(z>1\) dividing both \(A(d)\) and \(A(e)\).
The check uses the terms computed earlier at these four indices.

Multiplying both coordinates modulo 2520 by the same unit leaves
every core test unchanged. It also leaves every activation condition
\(w^q=1\) unchanged, since \(w^q\) has order dividing \(h\).
The line modulo \(q\) depends only on the row. We may therefore
count one representative of each orbit with its multiplicity.
By CRT the four local moduli are 8, 9, 5 and 7. This gives 23,562
orbits, of which 1,949 pass the ten core tests, representing the
same 931,392 pairs as before.

For each representative combine **all** rows for each prime \(q\)
before multiplying fractions. For the 664 primes below 5001 use
the exact line count above, with zero survivors if an active
row has both generators trivial. This gives an upper fraction
0.081830986. For larger primes charge \((q-1)/q\) once per
active prime per representative. Across representatives there
are 153,597 distinct active large primes. This calculation includes
the earlier two tables of large primes. The resulting upper
fraction is **0.073360128**, giving the coefficient in the
introduction by the triangle count.

[check_orbits.py](check_orbits.py) verifies primality, congruence
parameters and term divisibilities. Its table mode checks 179,768
distinct term and factor pairs in 500 authenticated blocks in
addition to the four larger inputs. For the local orbits modulo
\(p^k\), separate zero and remove the largest common \(p^j\)
from each nonzero vector. Modulo \(p^{k-j}\) normalize the first
unit coordinate to 1. Each normalized point has multiplicity
\(\varphi(p^{k-j})\), by free multiplication on that coordinate.
The checker counts in decreasing prime order with two-sided
rounding at scale \(10^{30}\). The second calculation enumerates
the local unit actions directly, uses [CUDA](orbit101.cu) with CPU
controls for large-prime activations, and rounds upward at
\(10^{24}\) in increasing prime order. Both give the displayed bounds.

### Limits of the modulus 2520

Suppose both base orders modulo a prospective \(e\) divide 2520.
Then \(e\) divides \(\gcd(59^{2520}-1,101^{2520}-1)\). Its
[checked factorization](cutoff_prime.py) has odd primes

3, 5, 7, 11, 13, 17, 19, 29, 31, 37, 41, 43, 61, 71, 73, 127,
181, 211, 281, 421, 631, 2143, 2521 and 6841.

For odd \(i\) and even \(j\), comparing powers \(59^i\) with
\(101^{-j}\) through one period leaves just 11, 29, 31, 41, 43,
181, 211 and 281 as possible odd predecessor factors from this
list. Each is already excluded by one of the ten tests using that
prime or its double. Also \(4\nmid59^i101^j-1\). Hence the only
remaining choices are 1 and 2, neither useful with the index
divisors below. Enlarging the list with the same order restriction
cannot improve the core.

## A finite cutoff cannot remove the quadratic term

There are a positive proportion of exponent pairs \(i,j\ge4\) at which
**every** crossed-divisor test with
\(d\le6139563658,\ e<P\) fails, where
\[
 P=(59^7\cdot101^{18}-1)/2
 =1488397095715058603690395984875655446489700614509
\]
is prime. Take \(i\equiv7,\ j\equiv18\bmod P!\).
Every \(e<P\) dividing \(59^i101^j-1\) is coprime to 59 and 101,
so its two multiplicative orders divide \(P!\). Therefore \(e\mid2P\)
and \(e\le2\). For \(d<59\cdot101^4=6139563659\), the 19 possible
products \(59^a101^b\), including 1, all divide one of
\[
 101^4,\quad59^5,\quad59^4\cdot101,\quad59^3\cdot101^2,\quad
 59^2\cdot101^3 .
\]
Indeed products of degree at least six exceed the bound. At degree
five the last four displayed products exhaust the allowed choices.
The [check at stage 7](recovered_limit.py) gives term residues
\(8,29,16,44,16\) modulo 72 in that order, using the
[new fifth term](adjacent-3586.json). By divisibility none of
the 19 terms shares a factor with \(A(2)=3\).
This gives at least the proportion \(1/(P!)^2\) for this finite
obstruction. It gives no unit jump.

The [primality certificate](cutoff-prime.json) has an elementary
[integer checker](cutoff_prime.py). At an internal node \(N\)
the certified prime powers \(q^k\mid N-1\) have distinct bases
and product \(F>\sqrt N\). Each comes with an \(a\) satisfying
\(a^{N-1}\equiv1\bmod N\) and
\(\gcd(a^{(N-1)/q}-1,N)=1\).
For any prime \(s\mid N\), the order of \(a\) modulo \(s\) then
divides \(N-1\) but fails to divide \((N-1)/q\), so \(q^k\mid s-1\).
Hence every such \(s\) exceeds \(\sqrt N\) and \(N\) is prime.
The leaves use trial division.

## Checks

* [pairs101.py](pairs101.py) generates the 2292 rows.
  [check_pairs101.py](check_pairs101.py) verifies the support
  divisibilities, primality, line directions and count. With
  `--table` it checked 2299 term residues in 44 authenticated
  blocks through 50 million. The counting uses upward rounding on
  a scale of \(10^{24}\).
* [audit_pairs101.py](audit_pairs101.py) recomputes the directions
  from modular powers, checks the full mass by integer arithmetic
  without intermediate rounding, and verifies the earlier obstruction
  at \((1,6)\) with cutoff 31314844442729. The exact reduced denominator
  of the mass has 6694 bits. The obstruction uses direct terms below
  50 million, authenticated flags at \(59\cdot101^3\) and \(101^4\),
  and the paired value at \(59^5\).

These computations use the stored recurrence data as premises. They
have no Lean verification claim.
