# An integer near a quadratic irrational

**Informal proof.** Consider a balanced four-run return at \(N>s^2\). Assume the two outer lengths \(a,b\) and the subtotal \(s\) are pairwise coprime. Use the divisor \(q\) constructed in [the numerator proof](numerator.md), supported on primes congruent to 1 modulo 3 in \(K=N/\gcd(N,ab)\). We will show
\[
                  N^5<L^{24}s^{11},\qquad L\mid 3q,             \tag{1}
\]
with \(L\mid q\) if \(9\nmid K\). In particular, for a bounded product of those prime powers the exponent of \(s\) decreases from \(5/2\) to \(11/5\). For large \(q\) the earlier bounds can be stronger.

## The ratio and the quadratic

Recall the positive integers \(\alpha,\beta,H,t,h\) from that proof. Put \(W=\alpha\beta,\ R=\alpha+\beta,\ F=Ht,\ D=\alpha-\beta\), reusing letters locally. We have
\[
 2h<s,\quad s>28,\quad K^2=st+W,\quad FN=K h W,\quad
 WK^4=(2WK+\alpha^3+F)(2WK+\beta^3-F).                       \tag{2}
\]
The last equality follows by dividing the [product identity](split-primes.md#a-strict-interval) by the sixth power of the common factor removed there. The formula for \(FN\) follows from \(HN=Kab\) and \(t\,ab=hW\).

Write \(K=Lz,\ R=Mz\) in lowest terms, so \(\gcd(L,M)=1\). Since \(K\mid 3qR\) and even \(K\mid qR\) when \(9\nmid K\), the divisibilities in (1) hold. By the strict interval and the middle offset divisibility,
\[
 \frac{15}{19}<r=\frac ML<\frac56,\qquad
 t\mid(L-M)(M+2L),\qquad  t<\frac35 L^2 .
\]
Indeed \(\gcd(t,z)=1\) and \((1-r)(2+r)<212/361<3/5\). In particular \(L>4\).

Define
\[
 X=\frac W{K^2},\quad u=\frac DK,\quad \eta=\frac F{K^3},
 \quad a_0=1-2r^3,\quad b_0=6r-4,\quad g(X)=a_0+b_0 X-X^2 .
\]
By (2),
\[
 u^2=r^2-4X,\qquad
 Xg(X)=\eta\,[u(X-r^2)-\eta].                                 \tag{3}
\]
Thus \(0<X\le r^2/4<1/5,\ K^2<5st/4,\ 0<\eta/X=h/N<1/(2s)\). Since \(r^2<7/10,\ |u|<1\), we have \(|g(X)|<\eta/X\).

If \(X<4/s\), then \(N=K^3hX/F<2K^3\), and
\[
 N^5<32(5/4)^{15/2}s^{15/2}t^{15/2}<s^{11}L^{24}
\]
by \(s>28,\ t<L^2\). Henceforth \(X\ge4/s\), so \(|g(X)|<X/8\).

Write \(X_0<X_1\) for the roots of \(g\), with
\[
 b_0^2+4a_0=4(1-r)^2(5-2r)>9/25 .
\]
As \(14/19<b_0<1\), we have \(X_1>2/3,\ X_1-X>1/3\). It follows that
\[
  |X-X_0|<3\eta/X<3X/8,\qquad X_0>X/2,\qquad |a_0|<9X/8 .    \tag{4}
\]

## Rational roots

Put
\[
 A=L^4-2LM^3,\quad B=6LM-4L^2,\quad G=A z^4+B z^2 W-W^2=K^4g(X).
\]
If the roots are rational, \(K^2 X_i\) are integers, as they solve the monic polynomial in \(W\) obtained from \(-G\). If \(G\ne0\), the gap gives
\[
  K^2/3<|G|<FK/X,\qquad N<3hK^2<2s^2t .
\]
This proves (1) since \(32t^5<sL^{24}\). If \(G=0\), (3) gives \(F=D(W-R^2)\). Therefore \(F\ge R^2-W\ge 3W\), whence \(N\le Kh/3<2s^2t\) again.

## Irrational roots

The following integer cancels the term linear in \(\eta\) in (3):
\[
 I=A z^2 G-FD\bigl((A+B M^2)z^2-M^2 W\bigr).
\]
In detail, define
\[
 T(Y)=\frac{r^6}{Y^2}-\frac{5r^4+a_0}{Y}+4r^2 .
\]
Then
\[
 \frac{I}{L^2 K^6}
  =a_0 g(X)-\eta u(a_0+b_0 r^2-r^2X)
  =-a_0\eta^2/X-\eta u r^2g(X)/X,
 \qquad
 \frac I{L^2 F^2}=T(X)+\frac{r^2u\eta}{X^2}.                  \tag{5}
\]
The last equality uses (3) once more and \(u^2=r^2-4X\).

Set \(\theta_i=L^2 T(X_i)\). The conjugates are distinct. Otherwise, subtracting the two values yields \(r^6(1/X_0+1/X_1)=5r^4+a_0\), implying
\[
  0=r^6b_0+(5r^4+a_0)a_0=1-4r^3+5r^4-4r^7 .
\]
This forces \(L\mid4\) by the rational root test. Hence both \(\theta_i\) are irrational. Also
\[
             A^2(I-F^2\theta_0)(I-F^2\theta_1)
                    \text{ is a nonzero integer}.             \tag{6}
\]
Indeed, for \(w_i=L^2 X_i\) one has
\(\theta_i=M^6/w_i^2-(5M^4+A)/w_i+4M^2\).
The reciprocals of the \(w_i\) have sum \(-B/A\) and product \(-1/A\). In the product in (6), symmetric terms involving their squares, their product times their sum, or the square of their product have denominators dividing \(A^2\).

By (4), the difference of the two nearby values of \(T\) satisfies
\[
 |T(X)-T(X_0)|\le
 \frac{2|X-X_0|}{X^2}(3/X+3)<22\eta/X^4 .
\]
Here \(|5r^4+a_0|<3\). Also \(|T(X)|<2/X^2\) since \(1+3X+4X^2<2\), and \(|T(X_1)|<11<2/X^2\). Thus (5) gives
\[
 |I-F^2\theta_0|<24L^2F^2\eta/X^4,\qquad
 |I-F^2\theta_1|<5L^2F^2/X^2 .
\]
Use \(A^2<2L^8X^2\) from (4) in (6). This yields
\[
                   K^3<240 F^5 L^{12}/X^4.                   \tag{7}
\]
Finally
\[
 N^5=\frac{K^{15}h^5X^5}{F^5}
    <240 K^{12}h^5 X L^{12}
    <\frac{240}{160}(5/4)^6(3/5)^6 s^{11} L^{24}
    <s^{11}L^{24}.
\]
The cancellation of four powers of \(X\) here keeps the bound uniform even when the smaller root approaches zero.
