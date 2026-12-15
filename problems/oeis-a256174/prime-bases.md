# A finite list of prime bases for each cofactor

Fix an integer \(m\ge2\). Here is a way to restrict the primes \(p\) that could permit a shorter return for **any** positive exponent \(e\) with \(B\) or \(B+1\) equal to \(mp^e\). The list contains possible exceptions to the argument. Membership alone gives no evidence for a shorter return.

This uses the high-block projection of trogus discussed in [the campaign log](log.md), with the endpoint pair test from [three-power.md](three-power.md), the unit bound from [units.md](units.md), and explicit enumeration by two independent procedures. We make no priority claim.

## General bound on the number of bases

Write \(q=p^e,\ R=mq\pm1,\ N=qT,\ T=mR\). As in [the cofactor-four proof](four-cofactor.md), a shorter return implies a list with equal parity sums \(s<B\), mixed counts below \((2s^2+s)/4\) and zero scalar between \((1,-1)\) and \((1,1)^t\). For \(r/q=j/D\) reduced use the matrix with top row \((j,DT)\) and bottom row \((DT,0)\). A high entry has \(D=1\), all others are light. The sum of the high digits is at most \(m-1\) in each parity of the whole list.

If \(q<m\) keep \(p<m\) automatically. For all-high words, let \(J(t)\) be the largest product of a list of positive integers with sum at most \(t\), allowing the empty product. Then
\[
 m(mq-1)\le T\le\prod j\le J(m-1)^2,
 \qquad J(t)\le 3^{t/3}.
\]
The middle inequality follows from the numerator divisibility theorem. For the last one, each positive integer \(j\) satisfies \(j^3\le 3^j\), by checking 1 through 4 and then using \((1+1/j)^3<3\) for \(j\ge4\). Thus keep bases \(p\le (J(m-1)^2+m)/m^2\) as well.

In the remaining case a light projects modulo \(p\) to a unit multiple of \(E=\operatorname{diag}(1,0)\). At least one high block is necessary. Enumerate every nonempty positive string \(w\) of alternating sums at most \(m-1\) each. Put
\[
 \binom ac=\prod_{j\in w}\begin{pmatrix}j&m\\m&0\end{pmatrix}\binom10 .
\]
An interior block contributes \(a\) to the scalar. A left block contributes \(a-c\) or \(a+c\) because changing the sign of \(m\) conjugates by the diagonal with entries \(1,-1\). Read a right block backwards to obtain the same possibilities by transposition. Missing high blocks contribute 1. The prime \(p\) must divide one of these candidate integers.

For a boundary string read from its outer endpoint let \(x,y\) be the two parity sums and \(u,v\) the two mixed counts in units of \(q,q^2\) respectively. The argument of [the three-times calculation](three-power.md) gives
\[
 \max(mx-v,my-u)<m^2/2+m/(4q)
\]
by monotonicity from \(\sigma=s/q\) up to \(m\). As \(q\ge m\), both integers on the left are at most \(\lfloor m^2/2\rfloor\). Use \(a\pm c\) only for strings passing this test. The left expressions are nondecreasing when extending the prefix, so testing the entire string suffices.

There is no zero integer in the factorization. For \(a-c\), start with \((1,0)\) and apply the matrices from right to left, dividing each by \(m\). Track second over first after even steps and first over second after odd steps. The ratio starts at zero. A step from even to odd increases it by \(j/m\), and the other step replaces it by \(x/(1+jx/m)\le x\). The tracked ratio is strictly below one by the parity sum bound. All entries after a nonempty string are positive, proving the claim. The largest of the magnitudes is \(a+c\), which is the top coordinate of the reversed product on \((1,1)\). By unit domination it is at most \(A_{2m-2}\le(m+1)^{2m-2}\).

For length \(k\) the two parity lists are specified independently by increasing partial sums chosen from \(1,\ldots,m-1\). Equivalently, if the first list has length \(i\), the second has length \(i\) or \(i-1\). Including the empty word gives
\[
 \sum_{i=0}^{m-1}\binom{m-1}{i}
     \left[\binom{m-1}{i}+\binom{m-1}{i-1}\right]
     =\binom{2m-1}{m}
\]
by Pascal and Vandermonde. Each of the at most three integers per nonempty string has at most \(4(m-1)\) distinct prime factors at least \(m\), since \(m+1\le m^2\). An explicit upper bound on the number of exceptional primes is therefore
\[
 m+\left\lfloor\frac{J(m-1)^2+m}{m^2}\right\rfloor
  +12(m-1)\left(\binom{2m-1}{m}-1\right).
\]
This bound concerns the number of possible prime bases. The allowed exponents need not be bounded.

