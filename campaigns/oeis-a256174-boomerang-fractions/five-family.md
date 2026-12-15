# Five runs and a bounded cofactor

**Informal computational proof.** If \(B\) or \(B+1\) equals \(mp^e\), with \(1\le m\le10\), \(p\) prime and \(e\ge1\), a word returning in fewer than \(2(B+1)\) moves at \(N=B(B+1)\) must have at least six runs of additions after normalization. The cofactor \(m\) is an integer. There is no upper bound on \(B\) here.

Use [the earlier four-run result](power-large.md) for shorter lists and [the eleven-run calculation](eleven.md) for \(B\le100000\). Absorb all factors of \(p\) from \(m\) into \(p^e=q\), which can only decrease \(m\). For \(m=1,2\) the prime and twice-prime-power theorems in [Proof.lean](Proof.lean) already give the full minimum. Take \(3\le m\le10\) coprime to \(p\), and put \(R=mq\pm1\), so that \(\{B,B+1\}=\{mq,R\}\) and \(N=qT,\ T=mR\).

## A finite list of denominators

Suppose a shorter return uses \(k=5\) positive runs. Its odd and even subtotals are equal to some \(s<B\), and \(2s+5\le2B+2\). For each run \(r\) write \(r/q=j/D\) in lowest terms. The denominator \(D\) divides \(q\), so is a power of \(p\), allowing one. Use three results from the Projection namespace in [Proof.lean](Proof.lean).

* `base_by_length` gives \(p\le(2m)^3\).
* `threshold` bounds every occurring \(D\) by the product of \(2mD'\) over all strictly smaller denominators \(D'\), with multiplicities. It applies since \(T\equiv\pm m\bmod q\).
* `numerator_product` gives \(T\mid\prod j\).

Order the five denominators as \(D_1\le\cdots\le D_5\), forgetting their parity only for this ordering. Then \(D_1=1\) by the empty product. Also \(D_4=D_5\). If the largest occurred only once, clearing the equality of the two parity sums after dividing by \(q\) and multiplying by \(D_5\) would leave one unit modulo \(p\) and all other terms divisible by \(p\).

Write \(P(t)\) for the largest power of \(p\) at most \(t\). Compute in order
\[
 c=P(2m),\qquad d=P(4m^2 c),\qquad h=P(8m^3 cd).
\]
The second denominator is at most \(c\), the third at most \(d\), and the fourth at most \(h\). In the threshold inequality we can include all earlier indices, even if some are equal, since each extra factor is at least one.

The scaled run lengths \(j/D\) sum to \(s/q<m\) separately in the two parities. Applying AM–GM to the three lengths in one parity and the two in the other gives
\[
 108\,mR\ \le\ 108\prod j
 < m^5\prod D_i
 \le m^5\min(q,c)\min(q,d)\min(q,h)^2.
\]
Consequently it is enough to try \(q=p,p^2,\ldots\) while \(108(mq-1)<m^4cdh^2\), then apply the sharper displayed bound to each sign separately. The left side of the stopping test increases with \(q\), while the right side is fixed. This argument is independent of the size of the primes dividing \(R\).

## Exact multiplier test

For every surviving \(B\) use the factorization of \(N\). At a maximal prime power \(t^a\parallel N\), if \(t^a\ge B\) there is no solution. Otherwise it divides one of the two consecutive factors. Writing that factor as \(M t^a\), reject \(t>(2M)^3\) by the same base bound. By [the multiplier proof](bounded.md) the exponent interval is
\[
 -w_t\le z_t\le w_t,\qquad
 w_t=\begin{cases}3a&2t^{a+1}>3B+1,\\4a&\text{otherwise.}\end{cases}
\]
The candidate multiplier \(L=\prod t^{z_t}\) exceeds one. By [the trace theorem](trace.md),
\[
 0< N^2(L-1)^2/L-s^2<1/12 .
\]
In particular \(L<(B+1)/B\), since the trace expression without the subtraction is strictly increasing for \(L>1\), has value \(N\) at this upper endpoint and is less than \(N\) at a solution.

