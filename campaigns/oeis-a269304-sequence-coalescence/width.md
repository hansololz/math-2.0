# The number of distinct first crossings for the merging recurrence

Research draft. This result is about the number of paths that have not yet met by a particular height. It does not assert that any two paths forever stay apart.

## Theorem

For f(n)=n+n/P(n)+1 with P the greatest prime factor and P(1)=1, take all positive seeds at most X. For each sequence retain only its first value strictly greater than X, and count **distinct** retained values. Denote this count by W(X). Uniformly as the integer X tends to infinity,

    W(X) = X exp(-(1+o(1)) sqrt(2 log X log log X)).

In particular W(X)=X^(1-o(1)) yet W(X)/X decreases to zero faster than any inverse power of log X (no monotonicity intended). This is a pointwise result, not an average over cuts.

More precisely let L=log X and R=sqrt(L log L / 2). For each fixed a>0, let W_a(X) count only those retained values above X + X exp(-aR). Then

    log(X/W_a(X)) / R  ->  b + 1/b,       b=min(a,1).

One may then select W_a(X) seeds no two of which have any common term at most X+X exp(-aR), by taking one witness per retained value. Indeed their first steps above X are different and both above the larger threshold. Any earlier intersection would imply equal first steps above X. The choice of an offset on each trajectory is unrestricted.

## Upper bound by smooth cofactors

Every crossing uses n=pq<=X, p prime, P(q)<=p, X<=(p+1)q. The first value is (p+1)q+1. For fixed q there are at most two possibilities for p (see frontier.md). For W_a the overshoot condition forces q+1>X exp(-aR), so p<=2 exp(aR) for large X.

We use the elementary reciprocal prime estimate

    sum_(p<=t) 1/p = log log t + C + O(1/log t).

For completeness, log binomial(2m,m)<=2m log 2 bounds the sum of log p over m<p<=2m, giving sum_(p<=t) log p=O(t) by dyadic summation. In log(floor(t)!) the higher prime powers contribute O(t) since sum_p (log p)/(p(p-1)) converges. Floor errors for first powers cost O(t) by the dyadic bound. Integral comparison for the factorial yields sum_(p<=t) (log p)/p = log t + O(1). Partial summation gives the estimate with a convergent constant term and tail O(1/log t).

Fix 0<=d<c. For exp(dR)<=p<=exp(cR), necessarily q<=X exp(-dR) and P(q)<=exp(cR). Take

    delta=(log L - 4 log log L)/(2 c R),      sigma=1-delta.

The number of such q is at most

    (X exp(-dR))^sigma product_(l<=exp(cR), l prime) (1-l^(-sigma))^(-1).

Indeed sum (X exp(-dR)/q)^sigma over all smooth q. Since sigma tends to 1, the logarithm of the product is O(exp(cR delta) log L)=O(sqrt(L)/log L)=o(R), by the reciprocal estimate and l^delta<=exp(cR delta). Also L delta=(1+o(1)) R/c. Thus the contribution has upper bound

    X exp(-(d+1/c+o(1)) R).

For unrestricted W, primes beyond exp(3R) contribute at most 2 X exp(-3R) by counting q alone. Partition [0,3] into fixed small subintervals [d,c] of width at most eta. Then d+1/c>=c+1/c-eta>=2-eta. For W_a restrict to [0,a+eta] instead, using p<=2 exp(aR). The minimum of c+1/c over 0<c<=a+eta tends to b+1/b as eta decreases to zero. The finite sums and the limit eta down to zero prove the required upper bounds on the counts.

## Building many crossings near a prescribed prime size

Fix 0<d<c and 0<epsilon<1/2. Choose any prime

    exp(dR) < p <= exp(cR).

The construction will give many distinct q for this p, with overshoot at least X/(2p). All error estimates below are uniform for these choices with the parameters fixed.

Set H=8X/p^3. Create a product v starting at 1 by repeatedly multiplying by primes in (p^(1-epsilon),p], allowing repetition, until for the first time v>=2H/p. Then 2H/p<=v<2H, and the number of prime choices on any path is at most

    K = ceil(L / ((1-epsilon)dR)) + 1.

