import Mathlib

/- Local statement only. Robert Israel's conjecture, formalized by @max-otc.
   lefttosolve2/open-math-agents, statements/oeis-a175799.lean
   Revision 14643411a09097b5da3c98744031b85ab11b9fab.
   Target records the proposition of main. No proof is claimed. -/
namespace OMA.S_oeis_a175799

open Polynomial

noncomputable def d (k : ℕ) : ℕ := ⌊Real.pi * 10 ^ k⌋₊ % 10

noncomputable def P (n : ℕ) : ℚ[X] :=
  ∑ k ∈ Finset.range (n + 1), C (d k : ℚ) * X ^ k

def Target : Prop := ∀ n : ℕ, 1 ≤ n → (P n).Separable

#print d
#print P
#print Target

end OMA.S_oeis_a175799
