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
| 2,290,800,001 | 2,348,600,000 | 55,120,217 |
| 2,358,800,001 | 2,515,900,000 | 149,832,071 |
| 2,593,600,001 | 2,661,300,000 | 64,579,602 |
| 2,862,300,001 | 3,262,900,000 | 382,260,051 |
| 3,550,100,001 | 3,666,900,000 | 111,492,250 |

These 8,000 blocks contain 763,284,191 composites. The continuous
scan through 2,147,500,000 supplies another 2,042,401,644, giving
**2,805,685,835** distinct composite indices. The two native passes
share earlier terms. The prime recount does not independently establish
the term values. The gaps between the listed intervals remain open.

### The five continuations on December 20 and 21

Each starts immediately after a checked endpoint. The rounded endpoints
are inclusive. All five use the first block, since both calculations
started from the same value. There were no composite unit jumps.

| Target | First index | Last index | Composites | \(A(\mathrm{target})\bmod72\) |
| --- | ---: | ---: | ---: | ---: |
| [\((131\cdot379)^2\)](adjacent-2465.json) | 2,393,400,001 | 2,465,100,000 | 68,383,130 | 8 |
| [\(223^4\)](adjacent-2473.json) | 2,465,100,001 | 2,477,000,000 | 11,349,185 | 16 |
| [3,209,158,922](adjacent-3209.json) | 3,024,300,001 | 3,209,200,000 | 176,441,070 | 6 |
| [\(239^4\)](adjacent-3263.json) | 3,209,200,001 | 3,262,900,000 | 51,248,209 | 16 |
| [3,666,879,718](adjacent-3667.json) | 3,586,500,001 | 3,666,900,000 | 76,747,141 | 27 |

The first two calculations fill the gap between [shared-23](shared-23.json)
and the complete blocks of [singleton-1](singleton-1.json). The last
value of block 24,770 matched both earlier trajectories. That block
contained their first meeting, so it had previously been excluded
from the count. No overlap is counted twice.

