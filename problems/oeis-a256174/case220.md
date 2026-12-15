# The 196 row at \(B=220\)

**Partial computation.** The reverse prefix checks exclude \(31\le k\le39\). The open part of this row is \(40\le k\le50\). These results do not settle the minimum at 220.

The row has \(N=48620\), \(s=196\), \(31\le k\le50\) and signed exponents \((-59,22,-12,-1,13)\) at \(2,5,11,13,17\). Its options have \(D_3=2359850\), \(E=899972\) and \(|d_2|\in\{14,16,18\}\). These searches deliberately keep 18 even though [the fifth count](endpoint5.md) excludes it separately.

## Projection at 2

Use the [prefix congruence](prefix.md) from the negative end, starting with \((1,-1)\). At prefix length \(j<k\) require
\[
 2^{q_j}\mid x_j,\qquad q_j=\max(0,4j+2-(2k-59)).
\]
The [raw search](Even220.cs) stores \(x_j,Ny_j\) after division by \(2^{q_j}\). Both are integral since \(Ny_j=N^2 x_{j-1}\) for \(j>0\). The increment \(q_{j+1}-q_j\) is at most four. Solve the linear congruence for the next digit by rescaling it to modulus 16 and using the full residue table. Computation uses two unsigned 64-bit limbs with explicit carry, dropping the known common factor at each step. The low bits are exact, even for the initial negative value in two's complement. Refill from the word with full integers before fewer than four known bits remain. If the prefix reaches \(k-1\), the two parity sums leave at most one final digit. Evaluate the original recurrence on that completed word in chronological order.

The [second search](audit220.py) uses primitive pairs with 160 low bits initially. If the remaining loss allowance is \(D\), the next unnormalized top must be divisible by \(2^{\max(0,6-D)}\), by subtracting the common exponent already removed from the raw condition. Divide out the actual common factor (at most four powers per step) and debit the loss. For \(k\le35\) the initial precision exceeds \(4k+6\). The updates use base \(2^{32}\) with unsigned 64-bit intermediate sums. When only one digit remains require the last completed parity sum to be 196 and the unique return to height zero to give exactly the required energy. If any prefixes still survive, the program stops without claiming exclusion. The capacity check splits the input into disjoint parts and repeats the entire overflowing group. Each device call can produce at most \(196\cdot8000000<2^{32}\) children.

## Counts of even digits

One has \(\sum\min(2,v_2(r))\le 2k-59\) by [the digit valuation bound](finite.md). For each parity class whose remaining subtotal differs in parity from the number of remaining digits, reserve at least one even digit.

This already settles \(k=31\) by hand. The first reverse digit must satisfy \(r-N\equiv0\bmod8\), hence \(r\equiv4\bmod8\). That spends two of three. Its group has 16 positions with even total and needs another even digit. The other group has 15 positions and needs an even digit too.

This argument is **Lean-verified** as `Boomerang.Projection.Cyclic.exclude31` in [Proof.lean](Proof.lean). Its hypotheses are positivity, length 31, two even parity totals, the returning fold at 48620, and \(2^{59}(x_{31}b)=48620^{31}a\) with \(a\) coprime to 2 for the forward raw top. The proof uses the transpose to force divisibility at the reverse end. It derives \(16\mid x_{31}\) by counting even digits, contradicting that equation.

## Prices on the other primes

Use [credits220](cyclic.py) for payments at \(5,11,17\) and assign the unallocated remainder to 13 on its multiples, after the listed 2 payment as well. The sum is bounded by \(r-1\) on every digit. At primes \(5,11,13,17\) require totals \(b=16,52,60,32\) respectively. The [preparation](even220.py) checks that each high payment is at least \(p-1\), that \((31-|n_p|)(p-1)\ge b\), and that no cheaper high string has vanishing continuant at that prime. Including the empty string, it checks 865, 382, 17 and 12 lists.

By the [cyclic test](cyclic.md), either there are \(k-|n_p|\) high digits or there is a vanishing maximal cyclic block of highs. With \(h\) highs already present, the equality alternative allows credit \(\lceil bh/(k-|n_p|)\rceil\). For a block, give full credit if any one high string already costs at least \(b\). Otherwise give credit on both the initial and the current terminal high strings, since the required block must meet the unseen part. Take the greater of these allowances, capped at \(b\). In the equality case the residual payment is bounded by the sum of the payments on unseen highs. In the block case the same holds by considering the part of that one block inside the prefix. Thus the sum of remaining charges cannot exceed the remaining ordinary excess.

## Geometry

