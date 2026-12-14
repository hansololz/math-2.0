# A351871 task queue

Updated 13 December 2026 PST. Only the primary is active. [Resume instructions](resume.md) and [running log](log.md). Keep the original target unchanged.

## Highest priority

1. Odd no-repeat. At a maximum M take the last reduced ratio u/m. See [scale](scale.md) and [peaks](peaks.md). Seek a uniform exclusion of long backwards paths with slopes bounded by m. Try proving that a strongly connected family of primitive slope pairs forces incompatible divisibilities in the constant terms. Test the strategy first at m=13. The finite windows grow quickly, so measure them before launching any direct enumeration. A proof must cover the large-gcd proportional branch as well as the small-gcd branch.
2. Mixed escape. Test if the finite graph on marks in [mixed](mixed.md) can be refined to eliminate an infinite path with eventual cap three, particularly the component containing 02 mod 3. Track 2-adic and 3-adic divisibility of lifted coordinates. An infinite path in a residue graph does not imply a positive integer orbit. Settling cap three would still leave the unrestricted mixed case.
3. Verification. Independently rederive the analytic argument in [power](power.md) and [bounded](bounded.md), especially the projected Markov chain and the uniform exceptional-prime argument. Preserve the distinction between a gcd cap from the start and one after a transient. Review the finite-sieve constants in [many](many.md).
4. Strengthen certificates. Mechanize the induction underlying [scale](scale.md) or the normalized envelope of [uniform](uniform.md). Retain reproducible reduced test cases alongside any larger search. For the related (1,1) orbit use [tail](tail.md) and independent modular arithmetic if preparing a manuscript.

## Completed or paused

* Completed Lean checks in [Proof.lean](Proof.lean) and [lean-report.txt](lean-report.txt).
* Completed short-period search through 12, mixed seed grid through 4096, odd peak exclusion through 2000000, mixed height classification through 120000, and m<=11 exclusion at every height. See [report](report.md).
* A simple monotone descent on primitive reset slopes is refuted. Reopen only with a new invariant.
* Longer period and larger m searches are expensive. No extraction of a universal statement by extrapolation.
* Separate backup parked by user request. Its existing [handoff](../oeis-a269304/resume.md) is for a future explicit change of scope only.

Closing refinement to item 1. The restart measurement completed. See [restart check](restart_check.txt). The pending m=13 branches are u=1 and 11 only. Begin with u=1 and store separate residual files.
