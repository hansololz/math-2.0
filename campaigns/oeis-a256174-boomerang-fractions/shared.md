# Shared factors in the endpoint divisors

Take a balanced four-run return at \(N>s^2\). In the notation of [the endpoint proof](outer-index.md) put
\[
 a=s-y,\quad b=s-x,\quad h=x+y-s,\quad U=xy,\quad V=ab,\quad
 d=a-b,\quad E=2U-s^2,\quad P=EN-Ud,\quad G=\gcd(a,b),\quad S=\gcd(U,s^2).
\]
**Lean-verified.** For the quotient \(C=UV^2/N^2\) and ordered divisors \(u,v\) with \(uv=C^3\), we have
\[
              GS\mid P,\qquad G^2S\mid C,\qquad GS\mid u,v .       \tag{1}
\]
The [signed polynomial bound](signed-index.md) strengthens to
\[
                         9N^{11} S^4 < s^{31}.                    \tag{2}
\]
Both statements allow arbitrary positive common divisors in place of the two gcds. See `Boomerang.Four.shared_factors` and `Boomerang.Four.signed_shared_bound` in [Proof.lean](Proof.lean). Since \(s-a=y,\ s-b=x\), the product \(\gcd(s,a)\gcd(s,b)\) divides \(S\). Together with the [prime support argument](split-primes.md#finding-the-coprime-factors), this proves that \(u,v\) are coprime **if and only if** \(a,b,s\) are pairwise coprime.

## Proof of (1) and (2)

Write \(U=S w,\ E=S e,\ a=G i,\ b=G j\). Cancel \(S\) in the return equation. Then
\[
        (eN)^2=G w(i-j)eN+G^2 w e i j.
\]
Thus \(eN/G\) is a rational root of a monic integer polynomial, hence integral. This gives \(GS\mid P\), and \(C=EV-dP\) gives \(G^2S\mid C\).

Let \(A=(h-a)N-ah,\ D=(h-b)N+bh\). By \(CN=Pab\) and the formula for \(C\),
\[
  CA=a^2((h-b)P-hEb),\qquad CD=b^2((h-a)P+hEa).
\]
Substitute into the [endpoint divisibility step](outer-index.md#a-quotient-and-a-pair-of-divisors), using \(CAD=(ab)^4\), to get
\[
\begin{aligned}
 u&=((h-b)P-hEb)(E+d(N+s))-d y b^4,\\
 v&=((h-a)P+hEa)(E+d(N-s))-d x a^4.
\end{aligned}
\]
The first products are divisible by \(GS\). So are the second terms, since \(G\mid d\) and
\[
             y b^2=y s^2+(x-2s)U,\qquad x a^2=x s^2+(y-2s)U .
\]
This proves (1). Every monomial of the nonzero integer polynomial \(H(C,E,v-u)\) in the [signed argument](signed-index.md#keeping-the-order-of-the-two-divisors) has ordinary total degree at least four. Thus \(S^4\) divides its value. Using \(S^4\) as the lower bound on its absolute value gives (2).

## An upper bound on shared prime powers

**Informal proof.** For the actual gcds put \(F=\gcd(G,s)\). We claim
\[
                GS\mid\gcd(u,v)\mid G^3 S^2 F^2 .               \tag{3}
\]

Divide \(a,b,h,N\) by their common divisor. This preserves the equation and the strict size hypothesis. Restoring a factor \(c\) scales \(C\) by \(c^4\), both divisors by \(c^6\), and \(G^3 S^2 F^2\) by \(c^9\). Assume primitiveness for the upper bound.

Take \(p\mid u,v\). Write \(\nu=\nu_p\), with \(\nu(0)=+\infty\), and
\[
 i=\nu(a)\le j=\nu(b),\quad k=\nu(s),\quad n=\nu(N),\quad
 m=\nu(U),\quad c=\nu(C)=m+2i+2j-2n .
\]
One may interchange the lengths together with \(N\mapsto -N\) and \((u,v)\mapsto(-v,-u)\). Only identities and valuations are used after this interchange. We have
\[
 \nu(u)=2c+\nu(A)-4i,\qquad \nu(v)=2c+\nu(D)-4j,
 \qquad \nu(u)+\nu(v)=3c.                                     \tag{4}
\]
Here \(j>0\), since \(p\mid C\mid V^4\). If \(k=i=0\), the [prime support calculation](split-primes.md#finding-the-coprime-factors) at this one prime rules out \(p\mid u,v\). That calculation uses only that \(s\) is a unit and exactly one outer length is a unit modulo \(p\).

### Both outer lengths divisible, subtotal a unit

Here \(i>0,\ k=0\), and \(U,E,h\) are units. The return equation forces \(n\ge i\), since otherwise \(dN,V\) both have valuations greater than \(2n\). If \(n\ge j\), then \(c\le2i\), and the minimum in (4) is at most \(3i\). If \(i<n<j\), then \(\nu(dN+V)=i+n<2n\), impossible. Finally for \(n=i<j\), we have \(c=2j,\ \nu(D)=i\), so \(\nu(v)=i\).

### Both outer lengths and the subtotal divisible

Here \(i,k>0\), so \(n=0\) by primitiveness. The return equation gives \(\nu(E)>m\) because \(\nu(dN+V)\ge i\). Thus \(m\le2k,\ \nu(S)=m\). If \(k<i\), then \(U=(s-a)(s-b)\equiv s^2\bmod p^{2k+1}\), giving \(\nu(E)=m=2k\), impossible. Hence \(k\ge i\) and \(\nu(F)=i\).

If \(j=i\), then \(m\ge2i\), so (4) gives a minimum at most \(3(m+4i)/2\le2m+5i\). If \(j>i\), then \(\nu(s-a)=i\). This is immediate for \(k>i\), and for \(k=i\) it follows from \(m\le2k\) and \(\nu(s-b)=i\). Thus \(\nu(h-b)=\nu(s-a-2b)=i\), so \(\nu(D)=i\). Equation (4) gives \(\nu(v)=2m+5i\).

### One outer length a unit and the subtotal divisible

Here \(i=0,\ k,j>0\). Both \(a,h\) are units, and \(m=\nu(s-b)\). We need the minimum in (4) to be at most \(2\min(m,2k)\).

If \(n=0\), then \(dN+V\) is a unit, so \(\nu(E)=m\). This forces \(m\le2k\), since otherwise \(\nu(E)=2k\). Also \(D\) is a unit. Thus \(\nu(v)=2m\).

If \(n>0\), then \(A\) is a unit, and \(\nu(u)=2c,\ \nu(v)=c\) by (4). When \(n<j\), the return equation gives \(\nu(E)=m-n<m\), forcing \(m=2k+n>2k\) and \(j=k\). Consequently \(c=4k-n\le4k\). When \(n\ge j\), we have \(c\le m\), which suffices if \(m\le2k\). Otherwise \(j=k\) and \(\nu(D)\ge j\). Using \(\nu(v)=c\) in (4) gives \(c\le3j<4k\). These cases exhaust the possibilities.
