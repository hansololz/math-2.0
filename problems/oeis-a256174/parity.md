# A bound for any prescribed number of runs

Put \(q=p^e\) where \(p\) is prime. Let \(m,T\) be positive integers with \(T\equiv\pm m\bmod q\). Consider a positive list of \(k\ge2\) runs returning at \(N=qT\), with equal parity subtotals \(s<mq\). Set \(u=\lceil k/2\rceil,\ v=\lfloor k/2\rfloor\).

Let \(C_0=1\). For \(i=0,\ldots,k-2\), choose \(H_i\) to be the largest **divisor of \(q\)** at most \((2m)^i C_i\), and put \(C_{i+1}=H_i C_i\). Then
\[
                   u^u v^v\, T < m^k H_{k-2} C_{k-1}.
\]
Larger bounds on the divisors work too. In particular one can round down to powers of \(p\) without capping at \(q\), or dispense with rounding altogether.

## Proof

Write \(r/q=j/D\) in lowest terms for each run. By [the projection proof](five-family.md), \(T\mid\prod j\), and the product of the \(D\)'s is at most \(H_{k-2}C_{k-1}\). The last step repeats the bound for the previous digit because balance forces a repeated largest denominator. The product of all run sizes is at most \(s^k/(u^u v^v)\) by separate AM–GM inequalities on the two parities. Multiplying \(\prod j\) by \(q^k\) gives \(\prod r\prod D\). Use \(s<mq\) and cancel \(q^k\).

One elementary integer proof of the AM–GM step begins with
\[
 (n+1)x^n y\le y^{n+1}+n x^{n+1}.
\]
The difference between right and left at \(n+1\) equals \(y\) times the difference at \(n\) plus \((n+1)x^n(x-y)^2\). Take \(x=(n+1)b,\ y=n(a+b)\), where \(a\) is a new entry and \(b\) the sum of the first \(n\ge1\) entries. Cancelling \(n\) gives \((n+1)^{n+1}a b^n\le n^n(a+b)^{n+1}\). Induction now proves the desired product bound.

For consecutive factors take \(R=mq\pm1,\ T=mR\). Without rounding one gets \(C_i=(2m)^{2^i-i-1}\) by induction, and \(H_i=(2m)^{2^i-1}\). In particular
\[
 u^u v^v R < m^{k-1}(2m)^{3\cdot2^{k-2}-k-1}.
\]
This is a finite bound for fixed \(k,m\), with no bound on \(k\) assumed in the proof. It leaves the case where the run count can grow with the input.

## Formal scope

[Proof.lean](Proof.lean) defines `Projection.parityFactor` and proves `parity_product` and `parity_cutoff` in that namespace. The printed cutoff statement allows any monotone upper product bounds \(C_i\), \(C_0\ge1\), and any positive final bound \(H\). It assumes that \(d\mid q,\ d\le (2m)^iC_i\) imply \(dC_i\le C_{i+1}\) through \(i=k-2\), and at that final index also \(d\le H\). Its conclusion is \(u^u v^v T<m^k H C_{k-1}\). These are Lean-verified. The recurrence chosen above and the closed form without rounding are applications of that theorem.

## Six runs

**Application with a finite calculation outside Lean.** For every \(B\) such that \(B\) or \(B+1\) is \(mp^e\), \(1\le m\le5\), \(e\ge1\), a shorter return would need at least seven runs. Use [the five-run result](five-family.md) for shorter lists. In the six-run case we may assume \(B>100000\) by [the twelve-run check](twelve.md). As in the five-run argument, absorb any factors of \(p\) from \(m\) into \(q\) and use the earlier theorems for \(m=1,2\).

For \(3\le m\le5\), use `Projection.base_by_length` to restrict to primes \(p\le(2m)^4\). Compute \(c,d,h\) as in [the five-run bound](five-family.md), and let \(z\) be the largest power of \(p\) at most \(16m^4cdh\). The six caps are \(1,c,d,h,z,z\). It is enough to check powers while
\[
                 729(mq-1)<m^5cdhz^2.
\]
For each such power try both signs and sharpen the bound by replacing each cap by its minimum with \(q\). The bound with uncapped powers justifies stopping, independently of any sharper tests that excluded smaller powers.

In the multiplier check of [audit5.py](audit5.py) with BF_LENGTH=6, the exponent half-widths for each maximal power \(t^a\parallel N\) are \(4a\) when \(2t^{a+1}>3B+1\), and \(5a\) otherwise. Use the same base test at each maximal prime power with exponent four on the cofactor bound. The allowed subtotal is at most \(B-2\), since \(2s+6\le2B+2\). All other tests and prime certificates are the same as for five runs. The independent [families.py](families.py) search uses the earlier vanishing-block refinement, now with at most four consecutive high digits since the largest denominator repeats. The all-high alternative would contradict \(729B<m^5\) in this range.

| \(m\) | Signed inputs | Searches | Exponent vectors | Near ratios | Surviving |
|---|---:|---:|---:|---:|---:|
| 3 | 528 | 409 | 216,878,775,091 | 1 | 0 |
| 4 | 974 | 825 | 30,275,229,139,953 | 44 | 0 |
| 5 | 1,740 | 1,345 | 9,659,692,279,347 | 21 | 0 |

Run each block separately in a fresh PowerShell from the project root. Expect exit zero, final completion lines and the counts above from the larger check. The independent search has 324, 444 and 828 signed inputs and respectively 0, 5 and 8 near ratios. It excludes all of them as well.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_AUDIT5='5'
$env:BF_LENGTH='6'
$env:BF_ITEMS='6500000'
$env:BF_SEC='540'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_FAMILY='5'
$env:BF_LENGTH='6'
$env:BF_ITEMS='6500000'
$env:BF_SEC='420'
.\lab.cmd Run oeis-a256174
~~~
