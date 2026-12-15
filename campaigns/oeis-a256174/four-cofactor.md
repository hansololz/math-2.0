# Four times a prime power

**Informal computational proof.** The minimum is \(2(B+1)\) whenever \(B\) or \(B+1\) is \(4p^e\), \(e\ge1\), \(p\) prime, \(p\ge23\), apart from three individual inputs at \(p=61\) listed in the section on base 61. The reduction uses [three-power.md](three-power.md) with changed constants, the same pair inequalities and an independent finite calculation. The prime \(2\) is already covered for all exponents by the prime-power theorem.

Including [the work at base 19](base19.md), for all primes \(p\ge19\) together the argument leaves at most **104 individual inputs**. At 19 the two signs for \(1\le e\le57\) give 114 inputs, with 13 of those settled separately. At 61 only three inputs remain. There is no evidence that any of these exceptions violate the proposed minimum.

## A table independent of the exponent

Write \(q=p^e\), \(R=4q+\epsilon\) with \(\epsilon=\pm1\), \(T=4R\), \(N=qT\), \(\{B,B+1\}=\{4q,R\}\). If a shorter return exists, take a shortest one. Its reversed run list has positive entries, equal parity sums \(s<B\), \(2s+k\le2B+2\), and the two mixed pair counts are strictly below \((2s^2+s)/4\).

Use the matrix \(\left(\begin{smallmatrix}j&DT\\DT&0\end{smallmatrix}\right)\) for a run \(r/q=j/D\) in lowest terms. Its denominator is a power of \(p\). High runs have \(D=1\) and their digits \(j\) add up to at most 3 in each parity, so their product is at most 9. There must be a light run (\(D>1\)), as \(T\mid\prod j\) and \(T>9\).

Each light reduces modulo \(p\) to a unit times the first-coordinate projection. Hence at least one maximal high block has vanishing scalar in the row below appropriate to its position. Compute its product with \(T\) replaced by \(4\epsilon\) as \(\left(\begin{smallmatrix}a&b\\c&d\end{smallmatrix}\right)\).

| Label | Position | Scalar |
|---|---|---|
| L | Left endpoint | \(a-c\) |
| I | Interior | \(a\) |
| R | Right endpoint | \(a+b\) |

For a high prefix with alternating sums \(x,y\) and mixed counts \(u,v\) in units of \(q,q^2\), put \(\sigma=s/q\). Counting pairs with one letter in the rest of the word gives
\[
 \max(x\sigma-v,y\sigma-u)<\sigma^2/2+\sigma/(4q).
\]
The right side minus either linear term increases from \(\sigma\) to 4. Since \(8+1/q<9\), both \(4x-v\) and \(4y-u\) are at most 8. The same holds for a reversed high suffix. The test applies to any such prefix or suffix, including one ending partway through a longer high block.

Enumerate all strings of length 1 through 6 from \(\{1,2,3\}\) with each parity sum at most 3, apply the endpoint test where applicable, check that no scalar is zero in the integers and factor the absolute scalars. The smaller candidate odd primes below 19 are \(3,5,7,11,13,17\). The rest are displayed for \(\epsilon=1\). Negating \(\epsilon\) exchanges L and R and reverses each string, by transposition and changing the sign of the second basis vector.

| \(p\) | Label and high digits |
|---:|---|
| 19 | R1111 L121 I13 I31 |
| 23 | R1111 L1112 I1121 I1211 |
| 29 | I111111 R1121 |
| 31 | I1122 I2211 |
| 53 | R121 |
| 61 | I1111 L1211 |
| 97 | I2112 |
| 101 | R111 |
| 137 | R1221 |
| 173 | L1111 |
| 197 | I111111 |
| 211 | L11121 |
| 269 | R2111 |
| 359 | R12111 |
| 433 | I11121 I12111 |
| 1109 | R11121 |

At every displayed prime, each string has weight at least 4. Only 6 units of high weight are available. This also proves that as a remaining tail is read from its outer end, its top coordinate cannot vanish modulo \(p\). A first vanishing top would give a second disjoint string from the table, starting at the endpoint or just after a light. This reasoning includes partial high blocks. It is needed even after several steps have exposed runs next to the original vanishing block.

## Expanding the two tails

