# A density-one lower bound on the time to join a trajectory

Let f(n)=n+n/P(n)+1 with P the greatest prime factor and P(1)=1. For any forward orbit O let

    J_O(n) = min { j>=0 : f^j(n) belongs to O },

taking the minimum of the empty set to be infinity. This allows **any** offset on O. The following result is uniform in the choice of O.

## Theorem

For every real 0<c<1/(8 log 2) there is a beta>0 such that for all sufficiently large X,

    #{1<=n<=X : J_O(n) <= c (log log X)^2}
       <= X exp(-(log X)^beta).

Consequently almost all seeds require more than c(log log X)^2 steps of their own before they can join the trajectory of 1. This conclusion allows nonmerging seeds. It gives no example of one. If the conjecture holds, it still rules out uniformly rapid merging. For the indexing in A271418 one adds one to the number of transitions.

Applying the theorem first with each orbit from [1,X] fixed and then interchanging the roles shows that for all but at most 2 X^2 exp(-(log X)^beta) ordered pairs, either there is no meeting or the least shared value takes more than the given number of steps on **both** trajectories.

## Proof

Write L=log X and Y=log L. Let h=floor(c Y^2) and T=ceil(3^h X). Because f(n)<=3n for n>=1, all relevant iterates up to h lie in [1,T]. Also log T=L+O(Y^2). Start with S_0=O intersect [1,T] and put

    S_(j+1) = { n in [1,T] : f(n) in S_j }.

Every n counted by the theorem belongs to S_h since O is forward invariant. There is no loss from ignoring the first time of entry. The estimate of sieve.md gives |S_0|/T <= exp(-c_0 sqrt(L)) with an absolute c_0>0 for large X.

### Controlling the growth of inverse images

For y>=2 any predecessor n has q=n/P(n) dividing y-1, and n=y-1-q. This includes n=1. Hence the number of predecessors is at most tau(y-1), the divisor count. There is no predecessor of 1.

For every positive integer r the rth power of tau(m) is bounded by the number of ordered 2^r-tuples of positive integers with product m. Indeed, given r divisors, consider each prime p with exponent a in m. For levels l=1,...,a, assign one copy of p to the tuple entry indexed by the subset of the r divisors whose p exponents are >=l. This encodes the divisors injectively since one can recover a divisor by multiplying the entries whose subsets contain its index. Summing over m<=T and summing reciprocals over the first 2^r-1 tuple entries gives

    sum_(m<=T) tau(m)^r <= T (1+log T)^(2^r-1).

Set D_j=log(T/|S_j|), with the empty-set case immediate. By Holder's inequality for every integer r>=2,

    D_(j+1) >= (1-1/r) D_j - (2^r/r) log(1+log T).               (1)

### Choosing the moment at each stage

Write a=log 2. Fix a sufficiently small eta>0 and s_0<1/2 close enough to 1/2 so that

    s_0^2 > 2 (1+3 eta) a c,    1/(1-eta) < 1+3 eta.

This is possible precisely in the claimed open range of c. For j<=h put

    s_j = sqrt(s_0^2 - 2(1+3 eta) a j/Y^2).

These values are bounded below by a positive constant depending only on c and the chosen parameters. We show D_j>=exp(s_j Y). This holds initially since c_0 sqrt(L)>=L^s_0 for large X. At stage j<h take

    r=floor((1-eta)s_j Y/a).

Then r>=2, and 2^r<=exp((1-eta)s_j Y). The subtracted error in (1), divided by exp(s_j Y), is exponentially small in Y. The retained main fraction is

    1-1/r = 1 - a/((1-eta)s_j Y) + O(Y^(-2)).

On the other hand

    exp((s_(j+1)-s_j)Y) = 1 - (1+3 eta)a/(s_j Y) + O(Y^(-2)).

All errors are uniform over these stages, so the strict inequality between coefficients proves the induction. Finally |S_h|<=T exp(-L^s_h) and T/X=exp(O(Y^2)). Any fixed beta strictly between zero and the lower bound on s_h suffices. This proves the theorem.

The proof uses only the elementary sieve result in sieve.md and the displayed counting argument. It does not need the linear-forms theorem in upper.md. Neither argument is Lean verified.
