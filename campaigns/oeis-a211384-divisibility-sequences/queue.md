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

A concrete test is \(p=5\), giving \(r=7\). For each
\(d\mid q-1\) and \(e\mid 5q-1\), require \(A(d)\mid 7^j-1\)
and \(A(e)\mid 7^t-1\), respectively. A factor of 7 in either
divisor term is fatal. Test the resulting simultaneous restrictions on
the exponents using exact multiplicative orders. Keep track of any
surviving classes. See [transfer and exponent bounds](power-transfer.md).

## 2. Two concrete limits of the divisor argument

The first remaining powers for the 59 and 2 families are
\(59^{13}\) and \(2^{37}\) after the finite scan, order exclusions and
the odd-prime predecessor rule. [The calculation](smooth.md#two-surviving-powers)
shows why checking more pairs of divisors below 100 million cannot
decide either one. Look for a new obstruction using the large prime
in the predecessor or a constraint beyond a shared divisor.

## 3. From sparsity to exclusion

[Factor growth](factor-density.md) gives density zero for prime-power
jumps. The [all-jump bound](density.md) remains positive. A sufficient
statement for density zero of all jumps would be that for almost every
odd \(m\) some divisor \(d\mid m\) has \(3\mid A(d)\). Then in either
orientation the adjacent even index supplies a common factor of 3.
A single finite modulus leaves the residue 1. The [growth estimates](growth.md)
do not imply equidistribution of the predecessor residues.

A solution of H3 would still leave other open steps. No submission
has been made.
