# Uniform thinning of greatest-prime-factor trajectories

## Statement

Let P(n) denote the greatest prime divisor of n with P(1)=1. From an arbitrary positive integer form the forward orbit under

    f(n) = n + q(n) + 1,     q(n) = n/P(n).

Write D(X) for the supremum, over all such single orbits and all intervals of length X, of the number of distinct orbit terms in the interval. All logarithms are natural and phi=(1+sqrt(5))/2. Then

    D(X) <= X exp( -(1/log phi - o(1)) log log X log log log X ).

Equivalently the estimate holds with any fixed positive constant below 1/log phi in place of the coefficient, for all sufficiently large X. In particular it saves every fixed power of log X. This does not show that two trajectories intersect. The proof is elementary and uniform even when the interval begins far above X.

## Splitting the orbit into short and long jumps

Take X sufficiently large. Put

    L = log log X,   J = log L,
    k = floor((J - 3 log J)/log phi),   K = ceil(exp(k L)).

The orbit is strictly increasing. At most X/K+1 terms in the interval have q>K, by summing the jumps except possibly the last. Discard starting terms whose next k jumps (including their own) contain one of these long jumps, and the last k terms in the interval. This costs at most k(X/K+1)+k starts. Also discard terms at most sqrt(X).

Each remaining start n determines a tuple q_0,...,q_(k-1) in [1,K]. With s_0=0 and s_i the sum of q_j+1 for j<i, one has

    n+s_i = q_i p_i,   p_i prime,     0 <= s_i < w = k(K+1).

For a fixed tuple the required divisibilities either conflict or restrict n to a single residue class modulo m=lcm(q_0,...,q_(k-1)). The remaining prime conditions will be sieved uniformly.

## Two elementary prime sum bounds

For z>=3,

    log log z - O(1) <= sum_{p<=z} 1/p <= e log(1+log z).

For the lower bound the finite product of (1-1/p)^(-1) includes the harmonic sum to floor(z), and taking logs costs only a bounded contribution from prime powers of exponent >=2. For the upper bound take s=1+1/log z. Then p^(-1)<=e p^(-s) for p<=z. The logarithm of the analogous finite product at s dominates the sum of p^(-s) and is bounded above by log(1+1/(s-1)) by the integral test on the series of n^(-s).

## Upper bound for a tuple

Take r=2 ceil(50 k L) and y=X^(1/(10r)). For X large, w<y<sqrt(X)/K. Thus every p_i exceeds y. For every prime l in (w,y], the k forbidden residues -s_i modulo l are distinct and l is coprime to m. Put mu=sum_{w<l<=y, l prime} k/l. The preceding estimates imply

    k(L-O(J)) <= mu <= 4 k L,

since log log y=L-log(10r), and log log w=O(J).

Use inclusion-exclusion truncated after r primes, an upper bound since r is even. Indeed a point in b>0 bad events contributes zero if b<=r, and binomial(b-1,r) otherwise. For each set of j primes with product d the Chinese remainder theorem gives k^j choices of residue modulo md. Each residue class contributes X/(md)+O(1) candidates in the interval. It is harmless to count the whole interval here: the survivors from n>sqrt(X) are a subset of the sifted set. The sum of absolute rounding errors is at most O((r+1)(k y)^r)=O(X^(1/5)).

The main term divided by X/m is the truncation of the product of (1-k/l). The full product is at most exp(-mu). The absolute omitted tail is at most

    sum_{j>r} mu^j/j! <= 2 (e mu/(r+1))^(r+1) <= exp(-100 k L)

for large X, by the ratio bound and log(j!) >= j log j - j. Thus this tuple costs at most

    (X/m) exp(-k L+O(k J)) + O(X^(1/5)).

## Paying for all possible cofactors

There is a useful constraint on the tuple: consecutive cofactors are coprime. Indeed q_i divides the current term, and the next term is 1 modulo q_i, so its divisor q_(i+1) is coprime to q_i. Let W sum 1/m over the tuples satisfying only this additional condition and the size bounds.

Let H be the number of subsets of {1,...,k} with no consecutive elements. Splitting by whether k is chosen gives the Fibonacci recursion with initial counts 1,2, so H<=2 phi^k by induction. For a prime p let b_a be the number of exponent vectors of length k with maximum a and no consecutive positive entries. In particular b_0=1. The sets of indices carrying exponents at least j for 1<=j<=a determine the vector, and each is an allowed subset. Thus b_a<=H^a. We also have the cruder bound b_a<=(a+1)^k.

Relax the cofactor size constraints by allowing arbitrary exponents of primes up to K, still requiring coprimality between neighbors. The exponent of p in the least common multiple is the maximum among the k exponents. Hence

    W <= product_{p<=K} sum_{a>=0} b_a/p^a.

For p<=2H each local sum is at most

    sum_{a>=0} (a+1)^k/2^a <= k! 2^(k+1),

by bounding (a+1)^k by k! binomial(a+k,k) and using the binomial series. For larger p use b_a<=H^a, so the local sum is at most 1/(1-H/p), with logarithm at most 2H/p. Consequently

    log W = O(H (k log(k+1) + log(1+log K))) = o(k L),

because H<=2L/J^3. The total of all rounding errors is O(K^k X^(1/5))=X^(1/5+o(1)). Adding the discarded terms proves the stated bound since k~J/log phi.

## Consequence and limitation

Uniformly for every consecutive block of h jumps, its total displacement exceeds h (log h)^A for any fixed A>0 once h is sufficiently large. Otherwise an interval of that length would contain h+1 terms, contradicting the estimate with a larger logarithmic saving. This forces large average gaps. It provides neither an exclusion of rare coincidences nor a mechanism ensuring a common tail.

Research status: informal proof, subject to further independent review. This note does not claim publication priority.