The sum S of the reciprocals of the allowed primes tends uniformly to -log(1-epsilon)>0. Choosing the primes with probabilities 1/(l S), the probability of an ordered stopped path of length k is 1/(v S^k). Since all paths stop, their reciprocal weights satisfy

    sum_paths 1/v >= min(1,S)^K >= exp(-O_epsilon(K)).

For each path choose any integer m in [H/v,2H/v). Since 1/2<H/v<=p/2, there are at least a constant times H/v choices (including 1 when H/v<1) and m<=p. Then the number of such ordered path and m pairs is at least

    H exp(-O_epsilon(K)),

and u=vm lies in [H,2H). All primes dividing u are <=p.

### Filling the crossing interval

Write T=X/(pu), so p^2/16<T<=p^2/8. For every integer s in

    [2 sqrt(T), 2 sqrt(T)+p/10000]

put A=floor((s-sqrt(s^2-4T))/2) and B=s-A. Both are positive integers at most p for large p. Their product lies just below T. Indeed

    0 <= T-AB <= sqrt(s^2-4T)+1 <= p/50

for large p, since s^2-4T <= 4 sqrt(T) p/10000 + p^2/10^8. The last bound is less than T/(2(p+1)). Thus q=uAB has P(q)<=p and

    pq<=X,      (p+1)q >= X + X/(2p).

This adds at least a constant times p choices per path and m. The width in s, though a small constant times p, is essential to the exponent.

### Multiplicities

For a given q, its factors above p^(1-epsilon) are precisely those in v and possibly at most three additional prime factors, one from each of m,A,B. Thus the unordered factors of v can be recovered in O((K+4)^3) ways by deleting at most three factors, with multiplicity. There are at most K! orders. Once v is fixed, the remaining product mAB=q/v is at most p^3. Its factorizations into three ordered factors number exp(o(R)) uniformly. Indeed for fixed j and every eta>0 the number of ordered j-factorizations of n is O_(j,eta)(n^eta), by the prime-power bound binomial(h+j-1,j-1)<=j^h, absorbing all sufficiently large primes into n^eta and treating the finitely many smaller primes using polynomial growth in h. Each factorization fixes s. Finally K=o(R) and

    log(K!) <= K log K <= (1/((1-epsilon)d)+o(1)) R.

Consequently for this p the number of distinct q is at least

    (X/p^2) exp(-(1/((1-epsilon)d)+o(1)) R).

Summing over p gains a reciprocal-prime sum bounded below by a constant since c>d. In fact sum 1/p^2 >= exp(-cR) sum 1/p. Thus the number M of distinct (p,q) is at least

    X exp(-(c+1/((1-epsilon)d)+o(1)) R).

## Distinct values, not just distinct crossing edges

Write Z for the set of outputs from the construction. For each z in Z there are at most tau(z-1) contributing pairs because (p+1)q=z-1. Also z<=2X+1. For every fixed integer r>=2,

    sum_(n<=2X) tau(n)^r <= 2X (1+log(2X))^(2^r-1).

One proof encodes r divisors as 2^r factors by assigning the ith copy of a prime to the subset of divisors having valuation at least i. Summing over the first 2^r-1 factors by a harmonic bound proves the estimate (see delay.md). By Holder,

    M <= |Z|^(1-1/r) (2X (1+log(2X))^(2^r-1))^(1/r).

It follows that the upper limit of log(X/|Z|)/R is at most

    (r/(r-1)) (c+1/((1-epsilon)d)).

For W_a take c<a so all constructed outputs qualify for sufficiently large X. Let r tend to infinity, epsilon to zero, d up to c, and c up to b. For W take c=1 with no overshoot restriction. These lower bounds on the counts match the upper bounds.

## Checks and limitations

The saddle point comes from paying for both the overshoot scale and smoothness. The width counts distinct first values, not distinct eventual equivalence classes. It therefore cannot be interpreted as evidence against eventual merging. The proof is informal. The earlier Lean crossing criterion does not formalize these estimates.

