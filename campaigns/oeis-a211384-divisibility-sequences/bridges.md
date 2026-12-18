# Recovering terms across a skipped interval

The [paired scan](twin.csv) ends at \(B=1\,074\,000\,000\).
For \(B<n\le2B\) every proper divisor is at most \(B\).
Consequently the moduli \(L(n)\) in the recurrence are determined,
even if we do not know the preceding terms in this interval. This
allows *isolated* extensions without a scan of the entire gap.

## Bounding the missed increments

Write \(n\)'s distinct prime factors in increasing order as
\(p_1,\ldots,p_r\). Put \(x_j=A(n/p_j)\), so
\(L(n)=\operatorname{lcm}_j x_j\) by index divisibility. Define
\[
   c_j=\operatorname{lcm}_{i<j} A(n/(p_i p_j)).
\]
The empty LCM is 1. Each \(c_j\) divides both \(x_j\) and the LCM
of the preceding \(x_i\), by divisibility at index multiples. When
\(x_j\) is adjoined, the running LCM thus grows by at most
\(x_j/c_j\). This is the [shared cofactor bound](gap.md).

Let \(b=100000\). Use \(\ell(i)\), the bit length of \(A(ib)\),
and set \(\ell(0)=1\) as a lower bound on positive inputs.
Initially assign
\[
 s(n)=\sum_j\ell(\lceil n/(p_j b)\rceil)
   -\sum_{j\ge2}(\ell(\lfloor n/(p_1p_j b)\rfloor)-1).
\]
Then \(L(n)<2^{s(n)}\). Upper bounds on \(x_j\) are strict by the
definition of bit length. Lower bounds on \(c_j\) use monotonicity
and the first member of its LCM. For \(j\ge3\) we can replace
each deduction by \(\operatorname{bitlength}(c_j)-1\), which can
only lower \(s(n)\). The needed operands are at most \(n/10\)
since \(p_j\ge5\). Stop as soon as \(s(n)<T\). This implies
\(L(n)<2^{T-1}\), with no estimate on the average size of a jump.

The [segmented CPU pass](binary_filter.c) uses the deductions
in descending order. The [second pass](cascade.c) checks the full
initial exponent arrays from the CPU against [CUDA](binary_bounds.cu)
block hashes from an odd smallest-factor sieve. It applies the
deductions in ascending order, using gcd, exact division and product.
The passes share the CPU factor table algorithm and the authenticated
earlier terms. The two refinement orders can stop at different
bounds below threshold. The retained sets at a common threshold
must agree. Skipping a whole block using its GPU maximum is safe
when the maximum is below threshold. The separate reverse pass
has no such block skip. The [record checks](bridge_records.py)
compare the results on all blocks of each omitted interval.

## Two trajectories

Suppose all increments on \(B<i\le S\) are at most \(2^{T-1}\).
Then
\[
 A(B)\le A(S)\le A(B)+(S-B)2^{T-1}\le 2^{T+31}.
\]
Indeed \(S-B<2^{30}\) and \(A(B)\) has 28,255 bits. Start two
trajectories at \(S\), at the left and right extremes \(A(B)\)
and \(2^{T+31}\). The step at \(i>S\) is the nondecreasing map
\(x\mapsto(\lfloor x/L(i)\rfloor+1)L(i)\) on both trajectories
and the true sequence. Once they agree the true term has been
determined and every subsequent term agrees through the end of the
run. See **Lowell.interval_collapse** in [Proof.lean](Proof.lean).

[binary_bridge.py](binary_bridge.py) uses the full smallest-factor
sieve, forward LCM and integer quotient for the lower trajectory.
For the upper one it uses segmented factorization, reverse LCM and
floor remainder. Both use GMP and the same earlier operands. Block
seeds link to the previous endpoints. A binary search in the first
block with equal endpoints locates the first equality. Subsequent
term bytes in that block agree by SHA-256, and whole blocks after
it agree including offset tables. Counts of primes and prime squares
in the whole-block suffix are checked separately. We restrict the
gap claims to that suffix.

### The binary obstruction

With \(T=38830\), \(S=2\,131\,900\,000\), the first pass needed
21,800,685 refinements on the omitted interval. Both passes
certified all 10,579 blocks. The trajectories first agree at
2,134,952,820. On **2,135,000,001 through 2,147,500,000**, all
11,917,964 composite steps exceed one. The minimum composite gap
has 201 bits. The [archived selected terms](bridge-records.json)
give a 38,940-bit \(A(2^{31})\), with a 28,254-bit step. The
prime-power recurrence at this index is checked with \(A(2^{30})\).

