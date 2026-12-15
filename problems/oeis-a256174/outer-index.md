# An arithmetic restriction on four balanced runs

For a balanced return with four positive runs and common subtotal \(s\) at an integer \(N>s^2\), the earlier estimate was \(13N<s^3\). This note develops two improvements.

* **Lean-verified.** The endpoint and divisor arguments give \(28N<s^3\). The checked declarations in [Proof.lean](Proof.lean) are `Four.thin`, `Four.outer_growth`, `Four.outer_index`, `Four.triple_square_bound` and `Four.cubic28` in the Boomerang namespace.
* **Lean-verified.** The theorem `Boomerang.Four.power_bound` gives \((3N)^{21}<s^{62}\), or equivalently \(3N<s^{62/21}\). The exponent \(62/21\) is strictly less than 3. The formal proof uses the polynomial identity directly and bounds the error by products and sums. The derivation below also explains how to find the polynomial by elimination.

All of these are necessary conditions. The denominator \(B(B+1)\) could still satisfy them for \(s<B\). They impose no restriction on a return with more than four runs.

## Notation and proportional bounds

Use the reversed list convention of [problem.md](problem.md). The list is \([a,x,y,b]\) with \(a=s-y,\ b=s-x\). Put
\[
 h=x-a=y-b,\quad U=xy,\quad V=ab,\quad d=x-y=a-b,\quad E=2U-s^2=h^2-a^2-b^2.
\]
The four-run equation and an immediate discriminant identity are
\[
 EN^2=U(dN+V),\qquad U(Ud^2+4EV)=(2EN-Ud)^2.
\]
We use [Proof.lean](Proof.lean), in particular the definition of `Boomerang.Four` and the earlier inequality \(2s^2<(x+y)^2\). Thus \(h>0,\ a+b<s\), and \(d^2+2V=a^2+b^2<N\).

In fact \(0<2|E|\le |d|\). For \(d<0\), the equation gives \(E<0\) and then \(2U<N\), which suffices. For \(d\ge0\), we get \(0<E<d+1\) using \(U,V<N\). Thus \(2U=s^2+E<N+d\), and
\[
 2EN^2 < (N+d)dN +2NV < (d+1)N^2.
\]
Integrality proves the assertion, including exclusion of \(d=0\).

### Strict growth from each endpoint

Set \(M=\max(a,b)\), \(m=\min(a,b)\). Since \(|E|\le(M-m)/2\), we must have \(h\ge M\). Indeed, \(0<h\le M-1\) would give \(-E\ge 2M\).

Assume equality \(h=M\). Swap \(x,y\) and \(a,b\) if necessary so \(b=M\). The discriminant and the absolute bound are unchanged by this swap. Now \(x=a+b,\ y=2b,\ E=-a^2,\ 2a^2\le b-a\). The discriminant is
\[
 (2b)^2\left(((a+b)(b-a))^2-2a^3(a+b)\right).
\]
The expression in parentheses is a square \(f^2\), with \(f\) a nonnegative integer. Let \(t=(a+b)(b-a)\), \(j=t-f\). Since \(j(t+f)=2a^3(a+b)\), we have \(0<j\le 2a^3/(b-a)\le a\). But \(j^2=2(a+b)(j(b-a)-a^3)\), impossible since \(j^2\le a^2<2(a+b)\).

Consequently \(x>2a,\ y>2b\). Both \(2a^2\) and \(2b^2\) are at least \(x+y\). For example if \(a>b\), then
\(b^2=x(x-2a)-E\ge x-(x-y)/2\). The other order follows by swapping the letters in this estimate.

## A quotient and a pair of divisors

Define
\[
 C=E(V-dN)+Ud^2,\qquad A=(h-a)N-ah,\qquad D=(h-b)N+bh.
\]
These are positive integers. For \(A\) use \(h>a\) and \(N>s^2>ah\). For \(C\) use the first identity below. Expanding and using the four-run equation gives
\[
 CN^2=UV^2,\qquad UAD=V^2 N^2,\qquad CAD=V^4.
\]
Two more identities hold by expansion alone.
\[
 C+dyD=a^2(E+d(N+s)),\qquad C+dxA=b^2(E+d(N-s)).
\]
**Divisibility step.** Write the first as \(C+kD=a^2 T\). Then \(z=CA/a^2\) solves
\(z^2-ATz+kAb^4=0\), by \(CAD=(ab)^4\). A rational root of this monic integer polynomial is integral. Hence
\[
 u=C^2 A/a^4=zT-kb^4
\]
is also integral. The second identity gives the corresponding result for \(v=C^2 D/b^4\). We have proved
\[
 u,v\in\mathbb Z_{>0},\qquad uv=C^3.
\]

