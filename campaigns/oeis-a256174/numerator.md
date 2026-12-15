# A quantitative bound from the primes congruent to one modulo three

Take a balanced four-run return at \(N>s^2\), in the notation of [the prime-factor argument](split-primes.md). Put \(a=s-y,\ b=s-x\), and suppose \(a,b,s\) are pairwise coprime. Define
\[
 k_0=\frac{N}{\gcd(N,ab)}.
\]
There is a divisor \(q>1\) of \(k_0\), all of whose prime factors are 1 modulo 3, such that
\[
                 18N^2<q^2s^5 .
\]
If \(9\nmid k_0\), the same divisor satisfies
\[
                 q\ge31,\qquad 162N^2<q^2s^5 .
\]
The quotient \(C\) may have repeated prime factors.

**Lean-verified.** See `Boomerang.Four.numerator_bound` in [Proof.lean](Proof.lean). Take the common divisor in its statement to be \(\gcd(N,ab)\).

In particular let \(W_3(N)\) be the largest divisor of \(N\) supported on primes congruent to 1 modulo 3, including their multiplicities. The bound gives \(N<W_3(N)s^{5/2}/\sqrt{18}\). If \(9\nmid N\) and \(W_3(N)<31\), a four-run return must violate the pairwise coprimality assumption. The proof leaves the other returns open.

## A tighter interval

Retain \(C,P,U,V,h,A,B,X,Y,M,S,F,D,H,K,\alpha,\beta\) from [the earlier proof](split-primes.md). In particular
\[
\begin{gathered}
 s=h+a+b,\quad U=(h+a)(h+b),\quad V=ab,\quad CN^2=UV^2,\\
 X=aA,\quad Y=bB,\quad AB=C,\quad M=XY,\quad S=X+Y,\quad F=C^2h,\\
 P^2=CU,\quad PV=CN,\quad S<P<3S/2 .
\end{gathered}
\]
We first show
\[
                       6S<5P,\qquad 15P<19S.                \tag{1}
\]

By the [thin inequality](signed-index.md), \(2|E|\le|a-b|\le ab\) for \(E=h^2-a^2-b^2\). Hence \(h<a+b\) and \(2h<s\). Also \(28N<s^3\) gives \(s>28\). Thus \(56h<N\), or \(56F<MP\). Set
\[
 T=S^3-3MS=X^3+Y^3,\qquad B_0=P^3-4MP-2T .
\]
The endpoint product gives
\[
 MPB_0=M^3+F(Y^3-X^3-F).                                    \tag{2}
\]
Since \(4M\le S^2\) and \(2P<3S\), we have \(8F<S^3\). In particular
\[
       -\tfrac9{448}S^3 < B_0-M^2/P < \tfrac1{56}S^3
\]
by dividing (2) by \(MP\).

For \(15P\ge19S\), the factorization
\[
 3375 B_0-109 S^3-3150 MS
 =(15P-19S)(225P^2+285PS+361S^2-900M)
\]
would give \(B_0-M^2/P\ge109 S^3/3375\), since \(M^2/P\le MS/4\). This exceeds \(S^3/56\).

For \(5P\le6S\), use
\[
 125 B_0+34 S^3-150 MS=(5P-6S)(25P^2+30PS+36S^2-100M).
\]
The second factor is positive. Also \(16M^2\ge8MS^2-S^4\) gives \(M^2/P\ge5(8MS-S^3)/96\). Consequently
\[
 B_0-M^2/P
 \le (-34/125+5/96)S^3+(150/125-40/96)MS
 \le -\tfrac{289}{12000} S^3<-\tfrac9{448} S^3.
\]
Both alternatives are impossible, proving (1).

## The extra divisibility from the middle offset

By the earlier reduction,
\[
 C=DH,\quad X=D\alpha,\quad Y=D\beta,\quad P=DK,\quad
 \gcd(\alpha,\beta)=1,\quad D\mid Hh,\quad H\mid \alpha\beta .
\]
Write \(t=Hh/D,\ W=\alpha\beta,\ R=\alpha+\beta\). We have \(K\mid\alpha^3+\beta^3\), so \(\gcd(K,W)=1\). As \(K ab=HN\), it follows that \(K=k_0\) in lowest terms. Divide the square identity for \(P\) by \(D^2\) and the two endpoint cubics by \(D^3\). We get
\[
 K^2-W=ts,\qquad
 \alpha^3+Ht=K(bt-W),\qquad
 \beta^3-Ht=K(at-W).
\]
The first equality implies \(\gcd(t,KW)=1\). The others give
\[
  t\mid\alpha^2+K\beta,\qquad t\mid\beta^2+K\alpha .
\]
Subtract their sum from \(2(K^2-W)\) to obtain
\[
                      t\mid(K-R)(R+2K).                     \tag{3}
\]

## Separating the prime factors

Put \(Q=R^2-3W\). We have \(K\mid RQ\). By the [cube-map argument](split-primes.md), all primes dividing \(Q\) are 1 modulo 3 except possibly a single factor of 3. Let \(Q_0=Q/\gcd(Q,3)\) and set
\[
               q=\gcd(K,Q_0),\qquad z=K/q .
\]
Then \(z\mid3R\). If \(9\nmid K\), even \(z\mid R\), since \(3\mid K\) implies \(3\mid R\) by reduction of the cubes. Use \(m=3\) in general and \(m=1\) in the latter case. Write \(mR=zj\). By (1),
\[
            15mq<19j,\qquad 6j<5mq .
\]
For \(m=3\) this forces \(2q<j<3q\), hence \(q>1\). For \(m=1\), the only possible \(q<31\) with the prime restriction and \(q>1\) are 7, 13 and 19. None admits an integer \(j\) in this interval.

Multiply (3) by \(m^2\) and cancel \(z^2\), since \(z\mid K\). This gives
\[
 t\mid (mq-j)(j+2mq),\qquad 27t<16(mq)^2 .
\]
Indeed the product is positive and is less than \((212/361)(mq)^2\), by subtracting it from this quantity and factoring with \(19j-15mq>0\). As \(H\ge1\), \(h\le Ct\). Thus \(3h<16q^2 C\) in general, and \(27h<16q^2 C\) for \(9\nmid K\).

## Geometric comparison

We have \(h^2\ge 2V\), since \((a-b)^2\ge |a-b|\ge -E\). Combine it with \(4V\le(a+b)^2\) and
\[
 4s^3-27h(a+b)^2=(2h-a-b)^2(h+4a+4b)\ge0 .
\]
It follows that \(54V^2\le hs^3\). Also \(16U\le9s^2\) by \(2|2U-s^2|\le s\) and \(s>28\). Consequently
\[
                   96N^2C=96UV^2\le h s^5 .
\]
Substitution proves both bounds.
