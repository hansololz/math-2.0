# A circular bound for the sixth count

This is a candidate refinement of the [path identities](path.md) for balanced words. Put \(M=2s\), \(A=\int_0^M z=-d_2\), \(y=z-A/M\), \(Q=\int y^2\), \(F(t)=\int_0^t y\), and \(V=\int (F-\overline F)^2\). Define
\[
 T=12V+\int y^4,\qquad D_6=\frac{M^6}{23040}-\frac{M^3 Q}{96}+\frac{Q^2}{16}+\frac{M T}{48}.
\]

## Lower bound

For \(0\le j\le |d_3|\), take \(\mu=j/M\) and \(0\le h\le\min(M/2,\sqrt{2\mu})\). Then
\[
 T\ \ge\ Q^2/M+24\left(h\mu^2-\mu h^3/3+h^5/20\right).
\]
Indeed \(\int F=d_3\) by the first-moment formula. At the two endpoints \(F=0\). For \(0\le t\le h\), the average of \(F(t)\) and \(F(M-t)\) has magnitude at most \(t^2/2\). Their linear terms involving \(A/M\) cancel, and \(z\) vanishes at both endpoints with speed one. Subtracting the mean and using convexity of the square gives \(V\ge 2\int_0^h(\mu-t^2/2)^2\,dt\). The other term follows by Cauchy–Schwarz.

## Upper bound

Let \(R\ge M^2/(4\pi^2)\), \(H\ge(3Q/2)^{1/3}\), \(H_1\ge\sqrt{2Q/M}\). Then \(T\le (12R+H^2)Q\). A sharper alternative when \(C=9R-6Q/M-2HH_1-H^2>0\) is
\[
 T\ \le\ 12RQ+\frac{3Q^2}{2M}+\frac{Q^3}{M^2 C}.
\]

Extend \(y\) periodically. At a maximum of its absolute value \(b\), the Lipschitz bound gives \(|y|\ge b-r\) at circular distance \(r\le b\). Since its mean is zero, \(b\le M/2\). Integration gives \(2b^3/3\le Q\), hence \(b\le H\).

Write \(y=f+w\), where \(f\) is the orthogonal projection onto the first sine and cosine, \(P=\int f^2\), \(D=\int w^2=Q-P\). Since \(F\) is periodic with derivative \(y\), Parseval gives
\[
 V\le R(P+D/4)=R(Q-3D/4).
\]
This proves the first bound using \(\int y^4\le H^2Q\). The first harmonic has amplitude \(a=\sqrt{2P/M}\le H_1\), and \(\int f^4=3P^2/(2M)\). In \(4f^3\) the first harmonic is orthogonal to \(w\) and the remaining third harmonic has amplitude \(a^3\). Therefore \(4\int f^3 w\le a^3\sqrt{MD/2}=2P^{3/2}\sqrt{D}/M\). In the exact identity
\[
 y^4=f^4+4 f^3 w+w^2(3f^2+2fy+y^2)
\]
the last factor is at most \(6Q/M+2HH_1+H^2\). Substitution and \(P\le Q\) leave the two terms \(2Q^{3/2}\sqrt D/M-CD\), bounded above by \(Q^3/(M^2 C)\) by completing the square.

## Computation

[The checker](moment6.py) uses \(R=(50000M/314159)^2\), rounded-up integral root bounds for \(H,H_1\) and the largest integer \(h\) satisfying the lower bound conditions. The rational bound \(3.14159<\pi\) suffices. Compare with \(gU\le D_6\le U\) in [the counting tests](finite.md#counting-tests), using the integer lower bound on \(|d_3|\) from [the interval estimate](arc.md). To reproduce, run from the project root in a fresh PowerShell.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_MOMENT6='8'
$env:BF_SEC='90'
.\lab.cmd Run oeis-a256174
~~~

The comparison with direct alternating counts passes for all 17,576 nonempty balanced words through \(s=8\). Across the candidate cache for 201 through 300, 10,136 of 14,116 tuples survive. The filter eliminates all tuples on 1,426 of 8,997 multiplier rows. The independent CPU lattice comparisons now cover this entire cache, including [the 5,206 inputs at 285](case285.md). These exclusions overlap the other filters. The individual \(|d_2|\) sets below are only necessary conditions.

| \(B\) | \(s\) | Before | After |
| ---: | ---: | --- | --- |
| 220 | 196 | 14, 16, 18 | 14, 16 |
| 272 | 237 | 13, 15, 17, 19 | 15, 17 |
| 272 | 243 | 1, 3, 5, 7, 9, 11, 13 | 5, 7, 9, 11, 13 |
| 299 | 249 | 11, 13, 15, 17 | 13, 15 |
| 299 | 251 | 9, 11, 13, 15 | 11, 13, 15 |
| 299 | 256 | 16, 18 | 18 |
| 299 | 258 | 20, 22 | 20, 22 |

The exclusion at \(220,196,18\) is also known from the [fifth-count bound](endpoint5.md).

For an independent arithmetic comparison use `BF_AUDIT_MOMENT6=1` in place of `BF_MOMENT6`. [audit_moment6.py](audit_moment6.py) reconstructs \(Q=s^3/6-2D_4/s\) and the scaled trace bounds directly from the cache, verifies the rational estimate for \(\pi\) with Machin's formula, and compares the retained values on every row.