[audit5.py](audit5.py) splits the primes into two groups. For each group shift the exponents up by \(w_t\) to make them nonnegative, and multiply every resulting product by the product of \(t^{w_t}\) over the other group. The ratio of two entries, left over right, then gives all possible \(L\) since the right group can use negated exponents. Keep every entry. On the sorted arrays, for each left value \(u\), scan the right values \(v\) in the exact interval
\[
 Bu<(B+1)v,\qquad v<u.
\]
The first allowed index cannot decrease as \(u\) grows. On each such pair recover \(s\) by taking the integer square root of \(\lfloor N^2(u-v)^2/(uv)\rfloor\). Check \(1\le s\le B-2\), the strict trace inequalities, and \(2N(3x+x^3)\le3s\) for \(x=(u-v)/(u+v)\).

The code uses integer factorization as an untrusted source of hints. Check every product back against its input. For \(t>10^6\) certify the proposed prime by recursively factoring \(t-1\) and finding a unit with order \(t-1\). Its powers exhaust the nonzero residues, hence the modulus is prime. Smaller prime checks are by trial division. The search stops without a conclusion on a failed certificate, resource guard or unexcluded multiplier.

The verifier covers 9,263 signed inputs above the earlier finite range. Of those, 6,638 need the multiplier check. The exponent boxes contain 2,571,285,210,712 vectors, yielding 57 pairs in the narrow ratio interval. None passes the remaining tests.

## Discovery and replication

The alternative [families.py](families.py) uses two extra filters. These are unnecessary for the verifier above.

* At \(B>100000\) there must be a light digit \(D>1\), since the product bound with every \(D=1\) would imply \(108B<m^4\). At least two digits are light by the repeated maximum argument. As in [the projection proof](central.md), modulo \(p\) each light matrix is a unit times the projection onto the first coordinate, and each other digit \(u=r/q\) has matrix \(\left(\begin{smallmatrix}u&\pm m\\\pm m&0\end{smallmatrix}\right)\). Thus some block of one to three consecutive integer digits has a vanishing projected scalar. With positive off-diagonal \(m\) write \((a,b)\) for the first row of its product. Trying every order and the scalars \(a,a+b,a-b\) covers the interior and both ends for both signs, by transposition and conjugation with a diagonal sign change. Check that no tested scalar is zero over the integers and keep its prime divisors with the least possible block length. This also lower-bounds the number of initial ones in the sorted denominator list.
* It uses two lists of unnormalized products with the exponents shifted as above. For \(C=\prod t^{w_t}\), test their products in \((C,C(B+1)/B)\) by binary search. Then apply the trace and length-dependent growth inequalities. Factoring is checked by products and individual modular order witnesses for each prime divisor of \(t-1\). The orders all divide the unit group size and their least common multiple is \(t-1\), which proves primality.

This narrower calculation gave 3,105 inputs and 2,221 searches over 2,472,362,588,779 vectors. All 42 pairs passing its ratio test were rejected. Both programs agreed on the four pairs in a small control rectangle. The discovery control also recovers the known admissible multiplier at \(B=230,\ s=201,\ k=8\).

Run each in a fresh PowerShell from the project root. Check exit code zero and the final Completed line.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_AUDIT5='10'
$env:BF_SEC='240'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_FAMILY='10'
$env:BF_LENGTH='5'
$env:BF_SEC='180'
.\lab.cmd Run oeis-a256174
~~~


## Formal scope

In [Proof.lean](Proof.lean), `Projection.balanced_caps` proves the general bound on a product of denominators by iterating upper bounds on divisors of \(q\) and using balance in the last step. `Projection.five_product` proves the strict AM–GM inequality with factor 108 and the return hypothesis. `Projection.five_cutoff` combines these with the projection theorem to conclude \(108R<m^4 c d h^2\) for every positive balanced five-run return with subtotal below \(mq\) and \(mR\equiv\pm m\bmod q\). The three positive bounds may be any that dominate the divisors of \(q\) at their respective thresholds. In particular one can cap each at \(q\). These three lemmas are Lean-verified. The finite multiplier computation is separate.
