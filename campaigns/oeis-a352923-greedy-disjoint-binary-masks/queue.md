# A352923 active research queue

The requested nine-hour interval runs from 2026-12-22 22:14:24 UTC
to 2026-12-23 07:14:24 UTC. See [the summary](Results.md),
[the log](log.md) and [checkpoints](resume.md). No automatic submissions.

## Questions for the next attempt

1. Bound losses between consecutive low visits that contain at least
   two high terms. [Excursions.md](Excursions.md) proves the exact
   budget. A bound on the total loss below half the cube suffices.
   Use the actual second and terminal rows. [Tree.md](Tree.md) gives
   counterexamples when that information is discarded.
2. Test whether the at most \(j\) early one-bit deletions from
   [Timing.md](Timing.md) can be proved at \(j=n-2\) using chronology.
   A proof at just this index for the all-ones word would suffice.
   The version specifying which bits are deleted is false.
3. For the stronger conjecture over all masks, [HighBits.md](HighBits.md)
   reduces a first failure to a neighbour in the first block above a
   power of two. Seek an ordering argument there. [Uniform.md](Uniform.md)
   explains how projected witnesses overcome gaps between occupied bits.
4. Investigate whether the minimum cut in [Flow.md](Flow.md) always
   reaches \(2^{n-1}\). [UniformCuts.md](UniformCuts.md) proves a
   partial estimate for every ideal. The missing factor is exponential,
   so improving rounding in that estimate alone cannot suffice.

## Earlier queue retained for context

1. Try to prove the potential inequality at visits to low words, or
   isolate a loss mechanism that can persist until the last low word.
   A local monotone potential is ruled out. See [the experiments](Experiments.md).
2. Use the exact order of returns to low masks. Even keeping numerical
   order on returns from every multiple and on every other step except
   returns from high nonmultiples can fail in dimension 11.
3. Characterize upward and downward changes of quotient in excursions.
   In particular, explain the very small number of odd skipped rows.
4. Verify the largest completed traces and document the evidence.
   The formal one-third estimate and the separate 35% argument are
   partial results. Keep the original statement as the target.

Prior queue at 02:52 UTC on December 22 recorded a pause until a uniform
odd threshold bound or another way to control the signed error emerged.
