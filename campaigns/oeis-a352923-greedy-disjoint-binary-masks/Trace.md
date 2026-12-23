# Kernel verification of a finite prefix

[Proof.lean](Proof.lean) uses the pinned definition of A109812 from
open-math-agents, with the placeholder \(c(0)=0\). The namespace
\(\texttt{Binary.Trace}\) proves a finite instance of the exact target,
along with a table of positions and both neighbouring values. Its proof
works with natural numbers throughout.

## Why a proposed transition is enough

At position \(i\), keep a natural number \(a\) whose bit at \(z\) is set
exactly when \(z=c(j)\) for some \(j\le i\). This is the predicate
\(\texttt{Seen}\). Initially \(a=1\). For a current word \(x=c(i)\)
and proposed successor \(y\), supply a width \(w\) with \(y<2^w\).
The bit mask \(\texttt{free}(x,w)\) is built recursively from 1.
On adding bit position \(r\), keep the old mask if \(x\) occupies that
position. Otherwise append an identical copy by shifting by \(2^r\)
and taking the bitwise union.

The lemma \(\texttt{covers}\) proves by induction that every compatible
\(z<2^w\) has a set bit in this mask. The Boolean test \(\texttt{valid}\)
checks the width, disjointness, absence of \(y\) from \(a\), and inclusion
in \(a\) of all set bits of the mask below \(y\). Thus \(y\) is eligible
and any smaller compatible candidate has already appeared. The lemma
\(\texttt{correct}\) applies the least-choice property of the actual
sequence to prove \(y=c(i+1)\). The new bit mask is the union of \(a\)
and \(2^y\).

## How the trace is checked

The tactic \(\texttt{checkGreedy}\) proposes packets of successive
values and widths. It finds the first available bit of a compatibility
mask when generating candidates. The speed or correctness of this
proposal algorithm is immaterial to the proof. For each batch, the
kernel checks by reduction that \(\texttt{run}\) returns true for the
given initial state, packets and proposed final state. Its equality
proof is reflexivity on true. Each batch covers at most 512 transitions.

\(\texttt{sound}\) transfers the full invariant over a checked batch.
This includes the last two sequence terms, all seen bits, and the facts
\(\texttt{Holds}(k)\) for all completed widths. At the first visit to
each \(2^k-1\) the Boolean test \(\texttt{hit}\) compares the index,
previous value and next value with the table and checks both numerical
inequalities. Starting with the empty history before zero,
\(\texttt{passed}\) chains these deductions. Injectivity identifies an
arbitrary index satisfying the hypothesis with the one in the table.

* \(\texttt{neighbours}\) gives the exact index, the two values and
  \(p\ge n,\ m+1\ge n\).
* \(\texttt{finite}\) proves the requested maximum inequality over the
  checked interval.
* \(\texttt{reduce}\) states that the full conjecture is equivalent
  to the remaining tail.

The Lean proof reads no external data and uses no native evaluation
axiom. The [initial audit through 16](trace16-report.txt) checks
343912 transitions. The separate [numerical table](Enumeration.md)
extends much farther. See [Results.md](Results.md) for the final
verified range and the applicable audit.

The attempt through width 18 was stopped at the end of the research
window before verification finished. [The candidate](Trace18Candidate.lean.txt)
contains the proposed replacement from the start of namespace
**Binary.Trace** to the end of the file. It would check 1688100 steps.
The current **Proof.lean** was restored to the verified width 16 source,
SHA256 7F18F536070D0D784CD739DB9462C97ECB6FBD500DE64047E9D47A03E4A49974.
The Lean tail begins at 17.

To reproduce, run the following from the project root with the existing
project toolchain. Allow time for the kernel computations.

~~~powershell
.\lab.cmd Memory -PlannedGiB 15
.\lab.cmd Verify oeis-a352923 -PlannedGiB 15
~~~
