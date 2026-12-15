# A square in an adjacent product

**Lean-verified** in [Proof.lean](Proof.lean) as `Adjacent.square_edge`, `Adjacent.power_hits` and `Adjacent.two_powers`.

## Any return

Write the run list in the reverse chronological order used by the right fold. For \(N>0\), suppose
\[
   [l,\ x_1,\ldots,x_m,\ r]
\]
returns to 1. For **each** \(q=p^e\mid N\) with \(p\) prime, at least one product of two consecutive entries of
\[
  [l-N,\ x_1,\ldots,x_m,\ r+N]
\]
is divisible by \(q^2\). The pair may depend on \(p\). This does not require balance or a bound on the total number of additions. A list of two entries is included.

Write \(R_1,\ldots,R_k\) for the adjusted entries. Set \(C_{k+1}=1,\ C_k=R_k\), then \(C_i=R_i C_{i+1}+N^2 C_{i+2}\) backwards. The return implies \(C_1=0\). Indeed the unadjusted suffix starting at \(i\ge2\) has value \(C_i/(NC_{i+1})\), with positive numerator and denominator. Applying the last operation to the suffix at 2 gives the assertion.

If the conclusion fails, all \(R_i\) are nonzero. The ratio \(N^2/(R_iR_{i+1})\) has numerator divisible by \(p\) and denominator prime to \(p\) after cancellation. Put \(u_i=C_i/(R_i C_{i+1})\). Starting with \(u_k=1\), the recurrence yields
\[
 u_i=1+\frac{N^2}{R_iR_{i+1}}\frac1{u_{i+1}}.
\]
Inductively every ratio is defined and equals 1 modulo \(p\), contradicting \(C_1=0\). In Lean the lemma `ratio` uses integer cross-products, keeping the numerator and denominator prime to \(p\).

## When both entries are multiples

Now take \(N=B(B+1)\), a positive balanced return with subtotal \(0<s<B\), and \(q=p^e\mid N,\ e\ge1\). If
\[
   2pq>3B+1,
\]
then two adjacent runs are multiples of \(q\). The unadjusted interior digits are less than \(B\), so none is divisible by \(pq\). At either endpoint the adjustment is \(N+z\) up to sign with \(|2z|<B\) by the endpoint bound. If \(q\mid B\), reduce modulo \(pq\) by subtracting \(B^2\), leaving \(B+z\). If \(q\mid B+1\), use \((B+1)^2\) instead, leaving \(B+1-z\) after changing sign. Both are positive and strictly smaller than \(pq\). Thus no entry carries more than \(e\) factors of \(p\). In the adjacent product divisible by \(q^2\), both entries must carry exactly \(e\), and the endpoint adjustments are multiples of \(q\).

## At most four runs

Suppose two such powers \(P=p^e,Q=q^f\) exist with distinct prime bases. Then \(P Q>B\), since \(P^2,Q^2>(3B+1)/2\). A hypothetical short list reduces to \([l,x,y,r]\) with \(l+y=x+r=s\) and \(h=x-l=y-r>0\) by the four-run spread bound. Each power divides one of the middle entries. Neither can divide both, since this would give an entry divisible by \(PQ\). Therefore each adjacent pair of multiples is an outer pair and both powers divide \(h\), impossible as \(0<h<B\). This excludes the short list, leaving the longer-list case separate.
