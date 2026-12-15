# Clearing the denominator in the conic bound

**Lean-verified.** Equations (1) and (3) and the special case with \(H=1\) are `Boomerang.Four.denominator_bound`, `signed_cube_quotient` and `outer_dvd_bound` in [Proof.lean](Proof.lean). Equation (5) uses a separate computational argument.

Consider a balanced four-run return at \(N>s^2\), with the lengths \(a=s-y,\ b=s-x,\ h=x+y-s\) and notation of [the conic proof](conic.md). Define positive integers \(K,H\) by
\[
               \frac{N}{ab}=\frac K H,\qquad \gcd(K,H)=1 .
\]
Then
\[
                  2 N^5 < H^2 s^{14}.                         \tag{1}
\]
In particular the bound \(2N^5<s^{14}\) holds whenever \(ab\mid N\), including repeated factors of the quotient \(C\). This generalizes the squarefree case because \(U=xy,\ CN^2=U(ab)^2\) give \(H^2\mid C\).

## The identity

Put \(d=a-b,\ w=a+b,\ E=2U-s^2,\ V=ab,\ P=EN-Ud,\ Y=v-u\). We have \(U=h^2+hw+V,\ E=h^2-w^2+2V,\ P^2=CU,\ dP=EV-C\). Then
\[
       E^3-Y=U E(h-w)^2-C h^2+2dP(E-V).                     \tag{2}
\]
To verify this, let \(\Delta\) be the left side minus the right side and \(Z=Cds+PE(h-w)\). Direct expansion gives
\[
\begin{aligned}
 CE\Delta={}&C(2C^2+CE^2+E^4-EY)-Z^2\\
 &+(E^2(h-w)^2-2Cd^2)(P^2-UC)+2C(dP-C)(dP-EV+C).
\end{aligned}
\]
This vanishes by [the square identity](index-prime.md). Cancel \(CE\ne0\).

Since \(H^2U=CK^2\) and \(HP=CK\), (2) gives the integer equation
\[
 H^2(E^3-Y)=C\left[K^2 E(h-w)^2-H^2h^2+2dKH(E-V)\right].       \tag{3}
\]
It also works without reducing \(K/H\). In particular \(D=C/H^2\) in the reduced case divides \(E^3-Y\), and \(D\mid C,U,P\). More generally in the unreduced case one can use \(D=C/\gcd(C,H^2)\). Applying the conic theorem with the complementary factor \(C/D\le H^2\) proves (1). In the reduced case retaining \(g=\gcd(D,E)\) and \(L=\sqrt[3]{\min(u,v)}\) gives
\[
                  2 N^5 gL < H^2 s^{14}.                     \tag{4}
\]

## A size estimate allowing repeated prime powers

The remaining argument is an informal proof using the [graded polynomial certificate](quotient-factors.md). It gives the additional estimate
\[
            2^{21} N^{104}<48\cdot10^{16}\, H^{82}s^{291}.       \tag{5}
\]
In particular the exponent for \(ab\mid N\) decreases from \(14/5\) to \(291/104\), at the cost of a constant. For small \(s\) one should take the better of (1) and (5).

We can assume \(\gcd(N,a,b,h)=1\). Indeed dividing all four quantities by their common divisor \(c\) divides \(s,x,y\) by \(c\), preserves the homogeneous return equation and gives \(N/c>(s/c)^2\). The new ratio \(N'/V'\) is \(cN/V\), so its reduced denominator divides \(H\). A proof of (5) for the reduced return gives (5) for the original, with a spare factor of \(c^{187}\) on the left.

