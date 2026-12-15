# A signed divisor difference for four runs

**Lean-verified.** Every positive balanced four-run return at an integer \(N>s^2\), where \(s\) is the common subtotal, satisfies
\[
   9N^{11}<s^{31}.
\]
This lowers the exponent in the previous estimate \(3N<s^{62/21}\) to \(31/11\). For a shorter return at \(N=B(B+1)\) with \(s<B\), it forces \(s>(9N^{11})^{1/31}\). It leaves the portion of the range above that threshold open.

See [shared factors](shared.md) for the Lean-verified improvement by a factor of \(\gcd(xy,s^2)^4\) on the left.

## Keeping the order of the two divisors

Use the notation from [the endpoint argument](outer-index.md). The four runs in reversed order are \([a,x,y,b]\), with \(x=a+h,\ y=b+h,\ s=a+b+h\). Let
\[
  U=xy,\quad V=ab,\quad d=a-b,\quad E=h^2-a^2-b^2.
\]
We have \(a,b\ge1,\ h>\max(a,b),\ EN^2=U(dN+V)\) and \(E\ne0\). Also \(28N<s^3\) gives \(s>28\). Take the positive integers \(C,u,v\) already obtained there, in the order
\[
  C N^2=U V^2,\quad
  a^4u=C^2((h-a)N-ah),\quad b^4v=C^2((h-b)N+bh).
\]
Here \(uv=C^3,\ u\ne v\) and \(2C\) is nonsquare. Write \(Y=v-u\), retaining its sign.

The previous proof uses \(q=E^2/C,\ J=(u^2+v^2)/C^3=2+Y^2/C^3\) and a polynomial \(R(q,J)\) with \(R(q,J)\ne0\). To recover a factor of that polynomial, substitute \(J=2+qT^2\). The result is
\[
  R(q,2+qT^2)=q^2 F(q,T)F(q,-T),
\]
where
\[
  F(q,T)=(2q-1)^2T^2+(-4q^3-6q^2+10q+6)T
            +q^4+2q^3-5q^2-6q-23.
\]
Set
\[
  H(C,E,Y)=E^2 C^4 F(E^2/C,Y/(EC)).
\]
This is an integer polynomial with explicit expansion
\[
\begin{aligned}
H={}&E^{10}+2CE^8-5C^2E^6-6C^3E^4-23C^4E^2\\
 &+(-4E^7-6CE^5+10C^2E^3+6C^3E)Y+(2E^2-C)^2Y^2 .
\end{aligned}
\]
We have \(H(C,E,Y)H(C,E,-Y)=C^{10}R(q,J)\). In particular **\(|H(C,E,Y)|\ge1\)**. The expansion applies even when an argument vanishes. The sum of absolute coefficients is 72. Under \((C,E,Y)\mapsto(k^2 C,kE,k^3Y)\), \(H\) scales by \(k^{10}\).

## A nearby zero

Put \(t=\sqrt{a^2+b^2}\) and \(W=(t+a)(t+b)\). Then
\[
  H(WV^2,Wd,W(a^6(t+a)-b^6(t+b)))=0 .
\]
Indeed take \(w=(a^2+b^2)/V,\ z=(a+b)t/V\). At these inputs the two arguments of \(F\) equal \((w-2)(w+1+z)\) and \(wz-w-1\), by direct multiplication. Substitution gives zero using \(z^2=w(w+2)\). The polynomial version of the calculation also covers \(a=b\).

