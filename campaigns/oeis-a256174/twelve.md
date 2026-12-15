# Twelve runs through B = 100,000

**Informal computational proof.** If \(1\le B\le100,000\) and a word returns for \(N=B(B+1)\) using fewer than \(2(B+1)\) operations, it must have at least thirteen runs of additions after normalization. The full conjecture is unresolved.

Start with the 40 admissible rows left by the exact bound in [the multiplier enumeration](bounded.md). They all admit length 12. The purpose of this check is to exclude that length. All positive lengths at most eleven are treated in [the previous calculation](eleven.md).

## Tests and arithmetic

Use the same cut theorem, with direction chosen separately for each row. At \(B=22550,30855\) the [energy inequality](suffix.md) suffices. Both rows also fail the [length-dependent growth test](trace.md) at \(k=12\). For each of the other 38 rows enumerate positive runs with the required two totals. At a cut after \(j\) runs take
\[
 W_0=1,\quad W_1=N+\sigma r_1,\quad W_j=N^2W_{j-2}+\sigma r_jW_{j-1},\qquad
 D_j=\prod_{p^e\parallel N}p^{\max(0,\sigma z_p+(2j+1-12)e)}.
\]
Require \(D_j\mid W_j\), reserve one per later run of the same color, require that the last run of each color exhaust its subtotal, and use the endpoint bound \(2r_1\le s\). With \(\sigma=-1\) the input order is reversed and the target multiplier is the reciprocal.

Twenty-nine cases are solved completely by [the direct integer recurrence](cuts.py). For nine cases we begin the prefix search on the GPU. The calculation in [channels.py](channels.py) intersects progressions one prime at a time as described in [the eleven-run check](eleven.md). [reschedule.py](reschedule.py) can group retries for flagged pairs. For checks with geometry enabled, reject a prefix violating one of the three residual inequalities in [the suffix notes](suffix.md). At 25,640 and 44,289 require also \(2\max(P+xr,G+yl)\le s^2+s\). When testing a run in increasing order, the first violation of a path constraint may end the progression. The failing prefix would still occur, ending inside the longer run. This does not allow termination on a failed digit congruence.

At each reported depth, recheck every emitted prefix for exact divisibility in Python. Continue its search by unbounded integer arithmetic. Any spatial or time guard that cannot be resolved by subdivision leaves the run incomplete. An output count alone is never taken as evidence of completion.

## Full-width cross-check

[whole.py](whole.py) uses a different calculation of the scaled coordinates \(I_j=W_j/D_j\) and \(d_j=D_j/D_{j-1}\). For \(j\ge2\),
\[
 d_j I_j=\frac{N^2}{d_{j-1}} I_{j-2}+\sigma r_j I_{j-1}.
\]
It stores all digits of the scaled coordinates through the penultimate GPU cut. At the last GPU cut only the exact residue of each coefficient is required. Every successful digit is checked again with arbitrary precision on the CPU. The implementation shares the batch scheduler with the prime-based check, using different work limits, split dimensions and batch sizes.

All signs can be handled by nonnegative coordinates. In the negative direction, after moving the swaps across the shears, the coordinates start at 1 and decrease by at most \(r_j/N\) at each run, hence stay at least \(1-2s/N>0\). In either direction \(W_j\le(N+s)^j\), by the recurrence and the first digit formula. Even the sum of the magnitudes of the two terms before division is bounded above by \((N+s)^j/D_{j-1}\). The driver tests that this bound is below \(2^{160}\) at every depth used. For the first two coordinates it checks separate 64-bit bounds and splits \(N^2/d_1\) by \(d_2\) into quotient and remainder before adding the signed term, handling also \(N^2\ge2^{64}\).

Five limbs in base \(2^{32}\) thus suffice. To multiply by the two limbs of a constant, use two passes of ordinary multiplication with carry. A limb product plus the existing limb and carry is at most \((2^{32}-1)^2+2(2^{32}-1)=2^{64}-1\). The shifted top carry can be dropped since the full nonnegative product fits. Addition or subtraction uses base \(2^{32}\) with carry or complement and is exact by the bounds above. The divisors before the last cut are less than \(2^{32}\), so long division may combine a remainder and one limb with a 64-bit operation. A nonzero remainder on a chosen digit fails the check. The last congruence uses a modulus less than \(2^{47}\). For the larger moduli accumulate the remainder in 16-bit chunks and use repeated doubling for the multiplication by the modular inverse. The extended Euclidean coefficients have absolute value at most the initial modulus and the products in those updates fit signed 64 bits, since each is a difference of two such coefficients. Every computed positive progression is covered.

