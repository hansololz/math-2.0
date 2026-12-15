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

## Completing a given number of runs

Suppose \(W\) consists of \(j\) consecutive **whole runs**. Put \(M=2s\), let \(R=M-m\) be the remaining mass and let \(\ell\) be a lower bound on \(k-j\). Define
\[
 P=\min(R,R-\ell+3),\qquad
 D=\max\big(0, |A_W-mz_*|-RP+(P^2+z_*^2)/2\big).
\]
A further necessary condition is \(|z_*|\le P\) and
\[
 4s^4-48D_4
 \ \le\
 M\big[4E_W-6z_*A_W+3mz_*^2+P^2(3R-2P)\big]-3D^2 .
\]

To see this, rotate \(W\) to the beginning and start it at zero. Rotation is possible since the total height change is zero. The expression \(4M E-3 A^2\) is invariant under translation of the height and cyclic shift, and equals the left side above. Take any cut of the complement, keeping the original end and beginning as separate pieces. Twice the height at the cut minus \(z_*\) is the height change of the part before the cut minus that of the part after. At any integer cut, mark one unit step in each of the \(k-j\) runs, including one step if a run straddles the cut. The signs of these marked steps alternate on each of at most three pieces, split by the cut and the original boundary. Hence their total contribution to this difference has magnitude at most 3. The other steps contribute at most \(R-\ell\), and the trivial bound is \(R\). Interpolation gives the result everywhere on the complement, in particular at its endpoints.

Now translate by \(-z_*/2\). The remaining path runs from \(z_*/2\) to \(-z_*/2\). Let the greatest absolute height it reaches be \(H/2\), so \(H\le P\). Before and after a point attaining this extremum it must traverse the intervals between that extremum and the two endpoints. Those two traversals take \(H\) units of time in total, and contribute \(H^3/4\) to the energy \(3\int z^2\). This follows by integrating on the two intervals, counting both visits where they overlap. The speed is one, so any other traversals contribute at most \(3(R-H)H^2/4\). Their sum is bounded by \(P^2(3R-2P)/4\) by monotonicity.

Twice the absolute integral of the translated complement is at most \(RP-(P^2+z_*^2)/2\). For the upper bound start with height \(P/2\) throughout and deduct the triangles at the two ends, of widths \((P-z_*)/2\) and \((P+z_*)/2\). They have disjoint interiors because \(P\le R\). Negating the path gives the other sign. The translated block contributes \(A_W-mz_*\) to twice the integral, so the absolute total is at least \(D\). Substitution gives the stated inequality.

Set `BF_RUN_ARC=1` on a single row with arc bounds enabled. Both [Middle.cs](Middle.cs) and [Window.cs](Window.cs) use \(\ell=\max(k_0-j, |n_p|-g,0)\) for a subword of absolute height change at most \(g\) at the core prime. [arc.py](arc.py) checks the formula on 766,340 nonempty whole-run intervals of all balanced words through \(s=8\), using the actual remaining run count.

## Range of the remaining path

The following stronger test in some regimes uses both extrema of the complement. Keep the notation above. Put \(v=|z_*|,\ t=|A_W-mz_*|\),
\(e=4E_W-6z_* A_W+3mz_*^2\), and
\[
 w_*=\left\lfloor\frac{\min(R,R-\ell+4)+v}{2}\right\rfloor.
\]
For \(v\le w\le w_*\) define
\[
 F=R+v-2w,\qquad
 Q=(m-v)(w-v)+t-Fw,\qquad
 G(w)=M\big[e+3(m-v)(w-v)^2+6t(w-v)
       +w^2(3(R+v)-4w)-v^3\big]-3\max(Q,0)^2.
\]
Then \(w_*\ge v\) and \(4s^4-48D_4\le G(w_*)\).

**Derivation.** Recenter as in the preceding argument. If the minimum and maximum of the complement are \(c-w/2,c+w/2\), the endpoints \(\pm v/2\) show \(w\ge v\) and \(|2c|\le w-v\). The width \(w\) is an integer, since the extrema occur at integer times. Split at the two extrema in time order and add the absolute height changes of the three pieces. The sum is at least \(2w-v\). The marked step argument now uses at most four pieces after accounting for the original boundary. Thus the sum is at most \(\min(R,R-\ell+4)\), giving \(w\le w_*\).

The time spent per unit of height is at least twice across the range, except between the two endpoint heights where once suffices. Indeed each level strictly between the extrema is crossed, and if both endpoints are on the same side, it must be crossed again. The path has unit speed. Discard a set of levels of measure zero at vertices. This accounts for \(2w-v\) units of time. The remaining \(F\) units of the occupation measure can be moved to the two extrema preserving the first moment and only increasing the second moment, by convexity. Write \(u\) for the weight at the upper extremum minus the weight at the lower extremum, so \(|u|\le F\).

Thus the twice-area of the complement is \(2(R+v)c+uw\), and four times its energy is at most
\[
 12(R+v)c^2+12cuw+w^2(3(R+v)-4w)-v^3 .
\]
Let \(a=A_W-mz_*\), so \(|a|=t\). Add the contribution from \(W\) and subtract three times the square of the total twice-area, using the identity for \(4s^4-48D_4\). For fixed \(w,u\) the quadratic coefficient in \(c\) is \(12(R+v)(m-v)\ge0\). It suffices to maximize at \(2c=\pm(w-v)\).

Completing the square in \(uw\), the best value uses \(uw=2(m-v)c-a\) clipped to \([-Fw,Fw]\). Of the two choices of \(c\), a sign opposite to \(a\) gives at least as large a bound. In fact, setting \(d=(m-v)(w-v)\), the advantage before clipping is \(12Mt(w-v)\). Its extra clipping penalty is at most \(3((d+t)^2-(d-t)^2)=12dt\), since the squared excess above a nonnegative threshold increases by at most the difference of the squares. The resulting bound is \(G(w)\).

Finally the derivative is nonnegative. For \(Q\le0\) this follows from the nonnegative derivative \(6wF\) of the cubic term and the other increasing terms. For \(Q>0\) differentiation gives \(G'(w)=12F(Mw+Q)\). This proves the endpoint claim. For the zero length complement the same expressions apply with \(w=v=F=0\).

The optional test uses `BF_RUN_ARC=1 BF_WIDTH=1`. The control [arc.py](arc.py) also checks this inequality on all 766,340 run intervals.
