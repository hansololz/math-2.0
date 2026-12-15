# A lower bound for three times any prime power

Let \(q=p^e\) with \(p\) prime and \(e\ge1\). Suppose that \(B=3q\) or \(B+1=3q\). In a hypothetical return shorter than \(2B+2\), write \(s\) for the common number of additions in the two run parities. Then
\[
                         4s\ge 9q .
\]
Consequently the number of moves is at least \(\min(2B+2,2\lceil9q/4\rceil+3)\). This result uses exact computation outside Lean. It leaves a gap up to \(2B+2\) in the cases \(p=2,5\). For \(p=3\) the prime-power theorem applies, and for \(p\ge7\) see [the stronger result](three-power.md).

Use [the cofactor-three notation](three-power.md). In particular a potential shorter return has \(k\ge4\) positive runs with \(2s+k\le2B+2\), and both mixed pair counts are strictly below \((2s^2+s)/4\). The reversed run list has a vanishing scalar between \((1,-1)\) and \((1,1)^t\). A run \(r\) has reduced form \(r/q=j/D\). The matrix in this scalar is
\[
                      \begin{pmatrix}j&DT\\ DT&0\end{pmatrix},
 \qquad T=3(3q+\epsilon),\qquad \epsilon=\begin{cases}1&B=3q,\\-1&B+1=3q.\end{cases}
\]
A high digit has \(D=1\), a light digit \(D>1\). A high digit has weight \(j=1\) or 2 and each parity has high weight at most two. There must be a light digit since \(3\mid T\mid\prod j\). There must be a high digit since a product of only lights reduces modulo \(p\) to a nonzero multiple of the first-coordinate projection. We argue by contradiction assuming \(4s<9q\).

## Base 5

The only possible vanishing blocks of high digits are listed in [the two-block note](two-block.md). With two disjoint ones there are exactly two interior copies of \(11\). There are no other highs and all three intervening and exterior segments are nonempty. Use the four-end computation in that note. Otherwise start at a vanishing maximal block. Tails beyond the exposed interval have unit top coordinates modulo 5. A first failure in a tail would give a vanishing segment disjoint from this block, since every light reached with unit top resets the second coordinate to zero modulo 5. The single-block search in [verify_three.py](verify_three.py) thus applies, allowing further high digits as well.

## Base 2

It suffices to take \(e\ge3\), since \(e=1,2\) give \(B\le12\) and [the prior finite result](finite.md) applies. At high weight four, the light digits total less than \(q/4\) in each parity. Thus all their denominators are multiples of 8. At \(T=\pm3\bmod8\), none of the allowed nonempty maximal high blocks vanishes modulo 8 in its relevant entry. To verify, try strings of one to four digits in \(\{1,2\}\) with at most two units per parity. For an internal block test the top left. For a boundary block first apply the prefix restrictions of three-power.md in the direction from the boundary. Test the top left minus the bottom left at the left boundary and the sum of the top row at the right boundary. There are 17 tests per sign, including repeated strings with different positions.

Read from the right endpoint, tracking the ratio of bottom to top. The initial boundary block, if present, gives a top of valuation at most 2 and an integral bottom. If the ratio has valuation at least −2, a light maps it to \(DT/(j+DTx)\), of valuation at least 3 since \(j\) is odd. A subsequent interior high block acts on \((1,x)\) with \(8\mid x\), giving a top of valuation at most 2, so the argument repeats. The final scalar is nonzero by the same boundary check, or because the ratio is divisible by 8 when the leftmost run is light. Thus weight four cannot occur.

It remains to try weights one to three. In [gaps.py](gaps.py) list the high digits in order. Insert at most one gap per space, including the two exterior spaces. A gap stands for any nonempty list of light digits. Orient the first high digit in parity zero and try both parities at each later high, requiring alternation whenever two are adjacent. The only pattern handled separately is two adjacent highs of weight one with nonempty exterior gaps and no other high. This has the single-block calculation with light-only tails. For the other 73 patterns use the multi-interval extension below. Unnecessary patterns, including ones already failing modulo two, are harmless.

## Any number of gaps

The argument of [two-block.md](two-block.md) extends to any number of exposed intervals. Attach one variable index to each active exterior and two to each interior gap. An empty exterior already uses its true endpoint row or column. The coefficient \(C_S\) for a subset of indices is given by choosing basis vectors at the exterior variables and matrix units at the interior variables, using the second coordinate exactly at the indicated indices. The empty coefficient \(a\) uses only first coordinates. The product of all bounds indexed by \(S\) divides the corresponding unknown factor, even at a pair of indices of the same gap. Test the constant against the gcd of a chosen power of the prime and all the weighted nonempty coefficients.

