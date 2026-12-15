# Opposite first arrivals

At \(B=220,s=180\), the all-length sieve in [finite.md](finite.md) and [range219.md](range219.md) leaves the following multiplier.

| prime | 2 | 5 | 11 | 13 | 17 |
| --- | ---:| ---:| ---:| ---:| ---:|
| exponent | −27 | 13 | −70 | 69 | −4 |

The length \(k\) is at most 82 and the energy is at most 1258872. Here is an exclusion for this row. It uses exact enumeration outside Lean. Other subtotals at 220 require separate arguments.

## Combining different primes

Use a prime \(p\parallel N\). Start at \((1,1)^t\) in the forward direction if its exponent is positive, and at \((1,-1)^t\) in reverse order for a negative exponent. Measure the minimum of the two coordinate valuations, initially zero. Its final value is the absolute exponent \(n\), by the transpose argument in [center.md](center.md). Each run changes the height by at most one. For any \(h\) from 1 to \(n\), the first prefix at height \(h\) exists and has length at most \(k-n+h\).

Take two such primes of opposite sign, with absolute exponents \(n,m\). If the requested heights \(h,g\) satisfy
\[
 (n-h)+(m-g)\ge k_{\max},
\]
the two first prefixes are disjoint in the original word. Indeed their lengths sum to at most \(2k-k_{\max}\le k\), and they start from opposite ends. In particular their masses must sum to at most \(2s\).

Use 13 in forward order and 11 in reverse order. Take \(h=28\) and \(g=29\), so \(69-28=70-29=41\). The two prefix lengths are bounded by \(k-41\).

## Checking each prefix

For a prefix at height \(z\), record both its mass minus \(z\) and its run count minus \(z\). Both are nondecreasing because every run has mass at least one. The second is bounded by \(k_{\max}-n\).

Pair each descent with the first step that undoes it, treating the whole interval as a single integral product. The integral-product argument in [finite.md](finite.md) justifies this compression. All descents are recovered by the first arrival. The resulting prefix consists of zero or more groups of the form integral interval (possibly empty), then one light with gain zero or one. Its final group has gain one. An integral interval costs its mass and length in full in the two records, and the light of size \(r\) with gain \(b\) costs \(r-b,1-b\).

For the two prefixes try the following upper limits.

| prime | direction | mass minus height | length minus height | required height | greatest reached in the independent check |
| --- | --- | ---: | ---: | ---: | ---: |
| 13 | forward | 155 | 13 | 28 | 4 |
| 11 | reverse | 147 | 12 | 29 | 5 |

[Rise.cs](Rise.cs) creates the integral matrices in increasing mass and visits prefix states by recursive calls. [passage.py](passage.py) separately uses [audit_words.py](audit_words.py) to generate integral intervals with the two bounds, including the available energy constraint. The doubled mass limit in the table is twice the first record limit. The excess limit is also set to this value, since excess cannot exceed mass. The upper length limit is the second record limit. Reserving the least cost of a vanishing all-high separator is justified by the integral-word lemma. It suffices to relax paths through as many high letters as the length limit. Each interval is indexed by the ray of the vector whose first coordinate becomes divisible by \(p\) after the interval.

The Python search tries every possible next non-high size \(r\) up to remaining mass-minus-height plus one. On a primitive vector \((x,y)\) it computes \((rx+Ny,Nx)\), then divides by \(p\) or \(p^2\) according as there is no gain or a unit gain. No higher power is possible because the matrix before multiplication by \(N\) has inverse of denominator dividing \(N\). Starting with a unit top would give a drop and was already ruled out by the ray index.

The Python check visits 238400 and 459143 states respectively, using 209755 and 578246 nonempty integral words. Thus the two required masses are at least \(155+28+1=184\) and \(147+29+1=177\). Their sum is at least 361, impossible for mass 360.

## Reproduction

Run at the project root in a fresh PowerShell with the local CPU controls.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_SEC='180'
$env:BF_PASSAGE='1'
.\lab.cmd Run oeis-a256174
~~~

Require exit zero and the line beginning with `Completed opposing prefixes 184 177 360`. The independent check uses the multiplier cache audited through 229. The broader calculation at 220 remains partial.
