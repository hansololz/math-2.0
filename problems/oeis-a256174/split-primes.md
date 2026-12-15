# Primes congruent to one modulo three

Use the reversed list \([a,x,y,b]\) of a positive balanced four-run return with \(s^2<N\). The [endpoint argument](outer-index.md) defines
\[
 a=s-y,\quad b=s-x,\quad h=x+y-s,\quad U=xy,\quad V=ab,\quad
 E=2U-s^2,\quad P=EN-U(a-b),\quad C=UV^2/N^2.
\]
Write \(u,v\) for the positive divisors with \(uv=C^3\) and
\[
 C^2((h-a)N-ah)=a^4u,\qquad C^2((h-b)N+bh)=b^4v.
\]

**Lean-verified.** If \(C\) is squarefree and either \(\gcd(s,N)=1\) or \(\gcd(u,v)=1\), then \(C\mid ab\) and there are primes \(p,q\equiv1\pmod3\) with
\[
 p\mid C,\qquad abq\mid N,\qquad pq\mid N.
\]
The primes may coincide. These are `Boomerang.Four.squarefree_primes` and `Boomerang.Four.split_primes` in [Proof.lean](Proof.lean).

**Lean-verified.** If \(a,b,s\) are pairwise coprime, a prime \(q\equiv1\pmod3\) divides \(N/\gcd(N,ab)\), even for quotients \(C\) with repeated prime factors. The formal statement in `Boomerang.Four.numerator_prime` gives \(gq\mid N\) for every common divisor \(g\) of \(N\) and \(ab\). Neither conclusion excludes the remaining four-run cases in general.

See the [numerator bound](numerator.md) for a quantitative version with the same coprimality assumptions.

## Finding the coprime factors

We have \(P V=CN,\ (a-b)P=EV-C,\ P^2=UC\). In particular \(P>0\). The [square identity](index-prime.md) gives
\[
 (C(a-b)s+PE(h-a-b))^2=C(2C^2+CE^2+E^4-E(v-u)).
\]

Suppose first that \(C\) is squarefree. Then \(C\mid P\) and \(k=P/C\) is an integer, so \(U=Ck^2,\ N=abk\). Also \(a,b\) are coprime, since any common prime has its square dividing \(C=E(ab-(a-b)N)+U(a-b)^2\). A common prime of \(u,v\) divides \(C\), hence \(ab\) by \(C\mid(ab)^4\). Squarefreeness forces the parenthesis on the right of the square identity to be divisible by \(C\). Reducing it at this prime gives \(E\equiv0\), so \(s^2=2U-E\equiv0\). Thus \(\gcd(s,N)=1\) suffices for coprimality of \(u,v\).

Now allow arbitrary \(C\), assuming \(a,b,s\) pairwise coprime. If a prime divides \(u,v\), it divides \(C,P,ab\). Work modulo that prime. Put \(w=a+b\). Both \(w\) and \(a-b\) are nonzero, as exactly one of \(a,b\) vanishes. If \(E=0\), then \(P=EN-U(a-b)\) forces \(U=0\), contradicting \(s\ne0\). Expand the square identity, use \(P^2=UC\), and cancel \(C\) **before** reduction. It gives
\[
 0=E^2(E^2-U(h-w)^2)=E^2 w(h+w)(h-w)^2 .
\]
Here \(E=(h+w)(h-w)\) and \(U=h(h+w)\) in the residue field. This is impossible, so again \(\gcd(u,v)=1\).

In either case, write \(u=A^3,\ v=B^3,\ AB=C\) with coprime positive \(A,B\). In the squarefree case the [strict cube interval](index-prime.md#a-squarefree-extension) now gives \(p\mid C,\ p\equiv1\pmod3\). It remains to find \(q\).

## A strict interval

Let \(X=aA,\ Y=bB,\ S=X+Y,\ M=XY=abC,\ F=C^2h\). Then \(0<F<MP=C^2N\). Multiplying out the endpoint equations using \(PV=CN\) gives
\[
 X^3+F=CPb(h-a),\qquad Y^3-F=CPa(h-b).
\]
Consequently, with \(T=X^3+Y^3\),
\[
 T=PC((a+b)h-2ab),\quad P^3-3MP-T=CPh^2,\quad
 MP^4=(2MP+X^3+F)(2MP+Y^3-F).
\]
For the last two identities use \(P^2=C(h+a)(h+b)\). The middle left side factors as \((P-S)(P^2+PS+X^2-XY+Y^2)\), so \(P>S\).

If \(2P\ge3S\), then
\[
 8(P^3-4MP-2T)-11S^3=(2P-3S)(4P^2+6PS+9S^2-16M)\ge0.
\]
But the product identity gives
\[
 MP(P^3-4MP-2T)=M^3+F(Y^3-X^3-F)
 < MS^4/16+MP S^3<\tfrac{17}{16}MP S^3 ,
\]
since \(4M\le S^2\). This contradicts \(11/8>17/16\). We obtain \(S<P<3S/2\).

## Passing to relatively prime bases

Let \(D=\gcd(X,Y)\). Then \(D\mid C\) since \(D\mid aC,bC\) and \(\gcd(a,b)=1\). Also \(D\mid ab\) since \(D\mid Aab,Bab\) and \(\gcd(A,B)=1\). Hence \(\gcd(D,a-b)=1\), and \((a-b)P=Eab-C\) gives \(D\mid P\).

Put \(\alpha=X/D,\ \beta=Y/D,\ K=P/D,\ H=C/D\). Then
\[
 K ab=HN,\qquad \alpha\beta=H(ab/D).
\]
In particular \(D\mid HN\). Dividing the endpoint equations by \(A^2,B^2\) respectively gives \(A\mid(h-a)N-ah,\ B\mid(h-b)N+bh\). Multiplying the second expression by \(AH\) gives \(D\mid AbHh\), while \(D\mid bB\) gives \(D\mid BbHh\). Thus \(D\mid bHh\). The first expression likewise gives \(D\mid aHh\), so \(D\mid Hh\). Dividing the identity for \(T\) by \(D^3\) now yields
\[
 K\mid\alpha^3+\beta^3,\qquad
 \alpha+\beta<K<\tfrac32(\alpha+\beta).
\]

Write \(R=\alpha+\beta\), \(Q=R^2-3\alpha\beta\). Since \(\gcd(\alpha,\beta)=1\), we have \(\gcd(K,\alpha\beta)=1\). If no prime dividing \(K\) is 1 modulo 3, every prime dividing both \(K,Q\) divides \(R\), by injectivity of the cube map at that prime. Thus it must be 3. When \(3\mid R\), coprimality gives \(9\nmid Q\). Therefore \(\gcd(K,Q)\mid3\) and \(K\mid RQ\) implies \(K\mid3R\), impossible since \(2K<3R<3K\).

Choose the resulting \(q\equiv1\pmod3\) dividing \(K\). It is coprime to \(H\), so \(Kab=HN\) gives \(q\mid N/\gcd(N,ab)\). If \(C\) is squarefree, then \(ab\mid N\), giving \(abq\mid N\). Also \(C\mid ab\) by squarefreeness, so \(pq\mid N\).
