# The smaller endpoint divisor cannot be 1 for a squarefree quotient

**Informal proof with exact computations.** Under the [four-run hypotheses](prime-exclusion.md), if \(C\) is squarefree then **both** positive divisors \(u,v\) of [the endpoint argument](outer-index.md) exceed one. This includes the prime obstruction, since for a prime index the smaller divisor would have to equal 1. The [prime proof](prime-exclusion.md) uses a smaller polynomial.

Assume one divisor is 1. We use the orientation \(\epsilon\), endpoints \(M>m\), and \(e=|E|\) as in [the prime gap argument](prime-gap.md). In particular \(C\ge3\).

## Integer parameters

The other divisor is \(C^3\). The cubic inequalities and the [argument for primes occurring once](index-prime.md#prime-divisors-occurring-to-the-first-power) imply
\[
 C<e<2C-1,\qquad e^3<2C^3,\qquad \gcd(e,C)=1,\qquad C\mid e^3+1.
\]
Indeed the inequalities give \(C-1<e<2C-1\) as before. At each prime dividing \(C\) the congruence \(e(e^3-(C^3-1))\equiv0\) holds, and the prime cannot divide \(e\) since it cannot divide both divisors. This also excludes \(e=C\). By squarefreeness \(z=|Z|/C\) is integral. We now take the four integer inputs to be
\[
 C,\quad e,\quad q=(e^3+1)/C,\quad z,\qquad z^2=2C+e^2+e q-e C^2 .
\]
The choice of \(q\) avoids dividing \(e^2-e+1\) by \(C\), which might fail at primes dividing \(e+1\).

The endpoint equations give \(C^2\mid M^4\), so \(C\mid M\). Also \(P^2=CU\) implies \(P=Ck\), giving \(U=Ck^2,\ N=Mmk\). For each prime \(l\mid C\) the equation \((h-m)N+\epsilon mh=Cm^4\) gives \(l\mid mh\). If \(l\mid m\), then \(l\mid U\) forces \(l\mid h\), contradicting \(\gcd(e,C)=1\). Thus \(C\mid h\).

## Size, including even quotients

The substitutions \(M=Cc,\ h=C(c+g)\) now give exactly the equations of [prime-gap.md](prime-gap.md) with \(p=C\), including (1) there. We do not assume \(g\) even. We still have \(0<g<c/2,\ c\ge3\), so \(s>2Cc>C^2\). For the strengthened estimate take \(C>100000\). The same proof gives
\[
 2C^2 gc<m^2<4S/5,\qquad
 S=mk,\qquad |S-c^3/g|<\tfrac{3}{2c^2}c^3/g.
\]
Indeed \(2cS>c+g\). The factor \(4(1+3/(2c^2))/5\) is below 1 even for \(c=3\). Thus \(c>\sqrt2 Cg>20\) and again \(c>(11/7)Cg\).

As in the earlier proof, \(\gcd(c,m)=1\), since a common prime would have its square dividing \(C\). It follows that \(\gcd(c,g)=1\). The divisibility before halving gives
\[
       2c+g\mid(c^2-\epsilon)^2,\qquad
       2c+g\mid(g^2-4\epsilon)^2 .
\]
The second statement uses \(g\equiv-2c\bmod(2c+g)\). In the case \(g=2,\ \epsilon=1\), the [exceptional case calculation](prime-gap.md) applies with \(t=c+1\) of either parity. The polynomial identities and cancellation use no parity of \(t\), and \(t>3C>750\) suffices. This leaves a nonzero right side in the last divisibility. The cases \(g=1,2\) would give \(2c+g\le64\), so \(g\ge3\).
Consequently
\[
 c<\tfrac12(1+4/9)^2g^4,\qquad
 g^3>\tfrac{11}{7}\frac{2C}{(1+4/9)^2}>1.5C .
\]
Now \(g>50\), whence \(c<\tfrac12(1+4/2500)^2 g^4<0.502g^4\). Substituting this improvement and \(s>2Cc\) gives
\[
 s^3>(22/7)^3(11/7)C^7/0.502>90 C^7.
\]
The rest of the estimates \(M>s/2.02,\ M/m>100,\ s^3<(16/3)CN\) follow unchanged.

## Comparison and exact polynomial checks

Use \(w=(2C)^{-1/2},\ \eta=C^{-11/3},\ b=w^2e,\ v_*=w^3z\). Then
\[
   w^4q=2b^3+2w^6,\qquad
   v_*^2=2b^4-b/4+w^2b^2+w^4+2w^6b.
\]
We use [the comparison in the prime proof](prime-exclusion.md#closeness-to-a-comparison-curve) with the weaker \(C/s^2<\eta/20\). Here [unit-contact.json](unit-contact.json) gives curves \(R,D,B_0,V_0\) of degree 26. [verify_unit.py](verify_unit.py) verifies the same four ranges and residuals with \(T=10^{10}w^{27}\) for \(0\le w\le1/440\). The coefficient check is the same full expansion in \(\mathbb Q(\sqrt[3]2)\). It also gives
\[
 |B_0-\sqrt[3]2/2+w/3|\le w^2 .
\]

We still have \(|b-B_0|<\eta\). For clarity, the right sides in (3) of the prime proof are now bounded by \(1.35\eta,\ 0.55\eta\), respectively. The polynomial errors of size \(100T\) are below \(0.01\eta\). For \(r'>100\), the logarithmic derivative of \(B\) with respect to \(r'\) in logarithmic coordinates is at most \(1+1/99<1.02\), and that of \(F\) at least 6. Hence the change in \(\log B\) is below \(1.36\cdot1.02\eta/6\). The change in \(B\) itself is below \(0.30\eta\), using \(B(r_*)<0.64\). This proves the claimed bound.

## Large indices

Take \(C>20000000\), so \(w<1/6000\). Write \(\mathcal P(C,e,q,z)\) for the polynomial specified by the 122 records \([i,j,k,l,n]\) in the certificate. Its coefficients have absolute sum 3046552. At fixed \(w\) define
\[
 A(b,v)=\sum n\,2^{-i}w^{18-d} b^j(2b^3+2w^6)^k v^l,\qquad
 d=2i+2j+4k+3l\le18 .
\]
Here \(l\in\{0,1\}\) and \(A(b,v_*)=w^{18}\mathcal P(C,e,q,z)\). Put \(L=8v,\ G=32b^3-1+8w^2b+8w^6\) and
\[
 J=L A_b+G A_v,\qquad
 K=L^3 A_{bb}+2L^2G A_{bv}+(L^2 G_b-8G^2)A_v.
\]
Along the positive square root \(v=v(b)\), we have \(v'=G/L\), so the first two derivatives of \(f(b)=A(b,v(b))\) are \(J/L,\ K/L^3\).

The checker proves at \((B_0,V_0)\)
\[
 |A-152622.6 w^{18}|\le w^{18}/20,\qquad
 |J|\le w^{11}/8,\qquad |K|\le w^4 .
\]
Each bound uses exact rational arithmetic, including the full binomial expansion of \((2b^3+2w^6)^k\).

On \(0.62\le b\le0.64\), the factors \(b,2b^3+2w^6,v(b)\) are below one in magnitude, their first three derivatives are bounded by \(3,40,1100\), respectively, and \(v>0.35\). For the third derivative use \(2v v'''+6v'v''=48b\). A product has at most nine factors, giving
\[
 |f'''|\le3046552(9\cdot1100+3\cdot9\cdot8\cdot40\cdot3+9\cdot8\cdot7\cdot27)<1.53\cdot10^{11}.
\]
Replacing \(V_0\) by \(v(B_0)\) changes \(v\) by at most \(2T\). This changes \(A,J,K\) by at most \(6.2\cdot10^6 T,10^{10}T,10^{14}T\), respectively. Indeed \(A\) is linear in \(v\), and \(A,A_v\) and their first two partial derivatives in \(b\) are bounded by \(3046552\) times \(1,27,1008\), respectively. Differentiate \(J,K\) in \(v\) using \(L<4,\ |G|<10,\ |G_b|<50\). Thus
\[
     |f'(B_0)|<w^{11}/20,\qquad |f''(B_0)|<w^4/20.
\]
Taylor's theorem gives
\[
\begin{aligned}
 |\mathcal P-152622.6|
 &\le 1/20+6.2\cdot10^6 T w^{-18}
 +w^{-7}\eta/20+w^{-14}\eta^2/40
 +1.53\cdot10^{11}w^{-18}\eta^3/6\\
 &\le 1/20+6.2\cdot10^{16}/6000^9
 +2^{7/2}C^{-1/6}/20+128 C^{-1/3}/40
 +512\cdot1.53\cdot10^{11}C^{-2}/6<0.14 .
\end{aligned}
\]
No integer lies in this interval.

## Finite checks

[unit_small.py](unit_small.py) also checks \(3\le C\le20000000\). It allows nonsquarefree candidates in the loops. Each method tests the divisibility \(C\mid e^3+1\) and the square requirement.

* In the first method, for \(C\le100000\) set \(k=e-C\), so \(0<3k<C\) and \(C\mid(k+1)(k^2-k+1)\). Trial division of both factors gives all possible \(C\). The three square pairs are \((624,719),(8949,9119),(34415,41079)\). Checking the [endpoint equations modulo small integers](index-gap.md#modular-checks) excludes the positive and negative signs of \(E\) respectively at moduli \(11,9\) for the first pair, \(13,4\) for the second and \(3,4\) for the third.
* Above 100000 the curve estimate on \(B_0\) gives \(|e-\sqrt[3]2\,C+\sqrt{2C}/3|<2\). With \(a=12599210498948731,\ d=10^{16}\), we have \(a/d<\sqrt[3]2<(a+1)/d\). Put \(j=\lfloor aC/d\rfloor-\lfloor\sqrt{2C}/3\rfloor\). The real center differs from \(j\) by less than 1.01 throughout the range. Checking \(j-3,\ldots,j+3\) gives no candidates.
* The second method uses \(s>C^2\) from the endpoint inequalities and [the uniform endpoint-ratio enclosure](index-gap.md#first-search-by-endpoint-ratio) at \(u=1,\ v=C^3,\ S=C^2\) for \(C\ge16\). Below 16 it checks the full interval. No square survived this calculation through \(C=20000000\).

## Reproduction

In a fresh PowerShell session in the project root, run

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_VERIFY_UNIT='1'
.\lab.cmd Run oeis-a256174
Remove-Item Env:BF_VERIFY_UNIT
$env:BF_UNIT_SMALL='20000000'
$env:BF_SEC='1200'
$env:BF_UNIT_METHOD='coarse'
.\lab.cmd Run oeis-a256174
$env:BF_UNIT_METHOD='ratio'
.\lab.cmd Run oeis-a256174
~~~

[contact3.py](contact3.py) and [pick3.py](pick3.py) produced the form. They are unnecessary for checking the result. The certificate SHA256 is `0bb6454c319fadda72aeb6450fb7bb63979a9309ee998f43c68952f3d3a3fe94`.