Exposing a digit at one end transforms every pair of coefficients differing only at that index by the same two-by-two matrix as in the two-block note. The congruence there uses the gcd of \(Fa\), the precision and all weighted coefficients except the empty set and the selected singleton, where \(F\) is the exact denominator. Closure of an exterior absorbs the true endpoint, and closure of an interior contracts the two indices against an identity matrix with \(F\) divisible by the opposite bound. All other indices keep their bounds in these calculations. In gaps.py each selected coefficient is evaluated by a direct scalar multiplication through the whole list. The separate discovery implementation [skeleton.py](skeleton.py) instead assembles products for each known interval and combines their minimum powers of two.

Test every possible next numerator in the progression and within its own remaining parity budget. Exposing a digit fixes its parity opposite its known neighbor. An interior gap can close with a single digit only when the two neighbors of the gap have the same parity. A continuation resets that end's lower denominator bound to 2. Instead of choosing this denominator, the other branch increases its bound to the next power. These choices cover every nonempty light list. The assignment of the two parities may differ by a global interchange from the original list, which preserves the necessary conditions used here.

## Other restrictions and computation

At grid \(g\), cap the scaled subtotal at \(\lceil9g/4\rceil\). For an individual exponent take \(g=q\) and also use the bound from \(2s+k\le2B+2\), counting at least one run per open gap. The dyadic gaps calculation can subtract one from the integral \(9q/4\) at these individual exponents. In a limiting row use \(g=p^h\), \(T\equiv3\epsilon\bmod g\), covering all \(e\ge h\). The scaled subtotal need not be integral in this row. Rounding up preserves the pair inequalities as in three-power.md. Every exposed digit has denominator at most \(g\), so its scaled size is integral. An unexposed denominator larger than \(g\) has zero effect at the chosen precision. If all bounds exceed \(g\), the constant must be divisible by the precision or the branch is impossible. Insufficient precision is treated as a failure of verification.

Known letters give lower bounds for mixed pair counts even when unknown letters are omitted. The sharper prefix or suffix tests are only used on contiguous known letters at the appropriate end. For one exposed interval they give the same room bounds as in three-power.md.

For some individual exponents [co3_audit.py](co3_audit.py) includes outstanding divisibility requirements for prime powers \(Q=\ell^a\) exactly dividing \(3q+\epsilon\). These are found by trial division. A multiple of \(Q\) is necessary somewhere by projection modulo \(\ell\), and when \(2\ell Q>3B+1\), theorem `Adjacent.power_hits` in [Proof.lean](Proof.lean) requires such a multiple in each parity. At finite \(g=q\), credit a requirement only when a known run is a multiple. For a missing occurrence there must be room for at least \(Q\) in the appropriate parity. If no parity was specified, either suffices. The parity masks follow swaps and extensions of the known interval. The check only uses powers larger than two, which cannot divide the initial high digits here.


## Reproduction

Use the project root in a fresh PowerShell. The earlier [finite check](finite.md) and [cofactor-three proof](three-power.md) cover the initial dyadic cases and the other prime bases. For the additional calculations use the following commands. Each call must exit with zero and show its matching completion message.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_SEC='450'
$env:BF_RATE='2250'
$env:BF_CO3='2'
$env:BF_H='64'
.\lab.cmd Run oeis-a256174
if ($LASTEXITCODE) { throw 'dyadic pair' }
$env:BF_CO3='5'
$env:BF_H='40'
.\lab.cmd Run oeis-a256174
if ($LASTEXITCODE) { throw 'single block at 5' }
Remove-Item Env:\BF_CO3
$env:BF_GAPS='64'
.\lab.cmd Run oeis-a256174
if ($LASTEXITCODE) { throw 'other dyadic patterns' }
Remove-Item Env:\BF_GAPS
$env:BF_TENSOR='20'
$env:BF_LIST='0 ' + ((1..19 | ForEach-Object { "$_ -$_" }) -join ' ')
.\lab.cmd Run oeis-a256174
if ($LASTEXITCODE) { throw 'double block at 5' }
~~~

The dyadic pair pass gives 128 rows and 6604202 calls. The other dyadic patterns give 454450 calls, with individual exponents from 3 through 63 and the limiting row for both signs. The base 5 single-block verifier gives 120 rows and 4075257 calls. It uses cutoff 40 on the pair and 10 on the other two blocks. The base 5 double-block verifier checks 40 signed rows including both limiting rows with cutoff 20. Here a zero exponent denotes the limiting calculation and a signed nonzero integer the corresponding individual case.

The programs use ordinary integer arithmetic. Timeouts, failed assertions, incomplete lists and unhandled precision cases give no exclusion. This is an informal computational proof, separate from the Lean checks of the underlying lemmas.
