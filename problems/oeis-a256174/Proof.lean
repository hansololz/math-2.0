import Mathlib

/- Local goals from lefttosolve2/open-math-agents.
   statements/oeis-a256174.lean by Sudharsan Rajendiran.
   reductions/oeis-a256174.R1.H2.R1.lean by minimumnz.
   See problem.md for the sources. Neither goal is proved here. -/
namespace Boomerang

def run (n : ℕ) (w : List Bool) : ℚ :=
  w.foldl (fun x op => if op then x + 1 / (n : ℚ) else x⁻¹) 1

noncomputable def a (n : ℕ) : ℕ :=
  sInf {k | ∃ w : List Bool, w.length = k ∧ w.head? = some true ∧ run n w = 1}

def Target : Prop := ∀ b : ℕ, 1 ≤ b → a (b * (b + 1)) = 2 * (b + 1)

def ShortReturn : Prop :=
  ∀ b : ℕ, 0 < b →
  (∀ p e : ℕ, p.Prime → p ^ e ∣ b * (b + 1) → p ^ e < b) →
  (∀ p e : ℕ, p.Prime → 0 < e → b = 3 * p ^ e ∨ b + 1 = 3 * p ^ e → p ∣ 1059118675701801114400) →
  ∀ rs : List ℕ, rs ≠ [] → rs.length ≤ 4 → (∀ r ∈ rs, 0 < r) →
  let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
  t.1 = t.2 → t.1 < b → rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r / (b * (b + 1):ℕ)) 1 ≠ 1

#print Target
#print ShortReturn

end Boomerang
