# A cutoff from a single continuant

Let \(m\ge3\), \(W=2m-2\), and let
\[
 F_0=F_1=1,\quad F_{i+2}=F_{i+1}+m^2F_i.
\]
Write \(A_i\) for the top of the [unit column](units.md), starting with \((1,1)\) and iterating \((a,c)\mapsto(a+mc,ma)\). Starting instead with \((1,0)\) gives top \(F_i\).

**Lean-verified.** For every \(B>0\), prime \(p\) and positive exponent \(e\) such that \(B\) or \(B+1\) equals \(mp^e\), the minimum return length is \(2(B+1)\) if either of these sufficient conditions holds.

* \(p>F_W\).
* \(mp>(m+1)A_{W-1}\) and \(p\nmid F_W\).

Both tests take only \(O(m)\) integer recurrence steps. For the second test one may compute \(F_W\) modulo the single prime being tested. The [explicit lists](prime-bases.md) offer stronger results at small cofactors.

| \(m\) | Earlier \(A_W\) | \(F_W\) | \(\lfloor(m+1)A_{W-1}/m\rfloor\) |
|---:|---:|---:|---:|
| 3 | 166 | 109 | 65 |
| 4 | 9,045 | 5,713 | 2,566 |
| 5 | 900,931 | 556,426 | 199,687 |
| 6 | 143,482,219 | 87,329,989 | 26,079,572 |
| 7 | 33,509,858,201 | 20,186,794,601 | 5,160,255,249 |
| 8 | 10,807,542,004,553 | 6,461,050,069,825 | 1,443,407,415,850 |

## The length constraint

Use the [projected digit strings](prime-bases.md) with at most \(m-1\) units in each parity and the two mixed-pair tests at the endpoints. A string of length \(k\) and total weight at most \(W\) has all three absolute scalar values bounded by
\[
                 (1+1/m)^{W-k} A_k.
\]
Indeed, on a unit column \((a,c)\) the new top \(a+mc\) is at least \(ma\), by the unit-order inequality. A digit \(j\) increases this top by \((j-1)a\) compared to a unit digit. Its multiplicative cost is at most \(1+(j-1)/m\le(1+1/m)^{j-1}\). The second coordinate is unchanged. Nonnegativity lets us multiply these costs as we read a string from the right. Both starting columns \((1,0)\) and \((1,1)\) are covered, and the absolute difference of nonnegative coordinates cannot exceed the larger one.

Since \(A_{k+1}\ge m A_k\), the displayed bound increases with \(k\). For \(n+d=W\), if \(m^dp>(m+1)^d A_n\), any nonzero scalar divisible by \(p\) therefore comes from a string longer than \(n\). This conclusion applies to the projected obstruction. When using it for the original minimum, the all-high case must also be excluded, for example by \(3^W<[m(mp-1)]^3\).

## The last string

Set \(d=1\). The size hypothesis \(mp>(m+1)A_{W-1}\) already ensures the all-high exclusion, since \(A_i\ge3^i\). A string longer than \(W-1\) is exactly \(W\) copies of 1. Its first alternating sum is \(m-1\), and its second mixed count is \((m-1)(m-2)/2\). Hence
\[
 2m(m-1)-(m-1)(m-2)-m^2=m-2>0,
\]
which violates the endpoint test. The reverse word is identical. Only the interior scalar \(F_W\) remains, proving the second criterion.

Finally put \((x,y)\) equal to the column obtained after \(W-1\) unit steps from \((1,0)\). Transposition gives \(A_{W-1}=x+y\) and \(F_W=x+my\). After \(2i+1\) steps the two entries satisfy \(mx\le(i+1)y\). This holds after one step, and two further steps replace them by \(((1+m^2)x+my,mx+m^2y)\), giving the induction by substitution. At \(i=m-2\) this implies \(x\le y\). Thus \((m+1)A_{W-1}\le2F_W\), proving the first criterion as well.

## Audit

In [Proof.lean](Proof.lean), `Boomerang.Projection.centralValue` is the integer \(F_W\) defined by the matrix product. The general length statement is `Boomerang.Projection.long_block`. The two exact minimum theorems are `Boomerang.prime_power_continuant` and `Boomerang.prime_power_central`. The comparison is `Boomerang.Projection.central_comparison`. Run from the project root with

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='2'
.\lab.cmd Verify oeis-a256174
~~~


## A shorter list for the next threshold

Put \(n=m-1\) and
\[
 Q_m=\left\lfloor\frac{(m+1)^2 A_{2m-4}}{m^2}\right\rfloor .
\]
For \(p>Q_m\) the length argument with \(d=2\) leaves only lengths \(2n-1,2n\). The size condition on the all-high case follows from \(p>3^{2m-4}\) and \(3(2m-4)\ge2m-2\). At length \(2n\) all digits must be 1. At length \(2n-1\) there is room for at most one 2. Thus the raw list has only \(2m-1\) words before applying any filters.

**Lean-verified.** Form the same product as in [the finite product test](prime-bases.md), restricted to these words. Discard words violating either parity budget, and apply the mixed-pair tests on endpoints as before. The definitions in the Projection namespace are `nearWords` and `nearProduct`. The theorem `Boomerang.prime_power_near` proves the full minimum at any prime \(p>Q_m\) that does not divide this restricted product, for every positive exponent and both choices of consecutive factor.

Two numerical examples in [Proof.lean](Proof.lean) dispense with the divisibility test by splitting the product into smaller factors. The factors need only be positive and no larger than the stated cutoff. Lean checks their sizes and divisibility of their product by the entire restricted product.

| Cofactor \(m\) | Sufficient strict lower bound on \(p\) | Theorem |
|---:|---:|---|
| 13 | 44920633757815448500509839 | thirteen_prime_large |
| 19 | 82296211229863015090577420122963843244615222 | nineteen_prime_large |

Here 19 is the cofactor. The case of 19 as a prime base with cofactor 4 is [a different family](base19.md).

### Evaluating the product

An optional implementation [near.py](near.py) computes the tested scalars using a linear number of recurrence steps. This formula and Python implementation are outside Lean. Either all-ones word contributes only \(F_k\) at length \(k\), because the first endpoint test fails for both. An extra unit can occur only at an even position \(2j\), \(1\le j<n\), by the two parity budgets. It contributes the interior scalar
\[
 a=F_{2n-1}+F_{2j-1}F_{2(n-j)-1}.
\]
At \(|n-2j|\le1\) also include \(|a-c|,a+c\) with
\[
 c=m\left(F_{2n-2}+F_{2j-2}F_{2(n-j)-1}\right).
\]
Using \(a+c\) for all such \(j\) accounts for the right endpoint by reversal.

Indeed changing the digit from 1 to 2 adds the first-coordinate projection to that matrix. The perturbation has \(2j-1\) factors to its left and \(2(n-j)-1\) to its right, giving the displayed formulas. Both parity totals are now \(n\). The two mixed counts are \(n(n-1)/2+j\) and \(n(n-1)/2+n-j\), so the endpoint tests are exactly \(|n-2j|\le1\).

For checks against the definition by direct matrix multiplication, use a fresh PowerShell at the project root. All integer scalar multisets were compared for \(3\le m\le100\), together with seven modular evaluations per cofactor.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_NEAR='100'
$env:BF_SEC='45'
.\lab.cmd Run oeis-a256174
~~~
