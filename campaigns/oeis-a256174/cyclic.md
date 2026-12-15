# A cyclic test at a prime power

Use the symmetric matrices from [the all-length calculation](finite.md) in product order. Fix \(q=p^e,\ N=qT\) with \(p\) prime and \(p\nmid T\). For a digit \(r\) use \(g_r=\gcd(q,r)\) and write
\[
 M_r=\begin{pmatrix}r/g_r&N/g_r\\ N/g_r&0\end{pmatrix},
 \qquad D=\prod_r (N/g_r).
\]
Thus \(M=\prod_r M_r\) is the original rational product scaled by \(D\), with determinant \((-1)^kD^2\) for \(k\) digits. A high digit is a multiple of \(q\). All other digits are light for the purposes of this note.

Suppose the original product has equal row sums \(L\). Write \(u=DL\), an integer. The characteristic equation gives
\[
 u\,\operatorname{tr} M=u^2+(-1)^kD^2.
\]
For \(u\ne0\) both \(u\) and \(D^2/u\) are integers. In particular if \(p\mid u\) and \(pu\mid D^2\), the trace vanishes modulo \(p\).

Choose **any** light as the cut. Provided \(p\mid\operatorname{tr} M\), there is a nonempty maximal consecutive string of high digits on the remaining arc whose product has zero top-left entry modulo \(p\). On each side the string is adjacent either to another light or to the cut. It may cross the start of the original list. This conclusion and the sufficient divisibility test above are **Lean-verified** as `Cyclic.trace_block` and `Cyclic.return_block` in the namespace `Boomerang.Projection` in [Proof.lean](Proof.lean).

To see the reason, the product has the same trace after any cyclic permutation. Each light reduces to \((r/g_r)\operatorname{diag}(1,0)\), since the off-diagonal entry is divisible by \(p\) and \(r/g_r\) is a unit. Thus the trace modulo \(p\) is the product of all light coefficients and of the top-left entries of the high gaps between successive lights, including the gap across the original cut. The empty gap contributes 1. In each high gap the entry is the continuant of the digits \(r/q\) with square parameter \(T^2\). Start with \((x,y)=(1,0)\) and iterate \((x,y)\mapsto((r/q)x+T^2y,x)\), taking the final \(x\). The formula follows by multiplying successive high matrices and keeping the lower coordinate divided by \(T\).

## Application to multipliers

Write \(n=v_p(L)\) and \(d=\sum_r(e-\min(e,v_p(r)))=v_p(D)\). Then \(|n|\le d\) since \(u\) and \(D^2/u\) have valuations \(d+n\) and \(d-n\). For \(d>0\), exactly one of the following is true.

* If \(d=|n|\), the trace is a unit modulo \(p\). Exactly one of the two summands has valuation zero. At most \(|n|\) digits are light, so there are at least \(k-|n|\) high digits.
* If \(d>|n|\), a cyclic high gap must have zero continuant modulo \(p\).

With no light, all \(k\) digits are high. Consequently any nonnegative price allocation to \(q\)-high digits with minimum price \(c\) must pay at least the smaller of \(c\max(0,k-|n|)\) and the cheapest vanishing high string. In finding the latter price one must allow strings across the original boundary. In particular a parity bound on an ordinary interval need not hold on a wrapped interval of an odd-length word. This valuation interpretation is separate from the formal integer identities.

## Controls

[cyclic.py](cyclic.py) compares the full integer matrices with the cyclic formula and tests both valuation conditions on all returns. Run from the project root with the campaign affinity settings.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CYCLIC='6'
$env:BF_SEC='60'
.\lab.cmd Run oeis-a256174
~~~

The run checks 183,540 words of length through six containing at least one light. It uses the six triples \((p,q,T)\) in the script and digits from \(\{1,p,q,2q,3q,q+1\}\). Of these words 65,140 have a vanishing gap and 78 give returns. The control does not impose balance or the cost of a shorter return.

