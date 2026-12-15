# A denominator bound for the return multiplier

**Lean-verified** in [Proof.lean](Proof.lean) as `TraceBounds.tiny`, `TraceBounds.defect_den` and `TraceBounds.multiplier_divisor`.

Suppose a list of at least four positive runs is balanced with subtotal \(s>0\) in each parity. Suppose its shear action at \(N\ge s(s+1)\) ends at \((L,L)\) when it starts at \((1,1)\). Then
\[
 0 < F=\frac{N^2(L-1)^2}{L}-s^2 < \frac1{12}.
\]
In particular the reduced denominator of \(F\) is at least 13. If \(L=u/v\) with positive integers \(u,v\) and \(uv\mid kN^2\) for a positive integer \(k\), then \(k\ge13\). Indeed \(kF\) is a positive integer. These statements do not require \(N\) to be pronic.

For a shorter return in the original problem, balance and \(s<B\) give the required inequality on \(N=B(B+1)\). The two- and three-run obstructions in [finite.md](finite.md) leave at least four runs. In the notation \(L=\prod_{p\mid N}p^{n_p}\) of that file, the following arithmetic consequence is immediate from the theorem by taking the least possible \(k\) in lowest terms.
\[
 \prod_{p^e\parallel N}p^{\max(0,|n_p|-2e)}\ \ge\ 13.
\]
Thus some exponent has absolute value greater than twice the corresponding exponent in \(N\). This last interpretation uses the elementary prime factorization argument outside the Lean statements.

## Strict positivity

When a run of size \(r\) is added to the front of the stored list, put \(t=r/N\). The shear representation swaps axes and adds a multiple of one to the other. Track a matrix with row sums equal to the two coordinates, starting with the identity, updated by
\[
 \begin{pmatrix}a&b\\c&d\end{pmatrix}
 \longmapsto
 \begin{pmatrix}d+tb&c+ta\\b&a\end{pmatrix}.
\]
It has determinant one throughout. Write \(i,j\) for the two running subtotals, which update to \(j+r,i\). By induction \(a,d\ge1\), \(Nb\ge i\), \(Nc\ge j\). The quantity \(N^2(a+d-2)-ij\) increases by \(r(Nb-i)\). After one run \(b>0\), after two \(a>1\), after three \(Nb>i\). Thus after four the quantity is strictly positive. At a return the row sums and determinant yield \(L(a+d-2)=(L-1)^2\).

## Upper bound

For coordinates \(x,y\) write \(R=\sqrt{(x^2+y^2)/2}\). For \(0<u\le v\) set \(z(u,v)=(v-u)/(v+u)\) and put \(f(z)=3z+z^3\). The change in radius from \(u\) to \(v\) under \(x'=x+ty\) satisfies \(v^2-u^2\le tuv\), by
\[
 (x^2+y^2)(x'^2+y^2)-y^2(x+x')^2=(xx'-y^2)^2.
\]
Hence \(4z/(1-z^2)\le t\) and \(4f(z)\le3t\).

Successive changes compose by \(a\oplus b=(a+b)/(1+ab)\). For \(0\le a,b<1\), \(f(a\oplus b)\le f(a)+f(b)\). After multiplying the difference by \((1+ab)^3\) it is
\[
 ab(a+b)\big(a^4b^2+a^3b(3-b^2)+a^2b^4+3a^2+3ab^3+3ab+3b^2\big).
\]
The total shear parameter is \(2s/N\), so \(2N f(q)\le 3s\) at \(q=(L-1)/(L+1)\). Now \(2(s+1)q\le1\) and
\[
 (1-q^2)(F+s^2)=(2Nq)^2,\qquad
 (2Nq)^2(1+2q^2/3)\le s^2.
\]
Elimination gives \(3(1-q^2)F\le s^2q^2(1+2q^2)\). Since \(4s^2q^2\le1\) and \((4s^2+3)q^2<1\), this implies \(12F<1\).

The bound is independent of the [interior displacement bound](rounding.md), which applies to cuts in a minimal word.

## Length-dependent growth

**Lean-verified** in [Proof.lean](Proof.lean) as `TraceBounds.length_growth`. Let \(N>0\) and take a nonempty list of \(k\) runs with totals \((s,s)\) and shear output \((L,L)\) from the unit pair. Put \(q=(L-1)/(L+1)\). Then
\[
 \boxed{2N\big(k^2(3q+q^3)+2q^3\big)\le 3sk^2.}
\]
The runs can be zero and the theorem needs no size hypothesis on \(s\).

In the notation above a single radial step \(z\) costs at least \(4(z+z^3)\) in shear parameter \(t\), since \(t\ge4z/(1-z^2)\). Thus \(3t\ge4f(z)+8z^3\). Across all runs, \(\sum f(z)\ge f(q)\) and \(\sum z\ge q\), because the denominator in the composition formula is at least one. Hence \(k^2\sum z^3\ge q^3\) by Jensen. Sum the costs using \(\sum t=2s/N\).

The Lean proof takes the tangent line \(z^3\ge3c^2 z-2c^3\), with difference \((z-c)^2(z+2c)\), through the whole induction and sets \(c=q/k\) at the end. For the candidate multipliers of [the bounded search](bounded.md) at \(B=22550,30855\), respectively, even \(k=12\) violates this growth bound.