The 4,026 added blocks contribute **384,168,735** composites beyond
the previous 2,421,517,100. The smallest new composite step is
\[
 4571263083253952462477526746449387840143081946459437772453983
 \quad\text{at } n=2421722521 .
\]
The [21 Python replays](reproduce.md#selected-block-replays) included
the first, last, target and minimum-gap blocks in each continuation.
The three odd targets gave no extra factor of 3 for the
[four-prime count](high-powers.md#removing-26-sets-of-four-primes).
The two even targets raise the [predecessor cutoffs](cutoff97.md#two-more-predecessor-terms).

### Earlier extension through 2,147,500,000

The extension from 1,703,300,000 adds 4,442 prefix blocks. Two
earlier ranges beginning at 2,043,100,001 and 2,135,000,001 fall
inside it, accounting for 942 blocks and 89,810,126 composites.
Together with the previous 28 overlaps, 970 blocks agree on hashes,
counts, bit lengths, minimum gaps and their locations. Excluding
the overlaps leaves 333,609,808 new composites in the prefix.
The [two predecessor tests](cutoff97.md#the-exponent-74) add
24,699,808 and 45,215,656 composites. The
[two divisors above 3.5 billion](#two-divisors-above-35-billion)
add another 34,745,109. The increase over the previous 1,983,246,719
is **438,270,381**.

Among these additions the smallest recorded composite step is
\[
  19979034294266658370635715954076912571225892809988583131
  \quad\text{at } n=1943839921=44089^2 .
\]
The [block comparison](block_counts.py) checks the minimum over
4,597 newly covered blocks with the option `--since-17033`.
The older option `--added` checks the preceding 3,051 blocks.

The [Python integer replay](replay101.py) reproduced that minimum
in block 19,439 and the complete prefix endpoint in block 21,475.
It also matched the four selected values in each of the six blocks
ending at 1,833,500,000, 1,850,700,000, 2,348,600,000, 2,661,300,000,
3,574,100,000 and 3,586,500,000. These checks reuse the seed and
the earlier proper-divisor data for each block.

Eight further checks passed, for a total of sixteen blocks. Blocks
17,034, 18,000 and 18,001 test the start and an intermediate
boundary of the extension. Blocks 20,432, 21,248 and 21,351 cover
three ends of the two new overlaps. Block 21,475 above supplies
the fourth. Block 17,933 contains the highest proper cofactor
needed by the run through 3,586,500,000. The minimum composite
gap in block 21,472 occurs at \(46337^2=2147117569\), the largest
prime square in the continuous scan.

## Continuing past three billion

The [first new continuation](adjacent-2956.json) uses the common
endpoint of singleton-2 at 2,916,400,000. The [second](adjacent-3017.json)
uses the resulting endpoint at 2,956,200,000. Unlike an upper and
lower seed comparison, both begin with exactly the same known term.
The full first block of each is included. The 398 and 616 blocks
added 37,974,474 and 58,777,132 composite indices respectively.
Both recurrence paths agree on every block. Python integer replays
of the two target blocks agree on all four selected values, the
block digest, final term, prime count and minimum composite gap.
All three methods use common earlier operands and the same seed
at each target block.

The prime \(e=2956198547\) divides \(667\cdot101^{51}-1\).
Its term has 44,537 bits, equals 1 modulo 72 and is coprime to
the terms at \(667\cdot101^3\) and \(23\cdot101^4\).
The index \(D=29\cdot101^4=3017751629\) gives a term with
45,258 bits, equal to 64 modulo 72. This term is also coprime
to \(A(e)\). In particular the factor 3 does not occur at \(D\),
so the attempted simultaneous exclusion of the 667 and 24679 rows
fails. Instead 14,243 divides \(A(D)\) and yields the
[twenty progression witnesses](witnesses14243.csv).
See [reproduction](reproduce.md#from-2916400000-to-the-next-two-tests)
for the native bounds and two-pass verification commands.

## A successful predecessor test beyond three billion

For \(n=23\cdot73^{62}\), the only predecessor divisors above 1
through 3,024,268,981 are
\[
     2,\quad67,\quad134,\quad45138343,\quad90276686,\quad
       e=3024268981=67\cdot45138343 .
\]
The first five fail the common-factor test through this cutoff.
The [third continuation](adjacent-3024.json) starts at 3,017,800,001
with the saved endpoint from the previous recovery. It reaches
3,024,300,000 in 65 full blocks covering 6,202,285 composite indices.
The resulting 45,258-bit \(A(e)\) is 32 modulo 72. In particular
\[
              \gcd(A(1679),A(e))=4,\qquad
              A(1679)=284428312960772,\quad1679=23\cdot73.
\]
The [checker](check_cutoff97.py) computes the smaller value from the
literal recurrence. Since \(73^{496521762}\equiv1\pmod e\), **no**
\(23\cdot73^{62+496521762j}\), \(j\ge0\), gives a unit jump. In fact
the gap is at least 4. The period is exact since dividing it by any
of its distinct prime factors \(2,3,11,2539,2963\) fails the
congruence. See [the other exponents](cutoff97.md) for the computation
of all smaller divisors.

The [Lean implication](lean-audit.md#twenty_three_progression)
takes the two divisibilities by 4 as inputs and verifies the modular
arithmetic and the exclusion for all \(j\).

## Period 43 for powers of 59

Both \(e_1=2514653074=2\cdot1257326537\) and
\(e_2=2515865158=2\cdot1257932579\) divide \(59^{43}-1\).
Their halves are primes with term values recorded in the
[upper operands](cutoff97-upper.json). The [first run](adjacent-2514.json)
continues the [previous endpoint](adjacent-2510.json) at 2,510,300,000
by 44 blocks with 4,196,444 composite indices. The [second run](adjacent-2515.json)
adds 12 blocks with 1,144,594 composites through 2,515,900,000.
Both target blocks passed full Python integer replays after the
two recurrence passes. Each term has 41,638 bits. The residues modulo
72 are 48 and 21, respectively. In particular
\[
    \gcd(A(59^5),A(e_1))=1,\qquad
    \gcd(A(59),A(e_2))=17,\qquad A(59)=3757.
\]
For \(k>0\) divisible by 43, \(59\mid59^k\) and
\(e_2\mid59^k-1\). The gap at \(59^k\) is therefore a positive
multiple of 17. The [Lean implication](lean-audit.md#period_forty_three)
requires the single numerical premise \(17\mid A(e_2)\). The
[finite test](cutoff97.md#results) gives \(e_2\) as the first
successful cutoff for \(59^{43}\). The order modulo \(e_2\)
is exactly 43 since 43 is prime and \(59\not\equiv1\pmod{e_2}\).

## Two divisors above 3.5 billion

For \(n=149683\cdot101^{97}\), consider
\[
 e=3574057633\mid n-1,\qquad
 d=59^2\cdot101^3=3586477781\mid n .
\]
The [first recovery](shared-3574.json) computes \(A(e)\), and
[its continuation](adjacent-3586.json) computes \(A(d)\).
Both values have 48,914 bits. The residues modulo 72 are 1 and
16 respectively. Their gcd is one, so this pair does not exclude
a unit jump. The [full divisor comparisons](tail101-results.md)
use the values in 16 previously incomplete tests.

Start at the [known endpoint](adjacent-3024.json) 3,024,300,000.
For the next 503,700,000 steps through 3,528,000,000 use the
[shared cofactor bound](#bounding-the-missed-increments) with
threshold 48,000. The segmented CPU sieve matched the GPU hashes.
Both orders of refinement tested 35,263,329 candidates in the
skipped interval and retained 4,630. With the histogram \(H_s\)
of the retained exponents the starting upper bound is
\[
   2^{45258}+(503700000-4630)2^{47999}+\sum_s H_s2^s.
\]
It has 48,689 bits. The lower seed is 1. Both extremal paths
first agree at **3,550,086,540**, inside block 35,501.
The first complete block counted starts at 3,550,100,001.
The 240 complete blocks through 3,574,100,000 include 22,908,589
composites. The continuation contributes another 124 complete
blocks with 11,836,520 composites through 3,586,500,000. No
composite unit step occurs in either set of complete blocks.
The recovery leaves the original skipped interval open.
