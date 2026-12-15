# Excluding small numerator factors by rational approximation

**Informal proof with exact computations.** Suppose a balanced four-run return at \(N>s^2\) has pairwise coprime \(a,b,s\). Write \(N/(ab)=K/H\) in lowest terms and take the divisor \(q\) constructed in [the numerator proof](numerator.md). If either
\[
               N\le 2^{2048}\qquad\text{or}\qquad H\le2^{256},
\]
then \(q>100\). Consequently the largest divisor of \(K\) supported on primes congruent to 1 modulo 3 is at least 103. The second alternative includes every squarefree quotient \(C\) under these coprimality assumptions. This does not resolve all denominators.

## Restricting the ratios

Use the notation and identities of [the quadratic argument](ratio.md). Suppose \(q\le100\). Since \(L\mid 3q\) and \(L>4\), \(L\) is either a product \(m\) of primes congruent to 1 modulo 3 with \(1<m\le100\), or \(3m\). The complete list of possible \(m\) is
\[
  7,13,19,31,37,43,49,61,67,73,79,91,97 .
\]
Take \(15L<19M,\ 6M<5L,\ \gcd(L,M)=1\). Write \(J=(L-M)(M+2L)\), so \(t\mid J,\ J<3L^2/5\).

We have \(s>60000000\) by [the primitive subtotal check](wide.md), since a common factor of the four lengths would divide \(a,b\). Also
\[
       |X-X_0|<3/(2s)<1/40000000
\]
by (3) in the quadratic argument and \(X_1-X>1/3\). Set
\[
 \Delta=B^2+4A,\qquad X_0=\frac{B-\sqrt\Delta}{2L^2},\qquad
 Y=M^2-4L^2 X_0 .
\]
Both programs test all 84 ratios with integer comparisons. In all cases \(\Delta\) is positive and nonsquare. In 17 cases either \(X_0<-10^{-6}\) or \(Y/L^2<-10^{-6}\), impossible since \(X>0\) and \(r^2-4X\ge0\). In the remaining 67 cases \(Y>0,\ X_0>1/5000\), so \(X>1/10000\).

In both alternatives of the theorem \(z<2^{512}\). Indeed \(K^2<5st/4<sL^2\) gives \(z^4<s^2<N\). If only the bound on \(H\) holds, then \(X>4/s\) and (7) of the quadratic argument gives
\[
 K^3<240(Ht)^5 L^{12}/X^4 < 2^{8+5(256+16)+108+56}=2^{1532}.
\]
Here \(t<2^{16},\ L<2^9,\ X>2^{-14}\). The alternative based on \(N\) uses only the elementary part of the quadratic argument.

## Bounding the approximation error

Put \(d=|\alpha-\beta|,\ \lambda=\sqrt{Y}\). We have \(d>0\), since equality would force \(\alpha=\beta=1\) and no integer \(K\) in the strict interval. Also \(\gcd(d,z)\le2\), since \(z\mid\alpha+\beta\). As \(|u|=d/K\),
\[
   \eta/|u| < K/(10s)<1/20 ,
\]
using \(K<L\sqrt{s},\ L\le300\). We have \(X_1-X>2/3-25/144>49/100\). Hence (3) yields
\[
 \left||u|-\frac{\lambda}L\right|
 \le\frac{4|X-X_0|}{|u|}
 \le\frac{4\eta}{X}\,\frac{r^2+\eta/|u|}{X_1-X}
 <\frac{4}{2s}\frac{3/4}{49/100}.
\]
Multiply by \(Lz^2=K^2/L<5st/(4L)\) to get
\[
                z|d-\lambda z|<4t/L\le4J/L.                 \tag{1}
\]

## Covering the integer points

