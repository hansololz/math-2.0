# Seven families of odd 97-smooth indices

**Update.** The [latest checks](smooth-count.md#updated-bound)
remove the 67 and \(59\cdot73^k\) rows, raise the 83 row to exponent
22 and give an upper count of \(0.227911722\log X+O(1)\).
The original reduction
below is retained as an input to those checks. For an odd composite
index with largest prime factor at most 71 this now leaves only
25 and the powers \(59^k\) with \(k\ge13\).

**Finite reduction with computational premises.** Let \(n\) be odd and
composite, with no prime divisor exceeding 97. If \(A(n)=A(n-1)+1\)
for [A211384](problem.md), then either \(n=25\) or \(n=mp^k\)
in one of the following rows.

| \(m\) | \(p\) | \(k\ge k_0\) | \(mp^{k_0}\) |
| ---: | ---: | ---: | ---: |
| 83 | 59 | 4 | 1,005,740,963 |
| 23 | 73 | 5 | 47,680,646,639 |
| 11 | 73 | 7 | 121,521,383,710,067 |
| 59 | 73 | 8 | 47,581,145,421,750,779 |
| 67 | 29 | 11 | 817,434,154,302,290,543 |
| 1 | 59 | 13 | 104,972,647,676,132,430,295,979 |
| 17 | 73 | 12 | 389,334,816,790,334,398,095,857 |

These are necessary conditions. Some exponents in the rows are already
excluded, for example by the [order witnesses](smooth.md) at base 59.
For odd composites with no prime factor above 71, the last two possible
forms by prime support are \(67\cdot29^k\) and \(59^k\). For those
with all factors at most 53, no possible form remains beyond 25.

[Counting the remaining exponents](smooth-count.md) gives at most
\(0.395445\log X+O(1)\) odd 97-smooth composite jumps up to \(X\).

## Why the list is exhaustive

A triple \((d,e,r)\) records \(r\mid A(d),A(e)\) for a prime \(r\).
If \(d\mid n\) and \(e\mid n-1\) this excludes a jump by the formal
**crossed_divisors** lemma. In [smooth97.csv](smooth97.csv), 578 triples
have \(e=2\). They forbid every odd multiple of the corresponding
\(d\). There is a forbidden pure power for every odd prime up to 97
except \(29,37,59,73\).

Replace the exponents of these four primes by their minima with
\(5,4,4,4\) respectively. A putative jump has a resulting representative
\(u\mid n\) with no forbidden divisor. The other exponents are bounded
by the forbidden pure powers. Starting from 1, multiply by each
allowed power of each prime, dropping multiples of forbidden divisors.
No later multiplication can undo a previous exclusion.

[check_smooth97.py](check_smooth97.py) enumerates these products in
reverse prime order, independent of the increasing-factor search in
[smooth97.py](smooth97.py). It checks that at most one prime reaches its
cap in each representative. There are 1154 representatives.

| Number | How the represented indices are treated |
| ---: | --- |
| 1088 | No cap reached and \(u\le200000000\). Use the verified jump list at composite indices. |
| 41 | No cap reached and \(u>200000000\). Use crossed divisors. |
| 18 | One cap reached, at \(p\). Crossed divisors handle both parities of the extra exponent. |
| 7 | One cap reached. Individual crossed divisors handle a total of 31 initial cases before the displayed tails. |

For the third row write \(n=up^{2a+b}\), \(b=0,1\). A triple with
\(d\mid u,\ e\mid up^b-1,\ e\mid p^2-1\) covers the entire parity class.
For fixed indices two examples are \(433380947\) and \(451853159\).
Both are multiples of 71, and the predecessors are multiples of 4207582
and 225926579 respectively. All three divisor terms are even.
The latter pair is checked separately from the 646 CSV rows.

The table of triples uses 644 distinct term values. All are in the
first 50 million entries except \(A(7\cdot59^4)\), recovered by the
[earlier block check](check_smooth.py). For \(A(225926579)\) the
checker uses the sparse entry of the independent upper replay.
The [gap argument](gap.md) also gives a much larger lower bound at
\(451853159\) by a separate calculation.

## What these seven families have in common

Keep the specific cutoff \(B=268500000\). For **each** row, at
\(n_0=mp^{k_0}\) no pair of positive divisors
\(d\mid n_0,\ e\mid n_0-1,\ d,e\le B\) has terms sharing a prime factor.
The same is true at infinitely many exponents, namely
\(k=k_0+tB!\) for \(t\ge0\).

Let \(b\) be maximal with \(p^b\le B\). The checker verifies \(b\le k_0\)
and, if \(m>1\), \(mp^b>B\). Thus every available \(d\) divides
\(p^b\) or \(mp^{b-1}\), for the initial exponent and all larger ones.
For any available \(e\) we have \(\gcd(p,e)=1\). Euler's theorem and
\(\varphi(e)\le B\) give \(p^{B!}\equiv1\bmod e\), so \(e\mid n_0-1\).

The data called TAIL in the checker factor \(n_0-1\) as \(E\) times
primes larger than \(B\). Hence \(e\mid E\). Each large prime \(Q\)
is certified by giving a base whose order is \(Q-1\) modulo every
prime divisor of \(Q\), using the complete factorization of \(Q-1\).
Modulo \(A(E)\) the recorded residues of \(A(p^b),A(mp^{b-1})\)
have product coprime to \(A(E)\). This proves the assertion for all
available pairs by index divisibility. Raising the cutoff can remove
this obstruction. The assertion does not imply any actual jump.

The reduction uses finite data outside Lean. See [reproduce.md](reproduce.md)
for the independent checks and [smooth.md](smooth.md) for the results
proved without numerical tables.
