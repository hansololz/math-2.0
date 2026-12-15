# Reconstructing missing runs

The two results here are **Lean-verified** in [Proof.lean](Proof.lean) as `Cut.cross` and `Bridge.recover`. They give necessary conditions for a short return. Neither excludes all such returns.

## An integer identity at every cut

Write a run in the form
\[
 A(r)(x,y)=(y+rx/N,x).
\]
Start at \((1,1)\) and apply \(r_1,\ldots,r_k\) in chronological order. Suppose the result is \((L,L)\), with \(L=u/v>0\) in lowest terms. Write \(x_j\) for the first coordinate at step \(j\), and \(W_j=N^jx_j\). Then
\[
 W_0=1,\qquad W_1=N+r_1,\qquad
 W_j=N^2W_{j-2}+r_j W_{j-1}\quad (2\le j\le k).
\]
For \(0\le j<k\), take \(m=k-j-1\). Undo the last \(m\) steps starting from \((1,1)\). Apply the maps \((x,y)\mapsto(Ny,Nx-r_i y)\) in order \(i=k,k-1,\ldots,j+2\), each being \(N\) times the inverse. Let \(Z_m\) be the final second coordinate. The cut identity is
\[
 \boxed{v W_j N^m=u Z_m N^j.}
\]
The reason the exponent is \(m\) is that the next step leaves the observed coordinate intact, as \(y_{j+1}=x_j\). Undoing from the unit pair instead of \((L,L)\) scales the answer by \(1/L\). All quantities in the box are integers. The theorem in Lean uses the split list `ls ++ r :: rs` in reverse time order, where \(j\) is the length of the performed suffix `rs` and \(m\) the length of `ls`.

### Arithmetic consequences

For each \(p^e\parallel N\) let \(t_p\) be the exponent of \(p\) in \(L\). Thus
\[
 D_j=\prod_{p^e\parallel N} p^{\max(0,t_p+(2j+1-k)e)}\mid W_j.
\]
The same test applies to reversed, negated runs with \(L\) replaced by \(1/L\). Indeed a swap conjugates the inverse of \(A(r)\) to \(A(-r)\), and both boundary vectors are unchanged by the swap. These consequences follow from the cross-product formula by integer divisibility and matrix algebra.

For \(j\ge2\) solve the single congruence \(r_j W_{j-1}\equiv-N^2W_{j-2}\pmod{D_j}\). The gcd with the coefficient must divide the constant. Cancel it and invert the reduced coefficient to get the whole progression. For the first run use \(N+r_1\equiv0\bmod D_1\). In the reverse test the signs of the digits change.

Since the exponents in \(D_j\) increase by at most \(2e\) per step, \(d_j=D_j/D_{j-1}\) divides \(N^2\). Let \(I_j=W_j/D_j\). Then
\[
 I_0=1,\qquad d_1I_1=N+r_1,\qquad
 d_jI_j=(N^2/d_{j-1})I_{j-2}+r_jI_{j-1}.
\]
These alternative coordinates simplify the [bounded-length search](bounded.md).

## Four unknown consecutive runs

Suppose the whole list is balanced with both subtotals \(s\), returns to 1, and \(s^2<N\). Consider four consecutive runs \(a,b,c,d\) in chronological order with \(b,c>0\). Move swaps through the product to view them as alternating additions to coordinates X, Y, X, Y. Suppose we know the input \((x,y)\), output \((u,v)\), initial count difference \(h\) measured as Y minus X, and sums \(P=a+c,\ Q=b+d\). Then **all four runs are uniquely determined**.

In the Lean statement the coordinates are in this order by taking the second component of the stored vector first at both ends of the block. The variables \(u,v\) here are the coordinates themselves, independent of the numerator and denominator notation in the cut identity.

Let \(A=x+ay/N,\ B=y+bA/N\). Then \(u=A+cB/N,\ v=B+du/N\). Define
\[
 T=N(u-x)-Py=\frac{bcA}{N},\qquad
 R=Qu-N(v-y)=\frac{bcB}{N}.
\]
The ratio after two runs in the stored convention is \(B/A=R/T\). By [prefix rounding](rounding.md), \(N(R/T-1)\) differs by less than \(1/4\) from the integer \(h+b-a\). Therefore the following sum is known.
\[
 m=b+c=P-h+\left\lfloor N(R/T-1)+\tfrac12\right\rfloor .
\]
Further, \(Tu b+Ry c=N(Ru-Ty)\) by substitution.

If \(Tu=Ry\), then \(Au=By\). This implies \(b+c=N(B/A-A/B)\), making \(4N^2+(b+c)^2=N^2(B/A+A/B)^2\) an integer square. Yet \(0<b+c\le2s\), so this number is strictly between \((2N)^2\) and \((2N+1)^2\). This contradiction removes the only singular case. Consequently
\[
 b=\frac{N(Ru-Ty)-Rym}{Tu-Ry},\qquad c=m-b,\qquad a=P-c,\qquad d=Q-b.
\]
For arbitrary input data this formula need not give positive integers or a return. Recheck any proposed solution against the original fold.
