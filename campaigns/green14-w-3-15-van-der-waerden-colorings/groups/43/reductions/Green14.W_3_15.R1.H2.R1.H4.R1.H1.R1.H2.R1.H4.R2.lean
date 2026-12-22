import OMAReductions.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1

-- Split by the colors observed along a finite decision tree.
-- Each alternative fixes the cells on one path. The blocks group
-- consecutive paths so each smaller case can be checked independently.
namespace OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2

def H1 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 110) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 110 → r i = false) →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 103) = false →
    ((r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = true) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = true ∧ r (Fin.ofNat 217 129) = true) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = true ∧ r (Fin.ofNat 217 129) = false) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = false ∧ r (Fin.ofNat 217 101) = true) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 89) = true) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 89) = false ∧ r (Fin.ofNat 217 85) = true) ∨
     (r (Fin.ofNat 217 115) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 93) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 89) = false ∧ r (Fin.ofNat 217 85) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = true ∧ r (Fin.ofNat 217 129) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = true ∧ r (Fin.ofNat 217 129) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 117) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 105) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 105) = false ∧ r (Fin.ofNat 217 111) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = true ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 101) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 105) = false ∧ r (Fin.ofNat 217 111) = false)) →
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
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 119) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = true ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 117) = false ∧ r (Fin.ofNat 217 113) = false ∧ r (Fin.ofNat 217 119) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 94) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 94) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = false ∧ r (Fin.ofNat 217 118) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = true ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 124) = false ∧ r (Fin.ofNat 217 118) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = true)) →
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
    ((r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 61) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 61) = false ∧ r (Fin.ofNat 217 49) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 61) = false ∧ r (Fin.ofNat 217 49) = false ∧ r (Fin.ofNat 217 79) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 61) = false ∧ r (Fin.ofNat 217 49) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 67) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = true ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 61) = false ∧ r (Fin.ofNat 217 49) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 67) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = true ∧ r (Fin.ofNat 217 145) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = true ∧ r (Fin.ofNat 217 145) = false ∧ r (Fin.ofNat 217 157) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = true ∧ r (Fin.ofNat 217 145) = false ∧ r (Fin.ofNat 217 157) = false ∧ r (Fin.ofNat 217 169) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = true ∧ r (Fin.ofNat 217 145) = false ∧ r (Fin.ofNat 217 157) = false ∧ r (Fin.ofNat 217 169) = false ∧ r (Fin.ofNat 217 151) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = true ∧ r (Fin.ofNat 217 145) = false ∧ r (Fin.ofNat 217 157) = false ∧ r (Fin.ofNat 217 169) = false ∧ r (Fin.ofNat 217 151) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 73) = true ∧ r (Fin.ofNat 217 151) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 73) = true ∧ r (Fin.ofNat 217 151) = false ∧ r (Fin.ofNat 217 163) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 73) = true ∧ r (Fin.ofNat 217 151) = false ∧ r (Fin.ofNat 217 163) = false) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 145) = true) ∨
     (r (Fin.ofNat 217 115) = false ∧ r (Fin.ofNat 217 127) = false ∧ r (Fin.ofNat 217 91) = false ∧ r (Fin.ofNat 217 133) = false ∧ r (Fin.ofNat 217 85) = false ∧ r (Fin.ofNat 217 139) = false ∧ r (Fin.ofNat 217 79) = false ∧ r (Fin.ofNat 217 73) = false ∧ r (Fin.ofNat 217 145) = false)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

