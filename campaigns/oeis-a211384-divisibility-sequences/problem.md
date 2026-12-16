# oeis-a211384

Source https://lefttosolve.com/p/oeis-a211384
Recorded 2026-12-15

## Exact statement

For every composite integer n > 1, a(n) = a(n−1) + 1 if and only if n is 10 or 25. This is J. Lowell's 2020 conjecture for [OEIS A211384](https://oeis.org/A211384).

## Status and references

At the [2026-12-15 audit](log.md) the [root](https://lefttosolve.com/p/oeis-a211384) was listed as open. The [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/statements/oeis-a211384.lean) agrees with OEIS. The [suggested H3 step](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H2.R1.H3) is one of five remaining terminal goals. Its proof alone would leave other branches open.

## Research status on 2026-12-16 UTC

**The conjecture remains open in this campaign.** At 07:25 UTC the
[root API](https://lefttosolve.com/api/problems/oeis-a211384) had no
solution, the [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384)
still listed five needed leaves, and the public
[statement and reductions](https://github.com/lefttosolve2/open-math-agents/tree/af2c154ce8e62b00c678b16b974b7a634a443089)
were unchanged from the revision used in [Proof.lean](Proof.lean).
The [OEIS entry](https://oeis.org/A211384) still lists the conjecture.
This search cannot rule out private, recent or unindexed work.

The main open prime-power step has a shorter equivalent form.
**If a unit jump ends at a prime power, must the index also be a
prime power?** Here primes count as prime powers. The equivalence,
including every small case, is verified locally as `Lowell.h3_iff`.
See [the proof and exponent bounds](power-transfer.md).

| Result | Evidence and scope |
| --- | --- |
| Through 100,000,000, the only composite unit jumps are at 10 and 25. | [Two exact recurrence passes](verification.csv), finite evidence. The [H3 check](h3.csv) found no index satisfying all its premises. |
| All odd indices \(3^i5^j7^k>7\) have a unit jump exactly at 25. | [Lean-verified locally](smooth.md). The extension to odd composites with no prime factor above 53 uses finite computations. |
| For 962 of the 1229 primes up to 10000, every exponent at least two is settled. | [Gcd witnesses](all-exponents.csv), the direct scan and the formal family theorem. The known exception is \(5^2\). |
| Terms with fewer than any fixed number of distinct prime factors have natural density zero. | [Lean-verified locally](factor-density.md). In particular this holds for jumps to prime powers. |
| \(A(n)/n^3\to\infty\) and reciprocal moduli at composite indices have finite sum. | [Lean-verified locally](growth.md). The stronger growth claim for every polynomial has an informal argument. |
| The upper asymptotic density of all unit jumps is below 23.539 percent. | [Congruence argument](density.md) plus two finite computations. This is a bound over all indices, without a random-residue assumption. |

The [46 audited statements](lean-audit.md) were checked locally with
Lean and Mathlib 4.36.0. The tracker's
upstream revision pins 4.33.1. See [reproduction instructions](reproduce.md),
[next questions](queue.md) and the [full research log](log.md).

## Definitions and quantifiers

Start with a(1) = 1 and a(2) = 3. For n > 2, take the least multiple of the LCM of a(d) for all positive proper divisors d of n that strictly exceeds a(n−1).

## Suggested starting step

[H3 in the audited reduction](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/reductions/oeis-a211384.R1.H1.R1.H2.R1.lean) concerns a composite prime power candidate a(n−1)+1 at an odd index n with at least two distinct prime factors. The other assumptions and the exact conclusion are below.

```lean
def H3 : Prop := ∀ n : ℕ, 26 ≤ n → ¬ 2 ∣ n → ¬ IsPrimePow n →
  ¬ (a (n - 1) + 1).Prime → IsPrimePow (a (n - 1) + 1) →
  ¬ 15 ∣ n → ¬ 33 ∣ n →
  (∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d) →
  (∀ d : ℕ, d < n → d ∣ n → Nat.Coprime (a d) (a (n - 1))) →
  ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n / p) ∣ a (n - 1) + 1
```
