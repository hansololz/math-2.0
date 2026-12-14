# A finite check for Boomerang Fractions

The aim here is to exclude **all** shorter returns for \(1\le B\le200\), with \(N=B(B+1)\). This is an exact finite computation with mathematical reductions. It does not settle the unbounded question. The count \(2(B+1)\) is attained by adding \(B+1\) times, inverting once and adding \(B\) times.

## Reproduction

Run from the repository root after the readiness checks in README.md. On the 16-logical-processor test machine the following PowerShell settings limit inherited CPU affinity to two processors.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:OMP_NUM_THREADS='1'
$env:OPENBLAS_NUM_THREADS='1'
$env:BF_DIRECT='1'
$env:BF_FROM='2'
$env:BF_VERIFY_RANGE='200'
$env:BF_SEC='300'
.\lab.cmd Run oeis-a256174
~~~

Require a zero exit status **and** the final Completed line covering the requested interval. A time or space guard raises an exception and leaves that computation unfinished. The checker uses assertions and refuses optimized Python. No pilot data, online access, random choices or external solver verdicts are needed. The independent implementation consists of [verify_range.py](verify_range.py), [audit_sieve.py](audit_sieve.py), [audit_cost.py](audit_cost.py) and [audit_words.py](audit_words.py). The initial mathematical reductions use the indicated theorems in [Proof.lean](Proof.lean). The finite checker itself is Python.