The multiplier \(L\) from [the earlier argument](outer-index.md#two-rational-quantities) satisfies \(1\le L\le2,\ N(L-1)\le2s\). Using the two endpoint identities involving \(L\), we get
\[
 (N^2 C,NE,N^3 Y)
   =\left(UV^2,\ U(d+V/N),\ U(a^6xL-b^6y/L)\right).
\]
For example \(D=(h-b)N+bh=a^2NL/y\) gives \(N^3 v=Ua^6xL\). The other endpoint gives \(N^3 u=Ub^6y/L\).

## Bounding the change

Use \(\delta=3s/N\). For a pair of expressions \(f,f_0\), attach numbers \(j,m\) when
\[
  |f|,|f_0|\le m s^j,\qquad |f-f_0|\le m s^j j\delta.
\]
For products the degrees \(j\) add and the factors \(m\) multiply, by writing \(fg-f_0g_0=(f-f_0)g+f_0(g-g_0)\). For sums or differences at the same degree the factors add.

| \(f\) | \(f_0\) | \(j\) | \(m\) |
|---|---|---:|---:|
| \(2a\) | \(2a\) | 1 | 1 |
| \(2b\) | \(2b\) | 1 | 1 |
| \(3U/2\) | \(3W/2\) | 2 | 1 |
| \(2(d+V/N)\) | \(2d\) | 1 | 1 |
| \(xL\) | \(t+a\) | 1 | 2 |
| \(y/L\) | \(t+b\) | 1 | 1 |

To check the table, \(2a,2b<s\) and \(0<V/N<1\) give \(|d+V/N|\le s/2\). Its change from \(d\) is at most \(s^2/N\). Thus \(|E|N\le s^3/2\). As \(2t\ge a+b\), we get \(h+t\ge s/2\) and
\[
   |h-t|=|E|/(h+t)\le s^2/N<1.
\]
In particular \(t+a,t+b\le s\). We have \(2U=s^2+E\le s^2+s/2\) and \(2W=(t+a+b)^2\le(s+1)^2\), so \(3U/2,3W/2\le s^2\). Also \(|U-W|\le 2s|h-t|\). Finally the changes from \(x\) to \(xL\) and \(y\) to \(y/L\) are at most \(2s^2/N\). Add \(|h-t|\) to get the required estimates for the last two rows.

Apply these rules to the actual triple \((9N^2 C,3NE,27N^3Y)\) and the comparison triple \((9WV^2,3Wd,27W(a^6(t+a)-b^6(t+b)))\). The degrees are \(6,3,9\), respectively, with factor at most one in each case. In the first coordinate multiply the rows for \(3U/2\) and \(((2a)(2b))^2\), then scale by \(9/24\). The second coordinate is the product of the third and fourth rows. In the last coordinate the two terms have total factor at most \(3\cdot27/96<1\).

Every monomial of \(H\) now has degree 30 in this estimate. The comparison value is zero, and the actual value has absolute value at least \((3N)^{10}\). Hence
\[
  (3N)^{10}\le72s^{30}\cdot30\delta
             =6480s^{31}/N.
\]
The claimed inequality follows since \(9\cdot6480=58320<59049=3^{10}\).

## Scaling and prime powers

Two further results are Lean-verified in [Proof.lean](Proof.lean). If \(g>0\) divides \(N,s,x,y\), dividing all four runs and the denominator by \(g\) preserves the equation and the strict size condition. Applying the new bound gives
\[
     9N^{11}g^{20}<s^{31}.
\]
This is `Boomerang.Four.common_signed`.

For \(B=mq\) or \(B+1=mq\), with \(m\ge1\) and \(q=p^e\) a prime power, a nonempty positive balanced return at \(B(B+1)\) with at most four runs and subtotal \(s<B\) requires
\[
     9q^{11}<2^{60}m^{69}.
\]
This is `Boomerang.Projection.four_signed_cofactor`. The earlier projection bound gives a common divisor \(g\) of \(q\) and all runs with \(D=q/g\le (2m)^3\). The displayed scaling estimate forces \(9g^{20}<B^9\le(mgD)^9\), so \(9g^{11}<(mD)^9\). Multiply by \(D^{11}\) and substitute the bound for \(D\).

The same argument using the older estimate gives \((3N)^{21}g^{41}<s^{62}\) and \((3q)^{21}<2^{123}m^{143}\). Those two statements are `common_exponent` and `four_cofactor_exponent`. These deductions require no finite search.

## Verification

The symbolic checks are in [signed_index.py](signed_index.py). From the project root use a fresh PowerShell process.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_SIGNED_INDEX='1'
.\lab.cmd Run oeis-a256174
~~~

The [Lean proof](Proof.lean) uses the expanded polynomial directly. It does not depend on the Python computation.

The printed statement of `Boomerang.Four.signed_bound` is

~~~lean
∀ {N s x y : ℤ}, Four N s x y → 9 * N ^ 11 < s ^ 31
~~~

The only reported axioms are `propext`, `Classical.choice` and `Quot.sound`. Verify with Lean and Mathlib v4.36.0.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:LEAN_NUM_THREADS='1'
.\lab.cmd Verify oeis-a256174
~~~
