# A gap below the largest four-run subtotals

**Informal proof.** Suppose \(B\) is a positive integer and a balanced four-run return at \(N=B(B+1)\) has common subtotal \(s<B\). Put \(t=B-s\). Then
\[
                       s < \bigl(8(2t+1)\bigr)^{104}.              \tag{1}
\]
Thus every fixed positive gap occurs for at most finitely many inputs. This estimate excludes an increasing number of the largest subtotals as \(B\) grows. The explicit constants are large. The [finite calculation](fixed-strip.md) gives exclusions for small gaps at every \(B\). Neither result covers the middle range of subtotals. The [shifted calculation](shift-gap.md) improves the bound to \(B<2^{261}(2t+1)^{88}\).

The argument is elementary. It uses an auxiliary integer polynomial that is small along the relevant branches at infinity, a form of Runge's method. It needs no primality or coprimality hypotheses.

**Lean-verified steps.** In [Proof.lean](Proof.lean), `Boomerang.Four.strip_equations` gives the bounds on \(E,L\), the equation for \(r^2\) and (2). `strip_no_root` and `strip_no_quadratics` exclude an integer root and the coefficient equations for two monic integer quadratic factors of the polynomial in \(w\) below. The passage to rational factorizations, the estimates and the search are separate arguments.

## A quartic for a fixed gap

Use the reversed runs \([s-y,x,y,s-x]\) and set
\[
 n=2t+1,\quad c=t(t+1),\quad N=s^2+ns+c,\quad
 d=x-y,\quad U=xy,\quad V=(s-x)(s-y),\quad E=2U-s^2,\quad L=d-2E .
\]
By [the thin and growth inequalities](outer-index.md), \(x,y>s/2\) and \(2|E|\le|d|<s/2\). Hence \(2U<N\). The equation \(EN^2=U(dN+V)\) gives
\[
 |L|\le |d|\,\frac{ns+c-E}{N}+\frac{2UV}{N^2}
 < (n+1/4)/2+1/4<t+1.
\]
Here \(4V<s^2\) and \(s(ns+c+s/4)<(n+1/4)N\) since \(c<n^2\). Thus \(|L|\le t\). For \(r=x+y\) one has
\[
 r^2=2s^2+2E+(2E+L)^2,\qquad V=s^2-sr+U .
\]
Substitution into the return equation gives
\[
 2sr(s^2+E)=(s^2+E)(3s^2+E+2LN)-4NE(ns+c-E).                  \tag{2}
\]

Put \(T=1/s,\ z=E/s\) and define polynomials
\[
\begin{aligned}
 P&=1+nT+cT^2,\qquad W=1+Tz,\qquad J=2W+(2z+LT)^2,\\
 M&=W(2+W+2LP)-4Pz(n+cT-z),\\
 f(T,z)&=M^2-4W^2 J .
\end{aligned}
\]
We have \(J=r^2/s^2,\ M=2Wr/s,\ f(T,z)=0\), and \(|z|<1/4\). The degree of \(f\) in \(z\) is 4 and its total degree is 8. Indeed \(s^8 f(1/s,E/s)\) is the polynomial obtained by squaring (2) and substituting for \(r^2\). Its value at \(s=0\) has nonzero \(E^4\) coefficient \(n^4\).

## Irreducibility

First \(f(0,z)\) is irreducible over the rationals. With \(w=2z,\ A=3+2L\) it becomes
\[
              (w^2-2nw+A)^2-4(w^2+2).
\]
A rational root is integral by monicity and would make \(w^2+2\) a square, impossible modulo 4. A factorization into two monic integer quadratics would give
\[
     (w^2-2nw+A+u)^2-(vw+q)^2.
\]
Indeed the two linear coefficients have even sum \(-4n\) and both constant terms are odd, so \(u,v,q\) are integers. Comparing terms gives
\[
 v^2=2u+4,\qquad vq=-2nu,\qquad q^2=u^2+2Au+8 .
\]
Thus \(v=2m,\ u=2(m^2-1)\). The case \(m=0\) contradicts \(vq=-2nu\), and \(m=\pm1\) would require \(q^2=8\). Otherwise \(q=2b\), and
\[
 mb=-n(m^2-1),\qquad b^2=(m^2-1)^2+A(m^2-1)+2.
\]
Since \(\gcd(m,m^2-1)=1\), we get \(m^2-1\mid b\), hence \(m^2-1\mid 2\), impossible. This proves the assertion.

