from pathlib import Path
p=Path('thinning.md')
s=p.read_text().replace('1/log 2','1/log phi').replace('All logarithms are natural.','All logarithms are natural and phi=(1+sqrt(5))/2.').replace('/log 2),','/log phi),')
a=s.index('Let W')
b=s.index('The total of all rounding errors',a)
s=s[:a]+'''There is a useful constraint on the tuple: consecutive cofactors are coprime. Indeed q_i divides the current term, and the next term is 1 modulo q_i, so its divisor q_(i+1) is coprime to q_i. Let W sum 1/m over the tuples satisfying only this additional condition and the size bounds.

Let H be the number of subsets of {1,...,k} with no consecutive elements. Splitting by whether k is chosen gives the Fibonacci recursion with initial counts 1,2, so H<=2 phi^k by induction. For a prime p let b_a be the number of exponent vectors of length k with maximum a and no consecutive positive entries. In particular b_0=1. The sets of indices carrying exponents at least j for 1<=j<=a determine the vector, and each is an allowed subset. Thus b_a<=H^a. We also have the cruder bound b_a<=(a+1)^k.

Relax the cofactor size constraints by allowing arbitrary exponents of primes up to K, still requiring coprimality between neighbors. The exponent of p in the least common multiple is the maximum among the k exponents. Hence

    W <= product_{p<=K} sum_{a>=0} b_a/p^a.

For p<=2H each local sum is at most

    sum_{a>=0} (a+1)^k/2^a <= k! 2^(k+1),

by bounding (a+1)^k by k! binomial(a+k,k) and using the binomial series. For larger p use b_a<=H^a, so the local sum is at most 1/(1-H/p), with logarithm at most 2H/p. Consequently

    log W = O(H (k log(k+1) + log(1+log K))) = o(k L),

because H<=2L/J^3. '''+s[b:]
p.write_text(s)
