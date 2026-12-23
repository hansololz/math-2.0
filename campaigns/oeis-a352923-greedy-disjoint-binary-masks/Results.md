# A352923 research summary

**The full conjecture remains unresolved in this campaign.** On December 23,
2026 at 06:50 UTC, [OEIS](https://oeis.org/A352923) still described the
inequality as a conjecture and [Left to Solve](https://lefttosolve.com/p/oeis-a352923)
listed two open steps. The search found no complete proof. A public
status check cannot establish priority or rule out unpublished work.

## The question

Begin with \(c(0)=0,\ c(1)=1\). At each step choose the least unused
positive integer with no set bit in common with the previous term.
At \(c(s)=2^n-1\), both neighbours are multiples of \(2^n\).
Write them in order as \(2^n m,\ 2^n p\). David Broadhurst asks whether
\(\max(m,p)\ge n\) for every \(n\ge1\).
See [the pinned statement](problem.md) and [A109812](https://oeis.org/A109812).

## Results by evidence level

| Evidence | Claim | Details |
|---|---|---|
| Lean 4.36.0 | \(200\min(m,p)>71n\) for \(n\ge2\), and \(200p>71n\) for \(n\ge1\) | [Diagonal argument](Diagonal.md), [Lean source](Proof.lean) |
| Lean 4.36.0 | Exact positions, both neighbours, \(p\ge n\), \(m\ge n-1\) for \(1\le n\le16\) | [Trace checker](Trace.md), [audit](trace16-report.txt) |
| Mathematical argument and integer checks | \(12500\min(m,p)>4459n\) for \(n\ge2\). This also applies to arbitrary masks, measuring each neighbour by its index among compatible words. | [Uniform proof](Uniform.md), [independent calculation](uniform-audit.txt) |
| Mathematical argument and integer checks | \(\min(m,p)>0.358n\) for \(n\ge2^{39}\) | [Prefix proof](Prefixes.md), [certificate](prefix-check.txt) |
| Finite computation | \(p\ge n,\ m\ge n-1\) for \(1\le n\le31\). At 31 the index is 20440401051 and \((m,p)=(31,32)\). Two algorithms agree through 30. | [Table and algorithms](Enumeration.md), [audit](audit31.txt) |
| Finite reduction and computation | The two index inequalities hold for arbitrary positions of up to 30 set bits. The additional scan covered all required candidates before a storage error. | [Sparse neighbours and limits](Sparse.md), [high bits](HighBits.md) |

The informal proofs and computations were checked locally. No external
review, submission or claim of novelty is implied. The finite Lean theorem
and the all-width percentage theorem are separate. The Lean declaration
named **Goal** records the full question.
The longer Lean trace through 18 remained unfinished at the deadline.
The saved proof matches the successful width 16 audit.

## The outstanding step

The two neighbours are distinct. Thus it would suffice to prove
\(\min(m,p)\ge n-1\). In fact this is equivalent to seeing the
multiples \(q\,2^n\) for \(0\le q<n-1\) strictly before the last
proper low word. The latter word must be obtained from \(2^n-1\)
by deleting one bit. The [timing lemmas](Timing.md) formalize this
reduction.

A promising way to measure progress is to track unvisited low words.
Each contributes a power of two determined by how many initial rows
of its opposite column have been seen. The contribution exchanged during
a single high step covers the loss at the low word. The unresolved part
is the cumulative loss during runs of consecutive high words.
[Excursions.md](Excursions.md) gives an exact budget. The
[uniform cut bound](UniformCuts.md) applies even to sets of processed
words that need not arise in chronological order. Its exponent is
still short of \(n-1\).

For reproducibility see the [run log](log.md), [working queue](queue.md),
and the experiments on [relaxed choices](Experiments.md),
[return trees](Tree.md), [terminal rows](Terminals.md) and
[whole-row counts](RowLaw.md). Several plausible local monotonicity
and induction statements have explicit counterexamples.