## Application at 275

Use the candidate with \(B=275,s=247,k\ge29,n_5=-39\). Here \(N=75900=25\cdot3036\). A digit \(r\) has \(r-1\) units available. Charge 3, 2 and 10 units respectively for divisibility by 4, 3 and 11. The fee for 5 is 4 on multiples of 5 that are not multiples of 25, the whole remainder on multiples of 25 and zero otherwise. Checking \(1\le r\le247\) gives nonnegative remaining budgets and fees at least \(4\min(2,v_5(r))\). On multiples of 25 the fees in order are
\[
 24,\ 49,\ 72,\ 96,\ 124,\ 147,\ 174,\ 196,\ 222 .
\]

If \(d=39\), the sum of truncated valuations equals \(2k-39\ge19\), giving at least 76. Otherwise \(d>39\), so a vanishing high gap is necessary. Every positive list summing to at most 3 has nonvanishing continuant modulo 5 with parameter \(3036^2\equiv1\). Each high fee is at least \(24r/25\), giving at least 96 in this case. Thus the mandatory total outside the core 23 is at least \(3+2+10+76=91\), using the ordinary requirement of a high for each remaining power. The discounted 23 separator has cost at least 132 by the ratio enumeration. Now \(91+3\cdot132>465=2s-29\), so the two-separator midpoint calculation applies. The charge check is in [cyclic.py](cyclic.py). The independent streaming check uses the previous charges.

## Prices at 272

For \(N=272\cdot273=16\cdot3\cdot7\cdot13\cdot17\) take 17 as the core. Use zero fees on nonmultiples in the first three rows of this table.

| Power | Fee on a digit \(r\) | Lower bound from a pole | Lower bound \(J\) at equality |
|---|---|---:|---|
| 3 | \(\min(6,2r/3)\), except 2 on 21 | 6 | \(2\max(1,k_0-|n_3|)\) |
| 7 | \(\min(30,6r/7)\) | 30 | \(6\max(1,k_0-|n_7|)\) |
| 13 | \(\min(24,12r/13)\) | 24 | \(12\max(1,k_0-|n_{13}|)\) |
| 16 | 30 on multiples of 32, 15 on other multiples of 16, \(v_2(r)\) otherwise | 30 | \(\max(15,4k_0-|n_2|+11)\) |

Here \(k_0\) is the run lower bound and the mandatory charge \(b\) is the lesser of the last two columns. At equality use the fact that at least one high is necessary for each power. For 16 use the truncated valuation sum \(4k-|n_2|\) and the extra 11 on at least one high. The same lower bounds at equality hold in the all-high case. The finite checks in [cyclic.py](cyclic.py) verify that no digit is overcharged, and that all high strings strictly cheaper than each proposed pole price have nonzero continuant. Each high has positive cost. The tested lists, including empty ones, number 8, 16, 2 and 9 respectively.

The four rows and their simultaneous allocation are **Lean-verified** in [Proof.lean](Proof.lean) in the namespace `Boomerang.Projection.Cyclic`. The theorems `price272_3`, `price272_7`, and `price272_13` count units of 2, 6 and 12 respectively. The theorem `price272_16` counts individual units. The proof of `allocation272` checks their total against \(r-1\) on every digit \(1\le r<272\). The general lemma `cost_bonus` separates the price used for the high block from the cost used for the valuation. If the former sum exceeds the latter by at least \(t\), the second term in the minimum is \(ek+t-z\). At 16, the truncated valuation counts at most four on a high while the price counts at least 15, giving \(t=11\). There is a high because a nonempty product of lights starting with two units retains a unit on top and a multiple of the prime on the bottom.

### Optional refinement on a known interval

For each power write \(a\) for the table fee and \(w\le a\) for the ordinary equality payment. At 3, 7, 13 the latter is the power minus one on highs and zero otherwise. At 16 it is \(\min(4,v_2(r))+11[16\mid r]\). In a linear interval \(W\) credit at most \(b\), and subject to that cap credit the greater of

