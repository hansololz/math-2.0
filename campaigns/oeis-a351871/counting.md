# Counting short cycles by the product of their gcds

An elementary consequence of the cycle matrices, 13 December 2026. Both parity classes are allowed. Count cycles up to rotation and let height mean the largest term on the cycle.

For N>=3 there are O(N^2/log N) cycles of height <=N. More precisely, for any positive integer k, the number of **states** on cycles of height <=N and least period <=k is

    O(N^(3/2) + N^2 exp(-9 log N/(20k))).

In particular cycles of period o(log N) occupy a vanishing fraction of the box. No assumption on a maximum gcd is needed.

## Proof

For each cycle of length p put G=product g_i. In the notation of finiteness.md the positive linear recurrence product P contracts on the cycle vector since the affine translation is positive (for p=1 a cycle is impossible). Entrywise P dominates the pth power of the Fibonacci matrix divided by G. Applying the positive Fibonacci left eigenvector to the cycle equation gives G>phi^p, phi=(1+sqrt(5))/2. Also one ordered label word corresponds to at most one starting state, since I-P is invertible if the word is realized.

The number of periodic states with G<=K, without any height restriction, is at most

    sum_(p<=log K/log phi) K^2 (sum_(j>=1) 1/j^2)^p
    = O(K^(2+log(5/3)/log phi)).

Use the bound sum 1/j^2 < 5/3 by summing through 6 then integrating the tail. The geometric series is bounded by a constant times its largest term since the base exceeds 1. Taking K=N^(9/20) gives an exponent <3/2 since (5/3)^3 < phi^4.

For the high-product cycles of period <=k let A be their union of states and m its cardinality. Averaging along whole cycles gives

    (1/m) sum_A log gcd(x,y) >= log K / k

if m>0. There are at most N^2/t pairs in the box with gcd strictly above real t>=1 times an absolute constant, by summing N^2/d^2 over d>t. Integrating this tail with t=exp(u), and bounding the initial part by m, yields

    sum_A log gcd(x,y) <= m (1+log(2N^2/m)).

These inequalities prove the bound with coefficient 9/20 in the exponent. For counting cycles of arbitrary period, each cycle with G>K contributes more than log K to the total sum of log gcd over the entire box, which by the same integral is O(N^2). The remaining cycles are covered by the small-product estimate. This proves the first assertion.

## Quantifiers

This counts states already on cycles contained wholly in the given box. It does not count seeds whose orbits become periodic after a transient or visit heights above the cutoff.

