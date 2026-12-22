# OEIS A338441

[Original sequence and conjecture](https://oeis.org/A338441) by Remy Sigrist, 2020-10-28, [Left to Solve](https://lefttosolve.com/p/oeis-a338441), [Lean](https://github.com/lefttosolve2/open-math-agents/blob/257c46b71d045853ec951fd3ff0916098cc1af33/statements/oeis-a338441.lean). Read 2026-12-21. Root and target oeis-a338441.

Let f map natural indices starting at 0 to distinct squarefree naturals. For every prime p, any first term in a run divisible by p is followed by exactly two more divisible terms and a nonmultiple. Assume f is lexicographically least among infinite sequences meeting these conditions. Must its range equal all squarefree numbers? The OEIS offset is 1. The extra index at 0 in Lean simply means the first element. At the initial index no predecessor is required. Squarefree excludes zero and includes one, matching the source.

Negation requires a valid lexicographic minimum and a squarefree d absent at every index. Starting with 1,2,6,30,15,5,3 gives legitimate initial runs for 2,3,5. The hypothesis is meaningful by greedy prefix extension with a distinct new prime per step.

## Exact pinned statement

```lean
namespace OMA.S_oeis_a338441

/-- Validity: injective, all terms squarefree, and for every prime p each maximal run of multiples of p
starting at index s has exactly the length 3. -/
def Valid (f : ℕ → ℕ) : Prop :=
  Function.Injective f ∧ (∀ i, Squarefree (f i)) ∧
  ∀ p : ℕ, p.Prime → ∀ s : ℕ, p ∣ f s → (s = 0 ∨ ¬ p ∣ f (s - 1)) →
    p ∣ f (s + 1) ∧ p ∣ f (s + 2) ∧ ¬ p ∣ f (s + 3)

/-- f is valid and no valid sequence is lexicographically smaller. -/
def IsLexMin (f : ℕ → ℕ) : Prop :=
  Valid f ∧ ∀ g : ℕ → ℕ, Valid g → ¬ Pi.Lex (· < ·) (· < ·) g f

theorem main : ∀ f : ℕ → ℕ, IsLexMin f → Set.range f = {n : ℕ | Squarefree n} := by
  sorry

end OMA.S_oeis_a338441

```
