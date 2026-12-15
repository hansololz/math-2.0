# All-length search at \(B=272\)

**Informal computational proof.** At \(B=272\) the minimum is **546 moves**. The independently checked multiplier list and the two original charge calculations agree on 41 input rows and 38 survivors. The two word searches below exclude 37 of the 38. The [prefix congruence and two independent enumerations](prefix.md) exclude the last row at \(s=243\), for every admissible length 51 through 60. The [usual construction](problem.md) attains 546.

## Reconstruction

Use [the same project-root command and affinity controls](range271.md#reproduction) for each group. Set a fresh environment on each invocation and use a sufficient time allowance, for example `BF_SEC=2700`. Read the final counts as well as the process exit status. Use `BF_RANGE_CHECKS=284` to compare both preparations. The row identifiers in the table are \(s,n_{17}\). Set both the lower and upper subtotal to \(s\) and the signed filter to \(n_{17}\). A fresh run of the final code can have different intermediate counts if additional necessary conditions are enabled.

For the first 21 survivors use `BF_MID=272` and `BF_PEAK=272` separately. The groups are \(2s-k_0\le268\) and \(269\le 2s-k_0\le302\), with 16 and 5 rows respectively. Both methods report no unresolved row in either group.

For the other 17, the common streaming setup is

~~~powershell
$env:BF_NET='272'
$env:BF_PRIME='17'
$env:BF_WINDOW='1'
$env:BF_CYCLIC_FEE='1'
$env:BF_LS='215'    # replace for each row
$env:BF_HS='215'
$env:BF_SIGNED='-27'
~~~

* **Cyclic** uses only the above settings.
* **Tight** adds `BF_TIGHT=1 BF_RUN_ARC=1`.
* **Width** uses Tight and adds `BF_WIDTH=1`.

The independent midpoint setup uses `BF_MID=272 BF_RUN_ARC=1 BF_CYCLIC_FEE=1` and the same three row selectors, with no streaming options. **Single** adds `BF_SINGLE=1 BF_WIDTH=1`. **Climb** uses Single with `BF_DOMINANT=1 BF_SIDE=1 BF_PIVOT=1 BF_RAY=1`. The largest height reached at the negative endpoint in this check was 7, below the required 60. A method name in the table indicates a finished exclusion.

| \(s\) | \(n_{17}\) | Streaming | Midpoint |
|---:|---:|---|---|
| 202 | 23 | Cyclic | Midpoint |
| 203 | 13 | Cyclic | Midpoint |
| 207 | −31 | Width | Single |
| 207 | −84 | Cyclic | Midpoint |
| 209 | 108 | Cyclic | Midpoint |
| 211 | −74 | Cyclic | Midpoint |
| 211 | −75 | Cyclic | Midpoint |
| 213 | 64 | Cyclic | Midpoint |
| 215 | −27 | Tight | Midpoint |
| 217 | −33 | Cyclic | Midpoint |
| 219 | −71 | Tight | Single |
| 220 | 34 | Width | Single |
| 224 | −10 | Width | Single |
| 224 | −63 | Width | Single |
| 230 | 32 | Width | Single |
| 237 | −60 | Width | Climb |
| 243 | −18 | [raw prefix](prefix.md) | [primitive prefix](prefix.md) |

## Reasons for the additional tests

The [cyclic prices](cyclic.md#prices-at-272) are used with the [streaming grammar](center.md) and the [midpoint grammar](range219.md). Tight uses the refinement in the price note. Single makes a different relaxation. An internal isolated high with two known light neighbors cannot be part of a maximal vanishing gap unless it vanishes on its own. Only the equality alternative can use its payment. Credit that digit by \(\lceil bw/J\rceil\) in the notation of the price note. Do the same for partial powers of 2. Use the full payment for every other high. Splitting a word can only increase the total allowed credit before capping, since a newly created boundary relaxes the test. [The path bounds](arc.md) supply both additional geometry tests.

The midpoint check uses two further observations for the guards in [Middle.cs](Middle.cs).

* A resonant separator contains a pure vanishing string of 17-high digits. Its mass is a multiple of 17 strictly larger than its net excess, which is at least 108. The mass is therefore at least 119. Two such separators cannot fit at the small cutoff when \(s<238\).
* Any integral atom with three successive separators between exposed lights has at least four lights and six further digits. A single 17-high digit cannot vanish modulo 17 since \(17^2>s\). As the atom has zero height change, \(k\ge |n_{17}|+10\) in this case. Use this improved lower bound together with the original \(k_0\) when pricing those three separators. For example, at \(s=220,n_{17}=34\) the high-count price at 7 rises to 30 since \(k\ge44\) and \(n_7=-39\). The required total is now at least \(90+3\cdot108>440-44\). The per-digit deductions in the bound 108 use the full payment table, so the change of caps cannot lower that bound.

## The last row at 243

The signed exponents at \(2,3,7,13,17\) are \(21,5,-50,50,-18\) and the allowed length range is \(51\le k\le60\). In the direction from \((1,1)\) the 13-height must rise by 50, so the loss from the maximum possible increase is at most \(k-50\). A high spends one unit, a light that drops spends two, and a light with zero change spends one. There must be at least one high. The energy \(E=2125530\) implies that all digits are below 169 and the first is at most 102.

For \(k\le53\) a leading light would drop immediately. A second consecutive light would drop again. A high immediately after the drop would see a unit top and bottom divisible by 13, hence leave the top a unit since no high is divisible by 169. That first drop and high have spent three units, with no way for the next step to gain. Thus the word begins with highs. A single starting high cannot align the first light, since \(N/13\equiv5\bmod 13\) and the least aligned digit would be 104. A drop after this single high would again exhaust the three units and force another non-gain. At least two initial highs are therefore required, ruling out \(k=51\). The first light after the initial highs must have input with zero top modulo 13, as a drop costs two more units.

For \(52\le k\le53\) the leading string has two or three highs. Applying the matrices modulo 13 to \((1,1)\) shows its digits sum to at least \(4\cdot13\). Charge \(\min(48,12r/13)\) to each 13-high, and reduce the 3 charge at 39 to 2 to retain disjointness. [cyclic.py](cyclic.py) checks these finite cases and the 3 price. At 13 only credit the larger of the two runs of consecutive highs touching the ends of a subword, by total charge. An intersection with the required initial string must touch one end of the subword, allowing reversal. The maximum is subadditive because the selected end segment either lies in one part or hits the boundary of both parts.

The split options for these experiments are `BF_MIN_K=52 BF_MAX_K=53 BF_EARLY13=1`, then 54 alone and 55 through 60 separately without the extra endpoint rule. Preparation is not an exclusion.

## One required climb

For a nonzero signed height \(n_p\) at a simple core prime, one can try to exclude just the first visit to \(|n_p|\) from the endpoint with the positive required change. The two endpoints use \((1,1)\) and \((1,-1)\) as in [the peak decomposition](center.md#splitting-at-the-peak). A path to a positive height has a first visit. Pairing each decrease with its first recovery gives the same integral gaps between exposed lights as in the two-ended search. The first visit ends in a gain. The one-ended test does not combine endpoint estimates and must return pending if it reaches the required height.

In the midpoint checker, `BF_DOMINANT=1` takes that one endpoint for a singleton row. After the short integral table is complete, it can join each short ascent immediately with all compatible short integral tails, testing both cutoffs on the output. A head at current height \(g<|n_p|\) and mass \(m\) must be retained for later joins with an integral tail of mass at least \(s+1\) only if \(m+s+1+|n_p|-g\le 2s\). This follows since a tail has zero height change and each remaining gain requires one further positive digit. The initial prefix is included. The original price, length and energy bounds still apply.

In the streaming checker, `BF_NEAR7=1` specializes the same one-ended check to \(s=243\), where the reverse direction must gain both 18 at 17 and 50 at 7. On any anchored prefix of \(j\) digits compute the unnormalized image of \((1,-1)\) by the successive integer matrices
\[
 \begin{pmatrix}r&N\\N&0\end{pmatrix}.
\]
If the two coordinates have common 7-adic valuation \(a\), the actual height is \(a-j\). Thus \(2j-a\le k_1-50\) is necessary. Starting with a primitive pair at 7, the common valuation at one step is at most two by the adjugate identity since \(v_7(N^2)=2\). Dividing these common factors out at each step computes exactly the same deficit. This extra check applies only to reverse prefixes. It never requires an arbitrary interior product to have a gain at 7.

The optional midpoint side indices use a separate fact. A nonsingleton pivot is a closed atom containing two lights and a pure high pole. Therefore it has net excess at least \(\rho\), mass at least \(p(\lfloor\rho/p\rfloor+1)+2\) and length at least four if \(p^2>s\), at least three otherwise. A pivot of mass greater than \(s\) must be nonsingleton. The option `BF_SIDE=1` groups the sides of such a pivot by combined length and then by net excess. Adding `BF_PIVOT=1` allows the same grouping for all nonsingleton pivots. In that case the two sides need not have combined mass less than \(s\). The midpoint inequalities and total mass bounds are checked on each actual join.

For the optional `BF_RAY=1` test in the one-ended checker, consider an integral product of mass \(m>s\) and length \(j\) with nonzero top left modulo the core prime. It cannot be used as a separator. No larger integral product uses it as a side, since midpoint sides have mass at most \(s\). The only remaining use is between a short ascent head and a new exposed light. The needed projective input is the kernel of the first row modulo \(p\). The code computes it before forming the integer product by applying adjugates backwards to the final ray with zero top. For each projective input take the largest net cost allowed by any stored head of matching ray, reserving mass for all unearned gains and runs for the head, interval and unearned gains. The superadditive cost bound permits rejecting the join if even the sum of the three component costs exceeds this maximum. Products with zero top left modulo \(p\) bypass this test.

## An unfinished streaming attempt

For `BF_CONTEXT=1` in the compact negative climb, a large integral interval may acquire preceding atoms before its first use outside an integral product. Two large pieces cannot fit. The outside use must be either in a resonant separator, with input ray \((1,0)\), or with a stored short climbing prefix. Seed the possible rays with cost zero at \((1,0)\) and the least net prices of those short prefixes on their respective rays. Any nonsingleton atom already costs at least the discounted separator minimum, so cap the costs there and relax the ray transitions of single highs. With nonnegative costs a shortest path can be simple, so \(p\) passes suffice for \(p+1\) rays. The cost obtained at the kernel of the first row is a lower bound on what needs to be spent outside the large interval.

For the 52–53 experiment, the time guard stopped this route after more than 4,448,059,731 joins without completing the first streaming phase. No exclusion follows from it. The [direct prefix congruences](prefix.md) take a different route via the large positive exponent at 13.
