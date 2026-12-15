# A sharper cutoff for the prime base

Given an integer \(m\ge2\), set
\[
 (A_0,C_0)=(1,1),\qquad (A_{j+1},C_{j+1})=(A_j+mC_j,mA_j).
\]
For a prime \(p>A_{2m-2}\) and \(e\ge1\), if one of \(B,B+1\) equals \(mp^e\), the minimum for \(N=B(B+1)\) is \(2(B+1)\).

| \(m\) | New cutoff \(A_{2m-2}\) | Earlier cutoff \((2m)^{2m-2}\) |
|---:|---:|---:|
| 2 | 7 | 16 |
| 3 | 166 | 1,296 |
| 4 | 9,045 | 262,144 |
| 5 | 900,931 | 100,000,000 |
| 6 | 143,482,219 | 61,917,364,224 |
| 7 | 33,509,858,201 | 56,693,912,375,296 |
| 8 | 10,807,542,004,553 | 72,057,594,037,927,936 |

Separate arguments give stronger results at some small cofactors, including all primes at \(m=2\). The recurrence applies uniformly to arbitrary \(m\).

## Why unit digits suffice

Suppose a shorter return exists and put \(q=p^e,\ N=qT\). The two parity sums of a shortest such list are below \(mq\). In the projection modulo \(p\), use the matrix \(E=\operatorname{diag}(1,0)\) when \(q\nmid r\), and
\[
 M_j=\begin{pmatrix}j&m\\m&0\end{pmatrix}
\]
for \(r=jq\). This takes account of the sign of \(T\equiv\pm m\bmod q\) by reversing the list in the negative case.

On nonnegative columns \(E\) is bounded above by the identity. Also \(M_j\) is bounded entrywise by \(M_1^j\) for \(j\ge1\). Indeed for input \((x,y)\) the first unit step gives \((x+my,mx)\). At each subsequent step the first coordinate increases by at least \(m^2x\ge x\), and the second remains at least \(mx\). The sum of all costs \(\lfloor r/q\rfloor\) is at most \(2(m-1)\) by adding the two rounded-down parity totals. Hence the projected product applied to \((1,1)^t\) has both coordinates bounded by \(A_{2m-2}\). Here \(A_j\ge C_j\) by induction together with \(m C_j\ge(m-1)A_j\), and both coordinates are nondecreasing.

If at least one projection \(E\) occurs, the difference of the coordinates is divisible by \(p\) from the scalar return condition. The projection argument in [Proof.lean](Proof.lean) shows this difference is nonzero. After the first projection encountered from the input, a zero second coordinate would have to catch up to the first one, or conversely after swapping. The remaining parity totals are too small, as quantified by `Projection.proj_bounds`. Thus \(p\le A_{2m-2}\).

If every run is divisible by \(q\), the numerator product theorem gives \(T\mid\prod j\). The product is positive and at most the top coordinate since \(M_j\) multiplies the previous top coordinate by at least \(j\). Now \(p\le T\), giving the same cutoff.

**Lean-verified.** The definitions and proofs are in [Proof.lean](Proof.lean). The recursive pair is `Boomerang.Projection.units`. The general bound is `Boomerang.Projection.unit_bound`, its consecutive-factor case is `Boomerang.Projection.pronic_unit_bound`, and the exact minimum above the threshold is `Boomerang.prime_power_units`.
