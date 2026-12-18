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
require \(q>1458200000,\ j\ge11482,\ t\ge j+13\). For each
\(d\mid q-1\) and \(e\mid 5q-1\), require \(A(d)\mid 7^j-1\)
and \(A(e)\mid 7^t-1\), respectively. A factor of 7 in either
divisor term is fatal. A fixed cutoff on these divisor tests misses
arbitrarily large primes, as shown in [the obstruction](power-transfer.md#what-fixed-divisor-tests-can-miss).
[Small multipliers](multipliers.md) occur only finitely often for
each fixed bound, and [the scale argument](windows.md) restricts
\(t-j\le(2-\epsilon)\log_7 q\). Neither handles even one isolated
solution. Seek a relation between the multipliers at \(q-1\) and
\(5q-1\) using a divisor whose size grows with \(q\). Another goal
is an effective cutoff in the fixed-multiplier finiteness proof.
Its use of the first two examples has no bound on their sizes.

## 2. Two concrete limits of the divisor argument

The first remaining powers for the 59 and 2 families are
\(59^{13}\) and \(2^{41}\). The [updated calculations](smooth.md)
settle multiples of binary exponents 37, 53 and 73. Both-divisor
cutoffs through 42180533640 and 4294967295 respectively miss the
two remaining test cases. The next larger index divisors are
\(59^6\) and \(2^{32}\). The [recovered term](bridges.md) at
\(2^{31}\) was coprime to both relevant predecessor terms.
Any attempt to use the same method at \(2^{32}\) must account
for the missing cofactor values between the checked intervals.
A uniform upper bound by itself does not determine those residues.
Use the [five 97-smooth families](smooth-count.md) to prioritize
other isolated indices with smaller new cofactor requirements.

For [odd multiples of 101](tail101-results.md), the [finite-cutoff obstruction](smooth101.md)
now goes through \(d=3586477780\).
The next divisor is \(59^2\cdot101^3=3586477781\). A paired
reconstruction at this index needs new operand coverage, including
terms beyond the existing prefix. A factor of 3 there would eliminate
every \(59^i101^j,\ i,j\ge4\). Both nearer tests at \(59^4\cdot101\)
and \(59^3\cdot101^2\) failed to supply that factor. The [two prime-index terms](singleton.md)
are now known. The factor 61 settles 4989502919. Every pair of proper
divisors fails for 5832799187. Here \(q=2916399593,\ D=3A(q)\).
Try to bound or compute the residue of \(1+\lfloor A(2q-1)/D\rfloor\)
modulo the 13,985-bit \(L\) in that note. Even one discrepant
residue modulo a factor of \(L\) suffices.

For all 106 remaining early exponents, every crossed pair through
2,124,701,601 is coprime. The [next limits](tail101-results.md)
identify the first unavailable terms. In particular, for
\(m=23\), \(23\cdot101^4=2393389223\) could rule out that
entire family if its term is divisible by 3. The index also
divides some other rows. For the nine cases with \(m=149683\),
the new term at \(149683\cdot101^2\) is 8 modulo 72, so the same
test there has already failed. Try the next index divisor
\(2613873637=43\cdot59\cdot101^3\). Both targets are within twice
the current continuous endpoint. Neither is in a reconstructed
interval. Their leading moduli would require fresh bounds because
the existing high thresholds leave no usable meeting near them.

## 3. From sparsity to exclusion

The [cover criterion](covers.md) gives a specific two-prime target.
For disjoint blocks of odd primes of reciprocal mass between 1 and 2,
test whether the within-block sum of 1/(pq) over the edges defined
there diverges. Proving divergence would give zero density of all
jumps uniformly over intervals. The one-odd-prime tests alone leave
over 47.46 percent of all indices even with unlimited prime powers.

[Factor growth](factor-density.md) gives density zero for prime-power
jumps. Their [reciprocal sum](jump-mass.md) is \(O(\log\log X)\).
Test whether the reciprocal sum for **mixed** indices alone can be
made \(o(\log\log X)\). A sieve retaining only one prime color
also counts all primes, so an improvement must use the extra factor
or the identity \(A(q)=r^j\) at a prime factor of the mixed index. The [all-jump bound](density.md) remains positive. A sufficient
statement for density zero of all jumps would be that for almost every
odd \(m\) some divisor \(d\mid m\) has \(3\mid A(d)\). Then in either
orientation the adjacent even index supplies a common factor of 3.
A single finite modulus leaves the residue 1. The [growth estimates](growth.md)
do not imply equidistribution of the predecessor residues.

A solution of H3 would still leave other open steps. No submission
has been made.
