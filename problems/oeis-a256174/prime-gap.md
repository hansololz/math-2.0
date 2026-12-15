# Endpoint gaps at a prime quotient

**Informal proof with a small finite check.** In the [four-run setup](index-prime.md), assume \(C=p\) is prime. Then
\[
    s^3>648p^7 .
\]
When \(p>100000\), it also follows that
\[
    s^{18}<192N^7 .
\]
Together with the [signed bound](signed-index.md), the second inequality confines the subtotal to
\[
   (9N^{11})^{1/31}<s<(192N^7)^{1/18}.
\]
These estimates are used in [the exclusion of prime quotients](prime-exclusion.md), which handles the smaller primes separately. They leave composite quotients open.

## Reducing the endpoints

Let \(M>m\) be the endpoints in decreasing order, \(e=|E|\) and \(\epsilon=\operatorname{sign}(x-y)\), so \(E=\epsilon e\). By [the prime restriction](index-prime.md), \(p\equiv1\bmod3\) and \(p\ge7\). That argument also gives \(p<e<2p\), \(p\nmid e\), smaller divisor 1, larger divisor \(p^3\), and \(M,m,h\) odd. In either orientation the endpoint formulas become
\[
 p^2((h-M)N-\epsilon Mh)=M^4,\qquad
 (h-m)N+\epsilon mh=p m^4.
\]
We have \(P^2=pU,\ PV=pN\), so \(P=pk,\ U=p k^2,\ N=Mmk\) for some positive integer \(k\). The return equation gives \(N\) even since \(E\) is odd and \(U\) even, so \(k\) is even.

Write \(M=pc\) by the first endpoint equation. As \(p\mid N\), the second gives \(p\mid mh\). If \(p\mid m\) then \(p\mid U=(M+h)(m+h)\) gives \(p\mid h\), contradicting \(p\nmid E\). Hence \(p\nmid m\) and \(p\mid h\). Put
\[
 h=pH,\quad H=c+g,\quad T=2c+g,\quad S=mk,\quad W=m^3 .
\]
Here \(g\) is a positive even integer, using strict endpoint growth. Also \(h^2=M^2+m^2+\epsilon e < 2M^2+M/2 < 9M^2/4\) by the thin bound \(2e\le M-m\). Thus \(g<c/2\) and \(c\ge5\).

After division the two endpoint equations, the formula for \(U\), and the identity for \(E\) give
\[
 g(S-\epsilon)=c(c^2+\epsilon),\qquad
 m^3=c(pH-m)k+\epsilon H,\qquad
 k^2=T(m+pH),\qquad
 m^2=p^2gT-\epsilon e .
\]
In particular \(g S=c^3+\epsilon H\). Substituting \(pH=k^2/T-m\) in the equation for \(m^3\), then multiplying by \(W\), gives
\[
 W(W+2cS-\epsilon H)=c S^3/T. \tag{1}
\]

## A first size estimate

Since \(2cS>H\), (1) yields \(m^6<S^3/2\) and hence \(m^2<4S/5\). Also \(p^2g^2>2p>e\). Therefore
\[
   2p^2 gc < m^2 < \tfrac45 S,\qquad
   \left|S-\frac{c^3}{g}\right|=\frac{H}{g}<\frac{3}{2c^2}\frac{c^3}{g}.
\]
For \(c\ge5\) these give \(c^2>2p^2g^2\), so \(c\ge20\). Substituting this improvement gives
\[
    \tfrac{199}{200}\frac{c^3}g<S<\tfrac{201}{200}\frac{c^3}g,\qquad
    c>\tfrac{11}{7}p g ,
\]
since \(2\cdot250/201>121/49\).

## A divisibility condition

We have \(\gcd(c,m)=1\). Indeed a common prime factor \(q\) would divide both endpoints and \(N\), forcing \(q^2\mid p\) in \(p=E(V-dN)+Ud^2\). The equation for \(m^3\) now gives \(\gcd(c,g)=1\). Otherwise any prime dividing \(c,g\) would also divide \(H,m\).

