# A comparison law for whole rows of the block matrix

Write \(N=2^n,\ M=N-1\), \(n\ge1\). Let \(f\) be the greedy successor
on the nonnegative integers, starting with \(f(0)=1\). The permutation
argument is in [Blocks.md](Blocks.md). This note uses **probabilities**
\(P_{ij}=F_{ij}/N\), where \(F\) is the matrix of counts there.
For a uniform residue \(v\in[0,N)\) write
\[
 \alpha_i(v)=\lfloor f(iN+v)/N\rfloor,\qquad
 A_{ij}=\Pr(\alpha_i(v)\ge j).
\]
Only pairs \(i,j\) with \(i\mathbin{\&}j=0\) can have a nonzero transition.
For these pairs put
\[
 W_{ij}=\Pr(\alpha_i(v)\ge j,\ \alpha_j(M-v)\ge i).
\]
Define \(W_{ij}=0\) on the other pairs.

## Claims

For any power of two \(R>i\), there is an error budget
\(K_i\le 34 R^2/\sqrt n\) such that
\[
 \sum_{j\ge0}|P_{ij}-P_{ji}|\le 2K_i,\qquad
 \sum_{j\ge0}|2P_{ij}-W_{ij}|\le3K_i .
\]
For disjoint \(i,j\),
\[
 A_{ij}+A_{ji}-1\le W_{ij}\le A_{ij}A_{ji}.
\]
Consequently each fixed row obeys a product bound with a summable
error over the whole row. List the nonnegative numbers disjoint from
\(i\) in increasing order as \(j_0,j_1,\ldots\). Then for every \(q\),
\[
 A_{i,j_q}\ge\prod_{r<q}(1-A_{j_r,i}/2)-K_i\ \ge\ 2^{-q}-K_i .
\]
This estimate is additive. In particular at \(i=0,q=n\) the error
can overwhelm the term whose positivity we need in A352923.

