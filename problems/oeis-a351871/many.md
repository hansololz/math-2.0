# Many long Fibonacci stretches

Research draft for A351871, 13 December 2026. All logs natural. No priority claim.

## Statement

Let C(N) count ordered positive pairs x,y<=N such that the gcd is 1 at each of the first H=floor(N^(1/10)) states, starting with (x,y). Write h_p for the order modulo p of the Fibonacci matrix T(u,v)=(v,u+v), and put

    V(z) = product_(p<=z) (1-h_p/p^2).

There are absolute positive constants bounding C(N)/(N^2 V(N)) above and below for all sufficiently large N. In particular

    C(N) >> N^2 / (log N)^(3/2).

Every such pair is odd for large N. Its orbit has grown to at least 2^floor(H/2) in maximum by step H. There are at least a constant times the stated lower bound even if one insists on disjoint initial stretches in the ordered state space.

The estimate does not give any individual infinite stretch. It applies at a polynomial time in the initial height, much longer than logarithmic time. The following elementary argument uses an upper and lower combinatorial sieve.

## Local factors

Until the first nonunit step the shifted pair (x+1,y+1) evolves by T. At time j a common prime p is equivalent in this hypothetical evolution to

    (x+1,y+1) = T^(-j)(1,1) mod p.

The orbit length equals h_p because (1,1) and T(1,1) are a unimodular basis. Thus at most h_p residue pairs have to be removed for p, and all h_p are removed once H>=h_p. We have h_p<p^2 because zero is missed. For p=2 the orbit consists of all nonzero pairs, hence the oddness claim. For odd p different from 5 the two roots of t^2-t-1 are distinct. In the split case h_p divides p-1. In the inert case the p-power interchanges the two roots, whose product is -1, so h_p divides 2(p+1).

We give the elementary prime estimates needed below. Write theta(x)=sum_(p<=x) log p. The fact that every prime between n and 2n divides binomial(2n,n), with dyadic summation, gives theta(x)=O(x). Thus also pi(x)=O(x/log x), by separating primes <=sqrt(x). In log(floor(x)!) the terms from higher prime powers are O(x), since sum_p log p/(p(p-1)) converges. The first-power floor errors are O(theta(x)). Integral comparison for log(floor(x)!) thus gives

    sum_(p<=x) (log p)/p = log x + O(1).

Partial summation yields sum_(p<=x) 1/p = log log x + C + O(1/log x), since the integrated error has convergent tail O(1/log x).

Let chi be the quadratic character mod 5. By quadratic reciprocity it equals the split sign (+1 split, -1 inert). We need only sum_(p<=x) chi(p)/p = O(1). Indeed at s=1+1/log x the series sum chi(n)n^(-s) tends to a positive limit as x increases. Convergence is uniform for s>=1 by bounded partial sums. At 1 group in blocks of length 5, with each block positive by strict convexity of 1/t. Taking logs of the absolutely convergent Euler product at s>1 shows sum_p chi(p)p^(-s)=O(1), with prime powers absolutely bounded. Replacing p^(-s) by 1/p below x costs O(1) by the log-weighted estimate. The tail above x costs O(1) by pi(t)=O(t/log t) and partial summation, substituting u=log t/log x into the resulting integral.

Consequently, with w_p=h_p/p^2,

    sum_(p<=x) w_p <= (3/2) log log x + O(1),

since w_p <= (3-chi(p))/(2p)+2/p^2 away from 2 and 5. The quadratic errors in log(1-w_p) are summable. Hence V(x) >> (log x)^(-3/2). Also V(x^a) is comparable to V(x) for each fixed a in (0,1), by the ordinary reciprocal prime estimate and w_p<=2/p+2/p^2 for p>5.

## A two-sided count through z=N^(13/125)

The argument works unchanged in any fixed axis-aligned subrectangle of the seed square with positive fixed proportional side lengths. Denote its area by A. First avoid every bad residue for p<=z, including positions after time H. In each interval (sqrt(t),t] of primes for large enough t,

    sum w_p <= 1.4,        product (1-w_p) >= 1/4.1.

