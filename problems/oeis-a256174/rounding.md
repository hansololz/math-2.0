# Rounding the displacement at an interior cut

Let \(N=B(B+1)\). A run adds \(r/N\) after inverting the incoming value. The extra inversion of the starting 1 has no effect. We store lists in reverse chronological order as in [Proof.lean](Proof.lean), so a cut is written as \(ls\,{++}\,rs\), with \(rs\) performed first. Let \(V\) be the value after \(rs\) and \(H\) the alternating sum of \(rs\) starting with a plus sign on its most recent run.

Suppose the entire list returns to 1 with the same subtotal \(s\) in each parity. For **every** cut,
\[
 (4N^2-s^2)|N(V-1)-H|\le Ns^2,\qquad
 (4N^2-s^2)|N(V^{-1}-1)+H|\le Ns^2 .
\]
In particular both absolute errors are less than \(1/4\) when \(s<B\). The two displayed bounds hold for any positive integer \(N\), independently of the pronic assumption. These are `prefix_bound` and `prefix_quarter`.

## The multiplier and a potential

Move the swaps in the run matrices to the input. The path starts at \((1,1)\), ends at \((L,L)\), and each step updates one coordinate by adding \(r/N\) times the other. Each axis uses \(s\) additions. We can interchange axes so the coordinates at the cut give \(V=x/y\), with counts \(P,Q\) satisfying \(H=P-Q\). Put
\[
 E=N(x/y-1)-P+Q,\qquad F_c=E-N(y/c+c/y).
\]
A horizontal step leaves \(F_c\) unchanged. A vertical step from \(y\) to \(y'\) increases it by
\[
 (c-x)\left(\frac r c+\frac{rx}{yy'}\right).
\]
Since both coordinates are nondecreasing, compare the prefix at \(c=1,x\) and the suffix at \(c=x,L\). At the two ends \(E=0\), giving
\[
 \max\left(\frac{(y-1)(y-x^2)}{xy},
           \frac{(L-y)(x^2-Ly)}{Lxy}\right)
 \le \frac EN \le
 \min\left(\frac{(y-1)^2}{y},\frac{(L-y)^2}{Ly}\right).
\]

These imply \(4L|E|\le N(L-1)^2\). For the lower bound use the first term when \(x^2\le L\), and the second otherwise. For the upper bound use the same two inequalities with \(x=y\). The exact nonnegative differences are
\[
 \begin{aligned}
 x^2y(L-1)^2-4Lx(y-1)(x^2-y)
 &=y(L-x^2)(Lx^2-1)+L[y(x-1)^4+4x(y-x)^2],\\
 L[x^2y(L-1)^2-4x(L-y)(Ly-x^2)]
 &=y(x^2-L)(L^3-x^2)+y(L-x)^4+4xL^2(y-x)^2.
 \end{aligned}
\]
For the second inequality \(x\le L\) ensures \(x^2\le L^3\).

Write \(c=(1+L)/2\). The increment of \(Nxy\) at a horizontal step is \(ry^2\ge 2cry-c^2r\), with the analogous inequality at vertical steps. Summing gives \(N(L^2-1)\ge4cN(L-1)-2sc^2\), or
\[
 2N(L-1)\le s(L+1).
\]
Square this and use \((L+1)^2=(L-1)^2+4L\). Together with the absolute error bound this gives the first inequality at the top of the page. Swap axes for the second.

## What minimality adds

For a counterexample word, `shorter_runs` produces a nonempty positive list with \(2s<2B\) and \(2s+k\le2B+2\), where \(k\) counts runs. Minimize the number of runs among all nonempty positive returns using at most that many additions. The resulting list still satisfies the cost bound, and `balanced_runs` gives balance. This is the notion of minimality used below.

After runs \(2,\ldots,k-1\), we cannot have \(N(V-1)=H\). If \(H>0\), replace the performed portion by a single run of length \(H\), preserving the value. If \(H\le 0\), extend its last run by \(-H\) and discard everything later. Balance implies the discarded portion has alternating sum of magnitude \(|H|\) and therefore at least that many additions. Both operations strictly reduce the number of runs without increasing additions. This proves `splice`.

Let \(d\) be the reduced denominator of \(N(V-1)\). The nonzero error has magnitude at least \(1/d\). Thus
\[
 s^2d\ge4N-s^2/N,\qquad \boxed{s^2d\ge4N}.
\]
The second inequality follows by integrality since \(s^2<N\). This is `interior_size`. In particular \(d\ge5\). The inverse displacement at runs \(1,\ldots,k-2\) differs from the next displacement by an integer, so it has the same denominator. Both index ranges matter. After run 1 the ordinary displacement is integral, and just before the last run the inverse displacement is integral.

These conditions restrict any shortest counterexample. They leave open the possibility that all required denominators are sufficiently large.