Use the [two-tail expansion](three-power.md#the-computation) with \(4g\) replacing \(3g\), \(T=4(4q+\epsilon)\) and \(t=4\epsilon\) on the limiting row. In particular, no denominator exceeding the precision grid ever has to be chosen on that row. If both remaining bounds exceed the grid, their bottom coordinates vanish at the precision in use. The top-left coefficient then must vanish modulo the grid, in which case the verifier reports inadequate precision. A closed word requires equal subtotals and a zero scalar. In the limiting case it also requires \(\prod j\ge4(4g+\epsilon)\). Each positive numerator in the allowed interval and congruence class is tried for both continuation and closure.

[four_cofactor.py](four_cofactor.py) uses trial division and computes each matrix column separately. It calls [verify_three.py](verify_three.py) with cofactor 4, and transposes the working matrix before expanding at the right. [four_core.py](four_core.py) uses the recursive list generator and matrix products of [cofactor.py](cofactor.py). Its [search](three_fast.py) keeps the endpoints fixed, updating separately for the left and right and using different congruence and budget code. Neither search needs a factorization of \(4q+\epsilon\).


## Calculation and reproduction

For the 20 patterns per sign at primes at least 23 other than 61, check exponents 1 to 23 and then all exponents at least 24 using one limiting calculation. Each program checks \(20\cdot2\cdot24=960\) cases. The first visits 4,026,470 states and the second visits 4,059,739. Neither leaves a surviving branch. The integer calculations are outside Lean. Use separate fresh PowerShell windows from the project root, one job at a time, requiring exit code zero and the indicated final totals.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_FOURCO='23'
$env:BF_H='24'
$env:BF_OMIT61='1'
$env:BF_SEC='120'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_FOURCORE='23'
$env:BF_H='24'
$env:BF_OMIT61='1'
$env:BF_SEC='180'
.\lab.cmd Run oeis-a256174
~~~

At 61 the calculation with the interior block \(1111\) exceeded the time guard at the finite exponent 7 for the positive sign. The table argument alone does not settle that base.

## Base 61 up to three individual inputs

Write \(+e\) for \(B=4\cdot61^e\) and \(-e\) for \(B=4\cdot61^e-1\). The two codes \(+0,-0\) denote all exponents at least 24, one sign per code.

[exponent61.py](exponent61.py) checks 41 signed codes with the same two methods. Each code requires both candidate blocks at that sign. Four more cases admit direct exclusions.

| Code | Opposite factor \(R=4\cdot61^e+\epsilon\) |
|---|---:|
| \(+6\) | \(5\cdot41216299489\) |
| \(+10\) | \(5\cdot570674329330306081\) |
| \(-5\) | \(3\cdot1126128401\) |
| \(-7\) | \(9\cdot1396774593787\) |

In the first three rows the large factor is a prime exceeding \((2m)^{2(m-1)}\), where \(m\) is 5, 5 or 3. Thus `Boomerang.prime_power_family` in [Proof.lean](Proof.lean) applies to this other consecutive integer.

In the last row write \(P=1396774593787\), \(q=61^7\), so \(B=4q-1=9P\). The mandatory vanishing block at 61 consists of runs equal to \(q\) or \(2q\) and has mass at least \(4q\). None of these runs is a multiple of \(P\). The remaining mass is at most \(2(B-1)-4q<9P\), leaving at most eight multiples of \(P\) in the entire list. We have \(N=P T'\) with \(T'=9(B+1)\equiv9\bmod P\). There is a light digit at \(P\) since the 61-block is nonempty. Apply `Projection.threshold` with prime power and threshold both \(P\), parameter 9 and subtotal below \(9P\). Each multiple of \(P\) costs 18, each other digit costs 1, so \(P\le18^8\), a contradiction.

[cert61.py](cert61.py) verifies all four factorizations with exact multiplicative-order certificates, including recursive verification of prime divisors of each prime minus one. It additionally checks the last exclusion by direct scalar calculation for every string whose positive high digits sum to at most 8.

For the 41 codes run this block once with BF_SIGN61 set to 1 and again in a fresh shell with it set to 2.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_SIGN61='1'
$env:BF_ROWSEC='90'
$env:BF_SEC='360'
$env:BF_LIST='+0 -0 +23 -23 +22 -22 +21 -21 +20 -20 +19 -19 +18 -18 +17 -17 +16 -16 +15 -15 +14 -14 +13 -13 +12 -12 +11 -10 +9 -9 +8 -6 +4 -4 +3 -3 +2 -2 +1 -1 +5'
.\lab.cmd Run oeis-a256174
~~~

Use a separate shell for the other four.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CERT61='1'
.\lab.cmd Run oeis-a256174
~~~

The remaining cases at 61 are \(+7,-8,-11\), respectively \(B=12570971344084,\ 766829251989123,\ 174055670445743354643\). Resource limits on these cases supply no evidence either way.

Both 41-code batches exited with no pending rows, with 11,117,877 visits in the first implementation and 11,149,005 in the second.

## The infinite tail at base 19

For \(p=19\), both signs and **every \(e\ge58\)**, the same argument proves the full minimum. Use \(g=19^{58}\) for the entire tail. The middle patterns are 13 and 31. The endpoint patterns for the positive sign are L121 and R1111. Reverse them and exchange endpoints for the negative sign. As for the other primes above, the minimum weight 4 prevents a second vanishing block anywhere in the remaining mass. No denominator bound above \(g\) needs to be explored by choosing a digit. Both calculations closed at maximum recursion depth 58 with no precision failure or other pending leaf.

Run [nineteen.py](nineteen.py) via the following commands with BF_NINETEEN set first to 1 and then to 2 in fresh shells. Require exit zero, four closed patterns for each sign and the completion line for both codes at precision 58. The transposing checker visited 73,447,956 states and the fixed-end checker visited 73,258,308. The different counts reflect different traversal and pruning. Both implementations also completed earlier checks with cutoffs 60 and 96. See [the base-19 calculation](base19.md) for the smaller exponents.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_NINETEEN='1'
$env:BF_H='58'
$env:BF_LIST='+0 -0'
$env:BF_SEC='540'
.\lab.cmd Run oeis-a256174
~~~
