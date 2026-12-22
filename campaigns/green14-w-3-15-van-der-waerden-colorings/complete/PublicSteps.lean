import RootReduction

/- A local bridge to the two actual top-level steps in Green14.W_3_15.R1.
   A progression with its last term at index 217 has exactly the earlier
   terms used by the merged reduction. No public step proofs are imported. -/
namespace Local218
open OMA.R_Green14_W_3_15_R1

def appendColor (r : Fin 217 → Bool) (last : Bool) (n : ℕ) : Bool :=
  if n < 217 then r (Fin.ofNat 217 n) else last

def Avoid (r : Fin 217 → Bool) (m : ℕ) (b : Bool) : Prop :=
  ∀ a d : Fin 217, 0 < d.val → a.val + m*d.val < 217 →
    ¬ ∀ t : Fin (m+1), r (Fin.ofNat 217 (a.val+t.val*d.val)) = b

def Ends (r : Fin 217 → Bool) (m : ℕ) (b : Bool) : Prop :=
  ∃ d : Fin (217 / m + 1), 0 < d.val ∧ ∀ t : Fin m,
    r (Fin.ofNat 217 (217 - (m-t.val)*d.val)) = b

theorem crossing {r : Fin 217 → Bool} {m : ℕ} (hm : 0 < m)
    {last b : Bool} (prior : Avoid r m b)
    {a d : ℕ} (hd : 0 < d) (he : a + m*d < 218)
    (mono : ∀ t : Fin (m+1), appendColor r last (a+t.val*d) = b) :
    last = b ∧ Ends r m b := by
  have md := Nat.mul_le_mul_right d (show 1 ≤ m from hm)
  rw [one_mul] at md
  have eq : a + m*d = 217 := by
    by_contra ne
    have lt : a + m*d < 217 := by omega
    apply prior ⟨a, by omega⟩ ⟨d, by omega⟩ hd lt
    intro t
    have mt := Nat.mul_le_mul_right d (show t.val ≤ m by omega)
    have small : a + t.val*d < 217 := by omega
    simpa [appendColor,small] using mono t
  constructor
  · have ht : appendColor r last (a+m*d) = b := mono ⟨m,by omega⟩
    simpa [eq,appendColor] using ht
  · have lim : d ≤ 217 / m := (Nat.le_div_iff_mul_le hm).mpr (by rw [mul_comm]; omega)
    refine ⟨⟨d,by omega⟩,hd,?_⟩
    intro t
    have mt := Nat.mul_lt_mul_of_pos_right t.isLt hd
    have small : a + t.val*d < 217 := by omega
    have ht : appendColor r last (a+t.val*d) = b := mono ⟨t.val,by omega⟩
    change r (Fin.ofNat 217 (217 - (m-t.val)*d)) = b
    rw [Nat.sub_mul, show 217-(m*d-t.val*d) = a+t.val*d by omega]
    simpa [appendColor,small] using ht

theorem forced (closed : ∀ c, W218.NoRedTriples c → W218.NoBlueRuns c → False)
    (r : Fin 217 → Bool) (hr : Avoid r 2 true) (hb : Avoid r 14 false)
    (last : Bool) :
    (last = true ∧ Ends r 2 true) ∨ (last = false ∧ Ends r 14 false) := by
  by_contra miss
  apply closed (appendColor r last)
  · intro a d hd he h
    apply miss
    left
    apply crossing (by decide : 0 < 2) hr hd he
    intro t
    fin_cases t
    · simpa using h.1
    · simpa using h.2.1
    · simpa using h.2.2
  · intro a d hd he
    by_contra fail
    apply miss
    right
    apply crossing (by decide : 0 < 14) hb hd he
    intro t
    exact Bool.eq_false_iff.mpr (fun hit => fail ⟨t,hit⟩)

theorem steps (closed : ∀ c, W218.NoRedTriples c → W218.NoBlueRuns c → False) :
    H1 ∧ H2 := by
  constructor
  · intro r hr hb
    rcases forced closed r hr hb true with ⟨_,h⟩ | ⟨h,_⟩
    · exact h
    · contradiction
  · intro r hr hb
    rcases forced closed r hr hb false with ⟨h,_⟩ | ⟨_,h⟩
    · contradiction
    · exact h

#print crossing
#print axioms crossing
#print steps
#print axioms steps
end Local218