Any factorization of \(f\) with both factors depending on \(z\) would specialize to one at \(T=0\), since the full \(z\)-degree is retained. To rule out a factor in \(T\) alone, suppose all coefficients vanish at some \(T_0\ne0\) and put \(s_0=1/T_0\). In the squared equation (2), the \(E^4\) coefficient is
\[
                (2s_0+n)^4-16s_0^2=0 .
\]
Also \(2s_0^2+2E+(2E+L)^2\) must be a square in \(\mathbb C(E)\), since the other side and its nonzero multiplier are both squares. Its discriminant must vanish, giving \(8s_0^2=4L+1\). Thus \(s_0^2\) is rational. As \((2s_0+n)^2=\pm4s_0\) and \(n\ge3\), \(s_0\) is rational. But \((4L+1)/8\) has odd 2-adic valuation. This proves irreducibility and primitivity in \(\mathbb Q[T][z]\).

## The coefficient estimate

Use the sum of absolute coefficients as polynomial norm. It is submultiplicative. In estimates only, scale \(T\) to \(T/n\) and \(z\) to \(nz\), denoting the scaled polynomial by a tilde. Then
\[
 \|\widetilde P\|\le9/4,\quad\|\widetilde W\|\le2,\quad
 \|\widetilde J\|\le6n^2,\quad\|\widetilde M\|\le24n^2,\quad
 \|\widetilde f\|\le600n^4 .
\]
For example the bound on \(M\) follows from \(2(4+9n/4)+9n(2n+n/4)\), using \(|L|<n/2\). Here \(n\ge3\).

Seek a multiplier \(R\) on the 27 monomials \(T^i z^j\) with \(0\le i\le9,\ 0\le j\le2,\ i+j\ge2\). We require the coefficients of \(fR\) to vanish on the 21 positions
\[
             0\le i\le9,\quad 0\le j\le6,\quad i+j>9 .
\]
Take \(D=2^{40}\). Give each input coefficient the integer range \([0,Dn^{i-j+7}]\). Each output coefficient in question then has absolute value at most \(600D n^{i-j+11}\), by the scaled bound on \(f\). The number of inputs exceeds \(D^{27}n^{294}\), and the number of outputs is at most \((2^{11}D)^{21} n^{294}\). The exponents come from summing \(i-j+7\) over the inputs and \(i-j+11\) over the outputs. All are nonnegative. Since \(40\cdot6>11\cdot21\), the difference of two distinct inputs gives the required nonzero \(R\).

Write
\[
                 fR=Q+T^{10}H,\qquad \deg_T Q\le9.
\]
Then \(Q\) has total degree at most 9, and \(d_0=\deg_z Q\le6\). The first nonzero \(T\)-coefficient of \(R\) survives in the product, so \(Q\ne0\). Its monomials all have total degree at least 2. In particular \(Q\) cannot be a multiple of \(f\). Such a quotient would have degree at most 1, and \(f(0,0)=A^2-8\ne0\). Thus the two polynomials are coprime also in \(\mathbb Q(T)[z]\) by primitivity.

We have
\[
       \|\widetilde{fR}\|\le600\cdot27 D n^{11}<2^{55}n^{11}.
\]
If \(s>2^{55}n^{21}\), at the point of interest the tail satisfies
\[
       s^9 |T^{10}H(T,z)|\le s^9(n/s)^{10} 2^{55} n^{11}<1
\]
by evaluating the scaled polynomial at \(n/s,z/n\). But \(s^9 Q(1/s,E/s)\) is integral. Since \(f=0\), we must have \(Q=0\) there.

## Eliminating the common zero

The integer polynomial \(A_0(T)=\operatorname{Res}_z(f,Q)\) is nonzero. Its Sylvester determinant uses \(d_0\) rows of \(f\) and four of \(Q\), and every term uses coefficients whose \(z\)-indices sum to \(4d_0\), by subtracting the row shifts from the sum of column indices. Hence
\[
 \deg A_0\le 8d_0+36-4d_0\le60,\qquad
 \|A_0(T/n)\|\le
 \frac{10!(2^{10}n^4)^{d_0}(2^{55}n^{11})^4}{n^{4d_0}}
 <2^{302} n^{44}.
\]
If \(Q=0\) at the point, \(A_0(1/s)=0\). The rational root test bounds \(s\) by the absolute leading coefficient of \(A_0\), at most \(2^{302}n^{104}\). This proves (1), including the earlier small-\(s\) case.