The multiplier and alternating-count framework builds on trogus and brennanmceachran, particularly notes 2400118, 2400131 and 2517109–2517132 at [Left to Solve](https://lefttosolve.com/p/oeis-a256174). The latter notes report a calculation through 120. We generate our own multiplier list. The integral matrix search below replaces several individual tests, and the signed singular-value argument is needed here only for 104. See [the log](log.md) for source details, dates and independent pilots.

## A bounded word

Use **shorter_runs** in Proof.lean. Read the resulting positive run lengths in chronological order, reversing the list used in the Lean fold. With \(k\) runs the two parity sums are both \(s\), where

\[
  0<s<B,\qquad 2s+k\le 2B+2.
\]

This disposes of \(B=1\). Also \(s^2+s<N\). By **endpoint_bounds** each end run has length at most \(s/2\). A single run cannot be balanced, two balanced runs cannot return, and three runs \(a,a+c,c\) would require \(N\mid ac\), impossible since \(0<ac<N\). Thus \(k\ge4\).

Apply the symmetric matrix
\(A(r)=\left(\begin{smallmatrix}r/N&1\\1&0\end{smallmatrix}\right)\)
at each run, starting on \((1,1)^t\). This implements the fold and a return ends at \(\lambda(1,1)^t\) with \(\lambda>1\). Moving the swaps in the matrices to the input converts the product to a determinant-one shear product, possibly followed on the right by a swap, which fixes the input. Equivalently, each addition is an upper (X) or lower (Y) unit shear with parameter \(1/N\), in alternating runs. There are \(s\) letters of each type. The shear product has eigenvalues \(\lambda,1/\lambda\), with both in \(\mathbb Z[1/N]\) by the row sums and the trace. Consequently \(\lambda=\prod_{p\mid N}p^{n_p}\) with integral signed exponents.

For \(q=p^e\parallel N\), write \(T=N/q\) and use \(T A(r)\), so the diagonal entry is \(r/q\) and the off-diagonal entries are \(T\). Call \(q\mid r\) high. Each high matrix is invertible over \(\mathbb Z_p\). At a non-high run the least valuation of a vector's two coordinates changes by at most \(e-\min(e,v_p(r))\), by inspection of both the matrix and its inverse. There must be at least one high run. Otherwise clearing each denominator minimally gives modulo \(p\) a product of nonzero multiples of \(\operatorname{diag}(1,0)\), inconsistent with equal final coordinates. Thus \(q\le s\) and \(|n_p|\le e(k-1)\).

When \(2p^2>3B+1\), we have \(p^2>B+1\) and \(e=1\). The theorem **large_neighbor** gives two adjacent high runs. Let \(P\) be the sum of \(q-1\) over maximal powers, counting these large primes twice. If a run pays several charges, they total at most \(r-1\), since the powers are coprime and their product divides \(r\). It follows that
\[
 P\le2s-k,\quad 2k\le2B+2-P,\qquad
 \max(4,1+\max_p\lceil |n_p|/e\rceil)\le k\le\min(2s-P,2B+2-2s).
\]
Write \(k_0,k_1\) for the last two limits.


## Rational multiplier enumeration

Let \(D_i\) count alternating subsequences of length \(i\) of the shear word, and let \(d_i\) be the number ending X less the number ending Y. Expand the product using each elementary shear as identity plus an off-diagonal matrix unit times \(t=1/N\). Only alternating selections survive. The even terms add to the trace and the odd terms to the off-diagonal sum. The two row sums agree. Thus
\[
 \lambda+\lambda^{-1}=2+\sum_{i\ge2,\ i\ \mathrm{even}} D_i/N^i,\quad
 \lambda-\lambda^{-1}=\sum_{i\ \mathrm{odd}}D_i/N^i,\quad
 0=\sum_{i\ge1}d_i/N^i .
\]
Here \(D_1=2s,\ d_1=0,\ D_2=s^2\). A shear of size \(1/N\) has Euclidean operator norm \(\exp(\operatorname{arsinh}(1/(2N)))\) by diagonalizing its two-by-two Gram matrix. Using the trace lower bound and the norm upper bound gives
\[
 s-\frac{s^3}{24N^2}\ \le\ 2N\operatorname{arsinh}\frac{s}{2N}
 \ \le\ N\log\lambda\ \le\ s .
\]
The left estimate follows by integrating \((1+x^2)^{-1/2}\ge1-x^2/2\).

Here is why **enclosure** in audit_sieve.py covers every vector of exponents together with its unknown subtotal. Set \(m=B-1,\ H=48N^2,\ S=10^{22}\). Write \(w_i=e(\lfloor(2B+2-P)/2\rfloor-1)\) for the exponent caps and append \(m\) for the subtotal. Bound \(S\log p\) between the integer \(L_p\) and \(L_p+1\) by splitting off a power of two and summing the odd atanh series through degree 69. Its scaled argument lies in \([0,1/3]\) and the unscaled remaining log tail is at most \(3x^{71}\). The program checks each final interval.

For the integer vector \(z=((n_p),s)\), the extra linear form
\[
     HN\sum n_p L_p+(m^2-H)S s
\]
has absolute value at most \(R=S m^3+HN\sum_p w_p\), since \(-2s^3\le H(N\log\lambda-s)\le0\). Adjoin it to the coordinates \(\lfloor R/w_i\rfloor z_i\). Each of the resulting \(d+1\) coordinates is within \([-R,R]\), where \(d=\dim z\). Enumerate the enclosing ball of squared radius \((d+1)R^2\). The code only uses the LLL output after checking an integer change of basis with determinant \(\pm1\). The triangular sum of squares used for recursion is checked entry by entry against the Gram matrix, with positive integer weights after clearing denominators. Fixing variables from the last to the first, the next single square must fit in the remaining budget. An integer square root gives the entire inclusive interval. Finally retest the individual bounds and the sharper interval with \(s^3\). No floating-point decision enters the enumeration.

## Counting tests

Write \(D_3=d,\ |d_2|=\delta,\ D_4=h\). Swap the letter names to make \(d_2=\delta\). Define
\[
 a=N^4(\lambda+\lambda^{-1}-2)-s^2N^2,\quad
 b=N^3(\lambda-\lambda^{-1})-2sN^2,\quad
 g=1-s^2/N^2 .
\]
Dropping two trailing letters shows \(D_{i+2}\le s^2D_i\) for \(i\ge1\). So \(gb\le d\le b,\ ga\le h\le a\), and with \(U=N^2(a-h), W=N^2(b-d)\) we have
\(gU\le D_6\le U,\ gW\le D_5\le W\).
Odd \(D_i\) are even. Modulo two one can remove any adjacent identical pair, since selecting both is impossible and selecting just one cancels. The remaining alternating word has even length, and reversal with letter exchange pairs its odd alternating subsequences with opposite endings. Also \(\delta\equiv s\bmod2\).

For the shear product as a formal polynomial, the determinant is identically one. The two diagonal terms at even degree and the two off-diagonal terms at odd degree are given by \((D_i\pm d_i)/2\), with constant diagonal entries one. Equating coefficients of degrees four and six yields
\[
 4h=4sd+\delta^2-s^4,\quad
 2\delta d_4=4D_6+2s^2h-4sD_5-d^2+d_3^2 .
\]
Since \(k\ge4\), choosing from the first four runs gives \(h>0\).

Number the Y letters and let \(a_i\) count preceding X letters at the \(i\)-th Y. The counts of triples ending X and Y are respectively
\(\sum a_i(s-a_i)\) and \(\sum_{i<j}(a_j-a_i)\).
The second equals \(\sum_i(2i-s-1)a_i\). The variance of these positions, under the uniform distribution on indices, is
\[
 V_a=\frac{s^4-\delta^2}{4s^2}-\frac{d+d_3}{2s}.
\]
Cauchy–Schwarz gives \(4s^2(s^2-1)V_a\ge3(d-d_3)^2\), and exchanging letters gives the same test with \(-d_3\). Since \(|N\delta+d_3|\le a/N+b-d\) by the row identity, **moment** uses an enclosing interval in \([-d,d]\), maximizing the left side and minimizing the right side separately.


### A matrix identity

For clarity, the following derives the singular-value test of brennanmceachran. Let \(H_{ij}\) indicate that the \(i\)-th X precedes the \(j\)-th Y. Split each space into the unit constant vector and its perpendicular space. In these bases write
\(H=\left(\begin{smallmatrix}c&v^t\\u&C\end{smallmatrix}\right)\)
and choose perpendicular bases making \(C=\mathrm{diag}(\sqrt{\ell_i})\) by singular-value decomposition. Write
\(P=\prod(1+t^2\ell_i),\ P_i=P/(1+t^2\ell_i),\ c_i=\sqrt{\ell_i}u_i v_i\).
If \(X(t),Y(t)\) count alternating subsequences by their last letter, using weight \(t^{i-1}\) at length \(i\), then
\[
 X(t)/s=P[1+t(s-c)]+\sum_i P_i(t^2u_i^2+t^3c_i),\qquad
 Y(t)/s=P[1+tc]+\sum_i P_i(t^2v_i^2-t^3c_i).
\]
Indeed the position vectors satisfy \(x=\mathbf1+t(J-H)y,\ y=\mathbf1+tH^tx\), with \(J\) all ones. The system has determinant one in chronological order. Its perpendicular block has determinant \(P\). Eliminate that block and write \(\langle f\rangle=\sum_i f_i P_i/P\). The constant block becomes
\[
 \begin{pmatrix}
 1+t^2\langle v^2\rangle & t(c-s)-t^3\langle c_i\rangle\\
 -tc+t^3\langle c_i\rangle&1+t^2\langle u^2\rangle
 \end{pmatrix}.
\]
Its determinant is \(1/P\). Invert on the vector \(\sqrt{s}(1,1)^t\) and multiply the resulting constant components by \(\sqrt{s}\).

It follows that \(E=h/s^2,\ Z=D_6/s^2,\ M=D_8/s^2\) are the first three elementary symmetric sums of \(\ell_i\). In particular \(2Z\le E^2\). To bound \(Z\) from below, project \(H\) off the constants on both sides, sample one column uniformly and divide by \(\sqrt{s}\) to get a centered vector \(F\). Its covariance has eigenvalues \(\ell_i/s^2\) and trace \(V=E/s^2\). Two unprojected columns differ by a binary interval up to sign. For an independent copy \(G\) we have \(\|F-G\|^2=\theta(1-\theta)\le1/4\) where \(\theta\) is the relative size of that interval. Thus
\[
 V/2\ge\mathbb E\|F-G\|^4
 =2\mathbb E\|F\|^4+2V^2+4\sum_i\ell_i^2/s^4
 \ge 4V^2+4(E^2-2Z)/s^4.
\]
Together the two tests imply
\(2gU s^2\le h^2\) and \(16s^2U\ge16h^2-hs^4\).

### The exceptional row at 104

The routine **special** asserts the exact multiplier and the sole remaining triple \((d,\delta,h)\) at \(B=104\). Here are the details of its finite bounds. Put \(w_i=u_i^2+v_i^2\). Reading coefficients in the matrix identity gives
\[
 Q=\sum w_i=d/s-2E,\quad A=\sum w_i\ell_i=EQ+2Z-D_5/s,\quad
 K=\sum w_i\ell_i^2=D_7/s-2M-ZQ+EA.
\]
Also \(3M\le EZ\) and \(D_7/s\le2M+ZQ\) by elementary symmetric sums with one index removed. For every integer \(D_6\) in its interval put \(M_+=(U-D_6)N^2/s^2\). Then \(gM_+\le M\le M_+\). Similarly \(D_7\in[g,1](W-D_5)N^2\). These give all intervals for \(D_5\) and \(K\) in the checker.

With \(L\) the largest \(\ell_i\), put \(P_2=E^2-2Z\). First \(P_2/E\le L\le\sqrt{P_2}\). Here the lower limit exceeds \(E/2\). The second symmetric sum of the other modes is \(z(L)=Z-L(E-L)\). Hence
\[
 Lz(L)\le M\le (2L+E)z(L)/3 .
\]
On this interval \(z\) is increasing. Wherever \(z<0\) a point is already infeasible. The code brackets possible \(L\) by conservative bisection to get \([l,R]\) and bounds each other mode by \(m\ge\sqrt{P_2-l^2}\). Since \((\ell_i-l)(\ell_i-m)\ge0\) and \(\ell_i\le R\),
\[
 (l+m)A-lmQ\le K\le RA,\qquad
 \sum_{i>1}w_i\ell_i\le (RA-K)/(R-m).
\]
Number a leading mode first. Use the lower bound on \(K\) to form the upper bound \(T\) on that tail.


Let \(j=d_3+N\delta,\ G=-N(d_4+Nj),\ \epsilon=U/N+W-D_5\). By the row identity, \(|G-d_5|\le\epsilon\) and \(|j|\le h/N+(D_5+\epsilon)/N^2\). Because \(s=83\) is odd, each triple ending count is even by the center formula \(a_i(s-a_i)\). Try every such \(j\), using the degree-six identity for \(d_4\) and testing integrality and parity.

Set \(x=\sum u_i^2=(d+d_3)/(2s)-E,\ y=Q-x\). The degree-five terms yield
\[
 \sum\ell_i u_i^2\ge\alpha=Ex+Z-(D_5+G+\epsilon)/(2s),\quad
 \sum\ell_i v_i^2\ge\beta=Ey+Z-(D_5-G+\epsilon)/(2s).
\]
They cannot exceed \(Rx,Ry\). The actual x-tail \(r=\sum_{i>1}\ell_i u_i^2\) obeys
\(r\le m(x-(\alpha-r)/R)\) and \(r\le T\).
For a closed interval \([a,b]\) in a 128-piece cover of that range, we have
\(u_1^2\ge X=(\alpha-b)/R,\ v_1^2\ge Y=(\beta-T+a)/R\).
The code verifies positivity. Now \(c_1^2\ge(\alpha-b)Y\) and
\((\sum_{i>1} c_i)^2\le(x-X)(T-a)\) by Cauchy–Schwarz. The degree-four coefficient gives
\(\sum c_i=(d_4-\delta E)/(2s)\).
For each interval the lower bound on \(|c_1|\) strictly exceeds the sum of the absolute value on the right and the tail bound. Squaring twice with a sign check suffices. This disposes of the three remaining pairs of counts and seven signed possibilities, including those failing the earlier component test.

## Directional p-adic requirements

For a prime \(p\) with \(n_p\ge0\), use the original order of runs and start at \((1,1)^t\). If \(n_p<0\), reverse the order and start at \((1,-1)^t\). In both cases use the same \(A(r)\), scaled by the unit \(T\) if desired. The minimum coordinate valuation changes in total by \(|n_p|\). Indeed if \(D\) is the original product, then \(D^t\) preserves the line perpendicular to \((1,1)^t\) and acts there by \(\det(D)/\lambda\). The run matrices are symmetric. Reversing also preserves the parity sum conditions, endpoint bounds and \(D_3\).

Normalize a vector to minimum valuation zero after each step. Whenever its top is a unit, a non-high run drops the valuation strictly and resets the ratio bottom/top to zero modulo \(p\). A high run \(uq\) sends the ratio \(x\) to \(1/(x+u/T)\). If the initial sign is negative we can negate the ratio and use \(-T\) instead. Until the first zero denominator, all tops are units. Therefore whenever any non-high run occurs, a contiguous high block must reach a zero denominator, either from \(x=1\) at the chosen endpoint or from \(x=0\) just after a non-high run. Otherwise total valuation would decrease. If all runs are high, necessarily \(n_p=0,\ q\mid s\).

### Energy and fees

For the path of letters with running counts \(X,Y\), parameterize by \(\tau=X+Y\) and use \(z=X-Y\). Integration along the straight unit steps gives
\[
 d=\int X(s-X)\,dY+Y(s-Y)\,dX=s^3/3-\tfrac12\int z^2\,d\tau .
\]
For the second equality substitute \(X=(\tau+z)/2,Y=(\tau-z)/2\) and integrate by parts, using \(z=0\) at both ends. Thus \(3\int z^2\,d\tau=2s^3-6d\), denoted by the energy. Use the largest budget over the remaining candidate counts. For a subword the program minimizes over vertical translation by subtracting \(3(\int z)^2/\int1\), rounding the final lower bound up. For an anchored prefix it adds \(|z_{\rm end}|^3\) for returning to zero with unit speed. Each run of size \(r\) costs at least \(r^3/4\), an endpoint run at least \(2r^3\) including the return. This justifies all digit limits.

To allocate total excess \(2s-k\), let each high digit \(r\) pay \(q-1\) for each maximal power it covers, and give the largest covered power the rest of \(r-1\). All allocations are nonnegative. For each prime, **price** searches the finite ratio graph above for a minimum-cost vanishing block. A parity has at most \(s-\lfloor k_0/2\rfloor\) excess. The state keeps the amount already spent in the parity being entered, the ratio and a boundary flag. The amount spent on the other parity is total cost minus the recorded amount. Thus at the same state a smaller total dominates, justifying shortest-path pruning. Include the all-high alternative at price \(k_0(q-1)\) when applicable. If the minima sum to more than \(2s-k_0\), exclude the row. On any known subword charge its actual excess, and for each prime the positive part of the minimum still unpaid by that subword.

A separate minimum \(\rho\) uses the actual costs \(r-1\), only from \(x=0\), for the core prime used in the subsequent search. The sign is immaterial at zero. An unreachable state is valued at \(10^6\), greater than any available budget here.


At \((B,s)=(175,120)\) only, use \(n_7=-23\), so \(k\ge23+\#\{r:7\mid r\}\). Allow a budget \(240-23\) and charge one more for each 7-high digit. The energy is 95748. This gives \(r\le72\) and endpoint runs at most 36, so the high sets for \(16,25,7,11\) are disjoint. Each exponent is nonzero. Here **closure** also accounts for contiguity. In each prime's own direction compute shortest costs reaching the various ratios from outside or finishing from them outside. The forward pass permits the special first high digit at the boundary and the interior start at zero. Relaxing for \(p+1\) passes suffices on \(p+1\) vertices with nonnegative weights. For each maximal high piece in the known subword, allow a free interior start anywhere in it. If open on the left, allow also the boundary start and all forward distances. Traverse known digits for free and allow stopping whenever the top vanishes. Finishing outside uses the backward distances only if open on the right. Minimize over all pieces and over a wholly external witness. Non-high runs cannot occur inside a witnessing block. This gives lower bounds on the additional costs, even if the individually cheapest completions cannot coexist. The early accept shortcut only allows more subwords.

## Integral words and the peak

Here the core prime has \(e=1\) or \(2\) and \(n=|n_p|>0\). A token is either a high integral matrix or a **light** matrix of the form
\[
 L(a,b,c,d)=\begin{pmatrix}a/p&b\\ c&pd\end{pmatrix},
 \quad a,b,c,d\in\mathbb Z_p,\quad a,\det L\ \text{units}.
\]
With \(e-v_p(r)=1\) the light is \(L(rp/q,T,T,0)\). When \(e=2\) and \(p\nmid r\), split the run in order into
\[
 L(r,pT,0,r),\quad L(r^2,0,prT,-T^2).
\]
The second times the first is \(r^2 T A(r)\), so the added factor is a unit. A split is recorded as \(r,-r\), the latter forced after the former. Every complete digit has doubled length 2 and doubled mass \(2r\), shared equally by the two tokens in a split. Doubled excess is the difference. An arbitrary token interval may start or finish halfway through a split. Its underlying subword includes each run it touches in full, even at such cuts.

### Exact generation of integral products

Call an integral product \(K\) resonant when \(p\mid K_{11}\). All products have unit determinant. Multiplication shows that for two lights separated by such a \(K\), \(L_2 K L_1\) is integral or light. For example, in the representation \(pL\) the product \((pL_2)K(pL_1)\) has every entry divisible by \(p\), both off-diagonals divisible by \(p^2\) and the bottom right divisible by \(p^3\). Its top left decides which case holds.

Scan in chronological order, merging adjacent integral factors. When the next original light can be combined with the last surviving light across a resonant integral product, do so. If the result is light it has the same preceding gap as the old light. If integral, merge it with any preceding integral block. The invariant is that two surviving lights have between them a gap with unit top left, possibly the identity. A final product with any surviving lights cannot be integral. Choose a primitive input with unit top immediately before the first light, using the inverse of the initial integral factor. That light drops the minimum valuation by one and, after normalization, gives unit top and bottom divisible by \(p\). Every intervening gap preserves the top unit, so all later lights drop by one as well.

Consequently every integral word is a concatenation of single high tokens and blocks
\[
   L_0\,K_1\,L_1\,\cdots\,K_j\,L_j
\]
in chronological order, where the \(L_i\) are original light tokens, each \(K_i\) is a shorter resonant integral word, the successive combinations remain light until the final integral closure, and \(j\ge1\). This describes the exact history of a surviving light during the scan. Every resonant integral word costs at least \(\rho\) in ordinary excess. If it is high throughout, its top-left entry forces a vanishing block from ratio zero. Otherwise descend into a shorter resonant separator until reaching this pure high case. The high tokens there are complete runs.

In **tables**, a left factor is either a finished atom (a high or a closure) or a light combination still waiting to close. Pair the former with every integral right word and the latter with every resonant right word followed by one new light. The agenda processes increasing doubled mass, so each result is strictly later than its constituents. Each pair is tested when the later constituent is registered. The matching keys require exactly the legal token joins, including a cut inside a split. For a simple prime, if there is insufficient space for any further separator, only immediate closure need be tried. With \(F=K(pL)\), \(F_{11}\equiv0\) and \(F_{21}\) a unit modulo \(p\). The closure equation is \(r(F_{11}/p)+T F_{21}=0\bmod p\), giving either no choice or a single residue class.


An integral product preserves the minimum coordinate valuation. Outside any integral interval at least \(n\) light tokens are necessary, since no light changes it by more than one. This also holds outside every constituent of such an interval. Hence its doubled mass is at most \(4s-2n\) for \(e=1\), or \(4s-n\) for \(e=2\). If \(a\) tokens completing partially covered runs are outside the interval, at least \(\max(0,\lceil(n-a)/e\rceil)\) additional full runs are necessary. Of \(j\) such runs on two sides, at least \(\max(0,\lfloor(j-1)/2\rfloor)\) are of each parity. Apply the word, mass, energy and price bounds above. A pending light combination must still fit a resonant separator and a further light. These are necessary tests only. They need not detect every impossible fragment.

### Why the search may walk upwards

Measure height by the minimum coordinate valuation relative to the chosen starting vector. Integral products preserve height. On an individual light the change is \(-1,0\) or \(1\), with a decrease exactly when the input has unit top after normalization. A zero change also gives unit top and bottom divisible by \(p\).

If a path starts with a decrease and comes back to its starting height, the shortest such initial segment has integral product. Otherwise no nonempty prefix of it is integral. In the scan above the leftmost light must therefore remain light, and has the original unit-top input. In the reduced form it drops the height, as do all subsequent surviving lights. That contradicts the return to the initial height.

Split the full path at a maximum height \(h\) (including both ends and intermediate split tokens). Approach that peak from each end. Backwards use inverses conjugated by coordinate swap. This keeps the light form since the new entries are \(a,-c,-b,d\) divided by the unit determinant, and preserves both integrality and the top-left test on an intervening product. Thus any backwards integral interval is an original forward integral interval in the table. No backwards token splitting rule is needed.

On either path to the peak, take each decrease through its first return as an integral block. Such a return exists because the endpoint is a maximum. Keep individual high tokens as integral blocks too. The remaining individual light steps have gain one or zero. A zero followed by another individual light requires a resonant integral gap, since the output of the zero has unit top and bottom divisible by \(p\). At most one zero per side can escape this charge. Merging adjacent integral blocks is allowed. In the entire decomposition there are \(h\) gains from the start and \(h-n\) from the other end.

For a parsed forward prefix with \(G\) gains, doubled mass \(A\) and doubled length \(L\), let \(k_*\) be a valid lower bound for \(k\). The remaining doubled excess is at most
\(C=2(2s-k_*)-(A-L)\).
At most \(Z_*=2+\lfloor C/(2\rho)\rfloor\) remaining zeros can occur. For each doubled integral length take the least doubled excess in the table. An unbounded integer knapsack using those items gives an upper bound \(I(C)\) on the sum of remaining integral lengths. Every individual light contributes at most two doubled length units. Necessarily
\[
 2k_*-L\le I(C)+2(2h-G-n+Z_*).
\]
This gives a lower bound on \(h\), also at least \(n\). Apply it first with empty prefix and \(k_*=k_0\).

The walker **exclude** tries all integral intervals, including the empty one, followed by an individual nondecreasing light. For primitive input \((x,y)\) the first row \((a,b)\) of the interval matrix must satisfy \(ax+by=0\bmod p\). The index uses the ratio \(x/y\), including infinity. Each next compatible light is tried by integer matrix multiplication with the indicated scale, normalizing by the exact gain. The remaining required gains give a lower bound on additional tokens. For a prefix all additional full runs lie on one side, so half, rounded down, are available as a lower bound on each parity. If no sequence reaches the required height, the original word is excluded. A sequence reaching the test height is only an unresolved prefix.

For \(B=175,s=120\) both the 5 and 7 exponents are negative. The same oriented run order from the negative endpoint has total gains 3 at 5 and 23 at 7. Upon reaching the current target at 5, compute the actual height \(v\) at 7 on all \(j\) full runs touched by that prefix, including the full last run even when split. Multiply by \(\left(\begin{smallmatrix}r&N\\N&0\end{smallmatrix}\right)\) and subtract \(j\) from the common valuation, since \(7\parallel N\). Each further run changes this height by at most one. Use \(k_*=\max(k_0,j+|23-v|)\) in the same bound on \(h\), with the actual prefix token lengths at 5. If the required height increases, continue the walk.

## Run record

On 2026-12-14 the verifier completed with 39,753 direct subword comparisons, 12,516 multiplier vectors in the logarithmic windows and 1,995 after the subtotal-dependent tests. The counting inequalities left 66 multiplier rows. The exceptional argument excluded one, the cost bounds excluded 39 and the height check excluded 26. The computation had no unresolved prefix. At 175 the target increased on 34 prefixes. See [log.md](log.md) for verification details and resource controls.
