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

## Session results · 2026-12-14

[Proof.lean](Proof.lean) contains an end-to-end Lean proof of the predicted minimum if B or B+1 is a prime power, or is m p^e with m≥2, p prime, e≥1 and p>(2m)^(2(m−1)). See prime_power_alone and prime_power_family. For bounded run count k, pronic_length_bound also gives the necessary condition mB≤(2m)^(2^k−1), independent of the size of p. The four-run square obstruction is small_return. See the [log](log.md) for verification and earlier contributions. These results do not prove Target or ShortReturn.

Theorem twice_prime_power further covers B or B+1 equal to 2p^e for every prime p other than 5 and every positive e. The possible base 5 is an exception to this argument only.

The base 5 gap was closed later in the same session. **Lean-verified theorem Boomerang.twice_power** in [Proof.lean](Proof.lean) establishes the full equality whenever B or B+1 is twice a prime power, with no exceptional primes. The case of an unrestricted positive integer B is still separate.

[Three times a prime power](three-power.md) gives an informal proof with [an exact Python computation](verify_three.py) for both signs when p≥7 is prime and e≥1. The case p=3 is covered by prime_power_alone. Bases 2 and 5 remain separate. The cofactor-three calculation has not been formalized in Lean.


**Lean-verified** in Proof.lean, Projection.large_neighbor forces two adjacent runs divisible by p for each prime divisor p of N with 2p²>3B+1, on any balanced positive return of common subtotal 0<s<B and at least two runs. Theorem two_large_primes rules out every return meeting the short-list conditions whenever two distinct such primes exist, independently of other factors.


**Lean-verified** Projection.base_by_length gives the necessary bound p≤(2m)^(k−2) on a balanced positive return in k runs with subtotal below B when B or B+1 equals m p^e, m≥2, p prime and e≥1. In particular p>4m² excludes k≤4.


## Exact finite computation

An [independent Python verifier](verify_range.py) and [mathematical reduction](finite.md) give an informal computational proof through **B = 200**, all word lengths. The 2026-12-14 run regenerated the multiplier list and excluded every remaining row with exact arithmetic. This includes independent reproduction of the previously reported range through 120. The search procedure and its review are recorded in [log.md](log.md). This finite result has not been formalized in Lean. Neither the universal lower bound nor the full unrestricted four-run exclusion follows from it.

**Lean-verified** in Proof.lean, Boomerang.Four.multiplier_class shows that any hypothetical Four N s x y with N=B(B+1) has rational multiplier L=(N³+sN²+xy(N+s−x))/N³ with neither L nor NL a rational square. This leaves other square classes unresolved.

**Lean-verified** in Proof.lean, Projection.pronic_denominator bounds every reduced denominator of r/q by (2m)^(2^(k−2)−1) if q is a prime power, B or B+1 is mq, and there is a balanced shorter return of k runs. Projection.four_power_bound forces 13q<64m⁷ for a return of at most four runs under those conditions.

[Four runs with small cofactor](power-check.md) uses the denominator bounds and [an independent integer checker](verify_power.py) to exclude at most four runs for all B or B+1 equal to m p^e with 1≤m≤100, any prime p and any e≥1. This is an informal computational proof. Longer lists and larger cofactors remain separate.
