import Mathlib

theorem consecutive_even (n : ℕ) : 2 ∣ n * (n + 1) := by
  rcases Nat.even_or_odd n with h | h
  · exact dvd_mul_of_dvd_left (even_iff_two_dvd.mp h) _
  · have he : Even (n + 1) := by
      obtain ⟨k, hk⟩ := h
      exact ⟨k + 1, by omega⟩
    exact dvd_mul_of_dvd_right (even_iff_two_dvd.mp he) _

#print axioms consecutive_even