Since \(D-A=dN+(a+b)h\) and \((a+b)h<N\), the larger endpoint has the smaller factor. For \(a>b\), \(A<D\) implies \(A^2<AD\le(ab)^4<a^8\). If \(\gcd(a,C)=1\), the divisibility \(a^4\mid C^2 A\) forces \(a^4\mid A\), a contradiction. For \(b>a\) exchange \(a,A\) with \(b,D\) in this comparison. Thus \(\gcd(M,C)>1\).

Moreover \(2U\) lies strictly between consecutive possibilities for a square other than \(s^2\), since \(0<|2U-s^2|<s\). As \(2C=2U(V/N)^2\), \(2C\) cannot be a rational square either. This excludes \(C=2\) and proves \(C\ge3\).

For the numerical estimate let \(t=x+y,\ w=2s-t\). We have \(4U\le t^2,\ 4V\le w^2\) and \(17w<10s\) from \(t^2>2s^2\). Then \(4913tw^2\le2400s^3\), since the difference on subtracting the left side from the right is \((10s-17w)(240s^2+408sw-289w^2)\). It follows that
\[
 784\,UV^2\le (784/64)(tw^2)^2 <3s^6,\qquad 28N<s^3.
\]


## Two rational quantities

Let \(P=N-a,\ Q=N+b,\ F=N^2+yQ\) and \(L=F/(NP)\). Then
\[
 1<L=1+\frac{sN+yb}{N(N-a)}<1+\frac{2s}{N}<2.
\]
Indeed \(s\ge2,\ yb+2sa<2s^2<sN\). Expansion using the four-run equation gives \(xFA=b^2N^2 P,\ yPD=a^2 F\), so
\[
 xA=b^2N/L,\qquad yD=a^2 NL.
\]
Put \(r=M/m>1,\ \epsilon=\operatorname{sign}(d)\). The divisor pair gives the rational number
\[
 K=\frac{\max(u,v)}{\min(u,v)}
  =r^6\frac{M+h}{m+h}L^{2\epsilon}.
\]
For instance when \(a>b\) we have \(D>A\), hence \(v>u\). Taking \(v/u\) gives the displayed formula. When \(b>a\) use \(u/v\). Thus \(1<K\le C^3\) and \(r^6<4C^3\).

We study the two rationals
\[
 J=K+1/K=\frac{u^2+v^2}{C^3},\qquad q=\frac{E^2}{C}=U\left(\frac{d}{V}+\frac1N\right)^2.
\]
Both follow from the identities already proved. In particular \(J>2\), \(J^2-4\) is a rational square, and \(2q\) is not a rational square.

### Comparison at the Pythagorean triple

Use real values \(h_0=\sqrt{a^2+b^2},\ U_0=(a+h_0)(b+h_0)\), and put
\[
 K_0=r^6\frac{M+h_0}{m+h_0},\quad J_0=K_0+1/K_0,\quad q_0=U_0 d^2/V^2.
\]
These comparison values lie on an explicit algebraic curve. Set \(w=r+1/r\), \(z=\sqrt{w(w+2)}\). Direct expansion and rationalization give
\[
 q_0=(w-2)(w+1+z),\qquad
 \frac{K_0}{r^5}=w-1+\sqrt{w(w-2)}.
\]
For the first formula use \(U_0/V=w+1+z\) and \(d^2/V=w-2\). For the second multiply \(r(r+\sqrt{1+r^2})/(1+\sqrt{1+r^2})\) by the conjugate ratio. Write
\[
 p(w)=w^5-5w^3+5w,\qquad t(w)=w^4-3w^2+1.
\]
These equal \(r^5+r^{-5}\) and \((r^5-r^{-5})/(r-r^{-1})\), respectively. It follows by adding \(K_0\) and its inverse that
\[
 J_0=(w-1)p(w)+(w-2)z\,t(w).
\]
Define
\[
 \begin{aligned}
 A_1(q)&=4q^2+12q+1,\\
 B_1(q)&=q^5+2q^4-5q^3+2q^2+q+2,\\
 R(q,J)&=(B_1(q)-A_1(q)J)^2-32q(2q+1)^2(J^2-4).
 \end{aligned}
\]
Then \(R(q_0,J_0)=0\). One direct check substitutes \(q_0=(w-2)(w+1+z)\) and \(J_0=(w-1)p(w)+(w-2)z\,t(w)\) into \(R\). The remainder on division by \(z^2-w(w+2)\) is zero. The [exact checker](outer_resultant.py) also recovers \(R\) as the resultant in \(w\) of
\[
 \begin{aligned}
 B(q,w)&=q^2-2q(w-2)(w+1)+(w-2)^2,\\
 T(q,w)-J&=qw^4+2w^3-(3q+2)w^2-4w+q+2-J.
 \end{aligned}
\]
Here \(B(q_0,w)=0\) and \(T(q_0,w)=J_0\).

