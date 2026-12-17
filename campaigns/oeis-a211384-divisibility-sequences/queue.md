# Next questions for A211384

Read the [current results](problem.md), [handoff](resume.md) and
[latest log](log.md). Refresh the public status of the five terminal
steps before extending the proofs.

## 1. Start with the equivalent prime-power step

By **Lowell.h3_iff**, the [H3 question](problem.md#suggested-starting-step)
is whether a unit jump to a prime power can occur at an index with
two different prime factors. Such an example has primes \(p<q\)
dividing the index with
\[
 A(p)=r^i,\qquad A(q)=r^j,\qquad A(n)=r^t,\qquad 0<i<j<t .
\]
It must avoid \(p\mid q-1\), and \(q\) must exceed the checked prime
screen limit. Start with \(n=pq\). The jump requires
\(A(pq-1)+1=r^t\). Conversely that equality and the two prime-index
equalities with \(t>j\) suffice by the cofactor test. Seek an obstruction
to these simultaneous identities. A composite perfect power at a prime
index alone is insufficient, as \(A(97)=161^2\) illustrates.

A concrete test is \(p=5\), giving \(r=7\). The [prime screen and
growth estimates](power-transfer.md#updated-numerical-bounds)
require \(q>1074000000,\ j\ge10065,\ t\ge j+9\). For each
\(d\mid q-1\) and \(e\mid 5q-1\), require \(A(d)\mid 7^j-1\)
and \(A(e)\mid 7^t-1\), respectively. A factor of 7 in either
divisor term is fatal. A fixed cutoff on these divisor tests misses
arbitrarily large primes, as shown in [the obstruction](power-transfer.md#what-fixed-divisor-tests-can-miss).
Seek a relation between the multipliers at \(q-1\) and \(5q-1\)
that survives when only small divisors are available.

## 2. Two concrete limits of the divisor argument

The first remaining powers for the 59 and 2 families are
\(59^{13}\) and \(2^{41}\). The [updated calculations](smooth.md)
settle multiples of binary exponents 37, 53 and 73. Both-divisor
cutoffs through 42180533640 and 2147483647 respectively miss the
two remaining test cases. The next larger index divisors are
\(59^6\) and \(2^{31}\). A way to test the latter without storing a
full recurrence table could also help with the [six 97-smooth
families](smooth-count.md).

## 3. From sparsity to exclusion

The [cover criterion](covers.md) gives a specific two-prime target.
For disjoint blocks of odd primes of reciprocal mass between 1 and 2,
test whether the within-block sum of 1/(pq) over the edges defined
there diverges. Proving divergence would give zero density of all
jumps uniformly over intervals. The one-odd-prime tests alone leave
over 47.46 percent of all indices even with unlimited prime powers.

[Factor growth](factor-density.md) gives density zero for prime-power
jumps. The [all-jump bound](density.md) remains positive. A sufficient
statement for density zero of all jumps would be that for almost every
odd \(m\) some divisor \(d\mid m\) has \(3\mid A(d)\). Then in either
orientation the adjacent even index supplies a common factor of 3.
A single finite modulus leaves the residue 1. The [growth estimates](growth.md)
do not imply equidistribution of the predecessor residues.

A solution of H3 would still leave other open steps. No submission
has been made.
