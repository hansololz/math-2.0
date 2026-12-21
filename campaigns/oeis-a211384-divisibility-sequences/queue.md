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
screen limit. The [predecessor test](predecessor-pairs.md) also
applies to composite divisors. In particular, two divisors \(e>1\)
and \(2e+1\) are impossible. This leaves \(n=pq\) as the first
case. The jump requires
\(A(pq-1)+1=r^t\). Conversely that equality and the two prime-index
equalities with \(t>j\) suffice by the cofactor test. Seek an obstruction
to these simultaneous identities. A composite perfect power at a prime
index alone is insufficient, as \(A(97)=161^2\) illustrates.

If \(p\ge (pq)^{1/(\log\log(pq))^K}\), the
[growth bound for varying bases](varying-bases.md) forces a
large exponent difference outside relatively few intervals of
\(\log\log(pq)\). The exceptional intervals can still contain
isolated examples. One approach is to derive the two earlier
coprime pairs in that proof from the recurrence itself, without
assuming other examples at suitable distances.

A concrete test is \(p=5\), giving \(r=7\). The [prime screen and
growth estimates](power-transfer.md#updated-numerical-bounds)
require \(q>2147500000,\ j\ge13871,\ t\ge j+13\). For each
\(d\mid q-1\) and \(e\mid 5q-1\), require \(A(d)\mid 7^j-1\)
and \(A(e)\mid 7^t-1\), respectively. A factor of 7 in either
divisor term is fatal. A fixed cutoff on these divisor tests misses
arbitrarily large primes, as shown in [the obstruction](power-transfer.md#what-fixed-divisor-tests-can-miss).
[Small multipliers](multipliers.md) occur only finitely often for
each fixed bound. The [five-prime argument](sparse-scales.md) restricts
\(t-j\le(2-\epsilon)\log_7 q\) to \(O_\epsilon(\log(2J))\)
of the first \(J\) intervals on the \(\log\log q\) scale. It also
works with \(\epsilon=(\log\log q)^{-K}\) at the cost of a further
logarithm. Neither argument handles even one isolated
solution. Seek a relation between the multipliers at \(q-1\) and
\(5q-1\) using a divisor whose size grows with \(q\). Another goal
is an effective cutoff in the fixed-multiplier finiteness proof.
Its use of the first two examples has no bound on their sizes.

The [asymptotic estimate](primorial-growth.md) improves the power
bound below by more than any fixed power of the logarithm.
The [explicit upper bound](upper-growth.md) gives
\(j\log 7\le10^{-6}q^\sigma,\ t\log 7\le10^{-6}(5q)^\sigma\) with
\(\sigma<1.225\). Thus it would suffice to force the LCM of
the orders of 7 at a selection of predecessor divisor terms
above the corresponding ceiling. The main difficulty is that
these orders can themselves have large common factors.

## 2. Two concrete limits of the divisor argument

The first remaining powers for the 59 and 2 families are
\(59^{13}\) and \(2^{41}\). The [updated calculations](smooth.md)
settle multiples of binary exponents 37, 53 and 73 and all multiples
of 43 in the 59 family. For the [50 cases](cutoff97.md#the-exponent-74)
still open through exponent 100, the smallest missing divisor is
3,863,418,497 in the test at \(23\cdot73^{84}\). Compare
its term with those at \(23\cdot73^4\) and \(73^5\).
The [two earlier terms](cutoff97.md#two-more-predecessor-terms)
gave no common factors. The predecessor at 3,666,879,718 now
has a checked continuation through 3,666,900,000.
Both-divisor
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
now goes through \(d=6139563658\). The newly checked term at
\(59^2\cdot101^3\) is 16 modulo 72. The next divisor is
\(59\cdot101^4=6139563659\). A factor of 3 there would eliminate
every \(59^i101^j,\ i,j\ge4\) by the predecessor test at 2.
The [two prime-index terms](singleton.md)
are now known. The factor 61 settles 4989502919. Every pair of proper
divisors fails for 5832799187. Here \(q=2916399593,\ D=3A(q)\).
Try to bound or compute the residue of \(1+\lfloor A(2q-1)/D\rfloor\)
modulo the 13,985-bit \(L\) in that note. Even one discrepant
residue modulo a factor of \(L\) suffices.

The [two further index divisors](bridges.md#two-more-index-divisors)
at 2,393,389,223 and 2,613,873,637 both fail the factor-of-three
test. The predecessor at 2,510,298,074 gives a
[new progression](tail101-results.md#a-third-exact-threshold).
The [two next terms](bridges.md#continuing-past-three-billion) are
now known. At 2,956,198,547 the term is coprime to the relevant
operands, and at \(29\cdot101^4=3\,017\,751\,629\) its residue
is 64 modulo 72. The latter gives [twenty exclusions](joint-periods.md)
via 14243. For \(667\cdot101^{51}\) the next missing divisor is
5,912,397,094. The [next two operands](bridges.md#two-divisors-above-35-billion)
at 3,574,057,633 and 3,586,477,781 are now known. Their gcd is one.
The earliest missing operand in the [103 cases](tail101-results.md)
is \(37\cdot101^4=3\,850\,234\,837\), needed for 13 cases.
The prefix covers all required cofactors, and the most recent
matching trajectories end at 3,666,900,000. A direct continuation
needs 1,834 blocks to reach 3,850,300,000, then another 132
to reach 3,863,500,000. The 38635 builds now include the required
prime table and dependency on 73. The highest executed block is
36,669. Budget for the larger sieve, cache and temporary buffers.
The [four-prime analysis](high-powers.md#removing-26-sets-of-four-primes)
still has the set \(239,401,641,647\) after testing \(239^4\).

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
made \(o(\log\log X)\). This now holds if any divisor \(d>1\)
has [a small exponent](small-exponents.md), even with a varying
base and an unrestricted number of prime factors. The unresolved
case has large exponents at every divisor including the index itself.
The [mixed example](mixed-example.md)
and the [counting example](pointwise-example.md) show why one
must use more than index divisibility, strict increase, prime
steps and a finite prefix. At fixed cofactor the
[matching example](fixed-cofactor.md) allows the least-multiple
rule even on a set of uniform density one. Seek a consequence of
minimality specifically at the predecessors of prime powers.

For a fixed base \(r\) the [cofactor ranking argument](ranked-cofactors.md)
controls all semiprimes, and more generally every fixed bound on
the number of distinct factors of the index. To remove this
restriction it suffices to bound the reciprocal contribution from
large cofactors in the remaining central range of \(\omega(n)\).
The proof currently saves a power of \(H\) on the tails by an
exponential weight. That argument loses the saving in the middle.
The [recursive sieve](recursive-mass.md) now bounds the full sum by
\(O_\epsilon(H(\log\log\log H)^{1+\epsilon})\), where
\(H=\log(2+\log\log X)\). The [relaxed example](recursive-example.md)
rules out \(O(H)\) from those constraints even with pure powers at
all divisor indices and minimal steps outside a set of upper Banach
density zero. A possible next test is whether the argument survives a
polynomial upper bound on the logarithm of every term. The example
uses unrestricted exponents at many predecessors.

The [all-jump bound](density.md) remains positive. A sufficient
statement for density zero of all jumps would be that for almost every
odd \(m\) some divisor \(d\mid m\) has \(3\mid A(d)\). Then in either
orientation the adjacent even index supplies a common factor of 3.
A single finite modulus leaves the residue 1. The [growth estimates](growth.md)
do not imply equidistribution of the predecessor residues.

A solution of H3 would still leave other open steps. No submission
has been made.
