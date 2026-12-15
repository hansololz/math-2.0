# Bounds on a possible ending

Use the balanced path and the alternating subsequence counts of [the finite calculation](finite.md). The total numbers of X and Y letters are both \(s\). The height \(z=X-Y\) varies at speed one, with \(\tau=X+Y\). Write
\[
 A=2\int z\,d\tau,\qquad E=3\int z^2\,d\tau.
\]
For a whole balanced word,
\[
 A=-2d_2,\qquad E=2s^3-6D_3.
\]
Assume we have a return with \(s^2+s<N\). Then \(|A|\le2s\). In fact the row identity and the bound \(|d_i|\le s^i\) for each type of alternating subsequence give \(|d_2|\le s^3/(N-s)<s\). The sign of \(A\) can change on reversing the list. The bounds allow either sign.

For a given multiplier \(L>1\), write \(b=N^3(L-1/L)-2sN^2\). The odd expansion gives \((1-s^2/N^2)b\le D_3\le b\). In particular we can use
\[
 E_{\min}=\lfloor2s^3-6b\rfloor,\qquad
 E_{\max}=\lfloor2s^3-6(1-s^2/N^2)b\rfloor .
\]
The counts \(D_i\) and hence these energy bounds are unchanged on reversal, whether or not the colors are exchanged.

## A test on the number of runs

With \(k\ge2\) runs of lengths \(r_i\), each run contributes at least \(r_i^3/4\) to \(E\), by centering the interval of heights at zero. Each of the two ends contributes \(r_i^3\) since it touches height zero. Put weight \(1/2\) on each end and weight 1 on each inner run. Applying Jensen to the length divided by the weight gives
\[
 E\ \ge\ \frac{1}{4}\sum_i w_i(r_i/w_i)^3
 \ \ge\ \frac{(2s)^3}{4(k-1)^2}.
\]
The inequality \(E_{\max}(k-1)^2<2s^3\) rules out a candidate at once.

## Removing the part of the path forced by the endpoint

Suppose a known prefix has \(x\) letters X and \(y\) letters Y. Write \(h=x-y\), \(l=s-x\), \(r=s-y\). Let \(A_0,E_0\) denote its two integrals with the factors 2 and 3 as above. Set
\[
 a=A_0+h|h|,\qquad e=E_0+|h|^3,\qquad t=2\min(l,r).
\]

Consider how much time the remaining path spends at each height. On each open unit interval the density is the number of crossings. The net number of downward crossings equals one on the interval from 0 to \(h\) if \(h\ge0\), and zero off it. Thus one can remove a direct traversal from \(h\) to zero, leaving a nonnegative measure of mass \(t\), equal to twice the occupation measure of all remaining X runs. For \(h<0\) interchange upward and downward crossings and use the remaining Y runs. All remaining heights belong to \([-l,r]\) since \(h+l=r\) and \(h-r=-l\).

The first two moments of this residual measure are \((A-a)/2\) and \((E-e)/3\). Nonnegativity, Cauchy and the chord inequality \(z^2\le hz+lr\) give the necessary conditions
\[
 \begin{split}
 e &\le E_{\max},\\
 3\max(0,|a|-2s)^2 &\le4t(E_{\max}-e),\\
 2(E_{\min}-e)&\le3(2s|h|-ha+2tlr).
 \end{split}
\]
These hold also at \(t=0\).

For \(t>0\) suppose the chosen color has \(m\) runs in the suffix. The variance term lost in Cauchy is at least the sum of the within-run terms. With \(\bar z\) the mean of the residual measure,
\[
 E-e-\frac{3(A-a)^2}{4t}
 =6\int_{\text{chosen runs}}(z-\bar z)^2\,d\tau
 \ge \frac12\sum_i r_i^3
 \ge\frac{t^3}{16m^2}.
\]
This can sharpen the second test for a specified length.

### Two calculations of the prefix integrals

The first calculation adds the changes in \(z^2,z^3\) on an ascending run and their negatives on a descending run. The second uses the numbers \(P,G,M\) of XY, YX and alternating triples in the prefix. They give
\[
 A_0=x^2-y^2+2(P-G),\qquad
 E_0=x^3+y^3-3xy(x+y)+6(xP+yG-M).
\]
For example, appending \(j\) X's adds \(yj\) to \(G\) and \(Pj\) to \(M\), leaving \(P\) unchanged. Substitution and \(P+G=xy\) give the respective changes \((h+j)^2-h^2\) and \((h+j)^3-h^3\). Exchanging X and Y gives the other case.

## A lower bound for triples at fixed area

Let \(I,J\) be the counts of XY and YX in the suffix. The full count of XY equals \(P+xr+I\), and that of YX equals \(G+yl+J\). In particular
\[
  2\max(P+xr,G+yl)\le s^2+s
\]
is necessary. The whole triple count is \(D_3=M+Pl+Gr+xJ+yI+V\), where \(V\) counts alternating triples inside the suffix.

We have
\[
 V\max(l,r)\ge IJ .
\]
For positive \(l,r\), write \(a_j\) for the number of X's before the \(j\)-th Y in the suffix. The XYX count is \(F=\sum_j a_j(l-a_j)\), and the YXY count is \(H=\sum_{i<j}(a_j-a_i)\). Then
\[
 IJ-rF=r\sum a_j^2-I^2=\sum_{i<j}(a_j-a_i)^2\le lH.
\]
This also proves the assertion by inspection if either letter is absent. In the continuous relaxation the bound can be attained by splitting the more numerous color between both ends of a single run of the other color. For positive remaining mass, \(I+J=lr\), so the resulting lower estimate on \(D_3\) is concave as a function of \(I\) and is minimized at one of the endpoints of its allowed interval.

## Exact checks

[suffix.py](suffix.py) visits all 17,576 balanced words through \(s=8\), including the 285,860 choices of a prefix, with the empty and full choices included. It tests the identities, the Jensen bound and the residual inequalities using the actual area and energy of each word. The restriction on the area is applied only to returns. Run at the project root in a fresh PowerShell.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_SUFFIX='8'
$env:BF_SEC='60'
.\lab.cmd Run oeis-a256174
~~~