Use the height, energy and twice-area tests of [the prefix note](prefix.md), replacing the twice-area cap 26 with 36. Since \(2\cdot77^3>E\), the absolute height is at most 76. For a prefix ending at time \(t\) write \(A_0=2\int_0^t w\), \(J_0=12\int_0^t u w(u)\,du\), where \(w\) is the signed height and \(M=392\). Put \(R=M-t\). The analogous complete quantities satisfy \(J=6sA-12d_3\) in the original orientation by [the path identities](arc.md). From the row-sum estimate there, \(\big||d_3|-N|A|/2\big|\le3000\) for these options. Under reversal or exchange of the letters either sign may be used.

Project the remaining height onto the constant and the centered time function on the remaining interval. Orthogonality gives
\[
 3R^2(A-A_0)^2+
 \big[J-J_0-3(M+t)(A-A_0)\big]^2
 \le 4R^3(E-E_0).
\]
For the first absolute value use the lower bound \(\max(0,|A_0|-36)\). For the second the raw checker takes the distance of \(|3(M+t)A_0-J_0|\) from the six values \((6N\pm3t)a\), \(a=28,32,36\), reduced by 36000 and clipped below at zero. The primitive checker takes distance from \(6Na\) with tolerance \(36000+108t\). The weaker latter bound avoids any dependence on the sign convention for reversal.

### Correction on 2026-12-15

The original prefix checks used coefficient 9 instead of 3 on the squared area term. Those old exclusions are withdrawn. The orthogonal basis on the remaining interval consists of the constant 1 and time minus its midpoint, of squared norms \(R\) and \(R^3/12\). Their inner products with the height are \((A-A_0)/2\) and \((J-J_0-3(M+t)(A-A_0))/12\). Multiplying the projection inequality by \(12R^3\) gives 3. A single final unit step already gives equality with this coefficient. All four prefix programs have been corrected. The separate 31-run parity proof is unaffected.

## Remaining charges from the projective ray

[reach220.py](reach220.py) replaces the block prices above with minimum prices of walks of a prescribed length. This proof uses only the reverse recurrence and the multiplier. A run of length \(r\) from height \(z\) to \(z+r\) costs at least
\[
 |z|^3+((z+r)^3-z^3)+|z+r|^3\ \ge\ r^3/2
\]
in energy including the approach from zero and final return, by unit speed. Reflect for downward steps. Thus \(r\le121\). The charge at 5 is \(\min(20,r-1)\) on multiples and zero otherwise. Of 11, 13 and 17 at most one divides \(r\). If present it gets the remaining \(r-1\) after the 5 charge. The sum is at most \(r-1\).

For each prime \(p=11,13,17,5\) the required gain from the negative end is respectively \(z_p=12,1,-13,-22\). Start at \((1,-1)\), and divide out all common powers of \(p\) after each raw step. If \(c\) powers were removed at a step its gain is \(c-1\). Write \(T=N/p\), and take the bottom/top ratio of the primitive vector modulo \(p\), using \(\infty\) when the top vanishes. The terminal ratio must be \(-1\). Use the following graph.

* For a multiple of \(p\), apply the invertible matrix with rows \((r/p,T),(T,0)\) at gain 0.
* Otherwise a finite ratio goes to 0 at gain \(-1\).
* From \(\infty\) on a nonmultiple, the top was \(px\) and the bottom a unit \(y\). Divide the raw step by \(p\), leaving \((rx+Ty,pTx)\). If the top is a unit the new ratio is 0 and the gain is 0. Otherwise \(x\) is a unit. One further division gives unit bottom, so allow every nonzero ratio including \(\infty\) at gain 1.

Minimize total charge on this graph by number of steps, starting ratio and required signed gain, with the final ratio prescribed. For a prefix of \(j\) digits with \(C\) powers removed, the remaining gain is \(z_p+j-C\) over \(m=k-j\) steps. Each actual continuation induces a walk for every prime. Consequently the sum of the four minima cannot exceed \(392-t-m\) after consuming mass \(t\). Values at least 1000 can be replaced by 1000 since the entire available mass is 392.

The kernel starts with precisions 8, 8, 7 and 12 powers at these primes. A high step divides the matrix entries directly. Other common divisions reduce precision by at most two powers. If a step could use the last available power, keep the old lower bound minus the actual charge, floored at zero, and use this weaker update for the rest of that prime's walk. This follows by prepending the step to any feasible suffix. All moduli are below \(2^{30}\), both entries after one step are below \(2^{47}\) before reduction, and the starting charges, loss of precision and cumulative raw valuations fit their separate fields of 10, 6 and 8 bits.

### Extra dyadic test