### Separation from the curve

For the actual return the second term in \(R(q,J)\) is
\[
 2q\left(4(2q+1)(K-1/K)\right)^2.
\]
The factor being squared is a nonzero rational since \(K>1\) and \(q>0\). Thus \(R(q,J)=0\) would make \(2q\) a rational square, which is impossible.

The resultant has integer coefficients, the sum of their absolute values is 1612, and every monomial \(q^i J^j\) has \(i+3j\le10\). These facts, the discriminants and the polynomial identities can be checked by [outer_resultant.py](outer_resultant.py). In particular \(C^{10}R(q,J)\) is a nonzero integer. This gives our lower bound \(|R(q,J)|\ge C^{-10}\).


### Bounding the error

The bounds below are uniform in the ratio of the endpoints. We have \(h<a+b\) because \(E<2ab\). Thus \(M>s/4,\ m>s/(4r)\), and \(V>s^2/(16r)\). In particular \(r<2\sqrt C\) gives \(V>s^2/(32\sqrt C)\). Since \(\sqrt U>s/2\) from the strict growth inequalities,
\[
 N=\frac{V\sqrt U}{\sqrt C}>\frac{s^3}{64C},\qquad
 L-1<128C/s^2 .
\]
Also
\[
 |E|\le\sqrt C\sqrt U\left(\frac{|d|}V+\frac1N\right)
 <\sqrt C(s/m+1)<10C.
\]
Therefore \(|h-h_0|=|E|/(h+h_0)<20C/s\). On the segment between these two heights, the derivative of \(\sqrt{(a+t)(b+t)}\) is below 2 because the two factors have ratio between \(1/2\) and 2. Hence \(|\sqrt U-\sqrt{U_0}|<40C/s\).

Since \(|d|/V<1/m<8\sqrt C/s\) and \(\sqrt U/N=\sqrt C/V\),
\[
 \left|\sqrt q-\sqrt{q_0}\right|
 \le \frac{|d|}V\left|\sqrt U-\sqrt{U_0}\right|+\frac{\sqrt U}N
 <352 C^{3/2}/s^2.
\]
Here \(\sqrt q<10\sqrt C\) and \(\sqrt{q_0}<16\sqrt C\), using \(\sqrt{U_0}<2s\). Consequently \(|q-q_0|<9152 C^2/s^2\).

The function \(g(t)=(M+t)/(m+t)\) is below 2 and has derivative of absolute value below \(1/M\) for \(t>M\). Thus \(|g(h)-g(h_0)|<80C/s^2\). Also \(|L^{2\epsilon}-1|<3(L-1)\). It follows that
\[
 |J-J_0|\le |K-K_0|
 \le r^6\big(2|L^{2\epsilon}-1|+|g(h)-g(h_0)|\big)
 <3392 C^4/s^2.
\]
The first inequality uses \(K,K_0>1\).

Let \(H=256C\). The quantities \(q/H,q_0/H,J/H^3,J_0/H^3\) lie in \([0,1]\). For the last two, \(J\le C^3+1,\ J_0<8C^3+1\). The difference in each normalized pair is below \(36C/s^2\). Telescoping the factors in any normalized monomial gives a difference at most \(10\cdot36C/s^2\). Rescaling costs at most \(H^{10}\), so
\[
 C^{-10}\le |R(q,J)-R(q_0,J_0)|
 \le 1612\cdot360(256C)^{10} C/s^2
 < 2^{100} C^{11}/s^2.
\]
Thus \(s^2<2^{100} C^{21}\). Substituting into \(784N^2C<3s^6\) gives
\[
 (3N)^{21}<s^{62}
\]
because \(27^{21}2^{100}<28^{42}\).

## Reproduction

The Lean theorem takes \(N,s,x,y\) in \(\mathbb Z\) with the single hypothesis `Four N s x y`. This means \(0<x,y<s\), \(s^2<N\) and the four-run equation. The earlier `four_of_return` gives this hypothesis for a positive balanced four-run return. The printed axiom report for `power_bound` contains only `propext`, `Classical.choice` and `Quot.sound`. Neither finite enumeration nor the symbolic checker is used as a proof oracle.

In fresh PowerShell processes from the project root, use the following for the symbolic checks and the Lean part respectively.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_OUTER_RESULTANT='1'
.\lab.cmd Run oeis-a256174
~~~

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='1'
.\lab.cmd Verify oeis-a256174
~~~