For geometry, [channels.py](channels.py) uses the pair and triple counts to evaluate the area and energy, and [whole.py](whole.py) sums the changes of the signed square and cube of the height. The additional pair test in the latter program uses the minimum and maximum of twice the total area. These are \(A_0+h^2-2l^2\) and \(A_0+2r^2-h^2\), attained by putting all remaining Y's first or all remaining X's first. They must bracket some value in \([-2s,2s]\). In these bounds all cubic expressions fit signed 64 bits. The potentially larger Cauchy products are compared by both halves of an unsigned 128-bit multiplication when necessary.

## The large tree at 7,644

[fast_tail.py](fast_tail.py) runs the negative direction to the sixth cut. The first six increments are \(1,1,22,1936,9680,30830800\). Separate \(Q=637=7^2\cdot13\) from the last increment, leaving 48400. As in [the earlier calculation](eleven.md), \(Q\mid N^2\) and \(Q\) is coprime to the product of the remaining factors. Set
\[
 H=\frac{Q}{\gcd(Q,(N-r_1)r_2r_3r_4r_5)}.
\]
The sixth digit must be a multiple of \(H\), so substitute \(r_6=Ha\) in the congruence with modulus 48400 and solve for \(a\). Test the \(Q\) condition on the product as well.

To solve the congruences with the four small moduli \(m\) from 22 to 48400, construct a table for every residue \(x\). If \(g=\gcd(x,m)\), keep the period \(m/g\) and the inverse of \(x/g\) modulo \(m/g\). This includes the trivial period one. Both values fit in 16 bits and their use in the product with the reduced right side needs only 32 unsigned bits. Check the table on construction.

The final filter in this calculation intersects the possible seventh runs prime by prime. The required exponents of \((2,5,7,11,13)\) are \((13,3,2,7,1)\) at six and \((17,5,6,9,3)\) at seven. Compute the original continuants modulo each seventh power separately, where the largest modulus is \(11^9<2^{32}\), and solve the linear congruences for \(r_7\) as in [the earlier prime check](eleven.md). If the first positive solution exceeds \(s-r_1-r_3-r_5-2\), no continuation is possible. Check this after each prime, since intersecting progressions can only raise the first positive solution or make one impossible. For every retained six-run prefix, continue exhaustively on the CPU, including all seventh digits. Count separately the seventh digits that also meet the geometry test, for comparison with the full-width arithmetic at the same depth.

In the one-by-five control rectangle, the exact CPU search gives 42 six-run prefixes after geometry and zero passing the extra cut. In the first two starting lengths with unrestricted second lengths, 11 prefixes permit a total of 13 seventh digits and five satisfy the seventh geometry test. These five agree individually with the prime calculation. No eighth digit is possible for any of the thirteen.

## Full-width residue tables at 7,644

To reduce division costs in the second computation, [whole_cache.py](whole_cache.py) uses tables at the four complete moduli 22, 1936, 9680 and 30830800. In particular it does not split the last of these moduli. At every residue \(x\) of every modulus \(m\), the extended Euclidean algorithm supplies \(g,c\). Check \(g\mid m,\ g\mid x,\ 0\le c<m/g,\ cx\equiv g\bmod m\). These verify \(g=\gcd(x,m)\) and the required inverse even for \(x=0\), when the period is one. All 30,842,438 entries are checked at startup. The reduction maps a 128-bit value to the sum of the four base-\(2^{32}\) digits weighted by the corresponding powers of \(2^{32}\) reduced modulo \(m\), then reduces once more. The sum fits 64 bits since \(4m<2^{32}\). The specialization checks the full coordinate bound at 128 bits. At the seventh cut the verifier retains the general Euclidean method.

The table below compares the two implementations. The first count only includes six-digit prefixes admitting at least one digit in the next progression. The next column counts those possible seventh digits. The last count retains only the ones passing the seventh path test.