Use \(T=16\cdot 2^{1024}\) and an integer \(P\) with \(0\le\lambda T-P<2\). The first program takes the integer square root of
\((M^2-2B)T^2+2\lfloor\sqrt{\Delta T^4}\rfloor\). The second takes the integer square root of
\((M^2-2B)T^2+\lfloor\sqrt{4\Delta T^4}\rfloor\). Both meet the error bound by squaring the endpoints. For each \(Z=2^j,\ 0\le j<512\), put \(c=\lfloor4J/L\rfloor+1\). We enumerate
\[
       Z\le z<2Z,\qquad |Td-Pz|\le cT/Z,\qquad \gcd(d,z)\le2 . \tag{2}
\]
Indeed \(Z|d-Pz/T|<4J/L+2z^2/T\). To check the rounding when \(4J/L\) is close to an integer, use the sharper coefficient above, \(375/98\) in place of 4 in (1). The saving exceeds \(1/8\) since \(J/L>1\), while \(2z^2/T<1/8\).

* [The first program](ratio_search.py) finds coprime \(p,b_0\) with \(1\le b_0\le Z,\ |e|=|b_0P-pT|\le T/Z\). It checks these inequalities directly. For \(m=b_0d-pz\) one has \(|mT-ez|\le b_0 cT/Z\). This bounds \(|m|\) by \((b_0 cT/Z+(2Z-1)|e|)/T\). If \(m=0\) only the first two multiples can occur. Otherwise intersect the two intervals for \(z\) and enumerate the progression \(-pz\equiv m\bmod b_0\).
* [The independent checker](verify_ratio.py) uses \(L\mid Q=\alpha^2-\alpha\beta+\beta^2\), since \(K\mid RQ\) and \(\gcd(L,M)=1\). We have \(4Q=M^2z^2+3d^2\). For \(m=L/\gcd(3,L)\), every prime of \(m\) is odd and different from 3. Thus \(\gcd(z,m)=1\), or a common prime would divide \(d\) too. Enumerate the residues \(e\bmod m\) with \(3e^2+M^2=0\bmod m\) and take \(d=ez\bmod m\). For this lattice the checker verifies two columns \((r_1,s_1),(x_1,y_1)\) satisfying the congruence with determinant of absolute value \(m\), so they form a basis. Put \(v=Ts_1-Pr_1,\ w=Ty_1-Px_1\). The second column has \(1\le x_1\le Z,\ |w|\le mT/Z\). Writing \((z,d)=n(r_1,s_1)+k(x_1,y_1)\) gives
\[
      |n|mT=|zw-x_1(Td-Pz)|\le (2m+c)T .
\]
For each \(n\), intersect the two intervals in (2) for \(k\). When \(n=0\) only \(|k|\le2\) can contribute.

## Exact square tests

Keep only positive integral bases \((Mz\pm d)/2\) that are coprime, with \(L\mid Q,\ \gcd(K,W)=1\). The sign of \(D\) is immaterial for both tests. The first uses the discriminant of the quadratic equation for \(F\) in (3),
\[
           d^2(W-R^2)^2-4WG.
\]
The second takes the square of the difference of the two factors of \(WK^4\) in (2) of the quadratic argument,
\[
           (\alpha^3+\beta^3+4WK)^2-4WK^4.
\]
Both must be nonnegative squares. These are two ways to compute the same integer.

From the project root run each command separately.

```powershell
$env:BF_BITS='512'
$env:BF_RATIO='100'
.\lab.cmd Run oeis-a256174
Remove-Item Env:BF_RATIO
$env:BF_VERIFY_RATIO='100'
.\lab.cmd Run oeis-a256174
Remove-Item Env:BF_VERIFY_RATIO, Env:BF_BITS
```

On 2026-12-15 UTC both exited successfully and matched eligible counts at every ratio. The first method enumerated 16,724,540 points before the base tests. Both found 56,912 eligible candidates and just one square, at \(L=73,\ M=59,\ d=55,\ z=1\). This forces \(s<K^2=5329\), impossible in the range left by the subtotal check. It provides a useful positive control. For example \(F=665,\ H=19,\ t=35\) reconstructs the reversed list \([3,73,146,76]\) at \(N=876,\ s=149\). The code also checks this return by exact rational folding. Both enumerators compare small strips against direct loops before the large calculation.
