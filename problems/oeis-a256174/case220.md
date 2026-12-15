# The 196 row at \(B=220\)

**Partial computation.** The reverse prefix checks exclude \(31\le k\le37\). The open part of this row is \(38\le k\le50\). These results do not settle the minimum at 220.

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
 9R^2(A-A_0)^2+
 \big[J-J_0-3(M+t)(A-A_0)\big]^2
 \le 4R^3(E-E_0).
\]
For the first absolute value use the lower bound \(\max(0,|A_0|-36)\). For the second the raw checker takes the distance of \(|3(M+t)A_0-J_0|\) from the six values \((6N\pm3t)a\), \(a=28,32,36\), reduced by 36000 and clipped below at zero. The primitive checker takes distance from \(6Na\) with tolerance \(36000+108t\). The weaker latter bound avoids any dependence on the sign convention for reversal.

## Reproduction

The raw CPU check counts 1, 76,833, 3,666,773, 120,007,901 and 2,885,237,302 visits for lengths 31 through 35 respectively. All five completed with no return. The two GPU enumerations also cleared 36. These are the greatest depths reached in the two enumerations before the last-digit check, including the check when it rejects the entire last level.

| Required runs | Primitive GPU | Raw GPU |
|---:|---:|---:|
| 31 | 0 | 0 |
| 32 | 23 | 23 |
| 33 | 27 | 27 |
| 34 | 32 | 31 |
| 35 | 33 | 33 |
| 36 | 34 | 34 |

From a fresh project-root shell with [the common affinity setup](range271.md#reproduction), use `BF_EVEN220=35 BF_SEC=1500` and invoke `.\lab.cmd Run oeis-a256174`. The independent check uses mask 12 and `BF_AUDIT220=35 BF_SEC=600`. Check the reported completed lengths and any pending flag.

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

The first digit is between 1 and 76. To check a subinterval of these digits at 37, supply both `BF_FIRST_DIGIT` and `BF_LAST_DIGIT`. The optional `BF_DESCEND=1` tries the largest ones first. A line beginning `first digit done` records a completed branch. For a single first digit one can also restrict the second digit with `BF_SECOND_START` and `BF_SECOND_END`. The new progress messages give both inclusive bounds. A partial second-digit check alone cannot exclude a first digit.

The 37-run coverage is the **union** of the following completed branches. It has a smaller overlap check at the boundary. Unlike lengths 31 through 36, this length has not had two complete passes.

| First digit in reverse | Kernel | Largest depth for this part |
|---|---|---:|
| 1 through 28 | Primitive | 35 |
| 29 through 76 | Raw with extra test at 11 | 29 |

To reproduce, use `BF_FROM=37 BF_AUDIT220=37 BF_SEC=2400` on mask 12 for each pass. First set `BF_FIRST_DIGIT=1 BF_LAST_DIGIT=28`. Separately set `BF_FIRST_DIGIT=29 BF_LAST_DIGIT=76 BF_DESCEND=1 BF_RAW220=1 BF_CHECK11=1`. Require completion of all digits in each range. The original longer runs reached their time limits after covering these subranges. The raw pass also completed digit 28, with the running maximum depth then 32. The raw control with the extra test at 11 reached depths 0, 12, 15 and 18 at lengths 31 to 34.
