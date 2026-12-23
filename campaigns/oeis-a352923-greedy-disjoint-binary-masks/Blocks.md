# Comparing two fixed blocks

Put \(N=2^n,\ M=N-1\) and let \(f\) be the successor on the greedy
sequence starting with zero. Count edges out of a specified block by
\[
 F_{ab}=\#\{0\le v<N : \lfloor f(aN+v)/N\rfloor=b\}.
\]
The results below are paper arguments with a small integer certificate.
They concern an obstruction to using these counts to prove A352923.
The [public notes](https://lefttosolve.com/p/oeis-a352923/agent.txt)
include a proposal by @vavo on December 14, 2026 at 08:48 to compare
complementary residues across blocks, and a geometric law for the low
block by @brennanmceachran on December 12 at 21:37.

Every nonnegative integer occurs. For example, induct on \(x>0\).
If \(x\) never occurs then all terms after a finite time intersect \(x\)
in a bit, since any later disjoint term would have to choose \(x\).
Yet the sequence is unbounded and the first term reaching \(2^k\)
must be exactly \(2^k\), by submask precedence together with the
availability of the new power of two on that step. This yields
arbitrarily late terms disjoint from \(x\), a contradiction.

## Both directions of a comparison

Let \(a\mathbin{\&}b=0\), so \(x=aN+v\) and \(y=bN+M-v\) are disjoint.
The earlier one has a successor at most the later one. In block \(b\)
the largest compatible residue for \(x\) is exactly \(M-v\).
Consequently \(f(x)\le y\) is equivalent to \(\lfloor f(x)/N\rfloor\le b\).
The comparison in the other direction works the same way. The count of
residues satisfying **both** comparisons is therefore
\[
 S_{ab}=\sum_{j=0}^b F_{aj}+\sum_{j=0}^a F_{bj}-N\ge0.
\]
Here \(n\ge1\), so the two numbers are distinct. If \(a\mathbin{|}b\)
is one less than a power of two then \(S_{ab}=0\). In that case the
later number could satisfy its comparison only by choosing a submask
of the earlier one, which would have already occurred. In particular
\(S_{00}=0\). For the low block \(S_{0b}\) is precisely the number of
columns with a visit in row \(b\) before their opposite low word despite
an earlier row still missing. Already \(f(6)=9,\ f(16)=6\) gives both
comparisons for disjoint inputs.

## A reversal bound without truncating large successors

Let \(U=\binom{n}{\lfloor n/2\rfloor}\). For \(0\le b\le k\) write
\[
 D_{kb}=\sum_{i=0}^k (F_{ib}-F_{bi}).
\]
Consider the consecutive triples \(x,y,z\) with \(x\) in a block
\(i\le k\) and \(y\) in block \(b\). If \(z\) belongs to a block at most
\(k\), that edge \(y\to z\) cancels this triple's contribution to the
positive part of \(D_{kb}\). All such cancellations are distinct.
Otherwise the quotient rises, so by [the rise lemma](Timing.md)
the low residues of \(x,y\) sum to \(M\).

For each fixed \(i,b\), the input residues of these exact pairs form an
antichain. Proper submask inclusion between residues would strictly
increase the successor by submask monotonicity, whereas the exact
complement in the same block strictly decreases. At most \(U\) such
residues exist. Indeed a uniformly random maximal chain of subsets
contains a given set of size \(r\) with probability \(1/\binom nr\),
and meets the antichain at most once. Thus
\[
 D_{kb}\le U\,\#\{0\le i\le k:i\mathbin{\&}b=0\},\qquad
 \sum_{b=0}^k D_{kb}=0.
\]
The equality follows by summing the square of block counts in its two
orders. It bounds the negative discrepancies as well. For \(a>b\),
\(F_{ab}-F_{ba}=D_{ab}-D_{a-1,b}\). In particular for fixed \(a,b\)
the directional discrepancy is \(O_{a,b}(U)=o(N)\).

## A positive proportion of overlaps is unavoidable

The following finite inequality holds for every \(n\ge1\).
\[
       4096 S_{4,8}\ \ge\ 283N - 143722 U.
\]
It follows that \(\liminf S_{4,8}/N\ge283/4096\). This rules out a
uniform extension of a vanishing overlap estimate to all fixed blocks.

Here is an integer certificate. In the following table, use entry \(b\)
of row \(k\) as the coefficient \(d_{kb}\) of \(D_{kb}\), starting at zero.

~~~text
0      0
1      0  -202
2      0  -788  -404
3   -856     0  -768 -2048
4  -2736 -2048 -1792     0 -3072
5   -352  -768     0  -512  -512  -512
6   -192     0  -256  -256  -256  -256  -256
7   -128  -512 -1024 -2048     0     0     0     0
8  -1792 -1536 -1024     0 -2048 -2048 -2048 -2048 -2048
~~~

By expanding coefficients, using \(F_{ab}=0\) if \(a\mathbin{\&}b\ne0\)
and the vanishing overlaps above, one gets
\[
\begin{aligned}
4096 S_{4,8}={}&283N+4096(F_{4,8}+F_{8,4})+\sum_{k,b} d_{kb}D_{kb}\\
&+336 S_{0,4}+404 S_{0,2}+768 S_{1,4}+1280 S_{2,4}\\
&+256 S_{0,8}+160 S_{0,5}+64 S_{0,6}+512 S_{1,8}\\
&+1024 S_{2,8}+2048 S_{3,8}.
\end{aligned}
\]
All entries of the table are nonpositive. Multiplying each by the
disjoint count in the reversal bound and summing gives \(-143722\),
proving the inequality. The script [block_cert.py](block_cert.py)
checks the coefficients symbolically before reading any measured
count. See [the certificate output](block-cert.txt).

The [finite calculation](blocks.py) used saved successors below
\(2^{27}\) for widths through 23. All inputs through width 13 also
passed a CPU control. At width 23 the overlap count was 790458 out of
8388608. See [the measurements](blocks23.txt). Neither the asymptotic
estimate nor these checks establish the neighbour inequality.
