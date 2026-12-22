import OMAReductions.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2_H4_R1

-- Split by the colors observed along a finite decision tree.
-- Each alternative fixes the cells on one path. The blocks group
-- consecutive paths so each smaller case can be checked independently.
namespace OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2_H4_R1_H4_R1

def H1 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 109) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 109 → r i = false) →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 114) = false →
    r (Fin.ofNat 217 126) = false →
    r (Fin.ofNat 217 90) = false →
    r (Fin.ofNat 217 132) = false →
    r (Fin.ofNat 217 84) = false →
    r (Fin.ofNat 217 138) = false →
    r (Fin.ofNat 217 78) = false →
    r (Fin.ofNat 217 72) = true →
    r (Fin.ofNat 217 150) = false →
    r (Fin.ofNat 217 162) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H2 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 109) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 109 → r i = false) →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 114) = false →
    r (Fin.ofNat 217 126) = false →
    r (Fin.ofNat 217 90) = false →
    r (Fin.ofNat 217 132) = false →
    r (Fin.ofNat 217 84) = false →
    r (Fin.ofNat 217 138) = false →
    r (Fin.ofNat 217 78) = false →
    r (Fin.ofNat 217 72) = false →
    r (Fin.ofNat 217 144) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H3 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 109) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 109 → r i = false) →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 114) = false →
    r (Fin.ofNat 217 126) = false →
    r (Fin.ofNat 217 90) = false →
    r (Fin.ofNat 217 132) = false →
    r (Fin.ofNat 217 84) = false →
    r (Fin.ofNat 217 138) = false →
    r (Fin.ofNat 217 78) = false →
    r (Fin.ofNat 217 72) = false →
    r (Fin.ofNat 217 144) = false →
    r (Fin.ofNat 217 150) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H4 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 109) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 109 → r i = false) →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 114) = false →
    r (Fin.ofNat 217 126) = false →
    r (Fin.ofNat 217 90) = false →
    r (Fin.ofNat 217 132) = false →
    r (Fin.ofNat 217 84) = false →
    r (Fin.ofNat 217 138) = false →
    r (Fin.ofNat 217 78) = false →
    r (Fin.ofNat 217 72) = false →
    r (Fin.ofNat 217 144) = false →
    r (Fin.ofNat 217 150) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

theorem main : H1 → H2 → H3 → H4 → OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2_H4_R1.H4 := by
  intro p1 p2 p3 p4 r h108 h109 gap h96 h120 h102 covered noRed noBlue
  rcases covered with u | u | u | u
  · rcases u with ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩
    exact p1 r h108 h109 gap h96 h120 h102 c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 noRed noBlue
  · rcases u with ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9⟩
    exact p2 r h108 h109 gap h96 h120 h102 c1 c2 c3 c4 c5 c6 c7 c8 c9 noRed noBlue
  · rcases u with ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩
    exact p3 r h108 h109 gap h96 h120 h102 c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 noRed noBlue
  · rcases u with ⟨c1, c2, c3, c4, c5, c6, c7, c8, c9, c10⟩
    exact p4 r h108 h109 gap h96 h120 h102 c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 noRed noBlue

end OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2_H4_R1_H4_R1
