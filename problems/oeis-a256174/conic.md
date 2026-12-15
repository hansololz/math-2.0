# A stronger four-run bound for squarefree quotients

**Lean-verified.** For a balanced four-run return at an integer \(N>s^2\), use the quotient \(C\) and ordered divisors \(u,v\) of [the endpoint argument](outer-index.md). If \(C\) is squarefree, then
\[
                     2N^5<s^{14}.
\]
The exponent \(14/5\) improves on [the general exponent](signed-index.md) \(31/11\) in this case. No computational cutoff on the subtotal is needed.

The [denominator argument](denominator.md) extends the same bound to every case with \(ab\mid N\), including quotients with repeated prime factors.

More generally put \(Y=v-u,\ Q=(E^3-Y)/C\), let \(J\) be the positive denominator of \(Q\) in lowest terms, and put \(g=\gcd(E,C/J),\ \ell=\min(u,v)\). We prove
\[
                 4N^{10}g^2\ell^{2/3}<J^2s^{28}.                  \tag{1}
\]
In particular the penalty \(J\) divides the product of the full prime powers of exponent at least two in \(C\). In fact, if \(p\parallel C\), then \(p\mid E^3-Y\) by [the prime divisor test](index-prime.md#prime-divisors-occurring-to-the-first-power). That test gives \(p\mid E(E^3-Y)\) and, when \(p\mid E\), also \(p\mid u,v\). This proves the assertion on \(J\), including \(J=1\) for squarefree \(C\).

## An integer lower bound

Use the reversed runs \([a,x,y,b]\) with \(x=h+a,\ y=h+b,\ s=h+a+b\). Write
\[
 U=xy,\quad V=ab,\quad d=a-b,\quad E=h^2-a^2-b^2,\quad R=u+v .
\]
Recall \(CN^2=UV^2,\ EN^2=U(dN+V),\ uv=C^3\). Let
\[
 Z=Cds+(EN-Ud)E(h-a-b),\qquad T=Z/C.
\]
The [square identity](index-prime.md) and the product of the divisors give
\[
 T^2=2C+E^2+EQ,\qquad R^2=(E^3-CQ)^2+4C^3.
\]
Thus \(JT\) is rational with integral square and hence is an integer.

Define the weight-seven polynomial \(P=A+BRT\), where
\[
\begin{aligned}
 A={}&-2C^3(7E+3Q)-C^2(9E^3+2E^2Q+2EQ^2+Q^3)\\
     &-2CE^2(E^3-5E^2Q-5EQ^2-Q^3)-E^5(5E^2+5EQ+Q^2),\\
 B={}&2\big(C(3E+Q)+E^2(2E+Q)\big).
\end{aligned}
\]
All monomials have weight seven when \(C,E,Q,R,T\) have weights \(2,1,1,3,1\), respectively. Direct expansion gives
\[
       (A+BRT)(A-BRT)=(2C+3E^2+3EQ+Q^2)^2 H(C,E,Y),
\]
where \(H\ne0\) by [signed separation](signed-index.md). The other factor is positive since \(4(3E^2+3EQ+Q^2)=3E^2+(3E+2Q)^2\) and \(C>0\).

Now \(g\mid Y\) by \(Y=E^3-(C/J)(JQ)\), so \(g\mid R\) by the square identity for \(R\). Every monomial \(C^i E^j Q^l R^r T^w\) satisfies
\[
               i+2\ge l+w,\qquad i+j+r\ge2 .
\]
Writing \(C=J(C/J)\) shows \(J^2P\) is integral and divisible by \(g^2\). Consequently
\[
                       J^2|P|\ge g^2.                              \tag{2}
\]

## Comparison on the conic

For the variables \(C,E,Q,R,T\), multiply by \(N\) raised to the respective weight. The following list gives the resulting coordinates, denoted by primes. Put \(D=d+V/N,\ X=xL,\ W=y/L\), with \(L\) as in [the signed comparison](signed-index.md#bounding-the-change).
\[
\begin{aligned}
 C'&=UV^2,& E'&=UD,& R'&=U(a^6X+b^6W),\\
 Q'&=(U^2D^3-a^6X+b^6W)/V^2,&
 T'&=U\big(d^2h/V+hd/N+h-a-b\big).
\end{aligned}
\]
For \(Q'\) use \(N^3Y=U(a^6X-b^6W)\). For \(T'\), note that \((EN-Ud)/C=N/V\) and \(sV+U(h-a-b)=hE\). Hence \(T=dhE/V+U(h-a-b)/N\), as required.

Let \(t=\sqrt{a^2+b^2}\). For comparison replace \(h\) by \(t\), \(1/N\) by zero and \(L\) by one in this list, including in \(U,X,W,D\). Then \(P\) vanishes. This is a polynomial identity after clearing denominators. For a short verification take \(a=1-z^2,\ b=2z,\ t=1+z^2\) and expand after multiplying each coordinate by \((ab)^2\) raised to its weight. The result is the zero polynomial in \(z\). This covers every positive pair by taking \(z=b/(a+t)\) and scaling the three lengths by \((a+t)/2\). Each comparison coordinate is homogeneous of degree three times its weight.

## Explicit error bound

Set \(M=\max(a,b),\ m=\min(a,b),\ \alpha=2m/s,\ \delta=3s/N\). We have \(0<\alpha\le1\), \(2M<s\) and \(s>28\) by the endpoint and cubic bounds. For a quantity \(F\) and its comparison \(F_0\) call \((K,j)\) a bound if
\[
       |F|,|F_0|\le K,\qquad |F-F_0|\le K j\delta.
\]
For products multiply the \(K\)'s and add the \(j\)'s. For sums and differences add the \(K\)'s and use the largest \(j\). A fixed multiplier has \(j=0\).

The following bounds follow from [the signed comparison](signed-index.md#bounding-the-change) with slightly tighter size estimates.
\[
\begin{array}{c|c|c}
 F & K & j\\ \hline
 U &9s^2/16&2\\
 D &M&1\\
 X,W&9s/8&1\\
 h,\ h-a-b &s&1
\end{array}
\]
Indeed \(|h-t|\le s^2/N<1,\ |U-U_0|\le2s|h-t|\), while \(2U\le s^2+s/2\) and \(2U_0\le(s+1)^2\). Also \(|D-d|=Mm/N\le Ms/N\) and \(|d|=M-m\). We have \(L\le1+2s/N<9/8\). The changes in both \(X,W\) are at most \(3s^2/N\), and \(t+a,t+b\le s\).

It follows that the primed coordinates admit the bounds
\[
\begin{array}{c|c|c}
 F & K & j\\ \hline
 C' &\alpha^2s^6/28& 6\\
 E' &2s^3/7&3\\
 Q' &5s^3/(4\alpha^2)&7\\
 R' &s^9/50&9\\
 T' &6s^3/(5\alpha)&3
\end{array}
\]
For \(C'\) use \(V\le\alpha s^2/4\). For \(Q'\) the bound before rounding, in units of \(s^3/\alpha^2\), is
\[
       2(9/16)^2+9/16<5/4,
\]
using \(M^3/V^2=M/m^2,\ (a^6+b^6)/V^2\le2M^4/m^2\). For \(T'\), \(d^2/V\le M/m\le1/\alpha\), and \(hd/N\) has comparison zero and magnitude at most \(s^2/(2N)\). In bounding the change in the parentheses, the first and last terms contribute at most \((1/\alpha+1)s^2/N\). Together this gives a bound \(((2+1/56)s/\alpha,1)\) for the parentheses. Finally
\[
 \ell N^3\le (9/16)(9/8)s^3m^6<\alpha^6s^9/100 ,
\]
by selecting the term corresponding to \(m\) from \(R'\). Summing both terms with \(M\) in place of \(m\) gives the row for \(R'\).

Every monomial has \(j\le21+4l\le33\), a factor \(s^{21}\), and a power \(2i-2l-w\ge-4\) of \(\alpha\). The sum of the absolute coefficients multiplied by the numerical factors in the table is \(5281020711/105413504000<51/1000\). Since the comparison vanishes,
\[
 N^7|P|<\frac{51}{1000}\,s^{21}\alpha^{-4}\cdot33\delta .
\]
Apply (2), then multiply by \(N\alpha^4\) and use \(\alpha^4>100^{2/3}\ell^{2/3}N^2/s^6\). This proves (1), since \(4\cdot99\cdot51/1000<100^{2/3}\).

## Reproduction

In [Proof.lean](Proof.lean), the printed statement of `Boomerang.Four.squarefree_bound` is

~~~lean
∀ {N s x y C : ℤ}, Four N s x y →
  x * y * ((s - x) * (s - y)) ^ 2 = N ^ 2 * C → Squarefree C → 2 * N ^ 5 < s ^ 14
~~~

The general theorem `Boomerang.Four.conic_bound` proves the cubed version of (1) with \(C=JD,\ J>0,\ g\mid D,E,\ 0<\ell\le u,v\) assuming either \(D\mid E^3-(v-u)\) or squarefreeness of \(C\). Both theorems passed verification with Lean and Mathlib v4.36.0 on 2026-12-15. Both axiom reports list only `propext`, `Classical.choice` and `Quot.sound`. The Lean proof uses \(w=(a^2+b^2)/(ab),\ z=(a+b)t/(ab)\) and \(z^2=w(w+2)\) to check vanishing. It is independent of the polynomial search.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='1'
.\lab.cmd Verify oeis-a256174
~~~

[conic.py](conic.py) searches the reduced monomial basis. The separate [check_conic.py](check_conic.py) verifies the polynomial identities, all monomial bounds and the coefficient sum independently of the search. Run the following in a fresh PowerShell from the project root.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_CHECK_CONIC='1'
$env:BF_SEC='90'
.\lab.cmd Run oeis-a256174
~~~