Consequently \(g\mid c^2+\epsilon\). Modulo \(T\), use \(g\equiv-2c,\ H\equiv-c\) in \(gS=c^3+\epsilon H\), and cancel \(c\). This gives \(2S\equiv\epsilon-c^2\bmod T\). Since \(T\mid k^2\), it follows that \(T\mid(c^2-\epsilon)^2\). Put \(G=g/2\). Reducing once more modulo \(T/2=c+G\), we obtain
\[
    c+G\ \mid\ (G^2-\epsilon)^2. \tag{2}
\]

When \(\epsilon=-1\), the identity \(g(S+1)=c(c^2-1)\) shows \(8\mid g\) since \(S\) is even and \(c\) is odd. Thus \(G\ge4\). When \(\epsilon=1\) we must exclude \(G=1\) separately, since (2) would have zero on its right.

## The exceptional case \(g=2,\ \epsilon=1\)

Put \(t=c+1\), \(f=t^2-3t+4\). Thus \(t\) is even, \(T=2t,\ H=t+1,\ S=tf/2\). Equation (1) and \(m^2 k^2=m^2 T(m+pH)\) give
\[
  16W(W+A)=c t^2 f^3,\qquad
  8(pH m^2+W)=t f^2,\qquad A=c t f-H .
\]
We have \(\gcd(W,t)=1\), since every prime dividing \(t\) divides \(k\) and hence \(m^3\equiv H\equiv1\) modulo that prime.

The following three short expansions are taken modulo \(t^3\). Define
\[
  w=1+5t-11t^2,\quad v=-1-3t+8t^2,\quad r=-1+4t-19t^2 .
\]
Substitution gives
\[
 16w(w+A)\equiv c t^2 f^3,\qquad
 8(v+w)\equiv t f^2,\qquad
 v^3\equiv rH^3w^2 \pmod{t^3}.
\]
Subtract the first from the equation for \(W\). Since \(W+w+A\equiv W\bmod t\), this factor is invertible modulo \(t^3\). Thus \(16(W-w)\equiv0\). Subtract the second expansion and multiply by two to get \(16(pH m^2-v)\equiv0\). Taking the difference of cubes retains the factor 16. The last expansion consequently gives \(16(p^3-r)H^3W^2\equiv0\). Cancel \(H^3W^2\) to obtain
\[
       t^3\mid16(p^3+1-4t+19t^2).
\]
But \(3p<c<t\) by the first size estimate. For \(t\ge750\) this positive multiple is strictly less than \(t^3\), since \(16/27+304/750<1\).

For the small cases one can already use \(p>100000\) from [the quotient computation](index-gap.md). Here is a separate short check so that the first inequality of this note can stand independently. For every even \(2\le t\le1000\), no integer \(2\le p<t/3\) satisfies the displayed divisibility, even without a primality test. Alternatively the discriminant \(A^2+2c t^2(f/2)^3\) of the quadratic for \(W\) is a square only at the control \(t=2,\ W=1\), excluded by \(c\ge5\). Both loops use exact integers in [prime_gap.py](prime_gap.py). The same script checks the three polynomial expansions by division over the integers.

## Consequences

Now (2) implies \(c<(17/16)^2G^4\) in both orientations. Thus \(g^3>(11/7)(4096/289)p\). Since \(s>2pc>(22/7)p^2 g\), this yields
\[
  s^3>(22/7)^3(11/7)(4096/289)p^7>648p^7 .
\]
Finally take \(p>100000\). Then \(g/c<1/p,\ m^2<3p^2gc\), so \(s=2pc+pg+m < (101/50)pc\). On the other hand
\[
  N=pc S > (199/200)(11/7)p^2c^3.
\]
Consequently \(s^3<(16/3)pN\). Raise this inequality to the seventh power and substitute \(p^7<s^3/648\) to obtain \(s^{18}<192 N^7\).

## Reproduction

From a fresh PowerShell session in the project root, run

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=12
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_PRIME_GAP='1'
$env:BF_SPECIAL='1000'
$env:BF_SEC='120'
.\lab.cmd Run oeis-a256174
~~~

The prime congruences used here are Lean-verified. The endpoint gap argument and its finite checks are separate from that formal verification.
