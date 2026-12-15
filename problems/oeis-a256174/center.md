# Streaming the simple-prime search

This is a proof candidate for the search in [Peak.cs](Peak.cs), using notation and the integral-word lemma from [finite.md](finite.md). Only a simple core prime \(p\parallel N\) is used here. The current driver [peak.py](peak.py) selects squarefree \(N\) to apply the single-high test and allocate charges. The inputs are multiplier candidates, not return words.

## Costs and the common envelope

Mass is the sum of digits. Length counts runs. Excess is mass minus length. For each multiplier input retain its subtotal \(s\), allowable length interval \([k_0,k_1]\), signed valuation \(n=n_p\) and the largest allowed energy \(E\). Every integral interval has zero height change. A light product can change height by at most one, and an ascent prefix ending at height \(g\) has absolute change \(g\). Thus for a subword of \(j\) runs with absolute change at most \(g\), the outside must contain at least \(r=\max(0,|n|-g)\) further runs. Skip cases with \(k_*=\max(k_0,j+r)>k_1\). The excess bound is \(2s-k_*\). Each parity in the subword may use at most \(s-\max(0,\lfloor(r-1)/2\rfloor)\), since the outside consists of at most two pieces. Maximize these bounds and the energy over the eligible inputs, separately. Apply the translated energy bound to a subword and the anchored one to a prefix growing from either end. Single-row tests may also use [arc bounds](arc.md).

For each non-core prime take the least required price over the selected input rows. Use the same excess allocation on all digits as in finite.md. Denote the prices by \(b_i\), their sum by \(b\), and the payment for prime \(i\) on a subword \(W\) by \(w_i\). Its net cost is
\[
 C(W)=\operatorname{excess}(W)-\sum_i\min(b_i,w_i).
\]
This is nonnegative, superadditive on disjoint intervals, and \(C(W)+b\le 2s-k_*\) is necessary. A pending light which must combine with a further resonant separator reserves the minimum ordinary excess \(\rho\) of a high block with vanishing top-left entry. It also reserves a minimum net cost using per-digit discounts capped separately at \(b_i\), which only increases the allowed discounts. These minima are shortest paths on the ratio graph from the zero ratio to the vanishing state. Each resonant integral product contains such a pure high block. The same reservations apply after a zero step if another exposed light must follow.

If \(|n_q|=k_1-1>0\) at a simple prime \(q\), necessarily \(k=k_1\) and exactly one run is divisible by \(q\). In its own orientation this run must be first, since from unit top a light drops the height, and every light has to gain. Write its size as \(r\). Then \(2r\le s\), and \(r/q+\operatorname{sign}(n_q)N/q\equiv0\bmod q\) so that the second digit can gain. Even in a reversed subword the single such digit must be at an end of that subword.

## Generation and streaming

Use five types of objects with exact word and matrix or vector attached.

* An atom A is a high or the first integral closure of a pending light.
* I is empty or A followed by I. R is the subset of I with vanishing top-left entry modulo \(p\).
* P is a light digit or an unclosed product P R light. If this last product becomes integral it is A instead. Matrices are stored with the extra factor \(p\) on P and on each new light.
* G is the empty prefix from either end or G I light where the final light has nonnegative gain. For an input vector \((x,y)\) after I, require \(x=pf\). The new coordinates before normalizing are \((rf+Ty,pTf)\). Gain one requires \(rf+Ty\equiv0\bmod p\), so \(f\) must be a unit and there is only one residue for \(r\). Otherwise the gain is zero. In the table a zero at the end of G is kept only if it could afford another resonant gap.

The I index is the unique ray annihilated by its first row modulo \(p\). R is the ray of \((1,0)\). The G index is its current ray. Use exact integer products. For two lights around an R with \(F=R(pP)\), \(F_{11}/p\) integral and \(F_{21}\) a unit, closure requires
\(r(F_{11}/p)+TF_{21}\equiv0\bmod p\). Divide the new product of scaled matrices by \(p^2\) for A or \(p\) for P. This is the grammar of finite.md without split digits.

Let \(S\) be the largest subtotal. Process small objects of mass at most \(S\) in increasing mass. Binary joins are performed when the later input is registered. In the only equal-mass output step A followed by the empty I gives I, with no cycle. The empty I is registered before any nonempty atom. For larger outputs of mass at most \(2S\), first repeat the joins of two small inputs with the opposite cutoff on output mass. As soon as a large object is found, use it in all compatible joins with small objects in the other position. Two large inputs cannot fit together, and all remaining children have already been registered. Large objects can be discarded on return from the recursion. Sorting by net cost at this stage permits stopping a list at the first violation of \(C_1+C_2+b\le\max(2s-k_0)\).

## Splitting at the peak

In forward order the endpoint vector is \((1,1)\) initially and a multiple of \((1,1)\) finally. For a cut with prefix matrix \(U\) and suffix matrix \(V\), the two working vectors are \(U(1,1)^t\) and \(V^t(1,-1)^t\), perpendicular since the word returns. All determinants are units at \(p\). The second vector equals a signed quarter-turn of the first times \(\det V\) divided by the final multiplier. Thus the heights at the cut differ by \(n\). The reverse order uses the same symmetric matrices.

Reach a maximum height \(h\) from the positive end, and \(h-n\) from the negative end. Each decrease up to the first arrival at this maximum can be paired with its first recovery, an integral word by finite.md. Each of the two resulting approaches is empty or a G ending in a gain. All intermediate zero steps are followed by another exposed light and therefore a resonant separator. An upper bound for the total number of zero steps is \(2+\lfloor(2s-k_0)/\rho\rfloor\), allowing one terminal zero on either side. Bound the total length of integral pieces by an unbounded knapsack using the least excess of each atom length. The sum of the two minimum gain-prefix excesses must fit, and the net cost of each plus \(b\) must fit. A missing intermediate gain excludes all higher gains since one can stop at its first occurrence.

A more precise test records maximum lengths at each mass. Between the first and last visits to the maximum, pair every decrease through its first return. If there is no individual zero left, the intervening interval is I, and the two first arrivals and this I have masses summing to \(2s\). A full-length I of mass \(2s\) must itself return, which can be tested on its two row sums. Otherwise choose an individual zero at maximum height. On either side of it we have G followed by I, with the input to the chosen central light having top divisible by \(p\). This holds on both sides because the central step has height change zero also in reverse. Any previous individual zero must still pay for a resonant gap, including if the next exposed light is the chosen central one. Record such aligned lengths at G-I joins before imposing any condition on the size of the new digit. The two aligned pieces and one positive non-high digit have masses summing to \(2s\). If neither type of split can have at least \(k_0\) runs, there is no return in that row.
