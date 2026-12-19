# A product bound using reduced consecutive ratios

Let \(A\) denote [A211384](problem.md). For \(d\ge3\) write
\[
   c(d)=\gcd(A(d),A(d-1)),\qquad b(d)=A(d)/c(d).
\]
Thus \(b(d)\) is the numerator of \(A(d)/A(d-1)\) in lowest terms.
Suppose \(A(N)=r^t\) for a prime \(r\). For any \(m\ge1,\ d\ge3\)
with \(md\mid N\),
\[
                   \boxed{A(m)b(d)\mid A(md).}                 \tag{1}
\]
In particular no jump is required at \(N\), \(md\) or \(d\).
The earlier [product inequality](product.md) concerns a unit step at
the factor removed. A unit step implies \(c(d)=1\), which also
allows larger steps coprime to the new term.

## Proof

Every term at a divisor of \(N\) is a power of \(r\), including
the zeroth power at 1. Write \(A(d)=r^j,\ j\ge1\).
The proper divisor terms divide \(r^{j-1}\) by strict increase and
index divisibility. The least-multiple rule bounds the step at \(d\)
by their LCM. Consequently
\[
         A(d)-A(d-1)\le r^{j-1}\le A(d)/2 .
\]
This is the only use of minimality. It is important that \(d=2\)
is excluded. The initial value \(A(2)=3\) exceeds \(2A(1)\).

Now set \(g=\gcd(A(m),A(d-1))\). Both terms in the gcd divide
\(A(m(d-1))\). Thus
\[
  A(m)A(d)\le 2 A(m)A(d-1)
     \le 2g A(m(d-1)) < 2g A(md).
\]
The two positive integers \(A(m)A(d)\) and \(gA(md)\) are powers
of \(r\), so the first divides the second. Indeed a larger power
would be at least twice the smaller. Also \(g\) is a power of \(r\)
and \(g\le A(d-1)<A(d)\), so \(g\mid c(d)\). Cancel \(c(d)\) to
obtain (1). The intermediate assertion with \(g\) is slightly
stronger when \(A(m)<c(d)\).

## Repeated factors and arbitrary groupings

For any finite list \(d_1,\ldots,d_k\ge3\) with
\(m\prod_i d_i\mid N\), iteration gives
\[
 A(m)\prod_i b(d_i)\mid A\left(m\prod_i d_i\right)\mid A(N).
\]
Factors may repeat and need not be pairwise coprime. In exponent
notation put \(A(d)=r^{j_d},\ c(d)=r^{u_d}\) on these divisors.
For \(k\ge1\), taking each \(d_i\) in turn as the starting factor
gives
\[
                 t\ge \max_i u_{d_i}+\sum_i(j_{d_i}-u_{d_i}).
\]
This uses the assertion with starting factor \(d_i\) and the rest
of the list, dropping the original \(m\). In particular
\(t\ge j_d+(k-1)(j_d-u_d)\) for \(d^k\mid N\).
At odd prime indices \(u_d=0\), recovering the sum over prime
factors counted with multiplicity.

The [Lean audit](lean-audit.md#pure_half) verifies the bound by twice
the predecessor, (1) and the arbitrary list version by clearing
the positive denominators. The exponent reformulation is informal.
The argument is self-reviewed. When the power is 2 the strict
inequality before rounding matters. The proof uses \(m>0\) for
this step, permits \(m=1\), and works unchanged for a proper
divisor of \(N\). These statements constrain exponents but do
not preclude a jump at a mixed index.
