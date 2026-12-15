# One quadratic entry and one linear entry at block boundaries

Exploratory exclusion of an escape mechanism. Suppose each lap goes from (H,L) to (H',L'), where H is quadratic and L linear in a positive integer lap counter, both with positive leading coefficient. Assume some positive fixed gcd word of length n acts first, yielding (U,H'), then a growing linear gcd m outputs L'. Suppose these identities hold on every sufficiently large lap. We check n=1..9. This does not cover arbitrary polynomial escapes.

Write U=aH+bL+e and H'=hH+rL+s from the constant steps. Quadratic coefficients force h=1. D=b-ar is nonzero by invertibility. Reversing the fixed steps uses integral affine maps, so (U,H')=(0,0) gives an integral L=C=(as-e)/D. Since both final entries are divisible by m, the same reversal shows m divides L-C on every lap. The quotient tends to a finite constant and is integral, hence eventually constant c. Thus L=cm+C. Let d be the positive integer change in m on one lap. The new linear term obeys

    c(m+d)+C = m + (1+a)H'/m + D c.

Thus H'=m(Am+B), A=(c-1)/(1+a), B=(cd+C-Dc)/(1+a), c>=2. Comparing H'(m)-H'(m-d)=r(cm+C)+s gives

    R=r(1+a)/2,   d=Rc/(c-1),    Bd-Ad^2=rC+s.

Hence R<d<=2R and c=d/(d-R) is forced.

quadratic.py uses exact fractions to enumerate h=1. The coefficient h is a sum of positive products of reciprocals of word entries. Each entry occurs in a contributing path (use the consecutive bottom states). The same strict monotonicity and limiting test as in neutral.md applies. The run in quadratic.txt gave no candidate. This does not test blocks with several growing gcds.
