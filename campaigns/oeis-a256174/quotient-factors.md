# Bounding the large prime factors of the four-run quotient

**Informal proof with an exact polynomial certificate.** Under the [four-run hypotheses](prime-exclusion.md), write \(C\) for the quotient and \(\ell\) for the smaller positive endpoint divisor. For every prime \(p\mid C\),
\[
                  p<10^{16}(C/p)^{21}.
\]
Equivalently \(p^{22}<10^{16}C^{21}\). This is a bound on prime factors of **the quotient**, which need not be prime factors of \(B\) when \(N=B(B+1)\).

We prove the following more general size estimate. Suppose \(C=dR\) with \(R\) squarefree and \(\gcd(R,d\ell)=1\). Then
\[
                     C\le 10^{16}d^{22}.                 \tag{1}
\]
For instance, one can take \(R\) to be the product of all the primes occurring exactly once in \(C\) and absent from \(\ell\). This bounds their combined contribution.

To see the prime corollary, take \(d=C/p\). There is nothing to prove if \(p\le2d^3\). Otherwise \(p\parallel C\). If \(p\mid\ell\), then \(p^3\nmid\ell\) since \(\ell<C^{3/2}\) and \(p>d\). Thus \(p\) divides both endpoint divisors. By [the congruence in the prime argument](index-prime.md#prime-divisors-occurring-to-the-first-power), \(p\mid e\), where \(e=|E|\). But \(p^3\le e^3<2C^3/\ell\le2p^2d^3\), impossible. Hence (1) applies with \(R=p\). Equality in the resulting bound cannot occur since \(10^{16}d^{21}\) is composite.

## Scaling the endpoint equations

Let \(L=\sqrt[3]\ell,\ n=C/L^2\). Since \(\ell\mid C^3\) and \(\gcd(\ell,R)=1\), we have \(\ell\mid d^3\) and \(L\le d\). We argue by contradiction, assuming
\[
                       n>10^{16}d^{20}.
\]
As in [the squarefree argument](unit-exclusion.md), let \(M>m\) be the endpoints, \(\epsilon=\operatorname{sign}(x-y)\), and \(h\) the middle offset. Use \(U=xy,\ V=Mm,\ P=EN-U(x-y)\), so \(P^2=CU,\ k=P/C=N/(Mm)>0\). At each prime \(p\mid R\), the identity
\[
 C^2((h-M)N-\epsilon Mh)=M^4\ell
\]
gives \(p\mid M\), and \(CN^2=UV^2\) gives \(p\mid N\). Also \(p\nmid m\), since otherwise \(p^2\mid C\) by \(C=E(V-(x-y)N)+U(x-y)^2\). The second identity \(\ell((h-m)N+\epsilon mh)=C m^4\) gives \(p\mid h\). The prime \(p\) divides \(P\) and \(Z\) by their square identities. Thus
\[
 a=M/R,\quad j=(h-M)/R,\quad y_0=dk
\]
are positive integers. Put \(b_1=a+j,\ t=2a+j\).

Scale all the original lengths and \(N\) by dividing by \(\sqrt L\). The scaled quotient is \(n\), smaller divisor 1, and larger divisor \(n^3\). We only use real identities after this scaling unless an integrality argument is supplied. Write
\[
 X=\frac{a\sqrt\ell}{d},\quad G=\frac{j\sqrt\ell}{d},\quad H=X+G,\quad
 S=mk,\quad W=\frac{m^3}{\sqrt\ell},\quad e'=e/L .
\]
Then \(M/\sqrt L=nX,\ h/\sqrt L=nH\). By substitution, just as in [the endpoint gap argument](prime-gap.md),
\[
\begin{aligned}
 GS&=X^3+\epsilon H,&
 W&=X(h-m)k+\epsilon H,&
 k^2&=t(h+m)/d,\\
 m^2/L&=n^2G(2X+G)-\epsilon e',&
 W(W+2XS-\epsilon H)&=\frac{XS^3}{2X+G}.
\end{aligned}
\]
The endpoint inequalities give \(e'<2n\), \(0<G<X/2\), and \(S=N/M>s>1\). Here \(M\ge R>2\) so the same thin estimate used to prove \(h<3M/2\) still applies.

Since \(nG^2>2\), these identities give
\[
      2n^2 GX<m^2/L<4S/5,\qquad
      2n^2G^2<\tfrac45(X^2+3/2).
\]
Indeed \(W^2<S^3/2\) and \(W^{2/3}=m^2/L\). As \(G\ge1/d\), it follows that \(X>nG\), hence \(X>20\) and \(S>(199/200)X^3/G\).

## An integral divisibility before scaling

First \(\gcd(M,m)^2\mid d\). If \(p^b\) divides both endpoints but \(p^{2b}\nmid C\), then \(CN^2=UV^2\) forces \(p^b\mid N\). The original formula for \(C\) gives the contradiction \(p^{2b}\mid C\). Since \(R\) is squarefree and coprime to \(d\), the assertion follows.

Let \(q_0=\gcd(a,t)=\gcd(a,b_1)\). The equation for \(W\) gives
\[
 d^2m^3=\ell\big(a(h-m)y_0+\epsilon d b_1\big),
 \qquad q_0\le d^2\gcd(a,m)^3\le d^{7/2}.
\]
The first estimate follows by taking the gcd of \(a\) with \(d^2m^3\). The equation for \(GS\) gives
\[
        jdm y_0=\ell a^3+\epsilon d^2 b_1 .
\]
Reduce modulo \(t\), using \(j\equiv-2a,\ b_1\equiv-a\). Cancel \(a\) at the cost of replacing \(t\) by \(t/q_0\). Since \(y_0^2=dt(h+m)\),
\[
 \frac{t}{q_0}\mid(\ell a^2-\epsilon d^2)^2,
 \qquad
 \frac{t}{q_0}\mid(\ell j^2-4\epsilon d^2)^2.          \tag{2}
\]
The exceptional zero on the right occurs precisely for \(\epsilon=1,\ G=2\). We exclude it separately below.

In all other cases \(2nj<2a<t\le25d^{19/2}j^4\) by (2) and \(\ell\le d^3\). Since \(s>2M=2Ca/d\), we deduce
\[
      s^3>\frac{16 C^3 n^4}{25d^{25/2}},\qquad
      \frac{C}{s^2}<2d^{25/3}n^{-11/3}.               \tag{3}
\]
The last inequality uses \(C\ge n\). Also \(m^2/M^2<3G/X<3/n\), and \(s=2M+MG/X+m<2.02M\). Since \(N=MS\) and \(M=CX/\sqrt\ell\), we have
\[
 s^3/N < 9C^2G/(\ell X)<9C .
\]

## The exceptional gap

Suppose \(G=2,\ \epsilon=1\). Then \(b_0=\sqrt\ell=2d/j\) is an integer and \(T=X+1\) is rational. In this paragraph \(T>2n\), \(f=T^2-3T+4,\ A=(T-1)Tf-(T+1)\). The exceptional-case identities of [prime-gap.md](prime-gap.md), which are polynomial identities, give
\[
 16W(W+A)=(T-1)T^2 f^3,\qquad
 8(n(T+1)m^2/L+W)=T f^2 .
\]
We claim the rational number
\[
           J=16(n^3+1-4T+19T^2)/T^3
\]
has \(b_0^5 J\in\mathbb Z\). Fix a prime and write \(\nu\) for its valuation on rationals. Since \(n^3=C^3/b_0^4\) and \(b_0^2\mid C^3\), we have \(\nu(n^3)\ge-2\nu(b_0)\). Thus the claim follows term by term whenever \(\nu(T)\le\nu(b_0)\), including when \(\nu(T)<0\).

If \(\nu(T)>\nu(b_0)\), then \(X=T-1\) is a unit at this prime and
\[
 (W-(T+1))^2=2T X^2(h-m)^2(h+m)/b_0
\]
has positive valuation. Thus \(W\equiv1\) modulo the prime. The cancellation in the exceptional-case calculation now works modulo the prime power of exponent \(3\nu(T)\). More explicitly, write \(w_0=1+5T-11T^2,\ v_0=-1-3T+8T^2,\ r_0=-1+4T-19T^2\). Substitution shows
\[
 16w_0(w_0+A)-(T-1)T^2f^3,\quad 8(v_0+w_0)-Tf^2,\quad
 v_0^3-r_0(T+1)^3w_0^2
\]
are in \(T^3\mathbb Z[T]\). First cancel the unit \(W+w_0+A\), obtaining \(16(W-w_0)\equiv0\) modulo this power. Then \(16(n(T+1)m^2/L-v_0)\equiv0\), where the expression \(n(T+1)m^2/L=C(T+1)m^2/\ell\) is rational. At odd primes its integrality follows from the second identity since 8 is invertible. At 2, when \(\nu(T)>\nu(b_0)\ge0\), the second identity gives integrality directly since \(\nu(T f^2)\ge3\). Indeed \(T\) even implies \(f\) even in the local ring. Thus taking the difference of cubes preserves the factor 16 even at 2. Using \(W^2=m^6/\ell\), cancel the units \(T+1,W\) to give \(\nu(J)\ge0\), proving the claim.

For the real size, let \(Y=T^{9/2}/4\). Then
\[
       1-10/\sqrt T<W/Y<1-0.8/\sqrt T.
\]
For the lower bound, the square root of \((T-1)T^2 f^3/16\) is at least \(Y(1-10/T)\) by expanding the factors or using \((1-1/T)(1-3/T)^3\ge1-10/T\). Also \(T^4/2<A<T^4\) and \(W\) exceeds this square root minus \(A\). For the upper bound, \(W>0.2T^{9/2}\) by the lower bound, so \(W^2<Y^2-0.1T^{17/2}\). Apply \(\sqrt{1-x}\le1-x/2\).

Now \(W=(4n^2 T-e')^{3/2}\), \(0<e'<2n\). Therefore
\[
  16n^3/T^3=\tfrac12(W/Y)(1-e'/(4n^2T))^{-3/2}.
\]
The last factor lies between 1 and \(1+2/(nT)\), by the mean value theorem. Adding \(16(1-4T+19T^2)/T^3\in(0,304/T)\) gives \(0<1/2-J<5/\sqrt T\) since \(T>10^{16}\). But \(b_0^5J\) is integral and \(5/\sqrt T<1/(2b_0^5)\) by \(b_0\le d^{3/2},\ T>2\cdot10^{16}d^{20}\). This contradiction finishes the exceptional case.

## A polynomial with a controlled denominator

We resume with (3). Define
\[
 e'=e/L,\qquad q'=(e^3+\ell)/(CL),\qquad z'=|Z|/(CL).
\]
Then \(q'=((e')^3+1)/n\). We have \(R\mid Z\). Also \(R\mid e^3+\ell\) because for each prime \(p\mid R\) we have \(p\nmid e\) by [the divisibility test](index-prime.md#prime-divisors-occurring-to-the-first-power), and \(e^3\equiv C^3/\ell-\ell\equiv-\ell\bmod p\).

Consequently
\[
           (dn)^3,\quad (de')^3,\quad (d^2q')^3,\quad (d^2 z')^3
           \quad\text{are integers}.
\]
For example \((dn)^3=d^3 C^3/\ell^2\) is an integer since \(d\mid C,\ \ell\mid d^3\). For the last two quantities use \(d^2/(CL)=d/(RL)\).

Our form \(\mathcal P\) is specified below. Each monomial \(n^i(e')^a(q')^k(z')^l\) satisfies
\[
 i+a+2k+2l\le10,\qquad 2i+a+k+l\equiv1\bmod3 .
\]
Its value multiplied by \(d^{10}\) therefore has integral cube. In addition all nonzero monomial values are rational multiples of \(1/L\) since \(L^3=\ell\). The cube of their sum after multiplication by \(d^{10}\) is an integer as well. Indeed every triple product is rational by the congruence and its cube is an integer, so it is integral. In particular
\[
                 \mathcal P=0\quad\text{or}\quad |\mathcal P|\ge d^{-10}. \tag{4}
\]

## Estimating the form

Use the [squarefree certificate argument](unit-exclusion.md) with the four **real** inputs \(n,e',q',z'\), \(w=(2n)^{-1/2}\), \(b=w^2e'\), \(v_*=w^3 z'\). The equations for \(w^4q',v_*^2\) are identical to those in that argument. We still have \(C^3/\ell^2=n^3\) as the endpoint divisor ratio. The degree-26 curves \(R_0,D,B_0,V_0\) and their four residual bounds in the certificate are unchanged. Here \(R_0\) denotes the first curve, to distinguish it from the integer \(R=C/d\).

We record the change to the approximation estimate explicitly. With \(r=M/m>100\), define \(F,B\) as [in the prime proof](prime-exclusion.md#closeness-to-a-comparison-curve) with \(p\) replaced by \(n\). We have
\[
  |\log(F(r)/n^3)|<41 C/s^2,\qquad |b-B(r)|<11 C/s^2 .
\]
The first follows since \(e<2C/L\le2C\), so the change from \(h\) to \(h_0\) contributes at most \(5C/s^2\), and the multiplier contributes less than \(4s/N<36C/s^2\). In the second estimate the effect on \(e\) of removing \(1/N\) is below \(9C^{3/2}/s^2<C^2/(Ls^2)\), since \(C/L^2=n>10^{16}\). Changing \(\sqrt U\) then costs less than \((2C/L+C^2/(Ls^2))10C/s^2\). Use \(b=Le/(2C)\) and \(\sqrt n=\sqrt C/L\).

Set \(\delta=d^{25/3}n^{-11/3}\). The two upper bounds above are below \(82\delta,22\delta\), respectively. The polynomial residual contributions \(100T_0\), \(T_0=10^{10}w^{27}\), are each below \(\delta\). The derivative comparison \(d\log B/d\log F\le1/3\), \(B(R_0/(2w))<0.64\) and \(\exp(t)-1<2t\) for \(0<t<1\) now give
\[
                       |b-B_0|<100\delta.               \tag{5}
\]

The [coefficient table](cubic-forms-18-19-13-6.json) is a list of integer vectors indexed by \((i,a,k,l)\). Choose the first of least absolute coefficient sum, 4149605132. [verify_unit.py](verify_unit.py) in its graded mode checks the two monomial conditions, the common curves, and the following three exact inequalities with the notation \(A,J,K\) of [the squarefree proof](unit-exclusion.md#large-indices). They hold for \(0\le w\le1/6000\), with the new polynomial and at \((B_0,V_0)\).
\[
 \left| A+42000000w^{19}\right|\le10^6w^{19},\qquad
 |J|\le10^9 w^{13},\qquad |K|\le4\cdot10^9 w^6 .
\]
Here \(A(b,v_*)=w^{18}\mathcal P\). As before, \(f(b)=A(b,v(b))\) for the positive square root in the scaled square identity. Replace \(V_0\) by \(v(B_0)\). The previous substitution bounds hold multiplied by 1400, which exceeds the ratio of coefficient sums. In particular \(f(B_0)\) differs from \(A(B_0,V_0)\) by at most \(10^{10}T_0\). Since \(8v>2.8\), the derivative bounds give \(|f'(B_0)|\le10^9 w^{13},\ |f''(B_0)|\le10^9 w^6\) using \(w<10^{-8}\). Also \(|f'''|\le 2.2\cdot10^{14}\) throughout \([0.62,0.64]\).

By Taylor's theorem and (5),
\[
\begin{aligned}
 \left|\mathcal P/w+42000000\right|
 &\le10^6+10^{10}T_0w^{-19}
      +10^{11} w^{-6}\delta +10^{13} w^{-13}\delta^2
      +2.2\cdot10^{20} w^{-19}\delta^3\\
 &<2\cdot10^6 .
\end{aligned}
\]
For the final step, the last three terms are bounded by \(8\cdot10^{11}d^{25/3}n^{-2/3}\), \(2^{13/2}10^{13}d^{50/3}n^{-5/6}\), \(2^{19/2}\cdot2.2\cdot10^{20}d^{25}n^{-3/2}\). They are respectively below 18, 43 and 1 under \(n>10^{16}d^{20}\).

Thus \(0<|\mathcal P|<44\cdot10^6w<d^{-10}\). This contradicts (4) and proves (1).

## Checking the certificate

Use a fresh PowerShell session at the project root.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_GRADED='1'
$env:BF_SEC='180'
.\lab.cmd Run oeis-a256174
~~~

The table has SHA256 `8c13cf39b7b5c84a609bd4e261841aefd1ece666b5d86b854597facf2232cfe3`. The checker also uses the four degree-26 curves from [unit-contact.json](unit-contact.json). No finite search over possible indices is needed in this proof.
