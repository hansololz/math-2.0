# An explicit lower growth rate

**Informal proof.** All logarithms are natural. The [acceleration
argument](acceleration.md) can be made uniform in the prime chosen,
giving the following strengthening for \(A=\)[A211384](problem.md).
\[
 \liminf_{n\to\infty}
 \frac{\log A(n)\,\log\log\log n}{\log n\,\log\log n}\ \ge\ 1 .
 \tag{1}
\]
In particular, for any fixed \(c<1\) the terms eventually exceed
\(n^{c\log\log n/\log\log\log n}\). The [local Lean proof](Proof.lean)
establishes the earlier result for every fixed exponent. The extra
uniform estimates and the limit here have not been formalized.

## A uniform step

Put \(\alpha=1/1000\). For every sufficiently large integer \(m\)
and every prime \(p\) above an absolute threshold with \(p\le m^\alpha\),
let \(P=A(p)\) and \(R=\lfloor p/(1000\log p)\rfloor\). We claim
\[
 A(12pm)\ \ge\ A(m)\min\{m^\alpha, RP\}.                      \tag{2}
\]
By **growth_primes**,
\(A(2pm)\ge A(m)\min\{P,\pi(2m)-\pi(m)\}\).
If \(P>m^\alpha\), this suffices by the prime number theorem.
Assume \(P\le m^\alpha\).

Choose a prime \(2p<q\le3p-2\) by the prime number theorem. As in the
[earlier proof](acceleration.md#the-two-incompatible-comparisons),
write \(Q=A(q)\ge3P+1\) and
\[
 D=(p-1)(q-1)^3,\quad F=p(q-1)^3,\quad E=(p-1)q^3,
 \qquad D<F\le E .
\]
This time set
\[
 H=\lfloor p/100\rfloor,\quad M=RP,\quad C=3pE,\quad
 J=(C+1)M^2+1,\quad K=2HDJ .
\]
Then \(K=O(p^{12}P^2)=O(m^{14\alpha})\) with an absolute constant.
Put \(X=\lceil m/K\rceil,\ n=KX,\ L=n/H\). We have
\(m\le n\le2m\) for all sufficiently large \(m\), and
\(X\gg m^{1-14\alpha}\). It suffices to show \(A(6pn)\ge M A(n)\).

Suppose the latter inequality fails. Apply **growth_primes** at
\(2n\) and \(4n\) to see that \(A(4pn)\ge P A(2n)\), since
\(\pi(4n)-\pi(2n)>m^\alpha\). Thus \(A(2n)<R A(n)\).
There is an integer \(H\le i<2H\) with
\[
 A((i+1)L)<(1+1/R)A(iL).                                    \tag{3}
\]
Indeed, for large \(p\), \(H\ge p/200\) and
\(H\log(1+1/R)\ge H/(2R)>\log R\). Multiplying the opposite
inequalities over the \(H\) intervals would contradict \(A(2n)<RA(n)\).
Using **ratios** here allows \(R\) nearly as large as \(p\).

With \(s=2iJ\) we have
\(DsX=iL\) and \(E(s+J)X\le(i+1)L\).
The second inequality follows from \((4H+1)(E-D)\le D\), since
\((E-D)/D\le7/(q-1)\) and \(q-1\ge2p\).
Telescope \(\sum_{c=1}^C A(cjX)\) as \(j\) runs from \(s\) to
\(s+J\). Its final value is below \(C M A(n)\), because
\(C(s+J)X\le6pn\). For some step every summand increases by less
than \(A(n)/M\). Write \(y=jX\) for its left endpoint.

For integers \(D\le d\le E,\ 1\le k\le3p\), the ratio
\(A(kt)/A(t)\) is a positive integer at most \(M\) on
\(dy\le t\le d(y+X)\). Both numerator and denominator vary by less
than \(A(n)/M\), and the denominator is at least \(A(n)\).
As in the earlier proof, an increase of the integer ratio is impossible,
and a decrease by at least one would require a denominator increase of
at least \(A(n)/M\). Thus it is constant.

To obtain uniformity, use the
[Baker–Harman–Pintz theorem](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/difference-between-consecutive-primes-ii/2EF13261B3B25458A25F41ED74AA2FC2)
that every \([x,x+x^{0.525}]\) contains a prime for sufficiently large \(x\).
Apply it at \(x=dy+1\). We have \(m\le dy\le4m\) and
\(dX\ge X\gg m^{0.986}\), so the interval for \(t\) contains a prime
and its predecessor. Subtraction at these two indices proves that
\(A(k)\) divides the constant ratio.

In each step \(d\to e\) with \(kd=(k-1)e\) for \(k=p\) or \(q\),
put \(B=A(k-1)\), \(U=A(dy)\), \(V=A(ey)\).
We get \(u(B+1)U=vBV\) for positive integers \(u,v\) with
\(vB<u(B+1)\le RP\). Thus \(u\le R<B\), ruling out \(u<v\).
If \(u>v\), the difference \(u(B+1)-vB\) is at least \(P\), yet
\[
 [u(B+1)-vB]U=vB(V-U)<RP\,U/R
\]
by (3), since both \(dy,ey\) lie in the chosen interval. Hence
\(u=v\). One \(p\)-step from \(D\) to \(F\) and three \(q\)-steps
from \(D\) to \(E\) imply
\(P/(P-1)\le (Q/(Q-1))^3<P/(P-1)\) as before. This proves (2).

## Induction on the index

Fix \(0<c<1\), and for \(t\) sufficiently large put
\(f(t)=c\log t/\log\log t\).
We prove \(\log A(n)\ge t(f(t)-B)\), \(t=\log n\), with a fixed
constant \(B\ge0\). For large \(n\) take a prime \(p\) by Bertrand's
postulate with
\[
 u=\log p=\alpha t\frac{\log\log t}{\log t}+O(1),\qquad
 m=\lfloor n/(12p)\rfloor,\quad v=\log m=t-u-\log12+o(1).
\]
Both \(p,m\) tend to infinity, both are below \(n\), and \(u\le\alpha v\)
eventually. Put \(l=\log t,\ h=\log l\). Then
\(\log u=l-h+\log h+\log\alpha+o(1)\).
The derivative of \(c x/\log x\) on \([\log u,l]\) is uniformly
\((c+o(1))/h\), so \(f(t)-f(u)=c+o(1)\).
Also \(v(f(t)-f(v))=O(u/h)=o(u)\), by the same derivative estimate
and \(\log(t/v)=O(u/t)\).

Since \(f(t)=o(u)\), the two losses are
\[
 \begin{aligned}
 t f(t)-v f(v)&=(c\alpha+o(1))t<\alpha v,\\
 t f(t)-v f(v)-u f(u)&=(c+o(1))u<\log R.
 \end{aligned}
\]
The last comparison uses \(\log R=u-O(\log u)\). Both inequalities
persist with \(f\) replaced by \(f-B\), since \(t\ge v+u\).
All thresholds above can thus be fixed independently of \(B\).
Choose \(B\) large enough to cover the finite initial range where
\(f\) is defined and the induction step does not yet apply. Increase
that range first so that both smaller indices in every subsequent
step lie in the domain of the induction.

Apply the inductive bounds at \(m,p\) and use (2) with \(12pm\le n\).
The first loss estimate handles the \(m^\alpha\) option and the second
handles \(RA(p)\). This completes strong induction. Since \(B\) is
fixed, taking \(c\) arbitrarily close to 1 proves (1).

The growth bound says nothing by itself about the specific remainder
of a predecessor term modulo the recurrence modulus.
