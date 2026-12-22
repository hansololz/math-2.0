import OMAReductions.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H4_R1_H4_R2_H4_R1

-- Subdivide the remaining colorings by the first red cell among
-- 119, 113, 123, with a final case if all are blue.
-- Each part suffices to force a fifteen-term blue progression after
-- extending the coloring by blue at 217.
namespace OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H4_R1_H4_R2_H4_R1_H1_R1

def H1 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 112) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 112 → r i = false) →
    r (Fin.ofNat 217 99) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 97) = true →
    r (Fin.ofNat 217 119) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H2 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 112) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 112 → r i = false) →
    r (Fin.ofNat 217 99) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 97) = true →
    r (Fin.ofNat 217 119) = false →
    r (Fin.ofNat 217 113) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H3 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 112) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 112 → r i = false) →
    r (Fin.ofNat 217 99) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 97) = true →
    r (Fin.ofNat 217 119) = false →
    r (Fin.ofNat 217 113) = false →
    r (Fin.ofNat 217 123) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H4 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 112) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 112 → r i = false) →
    r (Fin.ofNat 217 99) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 97) = true →
    r (Fin.ofNat 217 119) = false →
    r (Fin.ofNat 217 113) = false →
    r (Fin.ofNat 217 123) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

theorem main : H1 → H2 → H3 → H4 → OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H4_R1_H4_R2_H4_R1.H1 := by
  intro p1 p2 p3 p4 r h108 h112 gap h99 h105 h117 h101 h103 h107 h97 noRed noBlue
  by_cases q1 : r (Fin.ofNat 217 119) = true
  · exact p1 r h108 h112 gap h99 h105 h117 h101 h103 h107 h97 q1 noRed noBlue
  have b1 : r (Fin.ofNat 217 119) = false := Bool.eq_false_iff.mpr q1
  by_cases q2 : r (Fin.ofNat 217 113) = true
  · exact p2 r h108 h112 gap h99 h105 h117 h101 h103 h107 h97 b1 q2 noRed noBlue
  have b2 : r (Fin.ofNat 217 113) = false := Bool.eq_false_iff.mpr q2
  by_cases q3 : r (Fin.ofNat 217 123) = true
  · exact p3 r h108 h112 gap h99 h105 h117 h101 h103 h107 h97 b1 b2 q3 noRed noBlue
  have b3 : r (Fin.ofNat 217 123) = false := Bool.eq_false_iff.mpr q3
  exact p4 r h108 h112 gap h99 h105 h117 h101 h103 h107 h97 b1 b2 b3 noRed noBlue

end OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H4_R1_H4_R2_H4_R1_H1_R1
