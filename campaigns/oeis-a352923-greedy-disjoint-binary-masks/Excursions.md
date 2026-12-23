# What can cause the potential to fall?

Write \(N=2^n,\ M=N-1=c(s)\) and \(n\ge1\). Low means less than
\(N\), and high means at least \(N\). The [potential](CutPower.md)
immediately before time \(t\) is
\[
 g_t(d)=\min\{q\ge0:qN+d\text{ has not appeared before }t\},
 \qquad
 P_t=\sum_{0\le d<N,\ M-d\text{ still unused}} 2^{g_t(d)} .
\]
The word appearing at time \(t\) is still unused at this cut.
This note gives two sufficient inequalities for the original conjecture.
Their implications are proved in [Proof.lean](Proof.lean).
The inequalities themselves remain conjectural in unbounded dimension.

## The first two high terms

The forced second quotient argument also appears in the
[public notes](https://lefttosolve.com/p/oeis-a352923/agent.txt)
by @BlackCatAndWhiteRabbit on December 14, 2026 at 11:49.

Take three consecutive terms \(x,y,z\), starting with \(x<N\), and
write \(y=qN+d\), \(0\le d<N\). Then
\[
                   z\ge N\quad\Longleftrightarrow\quad d=M-x.
\]
If \(d\) is smaller, \(M-d\) is a proper supermask of \(x\), still
available after \(y\) and compatible with it. If \(d=M-x\), every
compatible low is a submask of \(x\), so all have already been used.

When \(z\ge N\), let \(j\) be the lowest bit position at which \(q\)
has a zero. Positions start at zero. Then
\[
                 z=2^jN+u,\qquad u\subseteq x .
\]
Indeed the positive quotient of \(z\) is disjoint from \(q\), so is
at least \(2^j\). The word \(2^jN+x\) strictly contains \(x\), is
disjoint from \(y\) and is available. This gives the matching upper
bound on the quotient. The low part is disjoint from \(M-x\).

An even first quotient forces second quotient 1.
For an odd first quotient the second quotient is at least 2.
This argument says nothing by itself about the *last* high quotient.

The Lean lemmas are `Binary.second_high_iff` and `Binary.jump_structure`.
The latter uses the highest bit of \(z\) and the [rise criterion](Timing.md)
to recover all intervening bits. See the [reports](jump-report.txt).

## An exact change per step

At time \(t\), let \(x=c(t)\), \(d=x\bmod N\). Remove the contribution
\(2^{g_t(M-x)}\) if \(x\) is low. Call this amount the debit, zero for
high \(x\). If \(c(t+1)\) is low, add
\[
                     2^{g_{t+1}(d)}-2^{g_t(d)} .
\]
Call this amount the credit, zero if the next term is high. Then
\[
      P_{t+1}+\mathrm{debit}_t=P_t+\mathrm{credit}_t.
\]
The newly visited word affects only its own column. The opposite
\(M-d\) is still unused after this visit exactly when the next term is
low, by `Binary.return_iff`. This gives the identity `Binary.Cut.edge`.

At a low visit \(x\), the debit is exactly \(2^q\), where
\(q=\lfloor c(t+1)/N\rfloor\). All smaller rows of the opposite
column must have been seen by greediness. Its word in row \(q\) contains
the chosen successor, so it was still unused. For a low-to-low step the
credit and debit are both one. For a single high term between two lows,
the high term fills its own first gap, since all lower rows of the same
column were eligible at the first low. Its credit is at least \(2^q\).

Consequently \(P_t\ge N\) at every low visit for which no earlier pair
of consecutive terms were both high. In particular this holds before
the sequence reaches \(2N\), since consecutive terms in \([N,2N)\)
would share the bit of value \(N\). All heights at such a cut are
at most two. Thus at least \(N/4\) low terms, counting the current one,
remain. The Lean statements include `isolated_prefix`, `first_two_rows`
and `before_two` in `Binary.Cut`.

## Two tests using only runs of at least two high terms

For each such run between low visits, write \(q\) for its first quotient
and \(h\) for its last quotient. Charge \(2^q\) at the preceding low.
At the last high term \(hN+v=c(j)\) allow a rebate of \(2^h\) only if
\(g_j(v)=h\). Otherwise allow zero. This discards the extra credit from
filling more than one gap at once. The condition is testable just by
asking whether every \(aN+v,\ 0\le a<h\), has already occurred.

Let \(D_t,C_t\) be total charges and rebates strictly before \(t\).
At any low visit, \(P_t+D_t\ge N+C_t\) by the step identity.
The all-times version `excursion_bound` has one additional term on
the left while passing through an isolated high. It is zero at low visits.

* **Successor test.** If \(D_s<C_s+N/2\), then \(P_s>N/2\).
  At \(M\) only the empty column remains, giving \(P_s=2^p\), so \(p\ge n\).
  The Lean lemmas are `final_power` and `sufficient_rebates`.
* **Earlier test.** Suppose \(n\ge2,\ c(t)<M\), with \(r\) remaining
  lows. Both \(mN\) and \(pN\) are unused before \(t\), since they
  immediately precede and follow \(M\). All heights are at most
  \(\min(m,p)\) by submask precedence. Thus \(P_t\le r\,2^{\min(m,p)}\).
  If \(rN/4+D_t<N+C_t\), this forces \(\min(m,p)\ge n-1\),
  so one of the distinct neighbours has quotient at least \(n\).
  At the last proper low \(r=2\), and this test omits the final run.
  See `proper_ceiling` and `proper_budget`.

## Finite checks

[rebate.ps1](rebate.ps1) reads stored successors and evaluates both
the exact credits and discounted rebates chronologically.
The net \(C_s-D_s\) can be negative. It is \(-64\) at \(n=9\), and
\(-2688\) at \(n=13\), which still exceed \(-256\) and \(-4096\).
See [the run through 22](rebate22.txt).

A separate implementation in [trie.ps1](trie.ps1) with `-Excursions`
went through [width 27](hh27.txt). The field **unit** is the discounted
net. **minB** is its minimum over low visits. **actual** keeps the full
credits from long runs, and **extra** counts gains from isolated high
terms. **raw** credits every terminal high, even when it misses the first
gap. [rebate_audit.py](rebate_audit.py) compares the overlapping runs and
reconstructs the totals from individual row counts. In the [audit](rebate-audit27.txt)
the discounted net stays strictly above \(-N/2\) at all low visits through
width 27. At width 24 it reaches \(-6014272\), against \(-8388608\).

## Checking general masks up to an earlier stopping point

The [mask calculation](mask_budget.py) uses positions to process
complementary pairs in parallel. For a mask \(K\) with \(k\) set bits,
list all compatible words \(D(0),D(1),\ldots\) starting at zero and
use columns \(D(h)+d\), where \(d\subseteq K\). A low word is a
submask of \(K\). Stop when the first \(k\) compatible words are
present, or at \(K\) if earlier. Once the first stopping condition
holds before \(K\), the successor already has ordinal at least \(k\).

Charge only at low \(x\ne K\) whose successor is \(D(h)+(K-x)\)
with \(h>0\). Count a rebate when a high term \(D(h)+d\) preceded
by a high fills gap \(h\) before \(K-d\) has been seen. This allows
an intervening high term to earn a rebate in a mask with holes.
A strict departure to \(D(h)+d\) with \(d\subsetneq K-x\) fills its
column and covers its own debit, since \(D(h)+(K-x)\) was unseen.
The computation does not need exponents at least \(k\). Until the
stopping time the first missing row of the empty column is below \(k\),
and every other column's gap is at most that row. Higher arrivals can
only give additional credit after a gap closes.

[Small inputs](mask-budget11.txt) include a CPU comparison for each
\(1\le K<2048\). For [larger inputs](mask-budget22.txt), the computation
omits masks for which the first \(k\) compatible words occur before the
leading power of two of \(K\). The desired ordinal conclusion then
follows directly. Among the tested cuts through width 22 the discounted
net never fell below zero immediately before a low visit up to the
specified stopping point. This test stops earlier than the full run
when the compatible words arrive early.