Use \(M=\max(a,b),\ m=\min(a,b),\ \epsilon=\operatorname{sign}(a-b)\), and let \(\ell=L^3\) be the smaller endpoint divisor and \(\ell'=C^3/\ell\) the larger. The [ordering](index-prime.md) gives
\[
  M^4\ell=C^2((h-M)N-\epsilon Mh),\qquad
  m^4\ell'=C^2((h-m)N+\epsilon mh).
\]
Let \(R\) be the product of the complete prime powers in \(D\) at primes absent from \(\ell\). Set \(d_0=C/R\). We will show
\[
 R\mid M,h,P,Z,E^3-Y,\qquad
 \ell\mid d_0^3,\qquad \gcd(M,m)^2\mid d_0,\qquad d_0\le H^2 g L .       \tag{6}
\]

### Primes absent from the smaller divisor

Write \(\nu=v_p,\ r=\nu(D)>0,\ f=\nu(H)\), so \(c_p=\nu(C)=r+2f\). We have \(D\mid P,Z,E^3-Y\) by (3) and the formula for \(Z\). Also \(\ell\mid d_0^3\) follows from \(\ell\mid C^3\) since \(R\) has no prime in \(\ell\).

Suppose \(\nu(\ell)=0\) and put \(i=\nu(M),\ j=\nu(m),\ n=\nu(N)\). We have \(4i\ge2c_p\), so \(i>f\) and \(n\ge i+j-f>j\). Since \(p\mid U\), if \(j>0\) then \(p\mid h\), contrary to the common divisor assumption. Thus \(j=0\). The second endpoint equation yields
\[
  \nu((h-m)N+\epsilon mh)=c_p,\qquad \nu(h)\ge\min(c_p,i-f).
\]
The bracket in the first endpoint equation has valuation at least \(2\min(c_p,i-f)\). Hence
\[
  4i\ge2c_p+2\min(c_p,i-f).
\]
If \(i-f<c_p\), this implies \(i\ge c_p-f=r+f\). Otherwise it is immediate that \(i\ge r+f\). Thus \(p^r\mid M,h\).

In particular no prime of \(R\) divides both \(M,m\). For any \(b_0\) with \(p^{b_0}\mid M,m\), we have \(p^{2b_0}\mid C\) by the common-divisor argument of [the graded proof](quotient-factors.md#an-integral-divisibility-before-scaling). Consequently \(\gcd(M,m)^2\mid d_0\).

### Primes present in the smaller divisor

For \(r=\nu(D)>0,\ \nu(\ell)>0\), we show \(3\nu(g)+\nu(\ell)\ge3r\). This proves the last inequality of (6) by cubing, since \(d_0/H^2=D/R\).

* If \(p\nmid N\), the return equation \(EN^2=U((a-b)N+V)\) gives \(p^r\mid E\) since \(D\mid U\).
* If \(p\nmid E\), (3) gives \(p\nmid Y\). As \(p\mid\ell\), the other divisor is a unit, so \(\nu(\ell)=3c_p\).
* Otherwise \(p\mid N,E\), so \(p\mid s\). At least one outer length is divisible by \(p\), since \(C\mid V^4\). If both are, then so is \(h\), which is impossible after the reduction. Thus one is a unit, and \(h\) is a unit too. The bracket for the unit length is a unit. The two divisor valuations are therefore \(2c_p,c_p\). For the length divisible by \(p\) let \(i\) be its valuation. Its bracket has valuation at least \(i-f\) because \(n=\nu(N)\ge i-f\). This gives \(4i+c_p\ge2c_p+i-f\), so \(3i\ge c_p-f\ge r\). The inner length obtained by adding \(h\) to this endpoint is a unit, so the other inner length is divisible by \(p^r\). Its sum with the endpoint of valuation \(i\) is \(s\). Hence \(3\nu(s)\ge r\) and \(3\nu(E)\ge2r\) by \(E=2U-s^2\). This proves the required inequality.

### Applying the certificate

We use the proof of [the quotient-factor estimate](quotient-factors.md) from its scaling step onward, with \(d_0\) in place of its \(d\). Here \(R\) may have repeated factors and may share primes with \(d_0\). The needed replacements for the squarefree steps are as follows.

* \(M/R,\ (h-M)/R,\ d_0 N/V=P/R\) are integers by (6).
* The gcd bound on the two lengths follows from (6).
* \(R\mid Z\), and \(R\mid |E|^3+\ell\) because \(R\mid E^3-Y,\ R\mid\ell'\) and the sign of \(Y\) is the sign of \(E\).
* The bounds on the scaled denominators use \(d_0\mid C,\ \ell\mid d_0^3\), also in (6).

The remaining real comparisons, exceptional gap and polynomial argument are unchanged. The contradiction there rules out \(C/L^2>10^{16}d_0^{20}\), giving
\[
                       C\le10^{16}d_0^{20} L^2 .
\]

By [the conic estimates](conic.md#explicit-error-bound), \(m^2>LN/s\). Also \(M>s/4\) since \(h^2\le2M^2+M/2<4M^2\), and \(U>s^2/3\) by the thin inequality and \(s>28\). Thus \(C=U M^2m^2/N^2>Ls^3/(48N)\), yielding
\[
 s^3<48\cdot10^{16} N d_0^{20} L
 \le48\cdot10^{16} N H^{40}(gL)^{21}.
\]
Substitute (4) and rearrange to obtain (5).
