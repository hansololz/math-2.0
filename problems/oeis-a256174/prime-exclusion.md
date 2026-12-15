# The quotient of a balanced four-run return is composite

**Informal proof with exact computations.** Let \(N,s,x,y\) be integers with \(0<x,y<s,\ N>s^2\), satisfying
\[
 (2xy-s^2)N^2=xy((x-y)N+(s-x)(s-y)).
\]
Then the positive integer
\[
 C=\frac{xy((s-x)(s-y))^2}{N^2}
\]
is **composite**. This is a necessary condition on a return. It leaves the general four-run problem and the full minimum open.

The [divisor construction](outer-index.md) gives \(C\ge3\). We assume \(C=p\) prime. For small primes an exact square obstruction suffices. For large primes, we construct an integer polynomial in four integers associated to the return. The value has to lie strictly between 1631 and 1632. The proof uses no upper cutoff on \(s\) or \(N\), and does not use a GPU search.

## Four integers

Use the [prime-index argument](index-prime.md), including its notation \(E,U,V,M,m,h,\epsilon\). Thus \(U=xy,\ V=(s-x)(s-y)=Mm,\ E=2U-s^2,\ e=|E|\), and the two ordered divisors have values 1 and \(p^3\). We have
\[
 p\equiv1\bmod3,\qquad p<e<2p-1,\qquad e^3<2p^3,\qquad
 p\mid e^3+1 .
\]
The strict interval excludes \(p\mid e+1\). In the square identity \(E(v-u)=e(p^3-1)\) in either orientation. Therefore
\[
 q=\frac{e^2-e+1}{p},\qquad z=\frac{|Z|}{p}
\]
are integers, since \(p\mid Z^2\). In particular
\[
 z^2=2p+e^2+e(e+1)q-ep^2 . \tag{1}
\]
The four integer inputs will be \(p,e,q,z\). The notation \(q\) in this note differs from the comparison argument in the earlier notes.

### Small primes

[small_prime.py](small_prime.py) checks all \(p\le100000\) in two ways. For each prime \(p\equiv1\bmod3\), find a nonidentity cube root of 1 by raising successive nonzero residues to \((p-1)/3\). This succeeds since a polynomial of degree \((p-1)/3\) cannot vanish on all nonzero residues. If one root is \(a\), the two nontrivial roots are \(a,-1-a\). This determines the only possible values for \(-e\bmod p\), with at most one lift each to the strict interval. Test the cubic inequality and the original square \(Z^2\).

Independently, write \(e=p+k\). Since \(e^3<2p^3\), we have \(0<3k<p\) and \(p\mid k^2-k+1\). For each \(k\) up to \(\lfloor100000/3\rfloor\), trial division up to the square root of the remaining cofactor leaves any prime exceeding \(3k\) as the final cofactor. There can only be one such prime. After checking the range and cubic inequality, test (1). Both methods give the same 2507 pairs before the square check and none after it.

## Closeness to a comparison curve

Henceforth \(p>100000\). From [the endpoint gap argument](prime-gap.md) we use
\[
 s^3>648p^7,\quad s^3<16pN/3,\quad M>s/2.02,\quad r=M/m>100 .
\]
In particular, writing \(\eta=p^{-11/3}\), we have \(p/s^2<\eta/60\). Define \(w=(2p)^{-1/2}<1/440\) and
\[
 b=w^2 e,\quad Q=w^2q=2b^2-2w^2 b+2w^4,\qquad
 v=w^3z,\quad v^2=2b^4-b/4+w^2 b^2+w^4+2w^6 b . \tag{2}
\]
We take the positive square root where the radicand is positive. Only in this note, \(b\) is a scaled error and \(v\) a scaled square root.