Indeed the sum is at most 2 log 2+o(1), and the sum of squares tends to zero. Start with t=z and replace t by sqrt(t) repeatedly, stopping when t is below a sufficiently large fixed constant. Treat the leftover small primes by exact inclusion-exclusion. Number the other bands in descending order from j=0.

In band j let d_j count the bad primes for a seed. Use r_j=4+2 max(0,j-3) and the upper indicator

    U_j = sum_(i=0)^(r_j) (-1)^i binomial(d_j,i).

The exact indicator I_j of no bad prime in the band satisfies 0<=I_j<=U_j and U_j-I_j<=E_j=binomial(d_j,r_j+1) by the adjacent Bonferroni bounds. Telescoping gives

    product U_j - sum_j E_j product_(i!=j) U_i <= product I_j <= product U_j.

Multiply by the exact small-prime indicator. Under independent uniform residues the expected U_j is at least the true band product, and their difference is at most the expected E_j, bounded by 1.4^(r_j+1)/(r_j+1)!. The sum of the ratios of these errors to the band products is at most

    4.1 (4 * 1.4^5/120 + sum_(i>=7, i odd) 1.4^i/i!) < 0.8

by a geometric bound with ratio 1.4^2/72 for the tail. Thus the lower expectation is at least 0.2 V(z), and the upper is at most exp(0.8)V(z).

For actual lattice points expand the bounds. Every selected set of primes has squarefree product D bounded by a fixed constant times

    z^(1+sum_j r_j/2^j) = z^(19/2) = N^(247/250).

Here the extra 1 allows a single E_j. By the Chinese remainder theorem its simultaneous bad classes number product h_p <= D 3^omega(D), with an absolute constant for the small primes if needed. Each class contributes A/D^2+O(N/D+1). Thus the error for this set is O(N 3^omega(D)). For any fixed epsilon>0, 3^omega(D)=O_epsilon(D^epsilon) by absorbing all but finitely many primes into D^epsilon. Each D occurs at most once per summand, with O(1+log log N) summands. Since 247/250<1, the total error is O(N^(2-delta)) for some delta>0. The main terms exactly give the independent expectations times A. This proves two-sided comparability to N^2 V(z) for avoiding all these primes.

## Larger primes and the time restriction

For the lower bound, exclude further failures in the H positions. For z<p<=N at most H pairs of classes per p need be removed, costing

    O(H N^2 sum_(n>z) n^(-2)) = O(N^(2-1/250)).

For p>N fix a position j and x. Write T^(-j)(1,1)=(u,v) over the integers. If x+1=u discard all N choices of y for this one x. Otherwise the integer x+1-u is nonzero of size at most N+1+2^(j+1), so has O(1+j/log N) prime factors above N. For each of them there is at most one y. Thus the total cost here is O(N H (1+H/log N)). These errors are negligible compared to the lower bound.

For the upper bound take z'=H/4. Every bad class for p<=z' is visited among the H tests for that prime, by the order estimates and the finitely many small cases. The same upper sieve applies with the smaller z', giving O(N^2 V(z')), comparable to N^2 V(N). This proves the statement.

Finally take x,y both in (3N/4,N]. The very next generated term exceeds N and subsequent unit outputs increase. Two distinct such seeds cannot meet within the specified stretches, since reversing a unit step is unique and neither seed can occur later in the other stretch. The elementary doubling over two successive unit steps gives the growth assertion for general seeds.

## Scope

The estimates also show that for H tending to infinity with H<=N^(1/10), the surviving fraction tends to the infinite product V(infinity). For the lower limit, the cost of primes bigger than z is negligible as above, while the two-sided sieve alone has fixed-factor losses. If V(infinity)>0, sum w_p converges, so the union bound between a fixed cutoff and z costs at most four times its tail in this sum. The finite cutoff has the exact limiting proportion by CRT. If the product is zero the finite cutoff upper bounds suffice. This argument does not evaluate the infinite product and makes no assertion of positive density for orbits that escape forever.

