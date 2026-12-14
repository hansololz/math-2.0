import Proof

namespace Boomerang.Rounding
open Projection

structure Point where
  x : ℚ
  y : ℚ
  a : ℚ
  b : ℚ

def origin : Point := ⟨1,1,0,0⟩
def flip (z : Point) : Point := ⟨z.y,z.x,z.b,z.a⟩
def X (n : ℕ) (z : Point) (r : ℕ) : Point :=
  ⟨z.x + r/(n:ℚ)*z.y,z.y,z.a+r,z.b⟩
def Y (n : ℕ) (z : Point) (r : ℕ) : Point :=
  ⟨z.x,z.y + r/(n:ℚ)*z.x,z.a,z.b+r⟩

def record (n : ℕ) (rs : List ℕ) : Point :=
  ⟨(shear n rs).1,(shear n rs).2,(totals rs).1,(totals rs).2⟩

inductive Path (n : ℕ) (u : Point) : Point → Prop
  | refl : Path n u u
  | horizontal {z : Point} : Path n u z → (r : ℕ) → Path n u (X n z r)
  | vertical {z : Point} : Path n u z → (r : ℕ) → Path n u (Y n z r)

variable {n : ℕ} {u v : Point}

lemma Path.swap (h : Path n u v) : Path n (flip u) (flip v) := by
  induction h with
  | refl => exact .refl
  | horizontal _ r ih => exact .vertical ih r
  | vertical _ r ih => exact .horizontal ih r

lemma record_cons (n r : ℕ) (rs : List ℕ) :
    record n (r::rs) = X n (flip (record n rs)) r := by
  simp [record,X,flip,shear,totals]

lemma before (n : ℕ) (rs : List ℕ) : Path n origin (record n rs) := by
  induction rs with
  | nil => simpa [record,origin,totals,shear] using (Path.refl (n:=n) (u:=origin))
  | cons r rs ih =>
    rw [record_cons]
    exact .horizontal ih.swap r

lemma after (n : ℕ) (ls rs : List ℕ) :
    Path n (record n rs) (record n (ls++rs)) ∨
    Path n (record n rs) (flip (record n (ls++rs))) := by
  induction ls with
  | nil => exact Or.inl .refl
  | cons r ls ih =>
    rw [List.cons_append,record_cons]
    rcases ih with h|h
    · exact Or.inr (.vertical h r)
    · exact Or.inl (.horizontal h r)

def error (n : ℕ) (z : Point) : ℚ := n*(z.x/z.y-1)-z.a+z.b
def potential (n : ℕ) (c : ℚ) (z : Point) : ℚ := error n z - n*(z.y/c + c/z.y)

lemma fixed (hn : 0 < n) (hy : 0 < u.y) (c : ℚ) (r : ℕ) :
    potential n c (X n u r) = potential n c u := by
  unfold potential error X
  dsimp
  field_simp
  ring

lemma change (hn : 0 < n) (hx : 0 < u.x) (hy : 0 < u.y) {c : ℚ} (hc : 0 < c) (r : ℕ) :
    potential n c (Y n u r) - potential n c u =
    (c-u.x) * (r/c + r*u.x/(u.y*(Y n u r).y)) := by
  have hz : 0 < u.y + r/(n:ℚ)*u.x := by positivity
  unfold potential error Y
  dsimp
  field_simp
  ring

