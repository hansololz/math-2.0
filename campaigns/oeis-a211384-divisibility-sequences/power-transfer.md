# How the prime-power tests extend beyond the table

Write \(A\) for [A211384](https://oeis.org/A211384). At an index \(n\) put
\(x=A(n-1)+1\). The [second reduction](https://github.com/lefttosolve2/open-math-agents/blob/c52913e9ca86b2b5676162851feb4bc34c55d936/reductions/oeis-a211384.R1.H1.R1.lean)
shows that a jump to \(x\) is equivalent to \(A(n/p)\mid x\) for every
prime \(p\mid n\). Thus disproving a jump supplies the existential
conclusion of [H3](problem.md#suggested-starting-step).

These results treat prime-power values of \(x\). That condition matters.
The actual jumps at 10 and 25 have \(x=21,217\), respectively.

## A shorter equivalent form of H3

The local theorem **Lowell.h3_iff** in [Proof.lean](Proof.lean) proves
that the full [H3 statement](problem.md#suggested-starting-step) is
equivalent to the following open assertion.

> For every \(n\ge2\), if \(A(n)=A(n-1)+1\) and \(A(n)\) is a prime
> power, then \(n\) is a prime power.

Here a prime counts as a prime power. To see why no extra assumptions are
needed, suppose a jump to a prime power occurs at an index with distinct
prime factors \(p<q\). The terms at these factors are increasing powers
of the same prime. The small table through 19 excludes every such pair
with \(q\le19\). Thus \(n\ge2q>38\), and neither 15 nor 33 divides
\(n\). The index is odd by **even_not_prime_power**. The term is
composite since \(1<A(p)<A(n)\) and \(A(p)\mid A(n)\). All terms at
divisors of \(n\) divide one prime power, hence form a chain under
divisibility. They are coprime to \(A(n-1)\) because of the jump.
These are exactly the auxiliary H3 hypotheses. Its conclusion is
incompatible with a jump by the cofactor criterion above.

Conversely, failure of H3 supplies every cofactor divisibility, hence
a unit jump to a prime power at a mixed index. The equivalence uses
only Lean-checked small cases. It sharpens the question without
settling either side.

## What fixed divisor tests can miss

Take \(n=5q\), with \(q>5\) prime. A jump to a prime power requires
\(A(5)=7,\ A(q)=7^j,\ A(5q)=7^u\) with \(1<j<u\).
The odd prime jump at \(q\) and the proposed jump at \(5q\) then require
\[
  A(d)\mid 7^j-1\quad(d\mid q-1),\qquad
  A(e)\mid 7^u-1\quad(e\mid5q-1).
\]
For every fixed cutoff \(D\), arbitrarily large primes \(q\) pass
**all** these tests restricted to \(d,e\le D\), simultaneously for
every \(j\) and every even \(u\). Indeed Dirichlet's theorem supplies
arbitrarily large primes \(q\equiv-1\pmod{D!}\). Every tested \(d\)
then divides both \(q+1\) and \(q-1\), hence divides 2. Similarly
every tested \(e\) divides \(5(q+1)-(5q-1)=6\). Now \(A(2)=3\) and
\(A(6)=12\), with \(7\equiv1\pmod3\) and \(7^2\equiv1\pmod{12}\).

This obstruction to a fixed cutoff is Lean-verified as
**seven_fixed_cutoff**. It gives no prime with \(A(q)=7^j\).
The [lower sieve](growing-cutoff.md) extends the obstruction to a
cutoff of \((5q)^{1/16}\) for even \(j\) and \(u\). An
[upper bound](sieve.md) counts candidates satisfying the actual
overlap and coprimality conditions.

## The two finite hypotheses

* \(P(B)\) excludes \(A(q)=r^j\) for primes \(19<q\le B\), prime \(r\)
  and \(j\ge2\).
* \(S(B)\) excludes \(A(p^2)=r^j\) for primes \(p\) with \(p^2\le B\),
  prime \(r\) and \(j\ge2\).

The prime index 97 is a useful control. Its value is \(161^2\), with
\(161=7\cdot23\). Testing for arbitrary perfect powers without checking
the base would discard this bound.

## Transfer

Suppose \(A(n)\) is a prime power. For divisors \(1<d<e\) of \(n\),
both \(A(d),A(e)\) divide \(A(n)\). Strict growth gives
\(A(d)=r^i,\ A(e)=r^j\) with \(0<i<j\), even if \(d\) does not divide
\(e\). If \(e\) is prime then \(P(B)\) implies \(e>B\). For \(e\le19\)
the small table supplies the missing check directly. No \(1<d<e\)
has \(A(d)\mid A(e)\) for those prime indices.

1. Under both tests **every divisor of \(n\) between 2 and \(B\) is
   prime**. Two different prime factors would contradict the previous
   paragraph. A repeated prime \(p\) gives divisors \(p,p^2\), which
   contradict \(S(B)\) when \(p^2\le B\).
2. Consequently, if \(n\le B^2\) has two distinct prime factors, the larger
   one \(q\) exceeds \(B\) and the cofactor \(n/q\) is a prime \(p<B\).
   This leaves a semiprime case.

Now suppose \(n>3\) is odd and composite and \(A(n)=x\) is a power of
two. Since \(3=A(2)\mid A(n-1)\), the exponent must be even.
Since \(A(n-1)\) is odd and \(A(4)=6\), we have \(n\equiv3\bmod4\).
Every prime \(q>3\) dividing \(n\) has \(A(q)\) a power of two greater
than 2. Thus \(A(q-1)=A(q)-1\) is odd. Neither 3 nor 4 divides \(q-1\)
since both \(A(3)\) and \(A(4)\) are even. Hence \(q\equiv11\bmod12\).
Also \(q>B\) by \(P(B)\) and the small table, since \(4=A(3)\mid A(q)\).

* If \(3\mid n\), the prime-power hypothesis on \(x\) alone forces the
  base 2 since \(4\mid A(n)\). Furthermore \(9\nmid n\) since \(A(9)=20\).
  Write \(n=3m\). Then \(m>1\) and \(m\equiv1\bmod4\), whereas every
  prime factor of \(m\) is 3 modulo 4. So \(m\) is composite. Its least
  prime factor exceeds \(B\), whence **\(n>3B^2\)**. In particular
  \(n=3q\) for a prime \(q>3\) is impossible without any numerical test.
* If \(3\nmid n\), choose any prime factor \(p\) of \(n\). Then
  \(p>B\) and \(n/p>1\) is 1 modulo 4. Again this cofactor must be
  composite and its least prime factor exceeds \(B\). Hence **\(n>B^3\)**.
  Repetitions of prime factors cause no exception.

[Proof.lean](Proof.lean) formalizes the transfer with the real array
recurrence, including the small check. The numerical hypotheses for large
\(B\) come from the two Python computations. These are distinct evidence
levels. Neither the semiprime reduction nor the two bounds address
arbitrary non-prime-power candidates.

## How the numerical tests are checked

[scan.py](scan.py) uses a smallest-prime-factor sieve and rounds the previous
term up strictly using the LCM over \(n/p\) for distinct prime divisors.
The values through each block of 100000 entries are saved with a SHA-256
checksum. [confirm.py](confirm.py) factors indices with a segmented sieve,
reads the blocks separately, and checks that the proposed term is divisible
by the LCM and the positive gap does not exceed it. These two inequalities
and the divisibility fix the next term uniquely.

For a small prime divisor of the value, repeated division tests if that
prime accounts for the entire value. For the remaining values, a prime
base above \(2^h\) requires \(hj<\operatorname{bitlength}(x)\).
Every prime exponent dividing \(j\) gives an exact root. [power_sieve.py](power_sieve.py)
uses \(h=10\) and tests necessary modular conditions before exact integer
roots. For a prime \(\ell=1+ke\), an \(e\)-th power raised to \(k\) is
zero or one modulo \(\ell\). The independent pass uses \(h=8\), tries
all required prime exponents without that filter, and checks the inequalities
\(b^e\le x<(b+1)^e\) explicitly. An exact root with an unclassified base
is retained for review. Neither program assumes a large integer is prime
from a probable-prime test.

## Least prime restriction through \(10^{15}\)

Take \(B=100000000\), \(C=10000000\) and suppose an odd mixed index
\(n\le CB\) has a unit jump to a prime power. Here mixed means that
at least two distinct primes divide \(n\). The reduction above gives
\(n=pq\) for primes \(p<B<q\). Now \(p<C\) since \(q>B\).
The case \(p=3\) was excluded without the screen, and \(p=11\) is
impossible because \(A(11)=22\) has two different prime factors.
When \(p>19\), the condition \(P(B)\) forces \(A(p)\) to be prime.
Also \(p\nmid q-1\), since otherwise \(A(p)\) would divide the
consecutive values \(A(q-1),A(q)\).

[least-primes.txt](least-primes.txt) contains **3803** possible smaller
prime indices. It is a necessary list. The corresponding terms are
not claimed to be prime. The list includes the special indices 13 and
19, whose terms are squares. In particular the residual case must satisfy
\[
 p\text{ on the list},\quad q>10^8,\quad p\nmid q-1,\qquad
 A(p)=r^i,\quad A(q)=r^j,\quad 0<i<j
\]
for a single prime \(r\).

Of 664579 prime indices through \(10^7\), [first_factor.py](first_factor.py)
kept all primes at most 19, excluded 450822 indices by a small factor and
209951 by a failed base-2 Fermat congruence. [check_first.py](check_first.py)
generates the primes separately and uses either a proper factor with exact
division or a modular exponentiation by explicit binary squaring. It
matched all 100 blocks. Removing 2, 3 and 11 from the resulting 3806
indices gives the list.

This argument makes no statement about the much larger set of jumps
to values with two or more distinct prime factors.

## Did the H3 assumptions occur in the table?

[H3](problem.md) asks for a failed divisibility under several prior
conditions. Of the 39691710 odd mixed indices from 26 through 100 million
divisible by neither 15 nor 33, exactly 19783 pass the total ordering of
divisor terms by divisibility and the coprimality tests with \(A(n-1)\).
**None** of those has \(A(n-1)+1\) a composite prime power. Thus H3 has
no example with all premises true in that range. This differs from a
check of the actual unit jumps.

[antecedent.py](antecedent.py) first screens by small prime masks. Every
proper-divisor term must be coprime to the predecessor, so an intersection
for \(A(n/p)\) rules out the premise. For primes \(p<q\) dividing \(n\),
the chain requires \(A(p)\mid A(q)\), so any small prime in the first
mask must be present in the second. Here \(p\) is the least prime factor.
The remaining chain check uses successive terms at sorted divisors.
The self term is automatic by index divisibility. In a chain every
proper-divisor term divides the largest, \(A(n/p)\), so just this gcd
suffices. [check_antecedent.py](check_antecedent.py) uses a second index
sieve, compares all pairs, checks all the gcds and applies the separate
integer root checker to every survivor. Both use the verified table and
flags. The tail terms for this check come from the same digest-checked
reconstruction. See [h3.csv](h3.csv) for per-block counts.

## H3 through 268,500,000

In the next 168,500,000 indices, 67,717,470 pass the initial conditions
and 26,952 reach the power test. Together there are **107,409,180** basic
candidates and **46,735** after the chain and gcd tests. None satisfies
all the H3 assumptions. The extension uses [check_wide.py](check_wide.py)
and a second [divisor and power check](shifted.py).

For a separate check, take every index from 2 through 268,500,000
and ask whether \(A(n-1)+1\) is any perfect power, including powers
with composite base. The only indices found were
\[
 3,\ 6,\ 13,\ 19,\ 33,\ 57,\ 65,\ 97,\ 106,\ 115 .
\]
The unfiltered search uses a single GMP perfect-power test per term.
The [hit checker](shifted_records.py) independently enumerates every
power through the last hit. The bases 161 and 209 at 97 and 106
are composite. Perfect powers need not be unit jumps.

## Exponent bounds beyond the scan

The index divisors map injectively into the divisors of the term.
Thus \(A(n)=r^t\), with \(r\) prime, implies \(\tau(n)\le t+1\).
In particular \(t\ge3\) for mixed indices. This uses no finite input.

Stronger finite ranges follow from the number of bits in two terms.
Take \(B=10^8\). Fix \(C,h\) such that \(A(C)^h\le A(B)\).

* **All composites** with \(B<n\le C^2\) and \(A(n)=r^t\) satisfy
  \(t\ge h+1\). The least prime factor \(p\) is at most \(C\), and
  \(A(p)>1\) divides \(r^t\). Thus \(r\le A(p)\le A(C)\) and
  \(r^t>A(B)\ge r^h\).
* **Mixed indices** with \(n\le CB\) and \(A(n)=r^t\) satisfy
  \(t\ge h+2\), using just \(P(B)\) in addition. Take any primes
  \(p<q\) dividing \(n\). We have \(A(p)=r^i,A(q)=r^j\) with
  \(0<i<j<t\). The large factor argument gives \(q>B\).
  Since \(pq\le n\le CB\), we get \(p\le C\). As above
  \(r^j=A(q)>A(B)\ge r^h\). This needs neither the square screen
  nor the list of least primes.

[Proof.lean](Proof.lean) verifies the general implications as
**divisor_injection**, **exponent_count**, **exponent_composite** and
**exponent_mixed**. The theorem **mixed_cofactor_small_exponent**
gives the precise cofactor failure in H3 for a proposed exponent
\(t\le h+1\) and \(n\le CB\), assuming the prime screen and the
comparison of terms. It needs no chain or coprimality assumption.

For a **unit jump** the following minimum exponents apply through each
indicated endpoint, inclusive. The direct check up to \(B\) excludes
jumps to prime powers at all composite indices there. The two jumps at
10 and 25 have values with two distinct prime factors each.

| \(C\) | Bits of \(A(C)\) | \(h\) | Composite endpoint | Min. \(t\) | Mixed endpoint | Min. \(t\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100,000 | 281 | 32 | \(10^{10}\) | 33 | \(10^{13}\) | 34 |
| 1,000,000 | 901 | 10 | \(10^{12}\) | 11 | \(10^{14}\) | 12 |
| 4,100,000 | 1841 | 5 | \(1.681\cdot10^{13}\) | 6 | \(4.1\cdot10^{14}\) | 7 |
| 6,000,000 | 2281 | 4 | \(3.6\cdot10^{13}\) | 5 | \(6\cdot10^{14}\) | 6 |
| 11,000,000 | 3041 | 3 | \(1.21\cdot10^{14}\) | 4 | \(1.1\cdot10^{15}\) | 5 |
| 25,500,000 | 4601 | 2 | \(6.5025\cdot10^{14}\) | 3 | \(2.55\cdot10^{15}\) | 4 |

[exponents.py](exponents.py) checks these comparisons from
[verification.csv](verification.csv). If \(b\) is the bit length at \(C\)
then \(hb\le9216\), while the endpoint at \(B\) has 9217 bits.
Hence \(A(C)^h<2^{hb}\le2^{9216}\le A(B)\). These numerical premises
come from the recurrence computations outside Lean. The bounds say
nothing about jumps to values with several distinct prime factors.

## Updated numerical bounds

The paired recurrence and screens now reach \(B=2\,147\,500\,000\).
The [stream](stream.csv), [paired scan](twin.csv) and
[continuation](continuation.csv) extend
the earlier tables. The checks here concern actual terms at primes and
prime squares, and actual composite jumps. The separate search for
perfect powers of \(A(n-1)+1\) still ends at 268500000.

Under the numerical premises \(P(B), S(B)\), a mixed index with
prime-power value through \(B^2=4\,611\,756\,250\,000\,000\,000\)
must be \(pq\) with primes \(p<B<q\). This applies to possible
counterexamples to H3. The power-of-two restrictions above give
\(n>13\,835\,268\,750\,000\,000\,000\) if \(3\mid n\)
and \(n>9\,903\,746\,546\,875\,000\,000\,000\,000\,000\) otherwise.

[extended_bounds.py](extended_bounds.py) checks the bit comparisons
below. Now \(A(B)\ge 2^{38939}\). Use the same argument as for the
earlier exponent table, with the direct composite-jump check below
\(B\) and \(h\) times the bit length at \(C\) at most 38939.

| \(C\) | Bits | \(h\) | Composite endpoint | Min. \(t\) | Mixed endpoint | Min. \(t\) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 100000 | 281 | 100 | 10000000000 | 101 | 214750000000000 | 102 |
| 1800000 | 1211 | 32 | 3240000000000 | 33 | 3865500000000000 | 34 |
| 7000000 | 2430 | 16 | 49000000000000 | 17 | 15032500000000000 | 18 |
| 17700000 | 3867 | 10 | 313290000000000 | 11 | 38010750000000000 | 12 |
| 49000000 | 6445 | 6 | 2401000000000000 | 7 | 105227500000000000 | 8 |
| 73900000 | 7774 | 5 | 5461210000000000 | 6 | 158700250000000000 | 7 |
| 115500000 | 9719 | 4 | 13340250000000000 | 5 | 248036250000000000 | 6 |
| 206600000 | 12956 | 3 | 42683560000000000 | 4 | 443673500000000000 | 5 |
| 489300000 | 19376 | 2 | 239414490000000000 | 3 | 1050771750000000000 | 4 |

For fixed small prime divisors the [progression growth estimate](ap-record.md)
gives a separate restriction **without an upper endpoint**. If primes
\(p<q\) divide \(n\), \(A(n)=r^t\) and \(A(q)=r^j\), then
\(r^j>A(B)\) by the prime screen. Combining the minimum exponent
from \(r^j\ge2^{38939}\) with the minimum increase gives the following.

| \(p\) | \(r\) | Min. \(j\) | Min. \(t-j\) | Min. \(t\) |
| ---: | ---: | ---: | ---: | ---: |
| 5 | 7 | 13871 | 13 | 13884 |
| 7 | 13 | 10523 | 10 | 10533 |
| 13 | 5 | 16771 | 22 | 16793 |
| 17 | 73 | 6291 | 9 | 6300 |
| 19 | 11 | 11256 | 15 | 11271 |

These restrictions do not decide whether simultaneous prime-power
identities can occur.
