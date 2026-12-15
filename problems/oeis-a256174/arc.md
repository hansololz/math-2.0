# Completing a known block of runs

These two tests apply to every contiguous block of a balanced word. They refine the moment bounds in [the finite check](finite.md). Neither one assumes the conjectured minimum.

Let \(w\) be a sequence of \(s\) letters X and \(s\) letters Y, in chronological order. Write \(D_i\) for its number of alternating subsequences of length \(i\), and \(d_i\) for the number ending X minus the number ending Y. Counts include overlapping choices. For an interval of the path traced out by the two letter counts, use time \(\tau=X+Y\) and height \(z=X-Y\), with linear interpolation on unit steps.

## The smallest fourth count

Fix a contiguous block \(W\) containing \(a\) letters X and \(b\) letters Y. Write \(u=s-a,\ v=s-b\). Then
\[
 D_4(w)\ \ge\ \min\{D_4(WX^uY^v), D_4(WY^vX^u)\}.
\]

To see this, make a cyclic shift to \(WV\). Alternating subsequences of even length alternate around the circle, so the shift preserves their count. Choices using zero or one letter of \(V\) contribute the same amount for every completion. With two letters of \(V\) the contributions are
\[
  \#XY(W)\,\#XY(V)+\#YX(W)\,\#YX(V).
\]
The two counts for \(V\) sum to \(uv\). One of the grouped completions puts all \(uv\) in the cheaper order. Both grouped completions have no alternating subsequence of length at least three in \(V\). This proves the bound with equality attainable if the position of \(W\) is free. The same argument applies to each even length at least four by counting the two types of alternating subsequences of length two less in \(W\).

For a balanced word write \(A=2\int z\), \(E=3\int z^2\). The identities in [finite.md](finite.md) give \(A=-2d_2,\ E=2s^3-6D_3,\ 48D_4=4s^4-8sE+3A^2\). Start \(W\) at height zero, let \(z_*=a-b\) and subscript its own integrals by \(W\). The two completed pairs \((A,E)\) are
\[
 (A_W+2v^2-z_*^2,\ E_W+2v^3-z_*^3),\qquad
 (A_W+z_*^2-2u^2,\ E_W+z_*^3+2u^3).
\]
Thus knowing an upper bound on the complete \(D_4\) gives a test using only the block's totals, area and energy.

## The centered first moment

Write \(m=a+b>0\), and let \(L_W=12\int_0^m(\tau-m/2)z(\tau)\,d\tau\) in the block's own coordinates. This integral is invariant under adding a constant to the height. Then
\[
 m(12d_3+L_W)^2
 \le [4m(E-E_W)+3A_W^2]\,[(2s)^3-m^3].
\]

In fact, count triples by their middle letter to get
\[
 d_3=\int X(s-X)\,dY-Y(s-Y)\,dX
     =\int_0^{2s}(s-\tau)z(\tau)\,d\tau.
\]
The second equality follows by inserting \(X=(\tau+z)/2,\ Y=(\tau-z)/2\), integrating by parts and using zero endpoint heights. Project the two functions \(z,\tau-s\) onto mean-zero functions supported on the interval of \(W\). The projections are their restrictions minus the respective means, extended by zero. Their inner product is \(L_W/12\). The squared norms of their residuals are \(E/3-E_W/3+A_W^2/(4m)\) and \(((2s)^3-m^3)/12\). Apply Cauchy–Schwarz to the residuals.

For the multiplier sieve row \(D_3=d,\ |d_2|=\delta,\ D_4=h\), dropping two trailing letters in any alternating subsequence gives \(D_{i+2}\le s^2D_i\). Hence the equality of the two final row sums and \(d_1=0\) imply
\[
 \big||d_3|-N\delta\big|\ \le\ |d_3+N d_2|
 \le \frac{hN+ds^2}{N^2-s^2}.
\]
Use the outer envelope of the possible \(|d_3|\) intervals with integral endpoints rounded outwards. In the block test replace \(|12d_3+L_W|\) by the distance from \(|L_W|\) to this scaled envelope. The distance is a lower bound with either choice of the signs. Swapping X and Y or reversing the letters preserves the quantities needed for both tests.

## Implementation and controls

[arc.py](arc.py) uses a direct alternation counter and all 17,576 balanced words with \(1\le s\le8\). It checks the identities on each word and the inequalities on all 2,199,618 nonempty contiguous intervals. Run from the root with `$env:BF_ARC='8'` and `.\lab.cmd Run oeis-a256174` under the campaign CPU limits. The upper and lower bounds are necessary conditions only. [Peak.cs](Peak.cs) uses both tests for single inputs with the projection option enabled.
