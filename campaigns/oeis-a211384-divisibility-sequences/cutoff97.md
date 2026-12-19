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
