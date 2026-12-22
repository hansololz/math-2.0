import Coverage217

/- The representative below is the reflection of the 217-cell example in
Tanbir Ahmed, Integers 9 (2009), Table 1. The low bit represents position 1.
https://math.colgate.edu/~integers/j6/j6.pdf#page=7
-/
namespace W217

def representative : Nat → Bool :=
  Nat.testBit 0x8808c10010803004042200180404008021416002080300180400

def SamePrefix (c q : Nat → Bool) : Prop := ∀ i, i < 217 → c i = q i

theorem distinct : ¬ SamePrefix representative (flip representative) := by
  intro h
  exact (by decide +kernel : representative 9 ≠ flip representative 9) (h 9 (by decide))

set_option maxHeartbeats 12000000 in
set_option maxRecDepth 16000 in
theorem example_valid : NoRedTriples representative ∧ NoBlueRuns representative := by
  have red : ∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ (representative a.val = true ∧ representative (a.val+d.val) = true ∧
        representative (a.val+2*d.val) = true) := by decide +kernel
  have blue : ∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ∃ t : Fin 15, representative (a.val+t.val*d.val) = true := by decide +kernel
  constructor
  · intro a d hd bound
    unfold board at bound
    exact red ⟨a,by omega⟩ ⟨d,by omega⟩ hd bound
  · intro a d hd bound
    unfold board at bound
    exact blue ⟨a,by omega⟩ ⟨d,by omega⟩ hd bound

theorem preserve {c q : Nat → Bool} (agree : SamePrefix c q)
    (ok : NoRedTriples q ∧ NoBlueRuns q) : NoRedTriples c ∧ NoBlueRuns c := by
  constructor
  · intro a d hd bound bad
    apply ok.1 a d hd bound
    unfold board at bound
    rw [agree a (by omega), agree (a+d) (by omega), agree (a+2*d) bound] at bad
    exact bad
  · intro a d hd bound
    obtain ⟨t,h⟩ := ok.2 a d hd bound
    have le := Nat.mul_le_mul_right d (show t.val ≤ 14 by omega)
    unfold board at bound
    refine ⟨t,?_⟩
    rw [agree _ (by omega)]
    exact h

theorem characterize
    (complete : ∀ c, NoRedTriples c → NoBlueRuns c →
      Listed catalogue c ∨ Listed catalogue (flip c)) (c : Nat → Bool) :
    (NoRedTriples c ∧ NoBlueRuns c) ↔
      SamePrefix c representative ∨ SamePrefix c (flip representative) := by
  constructor
  · intro ok
    rcases complete c ok.1 ok.2 with ⟨m,hm,h⟩ | ⟨m,hm,h⟩
    · unfold catalogue at hm
      subst m
      exact Or.inl h
    · unfold catalogue at hm
      subst m
      right
      intro i hi
      have h' := h (216-i) (by omega)
      unfold flip at *
      rw [show 216-(216-i) = i by omega] at h'
      exact h'
  · intro same
    rcases same with h | h
    · exact preserve h example_valid
    · exact preserve h ⟨flipRed example_valid.1,flipBlue example_valid.2⟩

#print distinct
#print axioms distinct
#print example_valid
#print axioms example_valid
#print characterize
#print axioms characterize
end W217