Once \(q_j>0\), put \(U_j=x_j/2^{q_j}\), \(V_j=Ny_j/2^{q_j}\). Up to the penultimate digit the next pair obeys
\[
 16U_{j+1}=rU_j+V_j,\qquad V_{j+1}=(N/4)^2 U_j .
\]
Let \(a,b\) be the respective 2-adic valuations capped at four, including value four at zero. For a nonfinal step it is necessary that \(b=\min(4,a+v_2(r))\). Then the new second valuation is \(a\). Allow any new first valuation. At the penultimate prefix \(U_{k-1}\) is odd by the exact valuation of the final bottom, and the last digit must satisfy \((r+N)U_{k-1}=-V_{k-1}\). Thus \(a=0,\ b=\min(4,v_2(r+N))\). Enumerate the 16 residue classes of each digit, retaining possible parity pairs of the remaining excess sums on alternating positions. At each step the two position classes swap. The kernel can test the two known parity bits against this table with `BF_FUTURE220=1`.

### Restricting the following digits

The optional `BF_TAIL220=1` mode also enables the parity table. If \(V_j\) is odd, \(U_j\) must be odd, and the next digit must be odd. Then \(V_{j+1}\) is odd, so the rule propagates through the entire suffix, including the final relation. The checker switches to the minimum prices on the graph restricted to odd digits as soon as this is known. The light edges still allow every listed outcome. As a sample, with 29 digits to go from ratio zero at 13 and required gain 11, the unrestricted price is 61 and the restricted price is 98.

[The additional test at 11](pole220.py) is enabled by `BF_POLE220=1`. Suppose \(m>3\) digits remain, the required gain \(g\) at 11 is positive and the current ray is finite. A continuation must reach the infinite ray at least once to gain. Charge one unit of loss for a high digit and two for a light before first reaching this ray. This includes the high step that first reaches it. These losses total at most \(m-g\), since each step has nonnegative loss equal to one minus its gain.

For \(d=m-g<14\) compute the minimum cost to first reach infinity with loss at most \(d\). Count \(r-1\) minus the fees for 5, 13 and 17 on each step. The resulting bound applies to **all excess remaining after these three fees**, as does the ordinary 11 bound. Take the maximum of these two bounds, then add the minima for 5, 13 and 17. This tests the necessary total even when the individual minima are attained by different digit lists.

