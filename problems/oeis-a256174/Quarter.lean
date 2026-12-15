import Proof

/- The strengthened prefix bounds are now part of Proof.lean.
   Keep the former four_sides interface for separate imports. -/
namespace Boomerang.Rounding

lemma four_sides {n : ℕ} {v : Point} {L : ℚ} (hn : 0 < n) (pre : Path n origin v)
    {b : ℚ} (post : Path n v ⟨L,L,b,b⟩) :
    4*|error n v| ≤ n*(L-1)^2 := by
  obtain ⟨hx,hy,_⟩ := sandwich hn pre (by norm_num [origin]) (by norm_num [origin])
  change 1 ≤ v.x at hx
  change 1 ≤ v.y at hy
  have hl : v.x ≤ L := (sandwich hn post (by linarith) (by linarith)).1
  linarith only [sharp_sides hn pre post,
    mul_le_mul_of_nonneg_right (hx.trans hl) (abs_nonneg (error n v))]

#print four_sides
#print axioms four_sides
#print prefix_quarter
#print axioms prefix_quarter
end Boomerang.Rounding
