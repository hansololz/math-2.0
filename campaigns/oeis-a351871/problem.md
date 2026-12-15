# oeis-a351871

## Current status, 14 December 2026 UTC

**Unresolved.** The statement below is unchanged. [Continuation report](continuation.md), [verification guide](verification.md) and [log](log.md). The [tracker](https://lefttosolve.com/p/oeis-a351871) still reported the problem open at the recheck. [Santi's equation (2)](https://math.stackexchange.com/questions/4387881/a-singular-variant-of-the-oeis-sequence-a349576) agrees with the formula here.

The denominator threshold of 13 is superseded by 15 at all heights. A fixed reduced peak fraction that admitted cycles with unbounded maxima would require a nonperiodic backward branch. Under an eventual mixed gcd cap of three, only the component of marks (0,2) and (0,1) modulo three remains possible. The existence of an individual infinite path there and the general mixed escape problem remain unresolved. See [scale](scale.md), [backward](backward.md), [cap](cap.md) and [words](words.md). No new Lean declarations are claimed.

Source https://lefttosolve.com/p/oeis-a351871
Recorded 2026-12-13

## Closing status on 13 December 2026

**Unresolved.** [Research report](report.md), [verification guide](verification.md), [proof and computation inventory](inventory.md), [research log](log.md), [queue](queue.md). Use this section in preference to superseded progress entries below. The campaign focuses exclusively on A351871.

For all ordered positive seeds x,y define a(1)=x, a(2)=y. For n>=1 set g(n)=gcd(a(n),a(n+1)) and a(n+2)=g(n)+(a(n)+a(n+1))/g(n). Prove or refute both assertions.

1. If x and y are odd, for every bound B there is an N such that for all n>=N, a(n)>B.
2. If x or y is even, there exist N>=1 and p>=1 such that a(n+p)=a(n) for all n>=N.

The [indexed OEIS text](https://oeis.org/A351871) and the [tracker](https://lefttosolve.com/p/oeis-a351871) agree on the intended quantifiers. A typo in the quoted recurrence was resolved using the title, examples and formula. The direct live OEIS fetch failed. The tracker listed the problem as open when rechecked. The [odd reduction](https://lefttosolve.com/p/oeis-a351871.R1.H1) includes a prior proved coprime return bound. No priority is claimed.

Lean checked ten partial declarations, with exact scopes in Section 3 of the report. Separate computer-assisted bounds exclude odd cycles through height 2000000 and classify mixed cycles through height 120000. All cycles through period 12 are classified by the period search independently of height. The ratio M/gcd(y,M) of an odd maximum M to its preceding gcd would be at least 13 unconditionally and at least 45 for M>=10^87. The first failure on the (1,1) orbit in the A355898 conjectured range is update 249580077008. See [scale](scale.md), [peaks](peaks.md), [short periods](short.md), [coprime frequency](uniform.md) and [tail](tail.md).

## Historical entries in chronological order

Positive ordered seeds x,y. Iterate (x,y) -> (y,g+(x+y)/g), g=gcd(x,y). Both odd implies terms tend to infinity. Otherwise eventually periodic with positive period. Gerbicz 2022 per tracker, open there 2026-12-13. Use title and examples to correct prose typo. https://oeis.org/A351871 inaccessible.
Partial results dated 2026-12-13. Proof.lean verifies the sorted period-three implication only. finiteness.md gives an effective bound for each fixed period. Original problem unresolved here.
Lean checked Return.returns (infinitely many coprime visits) and Escape.tends (5,17) 2026-12-13. Neither solves the global conjecture. See coprime.md for separate quantitative bound, short.md for cycle enumeration.
18:38. Updated partial claims in uniform.md (odd coprime frequency >67/200), rays.md (parity obstruction), short.md (classification through 11), neutral.md (repeating gcds). No global resolution.
18:50. Main new general result bounded.md (informal), isolated-prime alternative single.md. Both exclude many seeds, neither excludes arbitrary individual counterexamples.
19:16. PeriodBound.finiteHeight verified for arbitrary positive periods, positive Nat sequences with recurrence and period from index zero. This bounds periodic states for each fixed period, not a uniform bound over varying periods. See finiteness.md for separate effective estimate.
19:54. Original remains open. Drift.alternative verified. See power.md strengthening bounded.md, many.md for polynomial stretches, tail.md for first A355898 failure, short.md through 12. Read uniform.md final bound above 27/80.
20:03. Mixed.frequent proved in Lean via rank plus two descents. Corrected omega index normalization after failed attempt. Seven axiom reports standard only. mixed.md also proves all mixed cycles have gcd at least 4, and a cap-three counting bound. Independent replay complete on A355898 and backup seven points. Next work until 20:33:31, then verify and report by 20:53:31. Read power.md and width.md for strongest general results.
20:14 PST. New progression obstruction stride.md requires at least two distinct odd prime factors in d. Lean Mixed.geometric and Mixed.periodic_large passed after one index normalization correction to the latter. Nine printed statements all standard axioms. Backup deep.txt completed beyond 10^18 and labeled 7 beyond 10^16. Check ongoing deep_audit.txt and path*.txt. Reserve 20:33:31-20:53:31 for verification. Next priority scrutinize mixed.md, stride.md and numerical scripts.

