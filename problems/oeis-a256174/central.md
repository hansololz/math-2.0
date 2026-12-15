# A restriction from each prime power

Let \(q=p^e\) for a prime \(p\) and \(e>0\). Write \(N=qT\), with \(T\) a positive integer. It need not be coprime to \(q\). Consider a nonempty list of positive runs returning to 1 with the same subtotal \(s\) in both parities and \(s^2+s<N\). Then
\[
 \boxed{s\ \ge\ q+\frac{q}{\gcd(q,1+T^2)}.}
\]
In particular the division displayed here is exact. If the cofactor squared is not \(-1\) modulo \(p\), the lower bound is \(2q\).

## Proof

The claim holds immediately when \(s\ge2q\), so take \(s<2q\). Both endpoints are strictly below \(q\) by the endpoint bounds. A run divisible by \(q\) has to equal \(q\), and at most one can occur in each parity.

For each run \(r\), write \(r/q=j/D\) in lowest terms. Thus \(D=q/\gcd(q,r)\) is a power of \(p\). The return condition says that the product of the matrices
\[
  \begin{pmatrix}j&DT\\DT&0\end{pmatrix}
\]
in reverse time order has zero scalar between \((1,-1)\) and \((1,1)^t\).

Modulo \(p\) all runs except \(q\) are unit multiples of the projection onto the first coordinate. A \(q\) between two such projections has no effect on the projected coordinate, because its top left entry is 1. The scalar could not vanish if every occurrence of \(q\) were isolated. Thus the list has the form \(A,q,q,B\) with both tails nonempty.

Take the smallest \(D\) among all runs in the two tails. All other tail denominators are multiples of \(D\). Projecting modulo \(D\) now reduces the scalar, up to a unit, to the top left entry of the squared central matrix. Hence \(D\mid 1+T^2\). In fact the run attaining \(D\) is divisible by \(q/D\). It adds at least \(q/\gcd(q,1+T^2)\) to a parity already containing \(q\), as claimed.

## Application to the pronic denominator

If \(B=mq\) or \(B+1=mq\), then \(T\equiv\pm m\bmod q\), so the gcd is \(\gcd(q,m^2+1)\). For instance, if \(m=3\) the exceptional bases below subtotal \(2q\) can only be 2 and 5. The elementary bound then becomes \(3q/2\) and \(6q/5\) respectively. Further elimination for these bases requires additional information.

The restriction concerns the lower bound on a possible return. It does not prove the unrestricted conjecture.

The result is **Lean-verified** in [Proof.lean](Proof.lean). The three relevant statements are `CentralPair.central`, `CentralPair.tail_divisor` and `CentralPair.lower`.