## Lean proof of the finite product test

Write \(P_m\) for the product of the absolute values of the interior and allowed endpoint scalars over all the enumerated strings. In [Proof.lean](Proof.lean) the definition is `Boomerang.Projection.blockProduct`. The right endpoint is tested as the top entry on input \((1,1)\), with the pair test applied to the reversed word. The empty word contributes 1. All factors are positive by `blockProduct_pos`.

**Lean-verified.** The theorem `Boomerang.prime_power_product` proves the full equality for every \(B>0,\ m>0,\ e>0\) and prime \(p\) with \(B\) or \(B+1\) equal to \(mp^e\), provided
\[
  3^{2(m-1)} < [m(mp-1)]^3,\qquad p\nmid P_m.
\]
The first inequality rules out the all-high case. When \(p<m\) the single digit \(p\) is already an admissible interior string, so the argument using the endpoint test only needs \(q\ge m\). The proof first obtains a single obstructing string and then proves that the explicit finite enumeration contains it.

The following corollaries discharge both conditions inside Lean. They apply at every positive exponent on either side of the pair. The lengths count primes left open by this particular test. A prime on the list may be covered by another theorem.

| \(m\) | Definition | Primes | Theorem in namespace Boomerang |
|---:|---|---:|---|
| 3 | basesThree | 9 | three_prime_blocks |
| 4 | basesFour | 23 | four_prime_blocks |
| 5 | basesFive | 78 | five_prime_blocks |
| 6 | basesSix | 223 | six_prime_blocks |
| 7 | basesSeven | 921 | seven_prime_blocks |

For each list with product \(C\), Lean checks \(P_m\mid C^a\) for a suitable explicit exponent, then checks every entry for primality and uses the prime divisor rule for products. The lists omit the redundant entry \(p=m\) at prime cofactors. Run `.\lab.cmd Verify oeis-a256174` at the project root under the CPU controls below. The exact statements, lists and axiom reports print during verification.

## Independent computational tables

The verifier includes all prime divisors of \(m\) conservatively. It also includes every prime failing the cubic size condition above. This suffices for the all-high case and applies to all input sizes. The verifier additionally checks the recurrence \(J(0)=1,\ J(t)=\max(1,\max_{1\le i\le t} i J(t-i))\) against the cubic bound.

For each of the following cofactors the conjectured equality therefore holds for **every** prime absent from the linked list, at **every** positive exponent. The special arguments for [two](twice-power.md), [three](three-power.md) and [four](four-cofactor.md) are much stronger at those cofactors.

| \(m\) | Strings | Candidate primes | Largest candidate | Sorted list |
|---:|---:|---:|---:|---|
| 2 | 2 | 4 | 7 | [2](prime-bases-2.json) |
| 3 | 9 | 10 | 109 | [3](prime-bases-3.json) |
| 4 | 34 | 23 | 1,109 | [4](prime-bases-4.json) |
| 5 | 125 | 79 | 70,877 | [5](prime-bases-5.json) |
| 6 | 461 | 223 | 11,771,827 | [6](prime-bases-6.json) |
| 7 | 1,715 | 922 | 423,112,799 | [7](prime-bases-7.json) |
| 8 | 6,434 | 3,072 | 277,410,144,961 | [8](prime-bases-8.json) |
| 9 | 24,309 | 11,305 | 55,377,843,258,343 | [9](prime-bases-9.json) |
| 10 | 92,377 | 41,479 | 123,633,353,705,835,511 | [10](prime-bases-10.json) |
| 11 | 352,715 | 174,738 | 23,431,277,597,072,057,051 | [11](prime-bases-11.json) |
| 12 | 1,352,077 | 569,391 | 824,688,822,939,179,572,148,689 | [12](prime-bases-12.json) |

[base_table.py](base_table.py) enumerates by appending digits and multiplying matrices. [check_bases.py](check_bases.py) chooses the two sets of partial sums separately, applies a column recurrence, computes the two endpoint expressions by counting unconsumed letters and checks the entire prime set. Both use integer factorization for suggestions. The verifier multiplies back each factorization and independently certifies the proposed primes by trial division or order certificates as in [the five-run check](five-family.md). These are informal computational proofs outside Lean.

Run separately in fresh PowerShell sessions at the project root. The first compares to the saved files, or generates them if absent and BF_SAVE=1. The second verifies the saved files directly.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_BASETABLE='12'
$env:BF_SEC='600'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_BASECHECK='12'
$env:BF_SEC='850'
.\lab.cmd Run oeis-a256174
~~~