lemma sandwich (hn : 0 < n) (h : Path n u v) (hx : 0 < u.x) (hy : 0 < u.y) :
    u.x ≤ v.x ∧ u.y ≤ v.y ∧
    (∀ c : ℚ, 0 < c → c ≤ u.x → potential n c v ≤ potential n c u) ∧
    (∀ c : ℚ, v.x ≤ c → potential n c u ≤ potential n c v) := by
  induction h with
  | refl => exact ⟨le_rfl,le_rfl,fun _ _ _ => le_rfl,fun _ _ => le_rfl⟩
  | @horizontal z _ r ih =>
    obtain ⟨h1,h2,l,r'⟩ := ih
    have hy' := hy.trans_le h2
    have h3 : z.x ≤ (X n z r).x := le_add_of_nonneg_right (by positivity)
    refine ⟨h1.trans h3,h2,fun c hc hu => ?_,fun c hc => ?_⟩
    · rw [fixed hn hy']
      exact l c hc hu
    · rw [fixed hn hy']
      exact r' c (h3.trans hc)
  | @vertical z _ r ih =>
    obtain ⟨h1,h2,l,r'⟩ := ih
    have hx' := hx.trans_le h1
    have hy' := hy.trans_le h2
    have h3 : z.y ≤ (Y n z r).y := le_add_of_nonneg_right (by positivity)
    have hy'' := hy'.trans_le h3
    refine ⟨h1,h2.trans h3,fun c hc hu => ?_,fun c hc => ?_⟩
    · apply le_trans _ (l c hc hu)
      rw [← sub_nonpos,change hn hx' hy' hc]
      exact mul_nonpos_of_nonpos_of_nonneg (sub_nonpos.mpr (hu.trans h1)) (by positivity)
    · apply le_trans (r' c hc)
      have hp : 0 < c := hx'.trans_le hc
      rw [← sub_nonneg,change hn hx' hy' hp]
      exact mul_nonneg (sub_nonneg.mpr hc) (by positivity)
end Boomerang.Rounding

namespace Boomerang.Rounding
variable {n : ℕ} {v : Point} {L : ℚ}

lemma four_sides (hn : 0 < n) (pre : Path n origin v)
    {b : ℚ} (post : Path n v ⟨L,L,b,b⟩) :
    4*|error n v| ≤ n*(L-1)^2 := by
  obtain ⟨hx,hy,hlo,hhi⟩ := sandwich hn pre (by norm_num [origin]) (by norm_num [origin])
  change 1 ≤ v.x at hx
  change 1 ≤ v.y at hy
  have hx' : 0 < v.x := by linarith
  have hy' : 0 < v.y := by linarith
  obtain ⟨hl,hr,klo,khi⟩ := sandwich hn post hx' hy'
  change v.x ≤ L at hl
  change v.y ≤ L at hr
  have hL : 0 < L := by linarith
  have he0 : error n origin = 0 := by simp [error,origin]
  have heL : error n ⟨L,L,b,b⟩ = 0 := by simp [error,hL.ne']
  have hN : 0 < (n:ℚ) := by positivity
  have u1 : error n v * v.y ≤ n*(v.y-1)^2 := by
    have hh := hlo 1 one_pos le_rfl
    unfold potential at hh
    rw [he0] at hh
    simp only [origin,div_one,one_div] at hh
    field_simp at hh
    linarith only [hh]
  have u2 : error n v * (L*v.y) ≤ n*(L-v.y)^2 := by
    have hh := khi L le_rfl
    unfold potential at hh
    rw [heL] at hh
    dsimp only at hh
    field_simp at hh
    linarith only [hh]
  have l1 : n*(v.y-1)*(v.y-v.x^2) ≤ error n v * (v.x*v.y) := by
    have hh := hhi v.x le_rfl
    unfold potential at hh
    rw [he0] at hh
    simp only [origin,div_one] at hh
    field_simp at hh
    linarith only [hh]
  have l2 : n*(L-v.y)*(v.x^2-v.y*L) ≤ error n v * (L*v.x*v.y) := by
    have hh := klo v.x hx' le_rfl
    unfold potential at hh
    rw [heL] at hh
    dsimp only at hh
    field_simp at hh
    linarith only [hh]
  have hlower : n*(v.y-1)*(v.y-L) ≤ error n v * (v.x*v.y) := by
    rcases le_total (v.x^2) L with h|h
    · exact le_trans (mul_le_mul_of_nonneg_left (by linarith) (mul_nonneg hN.le
        (sub_nonneg.mpr hy))) l1
    · apply le_of_mul_le_mul_left _ hL
      have hpos : 0 ≤ (n:ℚ)*(L-v.y)*(v.x^2-L) :=
        mul_nonneg (mul_nonneg hN.le (sub_nonneg.mpr hr)) (sub_nonneg.mpr h)
      linarith only [hpos,l2]
  have he : 1 ≤ v.x*v.y := one_le_mul_of_one_le_of_one_le hx hy
  have hf : 1 ≤ L*v.y := one_le_mul_of_one_le_of_one_le (hx.trans hl) hy
  rcases le_total 0 (error n v) with h|h
  · rw [abs_of_nonneg h]
    rcases le_total (v.y-1) (L-v.y) with ht|ht
    · have hj : 4*(v.y-1)^2 ≤ (L-1)^2 := by nlinarith
      nlinarith only [u1,mul_le_mul_of_nonneg_left hj hN.le,
        mul_le_mul_of_nonneg_left hy h]
    · have hj : 4*(L-v.y)^2 ≤ (L-1)^2 := by nlinarith
      nlinarith only [u2,mul_le_mul_of_nonneg_left hj hN.le,
        mul_le_mul_of_nonneg_left hf h]
  · rw [abs_of_nonpos h]
    linarith only [hlower,mul_le_mul_of_nonpos_left he h,
      mul_nonneg hN.le (sq_nonneg (L+1-2*v.y))]

end Boomerang.Rounding

namespace Boomerang.Rounding
open Projection

private lemma growth {n b s : ℕ} (hb : 0 < b) (hn : n=b*(b+1)) (hs : s<b)
    {L : ℚ} (hl : 1 ≤ L) (h : L ≤ 1+(s:ℚ)/n*L) :
    (n:ℚ)*(L-1)^2 < 1 := by
  have hN : 0 < (n:ℚ) := by rw [hn]; positivity
  have hsb : (s:ℚ)+1 ≤ b := by exact_mod_cast hs
  have hnb : (n:ℚ) = b*((b:ℚ)+1) := by exact_mod_cast hn
  have hn' : 0 < (n:ℚ)-s := by nlinarith
  have h1 : (n:ℚ)*(L-1) < b := by
    field_simp at h
    have h2 : ((n:ℚ)-s)*(L-1) ≤ s := by linarith
    have h3 : (s:ℚ)*n < b*((n:ℚ)-s) := by
      nlinarith [mul_le_mul_of_nonneg_right hsb hN.le]
    apply lt_of_mul_lt_mul_left _ hn'.le
    linarith only [h3,mul_le_mul_of_nonneg_right h2 hN.le]
  have h2 : ((n:ℚ)*(L-1))^2 < (b:ℚ)^2 :=
    sq_lt_sq' (by nlinarith) h1
  apply lt_of_mul_lt_mul_left _ hN.le
  nlinarith [show 0 < (b:ℚ) by positivity]

/-- Every chronological prefix of a balanced return stays within one
    quarter of its alternating count after scaling by the denominator.
    Lists in this file are in reverse time order. -/
theorem prefix_quarter {n b : ℕ} (hb : 0 < b) (hn : n=b*(b+1))
    (ls rs : List ℕ) (bal : (totals (ls++rs)).1 = (totals (ls++rs)).2)
    (small : (totals (ls++rs)).1 < b)
    (ret : value n (ls++rs) = 1) :
    4*|(n:ℚ)*(value n rs-1) - (imbalance rs:ℚ)| < 1 ∧
    4*|(n:ℚ)*((value n rs)⁻¹-1) + (imbalance rs:ℚ)| < 1 := by
  have hp : 0 < n := by rw [hn]; positivity
  obtain ⟨he,hx,hy,_,_,hu⟩ := shear_spec n hp (ls++rs)
  let L := (shear n (ls++rs)).1
  let c : ℚ := (totals (ls++rs)).1
  have hl : (shear n (ls++rs)).2 = L :=
    ((div_eq_one_iff_eq (by linarith : (shear n (ls++rs)).2 ≠ 0)).mp (he.symm.trans ret)).symm
  have hf : record n (ls++rs) = ⟨L,L,c,c⟩ := by
    unfold record
    rw [hl,← bal]
  have h4 := growth hb hn small hx (hu L le_rfl hl.le).1
  have ha : Path n (record n rs) ⟨L,L,c,c⟩ := by
    have ht := after n ls rs
    rw [hf] at ht
    exact ht.elim id id
  have h1 := (four_sides hp (before n rs) ha).trans_lt h4
  have h2 := (four_sides hp (before n rs).swap ha.swap).trans_lt h4
  rw [(shear_spec n hp rs).1, inv_div]
  unfold error record flip at *
  simp only [imbalance,Int.cast_sub,Int.cast_natCast] at *
  constructor
  · convert h1 using 3
    ring
  · convert h2 using 3
    ring

#print prefix_quarter
#print axioms prefix_quarter
end Boomerang.Rounding
