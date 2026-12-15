# A sharper bound in terms of the gap

**Informal proof.** Let \(s<B\) be the common subtotal of a balanced four-run return at \(N=B(B+1)\), and put \(t=B-s,\ n=2t+1\). Then
\[
                    B<2^{261} n^{88}.                       \tag{1}
\]
In particular the gap satisfies \(t>\tfrac12((B/2^{261})^{1/88}-1)\). This improves the exponent in the [first gap argument](top-gap.md). The [fixed-gap computations](fixed-strip.md) used the larger cutoff in that argument.

## Move the origin before estimating the coefficients

Use \(c=t(t+1),\ E=2xy-s^2,\ L=x-y-2E\) as before. Keep the integral equation (2) of the first argument. Now set \(T=1/B,\ z=E/B\). Then \(s/B=1-tT,\ N/B^2=1+T,\ (ns+c)/B=n-t^2T\). Put
\[
\begin{aligned}
 A&=1-tT,\qquad P=1+T,\qquad W=A^2+Tz,\\
 J&=2W+(2z+LT)^2,\\
 M&=W(2A^2+W+2LP)-4Pz(n-t^2T-z),\\
 F&=M^2-4A^2W^2J .
\end{aligned}
\]
Then \(F(T,z)=0\). In terms of the original quartic \(f\),
\[
             F(T,z)=A^8 f(T/A,z/A).
\]
Indeed this is the squared integral equation divided by \(B^8\) instead of \(s^8\). Homogenize the irreducible \(f\) to degree 8 with third variable \(U\). This is irreducible since any factor becoming constant at \(U=1\) would be a power of \(U\), which does not divide the homogenization. The substitution \(U\mapsto U-tT\) is invertible, so setting \(U=1\) again gives an irreducible polynomial of degree 8. The new homogeneous polynomial cannot have a factor \(U\) either. Also \(F(0,z)=f(0,z)\), and \(F\) has degree 4 in \(z\).

Let \(r=\sqrt n\). We now use \(\widetilde F=F(T/r,nz)\), with the tilde applied likewise to each polynomial. With the sum of absolute coefficients as norm,
\[
 \|\widetilde A\|\le r,\quad
 \|\widetilde P\|\le2,\quad
 \|\widetilde W\|\le2n,\quad
 \|\widetilde J\|<7n^2 .
\]
Indeed \(1+t/r\le r\) follows from \((r-1)^2\ge0\), and \(4n+(2n+|L|/r)^2<7n^2\) since \(|L|<n/2,\ n\ge3\). Consequently
\[
 \|\widetilde M\|\le 2n(2n+2n+2n)+8n(2n+n^{3/2}/4)
                      <19n^{5/2}.
\]
Thus
\[
                \|\widetilde F\|<(19^2+112)n^5<480n^5 .       \tag{2}
\]
The shift keeps \(P\) bounded at this scale, allowing \(r\) in place of \(n\) in the first variable.

## The auxiliary polynomial

Set \(D=2^{28}\). Choose input coefficients of a polynomial \(R\) on the 38 positions
\[
 0\le i\le10,\quad 0\le j\le3,\quad i+j\ge3,
 \qquad 0\le [T^i z^j]R\le D n^{(2i-4j+27)/4}.
\]
Allow every integer in each interval. Consider the coefficients of \(FR\) in the 28 positions
\[
             0\le i\le10,\quad 0\le j\le7,\quad i+j>10.
\]
By (2) each of these has absolute value at most \(480D n^{(2i-4j+47)/4}\). Indeed each input after scaling has absolute value at most \(Dn^{27/4}\), and convolution with one output position uses each entry of \(\widetilde F\) at most once.

The respective sums of the exponent numerators are 1210 and 1204, with every exponent positive. Thus there are more than \(D^{38}n^{1210/4}\) inputs and at most \((2^{10}D)^{28}n^{1204/4}\) outputs, using \(2\cdot480+1<2^{10}\). As \(D^{10}=2^{280}\), two distinct inputs have the same output. Use their difference for \(R\). The absolute bounds on the input coefficients remain valid.

Write \(FR=Q+T^{11}H\), keeping degrees at most 10 in \(T\) in \(Q\). Its total degree is at most 10. It is nonzero by the first nonvanishing coefficient of \(R\) in \(T\). Every term of \(Q\) has total degree at least 3, so it cannot be divisible by \(F\), which has degree 8 and nonzero constant term. We have
\[
              \|\widetilde{FR}\|<480\cdot38 D n^{47/4}
                                 <2^{43} n^{47/4}.
\]
If \(B>2^{43}n^{69/4}\), evaluate the scaled tail at \(r/B,z/n\). Since \(|4E|<s\), this gives
\[
 B^{10}|T^{11}H(T,z)|\le B^{10}(r/B)^{11}2^{43}n^{47/4}<1 .
\]
At the return \(B^{10}Q(T,z)\) is an integer and \(F(T,z)=0\), hence \(Q(T,z)=0\).

## The resultant

Write \(d=\deg_z Q\le7\). The nonzero integral resultant \(Z=\operatorname{Res}_z(F,Q)\) vanishes at \(1/B\). The same Sylvester determinant calculation as in the first argument gives
\[
 \deg Z\le8d+40-4d\le68,\qquad
 \|Z(T/r)\|\le
 \frac{11!(2^9 n^5)^d(2^{43}n^{47/4})^4}{n^{4d}}
 <2^{261}n^{54}.
\]
Here \(11!<2^{26}\) and \(5d-4d+47\le54\). Restoring \(T\) costs a factor at most \(r^{68}=n^{34}\). Therefore the absolute leading coefficient of \(Z\) is below \(2^{261}n^{88}\). The rational root test gives (1), which also holds in the smaller-\(B\) case.

## Checking the algebra

The [bookkeeping check](gap_checks.py) expands both quartics against the original integer equation with symbolic \(t,L\). It checks the dimensions, weight sums, and resultant bounds for every permitted auxiliary degree, with a positive control at \(N=12,\ s=28\) outside the size hypothesis. Run `BF_GAP_CHECKS=1` with `.\lab.cmd Run oeis-a256174` from the project root. It covers the arithmetic in the two arguments. The reasoning about irreducibility, pigeonholing and integer roots remains informal.
