import OMAReductions.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1

-- Split by the colors observed along a finite decision tree.
-- Each alternative fixes the cells on one path. The blocks group
-- consecutive paths so each smaller case can be checked independently.
namespace OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2

def H1 : Prop :=
  ∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 109) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 109 → r i = false) →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 102) = false →
    ((r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = true ∧ r (Fin.ofNat 217 112) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 128) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 128) = false) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = false ∧ r (Fin.ofNat 217 112) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 88) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 84) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 80) = true) ∨
     (r (Fin.ofNat 217 114) = true ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 92) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 88) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 80) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = true ∧ r (Fin.ofNat 217 128) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = true ∧ r (Fin.ofNat 217 128) = false ∧ r (Fin.ofNat 217 122) = true)) →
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
    ((r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = true ∧ r (Fin.ofNat 217 128) = false ∧ r (Fin.ofNat 217 122) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 116) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 104) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 104) = false ∧ r (Fin.ofNat 217 110) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 104) = false ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 94) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = true ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 100) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 104) = false ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 94) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = true ∧ r (Fin.ofNat 217 132) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = true ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 116) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = true ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 112) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = true ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 118) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = true ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 116) = false ∧ r (Fin.ofNat 217 112) = false ∧ r (Fin.ofNat 217 118) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = true ∧ r (Fin.ofNat 217 110) = true)) →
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
    ((r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = true ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 106) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = true ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 118) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = true ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 118) = false ∧ r (Fin.ofNat 217 122) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = true ∧ r (Fin.ofNat 217 110) = false ∧ r (Fin.ofNat 217 106) = false ∧ r (Fin.ofNat 217 118) = false ∧ r (Fin.ofNat 217 122) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = true ∧ r (Fin.ofNat 217 138) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = true ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 123) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = true ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 123) = false ∧ r (Fin.ofNat 217 117) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = true ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 123) = false ∧ r (Fin.ofNat 217 117) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 60) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 60) = false ∧ r (Fin.ofNat 217 48) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 60) = false ∧ r (Fin.ofNat 217 48) = false ∧ r (Fin.ofNat 217 78) = true)) →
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
    ((r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 60) = false ∧ r (Fin.ofNat 217 48) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 66) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = true ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 60) = false ∧ r (Fin.ofNat 217 48) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 66) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = true ∧ r (Fin.ofNat 217 144) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = true ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 156) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = true ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 156) = false ∧ r (Fin.ofNat 217 168) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = true ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 156) = false ∧ r (Fin.ofNat 217 168) = false ∧ r (Fin.ofNat 217 150) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = true ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 156) = false ∧ r (Fin.ofNat 217 168) = false ∧ r (Fin.ofNat 217 150) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = true ∧ r (Fin.ofNat 217 150) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = true ∧ r (Fin.ofNat 217 150) = false ∧ r (Fin.ofNat 217 162) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = true ∧ r (Fin.ofNat 217 150) = false ∧ r (Fin.ofNat 217 162) = false) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 144) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 150) = true) ∨
     (r (Fin.ofNat 217 114) = false ∧ r (Fin.ofNat 217 126) = false ∧ r (Fin.ofNat 217 90) = false ∧ r (Fin.ofNat 217 132) = false ∧ r (Fin.ofNat 217 84) = false ∧ r (Fin.ofNat 217 138) = false ∧ r (Fin.ofNat 217 78) = false ∧ r (Fin.ofNat 217 72) = false ∧ r (Fin.ofNat 217 144) = false ∧ r (Fin.ofNat 217 150) = false)) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