The base table allows any length and ignores the conditions at 2. The cost of a light resetting to ray zero can be taken as zero, attained by 1. In three further layers impose the dyadic restriction on the first three digits or until the first pole, whichever is earlier. If \(a=v_2(U_j)<4\) then \(2^a\mid V_j\). Put \(X=V_j/U_j\) in the 2-adic integers. For a viable nonfinal step, the new top valuation \(a'\le a\), because the new bottom has valuation \(a\) and at least one digit follows. This also excludes a vanishing next top. Thus
\[
  c=v_2(r+X)=4+a'-a\in[1,4],\qquad
  X'=\frac{2^{4-c}(12155)^2}{(r+X)/2^c}.
\]
Knowing \(X\) to \(b\ge5\) bits tests the valuation and supplies at least \(b-4\) new bits. Use layers of 5, 9 and 13 bits in that order. At 5 bits the next layer is the base table, so all light options have the same continuation before the cost of the digit.

To look up the bound after a step, read 20 bits at the parent's offset \(q_j>0\) from each raw coordinate. This suffices for four bits lost in the step, at most three further bits divided out and the 13 ratio bits. The square of an odd integer is 1 modulo 8. Thus an odd top is its own inverse modulo 8 and three iterations \(i\gets i(2-xi)\) suffice. Arithmetic modulo \(2^{32}\) preserves the required bits. The kernel skips this test when the loss, precision, ray or valuation is outside the stated range.

With `BF_POLE220=1` added to the controls below, the CPU checks 16,381 walks reaching infinity using full integers at 11 and reverse-generated dyadic residues. The GPU checks 32,768 table queries against the direct Python ratio calculation at bit offsets 1 to 140, with 6,906 results of 1000. The odd-only graph has its own 78,000 inverse tests per prime.

## Reproduction

In fresh shells with the [common affinity setup](range271.md#reproduction), use `BF_REACH220=1` for CPU controls and `BF_REACH220=2` for device controls via `.\lab.cmd Run oeis-a256174`. The first checks the projection on 268,284 tails of all 17,576 balanced words through \(s=8\), and the dyadic table on all 1,118,480 residue sequences of lengths 1 through 5 by reverse calculation modulo \(2^{16}\). It also compares the odd-prime graph with lifted steps and 78,000 inverse tests per prime. The device check compares 107,266 actual state updates with full-integer computations, including the fallback after precision loss.

The corrected GPU search uses the raw recurrence at 2, geometry above and the four projective prices. It uses buffers of 12,000,000 prefixes, so the number of generated children is at most \(121\cdot12000000<2^{32}\) in a launch. A capacity overflow splits and repeats the entire group. Reaching the last-digit test with all terminal conditions satisfied triggers an error requiring further checking. The counts of visits include retried groups.

| Runs | Largest depth retained | Visits including retries |
|---:|---:|---:|
| 31 | 0 | 0 |
| 32 | 12 | 31,653 |
| 33 | 13 | 1,620,310 |
| 34 | 15 | 28,950,109 |
| 35 | 16 | 1,866,015,424 |
| 36 | 17 | 18,801,531,244 |
| 37 | 18 | 380,621,897,094 |
| 38 | 18 | 680,308,418,729 |
| 39 | 20 | 2,468,084,241,051 |

Use `BF_FROM=31 BF_REACH220=37 BF_SEC=1200` and `.\lab.cmd Run oeis-a256174` on mask 12. For 38 use `BF_FROM=38 BF_REACH220=38 BF_FUTURE220=1 BF_SPLIT=8 BF_SEC=4500`. For 39 use `BF_FROM=39 BF_REACH220=39 BF_TAIL220=1 BF_POLE220=1 BF_SPLIT=8 BF_SEC=6440`. All three runs terminated with no candidate at any length. See the [log](log.md) for timings and later checks.

## Other implementations

An independent corrected run with `BF_EVEN220=35 BF_SEC=1600` gave no pending word at 31 through 35. For 35, [Even220.cs](Even220.cs) visited 5,739,714,139 prefixes and reached depth 34.

The following alternatives also use the corrected area coefficient. The earlier split coverage at 37 was computed with the erroneous coefficient and does not count toward a proof. The [log](log.md) preserves the old ranges.

### Alternate raw kernel

[raw220.py](raw220.py) uses the same scheduler and fee data as the primitive check, with a different integer recurrence and representation. It retains the unscaled pair \(U=x_j,V=Ny_j\) modulo \(2^{160}\). Both values are divisible by \(2^{q_j}\). Read up to four bits starting at offset \(q_j\) from each and solve \(rU+V\equiv0\bmod 2^{q_{j+1}}\). The modulus after canceling \(2^{q_j}\) divides 16. The updates \(U'=rU+V,\ V'=N^2U\) use five unsigned 32-bit limbs. Each unsigned 64-bit intermediate fits, since \(N^2<2^{32}\) and each incoming multiplication carry is less than \(N^2\). The negative seed is encoded by reduction modulo \(2^{160}\).

When the last digit is forced, this kernel tests the complete energy, area and time moment. In coordinates facing upward on the penultimate digit, the height \(w>0\) must descend to zero in exactly \(w\) steps. The additions to twice-area and to the time moment are \(w^2\) and \(6tw^2+2w^3\). A surviving candidate triggers an error requiring further checking. In the primitive kernel the extra test on the last digit \(r\) is instead \((r+N)x+Ny\equiv0\bmod 2^{16}\), using the pair just after the penultimate update before common-factor removal. Return on the negative ray implies that its final entries are opposite. At least 16 reliable bits remain even at \(k=37\).

The raw kernel omits the equality alternative at 13 and 17. For each such prime, \((k-|n_p|)(p-1)+160-b>392-k\) at every length it checks. At 37 the same is true also at 11, since \(25\cdot10+108=358>355\). The primitive kernel omits all three equality alternatives at 37. In these cases the credit need only allow for a vanishing block.

Use `BF_AUDIT220=36 BF_SEC=430` and rerun with `BF_RAW220=1` for the alternate check. To explore 37 alone set both `BF_FROM=37` and `BF_AUDIT220=37` with an increased time allowance. The optional `BF_FIRST_DIGIT` selects the starting digit in reverse chronological order. A partial pass covers only the explicitly completed first digits.


### Splitting the 37-run check

In the raw kernel, `BF_CHECK11=1` also tracks the raw top and bottom modulo \(11^8=214358881\), starting on \((1,-1)\). The same multiplier has exponent \(-12\) at 11. Thus [the reverse prefix rule](prefix.md) applies simultaneously at 2 and 11, in the same orientation. After adding a digit to a prefix of \(j\) digits, the new top must vanish modulo
\[
 11^{\min(8,\max(0,2j+15-k))}.
\]
The products before reduction are below \((48620+196)11^8<2^{44}\). Only the 2-part uses the scaled variable \(V=Ny\). The 11-part stores \(y\) directly.

The first digit is between 1 and 76. To check a subinterval of these digits at 37, supply both `BF_FIRST_DIGIT` and `BF_LAST_DIGIT`. The optional `BF_DESCEND=1` tries the largest ones first. A line beginning `first digit done` records a completed branch. For a single first digit one can also restrict the second digit with `BF_SECOND_START` and `BF_SECOND_END`. The progress messages give both inclusive bounds. A partial second-digit check alone cannot exclude a first digit.
