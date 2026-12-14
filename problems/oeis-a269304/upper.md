# Spacing of smooth terms and an upper bound on growth

Research draft of December 13, 2026. The map is f(n)=n+n/P(n)+1, where P is the greatest prime factor and P(1)=1. All logarithms are natural. Write x_i=f^i(X). This argument uses the greatest-prime condition, unlike the lower bound in sieve.md.

## Statements

As X tends to infinity set Y=log log X. Uniformly for all integers h>=1,

    log(x_h/X) <= log(3/2) + O( h log Y / Y ).

For odd X one may replace 3/2 by 4/3. In particular for a fixed initial seed the logarithm of the nth term is

    O( n log log log n / log log n ),

so growth is subexponential. Combined with sieve.md the growth is faster than n exp(c sqrt(log n)) for a suitable positive c. Neither result implies merging.

For every fixed h>=1, the set of all limits of f^h(X)/X along integer sequences X tending to infinity is exactly

    {1} union {1+1/p : p prime}.

In the odd-seed variant omit p=2. The limiting upper constants above are sharp for fixed h.

## The imported estimate

Use Matveev's multiplicative form of the lower bound for linear forms in logarithms, for example Theorem 4 on page 3 of https://math.colgate.edu/~integers/s84/s84.pdf (Integers 18, 2018, article A84), accessed December 13, 2026. We use only the following weaker consequence over the rationals.

For t positive rationals r_i of logarithmic heights H_i (log of the larger of reduced numerator and denominator), integer exponents of magnitude <=E with E>=2, and R their powered product different from 1,

    -log |R-1| <= exp(C t) (1+log E) product_i (1+H_i)

for an absolute C. Indeed omit zero exponents and unit bases, take field degree one, use 1+H_i for each height parameter, and absorb the polynomial factor in t into the exponential. The one-base case also follows from the cited form or directly for a positive rational power by comparison to the distance of its base from 1 and its reciprocal.

## A separation lemma

Suppose both X and x_k have greatest prime factors at most U, where 2<=U<=Y and k>=1. We show

    Y <= C k [ log Y + (1+pi(U)) log(2+log U) ].                    (1)

For k>Y this is immediate, so assume k<=Y. Throughout these k steps all terms lie between X and X 2^k, since f(n)<=2n for n>=2. Let p_1<=...<=p_k list the greatest prime factors occurring in the first k jumps, sorted with multiplicity. They are the prime factors chosen by the map, one per jump. For 0<=j<=k put

    R_j=(x_k/X) product_(i<=j) p_i/(p_i+1),
    L_j=1+sum_(i<=j) log(p_i+1).

The exact ratio is the product over time i of (1+1/P(x_i)+1/x_i). Thus R_j>1 even for j=k. Sorting does not affect this multiplicative comparison. Also

    log R_j <= k/X + (k-j)/p_(j+1)

with the final term omitted at j=k. Hence, putting q=min(X,p_(j+1)) for j<k and q=X for j=k,

    log q <= -log(R_j-1) + O(k+log(2k)),

by exp(v)-1<=v exp(v). Both endpoints are U-smooth, so x_k/X is a product of at most pi(U) prime powers with integer exponents of magnitude O(log X). Treat the remaining product in R_j as **one** rational base of exponent 1 and logarithmic height <=L_j. The imported bound gives, uniformly in j,

    log q <= F L_j,   F=C_0 Y exp(C_0 (1+pi(U)) log(2+log U)).

Here C_0 is an absolute constant chosen sufficiently large, and k<=Y absorbs the additive error.

Take the first j with j=k or p_(j+1)>=X. For each earlier index i one has L_(i+1)<= (F+2)L_i by the preceding inequality. Consequently

    log X <= F L_j <= (F+2)^(k+1).

Taking logarithms proves (1).

## From spacing to growth

For any starting value T>=X the same proof applies with log log T in place of Y. Since (log y + A)/y is decreasing for y sufficiently large and A nonnegative, hits with P(x_i)<=U in any block of h successive inputs starting at or beyond X number at most

    1 + C h [log Y+(1+pi(U)) log(2+log U)]/Y,       2<=U<=Y.

This counts by separating successive hits using (1), even if there is only one hit.

Use log(1+1/p)=integral from p to infinity of 1/(u(u+1)) du. Summing these integrals over the h inputs and inserting the counting bound costs log(3/2) from the initial 1, or log(4/3) if all inputs are odd. Parity persists for odd X>1. The portion u>Y costs at most h/Y. The remaining error is O(h log Y/Y), since

    integral_2^Y (1+pi(u)) log(2+log u) / u^2 du
       = O(1+(log(2+log Y))^2) = O(log Y).

Here pi(u)=O(u/log u) follows elementarily: the log primes in (m,2m] sum to at most log binomial(2m,m)<=2m log 2. Sum dyadically with rounding, then separate primes at sqrt(u). Finally replacing log(1+1/P(x_i)) by the logarithm of the actual ratio costs at most h/X. This proves the uniform estimate.

For an orbit from a fixed seed, discard the first floor(sqrt(n)) jumps at logarithmic cost O(sqrt(n)+1). Its value there is at least floor(sqrt(n)), by strict growth. Apply the uniform estimate to the remainder and monotonicity of (log Y)/Y for large Y. This proves the claimed subexponential growth.

## Fixed-step limit set

For fixed U and fixed h, (1) implies at most one of the first h inputs can have greatest prime factor <=U as X grows. On a subsequence the minimum of the h prime factors tends to infinity or is a fixed prime p. In the second case all the others tend to infinity. The product of exact ratios now gives the asserted alternatives. Conversely X=p^m realizes the limit 1+1/p, and starting at X=f(3^m) realizes the limit 1 by applying the spacing statement to h+1 steps from 3^m. This also handles the odd variant.

## Delayed meetings for neighboring seeds

An orbit starting at a smooth term can overtake all its nearby successors and remain separated for many steps. For fixed prime p and 0<delta<1, put X=p^m. Uniformly for integers 1<=a<=X^(1-delta), the orbit from X+a avoids the entire orbit from X for at least

    c_(p,delta) log log X / log log log X

initial steps for all large m. This includes consecutive integers and, with p=3 and a=2, neighboring odd seeds.

Indeed take a virtual initial jump from X to X+a, followed by k actual jumps. If the final endpoint has greatest prime factor <=U with p<=U<=Y, the proof of (1) works with k+1 in place of k. In detail R_j uses the same initial denominator X and the k actual step factors, and remains strictly greater than 1 even for k=0. Its log upper bound gains at most X^(-delta). Replace the comparison cutoff X by X^delta in q and allow k+1 in the error bound. The final inequality now bounds delta log X by (F+2)^(k+1), changing only constants in (1) for large X. Hence the first hit among the inputs starting at X+a, if it is at index k, has k+1 at least a constant times Y divided by the bracket in (1). Later hits have the ordinary spacing. Consequently the counting bound on the first h such inputs holds **without** the initial 1, at the price of an absolute factor depending on delta. For 2<=U<p use the bound at p.

Integrating as before gives log(f^h(X+a)/X) <= X^(-delta)+O_(p,delta)(h log Y/Y). Take h=floor(c Y/log Y) for a sufficiently small positive constant c. Then all these iterates are strictly between X and f(X)=(1+1/p)X+1. This excludes an intersection with any part of the orbit from X, regardless of the offset on that orbit. There is no conclusion about an eventual intersection.