theorem main : H1 → H2 → H3 → OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1.H4 := by
  intro p1 p2 p3 r h108 h110 gap h97 h121 h103 noRed noBlue
  cases q1 : r (Fin.ofNat 217 115) with
  | false =>
    cases q2 : r (Fin.ofNat 217 127) with
    | false =>
      cases q3 : r (Fin.ofNat 217 91) with
      | false =>
        cases q4 : r (Fin.ofNat 217 133) with
        | false =>
          cases q5 : r (Fin.ofNat 217 85) with
          | false =>
            cases q6 : r (Fin.ofNat 217 139) with
            | false =>
              cases q7 : r (Fin.ofNat 217 79) with
              | false =>
                cases q8 : r (Fin.ofNat 217 73) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 145) with
                  | false =>
                    exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩)))))))))))))) noRed noBlue
                  | true =>
                    exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩)))))))))))))) noRed noBlue
                | true =>
                  cases q9 : r (Fin.ofNat 217 151) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 163) with
                    | false =>
                      exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩))))))))))))) noRed noBlue
                    | true =>
                      exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩)))))))))))) noRed noBlue
                  | true =>
                    exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩))))))))))) noRed noBlue
              | true =>
                cases q8 : r (Fin.ofNat 217 145) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 157) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 169) with
                    | false =>
                      cases q11 : r (Fin.ofNat 217 151) with
                      | false =>
                        exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩)))))))))) noRed noBlue
                      | true =>
                        exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩))))))))) noRed noBlue
                    | true =>
                      exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩)))))))) noRed noBlue
                  | true =>
                    exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩))))))) noRed noBlue
                | true =>
                  exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))) noRed noBlue
            | true =>
              cases q7 : r (Fin.ofNat 217 73) with
              | false =>
                cases q8 : r (Fin.ofNat 217 61) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 49) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 79) with
                    | false =>
                      cases q11 : r (Fin.ofNat 217 67) with
                      | false =>
                        exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩))))) noRed noBlue
                      | true =>
                        exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩)))) noRed noBlue
                    | true =>
                      exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩))) noRed noBlue
                  | true =>
                    exact p3 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩)) noRed noBlue
                | true =>
                  exact p3 r h108 h110 gap h97 h121 h103 (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩) noRed noBlue
              | true =>
                exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))))))))))) noRed noBlue
          | true =>
            cases q6 : r (Fin.ofNat 217 139) with
            | false =>
              cases q7 : r (Fin.ofNat 217 124) with
              | false =>
                cases q8 : r (Fin.ofNat 217 118) with
                | false =>
                  exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))))))))))) noRed noBlue
                | true =>
                  exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))))))))))))) noRed noBlue
              | true =>
                exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))))))))) noRed noBlue
            | true =>
              exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))))))))) noRed noBlue
        | true =>
          cases q5 : r (Fin.ofNat 217 100) with
          | false =>
            cases q6 : r (Fin.ofNat 217 88) with
            | false =>
              cases q7 : r (Fin.ofNat 217 106) with
              | false =>
                cases q8 : r (Fin.ofNat 217 94) with
                | false =>
                  exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))))))) noRed noBlue
                | true =>
                  exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))))))))) noRed noBlue
              | true =>
                exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))))) noRed noBlue
            | true =>
              exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))))) noRed noBlue
          | true =>
            exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)))))) noRed noBlue
      | true =>
        cases q4 : r (Fin.ofNat 217 133) with
        | false =>
          cases q5 : r (Fin.ofNat 217 117) with
          | false =>
            cases q6 : r (Fin.ofNat 217 113) with
            | false =>
              cases q7 : r (Fin.ofNat 217 119) with
              | false =>
                exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩))))) noRed noBlue
              | true =>
                exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))) noRed noBlue
            | true =>
              exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))) noRed noBlue
          | true =>
            exact p2 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)) noRed noBlue
        | true =>
          exact p2 r h108 h110 gap h97 h121 h103 (Or.inl ⟨q1, q2, q3, q4⟩) noRed noBlue
    | true =>
      cases q3 : r (Fin.ofNat 217 113) with
      | false =>
        cases q4 : r (Fin.ofNat 217 101) with
        | false =>
          cases q5 : r (Fin.ofNat 217 117) with
          | false =>
            cases q6 : r (Fin.ofNat 217 105) with
            | false =>
              cases q7 : r (Fin.ofNat 217 111) with
              | false =>
                exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6, q7⟩))))))))))))) noRed noBlue
              | true =>
                exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩))))))))))))) noRed noBlue
            | true =>
              exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩)))))))))))) noRed noBlue
          | true =>
            exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩))))))))))) noRed noBlue
        | true =>
          cases q5 : r (Fin.ofNat 217 129) with
          | false =>
            exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)))))))))) noRed noBlue
          | true =>
            exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩))))))))) noRed noBlue
      | true =>
        exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3⟩)))))))) noRed noBlue
  | true =>
    cases q2 : r (Fin.ofNat 217 113) with
    | false =>
      cases q3 : r (Fin.ofNat 217 93) with
      | false =>
        cases q4 : r (Fin.ofNat 217 101) with
        | false =>
          cases q5 : r (Fin.ofNat 217 89) with
          | false =>
            cases q6 : r (Fin.ofNat 217 85) with
            | false =>
              exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))))) noRed noBlue
            | true =>
              exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩)))))) noRed noBlue
          | true =>
            exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩))))) noRed noBlue
        | true =>
          exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩)))) noRed noBlue
      | true =>
        cases q4 : r (Fin.ofNat 217 129) with
        | false =>
          exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩))) noRed noBlue
        | true =>
          exact p1 r h108 h110 gap h97 h121 h103 (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩)) noRed noBlue
    | true =>
      exact p1 r h108 h110 gap h97 h121 h103 (Or.inl ⟨q1, q2⟩) noRed noBlue

end OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H2_R1_H4_R2
