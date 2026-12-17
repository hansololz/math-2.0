# Prime periods at bases 2 and 59

The [earlier order calculation](smooth.md#other-prime-powers) bounds the
fraction of exponents \(k\) left for a unit jump at \(p^k\).
We improve it by using the later terms \(A(2^{30})\) and \(A(59^5)\),
and by counting intersections of the period conditions.

| Base | Prior orders | Binary witnesses | New prime periods | Upper fraction of exponents |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 2507 | 3 | 97 | 0.144332886 |
| 59 | 4712 | 0 | 48 | 0.172105834 |

These are fractions for integer **exponents**, with a fixed initial
segment immaterial to the density. The fractions refer to the
necessary tests listed here. They do not estimate a probability of
actual jumps. The two first unresolved exponents remain 41 and 13
respectively.

## Exclusion witnesses

For a prime period \(t\), seek \(d>1\) with
\[
            p^t\equiv1\pmod d,\qquad \gcd(A(p^j),A(d))>1
\]
where \(j=30\) or 5. Every multiple \(k\) of \(t\) with \(k\ge j\)
is excluded by the Lean theorem **power_family**. For the new rows,
even the first \(t\) is at least \(j\).

For odd prime \(t\), a prime divisor of \(p^t-1\) either divides
\(p-1\) or has order \(t\) for the base \(p\) and is \(1\bmod 2t\).
[prime_periods.py](prime_periods.py) uses a sieve for those primes,
then tests prime powers and their products up to 1074000000. It
considers prime periods between 13 and 10000, omitting already
covered cases. Once a witness is found it skips further candidates
for that period. No completeness claim is needed.

The [new data](prime-periods.json) give \(p,t,d,A(d)\), the last in
hexadecimal. [check_prime_periods.py](check_prime_periods.py) checks
each congruence and gcd against [the paired terms](special.json).
Its table mode checks the saved first 50 million terms by block
digest where used and reconstructs later witness blocks by segmented
factorization, LCMs and positive remainders. These checks share the
authenticated operand data of the earlier passes. The three binary
witnesses at 37, 53 and 73 are separate, as checked in
[binary_witness.py](binary_witness.py).

## Counting every selected period

Discard any period divisible by a shorter retained period. Use the
central primes \(2,3,5,7,13,17,19,29,37,43\), with \(M\) the part
of the LCM supported on these primes. Condition on \(g=\gcd(k,M)\).
For \(p^h\parallel M\), valuation \(i<h\) contributes
\(p^{h-i}-p^{h-i-1}\) residues modulo \(p^h\), and the last
class \(i=h\) contributes one. Multiply these counts over primes.

For each period \(t\), remove its central part. If the central
part does not divide \(g\), the period cannot divide \(k\). Otherwise
[period_crt.py](period_crt.py) checks that the remainder is one of
the following.

* Remainder 1 excludes the entire class.
* Remainder \(q^a\) forbids multiples of \(q^a\). For each outside
  prime \(q\) use the smallest such exponent.
* Remainder \(qr\) with distinct primes forbids \(q,r\) from both
  dividing \(k\). Add an edge between them in a graph.

For a vertex \(q\) put \(u=q^a\) in the second case and \(u=q\)
if there is no single-prime condition. Modulo \(u\), the number of
ways \(q\) can be absent is \(z_q=u-u/q\). The number of ways it
can be present is \(w_q=u/q-1\) in the second case and \(w_q=1\)
otherwise. Thus the allowed fraction is the total weight of all
independent sets divided by \(\prod u\), by CRT.
For the graph induced by \(V\), split the weight \(W(V)\) at a
vertex \(q\) with neighbors \(N(q)\) inside \(V\).
\[
 W(V)=z_q W(V\setminus\{q\})+
 w_q\left(\prod_{r\in N(q)}z_r\right)
 W(V\setminus(\{q\}\cup N(q))).
\]
An empty graph on no vertices has weight 1. Components multiply.
This handles the simultaneous pair restrictions that were ignored
in the earlier upper bound.

Average over the central classes using their integer weights.
The calculation uses exact fractions with final upward rounding.
Three small complete-period enumerations check the method.
[audit_periods.py](audit_periods.py) also computes the full fraction
by a separate recursion. It splits the periods into coprime groups,
conditions on one prime valuation at a time within each group and
removes impossible divisibilities. This uses no distinguished set
of central primes. The upper count for the six 97-smooth families
becomes **\(0.283492\log X+O(1)\)** after replacing the single pure-59 fraction in
[the mixed calculation](smooth-count.md#updated-bound).
