# Two interior blocks at the prime 5

This is a computational proof candidate for a subcase of [the cofactor-three argument](three-power.md). It does not settle the single-block subcase.

Write \(q=5^e\), \(B=3q\) or \(B+1=3q\). As in the earlier argument let \(N=qT\), \(T=3(3q+\epsilon)\), \(\epsilon=1\) or \(-1\) respectively. In the list written in reverse chronological order let \(r_i/q=j_i/D_i\) in lowest terms. Use the matrix
\[
 A(j,D)=\begin{pmatrix}j&DT\\DT&0\end{pmatrix}
\]
between the outer row \((1,-1)\) and column \((1,1)^t\). The scalar must vanish. A high position has \(D=1\), a light one \(5\mid D\). Every light has \(5\nmid j\).

For the positive sign the small high-block table at 5 has just three possibilities. The left block \(12\) has \(a-c=5\), the interior block \(121\) has \(a=20\), and the interior block \(11\) has \(a=10\), with the entries evaluated at \(T=3\). For the negative sign exchange the ends and reverse each string. This follows by checking every string with weight at most two on each parity, applying the boundary pair test in three-power.md, and testing the indicated entries modulo 5. The all-high case contradicts \(3\mid T\mid\prod j_i\). Since the total high weight is at most four, two disjoint vanishing blocks can only be two interior copies of \(11\). They have used the full allowance on each parity. Therefore the list in the double case has the form
\[
       X (q,q) Y (q,q) Z ,
\]
where each of \(X,Y,Z\) consists of one or more lights. The first and last parts are nonempty because neither \(11\) at the boundary is vanishing. If \(Y\) is empty, the maximal block \(1111\) has top left 109, a unit, so that situation cannot account for a return here.

## Four unknown ends

Keep one exposed interval containing each copy of \(11\). For the left interval let \(M\) be its matrix product. For the right one let \(K\) be the matrix product read backwards. All individual digit matrices are symmetric, so in the scalar equation the second interval is represented by \(K^t\). A finished exterior is absorbed into its matrix by multiplying on the left by its boundary row and padding with a zero second row.

For each exterior light segment take its vector and divide by its unit first coordinate over the 5-adic integers. The result has the form \((1,x)\) with \(x\) divisible by the denominator of the light next to the exposed interval. For the intervening segment divide its product by its unit top left. With first and last denominator bounds \(D,E\), the result has the form
\[
 G=\begin{pmatrix}1&E\beta\\ D\alpha&DE\gamma\end{pmatrix}.
\]
Indeed the bottom row is divisible by the first denominator, and the right column by the last. Their intersection is divisible by the product since the two factors are distinct for a segment of length at least two. For one digit the bottom right is zero. All omitted factors in these divisions are units because the product of lights is a nonzero multiple of \(\mathrm{diag}(1,0)\) modulo 5.

Call the four successive bounds in reading order \(L,D,E,R\). An exterior bound can be zero for a finished exterior. The scalar is
\[
     (1,x)M G K^t(1,y)^t,\qquad L\mid x,\ R\mid y .
\]
For a subset \(S\) of the four ends with indicator tuple \((i,j,k,l)\) write \(C_S=M_{ij}K_{lk}\) with zero-based indices. Write \(b_S\) for the product of the bounds in \(S\). In particular \(a=C_\varnothing=M_{00}K_{00}\). The condition used in the search, with precision \(P\) a power of 5, is
\[
     \gcd(P,\{b_SC_S:S\ne\varnothing\})\mid a .
\]
This uses only divisibility. No independence of the entries of \(G\) is assumed. When the intervening segment has been filled there are just two ends and the four coefficients are the entries of one matrix.

## Exposing a digit

Choose any active end \(i\) with bound \(F\) on its denominator. All bounds are powers of 5. There are two cases. Either increase the bound to \(5F\) or expose a digit of exact denominator \(F\). Its numerator \(j\) satisfies
\[
 ja+FT C_{\{i\}}\equiv0\pmod{
 \gcd\!\left(P,Fa,\{b_SC_S:S\ne\varnothing,\ S\ne\{i\}\}\right)} .
\]
For an extension that leaves this segment nonempty, the coefficients indexed by \(S,S\cup\{i\}\) for \(i\notin S\) become
\((jC_S+FT C_{S\cup\{i\}},FT C_S)\).
Thus every term other than the new constant is divisible by this modulus. For a closing exterior digit the additional constant is \(\pm FT a\). For the last digit between intervals, also require \(F\) at least the bound on the other end \(i'\) of this segment. The constant is then \(ja+FT(C_{\{i\}}+C_{\{i'\}})\), and the additional term and all nonconstant terms are again divisible by the modulus. This follows by inserting the one-digit matrix directly. Hence the progression test covers every choice of closure.

Enumerate all positive numerators coprime to 5 in this congruence up to the available length. When the segment continues, reset just the selected bound to 5. Closing the interior replaces the two matrices by the product with the new digit in between, and keeps both exterior bounds. The second implementation instead contracts the two interior indices of the coefficient array. Closing an exterior absorbs its row as above. Any boundary can be chosen, so the two implementations can break ties differently.

## Length and pair tests

The grid sizes, signed values of \(T\), terminal numerator bound and individual pair tests are as in [three-power.md](three-power.md). When testing a finite exponent use its exact grid and exact \(T\). In a limiting row use grid \(g=5^h=P\), which represents all \(e\ge h\), and \(T=3\epsilon\) modulo \(P\). Only expose denominators at most \(g\), since an unknown entry attached to a larger denominator vanishes at this precision. An unresolved constant divisible by \(P\) is a precision failure. If all active bounds exceed the grid, the gcd condition fails or this precision guard fires.

Count the known digits plus one per nonempty unexposed segment in the lower bound on the number of runs. The two known intervals can be separated by an even or odd number of digits. Test both parities, ignoring the actual contributions of the gap to the two mixed pair counts and the two parity sums. This gives lower bounds because all lengths are positive. Prefix and suffix tests only use the contiguous portion known all the way to that endpoint. After joining, the usual tests for one interval apply. A completed list must meet the exact balance, scalar congruence and numerator-product conditions, or is discarded.

[double.py](double.py) keeps two matrices and incrementally updates parity sums and pair counts. [tensor.py](tensor.py) works with a coefficient array and recomputes counts from the exposed lists. The latter checks 576 contractions against direct scalar multiplication, including single-light gaps and exposure from each direction.
