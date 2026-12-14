# Exact Fibonacci-tail criterion

Take any odd positive seeds x,y. Put a=x+1,b=y+1 and q=a^2+ab-b^2. Then q is divisible by four, so neither q-1 nor q+1 vanishes. For T(a,b)=(b,a+b), q changes sign. The actual sequence has gcd one at every step if and only if for every prime divisor p of (q-1)(q+1), the orbit of (a,b) modulo p misses (1,1).

Indeed, up to the first nonunit gcd the shifted pairs follow T. Any common prime divisor of the unshifted pair forces q at that step to be 1 mod p. Conversely a modular hit in the hypothetical shifted orbit rules out perpetual gcd one by the same recurrence. The test is finite because T is invertible modulo p, so can equivalently start at (1,1) and test membership of (a,b). In the passing case the positive unshifted recurrence x+y+1 gives strict growth after the initial pair and divergence. Failure does not rule out later escape.

For x=5,y=17, q=-180. Both 179 and 181 are prime. Iterating T from (1,1) gives respective periods 178 and 90, neither orbit containing (6,18). The Lean proof instead uses unshifted residues and checks from (5,17) for these lengths.

For each successive pair y,z on this orbit, x=y(z-y-1) is positive odd, gcd(x,y)=y, and F(x,y)=z. These give infinitely many distinct initial pairs with arbitrarily large first gcd and then a permanent gcd-one tail. They all coalesce, so this construction does not give infinitely many disjoint tails.

Prior related work: https://oeis.org/A355898 and https://arxiv.org/pdf/2608.11941 Appendix A page 16 use a modular hit to rule out one proposed Fibonacci tail for seeds (1,1). This does not decide divergence there. No priority claim for the norm test or examples.