| First digit | Six | Seven | Seven with path test |
|---|---:|---:|---:|
| 1–2 | 11 | 13 | 5 |
| 3–208 | 34,101 | 47,315 | 17,686 |
| 209–236 | 168,277 | 271,794 | 92,236 |
| 237–700 | 137,590 | 206,243 | 68,849 |
| 701–2651 | 523,255 | 848,801 | 245,180 |
| Total | 863,234 | 1,374,166 | 423,956 |

The full-width check agrees separately on the last column in each of the five ranges. Both approaches reach zero at the eighth digit. The digit-generation arithmetic differs and both use the scheduling code in [reschedule.py](reschedule.py). The checks use different batch sizes and different retry subdivisions. Each timeout or unresolved work limit is an incomplete calculation. All cases included here completed.

## Other rows and reproduction

For the five smaller GPU trees in the table below, [depth.py](depth.py) uses a different scaled calculation and CPU continuation. At 25,640, 44,289 and 66,065 use [whole.py](whole.py) for the cross-check. Listed counts start at the depth shown and finish at the first impossible next digit. All eight nontrivial rows have matching counts over the common depths.

| \(B\) | \(s\) | Depth | Counts |
|---:|---:|---:|---|
| 5,796 | 3,680 | 5 | 166638, 179, 0 |
| 5,796 | 5,209 | 5 | 437852, 2876, 0 |
| 6,440 | 4,368 | 5 | 1015921, 8952, 2, 0 |
| 15,180 | 8,183 | 4 | 54368, 230, 1, 0 |
| 22,814 | 21,776 | 6 | 2874558, 837, 0 |
| 25,640 | 21,635 | 7 | 1822, 0 |
| 44,289 | 40,698 | 6 | 165633, 2, 0 |
| 66,065 | 49,673 | 6 | 41, 0 |

From a fresh PowerShell in the project root for each row below, set the indicated environment variables and use the launcher. The values are strings. Start with the multiplier files produced by [the bounded search](bounded.md). For example the group of 36 uses

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CHANNELS='all'
$env:BF_LENGTH='12'
$env:BF_SKIP='7644,25640,44289,66065'
$env:BF_CHUNK='300000'
$env:BF_SEC='360'
.\lab.cmd Run oeis-a256174
~~~

Every common prefix count in the independent group of 36 agrees, including the 29 direct searches. For the second check of the group of 36, replace BF_CHANNELS by BF_DEPTH, keeping BF_LENGTH and BF_SKIP. Increase BF_SEC to 900. For each other check use the following settings in its own shell with the same CPU mask. Run one job at a time. Check exit status zero and the completion line. A resource guard is an incomplete run. Do not mix the settings for different checks.

| Calculation | Variables |
|---|---|
| 25,640 | BF_TABLE=channels BF_LENGTH=12 BF_CASE=25640 BF_BREAK=1 BF_GATE=2 BF_CHUNK=200000 BF_LANES=4 BF_SEC=600 |
| 44,289 | BF_TABLE=channels BF_LENGTH=12 BF_CASE=44289 BF_BREAK=1 BF_GATE=2 BF_CHUNK=400000 BF_LANES=16 BF_SEC=600 |
| 66,065 | BF_TABLE=channels BF_LENGTH=12 BF_CASE=66065 BF_CHUNK=800000 BF_DEPTH_TO=6 BF_SEC=450 |
| Each of the three preceding rows | BF_WHOLE set to the respective B, BF_SEC=600 |
| 7,644 | BF_FAST=2 BF_SEC=3600 and the range below |
| 7,644 cross-check | BF_WHOLE=7644 BF_INDEXED=1 BF_SEC=3600 with the same ranges |

For 7,644 use BF_FROM and BF_TO for the two inclusive endpoints of each first-digit interval in the preceding table, and leave BF_UPTO unset. In the fast calculation use BF_CHUNK=5302 for 1–2 and 209–236, 53020 for 3–208, and 106040 thereafter. For the whole-coordinate check use BF_CHUNK=21208 for 209–236, and the default otherwise. The different batch sizes change the scheduling but leave the digit sets unchanged.
