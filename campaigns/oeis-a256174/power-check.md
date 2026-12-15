# Four runs with a cofactor at most 100

**Claim.** Suppose either \(B\) or \(B+1\) equals \(m p^e\) with \(1\le m\le100\), \(p\) prime and \(e\ge1\). No nonempty list of at most four positive runs with equal parity sums \(s<B\) returns to 1 at \(N=B(B+1)\). In particular the extra restrictions on \(B\) in **ShortReturn** are unnecessary on this family. This result concerns at most four runs. It says nothing by itself about longer lists.

The argument uses a finite computation. The [discovery script](pairpower.py) and [independent checker](verify_power.py) generate the large cases by different algorithms. To run the latter on the test machine, set the CPU affinity in a fresh PowerShell at the project root, then use the native launcher.

~~~powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_VERIFY_POWER='100'
$env:BF_SEC='120'
.\lab.cmd Run oeis-a256174
~~~

The verifier requires assertions and integer arithmetic. Require exit code zero and the final line covering 1 through 100. The calculation does not need a list of primes, prior results files or any network access.

## Scale out a common power

Use the lemmas **small_return**, **endpoint_bounds**, **Four.common_limit** and **Projection.threshold** in [Proof.lean](Proof.lean). These reductions have Lean proofs. This finite check is separate. In the reverse-time list order used in Proof.lean the four runs must be
\([a,x,y,b]=[s-y,x,y,s-x]\), with \(a,b\le s/2\). Write \(U=xy,\ V=ab,\ d=x-y,\ E=2U-s^2\). The exact equation is
\[
 E N^2= U(dN+V).
\]
The restriction \(0<V<N\) and \(U<N\) give \(0<|E|<s\) and \(d\ne0\). Indeed \(d=0\) would put the integer \(E\) strictly between zero and one. Thus \(2U<s^2+s<N\), and \(2|E|<|d|+1\), so \(2|E|\le|d|\).

Increase \(e\) if necessary to absorb all factors of \(p\) in \(m\), which only decreases \(m\). Write \(q=p^e\). Set \(g=\gcd(q,a,x,y,b)\) and \(D=q/g\). Divide all four entries, \(s\) and \(N\) by \(g\), preserving the homogeneous equation. Add primes to the notation for the scaled quantities. We still have \(2|E'|\le |d'|\) since \(E=g^2E'\), \(d=gd'\). Also \(s'<mD\). By **Four.common_limit**, \(13Ng^2<s^3\). This implies \(13g^2<B\le mq\), so \(13g<mD\).

If \(B=mq\), take \(n=N/g\). If \(B+1=mq\), reverse the scaled list and take \(n=-N/g\). This changes the sign of \(d'\) along with \(n\), preserving the equation and all size conditions. In both cases, with \(L=mD\),
\[
 n=L(1\pm gL),\qquad T=n/D\equiv m\bmod D .
\]

### Small subtotals

When \(s'\le20000\) it suffices to allow either sign of \(n\), and sort the inner runs so \(x'>y'\). For each possible \(x'\) from \(\lceil s'/2\rceil\) to \(s'-1\), the only possible \(y'\) is the nearest integer to \(s'^2/(2x')\), since \(2|2x'y'-s'^2|\le x'-y'<x'\). Test the lower bound \(2y'\ge s'\) and this inequality. A solution forces
\[
 U'(U'd'^2+4E'V')
\]
to be an integer square by the quadratic formula in \(n\). The function **small** exhausts these tests, even for lists with a common factor. It also checks a known positive square outside the thin band.

## Large subtotals

Now \(D>20000/m\ge2m\). At position \(i=0,1,2,3\) write the scaled run divided by \(D\) in lowest terms \(u_i/d_i\). All \(d_i\) are powers of \(p\) dividing \(D\). The maximum \(D\) occurs at least twice. At least one scaled run is prime to \(p\), and the alternating sum zero modulo \(p\) precludes exactly one.

Multiplying the four matrices
\[
 A_i=\begin{pmatrix}u_i&d_i T\\d_i T&0\end{pmatrix}
 \quad\text{gives}\quad (1,-1)A_0 A_1 A_2 A_3 (1,1)^t=0 .
\]
This follows by clearing denominators in the four-run equation. Each matrix is a nonzero scalar times \(\left(\begin{smallmatrix}r'_i/n&1\\1&0\end{smallmatrix}\right)\). The polynomial identity works for either sign without evaluating any intermediate rational reciprocal.

At a threshold \(H\mid D\), \(H>1\), every position with \(H\mid d_i\) can be replaced modulo \(H\) by \(\operatorname{diag}(1,0)\) after cancelling a unit. Taking the smallest denominator as threshold shows it must be one. If there were only one position below \(D\), the reduction modulo \(D\) would give
\(D\mid u_i+\sigma_i m\), where \(\sigma=(-1,0,0,1)\).
This is impossible since \(0<u_i<m\) for denominator one and \(2u_i<m\) at an endpoint. Therefore the two lower positions \(i,j\) have denominators 1 and \(J<D\).


Put \(u=u_i, v=u_j, A=u+\sigma_i m\). We have \(u<m,\ v<mJ\), with either upper limit halved at an endpoint. Reducing modulo \(D\) gives
\[
 D\ \bigm|\ R=A(v+\sigma_j mJ)+\mathbf1_{\{|i-j|=1\}}Jm^2 .
\]
For separated positions this is the product of the two singleton expressions. For adjacent positions the extra term comes from the off-diagonal product. In every case \(0<|R|<3m^2J\). For a potentially negative product with adjacency the pair must use position 0 and its neighbor. Then the absolute value of that product is strictly below \(Jm^2\), so cancellation is impossible.

* If \(J=1\), try \(i<j\) in all six ways and all allowed numerators. The checker evaluates the projected matrix product and uses a sieve listing every dividing prime power of each nonzero integer up to \(3m^2\).
* If \(J>1\), reduction modulo \(J\) gives \(J\mid A\). Since \(p\nmid v\), separation would force \(D\mid A\), impossible. For each dividing prime power \(J\) of \(|A|\), write \(D=Jk\) with \(k\) a positive power of the same prime. Then \(k<3m^2\) and
\[
  (A/J)(v+\sigma_j mJ)\equiv -m^2\bmod k .
\]
As \(p\nmid m\), a solution requires \(p\nmid A/J\). Try every \(k\) in the bounds with \(mD>20000\), and enumerate the entire resulting progression for \(v\). In contrast, the discovery script loops over \(v\) and tests divisibility of \(R\) by successive powers.

The two fixed scaled runs are \(uD,vD/J\). If their positions have the same parity their sum must already lie in \((20000,L)\). Try every power \(g=p^z\), including 1, with \(13g<L\), and both signs for \(n\). Balance makes the other two runs affine functions of a single integer. Take one of the two missing runs as the parameter. The cleared equation has degree at most two in that parameter. At most two factors in the fourfold product vary, and in the term \(x'y'(x'-y')\), if both inner entries vary their difference is fixed. Three evaluations therefore suffice for exact interpolation. The checker tests all linear, constant and quadratic cases for any integer root using the discriminant, integer square root and divisibility, even allowing nonpositive parameters. It also recovers 24 known roots outside the target range.

## Result

The 2026-12-14 independent run found no square among 8,705,162 small-subtotal discriminants. For the large subtotals it generated 1,717,540 pairs, with maximum \(D=3,307,949\), then checked 20,169,670 quadratic equations with no integer root. These counts match the separate discovery calculation for the large cases. The [campaign log](log.md) records earlier small-subtotal tests and runtime details.
