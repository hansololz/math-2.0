# Effective finiteness for A351871

For every positive p there are only finitely many positive integral states returning after p steps, and they are effectively enumerable. No parity restriction is needed. This is a partial result. It neither excludes arbitrarily long odd cycles nor bounds transient orbits.

## A uniform gap

Use cyclic indices starting at 0. Write g_i=gcd(x_i,x_{i+1}), M=max g_i and T=max x_i. The one-step linear part is

    A_i = [[0,1],[1/g_i,1/g_i]]

and the additive column is (0,g_i). Write P=A_{p-1}...A_0. The initial vector u satisfies u=P u+h for a nonnegative h with positive last coordinate. For p>=2 both coordinates of h are positive. In the norm max |z_j|/u_j the matrix P then has norm <1 by row sums after diagonal scaling. For p=1 use P^2 instead, since h+P h is positive. Thus det(I-P)>0 (both real eigenvalues have modulus below one, or take the conjugate pair).

Set r_i=1/g_i. Then

    det(I-P) = 1 - H(r),    H = trace(P) - (-1)^p product r_i.

H is multilinear with nonnegative integer coefficients. In even length the all-bottom path in the trace cancels the subtracted monomial. The sum of coefficients is at most K=2^(p+2), by evaluating at all ones and bounding each row sum by 2^p.

Sort denominators by size without changing their positions in the polynomial. Start with S=1, the product of those already processed. If the next denominator t exceeds 2 K S, set all unprocessed reciprocals to zero. The remaining H is <1 and has denominator dividing S, so is at most 1-1/S. The removed part is at most K/t. Hence det(I-P) >= 1/(2S). Otherwise process t and replace S by S t <= 2 K S^2. If all are processed the same gap follows directly by integrality. In particular with

    R=(2K)^(2^p-1)

we have det(I-P) >= 1/(2R). Each entry of P is at most 2^p and h has sup norm at most (2^p-1) M. Apply the two-by-two inverse formula to I-P, rotating the starting point as needed, to obtain

    T <= C M,    C=2 R (1+2^(p+1)) 2^p.

## Bounding the largest gcd

Rotate so g_0=M. The starting pair is (X M,Y M) with positive integers X,Y <= C. Track each pair in the form

    x=(A M+U)/Q,   y=(B M+V)/Q

with A,B,Q positive integral, U,V nonnegative integral, all bounded by L (initially C, U=V=0, Q=1). These expressions need only hold at the actual M. Let g=gcd(x,y).

* If AV differs from BU then g divides AV-BU by taking Q(Ay-Bx). In particular g<=L^2. For (y,g+(x+y)/g) use coefficients (gB,A+B,gV,U+V+Q g^2,gQ) in order A,B,U,V,Q.
* If AV=BU then x:y=A:B. Put d=gcd(A,B). The reduced ratio gives g=dx/A and (x+y)/g=(A+B)/d. Use coefficients (AB,dA,AV,dU+A Q ((A+B)/d),A Q).

Thus replacing L by 4 L^5 always suffices. In both branches the second intercept is strictly positive, even when both old intercepts vanish. After p steps the second term has returned to Y M, so

    (Y Q-B) M=V>0.

The factor on the left is a positive integer. Hence M<=L_p where L_0=C and L_{i+1}=4 L_i^5. This proves T<=C L_p. Testing ordered pairs up to this explicit bound decides existence at each fixed period, though the estimate is far too large for practical search.

The mechanism also gives a way to replace the large numerical bound by finite branching. At nonzero determinant branch only over divisors, at zero determinant use the unique update, and at closure solve the linear equation and replay the actual recurrence. The number of initial ratios remains a bottleneck.

## Alternative qualitative proof via Dickson's lemma

The companion Lean file treats the existence of a bound for each positive p without evaluating C or L above. Here is the idea.

Rotate each period-p orbit so that the gcd at position zero is its largest, written M. If no common bound on heights exists, take a sequence of such rotated orbits indexed by n with some entry greater than n. Apply Dickson's lemma to their p-component gcd vectors to pass to a subsequence in which gcds are nondecreasing coordinate by coordinate. Call the first orbit b and a general later orbit a. Write R=max a_i/b_i, attained at position j+2. If the respective gcds at j are g,h then g>=h. Thus

    R b_(j+2) <= g + R (b_j+b_(j+1))/g <= g + R (b_(j+2)-h).

Consequently R<=g/h<=M. In particular the reduced pair X=a_0/M and Y=a_1/M has both entries bounded by the maximum of the one fixed reference orbit b.

For any fixed X,Y only bounded M can return after p steps. Indeed the affine calculation in the second half above gives only finitely many choices at each step: either the nonzero fixed determinant bounds the gcd or a proportional update is forced. Return of the second coordinate leaves a positive intercept and hence at most one M for each history. The argument in Lean uses common bounds inductively for finitely many cases. Therefore M is bounded independently of the subsequence index, contradicting the unbounded heights. Rotate back to get the assertion for all cycles. The rotation need not be unique.
