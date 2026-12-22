import Coverage217
import Kernel218

namespace W217

/-- Either choice at 218 would create a forbidden progression. -/
def Blocked (c : Nat → Bool) : Prop :=
    (∃ d : Fin 109, 0 < d.val ∧ c (217-2*d.val) = true ∧ c (217-d.val) = true) ∧
    (∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14, c (217-(14-t.val)*d.val) = false)

set_option maxHeartbeats 8000000 in
theorem catalogue_blocks {m : Nat} (hm : catalogue m) :
    Blocked m.testBit ∧ Blocked (flip m.testBit) := by
  unfold catalogue at hm
  rcases hm with rfl
  all_goals unfold Blocked
  all_goals decide +kernel

theorem transport {c q : Nat → Bool} (eq : ∀ i, i < 217 → c i = q i)
    (h : Blocked q) : Blocked c := by
  obtain ⟨⟨d,hd,a,b⟩,⟨e,he,run⟩⟩ := h
  refine ⟨⟨d,hd,?_,?_⟩,⟨e,he,?_⟩⟩
  · rw [eq _ (by omega)]
    exact a
  · rw [eq _ (by omega)]
    exact b
  · intro t
    have mul := Nat.mul_pos (by omega : 0 < 14-t.val) he
    rw [eq _ (by omega)]
    exact run t

theorem cannot_extend {c : Nat → Bool} (bad : Listed catalogue c ∨ Listed catalogue (flip c)) :
    Blocked c := by
  rcases bad with ⟨m,hm,ok⟩ | ⟨m,hm,ok⟩
  · exact transport ok (catalogue_blocks hm).1
  · apply transport _ (catalogue_blocks hm).2
    intro i hi
    have h := ok (216-i) (by omega)
    unfold flip at *
    rw [show 216-(216-i) = i by omega] at h
    exact h

theorem no_218 (cover : ∀ c, NoRedTriples c → NoBlueRuns c →
    Listed catalogue c ∨ Listed catalogue (flip c)) (c : Nat → Bool)
    (hr : W218.NoRedTriples c) (hb : W218.NoBlueRuns c) : False := by
  have r : NoRedTriples c := by
    intro a d hd h
    exact hr a d hd (Nat.lt_trans h (by decide : board < W218.board))
  have b : NoBlueRuns c := by
    intro a d hd h
    exact hb a d hd (Nat.lt_trans h (by decide : board < W218.board))
  obtain ⟨⟨d,hd,x,y⟩,⟨e,he,run⟩⟩ := cannot_extend (cover c r b)
  cases last : c 217 with
  | true =>
    have fin : 217-2*d.val+2*d.val = 217 := by omega
    have mid : 217-2*d.val+d.val = 217-d.val := by omega
    exact hr (217-2*d.val) d.val hd (by unfold W218.board; omega)
      ⟨x,mid.symm ▸ y,fin.symm ▸ last⟩
  | false =>
    obtain ⟨t,hit⟩ := hb (217-14*e.val) e.val he (by unfold W218.board; omega)
    by_cases stop : t.val = 14
    · rw [stop,show 217-14*e.val+14*e.val = 217 by omega,last] at hit
      contradiction
    · have bound := Nat.mul_le_mul_right e.val (show t.val ≤ 14 by omega)
      have eq : 217-(14-t.val)*e.val = 217-14*e.val+t.val*e.val := by
        rw [Nat.sub_mul]
        omega
      have miss := run ⟨t.val,by omega⟩
      change c (217-(14-t.val)*e.val) = false at miss
      rw [eq,hit] at miss
      contradiction

#print catalogue_blocks
#print axioms catalogue_blocks
#print cannot_extend
#print axioms cannot_extend
#print no_218
#print axioms no_218
end W217
