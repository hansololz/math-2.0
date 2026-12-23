# An exact extremal count for each layer

This gives a finite recursion for **arbitrary** central words, independent
of the positions of their occupied bits. It refines the linear interpolation
in [Rank.md](Rank.md) at intermediate sizes. The main limitation is that
extremal families in successive layers may be incompatible. The full
A352923 inequality is still stronger.

## A shadow lemma

Write \(P_n\) for the subsets of \(\{1,\ldots,n\}\). Order them first
by increasing cardinality and within a level by increasing value of the
binary mask, with position 1 least significant. Let \(I_n(a)\) be the
initial segment of size \(a\) in this order, usually called level-colex.
For any family \(A\), let \(S(A)\) consist of all **proper** subsets
of members of \(A\).

**Lemma.** Among downsets \(A\subseteq P_n\) of size \(a\), the size of
\(S(A)\) is minimized by \(I_n(a)\).

We adapt the section compressions of Duffus, Howard and Leader,
[The width of downsets, Section 2](https://www.math.emory.edu/~dwight/papers/20-DHL-Downsets-EJC.pdf).
Their width theorem by itself concerns the largest antichain. Here the
relevant antichain consists of the maximal members, which need not realize
the width. The following proof includes the exceptional cases.

First \(S(I_n(a))\) is an initial segment. A full level casts its shadow
onto the whole level below it. Within a partial level, if an \(r\)-set
\(B\) is contained in an \((r+1)\)-set in the segment, the first such
extension adjoins the least missing point of \(B\). The value of this
extension is nondecreasing along the \(r\)-sets in colex order. Indeed
at the highest differing bit, adding the least missing point to the
smaller set either leaves it smaller, or fills that bit when all its
lower bits are already present. In the latter case the larger set must
have exactly one lower bit missing and the extensions agree.

Induct on \(n\), with \(n=0,1\) immediate. Split a downset into its
sections \(A_0,A_1\) at any point, omitting the point from the second
section. We have \(A_1\subseteq A_0\). Replace both sections by initial
segments of the same sizes on the remaining points. This preserves
the downset condition. The two sections of \(S(A)\) are
\[
             S(A_0)\cup A_1,\qquad S(A_1).
\]
Neither size increases. For the union, after compression the two sets
are nested, and induction bounds the size of the first. Repeat until
all sections are initial, which terminates since every change decreases
the sum of the positions of all members in the global order.

If the resulting family is not initial, its first missing member \(B\)
and last present member \(C\) must be complementary. Otherwise they
agree on some bit and contradict the section order. They must be
consecutive, since any intermediate set, whether present or missing,
would also have to be the complement of one of them. Thus the family
differs from the segment only by replacing \(B\) with \(C\).

* If their sizes differ, \(n=2r+1\), and the initial family consists
  of the levels through \(r\). Removing one \(r\)-set loses no proper
  subset from its shadow since every \((r-1)\)-set has \(r+2\)
  extensions. Here \(r\ge1\).
* Otherwise \(n=2r\). The smaller set \(B\) lacks point \(n\) and the
  larger \(C\) contains it. The initial family contains all smaller
  levels and every \(r\)-set missing point \(n\). Each \((r-1)\)-set
  missing that point has \(r\) such extensions. For \(r\ge2\) the
  shadow loses nothing. At \(r=1\) the new singleton still covers the
  empty set.

This proves the lemma.

## Exact one-step bound

For any \(D\subseteq P_k\) with \(|D|=v\), the family of all sets whose
proper subsets are in \(D\) is a downset \(A\) with \(S(A)\subseteq D\).
The lemma bounds its size by the largest \(a\) with \(|S(I_k(a))|\le v\).
This bound is attained by \(D=I_k(v)\), since the shadow is initial.
Call the maximum \(L(k,v)\).

For \(v=2^k\) the answer is \(2^k\). Otherwise remove full levels
from \(v\) starting with rank zero. Say \(m\) sets remain in a partial
level of rank \(r\), possibly zero. The answer is the size through
level \(r\) plus the number of \((r+1)\)-sets all of whose \(r\)-subsets
are among the first \(m\). For \(m>0,r>0\), let \(h\) be largest with
\(\binom hr\le m\). The latter count is
\[
 \binom h{r+1}+
   \operatorname{cliques}\left(h,r-1,m-\binom hr\right).
\]
Indeed all sets on the first \(h\) points qualify, and the remaining
possibilities contain point \(h+1\). No larger point occurred in the
available \(r\)-sets. At \(m=0\) the count is zero, and for a full
level it is the size of the next level.

## Application to the greedy path

Use the outside indices and \(w_q\) of [Arbitrary.md](Arbitrary.md).
At level \(q\), the distinct output masks all have their proper subsets
in the family of size \(w_{q+1}\) at the next threshold. Therefore
\[
           w_q\le w_{q+1}+L(k,w_{q+1}).
\]
Begin at \(v=1\) for the successor or \(v=2\) for the predecessor.
The least number of iterations \(v\gets v+L(k,v)\) needed to reach
\(2^{k-1}\), plus one, bounds the corresponding ordinal from below
for \(k\ge2\). Indeed \(w_1\ge2^{k-1}\) and \(L\) is nondecreasing.

[colex.py](colex.py) computes the two bounds and tests the extremal
count by an independent section recursion through dimension 12.
For a split with section sizes \(a,b\) of a downset \(D\), that
recursion bounds the two parts by \(L(k-1,a)\) and
\(\min(a,L(k-1,b))\). The [table](colex.txt) gives at least 8 for
both ordinals at \(k=16\), at least 13 from \(30\) through \(37\),
and at least 16 from \(38\) through \(42\). From \(43\) onward the
[Lean 35% bound](Arbitrary.md) alone gives 16. The shadow argument
and the finite table here are separate from the Lean results.
