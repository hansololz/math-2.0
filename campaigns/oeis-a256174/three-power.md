# Three times a prime power, with base at least seven

**Result with a computational proof.** Let \(p\ge7\) be prime and \(e\ge1\). If either \(B\) or \(B+1\) equals \(3p^e\), then the minimum return length for [Boomerang Fractions](problem.md) is \(2B+2\).

This proof uses the [balance and pair bounds](twice-power.md) established in [Proof.lean](Proof.lean) and an [independent integer checker](verify_three.py) for the additional cases. The cofactor-three computation is outside Lean. The case \(p=3\) follows separately from the prime-power theorem. This argument leaves \(p=2,5\) open.

## The unique block

Write \(q=p^e\), \(T=3(3q+\epsilon)\), \(N=qT=B(B+1)\). Here \(\epsilon=1\) for \(B=3q\), and \(\epsilon=-1\) for \(B+1=3q\). Suppose a shorter word returns to 1. Take the reversed list of positive runs and write \(r_i/q=j_i/D_i\) in lowest terms. Its length \(k\), common parity sum \(s\), and mixed pair counts \(U,V\) satisfy
\[
 s<B,\quad 2s+k\le2B+2,\quad
 4\max(U,V)<2s^2+s.
\]
Its matrix equation is
\[
 (1,-1)\prod_i\begin{pmatrix}j_i&D_iT\\D_iT&0\end{pmatrix}
 \binom11=0.
\]
In particular \(T\mid\prod_i j_i\). Call a run high if \(D_i=1\) and light otherwise. Each high run has \(j_i=1\) or \(2\), and the sum of the high digits in each parity class is at most 2. An all-high list is impossible since \(3\mid T\). A light run reduces modulo \(p\) to a unit times \(E=\operatorname{diag}(1,0)\).

In a high prefix, measured in units of \(q\), let \(x,y\) be its two parity totals and \(u,v\) the counts of mixed pairs in the two orders. All later runs raise the first count by at least \(x(s/q-y)\), and the second by at least \(y(s/q-x)\). For \(\sigma=s/q\) this implies
\[
  x\sigma-v,\ y\sigma-u < \sigma^2/2+\sigma/(4q).
\]
The difference between the right side and each linear expression increases from \(\sigma\ge\max(x,y)\) to 3. At 3 the right side is below 5, and the left sides are integers. Thus both \(3x-v\) and \(3y-u\) are at most 4. The same test holds for the reverse of a suffix. The only nonempty surviving boundary strings are \(1,11,12,121\).

Let \(K=(\begin{smallmatrix}a&b\\c&d\end{smallmatrix})\) be the product of a maximal nonempty high block, evaluated with \(T\) replaced by \(3\epsilon\) modulo \(p\). The projections \(E\) separate these blocks. At least one block must give zero modulo \(p\) in its corresponding entry below. A missing block contributes 1.

| Block position | Tested integer | Candidates for \(\epsilon=1\), written as base and string |
|---|---|---|
| Left | \(a-c\) | \(7:11,\ 13:121\) |
| Interior | \(a\) | \(11:12,\ 11:21,\ 13:22,\ 19:111,\ 109:1111\) |
| Right | \(a+b\) | \(13:11,\ 17:21,\ 53:121\) |

For the negative sign exchange left and right and reverse every string. The function **cases** enumerates the high strings of length 1 through 4, factors each admissible tested integer, and verifies the following disjointness check. At a fixed base and sign any two listed blocks would have combined weight exceeding 4 unless they both use the same endpoint. Two disjoint blocks cannot use the same endpoint. Thus the block giving zero is unique.

Even after revealing any number of additional runs next to this block, each remaining tail sends its own endpoint vector to a vector whose first coordinate is a unit modulo \(p\). Indeed, up to the first vanishing top coordinate, reading from an endpoint, each light matrix projects to a unit multiple of the first coordinate vector. A first vanishing top would therefore require either a high segment starting at that endpoint or a high segment starting immediately after a light run. In both cases this segment, even if only part of a maximal block, is in the same table and disjoint from the chosen block. This contradicts the same weight check.

## The computation

The checker starts with the chosen block and absorbs an endpoint immediately when the block touches it. For each base, use every exponent \(1\le e<h\) separately, followed by one calculation for all \(e\ge h\).