In the [factorization of \(2^{41}-1\)](smooth.md#updated-power-tests)
the two prime factors are 13,367 and 164,511,353. The gcd of the
new term with each of their terms is 1. Therefore a crossed-divisor
test with both divisors at most **4,294,967,295** cannot exclude
exponent 41. Every allowed divisor of the index divides \(2^{31}\),
and every allowed predecessor divisor divides one of those primes.
This result explains a limitation of the test. Exponent 41 remains
open. The same large term does give [further periodic exclusions](period-bank.md).

### The term at \(73^5\)

Here \(S=2\,041\,000\,000\) and \(T=37810\). The forward calculation
used the lower threshold 36900 on these 9,670 blocks, refining
32,991,175 entries. The largest retained exponent was 37789. The
reverse calculation at 37810 refined 23,225,514 and retained none.
The trajectories first agree at 2,043,061,020. On **2,043,100,001
through 2,073,100,000**, the 28,601,509 composite steps have minimum
gap of bit length 193. The [selected terms](fifth-records.json) include
the 38,019-bit term at \(73^5=2\,073\,071\,593\). Its step has 4,946
bits. Again check the recurrence directly, using \(A(73^4)\).

The new term is 1 modulo 72. It is also coprime to \(A(6658)\).
In particular, the four [mixed rows](smooth-count.md) with base
73 still have their first open cases. One useful new factor is 383.
It divides \(A(73^5)\) and \(A(10657)\), and the congruences
\(23\cdot73^{147}\equiv73^{666}\equiv1\bmod10657\) exclude a jump
at \(23\cdot73^k\) for \(k\equiv147\bmod666\), \(k\ge5\).

### A factor of three at \(59\cdot73^4\)

This time the skipped interval ends at \(S=1\,670\,000\,000\) and
\(T=34590\). Both refinement orders leave the same 125 entries in
all 6,015 blocks through 1,675,500,000. None is in the skipped
interval, where 17,854,514 initial upper bounds required refinement.
Agreement starts at 1,674,551,340. The 857,649 composite steps on
**1,674,600,001 through 1,675,500,000** are greater than one, with a
192-bit minimum. The [archived terms](mixed59-records.json) include
the 34,815-bit \(A(1\,675\,496\,219)\) with an 8,791-bit step.
Here the exact modulus is the LCM of \(A(73^4)\) and \(A(59\cdot73^3)\).
The residue is 24 modulo 72. This removes
[an entire family](smooth-count.md#updated-bound).

There is another way to fix a starting term. Put \(R=1\,674\,710\,730\).
Among \(B<n\le R\) only six upper exponents reach 34784.
The exact modulus lengths at these indices, in order, are 34516,
34584, 34546, 34616, 34697 and 34815 bits. See the
[six lists of cofactor values](reset59.json). All other increments
are bounded by \(2^{34783}\). With \(E\) the first five indices,
\[
 A(R-1)<2^{28255}+(R-1-B-5)2^{34783}+\sum_{n\in E}L(n)<L(R).
\]
The middle expression has 34,813 bits. Hence \(A(R)=L(R)\).
This calculation uses the upper bound ledgers and earlier operands
without either bracketing trajectory. [reset59.py](reset59.py)
can then recompute the recurrence in Python integers from \(R\)
through 1,675,500,000. It checks the endpoint hashes, all seven
complete subsequent blocks and the four selected terms. It uses
the earlier operand digests and the existing retrieval code.

### Continuing the fifth-power interval to \(59^3\cdot101^2\)

A further 220 blocks use the **known** endpoint at 2,073,100,000
for both algorithms. Its hash is linked to the last record of
the fifth-power interval. The paired results agree throughout
**2,073,100,001 through 2,095,100,000**, including all 20,974,353
composite steps. The smallest composite gap has 193 bits. Together
with the fifth-power interval this checks 52 million consecutive
indices. The compact file uses the first new index in its meeting
field since both starting values were already equal.

The [recorded term](pair101-records.json) at
\(59^3\cdot101^2=2\,095\,071\,179\) has 38,269 bits and a
9,116-bit step. Its modulus is the LCM of the terms at the two
prime cofactors. The [two-exponent sieve](smooth101.md) uses
this term for all \(i,j\ge4\) in \(59^i101^j\).

## Two further ranges

With the [continuous extension](continuation.csv) to 1,458,200,000,
the same method also gives the two ranges ending at 2,494,800,000
and 2,916,400,000. See [the isolated cases](singleton.md) for the
sum over the retained upper bounds and the exact conclusions.

## Two more index divisors

The [shared computation](shared101.py) uses the
[sum of individual upper bounds](singleton.md#recovering-the-term-at-q)
for the skipped segment, with the preceding known block endpoint
as the first summand. The lower starting value is 1. The two
terms below concern the [one-variable families](tail101-results.md).

* For \(23\cdot101^4=2\,393\,389\,223\) use the previous binary
  endpoint at 2,147,500,000. Skip 197,300,000 steps, refining
  17,017,510 candidates in both orders and keeping 25,722 bounds
  at least 39,700. The upper seed has 40,437 bits. The trajectories
  agree from 2,358,736,380. The [target term](shared-23.json)
  has 40,517 bits and is 40 modulo 72.
* For \(43\cdot59\cdot101^3=2\,613\,873\,637\) begin at the
  known endpoint 2,494,800,000. In 98,700,000 skipped steps,
  refine 8,999,499 candidates and keep 4,014 bounds at least
  41,700. For every retained bound at least 42,010, replace its
  exponent by the bit length of the exact cofactor LCM. There
  are 76 such replacements, with the cofactor term bytes checked
  against the earlier block commitments. The upper seed has
  42,011 bits. The trajectories agree from 2,593,547,880.
  The [target term](shared-43.json) has 42,015 bits and is
  32 modulo 72. The step there has 15,881 bits.

Neither term is divisible by 3. Both give additional periodic
exclusions. The minimum composite gaps in the complete blocks
after the two meetings have 201 and 205 bits, respectively.

## Three predecessor terms

Two [continuations](adjacent101.py) start at known exact endpoints.
They use both recurrence implementations on the very first block,
so that block also counts. Starting at 2,095,100,000 gives the
[term at 2,124,701,602](adjacent-2124.json), with 38,405 bits
and residue 60 modulo 72. Starting at 2,494,800,000 gives the
[term at 2,510,298,074](adjacent-2510.json), with 41,638 bits
and residue 6 modulo 72. The first extension covers 297 blocks,
the second 155.

For [the prime 2,322,682,889](shared-2322.json), begin again
at 2,147,500,000. Skip 143,200,000 steps, refining 11,667,913
candidates and retaining 934 bounds at least 39,700. Replace
the 20 bounds at least 40,050 by exact modulus lengths.
The upper seed has 40,046 bits. The two recurrences meet at
2,290,704,780 and the next 319 full blocks have minimum composite
gap of 197 bits. The prime-index term has 40,162 bits and is
55 modulo 72. These three computations give
[three additional progressions](tail101-results.md#a-third-exact-threshold).

## Scope of verification

These are exact numerical calculations with shared data. The Lean
implication assumes the modulus bounds, both recurrences and the
meeting. The numerical checks of these inputs are outside Lean.
The compact JSON files archive selected terms in hexadecimal and
commitments to the two running calculations. Each block entry lists
its zero-based number, counts of primes and prime squares, SHA-256
of the lower block and lower endpoint, SHA-256 of the upper block
and upper endpoint, lower endpoint bit length, location and value
of the minimum lower composite gap, and the upper reset count.
Checking a compact archive alone does not recompute the bounds or
trajectories. See the [replay instructions](reproduce.md).

## Combined count of complete blocks

The [independent sieve](check_ranges.py) compares the stored digests
on each complete block, checks that the recorded minimum lies in
the block, and recounts primes by block. It combines adjacent
ranges, including the new continuations above. This includes the
[shared divisors](tail101-results.md) and [isolated terms](singleton.md).
All endpoints are inclusive.

| First index | Last index | Composites |
| ---: | ---: | ---: |
| 1,525,100,001 | 1,527,000,000 | 1,810,176 |
| 1,674,600,001 | 1,675,500,000 | 857,649 |
| 2,043,100,001 | 2,124,800,000 | 77,892,162 |
| 2,135,000,001 | 2,147,500,000 | 11,917,964 |
| 2,290,800,001 | 2,322,700,000 | 30,420,409 |
| 2,358,800,001 | 2,393,400,000 | 32,997,358 |
| 2,477,000,001 | 2,510,300,000 | 31,761,360 |
| 2,593,600,001 | 2,613,900,000 | 19,363,946 |
| 2,862,300,001 | 2,916,400,000 | 51,616,881 |

These 2,712 blocks contain 258,637,905 composites. Counting them
does not independently establish the term values or any intervening
gap. They are disjoint from the continuous scan through 1,508,900,000.
