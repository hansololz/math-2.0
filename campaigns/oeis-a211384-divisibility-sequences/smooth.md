# Infinite families of indices

Here \(A\) is [A211384](https://oeis.org/A211384). If \(d\mid n\) and
\(e\mid n-1\), then any common prime divisor of \(A(d),A(e)\) divides
both \(A(n),A(n-1)\). Such terms cannot differ by one.

This uses the same obstruction as the [earlier residue calculation](https://github.com/alchemist2014/left-to-solve-research/blob/b37e4f4504225555c2196c38de7f85013e7d80d0/number/A211384.md).
The calculations here apply it to products and powers of primes, including
indices arbitrarily far beyond the direct search.

See also the [reduction for odd 97-smooth indices](smooth97.md)
and [how far the predecessor cutoff can grow](power-gaps.md).

## The part checked entirely in Lean

[Proof.lean](Proof.lean) proves the following statements in namespace Lowell
for the actual array recurrence. No external table supplies the small cases.

* **crossed_divisors** is the common-divisor obstruction above.
* **power_family** rules out a jump at \(p^k\) whenever
  \(j\le k,\ t\mid k,\ p^t\equiv1\pmod d\) and
  \(\gcd(A(p^j),A(d))>1\). The indices are natural numbers.
  **obstructed_cofactor** gives the divisibility failure used in the
  [odd prime-power step](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H1)
  when \(p\) is prime.
* **initial_families** handles every exponent \(k\ge2\) for bases
  \(3,5,7,11\), with a jump only for \(5^2\). It also excludes every even
  \(k\ge2\) at base 2.
* **odd_obstruction** rules out any odd multiple of \(d\) if \(3\mid A(d)\),
  because \(A(2)=3\). **small_three_blocks** verifies this divisibility
  at \(d=21,27,245,625\).
* **odd_seven_smooth** proves
  \[
    n=3^i5^j7^k>7\quad\Longrightarrow\quad
    \bigl(A(n)=A(n-1)+1\ \longleftrightarrow\ n=25\bigr).
  \]
  The exponents can be zero. The four preceding divisors eliminate the
  cases \(i\ge3,\ j\ge4,\ ijk>0\), as well as every multiple of 21 or
  245. If \(7\) is absent and \(i=2\), then \(4\mid n-1\) and both
  terms are even. The remaining infinite powers of 7 use the preceding
  family lemma. Among the finite checks, 875 uses \(125\mid875\) and
  \(38\mid874\) with both terms even.

## All odd composites with prime factors at most 61, apart from one family

The following stronger result uses **finite numerical premises** from
[verification.csv](verification.csv) and [smooth.csv](smooth.csv).

> For an odd composite \(n\) with no prime factor above 61, a unit jump
> outside \(n=25\) implies \(n=59^k\) with \(k\ge5\).
> In particular the conjecture holds for all odd composites with no
> prime factor above 53.

To see why the finite computation suffices, use the 245 rows
\((d,2,3)\) of the second file as forbidden divisors of odd indices.
Each records \(3\mid A(d)\). For every odd prime at most 61 except
29, 37 and 59 the list includes a pure power of that prime.

In a putative exception form a representative \(m\mid n\) by replacing the
exponents of 29, 37, 59 by their minima with 5, 5, 4, respectively.
Call a prime *free* if its resulting exponent equals its cap, including
equality before truncation. Other exponents cannot vary for this \(m\).
Discard multiples of forbidden divisors, since their multiples are also
forbidden. The pure powers in the list bound every uncapped exponent.

[check_smooth.py](check_smooth.py) enumerates these products by adding one
prime at a time. It checks that the following cases exhaust the 459 surviving
representatives. [smooth.py](smooth.py) finds the certificates by a separate
search in increasing factor order.

| Representatives | Check |
| ---: | --- |
| 445 | No free prime and \(m\le10^8\). Then \(n=m\), covered by the direct scan. |
| 13 | A pair of crossed divisors excludes every represented index. |
| 1 | \(m=59^4\). This represents just \(59^k\), \(k\ge4\). The scan includes \(k=4\). |

For the middle row there is at most one free prime. Set \(p\) to that
prime, or 1 if there is none. For each \(r=0,1\) check a row \((d,e,2)\)
with
\[
   d\mid m,\qquad e\mid mp^r-1,\qquad e\mid p^2-1 .
\]
This handles every \(n=mp^{2u+r}\), \(u\ge0\), since \(d\mid n\) and
\(e\mid n-1\). For example \(5\cdot59^k\), \(k\ge4\), has even term
from \(d=5\cdot59^3\). For even \(k\) its predecessor index is divisible
by 4 and for odd \(k\) by 3. Both \(A(4),A(3)\) are even.
The large numerical obstruction \(3\mid A(7\cdot59^4)\) was checked by
reconstructing the block containing 84821527 and comparing its digest.

## Other prime powers

[families.csv](families.csv) lists 2418 tuples \((p,j,t,d)\) for the
power_family theorem. Of the 908 prime bases at most 7071, 717 have a
certificate with \(t=1\), using \(d=p-1\). Once \(k\ge j\) all exponents
are covered. The thresholds are 2 for 699 bases, 3 for 13 bases, and 4
for five bases. Every smaller \(k\ge2\) satisfies \(p^k\le10^8\) and the
scan supplies the result, including the exception at 25. Another 158 bases
have certificates for some progressions. This leaves 33 bases without a
row in this particular search. The checker needs only modular powering
and exact gcds, regardless of how the rows were located.

[orders.csv](orders.csv) gives additional progressions for \(2^k\)
and \(59^k\). For each base, [orders.py](orders.py) examines indices
\(d\le10^8\) coprime to the base. It computes the multiplicative order
modulo \(d\) from its prime powers. It retains sufficient common-factor
witnesses with order at most 100000, discarding redundant multiples.
[check_orders.py](check_orders.py) checks the congruence and the common
prime directly for every retained row. Minimality of an order is immaterial.

| Base | Threshold \(j\) | Verified rows | Upper density bound for surviving exponents |
| ---: | ---: | ---: | ---: |
| 2 | 26 | 2507 | 0.159708 |
| 59 | 4 | 4712 | 0.176701 |

Here density means the limiting fraction of **exponents** \(k\le K\),
as \(K\to\infty\), that survive the stated periodic exclusions.
The finite initial segment does not affect it. For example the base 59
test excludes every \(k\ge5\) divisible by any of
\(4,5,6,7,9,11,17,19,23,26,31,37,39,41,47\), among others.

For the bound, take the part \(M\) of the least common multiple of the listed
orders supported on \(2,3,5,7,13,17,19,29,37,43\).
Partition the exponents by \(g=\gcd(k,M)\). At a prime \(\ell^h\)
exactly dividing \(M\), the count for valuation \(i<h\) is
\((\ell-1)\ell^{h-i-1}\), and the count at \(h\) is one. In each class,
an order dividing \(g\) forbids the whole class. For an order
\(u q^v\) with \(u\mid g\) and prime \(q\nmid M\), forbid \(q^v\mid k\).
For each such \(q\) the smallest \(v\) suffices. The surviving fractions
\(1-q^{-v}\) multiply by CRT. Ignoring all orders involving more than one
outside prime can only increase the bound. Weighted sums use upward rounding
with denominator \(10^{24}\). All finite inputs are computational evidence,
separate from the formal implication.

## Extension of the power search through 10000

The later [all-exponents.csv](all-exponents.csv) extends the \(t=1\)
test using regenerated terms for indices above 50 million and at most
100 million. In this table \(d=p-1\) throughout. The columns give
\(p\), the first checked exponent \(j\) for which
\(\gcd(A(p^j),A(p-1))>1\), and the exact gcd. These common divisors
range from 2 through 61740. There are **962** distinct prime bases
out of 1229 primes through 10000, with 941 thresholds at 2, 16 at 3,
and five at 4. This includes three extra bases below 7072. For these
962 bases every composite power is covered. The checked scan handles
\(2\le k<j\), while the argument from power_family handles \(k\ge j\).
The earlier list and this one overlap. Their counts must not be added.

[antecedent.py](antecedent.py) performs the extension during a separate
check of the H3 hypotheses, and [check_antecedent.py](check_antecedent.py)
recomputes all the gcds by Euclidean remainders. The 962-base conclusion
uses finite numerical data, unlike the four small odd prime families
verified entirely in Lean.

## Two families specified by the previous index

Two further local proofs in [Proof.lean](Proof.lean) use no outside
numerical data.

* **after_odd_prime** excludes \(n=p+1\) for every odd prime \(p\).
  Both \(A(p-1)\) and \(A(p+1)\) are divisible by 3. The first
  increment is one, so the second cannot be one as well.
* **after_power_two** excludes \(n=2^k+1\) for \(k\ge3\) with \(4\nmid k\).
  For odd \(k\), \(3\mid n\) and \(4\mid n-1\), giving even terms on
  both sides. For \(k\equiv2\bmod4\) we have \(k\ge6\), \(5\mid n\)
  and \(64\mid n-1\). Both \(A(5)\) and \(A(64)\) are multiples of 7.

## What a fixed predecessor cutoff can prove

For **any** integer \(p\ge2\), the following two conditions are equivalent.

1. There are fixed \(D,N\) such that for every \(k>N\) with \(p^k-1\)
   composite there exist \(u\mid p^k\) and \(d\mid p^k-1\), \(d\le D\),
   with \(\gcd(A(u),A(d))>1\).
2. There is a \(j\) with \(\gcd(A(p^j),A(p-1))>1\).

The reverse implication is the family test with \(u=p^j\), \(d=p-1\).
Conversely, take a prime \(s>\max(D,N,2)\) and put \(k=s^2\).
The predecessor is composite, since \(p^s-1\) is a proper divisor
greater than 1. Every positive \(d\le D\) dividing the predecessor
is coprime to \(p\), and so also divides \(p^{\varphi(d)}-1\).
As \(0<\varphi(d)\le d<s\), the exponents have gcd 1. Taking the
gcd of the two powers minus one gives \(d\mid p-1\). Hence the
common factor in condition 1 also divides \(A(p^k)\) and \(A(p-1)\).

In particular \(A(1)=1\) rules out condition 2 for base 2. For
arbitrarily large exponents with composite predecessor every bounded
predecessor divisor test fails even if one can choose **any** divisor of
\(2^k\). This explains why a fixed table and the odd-prime predecessor
rule together cannot finish this family. It says nothing about other
proof methods or about the occurrence of a jump. See **power_cutoff_iff**,
**binary_cutoff** and **square_exponent_barrier** in the
[local Lean audit](lean-audit.md).

For a [growing cutoff](power-gaps.md), the same obstruction occurs for
infinitely many composite predecessors at \(2^k\), even through a
cutoff larger than \(\sqrt{k}\log k\) by an unbounded factor.

## Two surviving powers

The following calculation records the earlier limit. The [updated
tests](#updated-power-tests) below settle the old binary case.

The finite scan and orders settle \(59^k\) for \(2\le k\le12\).
At base 2 they settle \(2\le k\le36\) apart from \(k=31\), which
follows from **after_odd_prime** since \(2^{31}-1=2147483647\) is prime.

The next powers resist the entire crossed-divisor test with both
divisors bounded by \(10^8\). In fact
\[
 59^{13}-1=58\cdot1809873235795386729241,\qquad
 2^{37}-1=223\cdot616318177.
\]
The factors above \(10^8\) are prime. Thus every available predecessor
divisor divides 58 or 223 respectively. Every available divisor of
the index divides \(59^4\) or \(2^{26}\) respectively. The checked
remainders are
\[
 A(59^4)\bmod A(58)=2063,\quad A(58)=3756,\qquad
 A(2^{26})\bmod A(223)=2175263,\quad A(223)=2510821.
\]
Both gcds equal 1. Index divisibility therefore rules out a common
term factor for *every* available pair. This is a limitation of the
test. Neither index has been shown to be a unit jump.

[check_obstruction.py](check_obstruction.py) checks the two
factorizations and order coverage. For the large prime \(Q\) in
the first product, 23 has order \(Q-1\) modulo every prime divisor
of \(Q\), by modular powers and gcds using the full factorization
of \(Q-1\). That forces each such divisor to be at least \(Q\).
The smaller primes admit trial division. With the option
**--table** the program checks both remainders from the regenerated
data after the H3 pass. Without it the remainders are recorded inputs.

At the higher cutoff \(268500000\) the only change to the two maximal
index divisors is \(2^{26}\) becoming \(2^{28}\).
[cross_wide.py](cross_wide.py) verifies
\(A(2^{28})\bmod A(223)=550733\), still coprime to 2510821.
The same obstruction persists for any cutoff at least 268500000
and strictly below \(2^{29}\), since both large predecessor primes
and \(59^5\) exceed \(2^{29}\).

## Latest power tests

The [additional period witnesses](period-bank.md) give surviving
exponent fractions at most 0.134567286 at 2 and 0.159194131 at 59.
The latter includes [period 43](bridges.md#period-43-for-powers-of-59).
The [reconstructed term](bridges.md) at \(2^{31}\) extends the
crossed-divisor obstruction at exponent 41 through 4,294,967,295.
The two gcds are still one.

## Updated power tests

The [earlier period calculation](prime-periods.md) includes 97 more
prime periods for 2 and 48 for 59. With the three binary witnesses
below the resulting upper fractions of surviving exponents are
0.144332886 for 2 and 0.172105834 for 59.

The [later stream](stream-gcd.csv) and [paired blocks](twin-gcd.csv)
bring the count of prime bases with complete exponent checks to
**2750**. The first available \(p-1\) witness is at exponent 2 for
2711 bases, at 3 for 33 bases and at 4 for 6 bases. The finite
scan covers every smaller exponent at least 2, including the known
exception \(5^2\). See [twin_records.py](twin_records.py) for the
combination with the earlier tables.

With the [additional blocks](continuation-gcd.csv) through 1,703,300,000,
the total increases to **3369**. The first stored witness is at
exponent 2 for 3326 bases, at 3 for 37 and at 4 for 6.
[archive_summary.py](archive_summary.py) checks coverage and the
gcds of the saved residues with the literal prefix.

For binary exponents the first open case is now **41**. The scan
covers \(2\le k\le30\). For \(31\le k\le40\), earlier order
exclusions leave only 31 and 37. The former follows from the
odd-prime predecessor rule since \(2^{31}-1\) is prime. The
[reconstructed witnesses](binary.json) and the [paired terms](special.json)
give three further progressions.

| \(t\) | \(d\mid2^t-1\) | \(\gcd(A(2^{30}),A(d))\) |
| ---: | ---: | ---: |
| 37 | 616318177 | 79 |
| 53 | 441650591 | 150 |
| 73 | 1008839999 | 5 |

Every positive multiple \(k\) of each \(t\) is at least 30, so the
corresponding common divisor forbids a jump at \(2^k\). In the first
case 79 already divides \(A(2^{23})\). In the second,
\(441650591=6361\cdot69431\), and in the third
\(1008839999=439\cdot2298041\). These last two examples require
testing composite predecessor divisors in addition to the individual
prime factors.

The obstruction at **41** is different. We have
\(2^{41}-1=13367\cdot164511353\) with both factors prime.
The terms at both factors are coprime to \(A(2^{30})\).
Consequently no common-factor pair with both divisors at most
\(2147483647\) can work. All eligible index divisors divide \(2^{30}\),
and all eligible predecessor divisors divide one of those two primes.
[binary_witness.py](binary_witness.py) checked the factorizations,
the original order coverage and the term gcds, reconstructing nine
blocks when run with a deadline. For the parallel obstruction at
\(59^{13}\) see [the 97-smooth checks](smooth-count.md#updated-bound).