These are paper proofs. For the low row the geometric law and an
\(O(1/\sqrt n)\) error bound were already reported by @wzwzwz9394
and @brennanmceachran in the
[public notes](https://lefttosolve.com/p/oeis-a352923/agent.txt)
on December 12, 2026. The latter gives a sharper low-row constant.
Below is a self-contained derivation of the estimate needed here.

## Two opposite witnesses from one transition

A source \(x=iN+v\) is exact when the residue \(w=f(x)\bmod N\)
satisfies \(v+w=M\). Call the source good when it is nonexact and
\(f(f(x))\) belongs to block \(i\). Let \(K_{ij}\) be the fraction of
the \(N\) sources of block \(i\) that are not good and have target block
\(j\). Take \(K_i=\sum_j K_{ij}\).

Fix disjoint \(i,j\). The words \(iN+v\) and \(jN+M-v\) are distinct,
disjoint and maximal compatible words in each other's blocks.
The earlier one's successor has block at most that of the later one.
If it takes exactly that block, the later one's successor must have
a different block from that of the earlier one. Indeed the later
word cannot take a submask of an already used word. Thus on the
event in \(W_{ij}\), exactly one inequality is an equality. In particular
\(W_{ij}\le P_{ij}+P_{ji}\).

Now take a good \(x=iN+v\) with \(y=f(x)=jN+w\). The opposite word
\(jN+M-v\) strictly contains \(y\), so its successor strictly exceeds
\(f(y)\) by submask order. This gives a witness \(v\) to \(W_{ij}\)
with equality on the first side. The word \(iN+M-w\) strictly contains
\(x\), so its successor exceeds \(y\). In block \(j\) every compatible
word is at most \(y\), forcing a strictly larger block. Thus \(M-w\)
witnesses \(W_{ij}\) with equality on the second side. Each type of
witness is injective in \(x\), and the two types are disjoint. Hence
\[
        2(P_{ij}-K_{ij})\le W_{ij}\le P_{ij}+P_{ji}.
\]
The second type also gives \(P_{ij}-K_{ij}\le P_{ji}\).
Each row sums to one and each column sums to at most one by injectivity.
Summing the positive parts of \(P_{ij}-P_{ji}\) thus costs at most
\(K_i\), and summing the negative parts costs no more. This proves
the first claim. The positive parts of \(2P_{ij}-W_{ij}\) cost at
most \(2K_i\), and the negative parts at most \(K_i\).

The lower bound on \(W\) follows by the union bound. For the upper
bound, its first event is increasing in the bits of \(v\), the second
decreasing. Their covariance is nonpositive. Indeed induct on the
number of bits, conditioning on the last bit. The conditional
covariances are nonpositive by induction, and the conditional means
move in opposite directions as the last bit changes. The zero-bit
case is constant. This proves the product bound. Subtracting \(P_{i,j_r}\)
from \(A_{i,j_r}\) gives \(A_{i,j_{r+1}}\), so iteration with an error
\(K_{i,j_r}\) at step \(r\) gives the last claim.

## A boundary estimate

Let \(X\) be uniform on a union of complete blocks of width \(N\).
Write \(p_q=\Pr(\lfloor f(X)/N\rfloor\ge q)\), and \(t_q\) for the
probability of an exact source with output in block \(q\). A nonexact
source with output \(qN+w\) maps injectively to the source in its own
block with residue \(M-w\), whose output lies strictly above block \(q\).
This follows by the same successor comparison as above, without the
goodness condition. Thus \(p_q\le2p_{q+1}+t_q\).

Let \(D\) consist of sources with output above block \(q\). Within
each block it is an upset. For every exact source counted in \(t_q\),
adding any absent residue bit puts the source in \(D\), since the
successor increases and that previously required output bit is now
forbidden. Write \(r\) for the number of set residue bits. Counting
edges entering \(D\), divided by the number of sources, gives
\[
 E[(n-r)1_{\mathrm{exact},q}]
 \le E[(2r-n)1_D]\le\sqrt{n p_{q+1}} .
\]
Indeed internal edges cancel when subtracting upward degrees from
downward degrees inside \(D\), and \(E(2r-n)^2=n\).
Applying the same Cauchy inequality to the exact sources gives
\[
 n t_q\le2\sqrt{n p_{q+1}}+\sqrt{n t_q},
 \qquad
 t_q\le\min(3\sqrt{p_q/n},\,4\sqrt{p_{q+1}/n}+1/n).
\]
For the last inequality use \(\sqrt{n t_q}\le(nt_q+1)/2\).

## Truncating the exact counts

First take only the low block, in dimension \(d\ge1\), and denote the
corresponding tails by \(B_q\). Here \(\sum_{q\ge1}B_q\le1\). Indeed,
for each low source, all smaller rows in the column of its opposite
residue have occurred previously. Each gives a distinct return to a
low term since the source was still available. There are only \(2^d-1\)
such returns in total. This is also the tree count in [Tree.md](Tree.md).

Put \(D_q=(2^{-q}-B_q)_+\) and \(L=\lceil\log_2\sqrt d\rceil\).
If \(D_{q+1}>0\), the boundary estimate gives
\[
    2D_{q+1}\le D_q+4\sqrt{2^{-q-1}/d}+1/d.
\]
The bound holds automatically for zero deficit. Summing from \(0\)
through \(L-1\), using \(D_0=0\), then bounding the remaining geometric
tail, yields
\[
 \sum_{q\ge1}(B_q-2^{-q})_+
 \le\sum_{q\ge1}D_q
 \le \frac{4}{(\sqrt2-1)\sqrt d}+\frac Ld+2^{-L}
 \le\frac{12}{\sqrt d}.
\]
Here \(L\le\sqrt d\), including \(d=1\). In particular the total
absolute error of these tails is at most \(24/\sqrt d\).

Now take \(X\) uniform on the first \(R=2^\ell\) blocks. The same
interval is the low block in dimension \(d=n+\ell\). Thus
\(p_q\le B_{\lfloor q/R\rfloor}\), with \(B,L\) as above. By Cauchy,
\[
 \sum_{a=0}^{L-1}\sqrt{B_a}
 \le 2+\sqrt2+\sqrt{12L/\sqrt d}<7 .
\]
Consequently the probability of exactness in the low \(n\) bits is
\[
 \sum_{q\ge0}t_q
 \le \frac3{\sqrt n}\sum_{q<RL}\sqrt{p_q}+B_L
 \le \frac{21R+13}{\sqrt n}.
\]
This uses the estimate on total excess also for the single tail \(B_L\).

Finally a nonexact source cannot move to a higher block two steps
later, by [the rise criterion](Timing.md). Among sources in block \(i\)
the number that move below block \(i\) two steps later is bounded by
the number of sources in blocks below \(i\) that move to block \(i\)
or higher two steps later. To see this, compare incoming and outgoing
edges of \(f^2\) across the cut at \(iN\). Injectivity bounds entries
by exits because the lower side is finite. Every such exit is exact.
Thus all bad sources in block \(i\) together number at most the exact
sources in the first \(R\) blocks, giving \(K_i\le34 R^2/\sqrt n\).

## Two explicit rows and a check

The low-row law above gives \(P_{0j}=2^{-j-1}\) up to errors whose
absolute sum is \(O(1/\sqrt n)\). Row 1 has only even output blocks.
Regrouping the two first blocks into the low block one dimension up gives
\[
 P_{1,2j}(n)=2P_{0,j}(n+1)-P_{0,2j}(n)-P_{0,2j+1}(n)
            =2^{-j}-\tfrac34\,4^{-j}+\epsilon_j ,
 \qquad \sum_j|\epsilon_j|=O(1/\sqrt n).
\]
The whole-row reversal estimate gives the same laws for columns 0 and 1.

[row_law.py](row_law.py) checks the cell inequalities in the first
16 by 16 square for widths through 23, using the saved successor
array and CPU controls through 13. At widths through 18 it can follow
every two-step transition out of the first 16 blocks, even if the
intermediate block is outside the square. Beyond that the two-step
checks are restricted to available intermediates, including every
one in the square. The [output](row-law.txt) records the distinction.
