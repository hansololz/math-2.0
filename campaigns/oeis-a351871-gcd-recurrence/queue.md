# A351871 task queue

## Current frontier, 14 December 2026 UTC

Only A351871. Read [continuation](continuation.md), [resume](resume.md) and [log](log.md). All earlier proposed work below is historical.

1. The [backward proof](backward.md) leaves unbounded determinants and aperiodic labels in the distant past of a hypothetical unbounded family at one fixed peak fraction. Test whether the simultaneous congruences for an entire path allow recurrent branching after projection at several small primes. A finite graph with only deterministic recurrent components would suffice to bound heights at a given denominator. Prove the projection covers initial proportional steps and changes of the slope gcd. Even a bound for each fixed fraction would leave the problem of varying fractions.
2. For mixed seeds focus on the [02 component](cap.md). Any surviving infinite trajectory has infinitely many of each of 213 and 213211. The latter cannot repeat arbitrarily many times, while the former has [sharp finite constructions](balanced.md). Test the 2-adic and 3-adic lift conditions together with the requirement of a single fixed pair of positive integers. Realizing each finite length with different seeds leaves the gap open. The unrestricted mixed problem also allows arbitrarily large gcds.
3. The first all-scale denominator still open here is 15. The existing backward threshold leaves more than 4 quadrillion positions for u=1. Improve the treatment of zero slopes and simultaneous coprimality before larger computations. See [scale](scale.md) for the completed cases and the modular redundancy at m=13.
4. Independent review of [the word criterion](words.md), especially the large-prime sieve and fixed-point exception, and of [the affine projection](backward.md) would be useful. Candidate formalization targets include the identity Q(Tv)=det(T)Q(v), its lattice lower bound, and the finite graph certificate in [cap_audit.py](cap_audit.py).

## Previous task lists and checkpoint history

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
* Separate backup parked by user request. Its existing [handoff](../oeis-a269304-sequence-coalescence/resume.md) is for a future explicit change of scope only.

Closing refinement to item 1. The restart measurement completed. See [restart check](restart_check.txt). The pending m=13 branches are u=1 and 11 only. Begin with u=1 and store separate residual files.

05:18:22 UTC (554 s elapsed, 10246 s remaining). u=11 passed complete 142078575253 positions, 945893415474 updates, max 340. gpu_euclid.py independently regenerated all rows and checked u=1,7,9 using reversed order and Euclidean remainders. u=11 second traversal underway (euclid_13_11.txt, 17179869184 so far, session 84175). Commands in campaign: & $py gpu_euclid.py 13 11 1500 (optional final argument is count to skip, initial zero for full verification). Provisional m>=15. Next: prove general obstruction to ultimately periodic constant backwards labels by choosing a nonzero stationary determinant phase. Review possible cap-three lattice improvement or prove infinitely many large marks. Deadline unchanged.

05:23:23 UTC (855 s elapsed, 9945 s remaining). Both reverse audits complete, exit 0. gpu_euclid.py 13 11 1500 verified full 142078575253 positions, same 945893415474 update total and maximum 340, in 347.51 s. u=1 totals match, u=7,9 match prior CPU overshoots, u=3,5 empty by restart check. Hence any odd cycle peak has M/gcd(y,M)>=15, computer-assisted. No claim for larger denominators. CPU mask 3 on 16 throughout (observed ~1.9 logical cores during GPU audit). No active GPU search. Proceed to structural review and mixed. From campaign & $py gpu_peak.py for controls, then & $py gpu_peak.py 13 1 300 and analogously 11, & $py gpu_euclid.py 13 1 1500 and analogously 7,9,11. See backward.md. Next all-scale m=15 u=1 leaves >4e15 cases before new reasoning, avoid blind extension.

07:43:34 UTC (9266 s elapsed, 1534 s remaining). High-effort local gpt-oss:20b critique completed stop, 4625 tokens, loop-review.txt. It questioned the nonzero phase shift. Explicit cyclic conjugacy now written in backward.md proves one phase suffices. Private server closed, only original Ollama remains. NEW cap-three result: cap_core.py compresses recurrent mark graphs by prime. At group 20, primes 5,11,13 suffice to leave only deterministic recurrent cycles. cap_direct.py independent direct graph modulo 715 confirms 879 residue vertices after peeling and 474 recurrent vertices on eight simple cycles, no recurrent branching. By Mixed.geometric and Drift.alternative no actual eventual cap-three path here. At group 02, primes 5,7,11 leave branching. Next prove a weighted bound on 02 using modular cuts; verify label formulas; analyze remaining 02.

07:52:17 UTC (9789 s elapsed, 1011 s remaining). Major strengthening. [local words](local_words.py) verifies the 18-step return 231(211)^5 of product 192 passes all local tests (2,3,13,151) and 231 alone fails at 5. [Exit](cap_exit.py) checks mod 17 or 19 kills every nonconstant cycle of mod 715 after at most 15 laps. Residue (4,0) mod 5 can only continue via the 18-step word, except for <=2 returns at the end. Thus a bounded prefix and suffix surround a pure repeated word throughout any long finite 20 stretch. Sharp maximum time in 20 is (36+o(1)) log_192 N updates. Write cap.md and verify. Checked UTC before reserve.
