# An arithmetic test for the four-run quotient

Use the hypotheses of [the endpoint argument](outer-index.md). For an integer \(N>s^2\) and a balanced four-run return, write the runs in reverse time order as \([a,x,y,b]\), with \(x=a+h,\ y=b+h,\ s=a+b+h\). Set
\[
 V=ab,\qquad U=xy,\qquad d=a-b,\qquad E=2U-s^2=h^2-a^2-b^2.
\]
The quotient and the endpoint divisors are positive integers satisfying
\[
 CN^2=UV^2,\quad uv=C^3,\quad
 a^4u=C^2((h-a)N-ah),\qquad b^4v=C^2((h-b)N+bh).
\]
They exist by § “A quotient and a pair of divisors” of the endpoint argument. In particular \(C\) is the specific quotient of the return, with no choice of auxiliary scale.

**Square identity, Lean-verified.** The integer
\[
 C\big(2C^2+CE^2+E^4-E(v-u)\big)
\]
is a square. This is `Boomerang.Four.outer_square` in [Proof.lean](Proof.lean).

**Prime consequence, Lean-verified.** If \(C=p\) is prime, then \(p\equiv1\pmod3\). The proof uses only the defining equation and inequalities for four runs. It does not require the numerical exclusion of small \(C\). The checked declarations are `Boomerang.Four.outer_cubes` and `Boomerang.Four.prime_index`.

## The square and two bounds

The return equation is \(EN^2=U(dN+V)\). Set \(P=EN-Ud,\ w=a+b,\ Y=v-u\). Then
\[
 PN=UV,\qquad PV=CN,\qquad P^2=UC,\qquad dP=EV-C.
\]
An explicit square root is
\[
 Z=Cds+PE(h-w).
\]
Indeed put \(F=hw(w^2-2V)-V(w^2-V)\) and \(G=hw(w^2-3V)\). Multiply the equation for \(v\) by \(a^4\), subtract that for \(u\) multiplied by \(b^4\), and cancel \(V\), using \(CN=PV\). This gives
\[
 V^3Y=C(EV-C)F+C^2G.
\]
Use \(P^2=UC,\ dP=EV-C\) to expand \(Z^2\). Substituting the preceding expression for \(V^3Y\), we get
\[
 V^3\left(Z^2/C-2C^2-CE^2-E^4+EY\right)
 =(-2V^3+E(G-F))\left((EV-C)^2-CUd^2\right)=0.
\]
The first equality follows by expansion with \(s=h+w,\ d^2=w^2-4V,\ U=h^2+wh+V,\ E=h^2-w^2+2V\). The last factor vanishes by the identities for \(P\).

Order the two divisors as \(l<r\). In fact \(r=v\) if \(a>b\) and \(r=u\) otherwise. The difference of the expressions in parentheses defining \(v\) and \(u\) is \(dN+(a+b)h\), which has the sign of \(d\). The fourth powers in the denominators reinforce this ordering. Also \(d\ne0\) and \(E\) has sign \(\epsilon=\operatorname{sign}(d)\). Write \(e=|E|\).

The two bounds are
\[
 \boxed{\quad r-l<e^3+3Ce,\qquad e^3<2r.\quad}
\]
For the first, put \(i=a(h-b),\ j=b(h-a)\), both positive by strict endpoint growth. The same substitution for \(V^3Y\) gives
\[
 V^3(E^3+3CE-Y)=C\left(EV(i^2+j^2)-Cij\right).
\]
Indeed the difference of the two sides is \(EV((EV-C)^2-CUd^2)\). If \(E>0\) then \(EV=C+dP>C\) and \(i^2+j^2\ge2ij\). If \(E<0\) the right hand side is strictly negative. Both cases give the asserted strict inequality.

For the second let \(M=\max(a,b),\ m=\min(a,b)\) and
\[
 W=(M-m)N+\epsilon Mm,\qquad D=(h-m)N+\epsilon mh.
\]
We have \(W>0,\ D-W=(h-M)(N+\epsilon m)>0\), and \(eN^2=UW,\ r N^4=U^2 M^4 D\). It suffices to show \(UW^2<2M^4 N^2\).

The earlier \(28N<s^3\) gives \(s>28\), hence \(20M<N\). Since \(2e\le M-m\), we have \(h^2\le M^2+m^2+M/2\le (M+3m/4)^2\), using \(m\ge1\). Thus \(s\le 2M+7m/4\) and
\[
 200U\le100s^2+50M\le(20M+19m)^2.
\]
The gap between the two squares in this last comparison is at least \(60Mm\). Moreover
\[
 20W\le(20M-19m)N,\qquad
 (20M+19m)W<20M^2N.
\]
Squaring the latter inequality proves the bound on \(UW^2\).

