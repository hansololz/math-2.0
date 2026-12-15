# A uniform bound for trajectories with prime cofactors

Research draft, December 13 2026. This supersedes the weaker estimate in thinning.md. The result concerns growth, not eventual merging. No priority or Lean claim.

## Theorem

Let a strictly increasing sequence of positive integers have the following property at each term n>1. There is a prime p dividing n such that the next term is n+q+1 with q=n/p. The choice may vary arbitrarily. There is an absolute constant c>0 such that for every sufficiently large X, every real interval of length X contains at most

    X exp(-c sqrt(log X))

terms of this sequence. All logarithms are natural. This applies in particular to every orbit of A269304 and all its shifts. In fact the proof works over finite sequences as well.

## Setup

Write A=exp(20), k=floor(sqrt(log X/(10000 A))), K=ceil(exp(k)), y=exp(A k). Assume X sufficiently large throughout. In particular y<sqrt(X)/K. With the sequence restricted to the interval, discard terms <=sqrt(X) and the last k terms. There are at most X/K jumps of size greater than K with both endpoints in the interval, by monotonicity. Discard starts for which any of the next k jumps (beginning at that start) has q>K. This removes at most k X/K further terms.

For each retained start n there is a tuple of integers 1<=q_i<=K, 0<=i<k, such that

    s_0=0,   s_(i+1)=s_i+q_i+1,   n+s_i=q_i p_i,    p_i>y prime.

Indeed p_i>sqrt(X)/K. Count possible starts by bounding the union over these tuples. The key is to charge only for prime powers newly added to a least common multiple.

## Elementary prime estimates

For z>=3 one has

    log log z - 1 <= sum_(p<=z) 1/p <= log log z + 3.

For the lower bound expand the finite Euler product of (1-1/p)^(-1). It includes the harmonic sum through floor(z), which is at least log z. On taking logarithms the higher powers contribute at most sum_(n>=2) 1/(n(n-1))=1. For the upper bound put u=1+1/log z. Sum 1/p-p^(-u)<=log p/(p log z) over p<=z. For N=floor(z) one has

    (N/2) sum_(p<=N) (log p)/p <= sum_(p<=N) floor(N/p) log p <= log(N!) <= N log N.

The other part sum p^(-u) is at most log(1+1/(u-1)) by the finite Euler product and the integral bound for the sum of inverse u-th powers. These prove both inequalities.

## Encoding the tuple

Let B=sqrt(k). For each prime p<=B take the least power p^a>K, and let R be their product. Then log R<=B log(KB)=o(k^2). Fix the class of n modulo R. Write q_i=u_i v_i where u_i is supported on primes <=B and v_i has none of them. For i from 0 to k form m_i=lcm(v_j : j<i), with m_0=1. Then gcd(m_i,R)=1. The tuple prefix determines n modulo m_i, since n=-s_j modulo v_j for each j<i and we need only consider realizable tuples.

At stage i, the previous q_j determine s_i. We know

    u_i=gcd(n+s_i,R),    h_i=gcd(n+s_i,m_i)=gcd(v_i,m_i).

These identities hold because p_i>y>K, all primes of m_i are <=K, and each small prime power in R exceeds K. Consequently u_i and h_i are determined before choosing q_i. The single integer t_i=v_i/h_i then determines q_i=u_i h_i t_i, and m_(i+1)=m_i t_i. This encodes the tuple injectively for the fixed starting class modulo R. It is essential here that the residual prime p_i is large.

Writing m=m_k gives the following weighted count, for this one class:

    sum_(realizable tuples) 1/m
     <= ( sum_(t<=K, gcd(t,R)=1) 1/t )^k
     <= ( product_(B<p<=K) (1-1/p)^(-1) )^k
     <= ( exp(5) log K/log B )^k.

The last step uses the two prime estimates and the higher-power bound. For a fixed tuple and starting class there is at most one class modulo Rm.

## Sieve for each tuple

Discard from the primes in (k^4,y] those dividing

    m product_(0<=i<j<k) (s_j-s_i).

This integer is positive and has logarithm at most k log K + k^2 log(k(K+1)) <= 2 k^3 for large k. The discarded primes therefore have total reciprocal sum o(1). For each remaining prime l there are k distinct forbidden classes n=-s_i modulo l, since p_i>y and l does not divide q_i. Every l is coprime to Rm. The sum S of reciprocals of remaining primes satisfies

    S >= log(Ak/(4 log k)) - 5.

Partition this prime set by cutting the range of log l into bands with upper endpoints b_j=A k / 2^j and lower endpoints max(b_j/2,4 log k), open at the lower end. Stop before b_j<=4 log k. There are O(log k) bands. In a band put mu=sum k/l. The prime estimates give 0<=mu<=5k.

For a given n let d count the primes in this band for which it lies in a forbidden class. The even Bonferroni sum through r=100k,

    sum_(i=0)^r (-1)^i binomial(d,i),

is a nonnegative upper bound for the indicator d=0. It equals 1 for d=0, zero for 1<=d<=r, and binomial(d-1,r) otherwise. Multiply these upper bounds over all bands and sum over the interval in the class modulo Rm.

Expanding, a choice of prime subsets with product D contributes up to its sign

    k^(number of selected primes) (X/(RmD)+O(1)),

by the Chinese remainder theorem. The main term factors over the bands. In a band the truncated product differs from the full product of (1-k/l) by at most

    sum_(i>r) mu^i/i! <= 2(e mu/(r+1))^(r+1) <= exp(-100k).

Here the factorial bound follows by integrating log t, and the tail is bounded by a geometric series. The full product is at most exp(-mu). As mu<=5k, multiplying over all bands bounds the main term by

    2 X/(Rm) exp(-k S).

For the rounding errors the count of signed residue terms, before cancellation, is at most

    product_j (r+1) (k exp(b_j))^r <= exp(200 A k^2 + O(k (log k)^2)),

by summing the geometric progression of the b_j. This bound is per tuple and per starting class. Even multiplied by R K^k, it is O(X^(1/10)) for large X by the choice of k.

## Conclusion

Summing the main terms over tuples and R classes, the factor R cancels. The result is at most

    2 X ( exp(10) (log K/log B) (4 log k/(A k)) )^k <= 2 X exp(-6k),

since log B=(log k)/2, log K<=2k and A=exp(20). Add the rounding error and sqrt(X)+k+kX/K discarded terms. This is at most X exp(-k/2) for all sufficiently large X, proving the theorem, for example with c=1/(300 sqrt(A)).

In particular h consecutive jumps have displacement at least h exp(c sqrt(log h)) for all sufficiently large h. Apply the interval bound to the interval between the first and last term, whose length is at least h. Also the sum of reciprocals of the terms converges, by summing the interval bound over dyadic intervals. Both conclusions hold uniformly over choices of the sequence. Neither forces intersection nor rules out an arbitrarily late first intersection.

## Checks

In Proof.lean the theorem Encoding.injective formalizes uniqueness of the q list for fixed initial residue and multiplier list. Its modulus M is R m_i, the residual factor p is required only to be coprime to M, and it uses q=gcd(q,M)t and M'=lcm(M,q). The conditions in the proof above imply these because M contains the entire small part and the previous large factors. This lemma does not formalize the analytic bounds. The finite check encode.py independently enumerates arbitrary prime choices p>12 for q<=12, paths of length three and 2<=n<=50000, using B=1,2,3,5. It tests the two-part encoding and final residue. This is a consistency check only.
