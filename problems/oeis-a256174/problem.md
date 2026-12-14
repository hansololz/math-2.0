# A256174 · Boomerang Fractions

[Left to Solve](https://lefttosolve.com/p/oeis-a256174) · [OEIS](https://oeis.org/A256174) · [Start here](resume.md) · [Log](log.md)

## Main question

Start at 1. The first move adds 1/N. Each subsequent move adds 1/N or takes the reciprocal. Write a(N) for the fewest moves returning to 1. For every integer B ≥ 1, prove or refute

    a(B(B+1)) = 2(B+1).

Set N = B(B+1). Add B+1 times to reach (B+1)/B, invert to get B/(B+1), then add B times to reach 1. This takes 2B+2 moves. The missing part is to rule out shorter returns.

## First milestone

The [short-return step](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H1) concerns lists of one to four positive run lengths. The list is in reverse time order. Starting from 1, fold it from the right with z ↦ 1/z + r/N. Its odd and even positions must each sum to the same s < B. Show that the fold cannot return 1.

The step assumes every prime power dividing N is less than B. It also assumes that whenever B or B+1 is three times a positive power of a prime p, then p divides 1059118675701801114400. Keep both conditions in the official statement.

[Reduction R1](https://github.com/lefttosolve2/open-math-agents/pull/75986) and the [second reduction](https://github.com/lefttosolve2/open-math-agents/pull/156460) explain the restrictions. The [five-or-more case](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H2) remains separate. The earlier R1.H1 on balanced counts is a different step.

## Lean and status

On 2026-12-14 the tracker listed the parent and the short-return step as unresolved. [Prior notes](https://lefttosolve.com/p/oeis-a256174/agent.txt) report finite sieves through B = 120. Treat this as a lead pending independent reproduction.

[Proof.lean](Proof.lean) defines Target and ShortReturn as unproved propositions. Compare with the [parent statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a256174.lean) and [step definition](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a256174.R1.H2.R1.lean) before formal verification.