Put \(h_0=\sqrt{M^2+m^2},\ U_0=(M+h_0)(m+h_0)\). The [endpoint ratio formula](outer-index.md#two-rational-quantities) gives
\[
 p^3=r^6\frac{M+h}{m+h}L^{2\epsilon},\qquad 1<L<1+2s/N .
\]
For a variable \(r'>1\), define
\[
  F(r')=(r')^6\frac{r'+\sqrt{1+(r')^2}}{1+\sqrt{1+(r')^2}},
 \quad B(r')=w^2\sqrt p\,\frac{r'-1}{r'}
       \sqrt{(r'+\sqrt{1+(r')^2})(1+\sqrt{1+(r')^2})}.
\]
We claim
\[
 \left|\log\frac{F(r)}{p^3}\right|<27p/s^2,\qquad
 |b-B(r)|<11p/s^2. \tag{3}
\]

Indeed \(|h-h_0|=e/(h+h_0)<p/M\). On the segment between \(h,h_0\), the absolute derivatives of both \(\log((M+t)/(m+t))\) and \(\log\sqrt{(M+t)(m+t)}\) are at most \(1/M\). Hence their changes are below \(5p/s^2\). Also \(2\log L<4s/N<64p/(3s^2)\), proving the first estimate.

The original equations give \(e=\sqrt{pU}\,|\epsilon(M-m)/V+1/N|\) and \(B(r)=w^2\sqrt{pU_0}(M-m)/V\). Removing \(1/N\) changes \(e\) by at most \(\sqrt{pU}/N<6p^{3/2}/s^2<p^2/s^2\). Replacing \(\sqrt U\) by \(\sqrt{U_0}\) then changes the result by at most \((2p+p^2/s^2)10p/s^2\), using \(\exp(t)-1<2t\) for \(0<t<1\). Multiplying the sum of errors by \(w^2\) proves (3).

## What the polynomial certificate checks

[prime-contact.json](prime-contact.json) contains four degree-18 polynomials \(R,D,B_0,V_0\) in \(w\) with coefficients in \(\mathbb Q(\sqrt[3]2)\), and 50 terms of an integer polynomial \(P\). Each record \([i,j,k,l,n]\) in the form contributes \(n p^i e^j q^k z^l\). We have \(d=2(i+j+k)+3l\le10,\ l\le1,\ \sum |n|=16998\). Define
\[
 A(b,v)=\sum n\,2^{-i}w^{10-d} b^j(2b^2-2w^2 b+2w^4)^k v^l ,
 \quad J(b,v)=8v A_b(b,v)+(32b^3-1+8w^2 b+8w^6)A_v(b,v).
\]
In particular \(A(b,v)=w^{10}P(p,e,q,z)\) at the inputs in (2). Along the positive square root \(v=v(b)\) of (2), the derivative of \(A(b,v(b))\) is \(J(b,v)/(8v)\).

The following bounds hold for every \(0\le w\le1/440\). Write \(T=1000w^{19}\). First,
\[
 |R-1.25|,|D-1.25|\le0.025,\qquad
 |B_0-0.63|\le0.005,\qquad |V_0-0.4|\le0.01 .
\]
The absolute values of the following four residuals are at most \(T\).
\[
\begin{aligned}
 &D^2-R^2-4w^2,\\
 &R^6(R+D)-8(2w+D),\\
 &8R^2 B_0^2-(R-2w)^2(R+D)(D+2w),\\
 &V_0^2-(2B_0^4-B_0/4+w^2 B_0^2+w^4+2w^6 B_0).
\end{aligned}
\]
Finally,
\[
 |A(B_0,V_0)-1631.4w^{10}|\le0.1w^{10},\qquad
 |J(B_0,V_0)|\le26w^4. \tag{4}
\]

These are exact polynomial checks by [verify_contact.py](verify_contact.py), independent of the discovery code. It expands without truncation, reducing \(\alpha^3=2\), \(\alpha=\sqrt[3]2\). To bound a polynomial by \(Cw^k\) it checks all coefficients below degree \(k\) are zero, then sums the absolute coefficient bounds after removing \(w^k\) at \(w=1/440\). To bound \(a+b\alpha+c\alpha^2\) it verifies \(n^3<2d^3<(n+1)^3\) for integers \(n,d\), then uses
\[
 \frac{|ad^2+bnd+cn^2|+|b|d+|c|(2n+1)}{d^2}.
\]

## From the certificate to the actual inputs

Set \(r_*=R/(2w)\), \(D_*=\sqrt{R^2+4w^2}\). Replacing \(D\) by \(D_*\) changes it by less than \(T\), by the first residual. The two identities
\[
 \frac{F(r_*)}{p^3}=\frac{R^6(R+D_*)}{8(2w+D_*)},\qquad
 B(r_*)^2=\frac{(R-2w)^2(R+D_*)(D_*+2w)}{8R^2}
\]
give
\[
 \left|\log\frac{F(r_*)}{p^3}\right|<100T,\qquad
 |B(r_*)-B_0|<100T.
\]
For detail, in the second and third residuals the changes from substituting \(D_*\) are below \(20T\) each by the displayed ranges. The two denominators are above 8. Use \(|\log(1+t)|\le2|t|\) for \(|t|\le1/2\), and \(B(r_*)+B_0>0.6\).

For every \(r'\) between \(r\) and \(r_*\), both endpoints exceed 100. The derivative of \(\log F\) with respect to \(\log r'\) is at least 6 since the fraction is increasing. The corresponding derivative of \(\log B\) lies between 0 and 2, since the factor \(1-1/r'\) contributes \(1/(r'-1)\) and each factor under the square root contributes at most 1 before halving. Thus
\[
 |\log(B(r)/B(r_*))|\le\tfrac13|\log(F(r)/F(r_*))|<\eta/3
\]
by (3), as \(100T<\eta/100\). Since \(B(r_*)<0.64\), this gives \(|B(r)-B(r_*)|<0.43\eta\). Together with (3) and the residuals this proves
\[
          |b-B_0|<\eta. \tag{5}
\]

## The contradiction

Throughout \(0.62\le b'\le0.64\), (2) gives \(0.35<v(b')<0.43\), \(|v'|<3,\ |v''|<40\). Indeed differentiate the radicand, whose first and second derivatives have magnitudes below 2 and 10, then use \(2v v''+2(v')^2\) for the second derivative. The polynomial \(Q\) in (2) is between 0 and 1 there, with derivatives of magnitudes at most 3 and 4.

The fourth residual gives \(|v(B_0)-V_0|<2T\). Changing \(V_0\) to \(v(B_0)\) in (4) changes \(A\) by at most \(34000T\) and \(J\) by at most \(10^7T\). To see this, \(A\) is linear in its second argument. The absolute values of \(A_v,A_b,A_{bv}\) are at most \(17000,15\cdot17000,15\cdot17000\), respectively, since a term has at most five factors and all factors have magnitude at most one. Apply these bounds to \(J_v=8A_b+8vA_{bv}\).

Put \(f(b')=A(b',v(b'))\). Thus \(|f'(B_0)|\le27w^4/(8\cdot0.35)<10w^4\). On the indicated interval \(|f''|<(5\cdot40+20\cdot9)17000<7\cdot10^6\) by the product rule. Both \(B_0,b\) lie in this interval by (5). Applying Taylor's theorem to \(f\), we conclude
\[
\begin{aligned}
 |P(p,e,q,z)-1631.4|
 &\le 0.1+w^{-10}\left(34000T+10w^4\eta+3500000\eta^2\right)\\
 &\le 0.1+34000000/440^9+80p^{-2/3}+112000000p^{-7/3}<0.15.
\end{aligned}
\]
This is impossible for an integer. It rules out all the remaining primes.

## Verification and discovery

To reproduce the endpoint check, small-prime enumerations and the full polynomial verification, use a fresh PowerShell session from the project root.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_VERIFY_PRIME='1'
$env:BF_SEC='120'
.\lab.cmd Run oeis-a256174
~~~

The certificate SHA256 is `4fb6aa26e6a82372afe26249af5363df76ebd5499c0c025f04a430dce8bc23ac`. Only the first congruence, square identity, cubic inequalities and earlier structural lemmas have Lean proofs. The full exclusion here uses the analytic argument and finite checks.

[puiseux.py](puiseux.py) generated the four curves by successively setting the coefficients of the four residuals to zero. [contact.py](contact.py) searched for integer combinations of monomials cancelling the low coefficients in both \(A\) and \(J\), using integer lattice reduction. [pick_form.py](pick_form.py) chose a combination with a nonintegral limiting value and small errors. Neither the numerical rankings nor any convergence assumption about infinite series is used in the proof. The degree-18 polynomials and the 50 integer terms are all the certificate needs.
