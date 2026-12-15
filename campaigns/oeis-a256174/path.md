# Higher alternating counts along the path

These derivations use the notation of [the finite calculation](finite.md) and [the arc bounds](arc.md). They are outside Lean. The sixth-order count gives a direct exclusion for one of the difficult multiplier candidates at \(B=220\).

## A lower bound from the number of runs

A balanced word has \(s\) letters X and \(s\) letters Y. Write \(D_i\) for the number of alternating subsequences of length \(i\), counting positions. Rotate the word on a circle and merge the endpoints if they have equal color. There are \(2l\) circular runs, where \(l=\lfloor k/2\rfloor\) for \(k\) linear runs. Every even alternating subsequence alternates cyclically, so the count is invariant under rotation.

The count \(D_6\) is a sum of products of six different cyclic run sizes. Expand each size as one plus its excess. At unit sizes the count is
\[
 Z_l=\binom{l+3}{6}+\binom{l+2}{6}.
\]
Indeed in an alternating list of \(2l\) letters, each of the five internal gaps must skip an even number of letters. Starting with X allows \(l-3\) spare pairs distributed among the seven gaps, including both ends. Starting with Y allows \(l-4\). Use zero for a binomial coefficient with upper index below its lower one.

The coefficient of each individual excess is \(6Z_l/(2l)\) by rotational symmetry. Since the excesses sum to \(2(s-l)\), nonnegative higher terms give
\[
 D_6\ \ge\ Z_l+6(s-l)Z_l/l.
\]
For an X-run and a Y-run separated by \(2j\) intervening runs, their mixed coefficient is
\[
 c_{l,j}=\sum_{i=0}^2\binom{j+i}{2i}\binom{l-1-j+2-i}{4-2i}.
\]
Each intervening arc must supply an even number of alternating positions starting with its own first color, counted by the same gap argument. Therefore one may add \((s-l)^2\min_{0\le j<l}c_{l,j}\) to the lower bound. For fixed \(l,s\) this is exact for the circular problem. Place all extra X's on one run and all extra Y's on a run at the minimizing separation. All other terms vanish.

Another lower bound follows by marking four alternating positions and inserting two more consecutive selections between them. The four cyclic gaps have \(2g_i\) whole intervening runs, where \(\sum g_i=l-2\). Each allows at least \(g_i(g_i+1)/2\) choices of the pair. A resulting selection of six is counted at most six times by removing an adjacent pair. Thus Cauchy gives \(48D_6\ge(l^2-4)D_4\).

### The case \(B=220,\ s=166\)

The multiplier candidate from [the exact cache](box-201-300.jsonl) has exponents \((-180,41,-75,61,29)\) at \((2,5,11,13,17)\). There are at least 91 and at most 110 runs. The moment test leaves only \(D_3=1,315,168,\ |d_2|=14,\ D_4=28,484,653\). The exact trace subtraction bounds \(D_6\) above by
\[
 N^2\big[N^4(L+1/L-2)-s^2 N^2-D_4\big]<79,135,809 .
\]
Even the linear lower bound at \(l=45\) gives 394,222,323. It suffices to use the insertion bound with \(l\ge45\), or check the linear formula at every \(45\le l\le55\).

## Two path identities

Use the continuous, piecewise linear path with \(\tau=X+Y\), \(z=X-Y\) and \(M=2s\). Set \(Z(\tau)=\int_0^\tau z(v)\,dv,\ A=Z(M)\). Unless specified otherwise all integrals are over \(0\le\tau\le M\). Then
\[
 D_5=\frac{s^5}{60}-\frac{s^2}{4}\int z^2
       +\frac1{24}\int z^4+\frac12\int(Z-A/2)^2.
\]
For the next even count put \(y=z-A/M\), \(Q=\int y^2\), \(F(\tau)=\int_0^\tau y(v)\,dv\) and \(V=\int(F-\overline F)^2\), with \(\overline F=M^{-1}\int F\). Then
\[
 D_6=\frac{s^6}{360}-\frac{M^3 Q}{96}+\frac{Q^2}{16}
       +M\left(\frac1{48}\int y^4+\frac{V}{4}\right).
\]

### Derivation

Introduce a variable \(t\) for the shear increment. Along X let the coordinates satisfy \(dx=tY_0\,dX\) and along Y let \(dY_0=tx\,dY\), using \(x,Y_0\) for the two moving coordinates. This is exact since the other coordinate is fixed on each segment. In the basis of half-sum and half-difference the fundamental matrix \(U\), initially the identity, satisfies
\[
 dU=\tfrac t2 (H\,d\tau+J\,dz)\,U,\qquad
 H=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\quad
 J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
\]
The shear expansion gives \([t^i]U_{11}(M)=D_i/2\) for \(i>0\). Write \(U=\exp(tzJ/2)W\), so the new matrix agrees at both endpoints and \(W'=(t/2)\exp(-tzJ)H W\). Iterating this differential equation gives an ordered integral for each number \(j\) of factors. Since \(HJ=-JH\), their top-left entry after removing \((t/2)^j\) is
\[
 \cos\big(t(z_j-z_{j-1}+\cdots+(-1)^{j-1}z_1)\big),
 \qquad 0<\tau_1<\cdots<\tau_j<M.
\]
Only \(j=1,3,5\) enter the fifth coefficient and \(j=2,4,6\) the sixth. In all even integrals we can replace \(z\) by \(y\) because the signs sum to zero.

For \(j=3\) the integral of the squared alternating sum is \(M^2\int z^2/2-4\int(Z-A/2)^2\). To see this, for \(u<v\) write \(r=v-u\). The coefficient of \(z(u)z(v)\) is \(2(2r-M)\) after integrating the remaining variable. Also \(\int_{u<v} rz(u)z(v)=\int Z(A-Z)\) by inserting an intermediate point. For \(j=4\) the corresponding pair coefficient is \(-(M-2r)^2\), from placing two other ordered variables inside or outside the pair. Since \(\int y=0\), the linear and quadratic gap integrals are \(-\int F^2\) and \(-(\int F)^2\) respectively. This gives \(M^3 Q/6-4MV\) for the ordered square integral. Finally the two-point fourth power integrates to \(M\int y^4+3Q^2\). Substitution in the cosine series proves both identities.

## Controls

[path_moments.py](path_moments.py) integrates each polynomial on each straight piece using rational arithmetic, and compares to a direct subsequence counter. At the Windows project root in a fresh shell use

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_PATH='8'
$env:BF_SEC='60'
.\lab.cmd Run oeis-a256174
~~~

The 17,576 balanced words through \(s=8\) agree on both identities, the two circular lower bounds, and the tested variance bounds. This check concerns the identities. The search for the multiplier list is separate.
