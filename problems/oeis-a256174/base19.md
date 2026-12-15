# Four times a power of 19

**Informal computational proof.** The equality holds at the nine small codes below and five other codes verified via the opposite factor. In combination with the infinite tail, this leaves at most 101 individual inputs at 19. Code \(+67\) is covered in two ways.

Use \(q=19^e\), with positive code \(+e\) for \(B=4q\) and negative code \(-e\) for \(B=4q-1\). In both cases put \(\epsilon\) equal to the sign, and \(R=4q+\epsilon\). Thus \(R\) is the other consecutive factor. See the [cofactor-four argument](four-cofactor.md) for the infinite tail.

## Direct search for small exponents

Both implementations of the two-tail search rule out all four required patterns at each of \(+1,-1,+2,-2,+3,-3,+4,-4,+5\). With the exact denominator grid \(19^e\), the transposing checker visits 6,522,437 states for these 36 patterns and the fixed-end checker visits 6,606,541. For the fixed-end search only the first nine codes of the discovery batch were complete. The next code \(-5\) reached its time guard without an exclusion.

To reproduce the nine codes set BF_NINETEEN to 1 and then to 2 in separate fresh shells at the project root. Require all four patterns per code and the completion message.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_NINETEEN='1'
$env:BF_H='96'
$env:BF_LIST='+1 -1 +2 -2 +3 -3 +4 -4 +5'
$env:BF_SEC='170'
.\lab.cmd Run oeis-a256174
~~~

## Using the opposite factor

For the five codes below, write \(R=mP\) with \(P\) prime. The tests use \(P\) even though the original grid is built from 19.

| Code | \(m\) | \(P\) | Test |
|---|---:|---:|---|
| \(+6\) | 25 | 7527341 | Two unequal parity budgets |
| \(-7\) | 15 | 238365797 | Total mass |
| \(-27\) | 15 | 8960163984922786219390951816336037 | Continuant |
| \(+30\) | 5 | 184373294317756172036407615524746634721 | Continuant |
| \(+67\) | 7 | \((4\cdot19^{67}+1)/7\) | Continuant |

The final three entries exceed the thresholds from [the continuant theorem](continuant.md). The other two use the following disjointness observation. Any shorter return must contain a block at 19 from the [table](four-cofactor.md). Its runs are multiples of \(q\) with total mass at least \(4q\). None is divisible by \(P\). Since \(N=B(B+1)=PT'\) with \(T'\equiv-\epsilon m\bmod P\), projection modulo \(P\) separates the remaining list into blocks of positive multiples of \(P\). Here the separating letters are all runs not divisible by \(P\). A nonempty block of multiples must contribute a scalar divisible by \(P\), and its runs must be disjoint from the displayed block at 19. A missing endpoint block contributes 1.

Writing the runs of that second block as \(jP\), compute the product of the matrices with rows \((j,m),(m,0)\). For a product with rows \((a,b),(c,d)\), it suffices to test \(a,a\pm b,a\pm c\). This allows both signs and all positions. Equivalently, over a set closed under reversal, just test \(a,a\pm c\) since reversal transposes the matrix.

* At \(-7\), the total mass remaining after reserving \(4q\) is at most \(2(B-1)-4q<15P\). Thus the second block has digit sum at most 14. None of the \(2^{14}-1=16383\) strings qualifies.
* At \(+6\), the two endpoint cases at 19 are checked by the two-tail calculation directly. The two interior possibilities are \(13\) and \(31\), using \(3q\) in one parity and \(q\) in the other. Since the total in either parity is at most \(B-1\), the new block has sums at most \(\lfloor(B-1-3q)/P\rfloor=6\) and \(\lfloor(B-1-q)/P\rfloor=18\), in either order. The calculation covers both ordered sets of sizes 177099 and 480699, allowing overlap. No scalar qualifies.

For the latter enumeration, choose the increasing partial sums for each parity separately and interleave the successive differences. The number of nonempty strings with these budgets \(u,v\) is \(\binom{u+v+1}{u}-1\), by the same binomial convolution as for [equal budgets](prime-bases.md).

## Primality at the largest input

At \(+67\) only part of \(P-1\) needs to be factored. Let
\[
 F=2\cdot5^3\cdot1999\cdot65991151\cdot6620805277043,\qquad S=(P-1)/F .
\]
The checker certifies the listed prime factors, \(F\mid P-1\), \(2^{P-1}\equiv1\bmod P\), and
\[
 \gcd(2^{(P-1)/r}-1,P)=1
\]
for each prime \(r\mid F\). The order of 2 modulo every prime divisor of \(P\) therefore contains the full \(r\)-part of \(P-1\) for every such \(r\). Thus all divisors are 1 modulo \(F\). A proper factorization gives \(P=(1+aF)(1+bF)\) with \(a,b>0\), whence
\[
 S=u+Fv,\quad u=a+b,\quad v=ab\ge u-1.
\]
Consequently \(u\equiv S\bmod F\) and \(u\le(S+F)/(1+F)\). Checking 2,606,185 possible sums gives no nonnegative square \(u^2-4v\). This proves primality. The smaller prime certificates use full-order tests and trial division.

## Reproduction

[cert19.py](cert19.py) uses partial sums, integer square roots and the transposing endpoint search. [audit19.py](audit19.py) uses direct matrix products, an independent order check with filtering by square residues, and the fixed-end search. In fresh shells run one at a time and require both completion lines.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CERT19='1'
$env:BF_SEC='90'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_AUDIT19='1'
$env:BF_SEC='90'
.\lab.cmd Run oeis-a256174
~~~
