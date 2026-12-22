import OMAReductions.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2

-- Split by the colors observed along a finite decision tree.
-- Each alternative fixes the cells on one path. The blocks group
-- consecutive paths so each smaller case can be checked independently.
namespace OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2_H2_R1

def H1 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 110) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 110 → r i = false) →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 103) = false →
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = true)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H2 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 110) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 110 → r i = false) →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 103) = false →
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 119) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 119) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = true)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H3 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 110) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 110 → r i = false) →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 103) = false →
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 94) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 94) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = true)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

def H4 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 110) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 110 → r i = false) →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 103) = false →
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = false ∧ r (Fin.ofNat 217 118) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = false ∧ r (Fin.ofNat 217 118) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = true)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

theorem main : H1 → H2 → H3 → H4 → OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2.H2 := by
  intro p1 p2 p3 p4 r h108 h110 gap h97 h121 h103 covered noRed noBlue
  rcases covered with u | u | u | u | u | u | u | u | u | u | u | u | u | u | u
  · exact p1 r h108 h110 gap h97 h121 h103 (Or.inl u) noRed noBlue
  · exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl u)) noRed noBlue
  · exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr u)) noRed noBlue
  · exact p2 r h108 h110 gap h97 h121 h103 (Or.inl u) noRed noBlue
  · exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl u)) noRed noBlue
  · exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl u))) noRed noBlue
  · exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr u))) noRed noBlue
  · exact p3 r h108 h110 gap h97 h121 h103 (Or.inl u) noRed noBlue
  · exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl u)) noRed noBlue
  · exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl u))) noRed noBlue
  · exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr u))) noRed noBlue
  · exact p4 r h108 h110 gap h97 h121 h103 (Or.inl u) noRed noBlue
  · exact p4 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl u)) noRed noBlue
  · exact p4 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl u))) noRed noBlue
  · exact p4 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr u))) noRed noBlue

end OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2_H2_R1