* \(\lceil b\sum_W w/J\rceil\), and
* the total of \(a\) on the maximal high strings of \(W\) that either meet its boundary or have vanishing continuant.

The credit is subadditive under concatenation. In the first expression this follows from rounding up. In the second, every credited high string either remains eligible in each child or is split into pieces touching child boundaries. Maximum and truncation at a common nonnegative cap preserve subadditivity. A string crossing the ends of the complete word contributes on both ends, even if neither fragment vanishes alone. The full word must therefore earn credit \(b\). Since credit never exceeds the actual total table fee on any interval, the net excess after these credits is nonnegative and superadditive. This justifies splitting the search at half the net allowance in [Window.cs](Window.cs) with `BF_TIGHT=1`. For a lower bound on a separate mandatory 17 separator one can still deduct the table fee separately on each digit, clipped at the corresponding cap.

## Integer cost criterion

**Lean-verified** in [Proof.lean](Proof.lean) as `Boomerang.Projection.Cyclic.cost_bound`, `price275` and `allocation275` in the same namespace.

The general statement `Cyclic.cost_bound` uses an integer cost function \(c\), an exponent magnitude \(z\), and a lower bound \(h\) for the sum of the costs in any vanishing high string formed from available digits. Write \(D\) for the scale above. In place of a valuation hypothesis it takes integers \(a,b\) coprime to \(p\) with
\[
 p^z u b = Da \quad\text{or}\quad u b= D p^z a.
\]
Require \(p^e\mid p^{c(r)}N/g_r\) on each digit, and \(c(r)\ge e\) on highs. Then
\[
 \sum c(r)\ \ge\ \min(h,ek-z).
\]
Indeed multiplying the digit conditions gives \(p^{ek}\mid p^{\sum c(r)}D\). If the sum is below \(ek-z\), there is a light and \(p^{z+1}\mid D\). Either equation gives divisibility of both \(u\) and \(\operatorname{tr} M-u\) by \(p\), using the characteristic equation. The vanishing high block supplies the other lower bound.

For the application at 275 use \(c(r)=6r/25\) on multiples of 25, one on other multiples of 5 and zero elsewhere. The integer calculation for `Cyclic.price275` uses \(h=19\), \(z=39\) and \(k\ge29\). A vanishing string costing less than 19 would have normalized weight at most 3, leaving just seven nonempty strings to test. The adjacent result `Cyclic.allocation275` checks the inequality
\[
 4c(r)+3[4\mid r]+2[3\mid r]+10[11\mid r]\le r-1
\]
for \(1\le r\le247\). The implementation allows the 25-high digits their entire remainder, which is at least this lower payment. The initial multiplier sieve and the midpoint and streaming enumerations are outside these results.

## From the common multiplier to the prices

The Lean-verified theorem `normalized_return` transfers the equation from the common raw run matrices to the normalized matrices of a chosen power. The definition `rawTop` returns the first coordinate of the raw product on \((1,1)\), so its quotient by \(N^k\) is the common multiplier at a return. The predicate `ValuationAt` encodes either sign of an exponent of magnitude \(z\), using two auxiliary integers coprime to the prime.

In particular, `total272` takes a nonempty returning rational fold at \(N=74256\) with \(1\le r<272\) for each digit and those valuation hypotheses at \(2,3,7,13\). Write \(z_p=|n_p|\) and use subtraction truncated at zero. Then the sum of the digits is at least
\[
 k+2\min(3,\max(1,k-z_3))+6\min(5,\max(1,k-z_7))
 +12\min(2,\max(1,k-z_{13}))+\min(30,\max(15,4k+11-z_2)).
\]
This verifies the simultaneous bound directly for the original fold. The valuation hypotheses are still supplied by the separate multiplier enumeration.