| \(p\) | 7 | 11 | 13 | 17 | 19 | 53 | 109 |
|---|---|---|---|---|---|---|---|
| \(h\) | 4 | 18 | 5 | 3 | 13 | 3 | 7 |

For a single exponent use grid \(g=q\), modulus \(P=p^{96}\) and \(t=T\). For all large exponents use \(g=P=p^h\) and \(t=3\epsilon\). In each case \(T\equiv t\pmod P\) and \(T\ge3(3g+\epsilon)\). Measure run lengths by \(z_i=gr_i/q=g j_i/D_i\). Only digits with \(D_i\le g\) are ever exposed, so the **exposed** lengths are integers. In the large-exponent case unseen lengths can be arbitrarily small.

Let \(M=(\begin{smallmatrix}a&b\\c&d\end{smallmatrix})\) now be the exposed product modulo \(P\). The two remaining tails have lower bounds \(L,R\) on their nearest denominators. These are powers of \(p\), initially \(p\) by maximality, and 1 after consuming a run. Use 0 for a finished tail, absorbing its vector into the corresponding row or column as in the [two-tail calculation](twice-power.md). The tail tops are units, while the bottom coordinates are multiples of \(L,R\). Thus
\[
 \gcd(P,Lc,Rb,LRd)\mid a.
\]
To expand the left tail, either raise \(L\) to \(pL\), or take \(D=L\). In the latter case the new top-left entry is \(j a+Lt c\) and the other entries are \(jb+Lt d,Lt a,Lt b\). A necessary congruence is
\[
 aj\equiv-Ltc\pmod{\gcd(P,La,Rb,LRd)}.
\]
This divisor kills all terms involving the other entries, even when the digit ends the tail. Removing common powers of \(p\) and inverting the remaining unit gives all admissible \(j\) in one residue class. The checker tries each positive \(j\) coprime to \(p\) within the budget and tries both ending and continuing. The right calculation is obtained by transposition and reversing the list, carrying along the endpoint signs.

Let \(S\) bound the common parity total on the grid. Use \(S=3g\) in the large-exponent case and \(S=B-\max(1,\lfloor(k_0-1)/2\rfloor)\) otherwise, where \(k_0\) counts exposed runs plus one per open tail. Reject an exposed parity total above \(S\) or at least \(3g\). For known grid totals \(x,y\) and pair counts \(u,v\), put
\[
 H=\left\lfloor(2S^2+S-1)/4\right\rfloor .
\]
Each of \(u,v\) is at most \(H\), since the full counts on the grid satisfy \(4U_g,4V_g<2(sg/q)^2+(sg/q)g/q\). When the left tail has ended, also \(xS-v,yS-u\le H\) by the prefix argument above, using \(g/q\le1\). When the right tail has ended the analogous tests are \(xS-u,yS-v\le H\).

These tests bound each proposed next digit. For example a left digit of length \(z\) in the second class gives \(y+z\le S,\ v+xz\le H\), and also \(yS-v+z(S-x)\le H\) if the other end has closed. The first two inequalities give an integer upper bound on \(z\) for \(D\le g\). Increase the lower bound on \(D\) while even \(g/D\) is too large. This tightening only skips powers \(D\le g\), including when the integer budget is zero. Powers above \(g\) remain allowed in the large-exponent case. They contribute zero modulo \(P=g\) to the bottom coordinate and never need expansion. An assertion checks the bound on every denominator actually expanded.

A completed word needs equal totals, a zero scalar modulo \(P\), and \(\prod j_i\ge3(3g+\epsilon)\). Any remaining candidate, insufficient precision, assertion failure or timeout fails the check. No node limit, approximation or hash equality is used as an exclusion.

## Reproduction

In a dedicated PowerShell at the repository root on the 16-thread test machine run

```powershell
(Get-Process -Id $PID).ProcessorAffinity=3
$env:BF_CERT='all'
.\lab.cmd Run oeis-a256174
```

The [checker](verify_three.py) independently regenerated 162 rows for both signs and all indicated ranges, visiting 3,036,967 nodes and finding no remaining case. This proves the lower bound subject to the integer computation. The construction adding \(B+1\) times, inverting, then adding \(B\) times proves equality. See the [campaign log](log.md) for the audit trail, previous reductions and precise scope.