theorem main : H1 → H2 → H3 → H4 → OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1.H4 := by
  intro p1 p2 p3 p4 r h108 h109 gap h96 h120 h102 noRed noBlue
  cases q1 : r (Fin.ofNat 217 114) with
  | false =>
    cases q2 : r (Fin.ofNat 217 126) with
    | false =>
      cases q3 : r (Fin.ofNat 217 90) with
      | false =>
        cases q4 : r (Fin.ofNat 217 132) with
        | false =>
          cases q5 : r (Fin.ofNat 217 84) with
          | false =>
            cases q6 : r (Fin.ofNat 217 138) with
            | false =>
              cases q7 : r (Fin.ofNat 217 78) with
              | false =>
                cases q8 : r (Fin.ofNat 217 72) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 144) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 150) with
                    | false =>
                      exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩)))))))))))) noRed noBlue
                    | true =>
                      exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩)))))))))))) noRed noBlue
                  | true =>
                    exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩))))))))))) noRed noBlue
                | true =>
                  cases q9 : r (Fin.ofNat 217 150) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 162) with
                    | false =>
                      exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩)))))))))) noRed noBlue
                    | true =>
                      exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩))))))))) noRed noBlue
                  | true =>
                    exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩)))))))) noRed noBlue
              | true =>
                cases q8 : r (Fin.ofNat 217 144) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 156) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 168) with
                    | false =>
                      cases q11 : r (Fin.ofNat 217 150) with
                      | false =>
                        exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩))))))) noRed noBlue
                      | true =>
                        exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩)))))) noRed noBlue
                    | true =>
                      exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩))))) noRed noBlue
                  | true =>
                    exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩)))) noRed noBlue
                | true =>
                  exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))) noRed noBlue
            | true =>
              cases q7 : r (Fin.ofNat 217 72) with
              | false =>
                cases q8 : r (Fin.ofNat 217 60) with
                | false =>
                  cases q9 : r (Fin.ofNat 217 48) with
                  | false =>
                    cases q10 : r (Fin.ofNat 217 78) with
                    | false =>
                      cases q11 : r (Fin.ofNat 217 66) with
                      | false =>
                        exact p4 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩)) noRed noBlue
                      | true =>
                        exact p4 r h108 h109 gap h96 h120 h102 (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11⟩) noRed noBlue
                    | true =>
                      exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9, q10⟩))))))))))) noRed noBlue
                  | true =>
                    exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8, q9⟩))))))))))) noRed noBlue
                | true =>
                  exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))))))) noRed noBlue
              | true =>
                exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩))))))))) noRed noBlue
          | true =>
            cases q6 : r (Fin.ofNat 217 138) with
            | false =>
              cases q7 : r (Fin.ofNat 217 123) with
              | false =>
                cases q8 : r (Fin.ofNat 217 117) with
                | false =>
                  exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))))) noRed noBlue
                | true =>
                  exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))))))) noRed noBlue
              | true =>
                exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))) noRed noBlue
            | true =>
              exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))) noRed noBlue
        | true =>
          cases q5 : r (Fin.ofNat 217 110) with
          | false =>
            cases q6 : r (Fin.ofNat 217 106) with
            | false =>
              cases q7 : r (Fin.ofNat 217 118) with
              | false =>
                cases q8 : r (Fin.ofNat 217 122) with
                | false =>
                  exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))) noRed noBlue
                | true =>
                  exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))) noRed noBlue
              | true =>
                exact p3 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)) noRed noBlue
            | true =>
              exact p3 r h108 h109 gap h96 h120 h102 (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩) noRed noBlue
          | true =>
            exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5⟩))))))))))) noRed noBlue
      | true =>
        cases q4 : r (Fin.ofNat 217 132) with
        | false =>
          cases q5 : r (Fin.ofNat 217 116) with
          | false =>
            cases q6 : r (Fin.ofNat 217 112) with
            | false =>
              cases q7 : r (Fin.ofNat 217 118) with
              | false =>
                exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩))))))))))) noRed noBlue
              | true =>
                exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))))))) noRed noBlue
            | true =>
              exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))))))) noRed noBlue
          | true =>
            exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)))))))) noRed noBlue
        | true =>
          exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩))))))) noRed noBlue
    | true =>
      cases q3 : r (Fin.ofNat 217 112) with
      | false =>
        cases q4 : r (Fin.ofNat 217 100) with
        | false =>
          cases q5 : r (Fin.ofNat 217 116) with
          | false =>
            cases q6 : r (Fin.ofNat 217 104) with
            | false =>
              cases q7 : r (Fin.ofNat 217 110) with
              | false =>
                cases q8 : r (Fin.ofNat 217 94) with
                | false =>
                  exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩)))))) noRed noBlue
                | true =>
                  exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7, q8⟩))))) noRed noBlue
              | true =>
                exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))) noRed noBlue
            | true =>
              exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))) noRed noBlue
          | true =>
            exact p2 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)) noRed noBlue
        | true =>
          cases q5 : r (Fin.ofNat 217 128) with
          | false =>
            cases q6 : r (Fin.ofNat 217 122) with
            | false =>
              exact p2 r h108 h109 gap h96 h120 h102 (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩) noRed noBlue
            | true =>
              exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr ⟨q1, q2, q3, q4, q5, q6⟩))))))))))) noRed noBlue
          | true =>
            exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩))))))))))) noRed noBlue
      | true =>
        exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3⟩)))))))))) noRed noBlue
  | true =>
    cases q2 : r (Fin.ofNat 217 100) with
    | false =>
      cases q3 : r (Fin.ofNat 217 92) with
      | false =>
        cases q4 : r (Fin.ofNat 217 112) with
        | false =>
          cases q5 : r (Fin.ofNat 217 88) with
          | false =>
            cases q6 : r (Fin.ofNat 217 84) with
            | false =>
              cases q7 : r (Fin.ofNat 217 80) with
              | false =>
                exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩))))))))) noRed noBlue
              | true =>
                exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6, q7⟩)))))))) noRed noBlue
            | true =>
              exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5, q6⟩))))))) noRed noBlue
          | true =>
            exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)))))) noRed noBlue
        | true =>
          exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩))))) noRed noBlue
      | true =>
        cases q4 : r (Fin.ofNat 217 112) with
        | false =>
          cases q5 : r (Fin.ofNat 217 128) with
          | false =>
            exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩)))) noRed noBlue
          | true =>
            exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inr (Or.inl ⟨q1, q2, q3, q4, q5⟩))) noRed noBlue
        | true =>
          exact p1 r h108 h109 gap h96 h120 h102 (Or.inr (Or.inl ⟨q1, q2, q3, q4⟩)) noRed noBlue
    | true =>
      exact p1 r h108 h109 gap h96 h120 h102 (Or.inl ⟨q1, q2⟩) noRed noBlue

end OMA.R_Green14_W_3_15_R1_H2_R1_H4_R1_H1_R1_H1_R1_H4_R2
