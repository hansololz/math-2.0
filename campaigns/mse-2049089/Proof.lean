import Mathlib

/- Local goal from lefttosolve2/open-math-agents, statements/mse-2049089.lean.
   Ed Pegg's question, formalized for Vol Case. See problem.md for the source.
   Target is an unproved proposition. -/
namespace Packing38

def side (i : Fin 38) : ℝ := (i.val : ℝ) + 1

def Target : Prop :=
    ∃ x y : Fin 38 → ℝ,
      (∀ i, 0 ≤ x i ∧ x i + side i ≤ 138 ∧
            0 ≤ y i ∧ y i + side i ≤ 138) ∧
      (∀ i j, i ≠ j →
        x i + side i ≤ x j ∨ x j + side j ≤ x i ∨
        y i + side i ≤ y j ∨ y j + side j ≤ y i)

#print Target

end Packing38
