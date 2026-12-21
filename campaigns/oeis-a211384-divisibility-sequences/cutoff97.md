# Testing the first remaining exponents for six families

Consider the five [odd 97-smooth families](smooth-count.md) and
the [binary powers](period-bank.md) in A211384. After the
[joint count](joint-periods.md#four-further-families), keep the
exponents \(k\le100\) from the indicated starts that still pass
the preceding periodic tests. The [enumeration](cutoff97.py)
leaves 70 cases. The binary row is included separately and does
not enter the odd count.

| \(m\) | \(p\) | Start | Cases for \(mp^k\) |
| ---: | ---: | ---: | ---: |
| 1 | 2 | 41 | 4 |
| 1 | 59 | 13 | 7 |
| 11 | 73 | 7 | 17 |
| 17 | 73 | 12 | 17 |
| 23 | 73 | 5 | 19 |
| 83 | 59 | 22 | 6 |

## What is certified

For \(n=mp^k\) call a test successful if there are \(d\mid n\)
and \(e\mid n-1\) with \(\gcd(A(d),A(e))>1\). The cutoff of a
test is \(\max(d,e)\). Success rules out a unit jump at \(n\).
If the record also gives \(p^t\equiv1\bmod e\), the same two
divisors work at **every** \(mp^{k+tj}\) with integer \(j\ge0\).
The [formal implication](lean-audit.md#periodic_exclusion) uses
the common factor and divisibility hypotheses. The inputs to it
are computed separately.

Failure through a cutoff \(C\) means that all such pairs with
\(d,e\le C\) have coprime terms. It says nothing about whether
\(A(n)=A(n-1)+1\). It also holds throughout an infinite progression
of exponents for each such record. Indeed all tested \(e\) are
coprime to \(p\), so replacing \(k\) by \(k+jC!\) preserves their
divisibility by Euler's theorem. For the index side one must also
ensure no additional power of \(p\) can enter below the cutoff.
Here each successful or failed test has \(k\) large enough for
\(p^{k+1}>C\) at the failed cutoff. The checker verifies this
inequality for every record. This last progression concerns only
failure of the finite tests.

## Divisor lists

The bound is \(T=59^6-1=42\,180\,533\,640\), below \(n-1\)
in every case. Trial division of \(n\) is immediate. For the
predecessor proceed in two bands.

1. Through \(2^{32}-1\), find positive divisibilities by direct
   [modular products](tail_front.cu). The 306 nontrivial divisor
   occurrences supply [60 candidate primes](cutoff97-primes.json).
   Test their primality and strip every power of those primes from
   every predecessor. The product of the remainders has 21,124 bits.
   An independent [segmented CPU sieve](front_limit.py) checks
   that its gcd with each batch of primes is 1. This covered all
   203,280,221 primes in the first band.
2. From \(2^{32}\) to \(T\), the [long sieve](long97.py) tests
   the same remainder product against 1,597,899,322 primes in
   2,259 segments. It finds [six additional primes](long97-primes.json).
   A GPU-assisted run and an all-CPU run agree in the SHA-256 of
   the sorted primes, the count and the list of factors in each
   segment. The GPU run can use the CPU on busy batches.
   Both use the same integer gcd batching. The total counts match
   a separate prime-counting calculation using floor quotients.

Thus every prime factor of a tested predecessor through \(T\) is
listed. For each predecessor divide out its prime powers again and
form all products of the allowed powers at most \(T\). This yields
339 nontrivial predecessor divisors counted with cases. The result
depends on those finite sieves. Hash comparison permits replay and
does not replace the divisibility checks.

## Checking the terms

Use [small predecessor values](cutoff97-small.json), [small index
values](cutoff97-index.json) and the earlier mixed and pure operands.
The smaller values can be read back from the block archive. The
upper checks use the original recurrence with a saved seed, comparing
the SHA-256 of an entire reconstructed block with the earlier
record. The [additional predecessor](bridges.md#a-successful-predecessor-test-beyond-three-billion)
at \(3024268981\) uses two recurrence passes and a full Python replay.
The earlier operands and seeds are shared.

For a negative test one can use any available larger representative
divisible by the tested divisor, provided the representative itself
divides the prescribed side. Coprimality of two representative terms
implies coprimality at their divisors. For a positive test with cutoff
\(v\) only use representatives below \(v\) when checking failure
at smaller cutoffs. Stop the negative claim just before the first
uncovered divisor or the first success, whichever comes first,
and respect the bound \(T\). The [checker](check_cutoff97.py)
compares every relevant maximal pair and tests the congruences
for each success. See the [commands](reproduce.md#early-exponent-cutoffs-below-101)
for the complete and abbreviated checks.

## Results

The [70 records](cutoff97-results.csv) give \(m,p,k\), the failed
cutoff \(C\), and the first witness \(d,e,g,t\), with
\(g=\gcd(A(d),A(e))\) and \(t\) the order of \(p\bmod e\).
Zeros in the last four columns denote an unresolved case. In all
19 positive cases \(\max(d,e)=C+1\). This proves minimality of
the cutoff for this test, conditional on the numerical evidence.
The tests used 2,749 gcd comparisons with available terms, including
[62 larger values](cutoff97-upper.json) recovered from saved blocks.

| \(m\) | \(p\) | Exponents excluded | Unresolved through \(k=100\) among the cases above |
| ---: | ---: | --- | ---: |
| 1 | 2 | none | 4 |
| 1 | 59 | 43 | 6 |
| 11 | 73 | 22, 23, 55, 62, 91, 98 | 11 |
| 17 | 73 | 19, 44, 80, 84, 96 | 12 |
| 23 | 73 | 33, 41, 42, 62, 72, 73 | 13 |
| 83 | 59 | 42 | 5 |

All 51 unresolved cases fail the test through at least 1,833,439,858.
Of these, 46 fail through \(2^{32}-1\) and 18 through \(59^6-1\).
The [period 43](bridges.md#period-43-for-powers-of-59) has a larger
effect on the count than the 18 further mixed progressions combined.
The [updated bound](joint-periods.md#adding-the-cutoff-witnesses)
uses all 19 successes. Each excludes infinitely many exponents.

A separate [arithmetic audit](audit_cutoffs.py) builds the divisor
lists by Cartesian products of prime powers and tests all available
pairs below the failed cutoffs. It checks coverage by divisibility,
2,119 negative gcds, and the exact order and common factor for each
of the 19 positive rows. It uses the saved primes and recurrence terms.
The prime sieves and term reconstructions remain numerical premises.

## The exponent 74

The December 20 extension brings the count to **20 successes and
50 unresolved cases**. Write \(E=2661218842\) and \(T=665304710\).
The new exclusion is
\[
 n=11\cdot73^{74+Tj},\qquad j=0,1,2,\ldots .
\]
Indeed \(11\cdot73^{74}\equiv73^T\equiv1\pmod E\), hence
\(E\mid n-1\). The recurrence from \(A(1)=1,A(2)=3\) gives
\(A(11)=22\). The [recovered term](adjacent-2661.json) at \(E\)
has 42,948 bits and is 42 modulo 72. Therefore \(A(n)\) and
\(A(n-1)\) are both even by divisibility. Their difference is
at least two. The [Lean theorem](lean-audit.md#eleven_73_progression)
proves the entire exclusion from the single assumption that
the term at E is even. The modular identities and the small-term
parity are verified in Lean. A [Python replay](replay101.py) checked all 100,000
steps of the block ending at 2,661,300,000 using the previously
stored seed and proper-divisor data.

The exact order is \(T=2\cdot5\cdot7\cdot9504353\). In that
prime order, the four residues of \(73^{T/p}\) modulo \(E\) are
2,661,218,841, 1,863,176,793, 2,635,543,397 and 2,619,180,157.
None is 1. This verifies the period for this particular congruence.

The [new search](next_cutoffs.py) at stage 4 changes only three
rows of the [original table](cutoff97-results.csv). In the last row,
the two new operands occur in increasing order, with success only
at the second one. Here \(C\) is the largest tested cutoff with
no successful pair.

| Index | Additional predecessor divisors | \(C\) | First witness \((d,e)\) |
| --- | ---: | ---: | --- |
| \(59^{29}\) | [2,348,595,131](adjacent-2348.json) | 4,697,190,261 | unresolved |
| \(59^{67}\) | [1,833,439,859](operand-1833439859.json) | 3,666,879,717 | unresolved |
| \(11\cdot73^{74}\) | [1,850,633,683](operand-1850633683.json) and [2,661,218,842](adjacent-2661.json) | 2,661,218,841 | \((11,2661218842)\) |

The [arithmetic audit](audit_cutoffs.py) with the extended option
checks the revised rows against the saved factors and terms. Across
70 cases it checks 339 predecessor divisor occurrences, 2,143
negative gcds and all 20 witnesses. Of the 50 unresolved cases,
all fail the test through 3,209,158,921, 47 through \(2^{32}-1\)
and 18 through \(59^6-1\). The next missing divisor is 3,209,158,922
at \(17\cdot73^{99}\).

## Two more predecessor terms

For \(17\cdot73^{99}\) the [new term](adjacent-3209.json) at
\(e=3\,209\,158\,922\) has 46,906 bits and is 6 modulo 72.
Its gcd with each of \(A(73^5)\) and \(A(17\cdot73^4)\) is 1.
For \(59^{67}\), the [new term](adjacent-3667.json) at
\(e=3\,666\,879\,718\) has 49,413 bits and is 27 modulo 72.
Its gcd with \(A(59^5)\) is 1. In each case \(e\) divides
the predecessor and is twice a prime. Both terms were recovered
from a known earlier endpoint by two recurrences using shared
lower terms. Python integer replays of the two final blocks matched
all four saved terms, the block digest and prime and minimum gap counts.

Using [stage 6](next_cutoffs.py) and the [latest audit](audit_cutoffs.py),
the first index now fails the paired-divisor test through 6,418,317,843
and the second through 5,115,833,776. This means every available pair
up to the stated threshold gives gcd 1, with divisor coverage checked
using the previous factor lists. A unit jump remains undecided.
The total over the 70 cases is 2,158 negative comparisons, 20 first
successful cutoffs and 50 unresolved. Of those 50, 49 have no witness
through \(2^{32}-1\), and 18 have none through \(59^6-1\).
The earliest missing operand is now the prime 3,863,418,497
at \(23\cdot73^{84}\).