## Prime divisors occurring to the first power

**Informal argument.** Suppose \(p\parallel C\). The square identity implies
\[
 E(E^3-Y)\equiv0\pmod p
\]
because \(p\mid Z\). In fact \(p\mid E\) exactly when \(p\) divides both \(u\) and \(v\).

One implication follows from the displayed congruence. Conversely suppose \(p\mid E\) but \(p\nmid u\). Then \(p\mid a\) and \(p^3\mid v\). The quotient equation forces \(p\mid N\) and the equation for \(v\) gives \(p\mid bh\). As \(E=h^2-a^2-b^2\), this gives \(p\mid b\) as well. Now \(p\mid d,\ p\mid V\), in contradiction with
\[
 C=E(V-dN)+Ud^2.
\]
The case \(p\nmid v\) uses the other endpoint and the identical divisibility argument.

## When the quotient is prime

Suppose \(C=p\). We claim \(l=1,\ r=p^3\) and \(p\nmid e\). Otherwise, if both divisors are multiples of \(p\), then \(e\ge p\) while \(e^3<2r\le2p^2\), an impossibility even for \(p=2\). Since \(lr=p^3\) this proves the claim, using the equivalence just established.

The bounds give \(p-1<e<2p-1\). For the lower bound substitute \(p-1\) into \(e^3+3pe\), obtaining exactly \(p^3-1\). For the upper use \((2p-1)^3>2p^3\) for \(p\ge2\). Since \(E=\epsilon e\), \(Y=\epsilon(p^3-1)\), the congruence gives \((-e)^3\equiv1\pmod p\). The strict interval excludes \(-e\equiv1\pmod p\). The multiplicative group therefore contains an element of order 3, as claimed.

### A stronger restriction when \(x<y\)

**Lean-verified.** In this orientation \(p\equiv1\pmod{24}\). See `Boomerang.Four.prime_index_ordered`.

Here \(u=p^3,\ v=1\) and \(E^3\equiv1\bmod p\). As \(P^2=Up\), we have \(p\mid U\), so \(E\equiv-s^2\bmod p\). Thus \((s^3)^2\equiv-1\bmod p\). The prime \(p\) is odd by the preceding result. The element \(s^3\) has order four, giving \(p\equiv1\bmod4\).

In fact, whenever \(C\) is odd, the identities for \(C\) and \(EN^2\) imply \(a,b,h\) odd. If \(s\) were even, \(E\) would be even and \(Ud^2=xy(x-y)^2\) always is. Thus \(s\) is odd. If \(d\) were odd, then \(U,V\) would be even, and the return equation would force \(N\) even. This would again give \(C\) even. Hence \(d\) is even and \(V\) is odd, proving the assertion. It follows that \(E=h^2-a^2-b^2\equiv7\bmod8\).

If \(p\equiv5\bmod8\), then \(E^2\equiv1\bmod16\) and \(8\mid 2(1-p^3)\). The square identity gives
\[
 Z^2\equiv p(2p^2+p+1+1-p^3)\equiv12\bmod16,
\]
which is impossible. Thus \(p\equiv1\bmod8\), and combining with the result modulo 3 proves the claim.

## A squarefree extension

**Informal corollary.** If \(C\) is squarefree and \(u,v\) are coprime, some prime divisor of \(C\) is 1 modulo 3. Write \(l=A^3,\ r=B^3,\ AB=C\) with positive integers \(A<B\). At every prime \(p\mid C\) the divisibility test gives \(e^3\equiv B^3-A^3\equiv(B-A)^3\bmod p\). If all these primes were 2 or 0 modulo 3, the cube map would be injective in every residue field, so \(C\mid e-(B-A)\). But
\[
 B-A<e<\tfrac32B\le B-A+AB.
\]
The first inequality uses \((B-A)^3+3C(B-A)=B^3-A^3\), the second uses \(e^3<2B^3\), and the last uses \(A\ge1,\ B\ge2\).

The same argument for general squarefree \(C\) gives a size restriction on \(g=\gcd(u,v)\). Each prime of \(g\) has exponent one in \(g\), since the exponents in \(u,v\) sum to 3. Thus \(g\mid e\), and \(g^4\le e^3 l<2C^3\).

## Discovery and checks

[jetrel.py](jetrel.py) found a relation on degree-six forms by sampling in a quadratic algebra. [jet_square.py](jet_square.py) then checked it symbolically. The proof above gives a direct square root and no longer needs those experiments. The new conditions still allow composite quotients and do not settle the four-run conjecture.
