# oeis-a269304

Source https://lefttosolve.com/p/oeis-a269304
Recorded 2026-12-13

## Exact statement

## Status and references

## Definitions and quantifiers
Positive integers. P(n) greatest prime factor and P(1)=1. f(n)=n+n/P(n)+1. For every a,b>=1 there exist i,j>=0 such that f^(i+k)(a)=f^(j+k)(b) for every k>=0. Equivalently every orbit meets orbit 1. Tracker open 2026-12-13, independent status unknown. https://oeis.org/A269304 https://oeis.org/A270807 https://oeis.org/A271418 (use P of current term per example).
Lean-verified criterion and crossing formulas in Proof.lean, using Nat.maxPrimeFac on positive integers. No Lean check of numerical frontier traversals. Informal growth theorem in thinning.md.
18:35. The growth result is superseded by sieve.md. Lean verifies Encoding.injective for the tuple encoding under residual coprimality, separate from the analytic proof. The numerical search is ongoing. No proof or disproof of universal merging.
19:07. See upper.md for candidate uniform upper growth and slow merging near prime powers, sieve.md for lower growth, frontier.md for finite evidence. Witness completed 10^17 without a meeting. Deep run still separate at 2.7e17. No universal conclusion.
## Stopped checkpoint, 2026-12-13 20:15 PST

At the user's request all further research is on A351871. No universal merging proof or counterexample. The strongest theoretical candidates are width.md (distinct first crossings), sieve.md (uniform orbit sparsity), upper.md (subexponential growth), delay.md (time to join). Lean verifies the five named results in Proof.lean, including the frontier criterion and a tuple lemma, not those analytic estimates.

independent.py confirmed the complete preceding prefix through 336798559 by trial division. witness.py checked the pair 1 and 336798560 through 10^17. deep.py then ran 6444037 combined minimum advances from the sorted pair, ending at 1000025844920236615 (336798560) and 1000000983047613877 (1). Thus the least seed failing to meet 1 by 10^18 is 336798560. The extra deep_audit.py replay was deliberately interrupted after 1500000 logged advances. The original run checked each factorization. No statement about eventual nonmeeting.

For all starts <=10^11 the first crossings numbered 1458900, then 9 at 10^13 and 7 at 10^15. The independent labelled runs labels.txt and labels-final.txt both matched, 19188213 and 6511387 advances. seven.txt gives witnesses. All seven still distinct at 10^16, see the cut 16 lines of path*.txt. The extension to 10^17 was stopped intentionally. For future reproduction only, use the project interpreter from here on independent.py, witness.py, deep.py (resumes deep-state.json), deep_audit.py, labels.py and -c "from labels import final;final()", then seven.py. Archive existing path logs before repeating seven.py as it writes fresh logs. Process pool interruption errors are expected.
