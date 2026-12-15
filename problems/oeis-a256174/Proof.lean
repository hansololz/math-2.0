import Mathlib

/- Local goals from lefttosolve2/open-math-agents.
   statements/oeis-a256174.lean by Sudharsan Rajendiran.
   reductions/oeis-a256174.R1.H2.R1.lean by minimumnz.
   See problem.md for the sources. Neither goal is proved here. -/
namespace Boomerang

def run (n : ℕ) (w : List Bool) : ℚ :=
  w.foldl (fun x op => if op then x + 1 / (n : ℚ) else x⁻¹) 1

noncomputable def a (n : ℕ) : ℕ :=
  sInf {k | ∃ w : List Bool, w.length = k ∧ w.head? = some true ∧ run n w = 1}

def Target : Prop := ∀ b : ℕ, 1 ≤ b → a (b * (b + 1)) = 2 * (b + 1)

def ShortReturn : Prop :=
  ∀ b : ℕ, 0 < b →
  (∀ p e : ℕ, p.Prime → p ^ e ∣ b * (b + 1) → p ^ e < b) →
  (∀ p e : ℕ, p.Prime → 0 < e → b = 3 * p ^ e ∨ b + 1 = 3 * p ^ e → p ∣ 1059118675701801114400) →
  ∀ rs : List ℕ, rs ≠ [] → rs.length ≤ 4 → (∀ r ∈ rs, 0 < r) →
  let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
  t.1 = t.2 → t.1 < b → rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r / (b * (b + 1):ℕ)) 1 ≠ 1

#print Target
#print ShortReturn

end Boomerang

namespace Boomerang

/-- The cleared four-run equation, with x,y the inner runs in list order. -/
structure Four (N s x y : ℤ) : Prop where
  xp : 0 < x
  yp : 0 < y
  xs : x < s
  ys : y < s
  large : s^2 < N
  eqn : (2*x*y-s^2)*N^2 = x*y*((x-y)*N+(s-x)*(s-y))

namespace Four
variable {N s x y : ℤ} (h : Four N s x y)
include h

lemma size : 0 < s ∧ 0 < N ∧ 0 < x*y ∧ x*y < s^2 ∧
    0 < (s-x)*(s-y) ∧ (s-x)*(s-y) < s^2 := by
  have hx := h.xp
  have hy := h.yp
  have hxs := h.xs
  have hys := h.ys
  have hs : 0 < s := by omega
  have hn := h.large
  refine ⟨hs, by linarith [sq_nonneg s], by positivity, ?_, mul_pos (by omega) (by omega), ?_⟩
  · nlinarith
  · nlinarith

lemma spread : 2*s^2 < (x+y)^2 := by
  obtain ⟨hs,hn,hu,hu',hv,hv'⟩ := h.size
  have hl := h.large
  have he := h.eqn
  have h0 : 0 < x*y*((s-x)*(s-y)) := mul_pos hu hv
  have h1 : 0 ≤ (x-y)*((x-y)*N+2*x*y) := by
    by_cases hxy : y ≤ x
    · exact mul_nonneg (by omega) (add_nonneg (mul_nonneg (by omega) hn.le) (by linarith))
    have hd : (x-y)*N ≤ -N := by nlinarith
    have h2 : (2*x*y-s^2)*N^2 < 0 :=
      he.trans_lt (mul_neg_of_pos_of_neg hu (by linarith))
    have h3 : 2*x*y-s^2 < 0 := neg_of_mul_neg_left h2 (sq_nonneg N)
    exact mul_nonneg_of_nonpos_of_nonpos (by omega) (by linarith)
  apply lt_of_mul_lt_mul_right _ (sq_nonneg N)
  linarith only [he, h0, mul_nonneg h1 hn.le]

lemma outer_bound : 11*((s-x)*(s-y)) < s^2 := by
  have hs := h.size.1
  have hx := h.xs
  have hy := h.ys
  have hsum : 7*s < 5*(x+y) := by
    by_contra! hk
    have hp := h.xp
    have hq := h.yp
    nlinarith [h.spread, mul_nonneg (sub_nonneg.mpr hk) (show 0 ≤ 7*s+5*(x+y) by omega)]
  have hh : (5*(2*s-x-y))^2 < (3*s)^2 := by
    nlinarith [sq_lt_sq' (show -(3*s) < 5*(2*s-x-y) by omega) (show 5*(2*s-x-y) < 3*s by omega)]
  nlinarith [sq_nonneg (x-y)]

lemma outer_dvd : N^2 ∣ x*y*((s-x)*(s-y))^2 := by
  refine ⟨x*y*(x-y)^2 - (2*x*y-s^2)*((x-y)*N-(s-x)*(s-y)), ?_⟩
  linear_combination ((x-y)*N-(s-x)*(s-y)) * h.eqn

theorem square_divisor : ∃ a : ℤ, 12 ≤ a ∧ a ∣ N ∧ a^2 ∣ x*y := by
  obtain ⟨_,hn,_,_,hv,_⟩ := h.size
  let V := (s-x)*(s-y)
  let g : ℤ := N.gcd V
  have hg : 0 < g := by dsimp [g]; exact_mod_cast Int.gcd_pos_of_ne_zero_left V hn.ne'
  obtain ⟨a, ha⟩ := Int.gcd_dvd_left N V
  obtain ⟨l, hl⟩ := Int.gcd_dvd_right N V
  change N = g*a at ha
  change V = g*l at hl
  have hcop : IsCoprime a l := by
    use N.gcdA V, N.gcdB V
    apply mul_left_cancel₀ hg.ne'
    calc
      _ = N * N.gcdA V + V * N.gcdB V := by
        linear_combination -(N.gcdA V) * ha - (N.gcdB V) * hl
      _ = g * 1 := by rw [← Int.gcd_eq_gcd_ab, mul_one]
  have hlp : 0 < l := pos_of_mul_pos_right (hl ▸ (show 0 < V from hv)) hg.le
  refine ⟨a, ?_, ⟨g, ha.trans (mul_comm g a)⟩, ?_⟩
  · have hlt : 11*V < N := h.outer_bound.trans h.large
    have hlt' : 11*l < a := lt_of_mul_lt_mul_left (by linarith only [ha,hl,hlt]) hg.le
    omega
  · apply (hcop.pow (m := 2) (n := 2)).dvd_of_dvd_mul_right
    obtain ⟨w, hw⟩ := h.outer_dvd
    change x*y*V^2 = N^2*w at hw
    rw [ha,hl] at hw
    refine ⟨w, ?_⟩
    apply mul_left_cancel₀ (pow_ne_zero 2 hg.ne')
    linear_combination hw

end Four

set_option pp.maxSteps 60
#print Boomerang.Four.square_divisor
#print axioms Boomerang.Four.square_divisor
#print Four
#print Boomerang.Four.outer_bound
#print axioms Boomerang.Four.outer_bound
#print Boomerang.Four.outer_dvd
#print axioms Boomerang.Four.outer_dvd
end Boomerang

namespace Boomerang

lemma clear_four {n a x y c : ℚ} (hn : 0 < n) (hx : 0 < x) (hy : 0 < y) (hc : 0 < c)
    (he : (((1+c/n)⁻¹+y/n)⁻¹+x/n)⁻¹+a/n = 1) (hb : a+y=x+c) :
    (2*x*y-(x+c)^2)*n^2 = x*y*((x-y)*n+(x+c-x)*(x+c-y)) := by
  have ha : a = x+c-y := by linarith
  rw [ha] at he
  field_simp at he
  linarith only [he]

theorem four_of_return {n a x y c : ℕ} (ha : 0 < a) (hx : 0 < x) (hy : 0 < y) (hc : 0 < c)
    (hl : (x+c)^2 < n) (hb : a+y=x+c)
    (he : [a,x,y,c].foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) :
    Four n ((x:ℤ)+c) x y := by
  have hn : 0 < n := by omega
  simp only [List.foldr_cons, List.foldr_nil, inv_one] at he
  refine ⟨by omega, by omega, by omega, by omega, by exact_mod_cast hl, ?_⟩
  have hr := clear_four (n := n) (x := x) (y := y) (c := c) (a := a)
    (by positivity) (by positivity) (by positivity) (by positivity) he (by exact_mod_cast hb)
  apply Int.cast_injective (α := ℚ)
  push_cast
  exact hr

lemma no_three {n a c : ℕ} (ha : 0 < a) (hc : 0 < c)
    (hl : (a+c)^2 < n)
    (he : [a,a+c,c].foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) : False := by
  have hn : 0 < n := by omega
  simp only [List.foldr_cons, List.foldr_nil, inv_one, Nat.cast_add] at he
  field_simp at he
  have hr : ((a:ℚ)+c) * ((n:ℚ)*(a-c)+a*c) = 0 := by linarith only [he]
  have hr' := (mul_eq_zero.mp hr).resolve_left (by positivity)
  have hd : (n:ℤ)*((a:ℤ)-c)+a*c = 0 := by exact_mod_cast hr'
  have hp : 0 < (a:ℤ)*c := by positivity
  have hq : (a:ℤ)*c < n := by exact_mod_cast (show a*c < n by nlinarith)
  exact (not_le.mpr hq) (Int.le_of_dvd hp ⟨(c:ℤ)-a, by linarith⟩)

#print four_of_return
#print axioms four_of_return
#print no_three
#print axioms no_three

end Boomerang

namespace Boomerang

/-- All balanced returns in at most four runs, with no factorization assumptions. -/
theorem small_return {n : ℕ} (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ r ∈ rs, 0 < r)
    (bal : let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
           t.1 = t.2 ∧ t.1^2 < n)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) :
    ∃ a x y c : ℕ, rs = [a,x,y,c] ∧ Four n ((x:ℤ)+c) x y ∧
      ∃ k : ℤ, 12 ≤ k ∧ k ∣ (n:ℤ) ∧ k^2 ∣ (x:ℤ)*y := by
  match rs with
  | [] => exact (ne rfl).elim
  | [a] =>
    simp only [List.foldr_cons, List.foldr_nil] at bal
    have := pos a (by simp)
    omega
  | [a,x] =>
    have ha := pos a (by simp)
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hx : x = a := by omega
    subst x
    have hn : 0 < n := by omega
    simp only [List.foldr_cons, List.foldr_nil, inv_one] at ret
    field_simp at ret
    have hp : 0 < (a:ℚ) ^ 2 := by positivity
    linarith
  | [a,x,c] =>
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hx : x = a+c := by omega
    subst x
    exact (no_three (pos a (by simp)) (pos c (by simp)) (n := n)
      (by rw [add_comm]; exact bal.2) ret).elim
  | [a,x,y,c] =>
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hb : a+y=x+c := by omega
    have hl : (x+c)^2 < n := by rw [← hb, add_comm]; exact bal.2
    have h := four_of_return (pos a (by simp)) (pos x (by simp)) (pos y (by simp))
      (pos c (by simp)) hl hb ret
    exact ⟨a,x,y,c,rfl,h,h.square_divisor⟩
  | _::_::_::_::_::_ => simp only [List.length_cons] at len; omega

#print small_return
#print axioms small_return
end Boomerang

namespace Boomerang

theorem short_sufficient (rule :
    ∀ b : ℕ, 0 < b →
    (∀ p e : ℕ, p.Prime → p ^ e ∣ b * (b + 1) → p ^ e < b) →
    (∀ p e : ℕ, p.Prime → 0 < e → b = 3 * p ^ e ∨ b + 1 = 3 * p ^ e → p ∣ 1059118675701801114400) →
    ∀ s x y k : ℤ, s < b → 12 ≤ k → k ∣ (↑(b*(b+1) : ℕ) : ℤ) → k^2 ∣ x*y →
    Four (b*(b+1) : ℕ) s x y → False) : ShortReturn := by
  intro b hb hp hf rs ne len pos
  dsimp only
  intro bal small ret
  let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
  change t.1 < b at small
  have hlt : t.1^2 < b*(b+1) := by nlinarith
  obtain ⟨a,x,y,c,rfl,h,k,hk,hkN,hkxy⟩ :=
    small_return rs ne len pos ⟨bal,hlt⟩ ret
  apply rule b hb hp hf _ _ _ k _ hk hkN hkxy h
  simp only [t, List.foldr_cons, List.foldr_nil, zero_add] at small
  simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
  omega

#print short_sufficient
#print axioms short_sufficient
end Boomerang


/- Prime-power denominators for bounded-length Boomerang returns.
   For the antecedent one-level reduction, see thehalvo's note 602988,
   minimumnz's reduction oeis-a256174.R1.H2.R1 and trogus's family proof. -/
namespace Boomerang.Projection

abbrev Vec := ℤ × ℤ

def act (a v : Vec) : Vec :=
  (a.1*v.1 + a.2*v.2, a.2*v.1)

def col (f : ℕ → Vec) (rs : List ℕ) (v : Vec) : Vec :=
  rs.foldr (fun r => act (f r)) v

def dot (v w : Vec) := v.1*w.1 + v.2*w.2

theorem transpose (f : ℕ → Vec) (rs : List ℕ) (v w : Vec) :
    dot w (col f rs v) = dot v (col f rs.reverse w) := by
  induction rs generalizing w with
  | nil => simp [col,dot]; ring
  | cons r rs ih =>
    calc
      _ = dot (act (f r) w) (col f rs v) := by
        simp only [dot,col,List.foldr_cons,act]; ring
      _ = _ := by rw [ih]; simp [col,List.foldr_append]

def num (q r : ℕ) := r / Nat.gcd r q
def den (q r : ℕ) := q / Nat.gcd r q
def norm (q : ℕ) (t : ℤ) (r : ℕ) : Vec := (num q r, den q r * t)
def proj (q D : ℕ) (t : ℤ) (r : ℕ) : Vec :=
  if den q r < D then norm q t r else (1,0)
def totals (rs : List ℕ) : ℕ × ℕ :=
  rs.foldr (fun r t => (t.2+r,t.1)) (0,0)
def cost (q D m : ℕ) (r : ℕ) : ℕ :=
  if den q r < D then 2*m*den q r else 1


variable {r q p e D m T : ℕ}

lemma den_dvd (q r : ℕ) : den q r ∣ q := Nat.div_dvd_of_dvd (Nat.gcd_dvd_right r q)

lemma den_pos (hq : 0 < q) (r : ℕ) : 0 < den q r :=
  Nat.div_pos (Nat.le_of_dvd hq (Nat.gcd_dvd_right r q)) (Nat.gcd_pos_of_pos_right r hq)

lemma num_pos (hr : 0 < r) (q : ℕ) : 0 < num q r :=
  Nat.div_pos (Nat.le_of_dvd hr (Nat.gcd_dvd_left r q)) (Nat.gcd_pos_of_pos_left q hr)

lemma num_den (q r : ℕ) : q*num q r = r*den q r := by
  unfold num den
  calc
    _ = (q / r.gcd q * r.gcd q) * (r / r.gcd q) := by rw [Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)]
    _ = (r / r.gcd q * r.gcd q) * (q / r.gcd q) := by ring
    _ = _ := by rw [Nat.div_mul_cancel (Nat.gcd_dvd_left _ _)]

lemma num_lt (hq : 0 < q) (hr : r < m*q) : num q r < m * den q r := by
  apply lt_of_mul_lt_mul_left _ hq.le
  rw [num_den, mul_left_comm q, mul_comm q]
  simpa [mul_assoc, mul_comm, mul_left_comm] using Nat.mul_lt_mul_of_pos_right hr (den_pos hq r)

lemma chain_dvd {i j : ℕ} (hp : p.Prime) (hi : i ∣ p^e) (hj : j ∣ p^e)
    (hij : i ≤ j) : i ∣ j := by
  obtain ⟨a, _, rfl⟩ := (Nat.dvd_prime_pow hp).mp hi
  obtain ⟨b, _, rfl⟩ := (Nat.dvd_prime_pow hp).mp hj
  exact Nat.pow_dvd_pow p ((Nat.pow_le_pow_iff_right hp.one_lt).mp hij)

lemma den_reps (hq : 0 < q) (hT : 0 < T) (rs : List ℕ)
    (hp : ∀ r ∈ rs, 0 < r) :
    let v := col (norm q T) rs (1,1)
    0 < v.1 ∧ 0 < v.2 ∧
    rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = (v.1:ℚ) / v.2 := by
  induction rs with
  | nil => norm_num [col]
  | cons r rs ih =>
    obtain ⟨hx,hy,he⟩ := ih (fun i hi => hp i (by simp [hi]))
    let v := col (norm q T) rs (1,1)
    change 0 < v.1 at hx
    change 0 < v.2 at hy
    have hd := den_pos hq r
    have hu := num_pos (hp r (by simp)) q
    change 0 < (num q r:ℤ)*v.1 + (den q r:ℤ)*T*v.2 ∧ 0 < (den q r:ℤ)*T*v.1 ∧ _
    refine ⟨by positivity, by positivity, ?_⟩
    rw [List.foldr_cons, he]
    change ((v.1:ℚ)/v.2)⁻¹ + r / (q*T:ℕ) =
      (((num q r:ℤ)*v.1 + (den q r:ℤ)*T*v.2 : ℤ) : ℚ) / (((den q r:ℤ)*T*v.1 : ℤ) : ℚ)
    push_cast
    have h : (q:ℚ)*num q r = r*den q r := by exact_mod_cast num_den q r
    field_simp
    linear_combination -(v.1:ℚ) * h

lemma neg_flip (q D : ℕ) (t : ℤ) (rs : List ℕ) (x y : ℤ) :
    col (proj q D (-t)) rs (x,y) =
    let v := col (proj q D t) rs (x,-y)
    (v.1,-v.2) := by
  induction rs with
  | nil => simp [col]
  | cons r rs ih =>
    change act (proj q D (-t) r) (col (proj q D (-t)) rs (x,y)) = _
    rw [ih]
    simp only [col, List.foldr_cons, act, proj, norm]
    split <;> simp

lemma neg_difference (q D : ℕ) (t : ℤ) (rs : List ℕ) :
    dot (1,-1) (col (proj q D (-t)) rs (1,1)) =
    dot (1,-1) (col (proj q D t) rs.reverse (1,1)) := by
  rw [neg_flip, ← transpose]
  simp [dot]


lemma reduce_col {t : ℤ} (hp : p.Prime) (hq : q = p^e) (hD : D ∣ q)
    (ht : (T:ℤ) ≡ t [ZMOD D]) (rs : List ℕ) :
    let v := col (norm q T) rs (1,1)
    let w := col (proj q D t) rs (1,1)
    ∃ u : ℤ, IsCoprime (D:ℤ) u ∧ v.1 ≡ u*w.1 [ZMOD D] ∧ v.2 ≡ u*w.2 [ZMOD D] := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  induction rs with
  | nil => exact ⟨1, isCoprime_one_right, by simp [col], by simp [col]⟩
  | cons r rs ih =>
    let v := col (norm q T) rs (1,1)
    let w := col (proj q D t) rs (1,1)
    obtain ⟨u,hc,hx,hy⟩ := ih
    change v.1 ≡ u*w.1 [ZMOD D] at hx
    change v.2 ≡ u*w.2 [ZMOD D] at hy
    have hnum : (num q r:ℤ) ≡ num q r [ZMOD D] := Int.ModEq.refl _
    have hden : (den q r:ℤ) ≡ den q r [ZMOD D] := Int.ModEq.refl _
    change ∃ z : ℤ, IsCoprime (D:ℤ) z ∧
      (act (norm q T r) v).1 ≡ z*(act (proj q D t r) w).1 [ZMOD D] ∧
      (act (norm q T r) v).2 ≡ z*(act (proj q D t r) w).2 [ZMOD D]
    by_cases hl : den q r < D
    · refine ⟨u,hc,?_,?_⟩
      · simp only [act,proj,ite_eq_left hl,norm]
        exact ((hnum.mul hx).add ((hden.mul ht).mul hy)).trans (by ring_nf; rfl)
      · simp only [act,proj,ite_eq_left hl,norm]
        exact ((hden.mul ht).mul hx).trans (by ring_nf; rfl)
    · have hd : D ∣ den q r := chain_dvd hp (hq ▸ hD) (hq ▸ den_dvd q r) (by omega)
      have hz : (den q r:ℤ)*T ≡ 0 [ZMOD D] := by
        apply Int.modEq_iff_dvd.mpr
        rw [zero_sub, dvd_neg]
        exact dvd_mul_of_dvd_left (by exact_mod_cast hd) _
      have hcp : IsCoprime (D:ℤ) (num q r : ℤ) := by
        apply Nat.isCoprime_iff_coprime.mpr
        exact (Nat.Coprime.of_dvd_right hd
          (Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_right r hq0))).symm
      refine ⟨num q r*u,hcp.mul_right hc,?_,?_⟩
      · simp only [act,proj,ite_eq_right hl,norm]
        exact ((hnum.mul hx).add (hz.mul hy)).trans (by ring_nf; rfl)
      · simp only [act,proj,ite_eq_right hl,norm]
        exact (hz.mul hx).trans (by ring_nf; rfl)

lemma reduce_difference {t : ℤ} (hp : p.Prime) (hq : q = p^e) (hD : D ∣ q)
    (ht : (T:ℤ) ≡ t [ZMOD D]) (hT : 0 < T) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    (D:ℤ) ∣ dot (1,-1) (col (proj q D t) rs (1,1)) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  obtain ⟨u,hc,hx,hy⟩ := reduce_col hp hq hD ht rs
  obtain ⟨_,hy',he⟩ := den_reps hq0 hT rs pos
  have heq : (col (norm q T) rs (1,1)).1 = (col (norm q T) rs (1,1)).2 := by
    exact_mod_cast (div_eq_one_iff_eq (by positivity)).mp (he.symm.trans ret)
  rw [heq] at hx
  have h := Int.modEq_iff_dvd.mp (hy.symm.trans hx)
  apply hc.dvd_of_dvd_mul_left
  simpa [dot,mul_add,sub_eq_add_neg] using h



@[simp] lemma totals_cons (r : ℕ) (rs : List ℕ) :
    totals (r::rs) = ((totals rs).2+r,(totals rs).1) := rfl

lemma totals_append_one (r : ℕ) (rs : List ℕ) :
    totals (rs ++ [r]) = if rs.length % 2 = 0 then ((totals rs).1+r,(totals rs).2)
      else ((totals rs).1,(totals rs).2+r) := by
  induction rs with
  | nil => rfl
  | cons i rs ih =>
    simp only [List.cons_append,totals_cons,List.length_cons,ih]
    split_ifs <;> simp <;> omega

lemma totals_reverse (rs : List ℕ) : totals rs.reverse =
    if rs.length % 2 = 0 then (totals rs).swap else totals rs := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    rw [List.reverse_cons,totals_append_one,List.length_reverse,ih,totals_cons,List.length_cons]
    split_ifs <;> simp <;> omega

def narrow (q m : ℕ) (t : ℕ × ℕ) (v : Vec) : Prop :=
  (m:ℤ)*q*v.1 ≤ (t.1:ℤ)*v.2 ∨ (m:ℤ)*q*v.2 ≤ (t.2:ℤ)*v.1

lemma step_narrow (q m r : ℕ) (v : Vec) (t : ℕ × ℕ)
    (hv : 0 < v.1) (h : narrow q m t v) :
    narrow q m (t.2+r,t.1) (act (norm q m r) v) := by
  have hnd : (q:ℤ)*num q r = r*den q r := by exact_mod_cast num_den q r
  simp only [narrow,act,norm,Nat.cast_add] at h ⊢
  rcases h with h|h
  · right
    have h₁ := mul_le_mul_of_nonneg_left h (show (0:ℤ) ≤ den q r*m by positivity)
    linarith only [h₁,show (0:ℤ) ≤ t.1*((num q r:ℤ)*v.1) by positivity]
  · left
    have h₁ := mul_le_mul_of_nonneg_left h (show (0:ℤ) ≤ den q r*m by positivity)
    have h₂ := congrArg (fun z : ℤ => (m:ℤ)*z*v.1) hnd

    linarith only [h₁,h₂]

lemma proj_bounds (hq : 0 < q) (hm : 0 < m) (D : ℕ) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r) (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q) :
    let v := col (proj q D m) rs (1,1)
    let C : ℤ := (rs.map (cost q D m)).prod
    0 < v.1 ∧ 0 ≤ v.2 ∧ v.1 ≤ C ∧ v.2 ≤ C ∧
    ((∃ r ∈ rs, D ≤ den q r) → narrow q m (totals rs) v) := by
  induction rs with
  | nil => simp [col]
  | cons r rs ih =>
    rw [totals_cons] at small
    obtain ⟨h1,h2⟩ := small
    have hp := pos r (by simp)
    have hts : (totals rs).2 < m*q := by omega
    let v := col (proj q D m) rs (1,1)
    let C : ℤ := (rs.map (cost q D m)).prod
    obtain ⟨hx,hy,hx',hy',hw⟩ := ih (fun i hi => pos i (by simp [hi])) ⟨h2,hts⟩
    change 0 < v.1 at hx
    change 0 ≤ v.2 at hy
    change v.1 ≤ C at hx'
    change v.2 ≤ C at hy'
    have hC : 0 < C := hx.trans_le hx'
    let w := act (proj q D m r) v
    change 0 < w.1 ∧ 0 ≤ w.2 ∧ w.1 ≤ (((r::rs).map (cost q D m)).prod:ℤ) ∧
      w.2 ≤ (((r::rs).map (cost q D m)).prod:ℤ) ∧
      ((∃ i ∈ r::rs, D ≤ den q i) → narrow q m (totals (r::rs)) w)
    simp only [List.map_cons,List.prod_cons,Nat.cast_mul,totals_cons]
    by_cases hd : den q r < D
    · have hu := num_pos hp q
      have hd' := den_pos hq r
      have hl : (num q r:ℤ) ≤ (m:ℤ)*den q r := by
        exact_mod_cast (num_lt hq (show r < m*q by omega)).le
      have hw' : w = act (norm q m r) v := by simp [w,proj,hd]
      rw [hw']
      have hc : (cost q D m r : ℤ) = 2*m*(den q r:ℤ) := by simp [cost,hd]
      rw [hc]
      refine ⟨?_,?_,?_,?_,?_⟩
      · simp only [act,norm]; positivity
      · simp only [act,norm]; positivity
      · change (num q r:ℤ)*v.1 + (den q r:ℤ)*m*v.2 ≤ 2*m*(den q r:ℤ)*C
        linarith only [mul_le_mul hl hx' hx.le (by positivity),
          mul_le_mul_of_nonneg_left hy' (show (0:ℤ) ≤ den q r*m by positivity)]
      · change (den q r:ℤ)*m*v.1 ≤ 2*m*(den q r:ℤ)*C
        linarith only [mul_le_mul_of_nonneg_left hx' (show (0:ℤ) ≤ den q r*m by positivity),
          show (0:ℤ) < den q r*m*C by positivity]
      · rintro ⟨i,hi,hei⟩
        apply step_narrow _ _ _ _ _ hx
        apply hw
        have hn : i ≠ r := by intro e; subst i; omega
        exact ⟨i,by simpa [hn] using hi,hei⟩
    · have hw' : w = (v.1,0) := by simp [w,proj,hd,act]
      have hc : (cost q D m r : ℤ) = 1 := by simp [cost,hd]
      rw [hw',hc,one_mul]
      exact ⟨hx,le_rfl,hx',hC.le,fun _ => Or.inr (by simp; positivity)⟩



lemma project_le (hq : 0 < q) (hm : 0 < m) (D : ℕ) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r) (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (hit : ∃ r ∈ rs, D ≤ den q r)
    (div : (D:ℤ) ∣ dot (1,-1) (col (proj q D m) rs (1,1))) :
    D ≤ (rs.map (cost q D m)).prod := by
  let v := col (proj q D m) rs (1,1)
  let C : ℤ := (rs.map (cost q D m)).prod
  obtain ⟨hx,hy,hx',hy',hw⟩ := proj_bounds hq hm D rs pos small
  change 0 < v.1 at hx
  change 0 ≤ v.2 at hy
  change v.1 ≤ C at hx'
  change v.2 ≤ C at hy'
  have hne : v.1 ≠ v.2 := by
    intro he
    have h1 : ((totals rs).1:ℤ) < (m:ℤ)*q := by exact_mod_cast small.1
    have h2 : ((totals rs).2:ℤ) < (m:ℤ)*q := by exact_mod_cast small.2
    have hn : narrow q m (totals rs) v := hw hit
    unfold narrow at hn
    rw [← he] at hn
    rcases hn with h|h
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h1 hx)
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h2 hx)
  change (D:ℤ) ∣ dot (1,-1) v at div
  simp only [dot,one_mul,neg_one_mul,← sub_eq_add_neg] at div
  suffices (D:ℤ) ≤ C by unfold C at this; exact_mod_cast this
  rcases lt_or_gt_of_ne hne with h|h
  · have hn := Int.le_of_dvd (show 0 < v.2-v.1 by omega) (show (D:ℤ) ∣ v.2-v.1 by
      rw [← neg_sub, dvd_neg]; exact div)
    omega
  · have hn := Int.le_of_dvd (sub_pos.mpr h) div
    omega

/-- Every occupied denominator level forces enough mass at strictly smaller levels. -/
theorem threshold (hp : p.Prime) (hq : q = p^e) (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1)
    (hD : D ∣ q) (hit : ∃ r ∈ rs, D ≤ den q r) :
    D ≤ (rs.map (cost q D m)).prod := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hdiv : (D:ℤ) ∣ (q:ℤ) := by exact_mod_cast hD
  rcases ht with ht|ht
  · exact project_le hq0 hm D rs pos small hit
      (reduce_difference hp hq hD (ht.of_dvd hdiv) hT rs pos ret)
  · have hd := reduce_difference hp hq hD (ht.of_dvd hdiv) hT rs pos ret
    rw [neg_difference] at hd
    have hsmall : (totals rs.reverse).1 < m*q ∧ (totals rs.reverse).2 < m*q := by
      rw [totals_reverse]
      split
      · exact small.symm
      · exact small
    have hle := project_le hq0 hm D rs.reverse (by simpa using pos) hsmall (by simpa using hit) hd
    simpa only [List.map_reverse,List.prod_reverse] using hle

set_option pp.maxSteps 500
#print threshold
#print axioms threshold


theorem numerator_product (hq : 0 < q) (hT : 0 < T)
    (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r) (ne : rs ≠ [])
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    T ∣ (rs.map (num q)).prod := by
  have he : (col (norm q T) rs (1,1)).1 = (col (norm q T) rs (1,1)).2 := by
    obtain ⟨_,hy',he⟩ := den_reps hq hT rs pos
    exact_mod_cast (div_eq_one_iff_eq (by positivity)).mp (he.symm.trans ret)
  have aux (l : List ℕ) : (col (norm q T) l (1,1)).1 ≡ ((l.map (num q)).prod:ℤ) [ZMOD T] := by
    induction l with
    | nil => simp [col]
    | cons r l ih =>
      have hz : (den q r:ℤ)*T ≡ 0 [ZMOD T] := by
        rw [Int.modEq_iff_dvd, zero_sub,dvd_neg]
        exact dvd_mul_left _ _
      let v := col (norm q T) l (1,1)
      have hh := ((Int.ModEq.refl (n := (T:ℤ)) (num q r:ℤ)).mul ih).add (hz.mul (Int.ModEq.refl v.2))
      simp only [zero_mul,add_zero] at hh
      rw [List.map_cons,List.prod_cons,Nat.cast_mul]
      exact hh
  have hd := Int.modEq_iff_dvd.mp (aux rs)
  rw [he] at hd
  have h2 : (T:ℤ) ∣ (col (norm q T) rs (1,1)).2 := by
    cases rs with
    | nil => contradiction
    | cons r l => exact dvd_mul_of_dvd_left (dvd_mul_left _ _) _
  exact_mod_cast (dvd_iff_dvd_of_dvd_sub hd).mpr h2


def weight (q m r : ℕ) := 2*m*den q r

lemma cost_le (hq : 0 < q) (hm : 0 < m) (D r : ℕ) : cost q D m r ≤ weight q m r := by
  unfold cost weight
  split
  · exact le_rfl
  · have := den_pos hq r
    exact Nat.succ_le_iff.mpr (by positivity)

lemma product_bound (hq : 0 < q) (hm : 0 < m) (rs : List ℕ)
    (h : ∀ r ∈ rs, den q r ≤ (rs.map (cost q (den q r) m)).prod) :
    (rs.map (weight q m)).prod ≤ (2*m)^(2^rs.length - 1) := by
  by_cases he : rs = []
  · simp [he]
  obtain ⟨r,hr,hmax⟩ := Finset.exists_max_image rs.toFinset (den q) (by simpa using he)
  obtain ⟨a,b,hab⟩ := List.append_of_mem (List.mem_toFinset.mp hr)
  rw [hab] at h hmax ⊢
  have hl (i : ℕ) (hi : i ∈ a ++ r::b) : cost q (den q i) m r = 1 := by
    have hx := hmax i (List.mem_toFinset.mpr hi)
    simp [cost,not_lt.mpr hx]
  have hh (i : ℕ) (hi : i ∈ a ++ r::b) : den q i ≤ ((a++b).map (cost q (den q i) m)).prod := by
    have hi' := h i hi
    simpa only [List.map_append,List.map_cons,List.prod_append,List.prod_cons,hl i hi,one_mul] using hi'
  let P := ((a++b).map (weight q m)).prod
  have hp : P ≤ (2*m)^(2^(a++b).length - 1) :=
    product_bound hq hm (a++b) (fun i hi => hh i (by simp at hi ⊢; tauto))
  have hd : den q r ≤ P :=
    (hh r (by simp)).trans (List.prod_le_prod (fun i _ => cost_le hq hm _ i))
  have heq : (2:ℕ)^(a++r::b).length - 1 = 1 + 2*(2^(a++b).length - 1) := by
    rw [show (a++r::b).length = (a++b).length+1 by simp; omega,pow_succ]
    have : 0 < (2:ℕ)^(a++b).length := by positivity
    omega
  calc
    _ = 2*m*den q r * P := by
      simp only [P,List.map_append,List.map_cons,List.prod_append,List.prod_cons,weight]
      ring
    _ ≤ 2*m*((2*m)^(2^(a++b).length - 1)) * ((2*m)^(2^(a++b).length - 1)) :=
      Nat.mul_le_mul (Nat.mul_le_mul_left _ (hd.trans hp)) hp
    _ = _ := by rw [heq, two_mul (2^(a++b).length-1),pow_add,pow_add,pow_one]; ring
termination_by rs.length
decreasing_by simp [hab]

lemma run_lt (rs : List ℕ) (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (i : ℕ) (hi : i ∈ rs) : i < m*q := by
  induction rs with
  | nil => contradiction
  | cons r rs ih =>
    rw [totals_cons] at small
    rcases List.mem_cons.mp hi with rfl|hi
    · omega
    · exact ih (by constructor <;> omega) hi

theorem length_bound (hp : p.Prime) (hq : q = p^e) (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    T ≤ (2*m)^(2^rs.length - 1) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hu : 0 < (rs.map (num q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
    exact num_pos (pos j hj) _
  have h1 := Nat.le_of_dvd hu (numerator_product hq0 hT rs pos ne ret)
  have h2 : (rs.map (num q)).prod ≤ (rs.map (weight q m)).prod := by
    apply List.prod_le_prod
    intro i hi
    exact (num_lt hq0 (run_lt rs small i hi)).le.trans (Nat.mul_le_mul_right _ (by omega))
  apply (h1.trans h2).trans
  apply product_bound hq0 hm
  intro i hi
  exact threshold hp hq hm hT ht rs pos small ret (den_dvd q i) ⟨i,hi,le_rfl⟩

#print length_bound
#print axioms length_bound


/-- Pronic specialization. In particular a fixed number of runs cannot give
    short returns along an unbounded family of prime powers with fixed cofactor. -/
theorem pronic_length_bound {b : ℕ} (hb : 0 < b) (hp : p.Prime) (hq : q = p^e)
    (hm : 0 < m) (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < b ∧ (totals rs).2 < b)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(b*(b+1):ℕ)) 1 = 1) :
    m*b ≤ (2*m)^(2^rs.length - 1) := by
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  rcases form with hf | hf
  · have ht : (↑(m*(b+1)):ℤ) ≡ m [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    rw [show b*(b+1) = q*(m*(b+1)) by rw [← mul_assoc, mul_comm q, ← hf]] at ret
    exact (Nat.mul_le_mul_left m (Nat.le_succ b)).trans
      (length_bound hp hq hm (by positivity) (Or.inl ht) rs ne pos hs ret)
  · have ht : (↑(m*b):ℤ) ≡ -(m:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
    rw [show b*(b+1) = q*(m*b) by rw [hf]; ring] at ret
    exact length_bound hp hq hm (by positivity) (Or.inr ht) rs ne pos hs ret

#print pronic_length_bound
#print axioms pronic_length_bound

/-- Count runs divisible by q. -/
def heavy (q : ℕ) (rs : List ℕ) := (rs.filter (fun r => den q r == 1)).length

lemma heavy_le (hq : 0 < q) (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r) :
    heavy q rs ≤ (totals rs).1 / q + (totals rs).2 / q := by
  induction rs with
  | nil => simp [heavy]
  | cons r rs ih =>
    have h := ih (fun i hi => pos i (by simp [hi]))
    have hb : (totals rs).2 / q + r / q ≤ ((totals rs).2 + r) / q := Nat.div_add_div_le_add_div
    simp only [totals_cons,heavy,List.filter_cons,beq_iff_eq] at *
    split
    · rename_i hr
      have he := num_den q r
      rw [hr, mul_one] at he
      have hp := num_pos (pos r (by simp)) q
      have hl : q ≤ r := by nlinarith
      have hx : 1 ≤ r/q := (Nat.le_div_iff_mul_le hq).mpr (by simpa)
      simp only [List.length_cons]
      omega
    · have hx := (Nat.le_add_right ((totals rs).2 / q) (r/q)).trans hb
      omega

lemma cost_prime (hp : p.Prime) (hq : q = p^e) (rs : List ℕ) :
    (rs.map (cost q p m)).prod = (2*m)^(heavy q rs) := by
  induction rs with
  | nil => simp [heavy]
  | cons r rs ih =>
    have hi : den q r < p ↔ den q r = 1 := by
      constructor
      · intro h
        obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hp).mp (show den q r ∣ p^e from hq ▸ den_dvd q r)
        cases i with
        | zero => simpa using hi
        | succ i =>
          have hd : p ∣ den q r := by rw [hi,pow_succ]; exact dvd_mul_left _ _
          exact (not_le.mpr h (Nat.le_of_dvd (den_pos (hq.symm ▸ pow_pos hp.pos e) r) hd)).elim
      · intro h; rw [h]; exact hp.one_lt
    rw [List.map_cons,List.prod_cons,ih]
    simp only [cost,hi,heavy,List.filter_cons,beq_iff_eq]
    split
    · rename_i he
      simp [he,pow_succ',mul_comm]
    · simp

theorem prime_bound (hp : p.Prime) (hq : q = p^e) (he : 0 < e)
    (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    min p T ≤ (2*m)^(2*(m-1)) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpd : p ∣ q := by rw [hq]; exact dvd_pow_self p he.ne'
  have h1 := (Nat.div_lt_iff_lt_mul hq0).mpr small.1
  have h2 := (Nat.div_lt_iff_lt_mul hq0).mpr small.2
  have hh := heavy_le hq0 rs pos
  suffices min p T ≤ (rs.map (cost q p m)).prod by
    rw [cost_prime hp hq] at this
    exact this.trans (Nat.pow_le_pow_right (by positivity) (by omega))
  by_cases hit : ∃ r ∈ rs, p ≤ den q r
  · exact (min_le_left _ _).trans (threshold hp hq hm hT ht rs pos small ret hpd hit)
  · push Not at hit
    have hu : 0 < (rs.map (num q)).prod := by
      apply List.prod_pos
      intro i hi
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
      exact num_pos (pos j hj) _
    refine (min_le_right _ _).trans ((Nat.le_of_dvd hu
      (numerator_product hq0 hT rs pos ne ret)).trans ?_)
    apply List.prod_le_prod
    intro i hi
    simp only [cost,ite_eq_left (hit i hi)]
    exact (num_lt hq0 (run_lt rs small i hi)).le.trans (Nat.mul_le_mul_right _ (by omega))

#print prime_bound
#print axioms prime_bound



theorem pronic_prime_bound {b : ℕ} (hb : 0 < b) (hp : p.Prime) (hq : q = p^e)
    (he : 0 < e) (hm : 2 ≤ m) (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < b ∧ (totals rs).2 < b)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(b*(b+1):ℕ)) 1 = 1) :
    p ≤ (2*m)^(2*(m-1)) := by
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpq : p ≤ q := Nat.le_of_dvd hq0 (by rw [hq]; exact dvd_pow_self p he.ne')
  have hm0 : 0 < m := by omega
  have hpb : p ≤ b := by nlinarith [show b+1 ≥ m*q by omega]
  rcases form with hf | hf
  · have ht : (↑(m*(b+1)):ℤ) ≡ m [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    rw [show b*(b+1) = q*(m*(b+1)) by rw [← mul_assoc, mul_comm q, ← hf]] at ret
    have h := prime_bound hp hq he hm0 (by positivity) (Or.inl ht) rs ne pos hs ret
    rwa [min_eq_left (show p ≤ m*(b+1) by nlinarith)] at h
  · have ht : (↑(m*b):ℤ) ≡ -(m:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
    rw [show b*(b+1) = q*(m*b) by rw [hf]; ring] at ret
    have h := prime_bound hp hq he hm0 (by positivity) (Or.inr ht) rs ne pos hs ret
    rwa [min_eq_left (show p ≤ m*b by nlinarith)] at h

#print pronic_prime_bound
#print axioms pronic_prime_bound
end Boomerang.Projection

namespace Boomerang
open Projection

/- Relate arbitrary Boolean words to positive runs. We count a pending
   reciprocal in the length estimate. The representation follows the
   normalization in minimumnz's reduction, with an explicit cost budget. -/

def value (n : ℕ) (rs : List ℕ) : ℚ :=
  rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r/n) 1

@[simp] lemma value_nil (n : ℕ) : value n [] = 1 := rfl
@[simp] lemma value_cons (n r : ℕ) (rs : List ℕ) :
    value n (r::rs) = (value n rs)⁻¹ + r/n := rfl

lemma normalize_cost (n : ℕ) (w : List Bool) :
    ∃ (rs : List ℕ) (f : Bool), (∀ r ∈ rs, 0 < r) ∧ rs.sum = w.count true ∧
      rs.sum + rs.length + f.toNat ≤ w.length + 1 ∧
      run n w = (if f then (value n rs)⁻¹ else value n rs) := by
  induction w using List.reverseRecOn with
  | nil => exact ⟨[],false, by simp [run]⟩
  | append_singleton w op ih =>
    obtain ⟨rs,f,pos,hs,hl,hr⟩ := ih
    have hv : run n (w ++ [op]) = if op then run n w + 1 / (n:ℚ) else (run n w)⁻¹ := by
      simp [run]
    rw [hv,hr]
    cases op
    · refine ⟨rs,!f,pos,by simpa using hs,?_,?_⟩
      · cases f <;> simp at hl ⊢ <;> omega
      · cases f <;> simp
    · cases f with
      | true =>
        refine ⟨1::rs,false,by simpa using pos,?_,?_,?_⟩
        · simp [hs,Nat.add_comm]
        · simp at hl ⊢; omega
        · simp
      | false =>
        cases rs with
        | nil => exact ⟨[1],false,by simp_all; omega⟩
        | cons r rs =>
          refine ⟨(r+1)::rs,false,?_,?_,?_,?_⟩
          · simpa using (show 0 < r+1 ∧ ∀ i ∈ rs, 0 < i from
              ⟨by omega,fun i hi => pos i (by simp [hi])⟩)
          · simp at hs ⊢; omega
          · simp at hl ⊢; omega
          · simp; ring

lemma total_sum (rs : List ℕ) : (totals rs).1 + (totals rs).2 = rs.sum := by
  induction rs with
  | nil => rfl
  | cons r rs ih => rw [totals_cons,List.sum_cons]; omega

/-- The two coordinates after commuting reciprocals through the additions.
    Compare the growth estimate of trogus (7 Dec 2026). -/
def shear (n : ℕ) (rs : List ℕ) : ℚ × ℚ :=
  rs.foldr (fun r v => (v.2 + r/(n:ℚ)*v.1,v.1)) (1,1)

lemma shear_spec (n : ℕ) (hn : 0 < n) (rs : List ℕ) :
    let v := shear n rs
    let t := totals rs
    value n rs = v.1/v.2 ∧ 1 ≤ v.1 ∧ 1 ≤ v.2 ∧
    1 + t.1/(n:ℚ) ≤ v.1 ∧ 1 + t.2/(n:ℚ) ≤ v.2 ∧
    ∀ M : ℚ, v.1 ≤ M → v.2 ≤ M →
      v.1 ≤ 1 + t.1/(n:ℚ)*M ∧ v.2 ≤ 1 + t.2/(n:ℚ)*M := by
  induction rs with
  | nil => simp [shear,totals]
  | cons r rs ih =>
    let v := shear n rs
    let t := totals rs
    obtain ⟨he,hx,hy,hxl,hyl,hu⟩ := ih
    change 1 ≤ v.1 at hx
    change 1 ≤ v.2 at hy
    have hp : 0 < v.1 := by linarith
    have hr : 0 ≤ r/(n:ℚ) := by positivity
    have h0 := mul_nonneg hr hp.le
    have h1 := mul_le_mul_of_nonneg_left hx hr
    let X := v.2 + r/(n:ℚ)*v.1
    change value n (r::rs) = X/v.1 ∧ 1 ≤ X ∧ 1 ≤ v.1 ∧
      1 + ((t.2+r:ℕ):ℚ)/n ≤ X ∧ 1 + t.1/(n:ℚ) ≤ v.1 ∧
      ∀ M : ℚ, X ≤ M → v.1 ≤ M →
        X ≤ 1 + ((t.2+r:ℕ):ℚ)/n*M ∧ v.1 ≤ 1 + t.1/(n:ℚ)*M
    refine ⟨?_,by unfold X; linarith,hx,?_,hxl,?_⟩
    · rw [value_cons,he,inv_div]
      change v.2/v.1 + r/(n:ℚ) = X/v.1
      unfold X
      rw [add_div,mul_div_cancel_right₀ _ hp.ne']
    · change 1 + t.2/(n:ℚ) ≤ v.2 at hyl
      unfold X
      rw [Nat.cast_add,add_div]
      linarith only [hyl,h1]
    · intro M hX hM
      have hyM : v.2 ≤ M := by unfold X at hX; linarith
      obtain ⟨hx',hy'⟩ := hu M hM hyM
      refine ⟨?_,hx'⟩
      change v.2 ≤ 1 + t.2/(n:ℚ)*M at hy'
      unfold X
      rw [Nat.cast_add,add_div]
      linarith only [hy',mul_le_mul_of_nonneg_left hM hr]

end Boomerang

namespace Boomerang
open Projection

private lemma counter_le {b s t n : ℕ} (hb : 0 < b) (hn : n=b*(b+1))
    (hs : s+t ≤ 2*b) (v : ℚ)
    (hl : 1 + s/(n:ℚ) ≤ v) (hu : v ≤ 1+t/(n:ℚ)*v) : s ≤ t := by
  by_contra! hg
  have hp : 0 < n := by rw [hn]; positivity
  have htn : t < n := by nlinarith
  have hst : s*t < n := by nlinarith [sq_nonneg ((s:ℤ)-t),
    show (s+t)^2 ≤ (2*b)^2 from Nat.pow_le_pow_left hs 2]
  have h1 : (n:ℚ) + s ≤ n*v := by
    field_simp at hl
    linarith only [hl]
  have h2 : (n:ℚ)*v ≤ n+t*v := by
    field_simp at hu
    linarith only [hu]
  have h3 : 0 ≤ (n:ℚ)-t := sub_nonneg.mpr (by exact_mod_cast htn.le)
  have h4 : (s:ℚ)*t < n := by exact_mod_cast hst
  have h5 : (t:ℚ)+1 ≤ s := by exact_mod_cast hg
  linarith only [h4,mul_le_mul_of_nonneg_right h1 h3,
    mul_le_mul_of_nonneg_left h2 (show (0:ℚ) ≤ n by positivity),
    mul_le_mul_of_nonneg_left h5 (show (0:ℚ) ≤ n by positivity)]

lemma balanced_runs {b : ℕ} (hb : 0 < b) (rs : List ℕ)
    (hs : rs.sum ≤ 2*b) (hr : value (b*(b+1)) rs = 1) :
    (totals rs).1 = (totals rs).2 := by
  let n := b*(b+1)
  obtain ⟨he,_,hy,hx',hy',hu⟩ := shear_spec n (by unfold n; positivity) rs
  have h0 : 0 < (shear n rs).2 := by linarith
  have h := (div_eq_one_iff_eq h0.ne').mp (he.symm.trans hr)
  obtain ⟨hl,hr'⟩ := hu (shear n rs).2 h.le le_rfl
  rw [h] at hx' hl
  exact le_antisymm (counter_le hb rfl (by rw [total_sum]; exact hs) _ hx' hr')
    (counter_le hb rfl (by rw [add_comm,total_sum]; exact hs) _ hy' hl)

theorem shorter_runs {b : ℕ} (hb : 0 < b) (w : List Bool)
    (head : w.head? = some true) (len : w.length < 2*(b+1)) (ret : run (b*(b+1)) w = 1) :
    ∃ rs : List ℕ, rs ≠ [] ∧ (∀ r ∈ rs, 0 < r) ∧
      (totals rs).1 = (totals rs).2 ∧ (totals rs).1 < b ∧ (totals rs).2 < b ∧
      rs.sum + rs.length ≤ 2*b+2 ∧ value (b*(b+1)) rs = 1 := by
  let n := b*(b+1)
  have hn : 0 < n := by unfold n; positivity
  obtain ⟨rs,f,pos,hs,hl,hv⟩ := normalize_cost n w
  have hr : value n rs = 1 := by
    change run n w = 1 at ret
    rw [ret] at hv
    cases f <;> simpa using hv.symm
  have hcount : 0 < w.count true := by
    cases w with
    | nil => simp at head
    | cons a w => cases a <;> simp_all
  have hne : rs ≠ [] := by intro he; rw [he,List.sum_nil] at hs; omega
  have hlen : 3 ≤ rs.length := by
    match rs with
    | [] => contradiction
    | [a] =>
      have ha := pos a (by simp)
      simp only [value_cons,value_nil,inv_one] at hr
      have hpos : (0:ℚ) < a/n := by positivity
      linarith
    | [a,c] =>
      have hsum : [a,c].sum ≤ 2*b := by simp only [List.length_cons,List.length_nil] at hl; omega
      have he := balanced_runs hb _ hsum hr
      simp only [totals_cons, show totals [] = (0,0) from rfl,zero_add] at he
      subst c
      have ha := pos a (by simp)
      simp only [value_cons,value_nil,inv_one] at hr
      field_simp at hr
      have hp : 0 < (a:ℚ)^2 := by positivity
      linarith
    | _::_::_::_ => simp
  have hbal := balanced_runs hb rs (by omega) hr
  have htot := total_sum rs
  exact ⟨rs,hne,pos,hbal,by omega,by omega,by omega,hr⟩

#print shorter_runs
#print axioms shorter_runs
end Boomerang

namespace Boomerang
open Projection

private lemma repeat_add (n k : ℕ) (z : ℚ) :
    (List.replicate k true).foldl
      (fun (x : ℚ) (op : Bool) => if op then x + 1 / n else x⁻¹) z = z + k / n := by
  induction k generalizing z with
  | zero => simp
  | succ k ih =>
    rw [List.replicate_succ,List.foldl_cons,ih]
    simp only [ite_true,Nat.cast_succ]
    ring

/-- Convert any sufficient exclusion for positive runs to the exact minimum. -/
theorem exact_of_exclusion {b : ℕ} (hb : 0 < b)
    (exclude : ∀ rs : List ℕ, rs ≠ [] → (∀ r ∈ rs, 0 < r) →
      (totals rs).1 = (totals rs).2 → (totals rs).1 < b → (totals rs).2 < b →
      rs.sum + rs.length ≤ 2*b+2 → value (b*(b+1)) rs ≠ 1) :
    a (b*(b+1)) = 2*(b+1) := by
  let n := b*(b+1)
  let S : Set ℕ := {k | ∃ w : List Bool, w.length = k ∧ w.head? = some true ∧ run n w = 1}
  have upper : 2*(b+1) ∈ S := by
    refine ⟨List.replicate (b+1) true ++ false :: List.replicate b true, ?_, ?_, ?_⟩
    · simp; omega
    · simp [List.replicate_succ]
    · simp only [run,List.foldl_append,List.foldl_cons,repeat_add,Bool.false_eq_true,ite_false]
      unfold n
      push_cast
      have h : 0 < (b:ℚ) := by positivity
      field_simp
  change sInf S = _
  apply le_antisymm (Nat.sInf_le upper)
  obtain ⟨w,hw,head,hr⟩ := Nat.sInf_mem (s := S) ⟨_,upper⟩
  rw [← hw]
  by_contra! h
  obtain ⟨rs,ne,pos,bal,h1,h2,hc,ret⟩ := shorter_runs hb w head h hr
  exact exclude rs ne pos bal h1 h2 hc ret

/-- A fixed cofactor, with arbitrary positive exponent of a sufficiently large prime. -/
theorem prime_power_family {b m p e : ℕ}
    (hb : 0 < b) (hm : 2 ≤ m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : (2*m)^(2*(m-1)) < p) :
    a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos _ h1 h2 _ ret
  exact (not_le.mpr large) (pronic_prime_bound hb hp rfl he hm form rs ne pos ⟨h1,h2⟩ ret)

/-- For m=1 no denominator level below p can occur. -/
theorem prime_power_alone {b p e : ℕ} (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = p^e ∨ b+1 = p^e) : a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos _ h1 h2 _ ret
  let q := p^e
  have hq : 0 < q := pow_pos hp.pos e
  have hs : (totals rs).1 < 1*q ∧ (totals rs).2 < 1*q := by
    unfold q; omega
  have hit : ∃ r ∈ rs, p ≤ den q r := by
    obtain ⟨r,hr⟩ := List.exists_mem_of_ne_nil rs ne
    refine ⟨r,hr,?_⟩
    have hu := num_lt hq (run_lt rs hs r hr)
    have hn := num_pos (pos r hr) q
    obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow hp).mp (den_dvd q r)
    cases j with
    | zero => rw [pow_zero] at hj; omega
    | succ i => rw [hj]; exact Nat.le_of_dvd (pow_pos hp.pos _) (dvd_pow_self _ (by omega))
  have cost1 : (rs.map (cost q p 1)).prod = 1 := by
    rw [cost_prime hp (show q = p^e from rfl)]
    have h := heavy_le hq rs pos
    have hx := (Nat.div_lt_iff_lt_mul hq).mpr hs.1
    have hy := (Nat.div_lt_iff_lt_mul hq).mpr hs.2
    rw [show heavy q rs = 0 by omega,pow_zero]
  have hd : p ∣ q := dvd_pow_self p he.ne'
  have hp1 := hp.one_lt
  suffices p ≤ (rs.map (cost q p 1)).prod by omega
  rcases form with hf|hf
  · have ht : (↑(b+1:ℕ):ℤ) ≡ 1 [ZMOD q] := by
      rw [Int.modEq_iff_dvd,hf]
      exact ⟨-1,by unfold q; push_cast; ring⟩
    rw [show b*(b+1) = q*(b+1) by rw [hf]] at ret
    exact threshold hp rfl (by decide) (by positivity) (Or.inl (by simpa [q] using ht)) rs pos hs ret hd hit
  · have ht : (b:ℤ) ≡ -(1:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      have heq : (b:ℤ)+1 = (q:ℤ) := by unfold q; exact_mod_cast hf
      exact ⟨-1,by linarith⟩
    rw [show b*(b+1) = q*b by rw [mul_comm,hf]] at ret
    exact threshold hp rfl (by decide) hb (Or.inr (by simpa [q] using ht)) rs pos hs ret hd hit

set_option pp.maxSteps 200
#print run
#print a
#print exact_of_exclusion
#print axioms exact_of_exclusion
#print prime_power_family
#print axioms prime_power_family
#print prime_power_alone
#print axioms prime_power_alone
end Boomerang

namespace Boomerang
open Projection

/-- Mixed pairs of additions classified by which parity comes first in the list. -/
def pairs : List ℕ → ℕ × ℕ
  | [] => (0,0)
  | r :: rs => ((pairs rs).2 + r*(totals rs).1,(pairs rs).1)

lemma pair_sum (rs : List ℕ) : (pairs rs).1 + (pairs rs).2 = (totals rs).1 * (totals rs).2 := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    rw [totals_cons,pairs]
    dsimp
    nlinarith

/-- The coefficient of the mixed pairs contributes a factor between 1 and M
    for each pair, because all earlier coordinates lie in this interval. -/
def second (n s u : ℕ) (x M : ℚ) : Prop :=
  (u:ℚ) ≤ (n:ℚ)^2*(x-1)-n*s ∧ (n:ℚ)^2*(x-1)-n*s ≤ u*M

lemma second_step {n s t r u : ℕ} {x y M : ℚ} (hn : 0 < n)
    (hy : second n t u y M) (hlo : 1 + s/(n:ℚ) ≤ x) (hhi : x ≤ 1 + s/(n:ℚ)*M) :
    second n (t+r) (u+r*s) (y+r/(n:ℚ)*x) M := by
  have h1 : (s:ℚ) ≤ n*(x-1) := by field_simp at hlo; linarith
  have h2 : (n:ℚ)*(x-1) ≤ s*M := by field_simp at hhi; linarith
  have he : (n:ℚ)^2*(y+r/(n:ℚ)*x-1)-n*((t+r:ℕ):ℚ) =
      (n:ℚ)^2*(y-1)-n*t+r*(n*(x-1)) := by push_cast; field_simp; ring
  unfold second
  rw [he]
  push_cast
  constructor
  · exact add_le_add hy.1 (mul_le_mul_of_nonneg_left h1 (by positivity))
  · linarith only [hy.2,mul_le_mul_of_nonneg_left h2 (show (0:ℚ) ≤ r by positivity)]

lemma second_bounds (n : ℕ) (hn : 0 < n) (rs : List ℕ) (M : ℚ)
    (hl : (shear n rs).1 ≤ M) (hr : (shear n rs).2 ≤ M) :
    second n (totals rs).1 (pairs rs).1 (shear n rs).1 M ∧
    second n (totals rs).2 (pairs rs).2 (shear n rs).2 M := by
  induction rs with
  | nil => simp [shear,totals,pairs,second]
  | cons r rs ih =>
    let v := shear n rs
    change v.2 + r/(n:ℚ)*v.1 ≤ M at hl
    change v.1 ≤ M at hr
    obtain ⟨_,hx,_,hlo,_,hu⟩ := shear_spec n hn rs
    change 1 ≤ v.1 at hx
    have hv : v.2 ≤ M := by
      have hp : 0 < v.1 := by linarith
      linarith [show (0:ℚ) ≤ r/(n:ℚ)*v.1 by positivity]
    obtain ⟨ha,hb⟩ := ih hr hv
    exact ⟨second_step hn hb hlo (hu M hr hv).1, ha⟩

private lemma pair_arithmetic {n s u v : ℕ} {X : ℚ} (hs : 0 < s)
    (hn : s^2 + s < n) (he : u+v = s*s)
    (hX : X ≤ 1 + s/(n:ℚ)*X) (h : (u:ℚ) ≤ v*X) :
    4*u < 2*s*s+s := by
  have hp : 0 < n := by omega
  have h1 : (n:ℚ) * X ≤ n + s * X := by field_simp at hX; linarith
  have h2 : (0:ℚ) ≤ (n:ℚ)-s := sub_nonneg.mpr (by exact_mod_cast (show s ≤ n by omega))
  have h3 : (u:ℚ)*n ≤ (u:ℚ)*s + (v:ℚ)*n := by
    linarith only [mul_le_mul_of_nonneg_right h h2,
      mul_le_mul_of_nonneg_left h1 (show (0:ℚ) ≤ v by positivity)]
  have hu : u*n ≤ u*s+v*n := by exact_mod_cast h3
  by_contra! hg
  have h4 := Nat.mul_le_mul_right (2*n-s) hg
  have ht : 2*n-s+s = 2*n := by omega
  nlinarith [congrArg (fun a => a*(4*u)) ht, congrArg (fun a => a*(2*s*s+s)) ht,
    Nat.mul_lt_mul_of_pos_left hn hs,congrArg (fun a => a*n) he]

theorem pair_bound {n s : ℕ} (rs : List ℕ) (hs : 0 < s) (hn : s^2+s<n)
    (h1 : (totals rs).1 = s) (h2 : (totals rs).2 = s) (ret : value n rs = 1) :
    4*(pairs rs).1 < 2*s*s+s ∧ 4*(pairs rs).2 < 2*s*s+s := by
  have hp : 0 < n := by omega
  obtain ⟨he,_,hy,_,_,hu⟩ := shear_spec n hp rs
  have h0 : 0 < (shear n rs).2 := by linarith
  have h := (div_eq_one_iff_eq h0.ne').mp (he.symm.trans ret)
  have hX := (hu (shear n rs).2 h.le le_rfl).2
  obtain ⟨ha,hb⟩ := second_bounds n hp rs _ h.le le_rfl
  have hsum := pair_sum rs
  rw [h1,h2] at hsum
  rw [h1,h] at ha
  rw [h2] at hb hX
  exact ⟨pair_arithmetic hs hn hsum hX (ha.1.trans hb.2),
    pair_arithmetic hs hn ((add_comm _ _).trans hsum) hX (hb.1.trans ha.2)⟩

set_option pp.maxSteps 200
#print pair_bound
#print axioms pair_bound
end Boomerang

namespace Boomerang
open Projection

lemma last_pairs (rs : List ℕ) (r : ℕ) :
    let t := totals (rs ++ [r])
    let u := pairs (rs ++ [r])
    (r ≤ t.1 ∧ r*t.2 ≤ u.2) ∨ (r ≤ t.2 ∧ r*t.1 ≤ u.1) := by
  induction rs with
  | nil => left; simp [pairs,totals]
  | cons i rs ih =>
    simp only [List.cons_append,totals_cons,pairs]
    rcases ih with ⟨hr,h⟩|⟨hr,h⟩
    · exact Or.inr ⟨hr,by nlinarith⟩
    · exact Or.inl ⟨by omega,h⟩

lemma end_bound {s r a b : ℕ} (hs : 0 < s) (ha : 4*a < 2*s*s+s)
    (hb : 4*b < 2*s*s+s) (hr : r*s ≤ a ∨ r*s ≤ b) : 2*r ≤ s := by
  by_contra! h
  rcases hr with h'|h' <;> nlinarith

theorem endpoint_bounds {n s l r : ℕ} (rs : List ℕ) (hs : 0 < s) (hn : s^2+s<n)
    (h1 : (totals (l::rs++[r])).1 = s) (h2 : (totals (l::rs++[r])).2 = s)
    (ret : value n (l::rs++[r]) = 1) : 2*l ≤ s ∧ 2*r ≤ s := by
  obtain ⟨ha,hb⟩ := pair_bound _ hs hn h1 h2 ret
  constructor
  · apply end_bound hs ha hb
    left
    rw [← h2]
    simp [pairs]
  · apply end_bound hs ha hb
    have h := last_pairs (l::rs) r
    dsimp only at h
    rw [h1,h2] at h
    tauto

namespace Projection

variable {p e q r : ℕ}

lemma below_prime (hp : p.Prime) (hq : q = p^e) (r : ℕ) : den q r < p ↔ den q r = 1 := by
  constructor
  · intro h
    obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hp).mp (show den q r ∣ p^e from hq ▸ den_dvd q r)
    cases i with
    | zero => simpa using hi
    | succ i =>
      have hd : p ∣ den q r := by rw [hi,pow_succ]; exact dvd_mul_left _ _
      exact (not_le.mpr h (Nat.le_of_dvd (den_pos (hq.symm ▸ pow_pos hp.pos e) r) hd)).elim
  · intro h; rw [h]; exact hp.one_lt

lemma light_end (hp : p.Prime) (hq : q = p^e) (hr : 0 < r) (hl : r < q) (t : ℤ) :
    proj q p t r = (1,0) ∧ den q r ≠ 1 := by
  have h0 := num_pos hr q
  have he := num_den q r
  have hn : den q r ≠ 1 := by
    intro hh
    rw [hh,mul_one] at he
    nlinarith
  exact ⟨by simp [proj,below_prime hp hq,hn],hn⟩

lemma two_units (hp : p.Prime) (hq : q = p^e) (t : ℤ) (ht : t^2 = 4)
    (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r) (sm : ∀ r ∈ rs, r < 2*q)
    (budget : heavy q rs ≤ 2) :
    let v := col (proj q p t) rs (1,0)
    (v.1 = 1 ∨ v.1 = 5) ∧ (heavy q rs ≤ 1 → v.1 = 1) ∧ (v.2 = 0 ∨ v.2 = t) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  induction rs with
  | nil => simp [col]
  | cons r rs ih =>
    have pos' : ∀ i ∈ rs, 0 < i := fun i hi => pos i (by simp [hi])
    have sm' : ∀ i ∈ rs, i < 2*q := fun i hi => sm i (by simp [hi])
    by_cases h : den q r = 1
    · have hc : heavy q (r::rs) = heavy q rs + 1 := by simp [heavy,h]
      rw [hc] at budget
      obtain ⟨_,hx,hy⟩ := ih pos' sm' (by omega)
      have he := hx (by omega)
      have hn := num_lt hq0 (sm r (by simp))
      rw [h] at hn
      have hpos := num_pos (pos r (by simp)) q
      have hu : num q r = 1 := by omega
      let v := col (proj q p t) rs (1,0)
      have hv : v.1 = 1 := he
      have hh : proj q p t r = (1,t) := by simp [proj,h,hp.one_lt,norm,hu]
      have hw : col (proj q p t) (r::rs) (1,0) = (1+t*v.2,t) := by
        change act (proj q p t r) v = _
        rw [hh]
        simp [act,hv]
      rw [hw,hc]
      change v.2 = 0 ∨ v.2 = t at hy
      rcases hy with hy|hy
      · simp [hy]
      · have hz : heavy q rs ≠ 0 := by
          intro h0
          have : v.2 = 0 := by
            cases rs with
            | nil => rfl
            | cons i is =>
              have hi : den q i ≠ 1 := by
                intro hi; simp [heavy,hi] at h0
              simp [v,col,act,proj,below_prime hp hq,hi]
          rw [this] at hy
          nlinarith
        simp [hy,← sq,ht,hz]
    · have hc : heavy q (r::rs) = heavy q rs := by simp [heavy,h]
      rw [hc] at budget
      obtain ⟨ha,hb,_⟩ := ih pos' sm' budget
      have hh : proj q p t r = (1,0) := by simp [proj,below_prime hp hq,h]
      have hw : col (proj q p t) (r::rs) (1,0) = ((col (proj q p t) rs (1,0)).1,0) := by
        simp only [col,List.foldr_cons,hh,act]; simp
      rw [hw,hc]
      exact ⟨ha,hb,Or.inl rfl⟩

end Projection
end Boomerang

namespace Boomerang
open Projection

private lemma twice_projection {p e q T l r : ℕ} {t : ℤ}
    (hp : p.Prime) (he : 0 < e) (hq : q = p^e) (hT : 0 < T)
    (ht : t^2 = 4) (hm : (T:ℤ) ≡ t [ZMOD q])
    (rs : List ℕ) (pos : ∀ i ∈ l::rs++[r], 0 < i)
    (small : (totals (l::rs++[r])).1 < 2*q ∧ (totals (l::rs++[r])).2 < 2*q)
    (h1 : l < q) (h2 : r < q)
    (ret : value (q*T) (l::rs++[r]) = 1) : p = 5 := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hd : p ∣ q := hq.symm ▸ dvd_pow_self p he.ne'
  have h := reduce_difference hp hq hd (hm.of_dvd (by exact_mod_cast hd : (p:ℤ) ∣ (q:ℤ)))
    hT _ pos ret
  obtain ⟨a,an⟩ := light_end hp hq (pos l (by simp)) h1 t
  obtain ⟨b,bn⟩ := light_end hp hq (pos r (by simp)) h2 t
  have hbudget := heavy_le hq0 _ pos
  have hleft := (Nat.div_lt_iff_lt_mul hq0).mpr small.1
  have hright := (Nat.div_lt_iff_lt_mul hq0).mpr small.2
  have hcost : heavy q rs ≤ 2 := by
    have heq : heavy q (l::rs++[r]) = heavy q rs := by simp [heavy,an,bn]
    rw [heq] at hbudget
    omega
  have hu := (two_units hp hq t ht rs (fun i hi => pos i (by simp [hi]))
    (fun i hi => run_lt _ small i (by simp [hi])) hcost).1
  have hx : dot (1,-1) (col (proj q p t) (l::rs++[r]) (1,1)) =
      (col (proj q p t) rs (1,0)).1 := by
    simp [col,List.foldr_append,a,b,dot,act]
  rw [hx] at h
  have hp5 : p ∣ 5 := by
    rcases hu with hu|hu <;> rw [hu] at h
    · exact dvd_trans (by exact_mod_cast h : p ∣ 1) (one_dvd 5)
    · exact_mod_cast h
  exact (Nat.prime_dvd_prime_iff_eq hp (by decide : Nat.Prime 5)).mp hp5

/-- An exception for twice a prime power can have prime base only five. -/
theorem twice_prime_power {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e) (h5 : p ≠ 5)
    (form : b = 2*p^e ∨ b+1 = 2*p^e) :
    a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos bal h1 h2 _ ret
  obtain ⟨l,tail,rfl⟩ := List.exists_cons_of_ne_nil ne
  have hn : tail ≠ [] := by
    intro e
    subst tail
    have hl := pos l (by simp)
    simp [totals] at bal
    omega
  have ht : ∃ (z : List ℕ) (i : ℕ), tail = z ++ [i] := by
    obtain ⟨i,z,hz⟩ := List.exists_cons_of_ne_nil (show tail.reverse ≠ [] by simpa using hn)
    exact ⟨z.reverse,i,by simpa using congrArg List.reverse hz⟩
  obtain ⟨rs,r,rfl⟩ := ht
  let s := (totals (l::rs++[r])).1
  have hs : 0 < s := by
    have hl := pos l (by simp)
    change 0 < (totals (rs++[r])).2 + l
    omega
  have hs' : s < b := h1
  have hl : s^2+s < b*(b+1) := by nlinarith
  obtain ⟨hl',hr'⟩ := endpoint_bounds rs hs hl rfl bal.symm ret
  let q := p^e
  have hle : b ≤ 2*q := by unfold q; omega
  have sm : (totals (l::rs++[r])).1 < 2*q ∧ (totals (l::rs++[r])).2 < 2*q :=
    ⟨h1.trans_le hle,h2.trans_le hle⟩
  apply h5
  rcases form with hf|hf
  · have hT : (↑(2*(b+1):ℕ):ℤ) ≡ 2 [ZMOD q] := by
      rw [Int.modEq_iff_dvd,hf]
      exact ⟨-4, by unfold q; push_cast; ring⟩
    rw [show b*(b+1) = q*(2*(b+1)) by rw [← mul_assoc,mul_comm q]; exact congrArg (· * (b+1)) hf] at ret
    exact twice_projection hp he (show q=p^e from rfl) (by positivity) (by decide : (2:ℤ)^2 = 4)
      hT rs pos sm (by omega) (by omega) ret
  · have hT : (↑(2*b:ℕ):ℤ) ≡ -2 [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      have h0 : (b:ℤ)+1 = 2*(q:ℤ) := by unfold q; exact_mod_cast hf
      exact ⟨-4,by push_cast; linarith⟩
    rw [show b*(b+1) = q*(2*b) by rw [hf]; unfold q; ring] at ret
    exact twice_projection hp he (show q=p^e from rfl) (by positivity) (by decide : (-2:ℤ)^2 = 4)
      hT rs pos sm (by omega) (by omega) ret

set_option pp.maxSteps 200
#print endpoint_bounds
#print axioms endpoint_bounds
#print twice_prime_power
#print axioms twice_prime_power
end Boomerang


namespace Boomerang.CentralPair
open Projection
variable {p e q : ℕ}

lemma isolated {t : ℤ} (hp : p.Prime) (hq : q = p^e) (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r)
    (small : ∀ r ∈ rs, r < 2*q) (apart : ¬ ∃ a b, rs = a ++ q::q::b) :
    (col (proj q p t) rs (1,0)).1 = 1 ∧
    ((col (proj q p t) rs (1,0)).2 = 0 ∨ ∃ a, rs = q::a) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  induction rs with
  | nil => simp [col]
  | cons i rs ih =>
    have ht : ¬ ∃ a b, rs = a ++ q::q::b := by
      rintro ⟨a,b,rfl⟩
      exact apart ⟨i::a,b,rfl⟩
    obtain ⟨hx,hy⟩ := ih (fun j hj => pos j (by simp [hj]))
      (fun j hj => small j (by simp [hj])) ht
    by_cases hd : den q i = 1
    · have hn := num_lt hq0 (small i (by simp))
      rw [hd] at hn
      have hi := num_pos (pos i (by simp)) q
      have hu : num q i = 1 := by omega
      have he := num_den q i
      rw [hu,hd,mul_one,mul_one] at he
      subst i
      rcases hy with hy|⟨a,rfl⟩
      · have hh : proj q p t q = (1,t) := by simp [proj,hd,Projection.norm,hu,hp.one_lt]
        simp only [col,List.foldr_cons,hh,act] at hx hy ⊢
        simp [hx,hy]
      · exact (apart ⟨[],a,rfl⟩).elim
    · have hh : proj q p t i = (1,0) := by simp [proj,below_prime hp hq,hd]
      simp only [col,List.foldr_cons,hh,act] at hx ⊢
      simp [hx]

theorem central {T : ℕ} (hp : p.Prime) (hq : q = p^e) (he : 0 < e) (hT : 0 < T)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (sm : (totals rs).1 < 2*q)
    (sz : (totals rs).1^2+(totals rs).1 < q*T)
    (ret : value (q*T) rs = 1) :
    ∃ a b : List ℕ, a ≠ [] ∧ b ≠ [] ∧ rs = a.reverse ++ q::q::b := by
  obtain ⟨l,tail,rfl⟩ := List.exists_cons_of_ne_nil ne
  have hn : tail ≠ [] := by
    intro h; subst tail
    have := pos l (by simp)
    simp [totals] at bal
    omega
  obtain ⟨r,z,hz⟩ := List.exists_cons_of_ne_nil (show tail.reverse ≠ [] by simpa using hn)
  have ht : tail = z.reverse ++ [r] := by simpa using congrArg List.reverse hz
  subst tail
  let rs := z.reverse
  change (totals (l::rs++[r])).1 < 2*q at sm
  change (totals (l::rs++[r])).1 = (totals (l::rs++[r])).2 at bal
  have hs : 0 < (totals (l::rs++[r])).1 := by
    change 0 < (totals (rs++[r])).2 + l
    have := pos l (by simp)
    omega
  obtain ⟨hl,hr⟩ := endpoint_bounds rs hs sz rfl bal.symm ret
  have hd : p ∣ q := hq.symm ▸ dvd_pow_self p he.ne'
  have h := reduce_difference hp hq hd (Int.ModEq.refl (T:ℤ)) hT _ pos ret
  obtain ⟨a,_⟩ := light_end hp hq (pos l (by simp)) (by omega) (T:ℤ)
  obtain ⟨b,_⟩ := light_end hp hq (pos r (by simp)) (by omega) (T:ℤ)
  have hx : dot (1,-1) (col (proj q p T) (l::rs++[r]) (1,1)) =
      (col (proj q p T) rs (1,0)).1 := by
    simp [col,List.foldr_append,a,b,dot,act]
  change (p:ℤ) ∣ dot (1,-1) (col (proj q p T) (l::rs++[r]) (1,1)) at h
  rw [hx] at h
  have hpair : ∃ a b, rs = a ++ q::q::b := by
    by_contra hh
    have hsm : (totals (l::rs++[r])).1 < 2*q ∧ (totals (l::rs++[r])).2 < 2*q :=
      ⟨sm,by rw [← bal]; exact sm⟩
    have hf := (isolated (t := T) hp hq rs (fun i hi => pos i (by simp [rs] at hi; simp [hi]))
      (fun i hi => run_lt _ hsm i (by simp [hi])) hh).1
    rw [hf] at h
    have ho : p ∣ 1 := by exact_mod_cast h
    exact hp.not_dvd_one ho
  obtain ⟨u,v,hu⟩ := hpair
  refine ⟨(l::u).reverse,v++[r],by simp,by simp,?_⟩
  change l::(rs++[r]) = _
  rw [hu]
  simp


end Boomerang.CentralPair

namespace Boomerang.Five

structure Mat where
  a : ℤ
  b : ℤ
  c : ℤ
  d : ℤ

def mid (t : ℤ) : Mat := ⟨1+t*t,t,t,t*t⟩

def extend (L : Bool) (M : Mat) (u w : ℤ) : Mat :=
  if L then
    ⟨u*M.a+w*M.c,u*M.b+w*M.d,w*M.a,w*M.b⟩
  else
    ⟨u*M.a+w*M.b,w*M.a,u*M.c+w*M.d,w*M.c⟩

def close (L : Bool) (M : Mat) : Mat :=
  if L then ⟨M.a-M.c,M.b-M.d,0,0⟩ else ⟨M.a+M.b,0,M.c+M.d,0⟩

structure Params where
  t : ℤ
  modulus : ℕ
  cap : ℕ
  minimum : ℕ

structure State where
  M : Mat
  l : ℕ
  r : ℕ
  leftOdd : Bool
  rightOdd : Bool
  a : ℕ
  b : ℕ
  product : ℕ

def initial (t : ℤ) : State := ⟨mid t,5,5,true,false,0,0,1⟩

def factor (P : Params) (s : State) : ℕ :=
  Nat.gcd (Nat.gcd P.modulus (s.M.b.natAbs*s.r))
    (Nat.gcd (s.M.c.natAbs*s.l) (s.M.d.natAbs*s.l*s.r))

def goLeft (P : Params) (s : State) : Bool :=
  s.r == 0 || (s.l != 0 &&
    Nat.gcd P.modulus (s.M.c.natAbs*s.l) ≤ Nat.gcd P.modulus (s.M.b.natAbs*s.r))

def level (L : Bool) (s : State) := if L then s.l else s.r
def raiseLevel (L : Bool) (s : State) : State :=
  if L then {s with l := 5*s.l} else {s with r := 5*s.r}

def fee (u d : ℕ) := 625*u/d

def useDigit (P : Params) (L : Bool) (s : State) (u : ℕ) : State :=
  let d := level L s
  let f := if L then s.leftOdd else s.rightOdd
  let a := s.a + (if f then fee u d else 0)
  let b := s.b + (if f then 0 else fee u d)
  let A := extend L s.M u ((d:ℤ)*P.t)
  if L then ⟨A,5,s.r,!s.leftOdd,s.rightOdd,a,b,s.product*u⟩
  else ⟨A,s.l,5,s.leftOdd,!s.rightOdd,a,b,s.product*u⟩

def finish (L : Bool) (s : State) : State :=
  if L then {s with M := close true s.M, l := 0}
  else {s with M := close false s.M, r := 0}

def every : ℕ → (ℕ → Bool) → Bool
  | 0, _ => true
  | i+1, f => f i && every i f

def prune (P : Params) (s : State) : Bool :=
  (s.a ≥ 625 || s.b ≥ 625) ||
  (P.cap != 0 && (P.cap < s.l || P.cap < s.r)) ||
  (s.l == 0 && s.r == 0 && s.product < P.minimum) ||
  (s.M.a.natAbs % factor P s != 0)

def step (P : Params) (s : State) (L : Bool) (f : State → Bool) : Bool :=
  let d := level L s
  (0 < d && d ≤ 625) && f (raiseLevel L s) &&
  every d (fun u =>
    u%5 == 0 || (f (useDigit P L s u) && f (finish L (useDigit P L s u))))

def test (P : Params) : ℕ → State → Bool
  | 0, _ => false
  | fuel+1, s => prune P s || step P s (goLeft P s) (test P fuel)

def small (q : ℕ) (t : ℤ) : Params := ⟨t,5^22,q,t.natAbs⟩
def big (t : ℤ) : Params := ⟨t,5^8,0,5^8⟩
def passed (P : Params) := test P 32 (initial P.t)


open Projection

variable {q e d r : ℕ} {P : Params} {s : State} {xs ys : List ℕ}

/-- Resource consumption on a given parity. For denominators above 625
    rounding down can only admit extra candidates. -/
def spent (q : ℕ) (f : Bool) : List ℕ → ℕ
  | [] => 0
  | i::is => (if f then fee (num q i) (den q i) else 0) + spent q (!f) is

def nums (q : ℕ) (rs : List ℕ) := (rs.map (num q)).prod

def good (q r : ℕ) : Prop :=
  num q r < den q r ∧ 5 ∣ den q r ∧ ¬ 5 ∣ num q r

structure Tail (q d : ℕ) (rs : List ℕ) : Prop where
  light : ∀ i ∈ rs, good q i
  head : match rs with
    | [] => d = 0
    | i::_ => 0 < d ∧ d ∣ den q i

def vec (P : Params) (q : ℕ) (sign : ℤ) (rs : List ℕ) : Vec :=
  if rs = [] then (1,0) else col (norm q P.t) rs (1,sign)

def form (M : Mat) (x y : Vec) : ℤ :=
  x.1*(M.a*y.1 + M.b*y.2) + x.2*(M.c*y.1 + M.d*y.2)

structure Data (P : Params) (q : ℕ) : Prop where
  power : ∃ e, q = 5^e
  modpow : ∃ k : ℕ, P.modulus = 5^k
  cap : P.cap = 0 ∨ q ≤ P.cap

structure Possible (P : Params) (q : ℕ) (s : State) (xs ys : List ℕ) : Prop where
  left : Tail q s.l xs
  right : Tail q s.r ys
  odd : s.a + spent q s.leftOdd xs + spent q s.rightOdd ys < 625
  even : s.b + spent q (!s.leftOdd) xs + spent q (!s.rightOdd) ys < 625
  prod : P.minimum ≤ s.product * nums q xs * nums q ys
  zero : (P.modulus:ℤ) ∣ form s.M (vec P q (-1) xs) (vec P q 1 ys)

lemma five_dvd_of_power {m n : ℕ} (hm : m ∣ 5^n) (h1 : m ≠ 1) : 5 ∣ m := by
  obtain ⟨k,_,rfl⟩ := (Nat.dvd_prime_pow (by decide : Nat.Prime 5)).mp hm
  cases k with
  | zero => contradiction
  | succ k => exact dvd_pow_self _ (by omega)

lemma good_of_lt (hq : q = 5^e) (hr : 0 < r) (hl : r < q) : good q r := by
  have hq0 : 0 < q := by rw [hq]; positivity
  have hu : num q r < den q r := by
    simpa using num_lt hq0 (m := 1) (by simpa using hl : r < 1*q)
  have h5 := five_dvd_of_power (show den q r ∣ 5^e from hq ▸ den_dvd q r)
    (show den q r ≠ 1 by have := num_pos hr q; omega)
  have hcp : Nat.Coprime (num q r) 5 := Nat.Coprime.of_dvd_right h5
    (Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_right r hq0))
  exact ⟨hu,h5,by intro h; have := hcp.gcd_eq_one; rw [Nat.gcd_eq_right h] at this; omega⟩

lemma Tail.bound (hq : 0 < q) (h : Tail q d xs) : d ≤ q := by
  cases xs with
  | nil => have hd : d = 0 := h.head; omega
  | cons i is =>
    have hd : d ∣ den q i := h.head.2
    exact Nat.le_of_dvd hq (hd.trans (den_dvd _ _))

lemma Tail.increase (c : Data P q) (h : Tail q d (r::xs)) (hne : den q r ≠ d) :
    Tail q (5*d) (r::xs) := by
  have hh : 0 < d ∧ d ∣ den q r := h.head
  obtain ⟨e,he⟩ := c.power
  obtain ⟨u,hu⟩ := hh.2
  have hu5 := five_dvd_of_power (show u ∣ 5^e from
    (show u ∣ den q r from ⟨d,hu.trans (mul_comm d u)⟩).trans (he ▸ den_dvd q r))
    (by intro hu1; simp [hu1] at hu; contradiction)
  refine ⟨h.light,show 0 < 5*d ∧ 5*d ∣ den q r from ⟨by have := hh.1; positivity,?_⟩⟩
  rw [hu,mul_comm 5 d]
  exact mul_dvd_mul_left d hu5

lemma Tail.rest (h : Tail q d (r::xs)) :
    Tail q (if xs = [] then 0 else 5) xs := by
  have hl : ∀ i ∈ xs, good q i := fun i hi => h.light i (by simp [hi])
  refine ⟨hl,?_⟩
  cases xs with
  | nil => rfl
  | cons i is => exact ⟨by simp, (hl i (by simp)).2.1⟩

lemma unit_top (P : Params) (q : ℕ) (sign : ℤ) (rs : List ℕ) (hl : ∀ i ∈ rs, good q i) :
    ¬ (5:ℤ) ∣ (col (norm q P.t) rs (1,sign)).1 := by
  induction rs with
  | nil => simp [col]
  | cons r rs ih =>
    have h := hl r (by simp)
    have h0 := ih (fun i hi => hl i (by simp [hi]))
    let v := col (norm q P.t) rs (1,sign)
    change ¬ (5:ℤ) ∣ (num q r:ℤ)*v.1 + (den q r:ℤ)*P.t*v.2
    have h5 : (5:ℤ) ∣ (den q r:ℤ)*P.t*v.2 :=
      dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (by exact_mod_cast h.2.1) _) _
    intro he
    have hx := (dvd_add_left h5).mp he
    rcases (show Prime (5:ℤ) by norm_num).dvd_or_dvd hx with ha|ha
    · exact h.2.2 (by exact_mod_cast ha)
    · exact h0 ha

lemma Tail.coordinates (h : Tail q d xs) (P : Params) (sign : ℤ) :
    ¬ (5:ℤ) ∣ (vec P q sign xs).1 ∧ (d:ℤ) ∣ (vec P q sign xs).2 := by
  cases xs with
  | nil => simp [vec]
  | cons r rs =>
    simp only [vec,List.cons_ne_nil,ite_false]
    refine ⟨unit_top _ _ _ _ h.light,?_⟩
    have hd : d ∣ den q r := h.head.2
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (by exact_mod_cast hd) _) _


lemma factor_dvd (cfg : Data P q) (h : Possible P q s xs ys) :
    factor P s ∣ s.M.a.natAbs := by
  let g := factor P s
  let x := vec P q (-1) xs
  let y := vec P q 1 ys
  obtain ⟨hx,hl⟩ := h.left.coordinates P (-1)
  obtain ⟨hy,hr⟩ := h.right.coordinates P 1
  have hg : g ∣ P.modulus := (Nat.gcd_dvd_left _ _).trans (Nat.gcd_dvd_left _ _)
  have hb : g ∣ s.M.b.natAbs*s.r := (Nat.gcd_dvd_left _ _).trans (Nat.gcd_dvd_right _ _)
  have hc : g ∣ s.M.c.natAbs*s.l := (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_left _ _)
  have hd : g ∣ s.M.d.natAbs*s.l*s.r := (Nat.gcd_dvd_right _ _).trans (Nat.gcd_dvd_right _ _)
  have hb' : (g:ℤ) ∣ s.M.b*s.r := Int.natAbs_dvd_natAbs.mp (by simpa only [Int.natAbs_mul,Int.natAbs_natCast] using hb)
  have hc' : (g:ℤ) ∣ s.M.c*s.l := Int.natAbs_dvd_natAbs.mp (by simpa only [Int.natAbs_mul,Int.natAbs_natCast] using hc)
  have hd' : (g:ℤ) ∣ s.M.d*s.l*s.r := Int.natAbs_dvd_natAbs.mp (by simpa only [Int.natAbs_mul,Int.natAbs_natCast] using hd)
  have hb'' : (g:ℤ) ∣ s.M.b*y.2*x.1 :=
    dvd_mul_of_dvd_left (hb'.trans (mul_dvd_mul_left _ hr)) _
  have hc'' : (g:ℤ) ∣ s.M.c*x.2*y.1 :=
    dvd_mul_of_dvd_left (hc'.trans (mul_dvd_mul_left _ hl)) _
  have hd'' : (g:ℤ) ∣ s.M.d*x.2*y.2 :=
    hd'.trans (mul_dvd_mul (mul_dvd_mul_left _ hl) hr)
  have ha : (g:ℤ) ∣ s.M.a*(x.1*y.1) := by
    rw [show s.M.a*(x.1*y.1) = form s.M x y -
        (s.M.b*y.2*x.1 + s.M.c*x.2*y.1 + s.M.d*x.2*y.2) by unfold form; ring]
    exact dvd_sub ((Int.ofNat_dvd.mpr hg).trans h.zero) (dvd_add (dvd_add hb'' hc'') hd'')
  have h5 : ¬ (5:ℤ) ∣ x.1*y.1 := fun h =>
    ((show Prime (5:ℤ) by norm_num).dvd_or_dvd h).elim hx hy
  have hcp : Nat.Coprime 5 (x.1*y.1).natAbs := by
    apply (Nat.Prime.coprime_iff_not_dvd (by decide : Nat.Prime 5)).mpr
    exact fun hh => h5 (Int.natAbs_dvd_natAbs.mp hh)
  obtain ⟨k,hk⟩ := cfg.modpow
  rw [hk] at hg
  have hcp' := Nat.Coprime.of_dvd_left hg (hcp.pow_left k)
  apply hcp'.dvd_of_dvd_mul_right
  simpa only [Int.natAbs_mul,Int.natAbs_natCast] using (Int.natAbs_dvd_natAbs.mpr ha)

lemma Tail.closed (h : Tail q 0 xs) : xs = [] := by
  cases xs with
  | nil => rfl
  | cons r rs => exact (Nat.lt_irrefl 0 h.head.1).elim

theorem no_prune (cfg : Data P q) (h : Possible P q s xs ys) : prune P s = false := by
  have hq : 0 < q := by obtain ⟨e,rfl⟩ := cfg.power; positivity
  have h1 := h.odd
  have h2 := h.even
  have hl := h.left.bound hq
  have hr := h.right.bound hq
  have hf := Nat.mod_eq_zero_of_dvd (factor_dvd cfg h)
  have hv : s.l = 0 → s.r = 0 → P.minimum ≤ s.product := by
    intro a b
    have hx := h.left
    have hy := h.right
    rw [a] at hx
    rw [b] at hy
    have hp := h.prod
    simpa [hx.closed,hy.closed,nums] using hp
  have hc := cfg.cap
  simp [prune,hf]
  grind

lemma every_true {f : ℕ → Bool} {n : ℕ} (h : every n f = true) :
    ∀ i < n, f i = true := by
  induction n with
  | zero => simp
  | succ n ih =>
    simp only [every,Bool.and_eq_true] at h
    intro i hi
    rcases Nat.eq_or_lt_of_le (Nat.le_of_lt_succ hi) with rfl|hle
    · exact h.1
    · exact ih h.2 _ hle



def child (P : Params) (L : Bool) (s : State) (u : ℕ) (rs : List ℕ) :=
  let s' := useDigit P L s u
  if rs = [] then finish L s' else s'

lemma child_left (h : Possible P q s (r::xs) ys) (he : den q r = s.l) :
    Possible P q (child P true s (num q r) xs) xs ys := by
  have hodd := h.odd
  have heven := h.even
  have hp := h.prod
  have hz := h.zero
  have ht := h.left.rest
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · by_cases hx : xs = [] <;> simpa [child,finish,useDigit,hx] using ht
  · by_cases hx : xs = [] <;> simpa [child,finish,useDigit,hx] using h.right
  · by_cases hx : xs = [] <;>
      simp [child,useDigit,finish,level,hx,spent,he] at hodd ⊢ <;> omega
  · by_cases hx : xs = [] <;> cases hf : s.leftOdd <;>
      simp [child,useDigit,finish,level,hx,spent,he,hf] at heven ⊢ <;> omega
  · by_cases hx : xs = [] <;>
      simpa [child,useDigit,finish,hx,nums,mul_assoc] using hp
  · have hstep : vec P q (-1) (r::xs) =
        act (norm q P.t r) (col (norm q P.t) xs (1,-1)) := rfl
    rw [hstep] at hz
    suffices hh : form (child P true s (num q r) xs).M (vec P q (-1) xs) (vec P q 1 ys) =
        form s.M (act (norm q P.t r) (col (norm q P.t) xs (1,-1))) (vec P q 1 ys) by
      rw [hh]; exact hz
    by_cases hx : xs = []
    · subst xs
      simp [form,vec,child,useDigit,level,finish,close,extend,act,Projection.norm,he,col]; ring
    · simp [form,vec,child,useDigit,level,extend,act,Projection.norm,he,hx]; ring

lemma child_right (h : Possible P q s xs (r::ys)) (he : den q r = s.r) :
    Possible P q (child P false s (num q r) ys) xs ys := by
  have hodd := h.odd
  have heven := h.even
  have hp := h.prod
  have hz := h.zero
  have ht := h.right.rest
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · by_cases hy : ys = [] <;> simpa [child,finish,useDigit,hy] using h.left
  · by_cases hy : ys = [] <;> simpa [child,finish,useDigit,hy] using ht
  · by_cases hy : ys = [] <;>
      simp [child,useDigit,finish,level,hy,spent,he] at hodd ⊢ <;> omega
  · by_cases hy : ys = [] <;> cases hf : s.rightOdd <;>
      simp [child,useDigit,finish,level,hy,spent,he,hf] at heven ⊢ <;> omega
  · by_cases hy : ys = [] <;>
      simpa [child,useDigit,finish,hy,nums,mul_assoc,mul_comm,mul_left_comm] using hp
  · have hstep : vec P q 1 (r::ys) =
        act (norm q P.t r) (col (norm q P.t) ys (1,1)) := rfl
    rw [hstep] at hz
    suffices hh : form (child P false s (num q r) ys).M (vec P q (-1) xs) (vec P q 1 ys) =
        form s.M (vec P q (-1) xs) (act (norm q P.t r) (col (norm q P.t) ys (1,1))) by
      rw [hh]; exact hz
    by_cases hy : ys = []
    · subst ys
      simp [form,vec,child,useDigit,level,finish,close,extend,act,Projection.norm,he,col]; ring
    · simp [form,vec,child,useDigit,level,extend,act,Projection.norm,he,hy]; ring



lemma step_cases {L : Bool} {f : State → Bool} (h : step P s L f = true) :
    0 < level L s ∧ f (raiseLevel L s) = true ∧
    ∀ u < level L s, ¬5 ∣ u → ∀ rs, f (child P L s u rs) = true := by
  simp only [step,Bool.and_eq_true,decide_eq_true_eq] at h
  refine ⟨h.1.1.1,h.1.2,?_⟩
  intro u hu hn rs
  have hw := every_true h.2 u hu
  have hne : u % 5 ≠ 0 := fun hz => hn (Nat.dvd_of_mod_eq_zero hz)
  simp only [Bool.or_eq_true,beq_iff_eq,hne,false_or,Bool.and_eq_true] at hw
  unfold child
  split <;> tauto

theorem sound (cfg : Data P q) (h : Possible P q s xs ys) (fuel : ℕ)
    (checked : test P fuel s = true) : False := by
  induction fuel generalizing s xs ys with
  | zero => simp [test] at checked
  | succ n ih =>
    simp only [test,no_prune cfg h,Bool.false_or] at checked
    cases hdir : goLeft P s <;> rw [hdir] at checked
    · obtain ⟨hl,hr,hc⟩ := step_cases checked
      change 0 < s.r at hl
      cases ys with
      | nil => exact hl.ne' h.right.head
      | cons r rs =>
        by_cases hd : den q r = s.r
        · have hg := h.right.light r (by simp)
          exact ih (child_right h hd) (hc (num q r) (lt_of_lt_of_eq hg.1 hd) hg.2.2 rs)
        · exact ih (s := raiseLevel false s) (xs := xs) (ys := r::rs)
            ⟨h.left,h.right.increase cfg hd,h.odd,h.even,h.prod,h.zero⟩ hr
    · obtain ⟨hl,hr,hc⟩ := step_cases checked
      change 0 < s.l at hl
      cases xs with
      | nil => exact hl.ne' h.left.head
      | cons r rs =>
        by_cases hd : den q r = s.l
        · have hg := h.left.light r (by simp)
          exact ih (child_left h hd) (hc (num q r) (lt_of_lt_of_eq hg.1 hd) hg.2.2 rs)
        · exact ih (s := raiseLevel true s) (xs := r::rs) (ys := ys)
            ⟨h.left.increase cfg hd,h.right,h.odd,h.even,h.prod,h.zero⟩ hr

set_option pp.maxSteps 200
#print sound
#print axioms sound


/-- If the large runs are isolated, each one is followed by a projection
    before the next one, and the first coordinate stays equal to one. -/
lemma isolated {t : ℤ} (hq : q = 5^e) (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r)
    (small : ∀ r ∈ rs, r < 2*q) (apart : ¬ ∃ a b, rs = a ++ q::q::b) :
    (col (proj q 5 t) rs (1,0)).1 = 1 ∧
    ((col (proj q 5 t) rs (1,0)).2 = 0 ∨ ∃ a, rs = q::a) :=
  CentralPair.isolated (t := t) (by decide : Nat.Prime 5) hq rs pos small apart

theorem central {T : ℕ} (hq : q = 5^e) (he : 0 < e) (hT : 0 < T)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (sm : (totals rs).1 < 2*q)
    (sz : (totals rs).1^2+(totals rs).1 < q*T)
    (ret : value (q*T) rs = 1) :
    ∃ a b : List ℕ, a ≠ [] ∧ b ≠ [] ∧ rs = a.reverse ++ q::q::b :=
  CentralPair.central (by decide : Nat.Prime 5) hq he hT rs ne pos bal sm sz ret

#print central
#print axioms central


lemma totals_append (a b : List ℕ) :
    totals (a++b) = if a.length % 2 = 0 then
      ((totals a).1+(totals b).1,(totals a).2+(totals b).2) else
      ((totals a).1+(totals b).2,(totals a).2+(totals b).1) := by
  induction a with
  | nil => simp [totals]
  | cons i a ih =>
    simp only [List.cons_append,totals_cons,List.length_cons,ih]
    split_ifs <;> simp <;> omega

lemma tail_totals (a b : List ℕ) (h1 : (totals (a.reverse ++ q::q::b)).1 < 2*q)
    (h2 : (totals (a.reverse ++ q::q::b)).2 < 2*q) :
    (totals a).1+(totals b).2 < q ∧ (totals a).2+(totals b).1 < q := by
  rw [totals_append,List.length_reverse,totals_reverse,totals_cons,totals_cons] at h1 h2
  split at h1 <;> simp_all only [ite_true,ite_false,Prod.fst_swap,Prod.snd_swap] <;> omega

lemma spent_le (hq : 0 < q) (rs : List ℕ) :
    q * spent q true rs ≤ 625*(totals rs).1 ∧ q * spent q false rs ≤ 625*(totals rs).2 := by
  induction rs with
  | nil => simp [spent]
  | cons i rs ih =>
    have hu : q * fee (num q i) (den q i) ≤ 625*i := by
      apply le_of_mul_le_mul_right _ (den_pos hq i)
      unfold fee
      rw [mul_assoc]
      have h := Nat.mul_le_mul_left q (Nat.div_mul_le_self (625 * num q i) (den q i))
      nlinarith only [h, num_den q i]
    simp only [spent,totals_cons,ite_true,Bool.not_true,Bool.false_eq_true,ite_false,
      zero_add,Bool.not_false]
    rw [mul_add,mul_add]
    constructor <;> omega

lemma combined_fee (hq : 0 < q) (a b : List ℕ) (ht : (totals a).1+(totals b).2 < q) :
    spent q true a + spent q false b < 625 := by
  apply lt_of_mul_lt_mul_left _ hq.le
  rw [mul_add,mul_comm q 625]
  exact (add_le_add (spent_le hq a).1 (spent_le hq b).2).trans_lt
    (by rw [← mul_add]; exact Nat.mul_lt_mul_of_pos_left ht (by decide))

lemma mod_col {t T : ℤ} {M : ℕ} (ht : T ≡ t [ZMOD M]) (q : ℕ) (rs : List ℕ) :
    let v := col (Projection.norm q T) rs (1,1)
    let w := col (Projection.norm q t) rs (1,1)
    v.1 ≡ w.1 [ZMOD M] ∧ v.2 ≡ w.2 [ZMOD M] := by
  induction rs with
  | nil => exact ⟨Int.ModEq.refl _,Int.ModEq.refl _⟩
  | cons i rs ih =>
    have hw := (Int.ModEq.refl (den q i:ℤ)).mul ht
    exact ⟨((Int.ModEq.refl (num q i:ℤ)).mul ih.1).add (hw.mul ih.2),hw.mul ih.1⟩

lemma mod_zero {T : ℕ} (hq : 0 < q) (hT : 0 < T)
    (ht : (T:ℤ) ≡ P.t [ZMOD P.modulus]) (rs : List ℕ) (pos : ∀ i ∈ rs, 0 < i)
    (ret : value (q*T) rs = 1) :
    (P.modulus:ℤ) ∣ dot (1,-1) (col (Projection.norm q P.t) rs (1,1)) := by
  obtain ⟨_,hy,he⟩ := den_reps hq hT rs pos
  have h : (col (Projection.norm q T) rs (1,1)).1 =
      (col (Projection.norm q T) rs (1,1)).2 := by
    exact_mod_cast (div_eq_one_iff_eq (by positivity)).mp (he.symm.trans ret)
  obtain ⟨hx,hy'⟩ := mod_col ht q rs
  rw [h] at hx
  simpa only [dot,one_mul,neg_one_mul,← sub_eq_add_neg] using
    Int.modEq_iff_dvd.mp (hy'.symm.trans hx)

lemma col_append (f : ℕ → Vec) (a b : List ℕ) (v : Vec) :
    col f (a++b) v = col f a (col f b v) := by simp [col,List.foldr_append]

lemma initial_form (hq : 0 < q) (a b : List ℕ) (ha : a ≠ []) (hb : b ≠ []) :
    form (mid P.t) (vec P q (-1) a) (vec P q 1 b) =
      dot (1,-1) (col (Projection.norm q P.t) (a.reverse ++ q::q::b) (1,1)) := by
  rw [col_append,transpose,List.reverse_reverse]
  have h1 : Projection.norm q P.t q = (1,P.t) := by
    simp [Projection.norm,num,den,Nat.div_self hq]
  simp only [vec,ha,hb,ite_false,col,List.foldr_cons,h1,form,act,mid,dot]
  ring



lemma start_tail (hq : q = 5^e) (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (h1 : (totals rs).1 < q) (h2 : (totals rs).2 < q) : Tail q 5 rs := by
  have h : ∀ i ∈ rs, good q i := by
    intro i hi
    have hl : i < 1*q := run_lt rs (by simpa using And.intro h1 h2) i hi
    exact good_of_lt hq (pos i hi) (by simpa using hl)
  refine ⟨h,?_⟩
  cases rs with
  | nil => contradiction
  | cons r rs => exact ⟨by decide,(h r (by simp)).2.1⟩

theorem exclude {T : ℕ} (hq : q = 5^e) (he : 0 < e) (hT : 0 < T)
    (cfg : Data P q) (ht : (T:ℤ) ≡ P.t [ZMOD P.modulus]) (hmin : P.minimum ≤ T)
    (checked : passed P = true)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (sm : (totals rs).1 < 2*q)
    (sz : (totals rs).1^2+(totals rs).1 < q*T)
    (ret : value (q*T) rs = 1) : False := by
  have hq0 : 0 < q := by rw [hq]; positivity
  have hz := mod_zero hq0 hT ht rs pos ret
  have hp := numerator_product hq0 hT rs pos ne ret
  have hu : 0 < (rs.map (num q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
    exact num_pos (pos j hj) _
  have hprod := hmin.trans (Nat.le_of_dvd hu hp)
  obtain ⟨a,b,ha,hb,rfl⟩ := central hq he hT rs ne pos bal sm sz ret
  have hs := tail_totals a b sm (by rw [← bal]; exact sm)
  apply sound cfg (s := initial P.t) (xs := a) (ys := b) _ 32 checked
  refine ⟨?_,?_,?_,?_,?_,?_⟩
  · exact start_tail hq a ha (fun i hi => pos i (by simp [hi])) (by omega) (by omega)
  · exact start_tail hq b hb (fun i hi => pos i (by simp [hi])) (by omega) (by omega)
  · simpa [initial] using combined_fee hq0 a b hs.1
  · simpa [initial,add_comm] using combined_fee hq0 b a (by rw [add_comm]; exact hs.2)
  · have huq : num q q = 1 := by simp [num,Nat.div_self hq0]
    simpa [initial,nums,List.map_reverse,List.prod_reverse,huq] using hprod
  · change (P.modulus:ℤ) ∣ form (mid P.t) (vec P q (-1) a) (vec P q 1 b)
    rw [initial_form hq0 a b ha hb]
    exact hz

#print exclude
#print axioms exclude

set_option maxRecDepth 16384
set_option maxHeartbeats 8000000
theorem row5m : passed (small 5 18) = true := by decide +kernel
theorem row5p : passed (small 5 22) = true := by decide +kernel
theorem row25m : passed (small 25 98) = true := by decide +kernel
theorem row25p : passed (small 25 102) = true := by decide +kernel
theorem row125m : passed (small 125 498) = true := by decide +kernel
theorem row125p : passed (small 125 502) = true := by decide +kernel
theorem row625m : passed (small 625 2498) = true := by decide +kernel
theorem row625p : passed (small 625 2502) = true := by decide +kernel
theorem row3125m : passed (small 3125 12498) = true := by decide +kernel
theorem row3125p : passed (small 3125 12502) = true := by decide +kernel
theorem row15625m : passed (small 15625 62498) = true := by decide +kernel
theorem row15625p : passed (small 15625 62502) = true := by decide +kernel
theorem row78125m : passed (small 78125 312498) = true := by decide +kernel
theorem row78125p : passed (small 78125 312502) = true := by decide +kernel
theorem limitP : passed (big 2) = true := by decide +kernel
theorem limitM : passed (big (-2)) = true := by decide +kernel

theorem settings {T : ℕ} (hq : q = 5^e) (he : 0 < e)
    (ht : T = 4*q+2 ∨ T+2 = 4*q) :
    ∃ P, Data P q ∧ (T:ℤ) ≡ P.t [ZMOD P.modulus] ∧ P.minimum ≤ T ∧ passed P = true := by
  by_cases hl : 8 ≤ e
  · have hdiv : 5^8 ∣ q := hq.symm ▸ Nat.pow_dvd_pow 5 hl
    have hs : 5^8 ≤ q := Nat.le_of_dvd (hq.symm ▸ pow_pos (by decide) e) hdiv
    have hd : (↑(5^8:ℕ):ℤ) ∣ (q:ℤ) := Int.ofNat_dvd.mpr hdiv
    rcases ht with ht|ht
    · refine ⟨big 2,⟨⟨e,hq⟩,⟨8,rfl⟩,Or.inl rfl⟩,?_,by change 5^8 ≤ T; omega,limitP⟩
      change (T:ℤ) ≡ 2 [ZMOD (↑(5^8:ℕ):ℤ)]
      rw [Int.modEq_iff_dvd, show (2:ℤ)-T = -4*(q:ℤ) by omega]
      exact dvd_mul_of_dvd_right hd _
    · refine ⟨big (-2),⟨⟨e,hq⟩,⟨8,rfl⟩,Or.inl rfl⟩,?_,by change 5^8 ≤ T; omega,limitM⟩
      change (T:ℤ) ≡ -2 [ZMOD (↑(5^8:ℕ):ℤ)]
      rw [Int.modEq_iff_dvd, show (-2:ℤ)-T = -4*(q:ℤ) by omega]
      exact dvd_mul_of_dvd_right hd _
  · refine ⟨small q T,⟨⟨e,hq⟩,⟨22,rfl⟩,Or.inr le_rfl⟩,Int.ModEq.refl _,by simp [small],?_⟩
    have hT : T = 4*q+2 ∨ T = 4*q-2 := by omega
    rcases hT with rfl|rfl
    · subst q
      interval_cases e
      · exact row5p
      · exact row25p
      · exact row125p
      · exact row625p
      · exact row3125p
      · exact row15625p
      · exact row78125p
    · subst q
      interval_cases e
      · exact row5m
      · exact row25m
      · exact row125m
      · exact row625m
      · exact row3125m
      · exact row15625m
      · exact row78125m

theorem twice_five_power {b : ℕ} (hb : 0 < b) (he : 0 < e)
    (hf : b = 2*5^e ∨ b+1 = 2*5^e) : a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos bal h1 _ _ ret
  let q := 5^e
  have hform : b = 2*q ∨ b+1 = 2*q := hf
  have hT : ∃ T : ℕ, 0 < T ∧ (T = 4*q+2 ∨ T+2 = 4*q) ∧ b*(b+1) = q*T := by
    rcases hform with hf|hf
    · exact ⟨2*(b+1),by positivity,Or.inl (by omega),by rw [hf]; ring⟩
    · exact ⟨2*b,by positivity,Or.inr (by omega),by rw [hf]; ring⟩
  obtain ⟨T,hT,hcase,hN⟩ := hT
  obtain ⟨P,cfg,ht,hmin,checked⟩ := settings (q := q) rfl he hcase
  rw [hN] at ret
  exact exclude rfl he hT cfg ht hmin checked rs ne pos bal (by omega)
    (by rw [← hN]; nlinarith) ret

end Boomerang.Five

namespace Boomerang

/-- All positive powers of all primes, including the exceptional base five. -/
theorem twice_power {b p e : ℕ} (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (hf : b = 2*p^e ∨ b+1 = 2*p^e) :
    a (b*(b+1)) = 2*(b+1) := by
  by_cases h : p = 5
  · subst p
    exact Five.twice_five_power hb he hf
  · exact twice_prime_power hb hp he h hf

#print Five.twice_five_power
#print axioms Five.twice_five_power
#print twice_power
#print axioms twice_power

end Boomerang

namespace Boomerang.Projection

/-- Two neighboring run lengths divisible by the same prime. -/
def Hits (p : ℕ) : List ℕ → Prop
  | a::b::xs => (p ∣ a ∧ p ∣ b) ∨ Hits p (b::xs)
  | _ => False

variable {p q T b r l s : ℕ}

lemma prime_light (hp : p.Prime) (t : ℤ) (h : ¬p ∣ r) :
    proj p p t r = (1,0) := by
  have he : den p r ≠ 1 := by
    intro he
    have hv := num_den p r
    rw [he,mul_one] at hv
    exact h ⟨_,hv.symm⟩
  simp [proj,below_prime hp (show p = p^1 by simp),he]

lemma prime_high (hp : p.Prime) (t : ℤ) (h : p ∣ r) :
    proj p p t r = ((num p r:ℤ),t) ∧ p*num p r = r := by
  have he : den p r = 1 := by rw [den,Nat.gcd_eq_right h,Nat.div_self hp.pos]
  exact ⟨by simp [proj,he,hp.one_lt,norm], by simpa [he] using num_den p r⟩

lemma next_zero (hp : p.Prime) (t : ℤ) (xs : List ℕ) (h : p ∣ l)
    (hn : ¬Hits p (l::xs++[r])) :
    (col (proj p p t) (xs++[r]) (1,1)).2 = 0 := by
  cases xs with
  | nil =>
    have hr : ¬p ∣ r := fun hr => hn (by simp [Hits,h,hr])
    simp [col,prime_light hp t hr,act]
  | cons x xs =>
    have hx : ¬p ∣ x := fun hx => hn (by simp [Hits,h,hx])
    simp [col,prime_light hp t hx,act]

lemma hits_tail (xs : List ℕ) (hn : ¬Hits p (l::xs++[r])) :
    ¬Hits p (xs++[r]) := by
  intro h
  apply hn
  cases xs with
  | nil => simp [Hits] at h
  | cons x xs => exact Or.inr h

lemma sparse_top (hp : p.Prime) (xs : List ℕ)
    (hs : ∀ i ∈ xs, 0 < i ∧ i < p^2)
    (hr : ¬ (p:ℤ)^2 ∣ (p:ℤ)*T+r)
    (hn : ¬Hits p (xs++[r])) :
    ¬(p:ℤ) ∣ (col (proj p p T) (xs++[r]) (1,1)).1 := by
  induction xs with
  | nil =>
    by_cases h : p ∣ r
    · obtain ⟨he,he'⟩ := prime_high hp T h
      simp only [List.nil_append,col,List.foldr_cons,List.foldr_nil,he,act,mul_one]
      intro hd
      apply hr
      have hh : (p:ℤ)*num p r = r := by exact_mod_cast he'
      rw [← hh,sq]
      convert mul_dvd_mul (dvd_refl (p:ℤ)) hd using 1
      ring
    · have h0 := (Nat.prime_iff_prime_int.mp hp).not_dvd_one
      simpa [col,prime_light hp T h,act] using h0
  | cons i xs ih =>
    have h0 := ih (fun a ha => hs a (by simp [ha])) (hits_tail xs hn)
    let v := col (proj p p T) (xs++[r]) (1,1)
    change ¬(p:ℤ) ∣ v.1 at h0
    change ¬(p:ℤ) ∣ (act (proj p p T i) v).1
    by_cases hi : p ∣ i
    · have hv : v.2 = 0 := next_zero hp T xs hi hn
      obtain ⟨he,he'⟩ := prime_high hp T hi
      simp only [he,act,hv,mul_zero,add_zero]
      intro hd
      have hu : p ∣ num p i := by
        exact_mod_cast ((Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hd).resolve_right h0
      obtain ⟨hi1,hi2⟩ := hs i (by simp)
      apply (not_le.mpr hi2)
      apply Nat.le_of_dvd hi1
      rw [← he',sq]
      exact mul_dvd_mul (dvd_refl p) hu
    · simpa [prime_light hp T hi,act] using h0

theorem neighboring_prime (hp : p.Prime) (hT : 0 < T) (xs : List ℕ)
    (hs : ∀ i ∈ l::xs++[r], 0 < i ∧ i < p^2)
    (hl : ¬ (p:ℤ)^2 ∣ (p:ℤ)*T-l) (hr : ¬ (p:ℤ)^2 ∣ (p:ℤ)*T+r)
    (ret : Boomerang.value (p*T) (l::xs++[r]) = 1) :
    Hits p (l::xs++[r]) := by
  by_contra hn
  have hd := reduce_difference (e := 1) hp (by simp : p=p^1) (dvd_refl p)
    (Int.ModEq.refl (T:ℤ)) hT _ (fun i hi => (hs i hi).1) ret
  have h0 := sparse_top hp xs (fun i hi => hs i (by simp [hi])) hr (hits_tail xs hn)
  let v := col (proj p p T) (xs++[r]) (1,1)
  change ¬(p:ℤ) ∣ v.1 at h0
  change (p:ℤ) ∣ dot (1,-1) (act (proj p p T l) v) at hd
  by_cases h : p ∣ l
  · have hv : v.2 = 0 := next_zero hp T xs h hn
    obtain ⟨he,he'⟩ := prime_high hp T h
    have hd' : (p:ℤ) ∣ ((num p l:ℤ)-T)*v.1 := by
      simpa [he,dot,act,hv,add_mul,sub_eq_add_neg] using hd
    have hu := ((Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hd').resolve_right h0
    have hh : (p:ℤ)*num p l = l := by exact_mod_cast he'
    apply hl
    rw [← hh,sq,← mul_sub]
    apply mul_dvd_mul (dvd_refl _)
    simpa only [neg_sub] using (dvd_neg.mpr hu)
  · apply h0
    simpa [prime_light hp T h,dot,act] using hd

end Boomerang.Projection

namespace Boomerang.Projection

variable {b p q s l r : ℕ}

lemma pronic_avoid {z : ℤ} (hp : p.Prime) (hd : p ∣ b*(b+1))
    (hg : 3*b+1 < 2*p^2) (hz : -(b:ℤ) < 2*z ∧ 2*z < b) :
    ¬(p:ℤ)^2 ∣ (b:ℤ)*(b+1)+z := by
  have hi : 3*(b:ℤ)+1 < 2*(p:ℤ)^2 := by exact_mod_cast hg
  intro ha
  rcases hp.dvd_mul.mp hd with hb|hb
  · have hc : (p:ℤ)^2 ∣ (b:ℤ)^2 := pow_dvd_pow_of_dvd (by exact_mod_cast hb) _
    have he : (p:ℤ)^2 ∣ (b:ℤ)+z := by
      convert dvd_sub ha hc using 1
      ring
    have := Int.le_of_dvd (by omega) he
    omega
  · have hc : (p:ℤ)^2 ∣ ((b:ℤ)+1)^2 := pow_dvd_pow_of_dvd (by exact_mod_cast hb) _
    have he : (p:ℤ)^2 ∣ (b:ℤ)+1-z := by
      convert dvd_sub hc ha using 1
      ring
    have := Int.le_of_dvd (by omega) he
    omega

/-- A sufficiently large prime must divide adjacent runs, regardless of length. -/
theorem large_neighbor (hp : p.Prime) (hd : p ∣ b*(b+1)) (hg : 3*b+1 < 2*p^2)
    (xs : List ℕ) (pos : ∀ i ∈ l::xs++[r], 0 < i)
    (h1 : (totals (l::xs++[r])).1 = s) (h2 : (totals (l::xs++[r])).2 = s)
    (hs : 0 < s) (hsb : s < b) (ret : value (b*(b+1)) (l::xs++[r]) = 1) :
    Hits p (l::xs++[r]) := by
  have hb : 0 < b := by omega
  have hn : s^2+s < b*(b+1) := by nlinarith
  obtain ⟨hl,hr⟩ := endpoint_bounds xs hs hn h1 h2 ret
  have ht1 := pronic_avoid (z := -(l:ℤ)) hp hd hg (by omega)
  have ht2 := pronic_avoid (z := r) hp hd hg (by omega)
  obtain ⟨T,hT⟩ := hd
  have htp : 0 < T := Nat.pos_of_mul_pos_left (hT ▸ (by positivity : 0 < b*(b+1)))
  have hte : (b:ℤ)*(b+1) = (p:ℤ)*T := by exact_mod_cast hT
  rw [hte] at ht1 ht2
  rw [hT] at ret
  apply neighboring_prime hp htp xs _ (by simpa only [sub_eq_add_neg] using ht1) ht2 ret
  intro i hi
  refine ⟨pos i hi, ?_⟩
  rw [sq]
  exact run_lt (m := p) (q := p) (l::xs++[r]) (by rw [← sq,h1,h2]; constructor <;> omega) i hi

end Boomerang.Projection

namespace Boomerang
open Projection

lemma four_hit {p l x y r : ℕ} (h : Hits p [l,x,y,r]) (he : l+y=x+r) :
    (p ∣ x ∨ p ∣ y) ∧ (p ∣ x-l ∨ (p ∣ x ∧ p ∣ y)) := by
  simp only [Hits,or_false] at h
  rcases h with ⟨hl,hx⟩|⟨hx,hy⟩|⟨hy,hr⟩
  · exact ⟨Or.inl hx, Or.inl (Nat.dvd_sub hx hl)⟩
  · exact ⟨Or.inl hx, Or.inr ⟨hx,hy⟩⟩
  · rw [show x-l=y-r by omega]
    exact ⟨Or.inr hy, Or.inl (Nat.dvd_sub hy hr)⟩

/-- The short-return conclusion holds under this pair of prime divisibility
hypotheses, independently of any other prime factors. -/
theorem two_large_primes {b p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q)
    (hdp : p ∣ b*(b+1)) (hdq : q ∣ b*(b+1))
    (hgp : 3*b+1 < 2*p^2) (hgq : 3*b+1 < 2*q^2)
    (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ i ∈ rs, 0 < i) (bal : (totals rs).1 = (totals rs).2)
    (hb : (totals rs).1 < b) : value (b*(b+1)) rs ≠ 1 := by
  intro ret
  have hs : (totals rs).1^2 < b*(b+1) := by nlinarith
  obtain ⟨l,x,y,r,rfl,hf,_⟩ := small_return rs ne len pos ⟨bal,hs⟩ ret
  have hc := (Nat.coprime_primes hp hq).mpr hne
  have hbig : b < p*q := by
    rcases le_total p q with h|h <;> nlinarith
  have hno : ∀ i, 0 < i → i < b → p ∣ i → q ∣ i → False :=
    fun i hi hlt a c => (not_le.mpr (hlt.trans hbig))
      (Nat.le_of_dvd hi (hc.mul_dvd_of_dvd_of_dvd a c))
  have hl := pos l (by simp)
  have hx := pos x (by simp)
  have hy := pos y (by simp)
  have hr := pos r (by simp)
  have h1 : (totals [l,x,y,r]).1 = l+y := by simp [totals,add_comm]
  have he : l+y=x+r := by simpa [totals,add_comm] using bal
  have h2 : (totals [l,x,y,r]).2 = l+y := bal.symm.trans h1
  rw [h1] at hb
  have hxy : l < x := by
    have ha := hf.spread
    have hlt : (x:ℤ)+r < (x:ℤ)+y := by
      by_contra! hle
      nlinarith [show 0 ≤ (x:ℤ)+y by positivity]
    omega
  obtain ⟨pm,ph⟩ := four_hit
    (large_neighbor (l:=l) (r:=r) hp hdp hgp [x,y] pos h1 h2 (by omega) hb ret) he
  obtain ⟨qm,qh⟩ := four_hit
    (large_neighbor (l:=l) (r:=r) hq hdq hgq [x,y] pos h1 h2 (by omega) hb ret) he
  have nx := hno x hx (by omega)
  have ny := hno y hy (by omega)
  have nz := hno (x-l) (by omega) (by omega)
  tauto

#print Boomerang.Projection.Hits
#print Boomerang.Projection.large_neighbor
#print axioms Boomerang.Projection.large_neighbor
#print two_large_primes
#print axioms two_large_primes
end Boomerang

namespace Boomerang.Projection

variable {p e q m T : ℕ}

lemma den_one (hq : 0 < q) (r : ℕ) : den q r = 1 ↔ q ∣ r := by
  constructor
  · intro h
    have hf := num_den q r
    rw [h,mul_one] at hf
    exact ⟨_,hf.symm⟩
  · intro h
    rw [den,Nat.gcd_eq_right h,Nat.div_self hq]

def imbalance (rs : List ℕ) : ℤ := (totals rs).1 - (totals rs).2

lemma imbalance_cons (r : ℕ) (rs : List ℕ) :
    imbalance (r::rs) = r-imbalance rs := by
  simp only [imbalance,totals_cons,Nat.cast_add]
  ring

/-- If just one run fails to be divisible by q, the difference of
the two parity subtotals cannot be divisible by q. -/
lemma heavy_cases (hq : 0 < q) (rs : List ℕ) :
    (heavy q rs = rs.length ∧ (q:ℤ) ∣ imbalance rs ∧ ∀ r ∈ rs, den q r = 1) ∨
    (heavy q rs + 1 = rs.length ∧ ¬ (q:ℤ) ∣ imbalance rs) ∨
    heavy q rs + 2 ≤ rs.length := by
  induction rs with
  | nil => simp [heavy,imbalance,totals]
  | cons r rs ih =>
    rw [imbalance_cons,List.length_cons]
    by_cases he : den q r = 1
    · have hc : heavy q (r::rs) = heavy q rs + 1 := by simp [heavy,he]
      have hd : (q:ℤ) ∣ (r:ℤ) := by exact_mod_cast (den_one hq r).mp he
      rw [hc]
      rcases ih with ⟨hi,hh,ht⟩|⟨hi,hh⟩|hi
      · exact Or.inl ⟨by omega,dvd_sub hd hh,by simpa [he] using ht⟩
      · apply Or.inr
        refine Or.inl ⟨by omega,fun h => hh ?_⟩
        simpa using dvd_sub hd h
      · exact Or.inr (Or.inr (by omega))
    · have hc : heavy q (r::rs) = heavy q rs := by simp [heavy,he]
      have hd : ¬ (q:ℤ) ∣ (r:ℤ) := by exact_mod_cast mt (den_one hq r).mpr he
      rw [hc]
      right
      rcases ih with ⟨hi,hh,_⟩|⟨hi,_⟩|hi
      · refine Or.inl ⟨by omega,fun h => hd ?_⟩
        simpa using dvd_add h hh
      · exact Or.inr (by omega)
      · exact Or.inr (by omega)

theorem length_or_base (hp : p.Prime) (hq : q = p^e) (he : 0 < e)
    (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (bal : (totals rs).1 = (totals rs).2) (ret : Boomerang.value (q*T) rs = 1) :
    T ≤ m^rs.length ∨ p ≤ (2*m)^(rs.length-2) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpd : p ∣ q := by rw [hq]; exact dvd_pow_self p he.ne'
  rcases heavy_cases hq0 rs with ⟨_,_,all⟩|⟨_,hn⟩|hl
  · left
    have hu : 0 < (rs.map (num q)).prod := by
      apply List.prod_pos
      intro i hi
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
      exact num_pos (pos j hj) _
    apply (Nat.le_of_dvd hu (numerator_product hq0 hT rs pos ne ret)).trans
    rw [← List.prod_replicate,← List.map_const']
    apply List.prod_le_prod
    intro i hi
    have hu' := num_lt hq0 (run_lt rs small i hi)
    rw [all i hi,mul_one] at hu'
    exact hu'.le
  · exact (hn (by simp [imbalance,bal])).elim
  · right
    have hit : ∃ r ∈ rs, p ≤ den q r := by
      by_contra! h
      have ha : heavy q rs = rs.length := by
        unfold heavy
        rw [List.filter_eq_self.mpr (by
          intro i hi
          exact beq_iff_eq.mpr ((below_prime hp hq i).mp (h i hi)))]
      omega
    have ht' := threshold hp hq hm hT ht rs pos small ret hpd hit
    rw [cost_prime hp hq] at ht'
    exact ht'.trans (Nat.pow_le_pow_right (by positivity) (by omega))

end Boomerang.Projection

namespace Boomerang.Projection

variable {p e q m T b : ℕ}

private lemma base_arith (hm : 2 ≤ m) (hpq : p ≤ q) (hT : m^2*q ≤ T+m)
    {k : ℕ} (hk : 2 ≤ k) (hp : (2*m)^(k-2) < p) : m^k < T := by
  have h1 := Nat.pow_le_pow_left (show m ≤ 2*m by omega) (k-2)
  have h2 := Nat.mul_le_mul_left (m^2) (show m^(k-2)+1 ≤ q by omega)
  have h3 : m^2 * m^(k-2) = m^k := by rw [← pow_add,show 2+(k-2)=k by omega]
  nlinarith

/-- A bound for the prime base as a function of run count and cofactor. -/
theorem base_by_length (hp : p.Prime) (hq : q = p^e) (he : 0 < e)
    (hm : 2 ≤ m) (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (bal : (totals rs).1 = (totals rs).2) (small : (totals rs).1 < b)
    (ret : Boomerang.value (b*(b+1)) rs = 1) :
    p ≤ (2*m)^(rs.length-2) := by
  have hb : 0 < b := by omega
  have hlen : 2 ≤ rs.length := by
    match rs with
    | [] => contradiction
    | [r] =>
      have hr := pos r (by simp)
      simp [totals] at bal
      omega
    | _::_::_ => simp
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpq : p ≤ q := Nat.le_of_dvd hq0 (by rw [hq]; exact dvd_pow_self p he.ne')
  have hm0 : 0 < m := by omega
  by_contra! h
  rcases form with hf | hf
  · have ht : (↑(m*(b+1)):ℤ) ≡ m [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    rw [show b*(b+1) = q*(m*(b+1)) by rw [← mul_assoc, mul_comm q, ← hf]] at ret
    have ha := (length_or_base hp hq he hm0 (by positivity) (Or.inl ht)
      rs ne pos hs bal ret).resolve_right (not_le.mpr h)
    exact (not_lt.mpr ha) (base_arith hm hpq (by rw [hf]; nlinarith) hlen h)
  · have ht : (↑(m*b):ℤ) ≡ -(m:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
    rw [show b*(b+1) = q*(m*b) by rw [hf]; ring] at ret
    have ha := (length_or_base hp hq he hm0 (by positivity) (Or.inr ht)
      rs ne pos hs bal ret).resolve_right (not_le.mpr h)
    exact (not_lt.mpr ha) (base_arith hm hpq (by nlinarith [congrArg (m*·) hf]) hlen h)

#print base_by_length
#print axioms base_by_length
end Boomerang.Projection

namespace Boomerang.Four

private lemma gap {a z : ℤ} (ha : 0 < a) (lo : 0 < a^2-z^2) (hi : a^2-z^2 < a) :
    False := by
  have hz : 0 ≤ |z| := abs_nonneg _
  have he : |z|^2 = z^2 := sq_abs z
  have hlt : |z| < a := by
    by_contra! h
    nlinarith [mul_nonneg (sub_nonneg.mpr h) (show 0 ≤ |z| + a by omega)]
  have : |z|+1 ≤ a := by omega
  nlinarith [mul_nonneg (sub_nonneg.mpr this) (show 0 ≤ a+|z| by omega)]

variable {N s x y : ℤ} (h : Four N s x y)
include h

theorem product_strict : 16*(x*y*((s-x)*(s-y))) < s^4 := by
  have hp := h.size.1
  have hx := h.xp
  have hxs := h.xs
  have hy := h.yp
  have hys := h.ys
  have h1 : 0 ≤ s^2*(s-2*x)^2 := by positivity
  have h2 : 0 ≤ 4*x*(s-x)*(s-2*y)^2 :=
    mul_nonneg (mul_nonneg (by positivity) (by omega)) (sq_nonneg _)
  have h3 : 0 < s^2*(s-2*x)^2 + 4*x*(s-x)*(s-2*y)^2 := by
    by_cases hh : s-2*x = 0
    · have hne : s-2*y ≠ 0 := by
        intro hy'
        have he : x+y=s := by omega
        have ht := h.spread
        rw [he] at ht
        nlinarith
      have : 0 < 4*x*(s-x)*(s-2*y)^2 :=
        mul_pos (mul_pos (by positivity) (by omega)) (sq_pos_of_ne_zero hne)
      omega
    · exact add_pos_of_pos_of_nonneg (mul_pos (by positivity) (sq_pos_of_ne_zero hh)) h2
  linarith only [h3]

theorem plus_not_square :
    ¬ IsSquare (4*N^4+s^2*N^2+x*y*((s-x)*(s-y))) := by
  rintro ⟨z, hz⟩
  have hs := h.size.1
  have hp := h.size.2.1
  have hU := h.size.2.2.1
  have hV := h.size.2.2.2.2.1
  have h4 : s^4<N^2 := by nlinarith [h.large]
  apply gap (a:=8*N^2+s^2) (z:=4*z) (by positivity)
  · linarith only [hz,h.product_strict]
  · nlinarith [mul_pos hU hV]

theorem minus_not_square {B : ℤ} (hb : 0 < B) (hn : N=B*(B+1)) :
    ¬ IsSquare (x*y*(2*N-(x-y))) := by
  rintro ⟨z,hz⟩
  have hs := h.size.1
  have hp := h.size.2.1
  have hU := h.size.2.2.1
  have hV := h.size.2.2.2.2.1
  have hsB : s ≤ B := by
    by_contra! hlt
    have hl : B+1 ≤ s := by omega
    nlinarith [h.large]
  have h4 : s^4<N*s^2 := by nlinarith [mul_lt_mul_of_pos_right h.large (sq_pos_of_pos hs)]
  have hq : N*((s*(2*B+1))^2-(2*z)^2) = N*s^2-4*(x*y*((s-x)*(s-y))) := by
    linear_combination 4*N*hz - 4*h.eqn - 4*N*s^2*hn
  apply gap (a:=s*(2*B+1)) (z:=2*z) (by positivity)
  · apply pos_of_mul_pos_right _ hp.le
    linarith only [hq,h4,h.product_strict,mul_pos hU hV]
  · have hh : s^2 ≤ s*(2*B+1) := by nlinarith
    apply lt_of_mul_lt_mul_left _ hp.le
    linarith only [hq,mul_pos hU hV,mul_le_mul_of_nonneg_left hh hp.le]

end Boomerang.Four
namespace Boomerang.Four
variable {N s x y : ℤ} (h : Four N s x y)
include h

/-- The common coordinate of the returning product on (1,1). -/
def multiplier (N s x y : ℤ) : ℚ :=
  ((N^3+s*N^2+x*y*(N+s-x) : ℤ) : ℚ) / (N:ℚ)^3

theorem multiplier_class {B : ℤ} (hb : 0 < B) (hn : N=B*(B+1)) :
    ¬ IsSquare (multiplier N s x y) ∧ ¬ IsSquare (multiplier N s x y * (N:ℚ)) := by
  let P := N^3+s*N^2+x*y*(N+s-x)
  let Q := N^3-s*N^2+x*y*(N-s+y)
  have pq : P*Q=N^6 := by
    dsimp [P,Q]
    linear_combination (N^2+x*y)*h.eqn
  have hp := h.size.2.1
  have nq : (N:ℚ) ≠ 0 := by exact_mod_cast hp.ne'
  have pq' : (P:ℚ)*Q=(N:ℚ)^6 := by exact_mod_cast pq
  have pp : (P:ℚ) ≠ 0 := left_ne_zero_of_mul (pq' ▸ pow_ne_zero 6 nq)
  let L := multiplier N s x y
  have le : L=(P:ℚ)/(N:ℚ)^3 := rfl
  have li : L⁻¹=(Q:ℚ)/(N:ℚ)^3 := by
    rw [le]
    field_simp
    linear_combination -pq'
  have lm : (N:ℚ)^3*(L+L⁻¹-2) = ((x*y*(2*N-(x-y)) : ℤ):ℚ) := by
    rw [li,le]
    dsimp [P,Q]
    push_cast
    field_simp
    ring
  have la : (N:ℚ)^4*(L+L⁻¹+2) =
      ((4*N^4+s^2*N^2+x*y*((s-x)*(s-y)) : ℤ):ℚ) := by
    have aux : N*(x*y*(2*N-(x-y)))=s^2*N^2+x*y*((s-x)*(s-y)) := by
      linear_combination h.eqn
    have aux' : (N:ℚ)*((x*y*(2*N-(x-y)):ℤ):ℚ) =
        ((s^2*N^2+x*y*((s-x)*(s-y)):ℤ):ℚ) := by exact_mod_cast aux
    push_cast at aux' lm ⊢
    linear_combination (N:ℚ)*lm + aux'
  have lne : L ≠ 0 := le.symm ▸ div_ne_zero pp (pow_ne_zero 3 nq)
  change ¬ IsSquare L ∧ ¬ IsSquare (L * (N:ℚ))
  constructor
  · rintro ⟨z,hz⟩
    have nz : z ≠ 0 := by rintro rfl; simp at hz; contradiction
    apply h.plus_not_square
    rw [← Rat.isSquare_intCast_iff,←la,hz]
    refine ⟨(N:ℚ)^2*(z+z⁻¹), ?_⟩
    field_simp
    ring
  · rintro ⟨z,hz⟩
    have nz : z ≠ 0 := by
      rintro rfl
      exact mul_ne_zero lne nq (by simpa using hz)
    apply h.minus_not_square hb hn
    rw [← Rat.isSquare_intCast_iff,←lm]
    refine ⟨(N:ℚ)^2*(L-1)/z, ?_⟩
    field_simp
    linear_combination -(L^2-2*L+1)*hz

#print multiplier
#print multiplier_class
#print axioms multiplier_class
end Boomerang.Four

namespace Boomerang.Projection

variable {p q e m : ℕ}

lemma gcd_drop (hq : 0 < q) (i r : ℕ) :
    den q i < den q r ↔ r.gcd q < i.gcd q := by
  have h1 : den q i * i.gcd q = q := Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)
  have h2 : den q r * r.gcd q = q := Nat.div_mul_cancel (Nat.gcd_dvd_right _ _)
  have hip := den_pos hq i
  have hrp := Nat.gcd_pos_of_pos_right r hq
  constructor
  · intro h
    by_contra! hh
    nlinarith [Nat.mul_le_mul_left (den q i) hh,Nat.mul_lt_mul_of_pos_right h hrp]
  · intro h
    by_contra! hh
    nlinarith [Nat.mul_le_mul_right (r.gcd q) hh,Nat.mul_lt_mul_of_pos_left h hip]

lemma lower_iff (hp : p.Prime) (hq : q=p^e) (r : ℕ) (hr : 1 < den q r) :
    ∃ d : ℕ, 0 < d ∧ ∀ i, den q i < den q r ↔ den d i = 1 := by
  have hq0 := show 0 < q from hq.symm ▸ pow_pos hp.pos e
  obtain ⟨u,hu,he⟩ := (Nat.dvd_prime_pow hp).mp
    (show r.gcd q ∣ p^e by rw [← hq]; exact Nat.gcd_dvd_right _ _)
  have hlt : u < e := by
    by_contra! h
    have : r.gcd q=q := by rw [he,show u=e by omega,← hq]
    rw [den,this,Nat.div_self hq0] at hr
    omega
  let d := p^(u+1)
  have hd : 0<d := pow_pos hp.pos _
  have hdq : d ∣ q := by rw [hq]; exact pow_dvd_pow p hlt
  refine ⟨d,hd,fun i => ?_⟩
  rw [gcd_drop hq0,den_one hd,he]
  have hi : d ∣ i ↔ d ∣ i.gcd q :=
    ⟨fun h => Nat.dvd_gcd h hdq, fun h => h.trans (Nat.gcd_dvd_left _ _)⟩
  rw [hi]
  obtain ⟨v,hv,he'⟩ := (Nat.dvd_prime_pow hp).mp
    (show i.gcd q ∣ p^e by rw [← hq]; exact Nat.gcd_dvd_right _ _)
  rw [he']
  constructor
  · intro h
    exact pow_dvd_pow p (show u+1 ≤ v from lt_of_not_ge
      (fun hn => (not_le.mpr h) (Nat.pow_le_pow_right hp.pos hn)))
  · intro h
    exact lt_of_lt_of_le (pow_lt_pow_right₀ hp.one_lt (Nat.lt_succ_self u))
      (Nat.le_of_dvd (pow_pos hp.pos v) h)

lemma lower_costs {D d : ℕ} (rel : ∀ i, den q i < D ↔ den d i = 1)
    (rs : List ℕ) (A : ℕ) (ha : A ≤ D) :
    (rs.map (cost q A m)).prod =
      ((rs.filter (fun r => den d r == 1)).map (cost q A m)).prod := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    by_cases h : den d r = 1
    · simp [h,ih]
    · have hp : ¬ den q r < A := fun hh => h ((rel r).mp (hh.trans_le ha))
      have hc : cost q A m r = 1 := by simp [cost,hp]
      simp [h,ih,hc]

end Boomerang.Projection

namespace Boomerang.Projection

variable {p q e m : ℕ}

theorem balanced_denominator (hp : p.Prime) (hq : q=p^e) (hm : 0 < m)
    (rs : List ℕ) (bal : (totals rs).1 = (totals rs).2)
    (h : ∀ i ∈ rs, den q i ≤ (rs.map (cost q (den q i) m)).prod) :
    ∀ r ∈ rs, den q r ≤ (2*m)^(2^(rs.length-2)-1) := by
  intro r hr
  have hq0 := show 0 < q from hq.symm ▸ pow_pos hp.pos e
  by_cases hr' : den q r ≤ 1
  · exact hr'.trans (Nat.one_le_pow _ _ (by positivity))
  obtain ⟨d,hd,rel⟩ := lower_iff hp hq r (by omega)
  let ls := rs.filter (fun i => den d i == 1)
  have hlen : ls.length ≤ rs.length-2 := by
    rcases heavy_cases hd rs with ⟨_,_,ha⟩|⟨_,hi⟩|hi
    · exact (lt_irrefl _ ((rel r).mpr (ha r hr))).elim
    · exact (hi (by simp [imbalance,bal])).elim
    · change ls.length+2 ≤ rs.length at hi
      omega
  have low : ∀ i ∈ ls, den q i ≤ (ls.map (cost q (den q i) m)).prod := by
    intro i hi
    obtain ⟨a,b⟩ := List.mem_filter.mp hi
    have hh := h i a
    rw [lower_costs rel rs _ ((rel i).mpr (beq_iff_eq.mp b)).le] at hh
    exact hh
  have h' := h r hr
  rw [lower_costs rel rs _ le_rfl] at h'
  exact h'.trans ((List.prod_le_prod (fun i _ => cost_le hq0 hm _ i)).trans
    ((product_bound hq0 hm ls low).trans
      (Nat.pow_le_pow_right (by positivity)
        (Nat.sub_le_sub_right (Nat.pow_le_pow_right (by decide : 0 < 2) hlen) _))))

end Boomerang.Projection

namespace Boomerang.Four
variable {N s x y g : ℤ}

lemma cubic (h : Four N s x y) : 13*N < s^3 := by
  obtain ⟨hs,hN,hU,hU',hV,hV'⟩ := h.size
  have h1 := Int.le_of_dvd (mul_pos hU (sq_pos_of_pos hV)) h.outer_dvd
  have he : 176*N^2 < s^6 := by
    calc
      _ ≤ 176*(x*y*((s-x)*(s-y))^2) := by omega
      _ = (16*(x*y*((s-x)*(s-y)))) * (11*((s-x)*(s-y))) := by ring
      _ < s^4*s^2 := mul_lt_mul h.product_strict h.outer_bound.le
        (by positivity) (by positivity)
      _ = s^6 := by ring
  by_contra! hle
  nlinarith [mul_nonneg (sub_nonneg.mpr hle) (show 0 ≤ 13*N+s^3 by positivity)]

lemma descale (hg : 0 < g) (h : Four (g*N) (g*s) (g*x) (g*y)) : Four N s x y := by
  have hs := h.size.1
  have hs' : 0 < s := pos_of_mul_pos_right hs hg.le
  have hl := h.large
  have he := h.eqn
  refine ⟨pos_of_mul_pos_right h.xp hg.le, pos_of_mul_pos_right h.yp hg.le,
    lt_of_mul_lt_mul_left h.xs hg.le,lt_of_mul_lt_mul_left h.ys hg.le,?_,?_⟩
  · have hle : g*s^2 < N := by
      apply lt_of_mul_lt_mul_left _ hg.le
      nlinarith
    nlinarith [mul_le_mul_of_nonneg_right (show 1 ≤ g by omega) (sq_nonneg s)]
  · apply mul_left_cancel₀ (pow_ne_zero 4 hg.ne')
    linear_combination he

lemma common_limit (h : Four N s x y) (hg : 0 < g)
    (hn : g ∣ N) (hs : g ∣ s) (hx : g ∣ x) (hy : g ∣ y) :
    13*N*g^2 < s^3 := by
  obtain ⟨N',rfl⟩ := hn
  obtain ⟨s',rfl⟩ := hs
  obtain ⟨x',rfl⟩ := hx
  obtain ⟨y',rfl⟩ := hy
  have ht := (descale hg h).cubic
  linarith only [mul_lt_mul_of_pos_left ht (pow_pos hg 3)]

end Boomerang.Four

namespace Boomerang.Projection
variable {p q e m b : ℕ}

/-- On balanced lists the largest denominator is repeated, saving two
    terms in the exponent governing an occupied denominator. -/
theorem pronic_denominator (hp : p.Prime) (hq : q=p^e) (hm : 0 < m)
    (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (small : (totals rs).1 < b)
    (ret : Boomerang.value (b*(b+1)) rs = 1) :
    ∀ r ∈ rs, den q r ≤ (2*m)^(2^(rs.length-2)-1) := by
  have hb : 0 < b := by omega
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  apply balanced_denominator hp hq hm rs bal
  intro i hi
  have ht : ∃ T : ℕ, 0 < T ∧ b*(b+1)=q*T ∧
      ((T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q]) := by
    rcases form with hf|hf
    · refine ⟨m*(b+1),by positivity,by rw [← mul_assoc,mul_comm q,← hf],Or.inl ?_⟩
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    · refine ⟨m*b,by positivity,by rw [hf]; ring,Or.inr ?_⟩
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
  obtain ⟨T,hT,hd,ht'⟩ := ht
  rw [hd] at ret
  exact threshold hp hq hm hT ht' rs pos hs ret (den_dvd q i) ⟨i,hi,le_rfl⟩

/-- For four runs, cofactor m forces a bound on the whole power q,
    independently of the prime base. -/
theorem four_power_bound (hp : p.Prime) (hq : q=p^e) (hm : 0 < m)
    (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (small : (totals rs).1 < b)
    (ret : Boomerang.value (b*(b+1)) rs = 1) :
    13*q < 64*m^7 := by
  have hb : 0 < b := by omega
  have hq0 := show 0 < q from hq.symm ▸ pow_pos hp.pos e
  have hsq : (totals rs).1^2 < b*(b+1) := by nlinarith
  obtain ⟨r,hr,hmax⟩ := Finset.exists_max_image rs.toFinset (den q) (by simpa using ne)
  let g := r.gcd q
  let D := den q r
  have hg : 0 < g := Nat.gcd_pos_of_pos_right r hq0
  have hgd : g*D=q := Nat.mul_div_cancel' (Nat.gcd_dvd_right r q)
  have hgq : g ∣ q := Nat.gcd_dvd_right _ _
  have hgn : g ∣ b*(b+1) := by
    apply hgq.trans
    rcases form with h|h
    · exact dvd_mul_of_dvd_left (by rw [h]; exact dvd_mul_left _ _) _
    · exact dvd_mul_of_dvd_right (by rw [h]; exact dvd_mul_left _ _) _
  have hd (i : ℕ) (hi : i ∈ rs) : g ∣ i := by
    have hc : g ≤ i.gcd q := le_of_not_gt (fun h =>
      (not_lt.mpr (hmax i (List.mem_toFinset.mpr hi))) ((gcd_drop hq0 r i).mpr h))
    exact (chain_dvd hp (hq ▸ hgq) (show i.gcd q ∣ p^e by
      rw [← hq]; exact Nat.gcd_dvd_right _ _) hc).trans (Nat.gcd_dvd_left _ _)
  have hbound := pronic_denominator hp hq hm form rs pos bal small ret r (List.mem_toFinset.mp hr)
  obtain ⟨a,x,y,c,rfl,hf,_⟩ := Boomerang.small_return (n:=b*(b+1)) rs ne len pos
    ⟨bal,hsq⟩ ret
  norm_num at hbound
  have h1 : D ≤ (2*m)^3 := hbound
  have h2 : x+c < b := by simp [totals] at small bal; omega
  have h3 : 13*(b*(b+1))*g^2 < (x+c)^3 := by
    have hx := hd x (by simp)
    have hy := hd y (by simp)
    have hc := hd c (by simp)
    have hs := dvd_add hx hc
    exact_mod_cast hf.common_limit (g:=(g:ℤ)) (by exact_mod_cast hg)
      (by exact_mod_cast hgn) (by exact_mod_cast hs) (by exact_mod_cast hx) (by exact_mod_cast hy)
  have h4 : 13*g^2 < b := by
    apply lt_of_mul_lt_mul_left _ (show 0 ≤ b*(b+1) by positivity)
    have hs : (x+c)^3 < b^3 := Nat.pow_lt_pow_left h2 (by decide)
    nlinarith [sq_nonneg b]
  have h5 : 13*g < m*D := by
    apply lt_of_mul_lt_mul_left _ hg.le
    rw [show g*(m*D) = m*q by rw [← hgd]; ring]
    have hbq : b ≤ m*q := by omega
    nlinarith
  calc
    13*q = (13*g)*D := by rw [← hgd]; ring
    _ < (m*D)*D := Nat.mul_lt_mul_of_pos_right h5 (den_pos hq0 r)
    _ ≤ (m*(2*m)^3)*(2*m)^3 := Nat.mul_le_mul (Nat.mul_le_mul_left _ h1) h1
    _ = _ := by ring

#print pronic_denominator
#print axioms pronic_denominator
#print four_power_bound
#print axioms four_power_bound
end Boomerang.Projection

/- Prefix estimates and minimal returns. -/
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

private lemma left_square {x y L : ℚ} (hx : 1 ≤ x) (hy : 1 ≤ y) (h : x^2 ≤ L) :
    4*L*(y-1)*(x^2-y) ≤ (L-1)^2*(x*y) := by
  have hx' : 0 < x := by linarith
  have hy' : 0 < y := by linarith
  have hx2 : 1 ≤ x^2 := one_le_pow₀ hx
  have hL := hx2.trans h
  have hL' : 0 < L := by linarith
  have hxL := one_le_mul_of_one_le_of_one_le hL hx2
  apply le_of_mul_le_mul_left _ hx'
  have ha : 0 ≤ y*(L-x^2)*(L*x^2-1) :=
    mul_nonneg (mul_nonneg hy'.le (sub_nonneg.mpr h)) (sub_nonneg.mpr hxL)
  have hb : 0 ≤ L*(y*(x-1)^4+4*x*(y-x)^2) := by positivity
  linarith only [ha,hb]

private lemma right_square {x y L : ℚ} (hx : 1 ≤ x) (hy : 1 ≤ y) (hl : x ≤ L)
    (h : L ≤ x^2) :
    4*(L-y)*(L*y-x^2) ≤ (L-1)^2*(x*y) := by
  have hx' : 0 < x := by linarith
  have hy' : 0 < y := by linarith
  have hL' := hx'.trans_le hl
  have hL : x^2 ≤ L^3 := (pow_le_pow_left₀ hx'.le hl 2).trans
    (pow_le_pow_right₀ (hx.trans hl) (by decide))
  apply le_of_mul_le_mul_left _ (mul_pos hL' hx')
  have ha : 0 ≤ y*(x^2-L)*(L^3-x^2) :=
    mul_nonneg (mul_nonneg hy'.le (sub_nonneg.mpr h)) (sub_nonneg.mpr hL)
  have hb : 0 ≤ y*(L-x)^4+4*x*L^2*(y-x)^2 := by positivity
  linarith only [ha,hb]

lemma sharp_sides (hn : 0 < n) (pre : Path n origin v)
    {b : ℚ} (post : Path n v ⟨L,L,b,b⟩) :
    4*L*|error n v| ≤ n*(L-1)^2 := by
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
  rcases le_total 0 (error n v) with h|h
  · rw [abs_of_nonneg h]
    apply le_of_mul_le_mul_right _ (mul_pos hy' hy')
    rcases le_total (v.y^2) L with ht|ht
    · have ha := left_square hy hy ht
      linarith only [mul_le_mul_of_nonneg_left ha hN.le,
        mul_le_mul_of_nonneg_left u1 (show 0 ≤ 4*L*v.y by positivity)]
    · have ha := right_square hy hy hr ht
      linarith only [mul_le_mul_of_nonneg_left ha hN.le,
        mul_le_mul_of_nonneg_left u2 (show 0 ≤ 4*v.y by positivity)]
  · rw [abs_of_nonpos h]
    apply le_of_mul_le_mul_right _ (mul_pos hx' hy')
    rcases le_total (v.x^2) L with ht|ht
    · have ha := left_square hx hy ht
      linarith only [mul_le_mul_of_nonneg_left ha hN.le,
        mul_le_mul_of_nonneg_left l1 hL.le]
    · have ha := right_square hx hy hl ht
      linarith only [mul_le_mul_of_nonneg_left ha hN.le,l2]

end Boomerang.Rounding


namespace Boomerang.Rounding
open Projection
variable {n s : ℕ} {v : Point} {L : ℚ}

/-- For a horizontal move the difference of the two sides increases by
    r*(y−c)². The vertical move gives the same square with x. -/
lemma tangent (hn : 0 < n) (c : ℚ) (pre : Path n origin v) :
    2*c*n*(v.x+v.y-2) ≤ n*(v.x*v.y-1)+c^2*(v.a+v.b) := by
  induction pre with
  | refl => simp [origin]; ring_nf; exact le_rfl
  | @horizontal z _ r ih =>
    have he : (n:ℚ)*(r/(n:ℚ)) = r := by field_simp
    dsimp only [X]
    have hp : 0 ≤ (r:ℚ)*(z.y-c)^2 := by positivity
    linear_combination ih + hp + (2*c*z.y-z.y^2) * he
  | @vertical z _ r ih =>
    have he : (n:ℚ)*(r/(n:ℚ)) = r := by field_simp
    dsimp only [Y]
    have hp : 0 ≤ (r:ℚ)*(z.x-c)^2 := by positivity
    linear_combination ih + hp + (2*c*z.x-z.x^2) * he

lemma multiplier_upper (hn : 0 < n) (pre : Path n origin ⟨L,L,s,s⟩) :
    2*n*(L-1) ≤ (s:ℚ)*(L+1) := by
  have hx := (sandwich hn pre (by norm_num [origin]) (by norm_num [origin])).1
  change 1 ≤ L at hx
  have ht := tangent hn ((L+1)/2) pre
  dsimp only at ht
  apply le_of_mul_le_mul_left _ (by linarith : 0 < L+1)
  linarith only [ht]

lemma sharp_error (hn : 0 < n) (pre : Path n origin v)
    (post : Path n v ⟨L,L,s,s⟩) (hl : 1 ≤ L)
    (hu : 2*n*(L-1) ≤ (s:ℚ)*(L+1)) :
    (4*(n:ℚ)^2-s^2)*|error n v| ≤ n*s^2 := by
  have hN : 0 < (n:ℚ) := by positivity
  have hL : 0 < L := by linarith
  have hpow := pow_le_pow_left₀ (show 0 ≤ 2*(n:ℚ)*(L-1) by
    exact mul_nonneg (by positivity) (sub_nonneg.mpr hl)) hu 2
  have ht := sharp_sides hn pre post
  have hr : 0 ≤ (n:ℚ)*(L-1)^2-4*L*|error n v| := sub_nonneg.mpr ht
  by_cases hc : 0 ≤ 4*(n:ℚ)^2-s^2
  · apply le_of_mul_le_mul_left _ (show 0 < 4*L by positivity)
    linarith only [mul_nonneg hc hr,mul_le_mul_of_nonneg_left hpow hN.le]
  · exact (mul_nonpos_of_nonpos_of_nonneg (le_of_not_ge hc) (abs_nonneg _)).trans (by positivity)

end Boomerang.Rounding

namespace Boomerang.Rounding
open Projection
variable {n b s : ℕ}

theorem prefix_bound (hn : 0 < n) (ls rs : List ℕ)
    (h1 : (totals (ls++rs)).1 = s) (h2 : (totals (ls++rs)).2 = s)
    (ret : value n (ls++rs) = 1) :
    (4*(n:ℚ)^2-s^2)*|(n:ℚ)*(value n rs-1) - (imbalance rs:ℚ)| ≤ n*s^2 ∧
    (4*(n:ℚ)^2-s^2)*|(n:ℚ)*((value n rs)⁻¹-1) + (imbalance rs:ℚ)| ≤ n*s^2 := by
  obtain ⟨he,hx,hy,_⟩ := shear_spec n hn (ls++rs)
  let L := (shear n (ls++rs)).1
  have hl : (shear n (ls++rs)).2 = L :=
    ((div_eq_one_iff_eq (by linarith : (shear n (ls++rs)).2 ≠ 0)).mp (he.symm.trans ret)).symm
  have hf : record n (ls++rs) = ⟨L,L,s,s⟩ := by
    unfold record
    rw [hl,h1,h2]
  have hu := multiplier_upper hn (hf ▸ before n (ls++rs) : Path n origin ⟨L,L,s,s⟩)
  have ha : Path n (record n rs) ⟨L,L,s,s⟩ := by
    have ht := after n ls rs
    rw [hf] at ht
    exact ht.elim id id
  have hleft := sharp_error hn (before n rs) ha hx hu
  have hright := sharp_error (s:=s) hn (before n rs).swap ha.swap hx hu
  rw [(shear_spec n hn rs).1, inv_div]
  unfold error record at hleft hright
  unfold flip at hright
  simp only [imbalance,Int.cast_sub,Int.cast_natCast] at *
  constructor
  · convert hleft using 3
    ring
  · convert hright using 3
    ring

lemma quarter_arith {z : ℚ} (hs : s^2 < n)
    (h : (4*(n:ℚ)^2-s^2)*|z| ≤ n*s^2) : 4*|z| < 1 := by
  have hsn : (s:ℚ)^2+1 ≤ n := by exact_mod_cast hs
  have hd : 4*(n:ℚ)*s^2 < 4*(n:ℚ)^2-s^2 := by
    nlinarith [mul_le_mul_of_nonneg_left hsn (Nat.cast_nonneg (α:=ℚ) n)]
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ 4*(n:ℚ)^2-s^2 by nlinarith)
  linarith only [h,hd]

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
  have hs : (totals (ls++rs)).1^2 < n := by nlinarith
  obtain ⟨h1,h2⟩ := prefix_bound hp ls rs rfl bal.symm ret
  exact ⟨quarter_arith hs h1,quarter_arith hs h2⟩

#print multiplier_upper
#print axioms multiplier_upper
#print prefix_bound
#print axioms prefix_bound
#print prefix_quarter
#print axioms prefix_quarter
end Boomerang.Rounding


namespace Boomerang.Rounding
open Projection

/-- Minimal among returns that use no more additions. The budget on
    the number of reciprocals can therefore be carried along separately. -/
structure Minimal (b : ℕ) (rs : List ℕ) : Prop where
  ne : rs ≠ []
  pos : ∀ r ∈ rs, 0 < r
  small : rs.sum < 2*b
  ret : value (b*(b+1)) rs = 1
  least : ∀ ys : List ℕ, ys ≠ [] → (∀ r ∈ ys, 0 < r) → ys.sum ≤ rs.sum →
    value (b*(b+1)) ys = 1 → rs.length ≤ ys.length

variable {b n : ℕ} {ls rs : List ℕ}

lemma minimize (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : rs.sum < 2*b) (ret : value (b*(b+1)) rs = 1) :
    ∃ ys, Minimal b ys ∧ ys.sum ≤ rs.sum ∧ ys.length ≤ rs.length := by
  classical
  let P (k : ℕ) := ∃ xs : List ℕ, xs.length = k ∧ xs ≠ [] ∧
    (∀ r ∈ xs, 0 < r) ∧ xs.sum ≤ rs.sum ∧ value (b*(b+1)) xs = 1
  have h : ∃ k, P k := ⟨_,rs,rfl,ne,pos,le_rfl,ret⟩
  obtain ⟨ys,hl,hn,hp,hs,hr⟩ := Nat.find_spec h
  refine ⟨ys,⟨hn,hp,hs.trans_lt small,hr,?_⟩,hs,?_⟩
  · intro zs hz hzp hzs hzr
    rw [hl]
    exact Nat.find_min' h ⟨zs,rfl,hz,hzp,hzs.trans hs,hzr⟩
  · rw [hl]
    exact Nat.find_min' h ⟨rs,rfl,ne,pos,le_rfl,ret⟩

lemma Minimal.balance (h : Minimal b rs) :
    (totals rs).1 = (totals rs).2 ∧ (totals rs).1 < b := by
  have hs := h.small
  have he := balanced_runs (show 0 < b by omega) rs hs.le h.ret
  exact ⟨he,by have := total_sum rs; omega⟩

lemma append_same (n : ℕ) (ls : List ℕ) {xs ys : List ℕ}
    (hv : value n xs = value n ys) : value n (ls++xs) = value n (ls++ys) := by
  induction ls with
  | nil => exact hv
  | cons r ls ih => simp only [List.cons_append,value_cons,ih]

/-- The cut is after rs in chronological order. -/
theorem splice (h : Minimal b (ls++rs)) (next : ls ≠ []) (prev : 2 ≤ rs.length) :
    ((b*(b+1):ℕ):ℚ)*(value (b*(b+1)) rs - 1) ≠ (imbalance rs:ℚ) := by
  intro he
  obtain ⟨bal,_⟩ := h.balance
  have hb : 0 < b := by have := h.small; omega
  let n := b*(b+1)
  have hn : 0 < n := by unfold n; positivity
  change (n:ℚ)*(value n rs - 1) = _ at he
  have hp : ∀ r ∈ rs, 0 < r := fun r hr => h.pos r (List.mem_append_right _ hr)
  have hs := total_sum rs
  by_cases hpos : 0 < imbalance rs
  · let t := (imbalance rs).toNat
    have ht : (t:ℤ) = imbalance rs := Int.toNat_of_nonneg hpos.le
    have ht' : (t:ℚ) = (imbalance rs:ℚ) := by exact_mod_cast ht
    have hu : 0 < t := by omega
    have hs' : t ≤ rs.sum := by unfold imbalance at ht; omega
    have hv : value n [t] = value n rs := by
      rw [value_cons,value_nil,inv_one,ht',← he]
      field_simp
      ring
    have hl := h.least (ls++[t]) (by simp) (by
      intro r hr
      rcases List.mem_append.mp hr with hr|hr
      · exact h.pos _ (List.mem_append_left _ hr)
      · simpa [List.mem_singleton.mp hr] using hu)
      (by simp; omega) ((append_same n ls hv).trans h.ret)
    simp only [List.length_append,List.length_singleton] at hl
    omega
  · let t := (-imbalance rs).toNat
    have ht : (t:ℤ) = -imbalance rs := Int.toNat_of_nonneg (by omega)
    have ht' : (t:ℚ) = -(imbalance rs:ℚ) := by exact_mod_cast ht
    have hs' : t ≤ ls.sum := by
      have := total_sum ls
      unfold imbalance at ht
      rw [Five.totals_append] at bal
      split at bal <;> dsimp only at bal <;> omega
    have hv : value n rs + t/(n:ℚ) = 1 := by
      rw [ht',← he]
      field_simp
      ring
    cases rs with
    | nil => simp at prev
    | cons r rs =>
      have hu : 0 < r := hp r (by simp)
      have hv' : value n ((r+t)::rs) = 1 := by
        rw [value_cons,Nat.cast_add,add_div,← add_assoc]
        exact hv
      have hl := h.least ((r+t)::rs) (by simp) (by
        intro i hi
        rcases List.mem_cons.mp hi with rfl|hi
        · omega
        · exact hp i (List.mem_cons_of_mem _ hi))
        (by simp only [List.sum_append,List.sum_cons]; omega) hv'
      have hls := List.length_pos_iff.mpr next
      simp only [List.length_append,List.length_cons] at hl
      omega

#print splice
#print axioms splice

lemma rational_gap {z : ℚ} {m : ℤ} (hne : z ≠ (m:ℚ)) :
    1 ≤ |z - (m:ℚ)| * z.den := by
  have hd : 0 < (z.den:ℚ) := by exact_mod_cast z.den_pos
  have hh : (z.num:ℚ) - (m:ℚ)*z.den = (z-(m:ℚ))*z.den := by
    rw [sub_mul,Rat.mul_den_eq_num]
  have hn : z.num - m * (z.den:ℤ) ≠ 0 := by
    intro h
    have h0 : (z.num:ℚ) - (m:ℚ)*z.den = 0 := by exact_mod_cast h
    rw [hh] at h0
    exact (mul_ne_zero (sub_ne_zero.mpr hne) hd.ne') h0
  have he : (1:ℤ) ≤ |z.num - m * (z.den:ℤ)| := by
    simpa using Int.add_one_le_iff.mpr (abs_pos.mpr hn)
  rw [← abs_of_pos hd,← abs_mul,← hh]
  exact_mod_cast he

lemma denominator_gt_four {z : ℚ} {m : ℤ} (hne : z ≠ (m:ℚ))
    (h : 4*|z - (m:ℚ)| < 1) : 4 < z.den := by
  have hd : 0 < (z.den:ℚ) := by exact_mod_cast z.den_pos
  have h4 : 4 < (z.den:ℚ) := by
    linarith only [rational_gap hne,mul_lt_mul_of_pos_right h hd]
  exact_mod_cast h4

def displacement (n : ℕ) (rs : List ℕ) : ℚ := n*(value n rs-1)

/-- A genuine interior displacement must have denominator at least five.
    This applies after runs 2 through k−1. -/
theorem interior_den (h : Minimal b (ls++rs)) (next : ls ≠ []) (prev : 2 ≤ rs.length) :
    4 < (displacement (b*(b+1)) rs).den := by
  obtain ⟨bal,small⟩ := h.balance
  have hb : 0 < b := by omega
  exact denominator_gt_four (splice h next prev)
    (prefix_quarter hb rfl ls rs bal small h.ret).1

/-- For the inverse ratio the same argument applies after runs 1 through k−2. -/
theorem inverse_den (r : ℕ) (h : Minimal b (ls++r::rs)) (next : ls ≠ []) (prev : rs ≠ []) :
    4 < (((b*(b+1):ℕ):ℚ)*((value (b*(b+1)) rs)⁻¹-1)).den := by
  have hb : 0 < b := by have := h.small; omega
  let n := b*(b+1)
  have hn : 0 < (n:ℚ) := by unfold n; positivity
  have he : (n:ℚ)*(value n (r::rs)-1) - (imbalance (r::rs):ℚ) =
      (n:ℚ)*((value n rs)⁻¹-1) - ((-imbalance rs:ℤ):ℚ) := by
    rw [value_cons,imbalance_cons]
    push_cast
    field_simp
    ring
  obtain ⟨bal,small⟩ := h.balance
  apply denominator_gt_four (m := -imbalance rs)
  · apply sub_ne_zero.mp
    rw [← he]
    exact sub_ne_zero.mpr (splice h next (by simp; exact List.length_pos_iff.mpr prev))
  · rw [← he]
    exact (prefix_quarter hb rfl ls (r::rs) bal small h.ret).1

#print Minimal
#print minimize
#print axioms minimize
#print interior_den
#print axioms interior_den
#print inverse_den
#print axioms inverse_den
end Boomerang.Rounding
namespace Boomerang.Rounding
open Projection

lemma den_arith {s n : ℕ} {z : ℚ} {i : ℤ} (hne : z ≠ (i:ℚ))
    (hs : s^2 < n) (h : (4*(n:ℚ)^2-s^2)*|z-(i:ℚ)| ≤ n*s^2) :
    4*n ≤ s^2*z.den := by
  have hsn : (s:ℚ)^2+1 ≤ n := by exact_mod_cast hs
  have hd : 0 ≤ 4*(n:ℚ)^2-s^2 := by
    nlinarith [mul_le_mul_of_nonneg_left hsn (Nat.cast_nonneg (α:=ℚ) n)]
  have h1 : 4*(n:ℚ)^2-s^2 ≤ n*s^2*z.den := by
    linarith only [mul_le_mul_of_nonneg_left (rational_gap hne) hd,
      mul_le_mul_of_nonneg_right h (Nat.cast_nonneg (α:=ℚ) z.den)]
  by_contra! hc
  have h2 : (s:ℚ)^2*z.den+1 ≤ 4*n := by exact_mod_cast hc
  linarith only [h1,hsn,mul_le_mul_of_nonneg_left h2 (Nat.cast_nonneg (α:=ℚ) n)]

/-- Quantitative strengthening of interior_den, for any nonempty
    return shorter in additions than 2b with minimal run count. -/
theorem interior_size {b : ℕ} {ls rs : List ℕ} (h : Minimal b (ls++rs))
    (next : ls ≠ []) (prev : 2 ≤ rs.length) :
    4*(b*(b+1)) ≤ (totals (ls++rs)).1^2*(displacement (b*(b+1)) rs).den := by
  obtain ⟨bal,small⟩ := h.balance
  have hb : 0 < b := by omega
  have hn : 0 < b*(b+1) := by positivity
  have hs : (totals (ls++rs)).1^2 < b*(b+1) := by nlinarith
  exact den_arith (splice h next prev) hs (prefix_bound hn ls rs rfl bal.symm h.ret).1

#print interior_size
#print axioms interior_size
end Boomerang.Rounding

/- Bounds on the trace of a balanced return. -/
namespace Boomerang.TraceBounds
open Projection Rounding
variable {n : ℕ}

structure Data (n : ℕ) (rs : List ℕ) (a b c d : ℚ) : Prop where
  row₁ : (shear n rs).1 = a+b
  row₂ : (shear n rs).2 = c+d
  det : a*d-b*c=1
  la : 1 ≤ a
  ld : 1 ≤ d
  bp : 0 ≤ b
  cp : 0 ≤ c
  lb : ((totals rs).1:ℚ) ≤ n*b
  lc : ((totals rs).2:ℚ) ≤ n*c
  ltr : ((totals rs).1:ℚ)*(totals rs).2 ≤ (n:ℚ)^2*(a+d-2)
  bpos : 1 ≤ rs.length → 0 < b
  astr : 2 ≤ rs.length → 1 < a
  bstr : 3 ≤ rs.length → ((totals rs).1:ℚ) < n*b
  str : 4 ≤ rs.length → ((totals rs).1:ℚ)*(totals rs).2 < (n:ℚ)^2*(a+d-2)

lemma rep (hn : 0 < n) (rs : List ℕ) (hp : ∀ r ∈ rs, 0 < r) :
    ∃ a b c d : ℚ, Data n rs a b c d := by
  induction rs with
  | nil =>
    refine ⟨1,0,0,1,?_⟩
    constructor <;> norm_num [totals,shear]
  | cons r rs ih =>
    obtain ⟨a,b,c,d,h⟩ := ih fun i hi => hp i (by simp [hi])
    have ha := h.la
    have hr : 0 < (r:ℚ) := by exact_mod_cast hp r (by simp)
    have hN : 0 < (n:ℚ) := by positivity
    have ht : 0 < r/(n:ℚ) := by positivity
    have he : (n:ℚ)*(r/(n:ℚ)) = r := by field_simp
    have hi : (n:ℚ)^2*(d + r/(n:ℚ)*b+a-2) =
        (n:ℚ)^2*(a+d-2)+r*(n*b) := by
      linear_combination n*b*he
    have hb : (n:ℚ)*(c+r/(n:ℚ)*a)=n*c+r*a := by
      linear_combination a*he
    have ts : totals (r::rs) = ((totals rs).2+r,(totals rs).1) := rfl
    refine ⟨d+r/(n:ℚ)*b,c+r/(n:ℚ)*a,b,a,?_⟩
    constructor
    · change (shear n rs).2+r/(n:ℚ)*(shear n rs).1 = _
      rw [h.row₁,h.row₂]; ring
    · exact h.row₁.trans (add_comm a b)
    · linear_combination h.det
    · exact h.ld.trans (le_add_of_nonneg_right (mul_nonneg ht.le h.bp))
    · exact h.la
    · exact add_nonneg h.cp (mul_nonneg ht.le (by linarith))
    · exact h.bp
    · rw [ts,hb]; simp only [Nat.cast_add]
      linarith only [h.lc,mul_le_mul_of_nonneg_left ha hr.le]
    · exact h.lb
    · rw [ts,hi]; simp only [Nat.cast_add]
      linarith only [h.ltr,mul_le_mul_of_nonneg_left h.lb hr.le]
    · intro _
      exact add_pos_of_nonneg_of_pos h.cp (mul_pos ht (by linarith))
    · intro hs
      exact lt_add_of_le_of_pos h.ld (mul_pos ht (h.bpos (by simp at hs; omega)))
    · intro hs
      rw [ts,hb]; simp only [Nat.cast_add]
      have hit := h.astr (by simp at hs; omega)
      linarith only [h.lc,mul_lt_mul_of_pos_left hit hr]
    · intro hs
      rw [ts,hi]; simp only [Nat.cast_add]
      have hit := h.bstr (by simp at hs; omega)
      linarith only [h.ltr,mul_lt_mul_of_pos_left hit hr]

def defect (n s : ℕ) (L : ℚ) : ℚ := (n:ℚ)^2*(L-1)^2/L-(s:ℚ)^2

lemma positive (hn : 0 < n) (rs : List ℕ) (hp : ∀ r ∈ rs, 0 < r)
    (hl : 4 ≤ rs.length) {s : ℕ} (ht : totals rs=(s,s)) {L : ℚ}
    (hz : shear n rs=(L,L)) : 0 < defect n s L := by
  obtain ⟨a,b,c,d,h⟩ := rep hn rs hp
  have h1 := h.row₁
  have h2 := h.row₂
  rw [hz] at h1 h2
  dsimp only at h1 h2
  have hL : 0 < L := by linarith [h.la,h.bp]
  have H : L*(a+d-2)=(L-1)^2 := by
    linear_combination h.det + (a-L)*h2 - c*h1
  have hs := h.str hl
  rw [ht] at hs
  dsimp only at hs
  unfold defect
  rw [← H]
  field_simp
  linarith only [hs]

end Boomerang.TraceBounds

namespace Boomerang.TraceBounds
open Projection

noncomputable def radial (x y : ℝ) : ℝ := Real.sqrt ((x^2+y^2)/2)
noncomputable def step (u v : ℝ) : ℝ := (v-u)/(v+u)
noncomputable def phi (x : ℝ) : ℝ := 3*x+x^3

lemma join {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) (hb' : b ≤ 1) :
    phi ((a+b)/(1+a*b)) ≤ phi a + phi b := by
  have h1 : 0 < 1+a*b := by positivity
  have h2 : 0 ≤ 3-b^2 := by nlinarith
  have h3 : 0 ≤ a^4*b^2+a^3*b*(3-b^2)+a^2*b^4+3*a^2+3*a*b^3+3*a*b+3*b^2 :=
    by positivity
  unfold phi
  field_simp
  linear_combination a*b*(a+b)*h3

lemma steps {u v w : ℝ} (hu : 0 < u) (hv : u ≤ v) (hw : v ≤ w) :
    phi (step u w) ≤ phi (step u v) + phi (step v w) := by
  have v0 := hu.trans_le hv
  have w0 := v0.trans_le hw
  have a : 0 ≤ step u v := div_nonneg (by linarith) (by linarith)
  have b : 0 ≤ step v w := div_nonneg (by linarith) (by linarith)
  have bb : step v w ≤ 1 := (div_le_one (by linarith : 0 < w+v)).mpr (by linarith)
  have e : step u w = (step u v+step v w)/(1+step u v*step v w) := by
    apply (eq_div_iff (show 1+step u v*step v w ≠ 0 by positivity)).mpr
    unfold step
    field_simp
    ring
  rw [e]
  exact join a b bb

lemma pay {u v r : ℝ} (hu : 0 < u) (hv : u ≤ v) (hr : 0 ≤ r)
    (h : v^2-u^2 ≤ r*u*v) : 4*phi (step u v) ≤ 3*r := by
  have v0 := hu.trans_le hv
  have hn : 0 ≤ v-u := by linarith
  have a : 0 ≤ 3*(v+u)^2+(v-u)^2 := by positivity
  have b : 0 ≤ 3*(v+u)^2-4*u*v := by nlinarith
  have aux : 0 ≤ r*(v-u)^2*(3*(v+u)^2-4*u*v) := by positivity
  unfold phi step
  field_simp
  apply le_of_mul_le_mul_left _ (show 0 < v+u by positivity)
  linear_combination 4*(3*(v+u)^2+(v-u)^2)*h + aux

lemma radial_pos {x y : ℝ} (hx : 0 < x) : 0 < radial x y := by
  unfold radial
  positivity

lemma radial_step {x y r : ℝ} (hx : 0 < x) (hy : 0 < y) (hr : 0 ≤ r) :
    radial x y ≤ radial (x+r*y) y ∧
    4*phi (step (radial x y) (radial (x+r*y) y)) ≤ 3*r := by
  set u := radial x y
  set v := radial (x+r*y) y
  have hu : 0 < u := radial_pos hx
  have hv : 0 < v := radial_pos (by positivity)
  have u2 : u^2=(x^2+y^2)/2 := Real.sq_sqrt (by positivity)
  have v2 : v^2=((x+r*y)^2+y^2)/2 := Real.sq_sqrt (by positivity)
  have h : u ≤ v := by
    have h' : u^2 ≤ v^2 := by
      rw [u2,v2]
      nlinarith [show x ≤ x+r*y by exact le_add_of_nonneg_right (by positivity)]
    nlinarith
  refine ⟨h,pay hu h hr ?_⟩
  have sq : (v^2-u^2)^2 ≤ (r*u*v)^2 := by
    rw [mul_pow,mul_pow,u2,v2]
    linear_combination (1/4:ℝ) * sq_nonneg (r*(x*(x+r*y)-y^2))
  nlinarith only [sq,show 0 ≤ r*u*v by positivity,sq_nonneg (v^2-u^2-r*u*v)]

lemma progress {n : ℕ} (hn : 0 < n) (rs : List ℕ) :
    let x := ((shear n rs).1:ℝ)
    let y := ((shear n rs).2:ℝ)
    0<x ∧ 0<y ∧ 1 ≤ radial x y ∧
    4*n*phi (step 1 (radial x y)) ≤ 3*((totals rs).1+(totals rs).2:ℝ) := by
  induction rs with
  | nil =>
    norm_num [shear,totals,radial,phi,step]
  | cons r rs ih =>
    obtain ⟨hx,hy,hr,hg⟩ := ih
    have he := radial_step hy hx (show 0 ≤ (r:ℝ)/n by positivity)
    have hs : radial ((shear n rs).2:ℝ) (shear n rs).1 =
        radial ((shear n rs).1:ℝ) (shear n rs).2 := by
      unfold radial
      rw [add_comm]
    rw [hs] at he
    have hj := steps (by norm_num) hr he.1
    have hc : (n:ℝ)*(r/(n:ℝ))=r := by field_simp
    have heq : shear n (r::rs) =
        ((shear n rs).2+r/(n:ℚ)*(shear n rs).1,(shear n rs).1) := rfl
    have ts : totals (r::rs) = ((totals rs).2+r,(totals rs).1) := rfl
    simp only [heq,ts,Rat.cast_add,Rat.cast_mul,Rat.cast_div,Rat.cast_natCast,Nat.cast_add]
    refine ⟨by positivity,hx,hr.trans he.1,?_⟩
    have hN : 0 < (n:ℝ) := by positivity
    linarith only [hg,mul_le_mul_of_nonneg_left he.2 hN.le,
      mul_le_mul_of_nonneg_left hj hN.le,hc]

lemma growth {n s : ℕ} (hn : 0 < n) (rs : List ℕ)
    (ht : totals rs = (s,s)) {L : ℚ} (hz : shear n rs = (L,L)) :
    2*n*(3*((L-1)/(L+1))+((L-1)/(L+1))^3) ≤ 3*(s:ℚ) := by
  have a := progress hn rs
  rw [ht,hz] at a
  obtain ⟨hp,_,_,h⟩ := a
  have H : radial L L = L := by
    unfold radial
    rw [show (((L:ℝ)^2+L^2)/2) = (L:ℝ)^2 by ring,Real.sqrt_sq hp.le]
  rw [H] at h
  unfold phi step at h
  have hh : 2*n*(3*(((L:ℝ)-1)/(L+1))+(((L:ℝ)-1)/(L+1))^3) ≤ 3*(s:ℝ) := by
    linarith only [h]
  exact_mod_cast hh

end Boomerang.TraceBounds

namespace Boomerang.TraceBounds
open Projection

lemma small_aux {s n q F : ℚ} (hs : 0 < s) (hn : s*(s+1) ≤ n)
    (hq : 0 ≤ q) (hq' : q < 1)
    (upper : 2*n*(3*q+q^3) ≤ 3*s)
    (id : (1-q^2)*(F+s^2) = (2*n*q)^2) :
    12*F < 1 := by
  have n0 : 0 < n := lt_of_lt_of_le (by positivity) hn
  have h0 : 2*n*q ≤ s := by
    linarith only [upper,show 0 ≤ n*q^3 by positivity]
  have h1 : 2*(s+1)*q ≤ 1 := by
    apply le_of_mul_le_mul_left _ hs
    linarith only [h0,mul_le_mul_of_nonneg_right hn hq]
  have hs1 : (2*n*q)^2 ≤ s^2 := pow_le_pow_left₀ (by positivity) h0 2
  have hs2 := pow_le_pow_left₀ (by positivity) h1 2
  have hu := pow_le_pow_left₀ (by positivity) upper 2
  have hu1 : 3*(2*n*q)^2+2*(2*n*q)^2*q^2 ≤ 3*s^2 := by
    linarith only [hu,show 0 ≤ n^2*q^6 by positivity]
  have hq0 : 0 < 1-q^2 := by nlinarith only [hq,hq']
  have he : 3*(1-q^2)*F ≤ (2*n*q)^2*q^2*(1+2*q^2) := by
    linear_combination 3*id + (1-q^2)*hu1
  have hf : 4*s^2*q^2 ≤ 1 := by
    linarith only [hs2,show 0 ≤ s*q^2 by positivity,sq_nonneg q]
  have hg : (4*s^2+3)*q^2 < 1 := by
    by_cases h : q=0
    · simp [h]
    · have : 0 < q^2 := sq_pos_of_ne_zero h
      linarith only [hs2,this,show 0 ≤ s*q^2 by positivity]
  apply lt_of_mul_lt_mul_left _ hq0.le
  linarith only [he,hg,mul_le_mul_of_nonneg_right hf (sq_nonneg q),
    mul_le_mul_of_nonneg_right hs1 (show 0 ≤ q^2*(1+2*q^2) by positivity)]

theorem tiny {s n : ℕ} (hs : 0 < s) (hn : s*(s+1) ≤ n)
    (rs : List ℕ) (hp : ∀ r ∈ rs, 0 < r) (hl : 4 ≤ rs.length)
    (ht : totals rs=(s,s)) {L : ℚ} (hz : shear n rs=(L,L)) :
    0 < defect n s L ∧ 12*defect n s L < 1 := by
  have hn' : 0 < n := lt_of_lt_of_le (by positivity) hn
  refine ⟨positive hn' rs hp hl ht hz,?_⟩
  have h := (shear_spec n hn' rs).2.1
  rw [hz] at h
  change 1 ≤ L at h
  have hnq : (s:ℚ)*(s+1) ≤ n := by exact_mod_cast hn
  have he : 0 < L+1 := by linarith
  apply small_aux (by positivity) hnq (div_nonneg (by linarith) he.le)
    ((div_lt_one he).mpr (by linarith)) (growth hn' rs ht hz)
  have hL : 0 < L := by linarith
  unfold defect
  field_simp
  ring

#print tiny
#print axioms tiny
end Boomerang.TraceBounds

namespace Boomerang.TraceBounds
open Projection Rounding

lemma integer_near {z : ℚ} (h : 0 < z ∧ 12*z < 1) {k : ℕ} (hk : 0 < k)
    {t : ℤ} (he : (k:ℚ)*z=t) : 13 ≤ k := by
  have h1 : (0:ℚ) < t := he ▸ (show 0 < (k:ℚ)*z from mul_pos (by positivity) h.1)
  have h2 : (0:ℤ) < t := by exact_mod_cast h1
  have h3 : (1:ℚ) ≤ t := by exact_mod_cast (show (1:ℤ) ≤ t by omega)
  have h4 : (12:ℚ) < k := by
    linarith only [he,h3,mul_lt_mul_of_pos_left h.2 (show 0 < (k:ℚ) by positivity)]
  exact_mod_cast h4

/-- The trace excess is positive but less than a twelfth. -/
theorem defect_den {s n : ℕ} (hs : 0 < s) (hn : s*(s+1) ≤ n)
    (rs : List ℕ) (hp : ∀ r ∈ rs, 0 < r) (hl : 4 ≤ rs.length)
    (ht : totals rs=(s,s)) {L : ℚ} (hz : shear n rs=(L,L)) :
    13 ≤ (defect n s L).den := by
  refine integer_near (tiny hs hn rs hp hl ht hz) (Rat.den_pos _) (t := (defect n s L).num) ?_
  rw [mul_comm,Rat.mul_den_eq_num]

/-- The part of u*v left after cancellation against n^2 is at least 13. -/
theorem multiplier_divisor {s n u v k : ℕ} (hs : 0 < s) (hn : s*(s+1) ≤ n)
    (rs : List ℕ) (hp : ∀ r ∈ rs, 0 < r) (hl : 4 ≤ rs.length)
    (ht : totals rs=(s,s)) (hu : 0 < u) (hv : 0 < v)
    (hz : shear n rs=((u:ℚ)/v,(u:ℚ)/v))
    (hk : 0 < k) (hd : u*v ∣ k*n^2) : 13 ≤ k := by
  obtain ⟨w,hw⟩ := hd
  have he : (k:ℚ)*n^2=u*v*(w:ℚ) := by exact_mod_cast hw
  refine integer_near (tiny hs hn rs hp hl ht hz) hk
    (t := (w:ℤ)*(u-v)^2-k*s^2) ?_
  unfold defect
  push_cast
  field_simp
  linear_combination ((u:ℚ)-v)^2*he

#print defect
#print defect_den
#print axioms defect_den
#print multiplier_divisor
#print axioms multiplier_divisor
end Boomerang.TraceBounds

/- Neighboring products in an arbitrary return. -/
namespace Boomerang.Adjacent

def edge (m a : ℤ) (xs : List ℕ) (b : ℤ) : Prop :=
  match xs with
  | [] => m ∣ a*b
  | y::ys => m ∣ a*y ∨ edge m y ys b

def tail (n r : ℕ) (xs : List ℕ) : ℤ × ℤ :=
  xs.foldr (fun i u => ((i:ℤ)*u.1+(n:ℤ)^2*u.2,u.1)) (r+(n:ℤ),1)

lemma tail_nil (n r : ℕ) : tail n r []=((r:ℤ)+n,1) := rfl

lemma tail_cons (n r y : ℕ) (ys : List ℕ) :
    tail n r (y::ys) = ((y:ℤ)*(tail n r ys).1+(n:ℤ)^2*(tail n r ys).2,
                        (tail n r ys).1) := rfl

lemma tail_spec {n : ℕ} (hn : 0 < n) (r : ℕ) (xs : List ℕ) :
    0 < (tail n r xs).1 ∧ 0 < (tail n r xs).2 ∧
    value n (xs++[r]) = (tail n r xs).1 / ((n:ℚ)*(tail n r xs).2) := by
  induction xs with
  | nil =>
    rw [tail_nil]
    simp only [List.nil_append,value_cons,value_nil]
    refine ⟨by positivity,by norm_num,?_⟩
    push_cast
    field_simp
    ring
  | cons i xs ih =>
    obtain ⟨ha,hb,hv⟩ := ih
    rw [tail_cons,List.cons_append,value_cons,hv]
    dsimp only
    refine ⟨by positivity,ha,?_⟩
    push_cast
    have h : 0 < ((tail n r xs).1:ℚ) := by exact_mod_cast ha
    rw [inv_div]
    field_simp
    ring

lemma cleared {n l r : ℕ} (hn : 0 < n) (xs : List ℕ)
    (ret : value n (l::xs++[r])=1) :
    ((l:ℤ)-n)*(tail n r xs).1+(n:ℤ)^2*(tail n r xs).2=0 := by
  obtain ⟨ha,_,hv⟩ := tail_spec hn r xs
  have h : 0 < ((tail n r xs).1:ℚ) := by exact_mod_cast ha
  rw [List.cons_append,value_cons,hv,inv_div] at ret
  field_simp at ret
  have eq : ((l:ℚ)-n)*(tail n r xs).1+(n:ℚ)^2*(tail n r xs).2=0 := by
    linarith only [ret]
  exact_mod_cast eq

lemma cancel_power {p x y : ℤ} (e : ℕ)
    (hy : p^e ∣ y) (hx : ¬p^e ∣ x) :
    ∃ a b : ℤ, ¬p ∣ b ∧ b*y=p*a*x := by
  induction e generalizing x y with
  | zero => simp at hx
  | succ e ih =>
    rw [pow_succ'] at hy hx
    obtain ⟨c,rfl⟩ := hy
    by_cases h : p ∣ x
    · obtain ⟨z,rfl⟩ := h
      have h0 : ¬p^e ∣ z := fun h1 => hx (mul_dvd_mul (dvd_refl _) h1)
      obtain ⟨a,b,hb,he⟩ := ih (dvd_mul_right (p^e) c) h0
      exact ⟨a,b,hb,by linear_combination p*he⟩
    · exact ⟨p^e*c,x,h,by ring⟩

lemma ratio {p : ℤ} (hp : Prime p) {e n r : ℕ}
    (hn : p^e ∣ (n:ℤ)^2) (A : ℤ) (xs : List ℕ)
    (none : ¬edge (p^e) A xs ((r:ℤ)+n)) :
    let u := tail n r xs
    ∃ a b : ℤ, ¬p ∣ a ∧ ¬p ∣ b ∧
       b*(A*u.1+(n:ℤ)^2*u.2) = a*A*u.1 := by
  induction xs generalizing A with
  | nil =>
    change ¬p^e ∣ A*((r:ℤ)+n) at none
    obtain ⟨a,b,hb,he⟩ := cancel_power e hn none
    refine ⟨b+p*a,b,?_,hb,?_⟩
    · intro h
      exact hb ((dvd_add_left (dvd_mul_right p a)).mp h)
    · rw [tail_nil]
      dsimp only
      linear_combination he
  | cons i xs ih =>
    rw [edge,not_or] at none
    obtain ⟨c,d,hd,hc⟩ := cancel_power e hn none.1
    obtain ⟨a,b,ha,hb,he⟩ := ih i none.2
    have had := hp.not_dvd_mul ha hd
    refine ⟨a*d+p*c*b,a*d,?_,had,?_⟩
    · intro h
      apply had
      exact (dvd_add_left (dvd_mul_of_dvd_left (dvd_mul_right p c) b)).mp h
    · rw [tail_cons]
      dsimp only
      linear_combination a*(tail n r xs).1*hc - p*c*A*he

/-- In the list with the left endpoint reduced by N and the right endpoint
    increased by N, an adjacent product absorbs the whole squared prime power. -/
theorem square_edge {n l r p e : ℕ} (hn : 0 < n) (hp : p.Prime)
    (hd : p^e ∣ n) (xs : List ℕ) (ret : value n (l::xs++[r])=1) :
    edge ((p:ℤ)^(2*e)) ((l:ℤ)-n) xs ((r:ℤ)+n) := by
  by_contra h
  have hd' : (p:ℤ)^(2*e) ∣ (n:ℤ)^2 := by
    rw [mul_comm,pow_mul]
    exact pow_dvd_pow_of_dvd (by exact_mod_cast hd) 2
  have pp := Nat.prime_iff_prime_int.mp hp
  obtain ⟨a,b,ha,hb,he⟩ := ratio pp hd' _ _ h
  rw [cleared hn xs ret,mul_zero] at he
  have hne : a ≠ 0 := by rintro rfl; exact ha (dvd_zero _)
  have hl : (l:ℤ)-n ≠ 0 := by
    intro hz
    have hk := cleared hn xs ret
    rw [hz,zero_mul,zero_add] at hk
    have hv := (tail_spec hn r xs).2.1
    exact (by positivity : 0 < (n:ℤ)^2*(tail n r xs).2).ne hk.symm
  exact (mul_ne_zero (mul_ne_zero hne hl) (tail_spec hn r xs).1.ne') he.symm

#print edge
#print square_edge
#print axioms square_edge
end Boomerang.Adjacent

namespace Boomerang.Adjacent
open Projection
variable {n p e b s l r : ℕ}

lemma transfer {p x y : ℤ} {e : ℕ} (hp : Prime p) (h : p^(2*e) ∣ x*y)
    (hy : ¬p*p^e ∣ y) : p^e ∣ x := by
  by_contra hx
  obtain ⟨u,v,hv,he⟩ := cancel_power e (dvd_refl _) hx
  rw [two_mul,pow_add] at h
  obtain ⟨k,hk⟩ := h
  have he' : v*y=p*p^e*(u*k) := by
    apply mul_left_cancel₀ (pow_ne_zero e hp.ne_zero)
    linear_combination y*he + p*u*hk
  apply hy
  rw [← pow_succ']
  apply hp.pow_dvd_of_dvd_mul_left _ hv
  rw [he',pow_succ']
  exact dvd_mul_right _ _

lemma both {p x y : ℤ} {e : ℕ} (hp : Prime p) (h : p^(2*e) ∣ x*y)
    (hx : ¬p*p^e ∣ x) (hy : ¬p*p^e ∣ y) : p^e ∣ x ∧ p^e ∣ y :=
  ⟨transfer hp h hy,transfer hp (by rwa [mul_comm y x]) hx⟩

lemma paired (hp : p.Prime) (xs : List ℕ) (a z : ℤ)
    (ha : ¬(p:ℤ)*p^e ∣ a) (hz : ¬(p:ℤ)*p^e ∣ z)
    (hla : (p:ℤ)^e ∣ a → p^e ∣ l) (hrz : (p:ℤ)^e ∣ z → p^e ∣ r)
    (hs : ∀ i ∈ xs, ¬p*p^e ∣ i)
    (h : edge ((p:ℤ)^(2*e)) a xs z) :
    Hits (p^e) (l::xs++[r]) := by
  have pp := Nat.prime_iff_prime_int.mp hp
  induction xs generalizing l a with
  | nil =>
    rw [edge] at h
    obtain ⟨u,v⟩ := both pp h ha hz
    simp [Hits,hla u,hrz v]
  | cons i xs ih =>
    have hi : ¬(p:ℤ)*p^e ∣ (i:ℤ) := by exact_mod_cast hs i (by simp)
    rw [edge] at h
    rcases h with h|h
    · obtain ⟨u,v⟩ := both pp h ha hi
      exact Or.inl ⟨hla u,by exact_mod_cast v⟩
    · exact Or.inr (ih (l:=i) i hi (fun v => by exact_mod_cast v)
        (fun j hj => hs j (by simp [hj])) h)

lemma pronic_side (hp : p.Prime) (hd : p^e ∣ b*(b+1)) :
    p^e ∣ b ∨ p^e ∣ b+1 := by
  by_cases h : p ∣ b
  · have h' : ¬p ∣ b+1 := fun h1 => hp.not_dvd_one ((Nat.dvd_add_iff_right h).mpr h1)
    exact Or.inl (hp.prime.pow_dvd_of_dvd_mul_right _ h' hd)
  · exact Or.inr (hp.prime.pow_dvd_of_dvd_mul_left _ h hd)

lemma endpoint {z : ℤ} (hp : p.Prime) (he : 0 < e) (hd : p^e ∣ b*(b+1))
    (hg : 3*b+1 < 2*(p*p^e)) (hz : -(b:ℤ) < 2*z ∧ 2*z < b) :
    ¬(p:ℤ)*p^e ∣ (b:ℤ)*(b+1)+z := by
  have hi : 3*(b:ℤ)+1 < 2*((p:ℤ)*p^e) := by exact_mod_cast hg
  intro ha
  have hh : (p:ℤ)*p^e ∣ ((p:ℤ)^e)^2 := by
    rw [sq]
    exact mul_dvd_mul (dvd_pow_self _ (by omega)) (dvd_refl _)
  rcases pronic_side hp hd with hb|hb
  · have hc : (p:ℤ)*p^e ∣ (b:ℤ)^2 :=
      hh.trans (pow_dvd_pow_of_dvd (by exact_mod_cast hb) _)
    have ht : (p:ℤ)*p^e ∣ (b:ℤ)+z := by
      convert dvd_sub ha hc using 1
      ring
    have := Int.le_of_dvd (by omega) ht
    omega
  · have hc : (p:ℤ)*p^e ∣ ((b:ℤ)+1)^2 :=
      hh.trans (pow_dvd_pow_of_dvd (by exact_mod_cast hb) _)
    have ht : (p:ℤ)*p^e ∣ (b:ℤ)+1-z := by
      convert dvd_sub hc ha using 1
      ring
    have := Int.le_of_dvd (by omega) ht
    omega

theorem power_hits (hp : p.Prime) (he : 0 < e) (hd : p^e ∣ b*(b+1))
    (hg : 3*b+1 < 2*(p*p^e))
    (xs : List ℕ) (pos : ∀ i ∈ l::xs++[r], 0 < i)
    (h1 : (totals (l::xs++[r])).1 = s) (h2 : (totals (l::xs++[r])).2 = s)
    (hs : 0 < s) (hsb : s < b) (ret : value (b*(b+1)) (l::xs++[r]) = 1) :
    Hits (p^e) (l::xs++[r]) := by
  have hb : 0 < b := by omega
  have hn : s^2+s < b*(b+1) := by nlinarith
  obtain ⟨hl,hr⟩ := endpoint_bounds xs hs hn h1 h2 ret
  have hl' := endpoint (z:=-(l:ℤ)) hp he hd hg (by omega)
  have hr' := endpoint (z:=r) hp he hd hg (by omega)
  have hc := square_edge (by positivity) hp hd xs ret
  push_cast at hc
  have hd' : (p:ℤ)^e ∣ (b:ℤ)*(b+1) := by exact_mod_cast hd
  apply paired hp xs _ _ _ _ _ _ _ hc
  · rw [← dvd_neg,neg_sub]
    simpa only [sub_eq_add_neg] using hl'
  · rw [add_comm]
    exact hr'
  · intro h
    have := dvd_add h hd'
    rw [sub_add_cancel] at this
    exact_mod_cast this
  · intro h
    have := dvd_sub h hd'
    rw [add_sub_cancel_right] at this
    exact_mod_cast this
  · intro i hi
    have bi : i < p*p^e :=
      run_lt (m:=p) (q:=p^e) (l::xs++[r]) (by rw [h1,h2]; omega) i (by simp [hi])
    exact fun h => (not_le.mpr bi) (Nat.le_of_dvd (pos i (by simp [hi])) h)

#print power_hits
#print axioms power_hits
end Boomerang.Adjacent

namespace Boomerang.Adjacent
open Projection

theorem two_powers {b p q e f : ℕ} (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q)
    (he0 : 0 < e) (hf0 : 0 < f)
    (hdp : p^e ∣ b*(b+1)) (hdq : q^f ∣ b*(b+1))
    (hgp : 3*b+1 < 2*(p*p^e)) (hgq : 3*b+1 < 2*(q*q^f))
    (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ i ∈ rs, 0 < i) (bal : (totals rs).1 = (totals rs).2)
    (hb : (totals rs).1 < b) : value (b*(b+1)) rs ≠ 1 := by
  intro ret
  have hs : (totals rs).1^2 < b*(b+1) := by nlinarith
  obtain ⟨l,x,y,r,rfl,hf,_⟩ := small_return rs ne len pos ⟨bal,hs⟩ ret
  have hc := ((Nat.coprime_primes hp hq).mpr hne).pow e f
  have hbig : b < p^e*q^f := by
    have hp1 : p ≤ p^e := Nat.le_of_dvd (pow_pos hp.pos e) (dvd_pow_self _ (by omega))
    have hq1 : q ≤ q^f := Nat.le_of_dvd (pow_pos hq.pos f) (dvd_pow_self _ (by omega))
    rcases le_total p (q^f) with h|h
    · nlinarith [Nat.mul_le_mul_right (p^e) h]
    · nlinarith [Nat.mul_le_mul_right (q^f) (show q ≤ p^e by omega)]
  have hno : ∀ i, 0 < i → i < b → p^e ∣ i → q^f ∣ i → False :=
    fun i hi hlt a c => (not_le.mpr (hlt.trans hbig))
      (Nat.le_of_dvd hi (hc.mul_dvd_of_dvd_of_dvd a c))
  have hl := pos l (by simp)
  have hx := pos x (by simp)
  have hy := pos y (by simp)
  have hr := pos r (by simp)
  have h1 : (totals [l,x,y,r]).1 = l+y := by simp [totals,add_comm]
  have he : l+y=x+r := by simpa [totals,add_comm] using bal
  have h2 : (totals [l,x,y,r]).2 = l+y := bal.symm.trans h1
  rw [h1] at hb
  have hxy : l < x := by
    have ha := hf.spread
    have hlt : (x:ℤ)+r < (x:ℤ)+y := by
      by_contra! hle
      nlinarith [show 0 ≤ (x:ℤ)+y by positivity]
    omega
  obtain ⟨pm,ph⟩ := four_hit
    (power_hits (l:=l) (r:=r) hp he0 hdp hgp [x,y] pos h1 h2 (by omega) hb ret) he
  obtain ⟨qm,qh⟩ := four_hit
    (power_hits (l:=l) (r:=r) hq hf0 hdq hgq [x,y] pos h1 h2 (by omega) hb ret) he
  have nx := hno x hx (by omega)
  have ny := hno y hy (by omega)
  have nz := hno (x-l) (by omega) (by omega)
  tauto

#print two_powers
#print axioms two_powers
end Boomerang.Adjacent


namespace Boomerang.Wide

variable {n s x y : ℤ}

private lemma middle (hx : 0 < x) (hy : 0 < y) (hxs : x < s) (hys : y < s)
    (he : 0 ≤ 2*x*y-s^2) : s < 2*x ∧ s < 2*y := by
  have hs := hx.trans hxs
  constructor
  · apply lt_of_mul_lt_mul_left _ hs.le
    nlinarith only [he, mul_lt_mul_of_pos_left hys hx]
  · apply lt_of_mul_lt_mul_left _ hs.le
    nlinarith only [he, mul_lt_mul_of_pos_left hxs hy]

private lemma neg (hx : 0 < x) (hy : 0 < y) (hxs : x < s) (hys : y < s)
    (hn : 0 < n) (hn' : s^2 ≤ 4*n) (hd : x < y)
    (eq : (2*x*y-s^2)*n^2 = x*y*((x-y)*n+(s-x)*(s-y))) :
    s ≤ 2*x ∧ s ≤ 2*y ∧ 0 < |2*x*y-s^2| ∧ |2*x*y-s^2| ≤ 2*|x-y| := by
  have hu : 0 < x*y := by positivity
  have hv := mul_pos (sub_pos.mpr hxs) (sub_pos.mpr hys)
  have hs := hx.trans hxs
  have he : 2*x*y-s^2 < 0 := by
    by_contra! h
    obtain ⟨a,b⟩ := middle hx hy hxs hys h
    have small : (s-x)*(s-y) < n := by
      have k := mul_lt_mul_of_pos_right (show 2*(s-x)<s by omega) (sub_pos.mpr hys)
      nlinarith only [k, mul_lt_mul_of_pos_left b hs, hn']
    have m : (x-y)*n+(s-x)*(s-y) < 0 := by
      nlinarith only [small, mul_le_mul_of_nonneg_right (show x-y ≤ -1 by omega) hn.le]
    exact (mul_neg_of_pos_of_neg hu m).not_ge (eq ▸ mul_nonneg h (sq_nonneg n))
  have gap : s^2-2*x*y < 2*(y-x) := by
    apply lt_of_mul_lt_mul_right _ (sq_nonneg n)
    have v : x*y < 2*n := by linarith
    have w := mul_lt_mul_of_pos_right v (mul_pos (sub_pos.mpr hd) hn)
    linarith only [eq, w, mul_pos hu hv]
  have mid : s ≤ 2*x := by
    by_contra! h
    have k := mul_le_mul_of_nonneg_right (show 2*x ≤ s-1 by omega)
      (show 0 ≤ y-1 by omega)
    have m := mul_le_mul_of_nonneg_left (show y ≤ s-1 by omega)
      (show 0 ≤ s+1 by omega)
    nlinarith only [k,m,gap,hs]
  rw [abs_of_neg he, abs_of_neg (sub_neg.mpr hd)]
  exact ⟨mid, by omega, by omega, by linarith⟩

private lemma aux {a b E : ℤ} (ha : 0 < a) (hb : 0 < b)
    (ha' : 2*a ≤ s) (hb' : 2*b ≤ s)
    (hE : E = s^2-2*s*(a+b)+2*a*b) (hp : 0 < E) :
    0 ≤ s^2*(s^2-4*(b-a)^2-8*(a*b))-E*(s^2+8*(a*b)) := by
  have hs : 0 < s := by omega
  have k : 0 ≤ s*(a+b)-4*a*b := by
    nlinarith only [mul_le_mul_of_nonneg_left ha' hb.le, mul_le_mul_of_nonneg_left hb' ha.le]
  have t : 0 ≤ 3*s-2*(a+b) := by omega
  have id : s^2*(s^2-4*(b-a)^2-8*(a*b))-E*(s^2+8*(a*b)) =
      2*E*(s*(a+b)-4*a*b)+2*s*a*b*(3*s-2*(a+b)) := by rw [hE]; ring
  rw [id]
  exact add_nonneg (mul_nonneg (by positivity) k) (mul_nonneg (by positivity) t)

private lemma compare {d V E : ℤ} (hs : 0 < s) (hd : 0 ≤ d) (hv : 0 < V)
    (p : 0 ≤ s^2*(s^2-4*d^2-8*V)-E*(s^2+8*V))
    (u : s^4 * E ≤ 2*(s^2+E)*(d*s^2+4*V)) : E ≤ 2*d := by
  by_contra! h
  have q := mul_nonneg (show 0 ≤ E-2*d-1 by omega) (show 0 ≤ s^2+8*V by positivity)
  let C := s^4-2*d*s^2-8*V
  have v : 2*s^2*(d*s^2+4*V) < C*(2*d+1) := by
    dsimp [C]
    linarith only [p,q,sq_pos_of_pos hs]
  have cp : 0 < C := by
    by_contra! hC
    exact (not_lt_of_ge (mul_nonpos_of_nonpos_of_nonneg hC (by positivity)))
      (lt_of_le_of_lt (by positivity) v)
  have t := mul_le_mul_of_nonneg_left (show 2*d+1 ≤ E by omega) cp.le
  dsimp [C] at t v
  linarith only [t,v,u]

end Boomerang.Wide
namespace Boomerang.Wide

variable {n s x y : ℤ}

private lemma upper {d V U E : ℤ} (hn : 0 < n) (hn' : s^2 ≤ 4*n)
    (hd : 0 ≤ d) (hu : 0 < U) (hv : 0 < V)
    (eq : E*n^2 = U*(d*n+V)) :
    s^4*E ≤ 4*U*(d*s^2+4*V) := by
  apply le_of_mul_le_mul_right _ (sq_pos_of_pos hn)
  have p := mul_le_mul_of_nonneg_left hn' (show 0 ≤ d*s^2*n by positivity)
  have q := mul_le_mul_of_nonneg_left
    (show s^4 ≤ 16*n^2 by nlinarith only [sq_le_sq' (by linarith [sq_nonneg s] : -(4*n) ≤ s^2) hn'])
    hv.le
  calc
    _ = U*(s^4*(d*n+V)) := by rw [mul_assoc, eq]; ring
    _ ≤ U*(4*(d*s^2+4*V)*n^2) := by
      apply mul_le_mul_of_nonneg_left _ hu.le
      linarith only [p,q]
    _ = _ := by ring

/-- A necessary interval for four balanced runs, valid down to n = s²/4. -/
theorem band (hx : 0 < x) (hy : 0 < y) (hxs : x < s) (hys : y < s)
    (hn : 0 < n) (hn' : s^2 ≤ 4*n)
    (eq : (2*x*y-s^2)*n^2 = x*y*((x-y)*n+(s-x)*(s-y))) :
    s ≤ 2*x ∧ s ≤ 2*y ∧ 0 < |2*x*y-s^2| ∧ |2*x*y-s^2| ≤ 2*|x-y| := by
  rcases lt_or_ge x y with hd|hd
  · exact neg hx hy hxs hys hn hn' hd eq
  have hu : 0 < x*y := by positivity
  have hv := mul_pos (sub_pos.mpr hxs) (sub_pos.mpr hys)
  have hd' := sub_nonneg.mpr hd
  have he : 0 < 2*x*y-s^2 := by
    have hp : 0 < (2*x*y-s^2)*n^2 := by
      rw [eq]
      exact mul_pos hu (add_pos_of_nonneg_of_pos (mul_nonneg hd' hn.le) hv)
    exact pos_of_mul_pos_left hp (sq_nonneg n)
  obtain ⟨a,b⟩ := middle hx hy hxs hys he.le
  rw [abs_of_pos he, abs_of_nonneg hd']
  refine ⟨a.le,b.le,he,compare (hx.trans hxs) hd' hv ?_ ?_⟩
  · have pp := aux (s:=s) (E:=2*x*y-s^2) (sub_pos.mpr hxs) (sub_pos.mpr hys)
      (by omega) (by omega) (by ring) he
    rwa [show s-y-(s-x) = x-y by ring] at pp
  · have up := upper hn hn' hd' hu hv eq
    linarith only [up]

#print band
#print axioms band

end Boomerang.Wide

namespace Boomerang.Wide

private lemma short_three {n a c : ℕ} (ha : 0 < a) (hc : 0 < c)
    (hl : (a+c)^2 ≤ 4*n)
    (he : [a,a+c,c].foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) : False := by
  have hn : 0 < n := by nlinarith
  simp only [List.foldr_cons, List.foldr_nil, inv_one, Nat.cast_add] at he
  field_simp at he
  have hr : ((a:ℚ)+c) * ((n:ℚ)*(a-c)+a*c) = 0 := by linarith only [he]
  have hr' := (mul_eq_zero.mp hr).resolve_left (by positivity)
  have hd : (n:ℤ)*((a:ℤ)-c)+a*c = 0 := by exact_mod_cast hr'
  have hp : 0 < (a:ℤ)*c := by positivity
  have ne : (a:ℤ) ≠ c := by
    intro eq
    rw [eq, sub_self, mul_zero, zero_add] at hd
    rw [eq, hd] at hp
    omega
  have bs : ((a:ℤ)+c)^2 ≤ 4*n := by exact_mod_cast hl
  have hq : (a:ℤ)*c < n := by
    nlinarith only [bs, sq_pos_of_ne_zero (sub_ne_zero.mpr ne)]
  exact (not_le.mpr hq) (Int.le_of_dvd hp ⟨(c:ℤ)-a, by linarith⟩)

theorem interval {n : ℕ} (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ r ∈ rs, 0 < r)
    (bal : let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
           t.1 = t.2 ∧ t.1^2 ≤ 4*n)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) :
    ∃ a x y c : ℕ, rs = [a,x,y,c] ∧
      let s : ℤ := (x:ℤ)+c
      s ≤ 2*(x:ℤ) ∧ s ≤ 2*(y:ℤ) ∧ 0 < |2*(x:ℤ)*y-s^2| ∧ |2*(x:ℤ)*y-s^2| ≤ 2*|(x:ℤ)-y| ∧
      ∃ k : ℤ, k^2 = (x:ℤ)*y*((x:ℤ)*y*((x:ℤ)-y)^2+4*(2*(x:ℤ)*y-s^2)*((s-x)*(s-y))) := by
  match rs with
  | [] => exact (ne rfl).elim
  | [a] =>
    simp only [List.foldr_cons, List.foldr_nil] at bal
    have := pos a (by simp)
    omega
  | [a,x] =>
    have ha := pos a (by simp)
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hx : x = a := by omega
    subst x
    have hn : 0 < n := by nlinarith [bal.2]
    simp only [List.foldr_cons, List.foldr_nil, inv_one] at ret
    field_simp at ret
    have hp : 0 < (a:ℚ) ^ 2 := by positivity
    linarith
  | [a,x,c] =>
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hx : x = a+c := by omega
    subst x
    exact (short_three (pos a (by simp)) (pos c (by simp)) (n := n)
      (by rw [add_comm]; exact bal.2) ret).elim
  | [a,x,y,c] =>
    simp only [List.foldr_cons, List.foldr_nil, zero_add] at bal
    have hb : a+y=x+c := by omega
    have hl : (x+c)^2 ≤ 4*n := by rw [← hb, add_comm]; exact bal.2
    have ha := pos a (by simp)
    have hx := pos x (by simp)
    have hy := pos y (by simp)
    have hc := pos c (by simp)
    have hn : 0 < n := by nlinarith
    simp only [List.foldr_cons, List.foldr_nil, inv_one] at ret
    have hr := clear_four (n := n) (x := x) (y := y) (c := c) (a := a)
      (by positivity) (by positivity) (by positivity) (by positivity) ret (by exact_mod_cast hb)
    let s : ℤ := (x:ℤ)+c
    have hq : (2*(x:ℤ)*y-s^2)*(n:ℤ)^2 = (x:ℤ)*y*(((x:ℤ)-y)*n+(s-x)*(s-y)) := by
      apply Int.cast_injective (α := ℚ)
      dsimp [s]
      push_cast
      exact hr
    obtain ⟨u,v,w,t⟩ := band (by omega) (by omega) (by dsimp [s]; omega)
      (by dsimp [s]; omega) (by omega) (by dsimp [s]; exact_mod_cast hl) hq
    refine ⟨a,x,y,c,rfl,u,v,w,t,2*(2*(x:ℤ)*y-s^2)*n-(x:ℤ)*y*((x:ℤ)-y), ?_⟩
    dsimp only [s] at *
    linear_combination 4*(2*(x:ℤ)*y-((x:ℤ)+c)^2)*hq
  | _::_::_::_::_::_ => simp only [List.length_cons] at len; omega

#print interval
#print axioms interval

end Boomerang.Wide


namespace Boomerang.Cut

/-- Integer coordinates of the chronological prefix in reverse storage. -/
def direct (n : ℕ) : List ℕ → ℤ × ℤ
  | [] => (1,1)
  | r::rs =>
    let w := direct n rs
    (n*w.2+r*w.1,n*w.1)

/-- Undo later runs, clearing one factor of n per inverse. -/
def undo (n : ℕ) : List ℕ → ℤ → ℤ → ℤ × ℤ
  | [], x, y => (x,y)
  | r::ls, x, y => undo n ls (n*y) (n*x-r*y)

private lemma direct_spec {n : ℕ} (hn : 0 < n) (rs : List ℕ) :
    ((direct n rs).1:ℚ) = (n:ℚ)^rs.length*(shear n rs).1 ∧
    ((direct n rs).2:ℚ) = (n:ℚ)^rs.length*(shear n rs).2 := by
  induction rs with
  | nil => simp [direct,shear]
  | cons r rs ih =>
    have eq : shear n (r::rs) =
        ((shear n rs).2+r/(n:ℚ)*(shear n rs).1,(shear n rs).1) := rfl
    simp only [direct,Int.cast_add,Int.cast_mul,Int.cast_natCast,ih.1,ih.2,
      List.length_cons,pow_succ,eq]
    constructor <;> field_simp

private lemma undo_spec {n : ℕ} (hn : 0 < n) (ls rs : List ℕ)
    (x y : ℤ) (d : ℚ)
    (h₁ : d*(shear n (ls++rs)).1 = x) (h₂ : d*(shear n (ls++rs)).2 = y) :
    d*(n:ℚ)^ls.length*(shear n rs).1 = (undo n ls x y).1 ∧
    d*(n:ℚ)^ls.length*(shear n rs).2 = (undo n ls x y).2 := by
  induction ls generalizing x y d with
  | nil => simpa [undo] using And.intro h₁ h₂
  | cons r ls ih =>
    change d*((shear n (ls++rs)).2+r/(n:ℚ)*(shear n (ls++rs)).1) = x at h₁
    change d*(shear n (ls++rs)).1 = y at h₂
    have a : d*n*(shear n (ls++rs)).1 = ((n*y:ℤ):ℚ) := by
      push_cast
      linear_combination (n:ℚ)*h₂
    have b : d*n*(shear n (ls++rs)).2 = ((n*x-r*y:ℤ):ℚ) := by
      push_cast
      field_simp at h₁
      linarith only [h₁,congrArg (fun t => (r:ℚ)*t) h₂]
    simp only [List.length_cons,undo,pow_succ]
    rw [show d*((n:ℚ)^ls.length*n) = d*n*(n:ℚ)^ls.length by ring]
    exact ih _ _ _ a b

/-- At a cut immediately before a run r, the top coordinate survives
    as the lower coordinate. This saves one power of n in the divisor. -/
theorem cross {n : ℕ} (hn : 0 < n) (ls : List ℕ) (r : ℕ) (rs : List ℕ)
    {u v : ℤ} (hp : 0 < u)
    (h₁ : (v:ℚ)*(shear n (ls++r::rs)).1 = u)
    (h₂ : (v:ℚ)*(shear n (ls++r::rs)).2 = u) :
    v*(direct n rs).1*(n:ℤ)^ls.length =
      u*(undo n ls 1 1).2*(n:ℤ)^rs.length := by
  have a : ((v:ℚ)/u)*(shear n (ls++r::rs)).1 = ((1:ℤ):ℚ) := by
    push_cast
    field_simp
    exact h₁
  have b : ((v:ℚ)/u)*(shear n (ls++r::rs)).2 = ((1:ℤ):ℚ) := by
    push_cast
    field_simp
    exact h₂
  have q := (undo_spec hn ls (r::rs) 1 1 _ a b).2
  change (v:ℚ)/u*(n:ℚ)^ls.length*(shear n rs).1 = ((undo n ls 1 1).2:ℚ) at q
  field_simp at q
  apply Int.cast_injective (α := ℚ)
  simp only [Int.cast_mul, Int.cast_pow, Int.cast_natCast, (direct_spec hn rs).1]
  linear_combination (n:ℚ)^rs.length*q

#print direct
#print undo
#print cross
#print axioms cross
end Boomerang.Cut


namespace Boomerang.Bridge
open Projection

/-- Coordinates are ordered so the first shear adds a multiple of y to x.
    The incoming imbalance h is the count on y minus the count on x.
    P and Q are the horizontal and vertical increments in units of 1/n. -/
noncomputable def decode (n : ℕ) (x y u v : ℚ) (h : ℤ) (P Q : ℕ) :
    ℚ × ℚ × ℚ × ℚ :=
  let T := (n:ℚ)*(u-x)-P*y
  let R := Q*u-(n:ℚ)*(v-y)
  let m : ℚ := (⌊(n:ℚ)*(R/T-1)+1/2⌋:ℤ) - (h:ℚ) + P
  let b := ((n:ℚ)*(R*u-T*y)-R*y*m)/(T*u-R*y)
  let c := m-b
  (P-c,b,c,Q-b)

private lemma gap {n m : ℕ} (hm : 0 < m) (h : m^2 ≤ 4*n)
    (r : ℚ) (hr : (2*(n:ℚ))^2+(m:ℚ)^2 = r^2) : False := by
  have isq : IsSquare ((2*(n:ℤ))^2+(m:ℤ)^2) := by
    rw [← Rat.isSquare_intCast_iff]
    refine ⟨r, ?_⟩
    push_cast
    rw [hr,pow_two r]
  obtain ⟨z,hz⟩ := isq
  have ez : |z|^2 = (2*(n:ℤ))^2+(m:ℤ)^2 := by rw [sq_abs,hz,pow_two z]
  have mp : 0 < (m:ℤ) := by exact_mod_cast hm
  have hp : (m:ℤ)^2 ≤ 4*(n:ℤ) := by exact_mod_cast h
  have low : 2*(n:ℤ) < |z| := by
    by_contra! hle
    nlinarith only [ez, sq_pos_of_pos mp, pow_le_pow_left₀ (abs_nonneg z) hle 2]
  have up : 2*(n:ℤ)+1 ≤ |z| := by omega
  nlinarith only [ez, hp, pow_le_pow_left₀ (show 0 ≤ 2*(n:ℤ)+1 by omega) up 2]

private lemma slope {n b c : ℕ} {A B y u : ℚ} (ha : 0 < A) (hb : 0 < B)
    (hm : 0 < b+c) (hs : (b+c)^2 ≤ 4*n)
    (e₁ : (n:ℚ)*(B-y) = b*A) (e₂ : (n:ℚ)*(u-A) = c*B) :
    A*u ≠ B*y := by
  intro h
  have hh : (n:ℚ)*(B^2-A^2) = ((b:ℚ)+c)*A*B := by
    linear_combination B*e₁+A*e₂-(n:ℚ)*h
  apply gap hm hs ((n:ℚ)*(B^2+A^2)/(A*B))
  push_cast
  field_simp
  linear_combination -((n:ℚ)*(B^2-A^2)+((b:ℚ)+c)*A*B)*hh

private lemma floor_rule {t : ℚ} {k : ℤ} (h : 4*|t-k| < 1) :
    ⌊t+1/2⌋ = k := by
  have p := abs_lt.mp (show |t-k| < 1/4 by linarith)
  exact Int.floor_eq_iff.mpr ⟨by linarith, by linarith⟩

private lemma solve {n a b c d : ℕ} {x y A B u v : ℚ} {h : ℤ}
    (hn : 0 < n) (hb : 0 < b) (hc : 0 < c) (hs : (b+c)^2 ≤ 4*n)
    (hA : 0 < A) (hB : 0 < B)
    (ea : (n:ℚ)*(A-x) = a*y) (eb : (n:ℚ)*(B-y) = b*A)
    (ec : (n:ℚ)*(u-A) = c*B) (ed : (n:ℚ)*(v-B) = d*u)
    (hr : 4*|(n:ℚ)*(B/A-1)-((b:ℤ)-((a:ℤ)-h):ℤ)| < 1) :
    decode n x y u v h (a+c) (b+d) = ((a:ℚ),(b:ℚ),(c:ℚ),(d:ℚ)) := by
  let T := (n:ℚ)*(u-x)-((a+c:ℕ):ℚ)*y
  let R := ((b+d:ℕ):ℚ)*u-(n:ℚ)*(v-y)
  have et : T = (b:ℚ)*c*A/(n:ℚ) := by
    apply (eq_div_iff (by positivity : (n:ℚ) ≠ 0)).mpr
    dsimp [T]
    push_cast
    linear_combination (n:ℚ)*ea+(c:ℚ)*eb+(n:ℚ)*ec
  have er : R = (b:ℚ)*c*B/(n:ℚ) := by
    apply (eq_div_iff (by positivity : (n:ℚ) ≠ 0)).mpr
    dsimp [R]
    push_cast
    linear_combination -(n:ℚ)*ed+(b:ℚ)*ec-(n:ℚ)*eb
  have rat : R/T=B/A := by rw [et,er]; field_simp
  have ne : T*u-R*y ≠ 0 := by
    rw [et,er,show (b:ℚ)*c*A/(n:ℚ)*u-(b:ℚ)*c*B/(n:ℚ)*y =
      (b:ℚ)*c/n*(A*u-B*y) by ring]
    exact mul_ne_zero (by positivity) (sub_ne_zero.mpr (slope hA hB (by omega) hs eb ec))
  have line : T*u*b+R*y*c = (n:ℚ)*(R*u-T*y) := by
    have l : A*u*b+B*y*c = (n:ℚ)*(B*u-A*y) := by
      linear_combination -u*eb-y*ec
    rw [et,er]
    linear_combination ((b:ℚ)*c/n)*l
  have count : (⌊(n:ℚ)*(R/T-1)+1/2⌋:ℤ) - (h:ℚ) + ((a+c:ℕ):ℚ) = (b:ℚ)+c := by
    rw [rat,floor_rule hr]
    push_cast
    ring
  have key : ((n:ℚ)*(R*u-T*y)-R*y*((b:ℚ)+c))/(T*u-R*y) = b := by
    apply (div_eq_iff ne).mpr
    linarith only [line]
  unfold decode
  dsimp only
  rw [count,key]
  push_cast
  congr 1
  · ring
  · exact Prod.ext rfl (Prod.ext (by dsimp; ring) (by dsimp; ring))

end Boomerang.Bridge
namespace Boomerang.Bridge
open Projection

private lemma step {n : ℕ} (hn : 0 < n) (r : ℕ) (t : List ℕ) :
    (n:ℚ)*((shear n (r::t)).1-(shear n t).2) = r*(shear n t).1 := by
  change (n:ℚ)*((shear n t).2 + r/(n:ℚ)*(shear n t).1-(shear n t).2) = _
  rw [add_sub_cancel_left]
  field_simp

/-- If the two boundary vectors, initial imbalance and the pair of
    parity sums of four consecutive runs are known, all four runs are
    determined. The list is stored in reverse chronological order. -/
theorem recover {n s a b c d : ℕ} (ls rs : List ℕ)
    (hb : 0 < b) (hc : 0 < c) (hs : s^2 < n)
    (h₁ : (totals (ls++d::c::b::a::rs)).1 = s)
    (h₂ : (totals (ls++d::c::b::a::rs)).2 = s)
    (ret : value n (ls++d::c::b::a::rs) = 1) :
    let w := shear n rs
    let z := shear n (d::c::b::a::rs)
    decode n w.2 w.1 z.2 z.1 (imbalance rs) (a+c) (b+d) =
      ((a:ℚ),(b:ℚ),(c:ℚ),(d:ℚ)) := by
  have hn : 0 < n := by omega
  have ht := total_sum (ls++d::c::b::a::rs)
  rw [h₁,h₂,List.sum_append] at ht
  simp only [List.sum_cons] at ht
  have size : (b+c)^2 ≤ 4*n := by
    nlinarith only [pow_le_pow_left₀ (Nat.zero_le _) (show b+c ≤ 2*s by omega) 2, hs]
  have k := Rounding.prefix_bound hn (ls++[d,c]) (b::a::rs)
    (s:=s) (by simpa only [List.append_assoc,List.cons_append,List.nil_append] using h₁)
    (by simpa only [List.append_assoc,List.cons_append,List.nil_append] using h₂)
    (by simpa only [List.append_assoc,List.cons_append,List.nil_append] using ret)
  have round := Rounding.quarter_arith hs k.1
  obtain ⟨he,hB,hA,_⟩ := shear_spec n hn (b::a::rs)
  rw [he,imbalance_cons,imbalance_cons] at round
  apply solve hn hb hc size (lt_of_lt_of_le zero_lt_one hA) (lt_of_lt_of_le zero_lt_one hB)
  · exact step hn a rs
  · exact step hn b (a::rs)
  · exact step hn c (b::a::rs)
  · exact step hn d (c::b::a::rs)
  · exact round

#print decode
#print recover
#print axioms recover
end Boomerang.Bridge

namespace Boomerang.CentralPair
open Projection
variable {p e q : ℕ}

lemma flatten {D : ℕ} (t : ℤ) (a : List ℕ) (ha : a ≠ [])
    (large : ∀ r ∈ a, D ≤ den q r) (v : Vec) :
    col (proj q D t) a v = (v.1,0) := by
  induction a with
  | nil => contradiction
  | cons i a ih =>
    have hf : proj q D t i = (1,0) := by simp [proj,not_lt.mpr (large i (by simp))]
    change act (proj q D t i) (col (proj q D t) a v) = _
    by_cases he : a = []
    · simp [hf,he,act,col]
    · rw [ih he (fun j hj => large j (by simp [hj]))]
      simp [hf,act]

/-- On an interior pair q,q, the smallest reduced denominator in the
    remaining list divides the top left coefficient of the pair. -/
theorem tail_divisor {T : ℕ} (hp : p.Prime) (hq : q = p^e) (hT : 0 < T)
    (a b : List ℕ) (ha : a ≠ []) (hb : b ≠ [])
    (pos : ∀ r ∈ a ++ q::q::b, 0 < r)
    (ret : value (q*T) (a ++ q::q::b) = 1) :
    ∃ r ∈ a ++ b, den q r ∣ Nat.gcd q (T^2+1) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hne : (a++b).toFinset.Nonempty := by
    obtain ⟨i,z,rfl⟩ := List.exists_cons_of_ne_nil ha
    exact ⟨i,by simp⟩
  obtain ⟨r,hr,hmin⟩ := Finset.exists_min_image (a++b).toFinset (den q) hne
  refine ⟨r,by simpa using hr,Nat.dvd_gcd (den_dvd _ _) ?_⟩
  by_cases hd : den q r = 1
  · rw [hd]; exact one_dvd _
  have h1 : 1 < den q r := by have := den_pos hq0 r; omega
  have hh : proj q (den q r) T q = (1,(T:ℤ)) := by
    have hu : den q q = 1 := by simp [den,Nat.div_self hq0]
    simp [proj,Projection.norm,hu,h1,num,Nat.div_self hq0]
  have hl := flatten (q := q) (D := den q r) (T:ℤ) a ha
    (fun i hi => hmin i (by simp [hi]))
  have hx := flatten (q := q) (D := den q r) (T:ℤ) b hb
    (fun i hi => hmin i (by simp [hi])) (1,1)
  have hh' := reduce_difference hp hq (den_dvd q r) (Int.ModEq.refl (T:ℤ)) hT _ pos ret
  rw [show col (proj q (den q r) T) (a++q::q::b) (1,1) =
    col (proj q (den q r) T) a (col (proj q (den q r) T) (q::q::b) (1,1)) by
      simp [col,List.foldr_append],hl] at hh'
  simp only [col,List.foldr_cons] at hx hh'
  rw [hx,hh] at hh'
  have ht : (den q r : ℤ) ∣ (T:ℤ)^2 + 1 := by
    simpa [act,dot,pow_two,add_comm] using hh'
  exact_mod_cast ht

/-- A prime power needs an additional run whose size is controlled
    by the residue of the cofactor. -/
theorem lower {T : ℕ} (hp : p.Prime) (he : 0 < e) (hq : q = p^e) (hT : 0 < T)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2)
    (sz : (totals rs).1^2+(totals rs).1 < q*T)
    (ret : value (q*T) rs = 1) :
    q + q / Nat.gcd q (T^2+1) ≤ (totals rs).1 := by
  by_cases h : (totals rs).1 < 2*q
  · obtain ⟨a,b,ha,hb,rfl⟩ := central hp hq he hT rs ne pos bal h sz ret
    obtain ⟨r,hr,hd⟩ := tail_divisor hp hq hT a.reverse b (by simpa using ha) hb pos ret
    have hr0 : 0 < r := pos r (by simp only [List.mem_append,List.mem_cons] at hr ⊢; tauto)
    have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
    have hg := Nat.gcd_pos_of_pos_left (T^2+1) hq0
    have hm : q/Nat.gcd q (T^2+1) ≤ r := by
      apply Nat.div_le_of_le_mul
      have hc : den q r ≤ Nat.gcd q (T^2+1) := Nat.le_of_dvd hg hd
      calc
        q ≤ q*num q r := Nat.le_mul_of_pos_right _ (num_pos hr0 q)
        _ = r*den q r := num_den q r
        _ ≤ r*Nat.gcd q (T^2+1) := Nat.mul_le_mul_left r hc
        _ = _ := Nat.mul_comm _ _
    rw [Five.totals_append,totals_cons,totals_cons] at bal ⊢
    have hra : r ≤ (totals a.reverse).1 ∨ r ≤ (totals a.reverse).2 ∨
        r ≤ (totals b).1 ∨ r ≤ (totals b).2 := by
      by_contra! hh
      rcases List.mem_append.mp hr with h1|h1
      · have := run_lt (m := 1) (q := r) a.reverse (by simp;omega) r h1
        omega
      · have := run_lt (m := 1) (q := r) b (by simp;omega) r h1
        omega
    split at bal <;> simp_all only [ite_true,ite_false] <;> omega
  · have := Nat.div_le_self q (Nat.gcd q (T^2+1))
    omega

#print central
#print axioms central
#print tail_divisor
#print axioms tail_divisor
#print lower
#print axioms lower
end Boomerang.CentralPair

namespace Boomerang.TraceBounds
open Projection

lemma raw_steps {u v w : ℝ} (hu : 0 < u) (hv : u ≤ v) (hw : v ≤ w) :
    step u w ≤ step u v + step v w := by
  have v0 := hu.trans_le hv
  have w0 := v0.trans_le hw
  have a : 0 ≤ step u v := div_nonneg (by linarith) (by linarith)
  have b : 0 ≤ step v w := div_nonneg (by linarith) (by linarith)
  have e : step u w = (step u v+step v w)/(1+step u v*step v w) := by
    apply (eq_div_iff (show 1+step u v*step v w ≠ 0 by positivity)).mpr
    unfold step
    field_simp
    ring
  rw [e]
  exact div_le_self (by positivity) (le_add_of_nonneg_right (by positivity))

lemma pay_cubic {u v r : ℝ} (hu : 0 < u) (hv : u ≤ v)
    (h : v^2-u^2 ≤ r*u*v) : 4*(step u v+(step u v)^3) ≤ r := by
  have v0 := hu.trans_le hv
  have hn : 0 ≤ v-u := by linarith
  unfold step
  field_simp
  apply le_of_mul_le_mul_left _ (show 0 < u*v by positivity)
  linear_combination (v+u)^3*h + pow_nonneg hn 5

lemma step_cost {x y r c : ℝ} (hx : 0 < x) (hy : 0 < y) (hr : 0 ≤ r) (hc : 0 ≤ c) :
    let z := step (radial x y) (radial (x+r*y) y)
    4*phi z+24*c^2*z ≤ 3*r+16*c^3 := by
  set u := radial x y
  set v := radial (x+r*y) y
  have hu : 0 < u := radial_pos hx
  have hv : u ≤ v := (radial_step hx hy hr).1
  have u2 : u^2=(x^2+y^2)/2 := Real.sq_sqrt (by positivity)
  have v2 : v^2=((x+r*y)^2+y^2)/2 := Real.sq_sqrt (by positivity)
  have sq : (v^2-u^2)^2 ≤ (r*u*v)^2 := by
    rw [mul_pow,mul_pow,u2,v2]
    linear_combination (1/4:ℝ) * sq_nonneg (r*(x*(x+r*y)-y^2))
  have d : v^2-u^2 ≤ r*u*v := by
    have v0 := hu.trans_le hv
    nlinarith only [sq,show 0 ≤ r*u*v by positivity,sq_nonneg (v^2-u^2-r*u*v)]
  have a : 0 ≤ step u v := div_nonneg (by linarith) (by linarith)
  have b : 0 ≤ (step u v-c)^2*(step u v+2*c) := by positivity
  dsimp only [phi]
  linear_combination 3*pay_cubic hu hv d + 8*b

lemma tangent_progress {n : ℕ} (hn : 0 < n) (rs : List ℕ) {c : ℝ} (hc : 0 ≤ c) :
    let x := ((shear n rs).1:ℝ)
    let y := ((shear n rs).2:ℝ)
    let z := step 1 (radial x y)
    (n:ℝ)*(4*phi z+24*c^2*z) ≤
      3*((totals rs).1+(totals rs).2:ℝ)+16*n*rs.length*c^3 := by
  induction rs with
  | nil => norm_num [shear,totals,radial,phi,step]
  | cons r rs ih =>
    obtain ⟨hx,hy,hr,_⟩ := progress hn rs
    have hq : 0 ≤ (r:ℝ)/n := by positivity
    have he := (radial_step hy hx hq).1
    have hcost := step_cost hy hx hq hc
    have hs : radial ((shear n rs).2:ℝ) (shear n rs).1 =
        radial ((shear n rs).1:ℝ) (shear n rs).2 := by
      unfold radial
      rw [add_comm]
    rw [hs] at he hcost
    have hj := steps (by norm_num) hr he
    have hl := raw_steps (by norm_num) hr he
    have hN : 0 < (n:ℝ) := by positivity
    have hc0 : (n:ℝ)*(r/(n:ℝ))=r := by field_simp
    have heq : shear n (r::rs) =
        ((shear n rs).2+r/(n:ℚ)*(shear n rs).1,(shear n rs).1) := rfl
    have ts : totals (r::rs) = ((totals rs).2+r,(totals rs).1) := rfl
    simp only [heq,ts,Rat.cast_add,Rat.cast_mul,Rat.cast_div,Rat.cast_natCast,Nat.cast_add,
      List.length_cons,Nat.cast_one]
    linarith only [ih,mul_le_mul_of_nonneg_left hcost hN.le,
      mul_le_mul_of_nonneg_left hj hN.le,
      mul_le_mul_of_nonneg_left hl (show 0 ≤ (n:ℝ)*c^2 by positivity),hc0]

theorem length_growth {n s : ℕ} (hn : 0 < n) (rs : List ℕ)
    (hk : 0 < rs.length) (ht : totals rs = (s,s)) {L : ℚ} (hz : shear n rs = (L,L)) :
    let q := (L-1)/(L+1)
    let k := (rs.length:ℚ)
    2*n*(k^2*(3*q+q^3)+2*q^3) ≤ 3*s*k^2 := by
  have a := progress hn rs
  rw [ht,hz] at a
  obtain ⟨hp,_,hr,_⟩ := a
  have H : radial L L = L := by
    unfold radial
    rw [show (((L:ℝ)^2+L^2)/2) = (L:ℝ)^2 by ring,Real.sqrt_sq hp.le]
  rw [H] at hr
  have hk0 : 0 < (rs.length:ℝ) := by positivity
  have hq : 0 ≤ step 1 L := div_nonneg (sub_nonneg.mpr hr) (by positivity)
  have h := tangent_progress hn rs (div_nonneg hq hk0.le)
  simp only [ht,hz,H] at h
  have hh : 2*n*((rs.length:ℝ)^2*phi (step 1 L)+2*(step 1 L)^3)
      ≤ 3*s*(rs.length:ℝ)^2 := by
    field_simp at h
    linarith only [h]
  unfold phi step at hh
  dsimp only
  exact_mod_cast hh

end Boomerang.TraceBounds

#print Boomerang.TraceBounds.length_growth
#print axioms Boomerang.TraceBounds.length_growth


namespace Boomerang.Projection
variable {p q m e T : ℕ}

lemma cost_span (hq : 0 < q) (hm : 0 < m) (ls : List ℕ) (D : ℕ) :
    (ls.map (cost q D m)).prod ≤ (2*m)^ls.length * (ls.map (den q)).prod := by
  refine (List.prod_le_prod (fun i _ => cost_le hq hm D i)).trans (le_of_eq ?_)
  induction ls with
  | nil => simp
  | cons a ls ih =>
    simp only [List.map_cons,List.prod_cons,List.length_cons,pow_succ,ih,weight]
    ring

lemma peel_max (m : ℕ) (ls : List ℕ) (ne : ls ≠ [])
    (ok : ∀ r ∈ ls, den q r ≤ (ls.map (cost q (den q r) m)).prod) :
    ∃ r ∈ ls, ∃ tail : List ℕ, ls.length = tail.length + 1 ∧
      (ls.map (den q)).prod = den q r * (tail.map (den q)).prod ∧
      den q r ≤ (tail.map (cost q (den q r) m)).prod ∧
      ∀ i ∈ tail, den q i ≤ (tail.map (cost q (den q i) m)).prod := by
  obtain ⟨r,hr,hmax⟩ := Finset.exists_max_image ls.toFinset (den q) (by simpa using ne)
  obtain ⟨a,b,hab⟩ := List.append_of_mem (List.mem_toFinset.mp hr)
  rw [hab] at ok hmax ⊢
  have hh (i : ℕ) (hi : i ∈ a ++ r::b) :
      den q i ≤ ((a++b).map (cost q (den q i) m)).prod := by
    have hl : cost q (den q i) m r = 1 := by
      have hx := hmax i (List.mem_toFinset.mpr hi)
      simp [cost,not_lt.mpr hx]
    simpa only [List.map_append,List.map_cons,List.prod_append,List.prod_cons,hl,one_mul]
      using ok i hi
  refine ⟨r,by simp,a++b,by simp; omega,?_,hh r (by simp),?_⟩
  · simp only [List.map_append,List.map_cons,List.prod_append,List.prod_cons]
    ring
  · intro i hi
    exact hh i (by simp at hi ⊢; tauto)

/-- A prefix product bound computed by successive divisor constraints. -/
lemma caps_prod (hq : 0 < q) (hm : 0 < m) (C : ℕ → ℕ) (one : 1 ≤ C 0)
    (ls : List ℕ) (ok : ∀ r ∈ ls, den q r ≤ (ls.map (cost q (den q r) m)).prod)
    (advance : ∀ i < ls.length, ∀ d, d ∣ q → d ≤ (2*m)^i*C i → d*C i ≤ C (i+1)) :
    (ls.map (den q)).prod ≤ C ls.length := by
  by_cases ne : ls = []
  · simpa [ne] using one
  obtain ⟨r,_,tail,len,eq,hr,ht⟩ := peel_max m ls ne ok
  have ih := caps_prod hq hm C one tail ht (fun i hi => advance i (by omega))
  have bound := hr.trans ((cost_span hq hm tail _).trans (Nat.mul_le_mul_left _ ih))
  rw [eq,len]
  exact (Nat.mul_le_mul_left _ ih).trans
    (advance tail.length (by omega) _ (den_dvd q r) bound)
termination_by ls.length
decreasing_by omega

/-- Balance improves the last denominator bound by one full step. -/
theorem balanced_caps (hp : p.Prime) (hq : q = p^e) (hm : 0 < m)
    (C : ℕ → ℕ) (mono : Monotone C) (one : 1 ≤ C 0) (H : ℕ) (base : 1 ≤ H)
    (rs : List ℕ) (ne : rs ≠ []) (bal : (totals rs).1 = (totals rs).2)
    (h : ∀ i ∈ rs, den q i ≤ (rs.map (cost q (den q i) m)).prod)
    (advance : ∀ i < rs.length-1, ∀ d, d ∣ q → d ≤ (2*m)^i*C i → d*C i ≤ C (i+1))
    (last : ∀ d, d ∣ q → d ≤ (2*m)^(rs.length-2)*C (rs.length-2) → d ≤ H) :
    (rs.map (den q)).prod ≤ H*C (rs.length-1) := by
  have hq0 := show 0 < q from hq.symm ▸ pow_pos hp.pos e
  obtain ⟨r,hr,tail,len,eq,_,ht⟩ := peel_max m rs ne h
  have ih := caps_prod hq0 hm C one tail ht (fun i hi => advance i (by omega))
  have tail_len : tail.length = rs.length-1 := by omega
  rw [tail_len] at ih
  rw [eq]
  refine Nat.mul_le_mul ?_ ih
  by_cases hr' : den q r ≤ 1
  · exact hr'.trans base
  obtain ⟨d,hd,rel⟩ := lower_iff hp hq r (by omega)
  let ls := rs.filter (fun i => den d i == 1)
  have hlen : ls.length ≤ rs.length-2 := by
    rcases heavy_cases hd rs with ⟨_,_,ha⟩|⟨_,hi⟩|hi
    · exact (lt_irrefl _ ((rel r).mpr (ha r hr))).elim
    · exact (hi (by simp [imbalance,bal])).elim
    · change ls.length+2 ≤ rs.length at hi
      omega
  have low : ∀ i ∈ ls, den q i ≤ (ls.map (cost q (den q i) m)).prod := by
    intro i hi
    obtain ⟨a,b⟩ := List.mem_filter.mp hi
    have hh := h i a
    rw [lower_costs rel rs _ ((rel i).mpr (beq_iff_eq.mp b)).le] at hh
    exact hh
  have h' := h r hr
  rw [lower_costs rel rs _ le_rfl] at h'
  apply last _ (den_dvd q r)
  exact h'.trans ((cost_span hq0 hm ls _).trans
    (Nat.mul_le_mul (Nat.pow_le_pow_right (by positivity) hlen)
      ((caps_prod hq0 hm C one ls low (fun i hi => advance i (by omega))).trans (mono hlen))))

end Boomerang.Projection

#print Boomerang.Projection.balanced_caps
#print axioms Boomerang.Projection.balanced_caps


namespace Boomerang.Projection

lemma am_three (x y z : ℕ) : 27*x*y*z ≤ (x+y+z)^3 := by
  have h : 27*(x:ℤ)*y*z ≤ (x+y+z)^3 := by
    apply le_of_mul_le_mul_left _ (show (0:ℤ)<4 by decide)
    have ha : 0 ≤ ((x:ℤ)+y-2*z)^2*(4*(x+y)+z) := by positivity
    have hb : 0 ≤ (z:ℤ)*((x:ℤ)-y)^2 := by positivity
    linear_combination ha + 27*hb
  exact_mod_cast h

lemma am_two (x y : ℕ) : 4*x*y ≤ (x+y)^2 := by
  have h : 4*(x:ℤ)*y ≤ (x+y)^2 := by nlinarith [sq_nonneg ((x:ℤ)-y)]
  exact_mod_cast h

variable {p q e m T : ℕ}

/-- Five positive runs: an explicit upper bound for the cofactor T=N/q. -/
theorem five_product (hq : 0 < q) (hT : 0 < T) (a b c d f : ℕ)
    (pos : ∀ r ∈ [a,b,c,d,f], 0 < r)
    (hx : a+c+f < m*q) (hy : b+d < m*q)
    (ret : [a,b,c,d,f].foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    108*T < m^5*([a,b,c,d,f].map (den q)).prod := by
  let ls := [a,b,c,d,f]
  have hqN : 0 < (ls.map (num q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
    exact num_pos (pos j hj) _
  have hqD : 0 < (ls.map (den q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hi
    exact den_pos hq j
  have h1 := Nat.le_of_dvd hqN (numerator_product hq hT ls pos (by simp [ls]) ret)
  have h2 : 108*(a*b*c*d*f)<(m*q)^5 := by
    calc
      _ = (27*a*c*f)*(4*b*d) := by ring
      _ ≤ (a+c+f)^3*(b+d)^2 := Nat.mul_le_mul (am_three a c f) (am_two b d)
      _ < (m*q)^3*(m*q)^2 := Nat.mul_lt_mul_of_lt_of_lt
            (Nat.pow_lt_pow_left hx (by decide)) (Nat.pow_lt_pow_left hy (by decide))
      _ = _ := by ring
  have cross : q^5*(ls.map (num q)).prod = (a*b*c*d*f)*(ls.map (den q)).prod := by
    simp only [ls,List.map_cons,List.map_nil,List.prod_cons,List.prod_nil]
    calc
      _ = (q*num q a)*(q*num q b)*(q*num q c)*(q*num q d)*(q*num q f) := by ring
      _ = _ := by simp only [num_den]; ring
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ q^5 from Nat.zero_le _)
  calc
    q^5*(108*T) ≤ q^5*(108*(ls.map (num q)).prod) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h1)
    _ = 108*(q^5*(ls.map (num q)).prod) := by ring
    _ = 108*(a*b*c*d*f)*(ls.map (den q)).prod := by rw [cross]; ring
    _ < (m*q)^5*(ls.map (den q)).prod := Nat.mul_lt_mul_of_pos_right h2 hqD
    _ = _ := by change _ = q^5*(m^5*(ls.map (den q)).prod); ring

end Boomerang.Projection

#print Boomerang.Projection.five_product
#print axioms Boomerang.Projection.five_product

namespace Boomerang.Projection

variable {p q e m R : ℕ}

theorem five_cutoff (hp : p.Prime) (hq : q = p^e) (hm : 0 < m) (hr : 0 < R)
    (ht : ((m*R:ℕ):ℤ) ≡ m [ZMOD q] ∨ ((m*R:ℕ):ℤ) ≡ -(m:ℤ) [ZMOD q])
    (c d h : ℕ) (hc : 1 ≤ c) (hd : 1 ≤ d) (hh : 1 ≤ h)
    (cut1 : ∀ u, u ∣ q → u ≤ 2*m → u ≤ c)
    (cut2 : ∀ u, u ∣ q → u ≤ (2*m)^2*c → u ≤ d)
    (cut3 : ∀ u, u ∣ q → u ≤ (2*m)^3*(c*d) → u ≤ h)
    (rs : List ℕ) (length : rs.length = 5) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (small : (totals rs).1 < m*q)
    (ret : Boomerang.value (q*(m*R)) rs = 1) :
    108*R < m^4*c*d*h^2 := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hT : 0 < m*R := Nat.mul_pos hm hr
  have small' : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have ne : rs ≠ [] := by intro H; simp [H] at length
  have test : ∀ i ∈ rs, den q i ≤ (rs.map (cost q (den q i) m)).prod := by
    intro i hi
    exact threshold hp hq hm hT ht rs pos small' ret (den_dvd q i) ⟨i,hi,le_rfl⟩
  let C : ℕ → ℕ := fun i =>
    if i ≤ 1 then 1 else if i = 2 then c else if i = 3 then c*d else c*d*h
  have cd : c ≤ c*d := by simpa using Nat.mul_le_mul_left c hd
  have ch : c*d ≤ c*d*h := by simpa using Nat.mul_le_mul_left (c*d) hh
  have mono : Monotone C := by
    apply monotone_nat_of_le_succ
    intro i
    by_cases hi : i ≤ 3
    · interval_cases i <;> norm_num [C] <;> omega
    · simp only [C,ite_eq_right (by omega : ¬ i ≤ 1),ite_eq_right (by omega : ¬ i = 2),
        ite_eq_right (by omega : ¬ i = 3),ite_eq_right (by omega : ¬ i+1 ≤ 1),
        ite_eq_right (by omega : ¬ i+1 = 2),ite_eq_right (by omega : ¬ i+1 = 3),le_refl]
  have grow : ∀ i < rs.length-1, ∀ u, u ∣ q → u ≤ (2*m)^i*C i → u*C i ≤ C (i+1) := by
    rw [length]
    intro i hi u hu hb
    have : i ≤ 3 := by omega
    interval_cases i
    · simpa [C] using hb
    · simpa [C] using cut1 u hu (by simpa [C] using hb)
    · have hx := cut2 u hu (by simpa [C] using hb)
      change u*c ≤ c*d
      rw [mul_comm u]
      exact Nat.mul_le_mul_left c hx
    · have hx := cut3 u hu (by simpa [C] using hb)
      change u*(c*d) ≤ c*d*h
      rw [mul_comm u]
      exact Nat.mul_le_mul_left (c*d) hx
  have cap := balanced_caps hp hq hm C mono (by simp [C]) h hh rs ne bal test grow
    (by rw [length]; exact cut3)
  rw [length] at cap
  change _ ≤ h*(c*d*h) at cap
  have bound : 108*(m*R) < m^5*(rs.map (den q)).prod := by
    match rs with
    | [a,b,x,y,z] =>
      apply five_product hq0 hT a b x y z pos _ _ ret
      · simp only [totals,List.foldr_cons,List.foldr_nil] at small'
        omega
      · simp only [totals,List.foldr_cons,List.foldr_nil] at small'
        omega
    | [] | [_] | [_,_] | [_,_,_] | [_,_,_,_] | _::_::_::_::_::_::_ => simp at length
  apply lt_of_mul_lt_mul_left _ hm.le
  calc
    m*(108*R) = 108*(m*R) := by ring
    _ < m^5*(rs.map (den q)).prod := bound
    _ ≤ m^5*(h*(c*d*h)) := Nat.mul_le_mul_left _ cap
    _ = _ := by ring

end Boomerang.Projection

#print Boomerang.Projection.five_cutoff
#print axioms Boomerang.Projection.five_cutoff



namespace Boomerang.Projection

/-- Two coordinates after n unit high digits, with parameter m. -/
def units (m : ℕ) : ℕ → ℕ × ℕ
  | 0 => (1,1)
  | n+1 => let u := units m n
           (u.1 + m*u.2,m*u.1)

variable {p q e m T : ℕ}

lemma unit_order (hm : 0 < m) (n : ℕ) :
    (units m n).2 ≤ (units m n).1 ∧ m*(units m n).2 ≥ (m-1)*(units m n).1 := by
  induction n with
  | zero => simp [units]
  | succ n ih =>
    obtain ⟨h1,h2⟩ := ih
    simp only [units]
    constructor
    · rw [show m*(units m n).1 = (m-1)*(units m n).1 + (units m n).1 by
        rw [← Nat.succ_mul, show (m-1).succ=m by omega]]
      omega
    · -- In the second inequality the simple order alone suffices.
      calc
        _ ≥ (m-1)*((units m n).1 + m*(units m n).1) := by
          have eq : (m-1)*(m+1)+1=m*m := by
            obtain ⟨i, rfl⟩ := Nat.exists_eq_succ_of_ne_zero hm.ne'
            simp only [Nat.succ_sub_one,Nat.succ_eq_add_one]
            ring
          nlinarith [congrArg (fun z => z*(units m n).1) eq]
        _ ≥ _ := Nat.mul_le_mul_left _ (Nat.add_le_add_left (Nat.mul_le_mul_left m h1) _)

lemma unit_mono (hm : 0 < m) : Monotone (units m) := by
  apply monotone_nat_of_le_succ
  intro n
  rw [units]
  refine Prod.mk_le_mk.mpr ⟨Nat.le_add_right _ _,?_⟩
  exact (unit_order hm n).1.trans (Nat.le_mul_of_pos_left _ hm)

/-- Splitting a digit j into j unit digits gives coordinatewise upper bounds. -/
lemma split_digit (hm : 0 < m) (i j : ℕ) (hj : 0 < j) :
    j*(units m i).1 + m*(units m i).2 ≤ (units m (i+j)).1 ∧
    m*(units m i).1 ≤ (units m (i+j)).2 := by
  induction j, hj using Nat.le_induction with
  | base => simp [units]
  | succ j hj ih =>
    rw [← Nat.add_assoc,units,Nat.succ_mul]
    obtain ⟨ha,hb⟩ := ih
    have hc := (Nat.le_mul_of_pos_left (units m i).1 hm).trans hb
    have hd := Nat.le_mul_of_pos_left (units m (i+j)).2 hm
    have he := Nat.le_mul_of_pos_left (units m i).1 hj
    exact ⟨by omega, Nat.mul_le_mul_left m (by omega)⟩

lemma unit_digit (hp : p.Prime) (hq : q=p^e) {r : ℕ} (h : den q r < p) :
    den q r = 1 ∧ r / q = num q r := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hd : den q r = 1 := by
    obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hp).mp (show den q r ∣ p^e from hq ▸ den_dvd q r)
    cases i with
    | zero => simpa using hi
    | succ i =>
      have hv : p ∣ den q r := by rw [hi,pow_succ]; exact dvd_mul_left _ _
      exact (not_le.mpr h (Nat.le_of_dvd (den_pos hq0 r) hv)).elim
  have hx := num_den q r
  rw [hd,mul_one] at hx
  exact ⟨hd,by conv_lhs => rw [← hx,Nat.mul_div_cancel_left _ hq0]⟩

def budget (q : ℕ) (rs : List ℕ) := (totals rs).1 / q + (totals rs).2 / q

lemma budget_cons (q r : ℕ) (rs : List ℕ) :
    budget q rs + r/q ≤ budget q (r::rs) := by
  have h : (totals rs).2 / q + r / q ≤ ((totals rs).2 + r) / q := Nat.div_add_div_le_add_div
  simp only [budget,totals_cons]
  omega

lemma unit_col (hp : p.Prime) (hq : q=p^e) (hm : 0 < m) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r) :
    let v := col (proj q p m) rs (1,1)
    v.1 ≤ ((units m (budget q rs)).1:ℤ) ∧ v.2 ≤ ((units m (budget q rs)).2:ℤ) := by
  induction rs with
  | nil => simp [budget,totals,units,col]
  | cons r rs ih =>
    let v := col (proj q p m) rs (1,1)
    let i := budget q rs
    have h := ih (fun x hx => pos x (List.mem_cons_of_mem _ hx))
    change v.1 ≤ ((units m i).1:ℤ) ∧ v.2 ≤ ((units m i).2:ℤ) at h
    change (act (proj q p m r) v).1 ≤ _ ∧ (act (proj q p m r) v).2 ≤ _
    by_cases hd : den q r < p
    · obtain ⟨hd',eq⟩ := unit_digit hp hq hd
      have hr := num_pos (pos r (by simp)) q
      have b := budget_cons q r rs
      rw [eq] at b
      have bound := unit_mono hm b
      obtain ⟨hs,ht⟩ := split_digit hm i _ hr
      have hs' := hs.trans bound.1
      have ht' := ht.trans bound.2
      simp only [proj,hd',ite_eq_left hp.one_lt,norm,Nat.cast_one,one_mul,act]
      exact ⟨(add_le_add (mul_le_mul_of_nonneg_left h.1 (Int.natCast_nonneg (num q r)))
          (mul_le_mul_of_nonneg_left h.2 (Int.natCast_nonneg m))).trans (by exact_mod_cast hs'),
        (mul_le_mul_of_nonneg_left h.1 (Int.natCast_nonneg m)).trans (by exact_mod_cast ht')⟩
    · have b : i ≤ budget q (r::rs) := (Nat.le_add_right _ _).trans (budget_cons q r rs)
      have bound := unit_mono hm b
      simp only [proj,ite_eq_right hd,act,one_mul,zero_mul,add_zero]
      exact ⟨h.1.trans (by exact_mod_cast bound.1),Nat.cast_nonneg _⟩

lemma all_units (hp : p.Prime) (hq : q=p^e) (hm : 0 < m) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r) (hi : ∀ r ∈ rs, den q r < p) :
    (rs.map (num q)).prod ≤ (units m (budget q rs)).1 := by
  induction rs with
  | nil => simp [budget,totals,units]
  | cons r rs ih =>
    have h := ih (fun x hx => pos x (List.mem_cons_of_mem _ hx))
                 (fun x hx => hi x (List.mem_cons_of_mem _ hx))
    have eq := (unit_digit hp hq (hi r (by simp))).2
    have hb := budget_cons q r rs
    rw [eq] at hb
    have hr := num_pos (pos r (by simp)) q
    have hu := split_digit hm (budget q rs) _ hr
    rw [List.map_cons,List.prod_cons]
    exact (Nat.mul_le_mul_left _ h).trans ((Nat.le_add_right _ _).trans
      (hu.1.trans (unit_mono hm hb).1))

lemma cap_projection (hp : p.Prime) (hq : q=p^e) (hm : 0 < m) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r) (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (hit : ∃ r ∈ rs, p ≤ den q r)
    (div : (p:ℤ) ∣ dot (1,-1) (col (proj q p m) rs (1,1))) :
    p ≤ (units m (2*(m-1))).1 := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hb : budget q rs ≤ 2*(m-1) := by
    have h1 := (Nat.div_lt_iff_lt_mul hq0).mpr small.1
    have h2 := (Nat.div_lt_iff_lt_mul hq0).mpr small.2
    unfold budget
    omega
  let v := col (proj q p m) rs (1,1)
  let C : ℤ := (units m (2*(m-1))).1
  obtain ⟨hx,hy,_,_,hw⟩ := proj_bounds hq0 hm p rs pos small
  change 0 < v.1 at hx
  change 0 ≤ v.2 at hy
  obtain ⟨u1,u2⟩ := unit_col hp hq hm rs pos
  have hu := unit_mono hm hb
  have hx' : v.1 ≤ C := u1.trans (by unfold C; exact_mod_cast hu.1)
  have hy' : v.2 ≤ C := u2.trans (by unfold C; exact_mod_cast hu.2.trans (unit_order hm _).1)
  have hne : v.1 ≠ v.2 := by
    intro he
    have h1 : ((totals rs).1:ℤ) < (m:ℤ)*q := by exact_mod_cast small.1
    have h2 : ((totals rs).2:ℤ) < (m:ℤ)*q := by exact_mod_cast small.2
    have hn : narrow q m (totals rs) v := hw hit
    unfold narrow at hn
    rw [← he] at hn
    rcases hn with h|h
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h1 hx)
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h2 hx)
  change (p:ℤ) ∣ dot (1,-1) v at div
  simp only [dot,one_mul,neg_one_mul,← sub_eq_add_neg] at div
  suffices (p:ℤ) ≤ C by unfold C at this; exact_mod_cast this
  rcases lt_or_gt_of_ne hne with h|h
  · have hn := Int.le_of_dvd (show 0 < v.2-v.1 by omega) (show (p:ℤ) ∣ v.2-v.1 by
      rw [← neg_sub, dvd_neg]; exact div)
    omega
  · have hn := Int.le_of_dvd (sub_pos.mpr h) div
    omega

theorem unit_bound (hp : p.Prime) (hq : q=p^e) (he : 0 < e)
    (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    min p T ≤ (units m (2*(m-1))).1 := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpd : p ∣ q := by rw [hq]; exact dvd_pow_self p he.ne'
  by_cases hit : ∃ r ∈ rs, p ≤ den q r
  · apply (min_le_left _ _).trans
    have hdiv : (p:ℤ) ∣ (q:ℤ) := by exact_mod_cast hpd
    rcases ht with ht|ht
    · exact cap_projection hp hq hm rs pos small hit
        (reduce_difference hp hq hpd (ht.of_dvd hdiv) hT rs pos ret)
    · have hd := reduce_difference hp hq hpd (ht.of_dvd hdiv) hT rs pos ret
      rw [neg_difference] at hd
      have hsmall : (totals rs.reverse).1 < m*q ∧ (totals rs.reverse).2 < m*q := by
        rw [totals_reverse]
        split
        · exact small.symm
        · exact small
      exact cap_projection hp hq hm rs.reverse (by simpa using pos) hsmall (by simpa using hit) hd
  · push Not at hit
    have hu : 0 < (rs.map (num q)).prod := by
      apply List.prod_pos
      intro i hi
      obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
      exact num_pos (pos j hj) _
    have hb : budget q rs ≤ 2*(m-1) := by
      have h1 := (Nat.div_lt_iff_lt_mul hq0).mpr small.1
      have h2 := (Nat.div_lt_iff_lt_mul hq0).mpr small.2
      unfold budget
      omega
    exact (min_le_right _ _).trans ((Nat.le_of_dvd hu
      (numerator_product hq0 hT rs pos ne ret)).trans
        ((all_units hp hq hm rs pos hit).trans (unit_mono hm hb).1))


theorem pronic_unit_bound {b : ℕ} (hb : 0 < b) (hp : p.Prime) (hq : q = p^e)
    (he : 0 < e) (hm : 2 ≤ m) (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < b ∧ (totals rs).2 < b)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(b*(b+1):ℕ)) 1 = 1) :
    p ≤ (units m (2*(m-1))).1 := by
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpq : p ≤ q := Nat.le_of_dvd hq0 (by rw [hq]; exact dvd_pow_self p he.ne')
  have hm0 : 0 < m := by omega
  have hpb : p ≤ b := by nlinarith [show b+1 ≥ m*q by omega]
  rcases form with hf | hf
  · have ht : (↑(m*(b+1)):ℤ) ≡ m [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    rw [show b*(b+1) = q*(m*(b+1)) by rw [← mul_assoc, mul_comm q, ← hf]] at ret
    have h := unit_bound hp hq he hm0 (by positivity) (Or.inl ht) rs ne pos hs ret
    rwa [min_eq_left (show p ≤ m*(b+1) by nlinarith)] at h
  · have ht : (↑(m*b):ℤ) ≡ -(m:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
    rw [show b*(b+1) = q*(m*b) by rw [hf]; ring] at ret
    have h := unit_bound hp hq he hm0 (by positivity) (Or.inr ht) rs ne pos hs ret
    rwa [min_eq_left (show p ≤ m*b by nlinarith)] at h

end Boomerang.Projection
namespace Boomerang
open Projection

theorem prime_power_units {b m p e : ℕ}
    (hb : 0 < b) (hm : 2 ≤ m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : (units m (2*(m-1))).1 < p) :
    a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos _ h1 h2 _ ret
  exact (not_le.mpr large) (pronic_unit_bound hb hp rfl he hm form rs ne pos ⟨h1,h2⟩ ret)

end Boomerang

#print Boomerang.Projection.units
#print Boomerang.Projection.unit_bound
#print axioms Boomerang.Projection.unit_bound
#print Boomerang.Projection.pronic_unit_bound
#print axioms Boomerang.Projection.pronic_unit_bound
#print Boomerang.prime_power_units
#print axioms Boomerang.prime_power_units


namespace Boomerang.Projection

/-- The integer weighted Young inequality, by consecutive differences. -/
lemma young_nat (n x y : ℕ) :
    (n+1)*x^n*y ≤ y^(n+1)+n*x^(n+1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have ih' : ((n:ℤ)+1)*(x:ℤ)^n*y ≤ (y:ℤ)^(n+1)+(n:ℤ)*x^(n+1) := by
      exact_mod_cast ih
    have aux : ((n:ℤ)+1+1)*(x:ℤ)^(n+1)*y ≤
        (y:ℤ)^(n+1+1)+((n:ℤ)+1)*x^(n+1+1) := by
      have sq : 0 ≤ ((n:ℤ)+1)*(x:ℤ)^n*((x:ℤ)-y)^2 := by positivity
      have h := mul_le_mul_of_nonneg_right ih' (Int.natCast_nonneg y)
      simp only [pow_succ] at h ⊢
      linear_combination h + sq
    exact_mod_cast aux

lemma am_step (n a b : ℕ) (hn : 0 < n) :
    (n+1)^(n+1)*a*b^n ≤ n^n*(a+b)^(n+1) := by
  have hy := young_nat n ((n+1)*b) (n*(a+b))
  simp only [mul_pow,pow_succ] at hy
  apply le_of_mul_le_mul_left _ hn
  rw [pow_succ,pow_succ (a+b)]
  linear_combination hy

lemma am_list (rs : List ℕ) : rs.length^rs.length*rs.prod ≤ rs.sum^rs.length := by
  induction rs with
  | nil => simp
  | cons a rs ih =>
    by_cases h : rs.length=0
    · have ht := List.length_eq_zero_iff.mp h
      simp [ht]
    simp only [List.length_cons,List.prod_cons,List.sum_cons]
    apply le_of_mul_le_mul_left _ (show 0 < rs.length^rs.length by positivity)
    calc
      _ = (rs.length+1)^(rs.length+1)*a*(rs.length^rs.length*rs.prod) := by ring
      _ ≤ (rs.length+1)^(rs.length+1)*a*rs.sum^rs.length := Nat.mul_le_mul_left _ ih
      _ ≤ _ := am_step _ _ _ (Nat.pos_of_ne_zero h)

lemma split_totals (rs : List ℕ) :
    ∃ u v : List ℕ, u.length = (rs.length+1)/2 ∧ v.length = rs.length/2 ∧
       u.sum = (totals rs).1 ∧ v.sum = (totals rs).2 ∧ rs.prod = u.prod*v.prod := by
  induction rs with
  | nil => exact ⟨[],[],by simp [totals]⟩
  | cons a rs ih =>
    obtain ⟨u,v,hu,hv,hs,ht,hp⟩ := ih
    refine ⟨a::v,u,by simp; omega,by simp; omega,?_,?_,?_⟩
    · simp [ht,add_comm]
    · simpa using hs
    · rw [List.prod_cons,hp,List.prod_cons]
      ring

def parityFactor (k : ℕ) :=
  ((k+1)/2)^((k+1)/2)*(k/2)^(k/2)

lemma parity_product (rs : List ℕ) (bal : (totals rs).1=(totals rs).2) :
    parityFactor rs.length * rs.prod ≤ (totals rs).1^rs.length := by
  obtain ⟨u,v,hu,hv,hs,ht,hp⟩ := split_totals rs
  have hb : v.sum = (totals rs).1 := ht.trans bal.symm
  calc
    _ = (u.length^u.length*u.prod)*(v.length^v.length*v.prod) := by
      rw [hu,hv,hp,parityFactor]
      ring
    _ ≤ u.sum^u.length*v.sum^v.length := Nat.mul_le_mul (am_list u) (am_list v)
    _ = _ := by rw [hs,hb,← pow_add,show u.length+v.length=rs.length by omega]

lemma num_prod_identity (q : ℕ) (rs : List ℕ) :
    q^rs.length*(rs.map (num q)).prod = rs.prod*(rs.map (den q)).prod := by
  induction rs with
  | nil => simp
  | cons a rs ih =>
    simp only [List.map_cons,List.prod_cons,List.length_cons,pow_succ]
    calc
      _ = (q*num q a)*(q^rs.length*(rs.map (num q)).prod) := by ring
      _ = _ := by rw [num_den,ih]; ring

variable {p q e m T : ℕ}

/-- A cutoff with separate parity means, valid for arbitrary positive length. -/
theorem parity_cutoff (hp : p.Prime) (hq : q=p^e) (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (bal : (totals rs).1 = (totals rs).2) (small : (totals rs).1 < m*q)
    (ret : Boomerang.value (q*T) rs = 1)
    (C : ℕ → ℕ) (mono : Monotone C) (one : 1 ≤ C 0) (H : ℕ) (base : 1 ≤ H)
    (advance : ∀ i < rs.length-1, ∀ d, d ∣ q → d ≤ (2*m)^i*C i → d*C i ≤ C (i+1))
    (last : ∀ d, d ∣ q → d ≤ (2*m)^(rs.length-2)*C (rs.length-2) → d ≤ H) :
    parityFactor rs.length*T < m^rs.length*(H*C (rs.length-1)) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have small' : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have bound : ∀ i ∈ rs, den q i ≤ (rs.map (cost q (den q i) m)).prod := by
    intro i hi
    exact threshold hp hq hm hT ht rs pos small' ret (den_dvd q i) ⟨i,hi,le_rfl⟩
  have hb := balanced_caps hp hq hm C mono one H base rs ne bal bound advance last
  have hn : 0 < (rs.map (num q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,hj,rfl⟩ := List.mem_map.mp hi
    exact num_pos (pos j hj) _
  have hd : 0 < (rs.map (den q)).prod := by
    apply List.prod_pos
    intro i hi
    obtain ⟨j,_,rfl⟩ := List.mem_map.mp hi
    exact den_pos hq0 j
  have h1 := Nat.le_of_dvd hn (numerator_product hq0 hT rs pos ne ret)
  have h2 := (parity_product rs bal).trans_lt
    (Nat.pow_lt_pow_left small (show rs.length ≠ 0 from fun h => ne (List.length_eq_zero_iff.mp h)))
  apply lt_of_mul_lt_mul_left _ (show 0 ≤ q^rs.length from Nat.zero_le _)
  calc
    _ ≤ q^rs.length*(parityFactor rs.length*(rs.map (num q)).prod) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ h1)
    _ = parityFactor rs.length*(q^rs.length*(rs.map (num q)).prod) := by ring
    _ = parityFactor rs.length*rs.prod*(rs.map (den q)).prod := by
      rw [num_prod_identity,mul_assoc]
    _ < (m*q)^rs.length*(rs.map (den q)).prod := Nat.mul_lt_mul_of_pos_right h2 hd
    _ ≤ (m*q)^rs.length*(H*C (rs.length-1)) := Nat.mul_le_mul_left _ hb
    _ = _ := by rw [mul_pow]; ring

end Boomerang.Projection

#print Boomerang.Projection.parityFactor
#print Boomerang.Projection.parity_product
#print axioms Boomerang.Projection.parity_product
#print Boomerang.Projection.parity_cutoff
#print axioms Boomerang.Projection.parity_cutoff



/-! A prime obstructing the pronic minimum is already visible in one short
word of high digits, unless there are no lights. -/
namespace Boomerang.Projection
variable {q p e m T s : ℕ}

def fits (m : ℕ) (w : List ℕ) : Prop :=
  w ≠ [] ∧ (∀ j ∈ w, 0 < j) ∧ (totals w).1 < m ∧ (totals w).2 < m

def digitCol (m : ℕ) (w : List ℕ) (v : Vec) : Vec :=
  col (fun j => (j,m)) w v

def primeFactor (p : ℕ) (z : ℤ) : Prop := z ≠ 0 ∧ (p:ℤ) ∣ z

def passes (m : ℕ) (w : List ℕ) : Prop :=
  2*m*(totals w).1 ≤ m*m + 2*(pairs w).2 ∧
  2*m*(totals w).2 ≤ m*m + 2*(pairs w).1

instance (m : ℕ) (w : List ℕ) : Decidable (passes m w) := by
  unfold passes
  infer_instance

def edgeOK (q p m : ℕ) (rs : List ℕ) : Prop :=
  ∀ a b, rs = a ++ b → (∀ r ∈ a, den q r < p) → passes m (a.map (num q))

lemma edge_suffix {a b : List ℕ} (h : edgeOK q p m (a ++ b).reverse) :
    edgeOK q p m b.reverse := by
  intro x y hxy high
  apply h x (y ++ a.reverse) _ high
  rw [List.reverse_append,hxy,List.append_assoc]

lemma pairs_one (r : ℕ) (rs : List ℕ) :
    pairs (rs ++ [r]) = if rs.length % 2 = 0 then
      ((pairs rs).1,(pairs rs).2 + (totals rs).2*r) else
      ((pairs rs).1 + (totals rs).1*r,(pairs rs).2) := by
  induction rs with
  | nil => simp [pairs,totals]
  | cons i rs ih =>
    simp only [List.cons_append,pairs,totals_cons,List.length_cons,ih,totals_append_one]
    split_ifs <;> first | omega | (simp [mul_add,mul_comm,add_comm,add_left_comm,add_assoc])

lemma pairs_rev (rs : List ℕ) :
    pairs rs.reverse = if rs.length % 2 = 0 then pairs rs else (pairs rs).swap := by
  induction rs with
  | nil => rfl
  | cons r rs ih =>
    rw [List.reverse_cons,pairs_one,List.length_reverse,ih,totals_reverse,pairs,List.length_cons]
    split_ifs <;> first | omega | simp [mul_comm]

lemma pairs_prefix (a b : List ℕ) :
    (totals a).1*(totals (a++b)).2 ≤ (pairs (a++b)).1+(pairs a).2 ∧
    (totals a).2*(totals (a++b)).1 ≤ (pairs (a++b)).2+(pairs a).1 := by
  induction a with
  | nil => simp [totals,pairs]
  | cons i a ih =>
    simp only [List.cons_append,totals_cons,pairs]
    constructor <;> nlinarith [ih.1,ih.2]

lemma high_totals (hp : p.Prime) (hq : q=p^e) (a : List ℕ)
    (high : ∀ r ∈ a, den q r < p) :
    totals a = ((totals (a.map (num q))).1*q,(totals (a.map (num q))).2*q) := by
  induction a with
  | nil => simp [totals]
  | cons r a ih =>
    have h := num_den q r
    rw [(unit_digit hp hq (high r (by simp))).1,mul_one] at h
    rw [totals_cons,List.map_cons,totals_cons,ih (fun x hx => high x (by simp [hx]))]
    rw [add_mul,mul_comm (num q r),h]

lemma high_pairs (hp : p.Prime) (hq : q=p^e) (a : List ℕ)
    (high : ∀ r ∈ a, den q r < p) :
    pairs a = ((pairs (a.map (num q))).1*q^2,(pairs (a.map (num q))).2*q^2) := by
  induction a with
  | nil => simp [pairs]
  | cons r a ih =>
    have h := num_den q r
    rw [(unit_digit hp hq (high r (by simp))).1,mul_one] at h
    have ha : ∀ i ∈ a, den q i < p := fun i hi => high i (by simp [hi])
    rw [pairs,List.map_cons,pairs,ih ha,high_totals hp hq a ha]
    simp only [Prod.mk.injEq]
    constructor
    · conv_lhs => rhs; lhs; rw [← h]
      ring
    · trivial

lemma edge_arith {x v A : ℕ} (_hq : 0 < q) (hm : m ≤ q)
    (hs : s ≤ m*q) (hx : x*q ≤ s) (hc : x*q*s ≤ A+v*q^2)
    (ha : 4*A < 2*s*s+s) :
    2*m*x ≤ m*m + 2*v := by
  have h1 : 4*(x*q)*(m*q) < 2*(m*q)*(m*q)+m*q+4*v*q^2 := by
    have h3 := Nat.mul_le_mul_right (m*q-s) hx
    have h4 := Nat.mul_le_mul_right (m*q-s) hs
    have h5 := Nat.sub_add_cancel hs
    nlinarith only [hc,ha,hs,h3,h4,congrArg (fun t => x*q*t) h5,
      congrArg (fun t => s*t) h5,congrArg (fun t => m*q*t) h5]
  by_contra! hh
  have h2 := Nat.mul_le_mul_right (2*q^2) (show m*m+2*v+1 ≤ 2*m*x by omega)
  nlinarith [Nat.mul_le_mul_right q hm]

lemma edge_ok (hp : p.Prime) (hq : q=p^e) (hm : m ≤ q)
    (rs : List ℕ) (hs : s ≤ m*q)
    (h1 : (totals rs).1 = s) (h2 : (totals rs).2 = s)
    (lim : 4*(pairs rs).1 < 2*s*s+s ∧ 4*(pairs rs).2 < 2*s*s+s) :
    edgeOK q p m rs := by
  intro a b he high
  subst rs
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hc := pairs_prefix a b
  rw [h1,h2,high_totals hp hq a high,high_pairs hp hq a high] at hc
  have hx : (totals a).1 ≤ s ∧ (totals a).2 ≤ s := by
    rw [Five.totals_append] at h1 h2
    split at h1 <;> split at h2 <;> simp only at h1 h2 <;> omega
  rw [high_totals hp hq a high] at hx
  exact ⟨edge_arith hq0 hm hs hx.1 hc.1 lim.1,edge_arith hq0 hm hs hx.2 hc.2 lim.2⟩

lemma both_edges (hp : p.Prime) (hq : q=p^e) (hm : m ≤ q)
    (rs : List ℕ) (hs : s ≤ m*q)
    (h1 : (totals rs).1 = s) (h2 : (totals rs).2 = s)
    (lim : 4*(pairs rs).1 < 2*s*s+s ∧ 4*(pairs rs).2 < 2*s*s+s) :
    edgeOK q p m rs ∧ edgeOK q p m rs.reverse := by
  refine ⟨edge_ok hp hq hm rs hs h1 h2 lim,edge_ok hp hq hm rs.reverse hs ?_ ?_ ?_⟩
  · rw [totals_reverse]
    split <;> simp [h1,h2]
  · rw [totals_reverse]
    split <;> simp [h1,h2]
  · rw [pairs_rev]
    split
    · exact lim
    · exact lim.symm

def blockPrime (p m : ℕ) : Prop :=
  ∃ w, fits m w ∧
    (primeFactor p (digitCol m w (1,0)).1 ∨
     (passes m w ∧ primeFactor p ((digitCol m w (1,0)).1 - (digitCol m w (1,0)).2)) ∨
     (passes m w.reverse ∧ primeFactor p (digitCol m w (1,1)).1))

lemma light_split (q p : ℕ) (rs : List ℕ) (hit : ∃ r ∈ rs, p ≤ den q r) :
    ∃ a i b, rs = a ++ i :: b ∧ (∀ r ∈ a, den q r < p) ∧ p ≤ den q i := by
  induction rs with
  | nil => simp at hit
  | cons i rs ih =>
    by_cases hi : p ≤ den q i
    · exact ⟨[],i,rs,rfl,by simp,hi⟩
    obtain ⟨r,hr,h⟩ := hit
    have hr' : r ∈ rs := (List.mem_cons.mp hr).resolve_left (by rintro rfl; contradiction)
    obtain ⟨a,j,b,h1,h2,h3⟩ := ih ⟨r,hr',h⟩
    exact ⟨i::a,j,b,by simp [h1],by simpa [lt_of_not_ge hi] using h2,h3⟩

lemma high_fits (hp : p.Prime) (hq : q=p^e) (a : List ℕ)
    (ne : a ≠ []) (pos : ∀ r ∈ a, 0 < r) (high : ∀ r ∈ a, den q r < p)
    (small : (totals a).1 < m*q ∧ (totals a).2 < m*q) : fits m (a.map (num q)) := by
  rw [high_totals hp hq a high] at small
  refine ⟨by simpa using ne,?_,lt_of_mul_lt_mul_right small.1 (Nat.zero_le _),
    lt_of_mul_lt_mul_right small.2 (Nat.zero_le _)⟩
  intro j hj
  obtain ⟨r,hr,rfl⟩ := List.mem_map.mp hj
  exact num_pos (pos r hr) _

lemma high_col (hp : p.Prime) (hq : q=p^e) (m : ℕ) (a : List ℕ)
    (high : ∀ r ∈ a, den q r < p) (v : Vec) :
    col (proj q p m) a v = digitCol m (a.map (num q)) v := by
  induction a with
  | nil => rfl
  | cons r a ih =>
    have h := high r (by simp)
    change act (proj q p m r) (col _ a v) = act ((num q r:ℤ),m) (digitCol m (a.map (num q)) v)
    rw [ih (fun x hx => high x (by simp [hx]))]
    simp [proj,norm,(unit_digit hp hq h).1,hp.one_lt]

lemma col_scale (f : ℕ → Vec) (a : List ℕ) (t : ℤ) :
    col f a (t,0) = (t*(col f a (1,0)).1,t*(col f a (1,0)).2) := by
  induction a with
  | nil => simp [col]
  | cons r a ih =>
    change act (f r) (col f a (t,0)) =
      (t*(act (f r) (col f a (1,0))).1,t*(act (f r) (col f a (1,0))).2)
    rw [ih]
    simp only [act,Prod.mk.injEq]
    constructor <;> ring

def blockScore (left : Bool) (v : Vec) := if left then v.1-v.2 else v.1

lemma light_factor (m : ℕ) (a : List ℕ) (i : ℕ) (b : List ℕ)
    (hi : p ≤ den q i) (left : Bool) :
    blockScore left (col (proj q p m) (a ++ i :: b) (1,1)) =
    blockScore left (col (proj q p m) a (1,0)) * (col (proj q p m) b (1,1)).1 := by
  let f := proj q p m
  have he : f i = (1,0) := by simp [f,proj,not_lt.mpr hi]
  rw [Five.col_append]
  change blockScore left (col f a (act (f i) (col f b (1,1)))) = _
  rw [he]
  simp only [act,one_mul,zero_mul,add_zero]
  rw [col_scale]
  cases left <;> simp [blockScore,f] <;> ring

lemma factor_not_one (hp : p.Prime) (h : primeFactor p 1) : False := by
  have h1 : p ∣ (1:ℕ) := by exact_mod_cast h.2
  exact hp.not_dvd_one h1

lemma extract_block (hp : p.Prime) (hq : q=p^e) (rs : List ℕ)
    (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (left : Bool) (hit : left = true → ∃ r ∈ rs, p ≤ den q r)
    (hL : left = true → edgeOK q p m rs) (hR : edgeOK q p m rs.reverse)
    (div : primeFactor p (blockScore left (col (proj q p m) rs (1,1)))) :
    blockPrime p m := by
  by_cases hl : ∃ r ∈ rs, p ≤ den q r
  · obtain ⟨a,i,b,rfl,ha,hi⟩ := light_split q p rs hl
    rw [light_factor m a i b hi] at div
    rw [Five.totals_append,totals_cons] at small
    obtain ⟨hne,hd⟩ := div
    rcases ((Nat.prime_iff_prime_int.mp hp).dvd_or_dvd hd) with h|h
    · have hf : primeFactor p (blockScore left (col (proj q p m) a (1,0))) :=
        ⟨left_ne_zero_of_mul hne,h⟩
      have hne' : a ≠ [] := by
        rintro rfl
        apply factor_not_one hp
        simpa [col,blockScore] using hf
      have hs : (totals a).1 < m*q ∧ (totals a).2 < m*q := by
        split at small <;> simp only at small <;> omega
      refine ⟨a.map (num q),high_fits hp hq a hne'
        (fun r hr => pos r (by simp [hr])) ha hs,?_⟩
      rw [high_col hp hq m a ha] at hf
      cases left
      · exact Or.inl hf
      · exact Or.inr (Or.inl ⟨hL rfl a (i::b) rfl ha,hf⟩)
    · have hs : (totals b).1 < m*q ∧ (totals b).2 < m*q := by
        split at small <;> simp only at small <;> omega
      have hB : edgeOK q p m b.reverse := by
        apply edge_suffix (a := a ++ [i])
        simpa using hR
      exact extract_block hp hq b (fun r hr => pos r (by simp [hr])) hs false (by simp)
        (by simp) hB ⟨right_ne_zero_of_mul hne,h⟩
  · have hleft : left = false := by
      cases left
      · rfl
      · exact (hl (hit rfl)).elim
    have hf : primeFactor p (col (proj q p m) rs (1,1)).1 := by
      simpa [blockScore,hleft] using div
    have hne : rs ≠ [] := by
      rintro rfl
      exact factor_not_one hp hf
    push Not at hl
    rw [high_col hp hq m rs hl] at hf
    have pass := hR rs.reverse [] (by simp) (by simpa using hl)
    rw [List.map_reverse] at pass
    exact ⟨_,high_fits hp hq rs hne pos hl small,Or.inr (Or.inr ⟨pass,hf⟩)⟩
termination_by rs.length
decreasing_by
  subst_vars
  simp_all only [List.length_append,List.length_cons]
  omega

end Boomerang.Projection

namespace Boomerang.Projection
variable {q p e m T s : ℕ}

lemma factor_projection (hp : p.Prime) (hq : q=p^e) (hm : 0 < m)
    (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (hit : ∃ r ∈ rs, p ≤ den q r)
    (edges : edgeOK q p m rs ∧ edgeOK q p m rs.reverse)
    (div : (p:ℤ) ∣ dot (1,-1) (col (proj q p m) rs (1,1))) :
    blockPrime p m := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  let v := col (proj q p m) rs (1,1)
  obtain ⟨hx,_,_,_,hw⟩ := proj_bounds hq0 hm p rs pos small
  change 0 < v.1 at hx
  have hne : v.1 ≠ v.2 := by
    intro he
    have h1 : ((totals rs).1:ℤ) < (m:ℤ)*q := by exact_mod_cast small.1
    have h2 : ((totals rs).2:ℤ) < (m:ℤ)*q := by exact_mod_cast small.2
    have hn : narrow q m (totals rs) v := hw hit
    unfold narrow at hn
    rw [← he] at hn
    rcases hn with h|h
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h1 hx)
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right h2 hx)
  change (p:ℤ) ∣ dot (1,-1) v at div
  simp only [dot,one_mul,neg_one_mul,← sub_eq_add_neg] at div
  exact extract_block hp hq rs pos small true (fun _ => hit) (fun _ => edges.1)
    edges.2 ⟨sub_ne_zero.mpr hne,div⟩

lemma cube_le_three (j : ℕ) : j^3 ≤ 3^j := by
  induction j with
  | zero => decide
  | succ j ih =>
    by_cases h : j < 3
    · interval_cases j <;> decide
    have hl : (3*(j+1))^3 ≤ (4*j)^3 := Nat.pow_le_pow_left (by omega) _
    rw [mul_pow,mul_pow] at hl
    rw [pow_succ 3 j]
    omega

lemma weight_product (w : List ℕ) : w.prod^3 ≤ 3^w.sum := by
  induction w with
  | nil => simp
  | cons j w ih =>
    rw [List.prod_cons,List.sum_cons,mul_pow,pow_add]
    exact Nat.mul_le_mul (cube_le_three j) ih

theorem short_obstruction (hp : p.Prime) (hq : q=p^e) (he : 0 < e)
    (hm : 0 < m) (hT : 0 < T)
    (ht : (T:ℤ) ≡ m [ZMOD q] ∨ (T:ℤ) ≡ -(m:ℤ) [ZMOD q])
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < m*q ∧ (totals rs).2 < m*q)
    (edges : edgeOK q p m rs ∧ edgeOK q p m rs.reverse)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(q*T:ℕ)) 1 = 1) :
    blockPrime p m ∨ (∃ w, fits m w ∧ T ∣ w.prod) := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpd : p ∣ q := by rw [hq]; exact dvd_pow_self p he.ne'
  by_cases hit : ∃ r ∈ rs, p ≤ den q r
  · left
    have hdiv : (p:ℤ) ∣ (q:ℤ) := by exact_mod_cast hpd
    rcases ht with ht|ht
    · exact factor_projection hp hq hm rs pos small hit edges
        (reduce_difference hp hq hpd (ht.of_dvd hdiv) hT rs pos ret)
    · have hd := reduce_difference hp hq hpd (ht.of_dvd hdiv) hT rs pos ret
      rw [neg_difference] at hd
      have hsmall : (totals rs.reverse).1 < m*q ∧ (totals rs.reverse).2 < m*q := by
        rw [totals_reverse]
        split
        · exact small.symm
        · exact small
      exact factor_projection hp hq hm rs.reverse (by simpa using pos) hsmall
        (by simpa using hit) ⟨edges.2, by simpa using edges.1⟩ hd
  · push Not at hit
    exact Or.inr ⟨_,high_fits hp hq rs ne pos hit small,
      numerator_product hq0 hT rs pos ne ret⟩

lemma fits_cap {w : List ℕ} (hf : fits m w) (hd : T ∣ w.prod) :
    T^3 ≤ 3^(2*(m-1)) := by
  obtain ⟨_,h,h1,h2⟩ := hf
  have hs : w.sum ≤ 2*(m-1) := by rw [← total_sum]; omega
  exact (Nat.pow_le_pow_left (Nat.le_of_dvd (List.prod_pos h) hd) 3).trans
    ((weight_product w).trans (Nat.pow_le_pow_right (by decide) hs))

lemma pronic_block {b : ℕ} (hb : 0 < b) (hp : p.Prime) (hq : q = p^e)
    (he : 0 < e) (hm : 0 < m) (form : b = m*q ∨ b+1 = m*q)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ r ∈ rs, 0 < r)
    (small : (totals rs).1 < b ∧ (totals rs).2 < b)
    (bal : (totals rs).1 = (totals rs).2)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹+r/(b*(b+1):ℕ)) 1 = 1) :
    blockPrime p m ∨ (m*(m*p-1))^3 ≤ 3^(2*(m-1)) := by
  have hs : (totals rs).1 < m*q ∧ (totals rs).2 < m*q := by omega
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hpq : p ≤ q := Nat.le_of_dvd hq0 (by rw [hq]; exact dvd_pow_self p he.ne')
  by_cases hp' : p < m
  · left
    have hf : fits m [p] := by simp [fits,totals,hp',hp.pos,hm]
    refine ⟨[p],hf,Or.inl ?_⟩
    simp [primeFactor,digitCol,col,act,hp.ne_zero]
  have hs0 : 0 < (totals rs).1 := by
    cases rs with
    | nil => contradiction
    | cons r l =>
      have h := pos r (by simp)
      rw [totals_cons]
      omega
  have hn : (totals rs).1^2+(totals rs).1 < b*(b+1) := by nlinarith [small.1]
  have lim := pair_bound rs hs0 hn rfl bal.symm ret
  have edges := both_edges hp hq (by omega : m ≤ q) rs hs.1.le rfl bal.symm lim
  have hpb := Nat.mul_le_mul_left m hpq
  rcases form with hf | hf
  · have ht : (↑(m*(b+1)):ℤ) ≡ m [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      rw [hf]; push_cast; ring
    rw [show b*(b+1) = q*(m*(b+1)) by rw [← mul_assoc, mul_comm q, ← hf]] at ret
    rcases short_obstruction hp hq he hm (by positivity) (Or.inl ht) rs ne pos hs edges ret with
      h|⟨w,hw,hd⟩
    · exact Or.inl h
    · exact Or.inr ((Nat.pow_le_pow_left (Nat.mul_le_mul_left m (by omega : m*p-1 ≤ b+1))
        3).trans (fits_cap hw hd))
  · have ht : (↑(m*b):ℤ) ≡ -(m:ℤ) [ZMOD q] := by
      rw [Int.modEq_iff_dvd]
      refine ⟨-((m:ℤ)^2), ?_⟩
      have hf' : (b:ℤ)+1 = (m:ℤ)*q := by exact_mod_cast hf
      push_cast
      linear_combination -(m:ℤ)*hf'
    rw [show b*(b+1) = q*(m*b) by rw [hf]; ring] at ret
    rcases short_obstruction hp hq he hm (by positivity) (Or.inr ht) rs ne pos hs edges ret with
      h|⟨w,hw,hd⟩
    · exact Or.inl h
    · exact Or.inr ((Nat.pow_le_pow_left (Nat.mul_le_mul_left m (by omega : m*p-1 ≤ b))
        3).trans (fits_cap hw hd))

end Boomerang.Projection

namespace Boomerang
open Projection

theorem prime_power_blocks {b m p e : ℕ}
    (hb : 0 < b) (hm : 0 < m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : 3^(2*(m-1)) < (m*(m*p-1))^3) (clear : ¬ blockPrime p m) :
    a (b*(b+1)) = 2*(b+1) := by
  apply exact_of_exclusion hb
  intro rs ne pos bal h1 h2 _ ret
  exact (not_le.mpr large) ((pronic_block hb hp rfl he hm form rs ne pos ⟨h1,h2⟩ bal ret).resolve_left clear)

end Boomerang

#print Boomerang.Projection.short_obstruction
#print axioms Boomerang.Projection.short_obstruction
#print Boomerang.prime_power_blocks
#print axioms Boomerang.prime_power_blocks

namespace Boomerang.Projection

/-- All positive strings with a length limit and two parity budgets.
The empty string is included to terminate any partial string. -/
def strings : ℕ → ℕ → ℕ → List (List ℕ)
  | 0, _, _ => [[]]
  | n+1, x, y => [] :: (List.range x).flatMap (fun i =>
      (strings n y (x-(i+1))).map (fun w => (i+1)::w))

lemma strings_mem {n x y : ℕ} (w : List ℕ) (pos : ∀ i ∈ w, 0 < i) (hs : w.sum ≤ n)
    (h1 : (totals w).1 ≤ x) (h2 : (totals w).2 ≤ y) : w ∈ strings n x y := by
  induction n generalizing x y w with
  | zero =>
    cases w with
    | nil => simp [strings]
    | cons j w =>
      have h := pos j (by simp)
      rw [List.sum_cons] at hs
      omega
  | succ n ih =>
    cases w with
    | nil => simp [strings]
    | cons j w =>
      have h := pos j (by simp)
      rw [List.sum_cons] at hs
      rw [totals_cons] at h1 h2
      simp only at h1 h2
      apply List.mem_cons_of_mem
      apply List.mem_flatMap.mpr
      refine ⟨j-1,List.mem_range.mpr (by omega),List.mem_map.mpr ⟨w,?_,by simp [Nat.sub_add_cancel h]⟩⟩
      exact ih w (fun i hi => pos i (by simp [hi])) (by omega) h2 (by omega)

def blockValue (m : ℕ) (w : List ℕ) : ℕ :=
  let v := digitCol m w (1,0)
  v.1.natAbs * (if passes m w then (v.1-v.2).natAbs else 1) *
    (if passes m w.reverse then (digitCol m w (1,1)).1.natAbs else 1)

def blockProduct (m : ℕ) : ℕ :=
  ((strings (2*(m-1)) (m-1) (m-1)).map (blockValue m)).prod

lemma divides_entries {x : ℕ} {l : List ℕ} (h : x ∈ l) : x ∣ l.prod := by
  induction l with
  | nil => simp at h
  | cons y l ih =>
    rw [List.prod_cons]
    rcases List.mem_cons.mp h with rfl|h
    · exact dvd_mul_right _ _
    · exact dvd_mul_of_dvd_right (ih h) _

lemma block_dvd {p m : ℕ} (h : blockPrime p m) : p ∣ blockProduct m := by
  obtain ⟨w,⟨_,pos,h1,h2⟩,div⟩ := h
  have hs : w.sum ≤ 2*(m-1) := by rw [← total_sum]; omega
  have mem := strings_mem (x:=m-1) (y:=m-1) w pos hs (by omega) (by omega)
  have dv : blockValue m w ∣ blockProduct m := divides_entries (List.mem_map.mpr ⟨w,mem,rfl⟩)
  apply dvd_trans _ dv
  have aux {z : ℤ} (hz : primeFactor p z) : p ∣ z.natAbs := by
    have h' := Int.natAbs_dvd_natAbs.mpr hz.2
    simpa using h'
  unfold blockValue
  dsimp only
  rcases div with h|⟨h1,h⟩|⟨h1,h⟩
  · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (aux h) _) _
  · rw [ite_eq_left h1]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (aux h) _) _
  · rw [ite_eq_left h1]
    exact dvd_mul_of_dvd_right (aux h) _

end Boomerang.Projection

namespace Boomerang
open Projection

theorem prime_power_product {b m p e : ℕ}
    (hb : 0 < b) (hm : 0 < m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : 3^(2*(m-1)) < (m*(m*p-1))^3) (clear : ¬ p ∣ blockProduct m) :
    a (b*(b+1)) = 2*(b+1) :=
  prime_power_blocks hb hm hp he form large (fun h => clear (block_dvd h))

end Boomerang

#print Boomerang.prime_power_product
#print axioms Boomerang.prime_power_product

namespace Boomerang.Projection

lemma strings_spec {n x y : ℕ} {w : List ℕ} (h : w ∈ strings n x y) :
    (∀ i ∈ w, 0 < i) ∧ (totals w).1 ≤ x ∧ (totals w).2 ≤ y := by
  induction n generalizing x y w with
  | zero => simp [strings] at h; subst w; simp [totals]
  | succ n ih =>
    rw [strings,List.mem_cons] at h
    rcases h with rfl|h
    · simp [totals]
    obtain ⟨i,hi,h⟩ := List.mem_flatMap.mp h
    obtain ⟨v,hv,rfl⟩ := List.mem_map.mp h
    have hi' := List.mem_range.mp hi
    obtain ⟨pos,h1,h2⟩ := ih hv
    rw [totals_cons]
    refine ⟨?_,by omega,h1⟩
    intro j hj
    rcases List.mem_cons.mp hj with rfl|hj
    · omega
    · exact pos _ hj

lemma digit_bounds (m : ℕ) (w : List ℕ) (pos : ∀ i ∈ w, 0 < i) :
    let u := digitCol m w (1,0)
    let v := digitCol m w (1,1)
    0 < u.1 ∧ 0 ≤ u.2 ∧ 0 < v.1 ∧ 0 ≤ v.2 ∧ narrow 1 m (totals w) u := by
  induction w with
  | nil => simp [digitCol,col,narrow,totals]
  | cons j w ih =>
    let u := digitCol m w (1,0)
    let v := digitCol m w (1,1)
    have hj := pos j (by simp)
    obtain ⟨h1,h2,h3,h4,h5⟩ := ih (fun i hi => pos i (by simp [hi]))
    change 0 < u.1 at h1
    change 0 ≤ u.2 at h2
    change 0 < v.1 at h3
    change 0 ≤ v.2 at h4
    change narrow 1 m (totals w) u at h5
    have hstep := step_narrow 1 m j u (totals w) h1 h5
    simp only [norm,num,den,Nat.gcd_one_right,Nat.div_one,Nat.cast_one,one_mul] at hstep
    rw [totals_cons]
    change 0 < (j:ℤ)*u.1 + m*u.2 ∧ 0 ≤ (m:ℤ)*u.1 ∧
      0 < (j:ℤ)*v.1 + m*v.2 ∧ 0 ≤ (m:ℤ)*v.1 ∧ _
    exact ⟨by positivity,by positivity,by positivity,by positivity,hstep⟩

theorem blockProduct_pos {m : ℕ} (hm : 0 < m) : 0 < blockProduct m := by
  apply List.prod_pos
  intro a ha
  obtain ⟨w,hw,rfl⟩ := List.mem_map.mp ha
  obtain ⟨hp,hx,hy⟩ := strings_spec hw
  let u := digitCol m w (1,0)
  let v := digitCol m w (1,1)
  obtain ⟨h1,_,h3,_,hn⟩ := digit_bounds m w hp
  change 0 < u.1 at h1
  change 0 < v.1 at h3
  change narrow 1 m (totals w) u at hn
  have hne : u.1 ≠ u.2 := by
    intro he
    simp only [narrow,Nat.cast_one,mul_one,← he] at hn
    rcases hn with h|h
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right (by omega) h1)
    · exact (not_lt.mpr h) (mul_lt_mul_of_pos_right (by omega) h1)
  change 0 < u.1.natAbs * (if passes m w then (u.1-u.2).natAbs else 1) *
    (if passes m w.reverse then v.1.natAbs else 1)
  have h2 := Int.natAbs_pos.mpr (sub_ne_zero.mpr hne)
  have hu := Int.natAbs_pos.mpr h1.ne'
  have hv := Int.natAbs_pos.mpr h3.ne'
  split_ifs <;> positivity

end Boomerang.Projection

#print Boomerang.Projection.blockProduct_pos
#print axioms Boomerang.Projection.blockProduct_pos

namespace Boomerang
open Projection

lemma prime_list {p : ℕ} (hp : p.Prime) (l : List ℕ)
    (allp : ∀ r ∈ l, Nat.Prime r) (hd : p ∣ l.prod) : p ∈ l := by
  induction l with
  | nil => exact (hp.not_dvd_one hd).elim
  | cons r l ih =>
    rw [List.prod_cons,hp.dvd_mul] at hd
    rcases hd with h|h
    · exact List.mem_cons.mpr (Or.inl ((Nat.prime_dvd_prime_iff_eq hp (allp r (by simp))).mp h))
    · exact List.mem_cons_of_mem _ (ih (fun x hx => allp x (by simp [hx])) h)

def basesFour : List ℕ :=
  [2,3,5,7,11,13,17,19,23,29,31,53,61,97,
   101,137,173,197,211,269,359,433,1109]

set_option maxHeartbeats 1000000 in
lemma four_divides : blockProduct 4 ∣ basesFour.prod^60 := by decide +kernel

lemma basesFour_prime : ∀ r ∈ basesFour, Nat.Prime r := by
  simp only [basesFour,List.forall_mem_cons,List.not_mem_nil,IsEmpty.forall_iff,forall_const,and_true]
  norm_num

theorem four_prime_blocks {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 4*p^e ∨ b+1 = 4*p^e) (clear : p ∉ basesFour) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_product hb (by decide : 0 < 4) hp he form
  · have h := hp.two_le
    exact lt_of_lt_of_le (by decide : 3^(2*(4-1)) < (4*(4*2-1):ℕ)^3)
      (Nat.pow_le_pow_left (by omega) _)
  · intro hd
    exact clear (prime_list hp _ basesFour_prime (hp.dvd_of_dvd_pow (hd.trans four_divides)))

end Boomerang

#print Boomerang.basesFour
#print Boomerang.four_prime_blocks
#print axioms Boomerang.four_prime_blocks

namespace Boomerang
open Projection

def basesThree : List ℕ :=
  [2,5,7,11,13,17,19,53,109]

set_option maxHeartbeats 1000000 in
lemma three_divides : blockProduct 3 ∣ basesThree.prod^7 := by decide +kernel

set_option maxHeartbeats 1000000 in
set_option maxRecDepth 8192 in
lemma basesThree_prime : ∀ r ∈ basesThree, Nat.Prime r := by
  simp only [basesThree,List.forall_mem_cons,List.not_mem_nil,IsEmpty.forall_iff,forall_const,and_true]
  norm_num

theorem three_prime_blocks {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 3*p^e ∨ b+1 = 3*p^e) (clear : p ∉ basesThree) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_product hb (by decide : 0 < 3) hp he form
  · have h := hp.two_le
    exact lt_of_lt_of_le (by decide : 3^(2*(3-1)) < (3*(3*2-1):ℕ)^3)
      (Nat.pow_le_pow_left (by omega) _)
  · intro hd
    exact clear (prime_list hp _ basesThree_prime (hp.dvd_of_dvd_pow (hd.trans three_divides)))

end Boomerang

#print Boomerang.basesThree
#print Boomerang.three_prime_blocks
#print axioms Boomerang.three_prime_blocks

namespace Boomerang
open Projection

def basesFive : List ℕ :=
  [2,3,7,11,13,17,19,23,29,31,37,41,43,47,
   53,59,61,67,71,73,79,83,89,103,107,109,137,139,
   149,151,167,181,193,223,239,251,281,293,353,359,367,379,
   383,397,443,457,617,643,701,727,809,829,881,883,887,929,
   941,1009,1039,1069,1373,1429,1733,2027,2281,2671,2677,2729,4957,6899,
   7159,7193,17431,19501,20929,21401,32633,70877]

set_option maxHeartbeats 4000000 in
lemma five_divides : blockProduct 5 ∣ basesFive.prod^115 := by decide +kernel

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 4096 in
lemma basesFive_prime : ∀ r ∈ basesFive, Nat.Prime r := by
  simp only [basesFive,List.forall_mem_cons,List.not_mem_nil,IsEmpty.forall_iff,forall_const,and_true]
  norm_num

theorem five_prime_blocks {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 5*p^e ∨ b+1 = 5*p^e) (clear : p ∉ basesFive) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_product hb (by decide : 0 < 5) hp he form
  · have h := hp.two_le
    exact lt_of_lt_of_le (by decide : 3^(2*(5-1)) < (5*(5*2-1):ℕ)^3)
      (Nat.pow_le_pow_left (by omega) _)
  · intro hd
    exact clear (prime_list hp _ basesFive_prime (hp.dvd_of_dvd_pow (hd.trans five_divides)))

end Boomerang

#print Boomerang.basesFive
#print Boomerang.five_prime_blocks
#print axioms Boomerang.five_prime_blocks

namespace Boomerang
open Projection

def basesSix : List ℕ :=
  [2,3,5,7,11,13,17,19,23,29,31,37,41,43,
   47,53,59,61,67,71,73,79,83,89,97,101,103,107,
   109,113,127,131,137,139,149,151,157,163,167,173,179,181,
   191,193,197,199,211,223,229,233,239,241,251,269,271,277,
   281,283,293,307,311,313,331,349,359,367,373,379,389,397,
   401,409,419,433,439,443,463,479,487,491,499,521,523,557,
   569,601,607,613,617,619,631,641,643,673,691,709,739,743,
   751,757,769,809,811,829,883,911,929,937,947,967,971,991,
   1049,1051,1063,1069,1093,1117,1123,1153,1229,1307,1321,1327,1381,1399,
   1433,1487,1607,1697,1879,2053,2129,2267,2273,2281,2309,2339,2381,2633,
   2707,2719,2749,2833,3067,3203,3307,3319,3767,3769,3823,3929,4001,4019,
   4201,4229,4397,5261,6037,6043,6163,6257,6299,6379,6661,6709,7013,7207,
   7237,7307,7349,7673,7867,7877,7901,8377,8753,9817,10711,10909,11131,11149,
   11353,11483,11587,11867,12451,13009,15031,15107,15679,16421,16993,17827,19141,25621,
   28463,28657,33347,43777,44641,45557,49363,58537,66109,66137,74021,75583,81457,100931,
   101917,109357,126011,127207,127877,129169,134587,154681,158371,395749,655021,1912903,11771827]

set_option maxHeartbeats 4000000 in
lemma six_divides : blockProduct 6 ∣ basesSix.prod^1497 := by decide +kernel

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 4096 in
lemma basesSix_prime : ∀ r ∈ basesSix, Nat.Prime r := by
  simp only [basesSix,List.forall_mem_cons,List.not_mem_nil,IsEmpty.forall_iff,forall_const,and_true]
  norm_num

theorem six_prime_blocks {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 6*p^e ∨ b+1 = 6*p^e) (clear : p ∉ basesSix) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_product hb (by decide : 0 < 6) hp he form
  · have h := hp.two_le
    exact lt_of_lt_of_le (by decide : 3^(2*(6-1)) < (6*(6*2-1):ℕ)^3)
      (Nat.pow_le_pow_left (by omega) _)
  · intro hd
    exact clear (prime_list hp _ basesSix_prime (hp.dvd_of_dvd_pow (hd.trans six_divides)))

end Boomerang

#print Boomerang.basesSix
#print Boomerang.six_prime_blocks
#print axioms Boomerang.six_prime_blocks

namespace Boomerang
open Projection

def basesSeven : List ℕ :=
  [2,3,5,11,13,17,19,23,29,31,37,41,
   43,47,53,59,61,67,71,73,79,83,89,97,
   101,103,107,109,113,127,131,137,139,149,151,157,
   163,167,173,179,181,191,193,197,199,211,223,227,
   229,233,239,241,251,257,263,269,271,277,281,283,
   293,307,311,313,317,331,337,347,349,353,359,367,
   373,379,383,389,397,401,409,421,431,433,439,443,
   449,457,461,463,467,479,487,491,499,503,509,521,
   523,541,557,563,569,571,577,587,593,599,601,607,
   613,617,619,631,641,643,647,653,659,677,683,691,
   709,719,727,739,743,751,757,761,769,773,787,797,
   811,821,823,829,853,857,859,863,877,881,883,887,
   907,911,937,941,947,967,977,983,991,1009,1013,1019,
   1021,1031,1033,1049,1063,1069,1087,1091,1103,1109,1117,1153,
   1163,1171,1181,1187,1201,1217,1231,1237,1249,1279,1289,1291,
   1297,1303,1307,1319,1361,1373,1423,1427,1429,1433,1439,1447,
   1451,1453,1459,1471,1483,1489,1493,1499,1523,1531,1543,1549,
   1553,1559,1567,1571,1579,1583,1609,1613,1619,1621,1627,1657,
   1663,1667,1723,1733,1747,1759,1783,1823,1831,1847,1861,1871,
   1873,1877,1913,1949,1951,1973,1979,1987,1993,1997,1999,2017,
   2027,2029,2039,2069,2083,2113,2141,2161,2207,2221,2237,2243,
   2273,2281,2287,2311,2333,2347,2357,2371,2377,2437,2459,2473,
   2549,2557,2579,2591,2593,2617,2621,2647,2677,2699,2711,2741,
   2749,2753,2797,2801,2803,2843,2851,2857,2861,2879,2897,2903,
   2917,3001,3011,3041,3049,3079,3083,3109,3119,3163,3167,3169,
   3187,3209,3217,3221,3251,3271,3299,3301,3307,3319,3331,3347,
   3391,3413,3449,3457,3467,3469,3499,3511,3517,3527,3583,3593,
   3631,3691,3727,3739,3769,3803,3821,3877,3923,3943,3967,3989,
   4001,4007,4013,4027,4057,4079,4099,4133,4177,4217,4229,4241,
   4261,4289,4339,4391,4397,4451,4463,4513,4591,4663,4673,4691,
   4751,4799,4817,4861,4931,4973,4999,5021,5099,5147,5197,5227,
   5281,5347,5351,5387,5413,5419,5503,5507,5519,5557,5563,5641,
   5647,5653,5737,5813,5821,5843,5857,5897,5927,5953,5987,6121,
   6263,6323,6329,6343,6359,6607,6637,6719,6763,6947,7027,7043,
   7159,7219,7237,7321,7459,7487,7499,7507,7541,7549,7591,7621,
   7699,7703,7829,7841,7901,7993,8011,8093,8101,8209,8237,8293,
   8389,8419,8443,8447,8501,8537,8669,8731,8753,8863,8887,9007,
   9187,9277,9283,9371,9391,9403,9533,9547,9601,9643,9679,9689,
   9803,9949,10159,10177,10181,10247,10253,10289,10303,10321,10333,10457,
   10651,10663,10709,10789,10853,11047,11069,11149,11197,11213,11257,11351,
   11923,12007,12119,12163,12251,12277,12343,12373,12433,12503,12517,12569,
   12659,12697,12899,12919,12959,12967,13001,13003,13099,13183,13259,13297,
   13339,13499,13597,13627,13691,13721,13781,13789,13913,14149,14411,14431,
   14503,14563,14759,15149,15259,15349,15443,15551,15641,15643,15647,15749,
   16139,16339,16631,16651,17033,17389,17419,17573,17623,18043,18311,18731,
   18947,19259,19381,19427,19753,20143,20509,20773,20879,21017,21383,21673,
   22079,23057,23741,24593,24979,25073,25127,25243,26141,27367,27479,27631,
   27767,27779,28703,29191,29383,29401,29611,30059,30091,30197,30203,30509,
   30637,30869,31181,31189,31489,31649,32479,32491,33311,33967,34127,34301,
   34369,34421,34603,34849,35569,35593,36493,36541,36643,36791,36809,36919,
   37309,37907,38677,38707,38953,39607,39829,39847,40063,41627,42379,42407,
   42437,42979,43579,44879,45613,46147,46567,46633,48049,48857,49999,51419,
   51517,53437,53681,54269,54833,55249,55333,55667,55849,56437,57751,58109,
   58913,59243,59273,59453,59879,60331,60527,60659,61723,62483,62581,62873,
   63761,64763,65183,65789,66301,66763,67801,70001,72431,72461,72673,72679,
   74531,74597,75161,78737,80071,80221,82721,82787,84229,85021,85223,85817,
   86183,87869,88813,88993,91813,92227,98737,99089,100649,101113,101287,103687,
   109589,112799,113023,119297,119921,122693,128351,128477,128749,134291,134857,136399,
   137251,137399,141769,142547,142697,144031,144701,146953,147151,147449,147547,147949,
   150197,150323,151499,152249,152843,153247,153319,153443,154501,155593,155689,157051,
   157519,157649,157951,159899,160903,163643,167449,167543,168143,168253,172097,172433,
   172541,174893,175897,176081,176951,177347,178249,179897,184043,185089,185893,186187,
   187189,189997,192391,192949,193043,195497,204359,206069,206551,211061,211433,211777,
   216451,222317,233141,234587,235541,237011,243643,244313,245321,259033,262433,266351,
   267299,270191,270461,272399,275963,280681,282599,284807,300851,303119,312043,316243,
   317227,325537,326099,331099,342733,343237,355139,356299,356449,365611,384751,387449,
   392477,397051,397549,399403,399601,402299,407149,407287,407879,412099,415577,445633,
   464311,485167,502301,520747,526511,581797,594953,603521,622351,632251,642151,650017,
   651853,652447,656951,657049,662149,711749,711839,757201,759503,762241,772001,774601,
   774797,777001,782297,796801,801701,821999,827389,831799,893281,949889,955781,960121,
   1057033,1294459,1328317,1425811,1446251,1548881,1625851,1675831,1679833,1680901,1730791,1754801,
   1903063,1908013,1991863,2026813,2030513,2226613,2377097,2494967,2501501,2575817,2577989,2579051,
   2650931,2663267,2744051,2771159,2824967,2951617,2991193,3007481,3400469,3828449,3901369,4193377,
   4474153,4490977,5020711,6784523,6813629,7032709,7187683,7305871,7492153,7644551,7734703,7774601,
   7899253,8119651,8229901,8244503,8274401,8649349,8788607,9078313,9109553,10441957,11730029,13195817,
   14208367,16599533,17324807,17350633,18046957,19473151,19484951,31960399,32692999,39087551,39582551,40048049,
   40175351,48098669,94980407,104578937,113795447,124204049,126703433,380882917,423112799]

set_option maxHeartbeats 12000000 in
lemma seven_divides : blockProduct 7 ∣ basesSeven.prod^1518 := by decide +kernel

set_option maxHeartbeats 12000000 in
set_option maxRecDepth 8192 in
lemma basesSeven_prime : ∀ r ∈ basesSeven, Nat.Prime r := by
  simp only [basesSeven,List.forall_mem_cons,List.not_mem_nil,IsEmpty.forall_iff,forall_const,and_true]
  norm_num

theorem seven_prime_blocks {b p e : ℕ}
    (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 7*p^e ∨ b+1 = 7*p^e) (clear : p ∉ basesSeven) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_product hb (by decide : 0 < 7) hp he form
  · have h := hp.two_le
    exact lt_of_lt_of_le (by decide : 3^(2*(7-1)) < (7*(7*2-1):ℕ)^3)
      (Nat.pow_le_pow_left (by omega) _)
  · intro hd
    exact clear (prime_list hp _ basesSeven_prime (hp.dvd_of_dvd_pow (hd.trans seven_divides)))

end Boomerang

#print Boomerang.basesSeven
#print Boomerang.seven_prime_blocks
#print axioms Boomerang.seven_prime_blocks

/-! A length-sensitive version of the projection bound. -/
namespace Boomerang.Projection
variable {m n d p : ℕ}

lemma digit_surcharge {a x : ℕ} (h : m*x ≤ a) (k : ℕ) :
    m^k * (a+k*x) ≤ (m+1)^k * a := by
  induction k with
  | zero => simp
  | succ k ih =>
    have hs : m*(a+(k+1)*x) ≤ (m+1)*(a+k*x) := by nlinarith
    rw [pow_succ,pow_succ,mul_assoc,mul_assoc]
    refine (Nat.mul_le_mul_left _ hs).trans ?_
    rw [mul_left_comm,mul_left_comm ((m+1)^k)]
    exact Nat.mul_le_mul_left _ ih

lemma padded_step (hm : 0 < m) {i c : ℕ} (hc : 0 < c) (k : ℕ) :
    m^k * ((c+k)*(units m i).1 + m*(units m i).2) ≤
      (m+1)^k * (units m (i+c)).1 ∧
    m^k * (m*(units m i).1) ≤ (m+1)^k * (units m (i+c)).2 := by
  obtain ⟨h1,h2⟩ := split_digit hm i c hc
  constructor
  · have ht := digit_surcharge (h2.trans (unit_order hm _).1) k
    refine le_trans (Nat.mul_le_mul_left _ ?_) ht
    nlinarith only [h1]
  · exact Nat.mul_le_mul (Nat.pow_le_pow_left (by omega) _) h2

lemma scale_pair {j : ℕ} {x y : ℤ} {a b c : ℕ} {k : ℕ}
    (hx : (m:ℤ)^d*x ≤ ((m:ℤ)+1)^d*a)
    (hy : (m:ℤ)^d*y ≤ ((m:ℤ)+1)^d*b)
    (h : m^k*(j*a+m*b) ≤ (m+1)^k*c) :
    (m:ℤ)^(d+k)*((j:ℤ)*x+m*y) ≤ ((m:ℤ)+1)^(d+k)*c := by
  have h' : (m:ℤ)^k*(j*(a:ℤ)+m*b) ≤ ((m:ℤ)+1)^k*c := by exact_mod_cast h
  calc
    _ = (m:ℤ)^k * ((j:ℤ)*((m:ℤ)^d*x)+m*((m:ℤ)^d*y)) := by ring
    _ ≤ (m:ℤ)^k * ((j:ℤ)*(((m:ℤ)+1)^d*a)+m*(((m:ℤ)+1)^d*b)) :=
      mul_le_mul_of_nonneg_left (add_le_add
        (mul_le_mul_of_nonneg_left hx (by positivity))
        (mul_le_mul_of_nonneg_left hy (by positivity))) (by positivity)
    _ = ((m:ℤ)+1)^d * ((m:ℤ)^k*(j*(a:ℤ)+m*b)) := by ring
    _ ≤ ((m:ℤ)+1)^d * (((m:ℤ)+1)^k*c) := mul_le_mul_of_nonneg_left h' (by positivity)
    _ = _ := by ring

theorem short_column (hm : 0 < m) (w : List ℕ) (pos : ∀ j ∈ w, 0 < j)
    (hlen : w.length ≤ n) (mass : w.sum ≤ n+d) (z : ℤ) (hz : z ≤ 1) :
    let v := digitCol m w (1,z)
    (m:ℤ)^d*v.1 ≤ ((m:ℤ)+1)^d*(units m n).1 ∧
    (m:ℤ)^d*v.2 ≤ ((m:ℤ)+1)^d*(units m n).2 := by
  induction w generalizing n d with
  | nil =>
    have h := unit_mono hm (Nat.zero_le n)
    have h1 : (1:ℤ) ≤ (units m n).1 := by exact_mod_cast (show 1 ≤ (units m n).1 from h.1)
    have h2 : (1:ℤ) ≤ (units m n).2 := by exact_mod_cast (show 1 ≤ (units m n).2 from h.2)
    have hp : (m:ℤ)^d ≤ ((m:ℤ)+1)^d := pow_le_pow_left₀ (by positivity) (by omega) _
    exact ⟨mul_le_mul hp h1 (by change (0:ℤ) ≤ 1; decide) (by positivity),
      (mul_le_mul_of_nonneg_left hz (by positivity)).trans
        (mul_le_mul hp h2 (by decide) (by positivity))⟩
  | cons j w ih =>
    rw [List.length_cons] at hlen
    rw [List.sum_cons] at mass
    have hj := pos j (by simp)
    let k := min d (j-1)
    let c := j-k
    let i := n-c
    let f := d-k
    have hc : 0 < c := by unfold c k; omega
    have hn : n=i+c := by unfold i c k; omega
    have hd : d=f+k := by unfold f k; omega
    have he : c+k=j := by unfold c k; omega
    have hl : w.length ≤ i := by
      have hw : w.length ≤ w.sum := by
        clear ih
        have aux : ∀ v : List ℕ, (∀ a ∈ v, 0 < a) → v.length ≤ v.sum := by
          intro v hv
          induction v with
          | nil => simp
          | cons a v hi =>
            have hr := hv a (by simp)
            have hs := hi (fun b hb => hv b (by simp [hb]))
            rw [List.length_cons,List.sum_cons]
            omega
        exact aux w (fun x hx => pos x (by simp [hx]))
      unfold i c k
      omega
    have hmass : w.sum ≤ i+f := by omega
    have hu := ih (n:=i) (d:=f) (fun x hx => pos x (by simp [hx])) hl hmass
    have hb := padded_step (i:=i) hm hc k
    rw [he] at hb
    let v := digitCol m w (1,z)
    change (m:ℤ)^d*((j:ℤ)*v.1 + m*v.2) ≤ _ ∧ (m:ℤ)^d*((m:ℤ)*v.1) ≤ _
    rw [hn,hd]
    refine ⟨scale_pair hu.1 hu.2 hb.1,?_⟩
    have h' := scale_pair (j:=0) (k:=k) (c:=(units m (i+c)).2) hu.2 hu.1
      (by simpa using hb.2)
    simpa [v] using h'

end Boomerang.Projection

namespace Boomerang.Projection
variable {m n d p : ℕ}

def resonates (m p : ℕ) (w : List ℕ) : Prop :=
  primeFactor p (digitCol m w (1,0)).1 ∨
  (passes m w ∧ primeFactor p ((digitCol m w (1,0)).1 - (digitCol m w (1,0)).2)) ∨
  (passes m w.reverse ∧ primeFactor p (digitCol m w (1,1)).1)

lemma prime_short (hm : 0 < m) (w : List ℕ) (pos : ∀ j ∈ w, 0 < j)
    (hlen : w.length ≤ n) (mass : w.sum ≤ n+d) (hd : resonates m p w) :
    m^d*p ≤ (m+1)^d*(units m n).1 := by
  let u := digitCol m w (1,0)
  let v := digitCol m w (1,1)
  have h0 := short_column hm w pos hlen mass 0 (by decide)
  have h1 := short_column hm w pos hlen mass 1 (by decide)
  obtain ⟨hu,hc,hv,_,_⟩ := digit_bounds m w pos
  change 0 < u.1 at hu
  change 0 ≤ u.2 at hc
  change 0 < v.1 at hv
  let A : ℤ := ((m:ℤ)+1)^d * (units m n).1
  have ha : (m:ℤ)^d*u.1 ≤ A := h0.1
  have hb : (m:ℤ)^d*u.2 ≤ A := h0.2.trans
    (mul_le_mul_of_nonneg_left (by exact_mod_cast (unit_order hm n).1) (by positivity))
  have ht : (m:ℤ)^d*v.1 ≤ A := h1.1
  suffices ∃ t : ℤ, 0 < t ∧ (p:ℤ) ∣ t ∧ (m:ℤ)^d*t ≤ A by
    obtain ⟨t,hh,dv,h⟩ := this
    have h' := (mul_le_mul_of_nonneg_left (Int.le_of_dvd hh dv)
      (show 0 ≤ (m:ℤ)^d by positivity)).trans h
    unfold A at h'
    exact_mod_cast h'
  rcases hd with h|⟨_,h⟩|⟨_,h⟩
  · exact ⟨u.1,hu,h.2,ha⟩
  · change primeFactor p (u.1-u.2) at h
    rcases lt_or_gt_of_ne (sub_ne_zero.mp h.1) with hl|hl
    · refine ⟨u.2-u.1,sub_pos.mpr hl,?_,?_⟩
      · rw [← neg_sub,dvd_neg]
        exact h.2
      · exact (mul_le_mul_of_nonneg_left (by omega : u.2-u.1 ≤ u.2) (by positivity)).trans hb
    · exact ⟨u.1-u.2,sub_pos.mpr hl,h.2,
        (mul_le_mul_of_nonneg_left (by omega : u.1-u.2 ≤ u.1) (by positivity)).trans ha⟩
  · exact ⟨v.1,hv,h.2,ht⟩

theorem long_block (hm : 0 < m) (h : blockPrime p m) (limit : 2*(m-1) = n+d)
    (large : (m+1)^d*(units m n).1 < m^d*p) :
    ∃ w : List ℕ, fits m w ∧ resonates m p w ∧ n < w.length := by
  obtain ⟨w,hf,hd⟩ := h
  refine ⟨w,hf,hd,?_⟩
  have ht := total_sum w
  obtain ⟨_,pos,h1,h2⟩ := hf
  by_contra! hle
  exact (not_le.mpr large) (prime_short hm w pos hle (by omega) hd)

lemma full_digits {w : List ℕ} (pos : ∀ j ∈ w, 0 < j) (h : w.sum ≤ w.length) :
    w = List.replicate w.length 1 := by
  induction w with
  | nil => rfl
  | cons j w ih =>
    have hj := pos j (by simp)
    rw [List.sum_cons,List.length_cons] at h
    have ht := ih (fun x hx => pos x (by simp [hx])) (by omega)
    have hs : w.sum = w.length := by
      conv_lhs => rw [ht]
      simp
    rw [List.length_cons,List.replicate_succ]
    exact congrArg₂ List.cons (by omega) ht

lemma ones_even (i : ℕ) :
    let w := List.replicate (2*i) 1
    totals w = (i,i) ∧ 2*(pairs w).2 + i = i*i := by
  induction i with
  | zero => simp [totals,pairs]
  | succ i ih =>
    obtain ⟨h1,h2⟩ := ih
    rw [show 2*(i+1)=2*i+2 by omega]
    simp only [List.replicate_succ,totals_cons,pairs,h1]
    exact ⟨trivial, by nlinarith only [h2]⟩

def centralValue (m : ℕ) : ℤ :=
  (digitCol m (List.replicate (2*(m-1)) 1) (1,0)).1

theorem sole_long (hm : 3 ≤ m) (h : blockPrime p m)
    (large : (m+1)*(units m (2*m-3)).1 < m*p) :
    (p:ℤ) ∣ centralValue m := by
  obtain ⟨w,hf,hd,hl⟩ := long_block (by omega : 0 < m) h
    (show 2*(m-1) = (2*m-3)+1 by omega) (by simpa using large)
  obtain ⟨_,pos,h1,h2⟩ := hf
  have hs := total_sum w
  have hfull := full_digits pos (by omega)
  have hsum : w.sum = w.length := by
    conv_lhs => rw [hfull]
    simp
  rw [show w.length=2*(m-1) by omega] at hfull
  subst w
  have hb : ¬passes m (List.replicate (2*(m-1)) 1) := by
    obtain ⟨ht,hp⟩ := ones_even (m-1)
    intro pass
    have hh := pass.1
    rw [ht] at hh
    simp only at hh
    nlinarith [show m-1+1=m by omega]
  rcases hd with h|⟨h,_⟩|⟨h,_⟩
  · exact h.2
  · exact (hb h).elim
  · rw [List.reverse_replicate] at h
    exact (hb h).elim

lemma unit_lower (hm : 3 ≤ m) (i : ℕ) : 3^i ≤ (units m i).1 := by
  induction i with
  | zero => simp [units]
  | succ i ih =>
    have h := (unit_order (by omega : 0 < m) (i+1)).1
    rw [units] at h ⊢
    rw [pow_succ, mul_comm]
    exact (Nat.mul_le_mul hm ih).trans h

lemma large_cube (hm : 3 ≤ m) (large : (m+1)*(units m (2*m-3)).1 < m*p) :
    3^(2*(m-1)) < (m*(m*p-1))^3 := by
  have ha : 3^(2*(m-1)) < m*p := by
    rw [show 2*(m-1)=(2*m-3)+1 by omega,pow_succ,mul_comm]
    exact lt_of_le_of_lt (Nat.mul_le_mul (by omega) (unit_lower hm _)) large
  have hb : m*p ≤ m*(m*p-1) := by
    have hh : 2 ≤ m*p := by
      have h : 0 < (3:ℕ)^(2*(m-1)) := by positivity
      omega
    have hl := Nat.mul_le_mul_right (m*p-1) (show 2 ≤ m by omega)
    omega
  exact lt_of_lt_of_le (ha.trans_le hb) (Nat.le_self_pow (by decide) _)

end Boomerang.Projection

namespace Boomerang
open Projection

theorem prime_power_central {b m p e : ℕ}
    (hb : 0 < b) (hm : 3 ≤ m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : (m+1)*(units m (2*m-3)).1 < m*p)
    (clear : ¬ (p:ℤ) ∣ centralValue m) :
    a (b*(b+1)) = 2*(b+1) :=
  prime_power_blocks hb (by omega) hp he form (large_cube hm large) (fun h => clear (sole_long hm h large))

end Boomerang

#print Boomerang.Projection.long_block
#print axioms Boomerang.Projection.long_block
#print Boomerang.prime_power_central
#print axioms Boomerang.prime_power_central

namespace Boomerang.Projection

def allOnes (m i : ℕ) : Vec := digitCol m (List.replicate i 1) (1,0)

lemma allOnes_next (m i : ℕ) :
    allOnes m (i+1) =
    ((allOnes m i).1+m*(allOnes m i).2,(m:ℤ)*(allOnes m i).1) := by
  simp [allOnes,digitCol,col,List.replicate_succ,act]

lemma allOnes_pos (m i : ℕ) : 0 < (allOnes m i).1 ∧ 0 ≤ (allOnes m i).2 := by
  induction i with
  | zero => exact ⟨by change (0:ℤ) < 1; decide,le_rfl⟩
  | succ i ih =>
    rw [allOnes_next]
    simp only
    obtain ⟨h1,h2⟩ := ih
    exact ⟨by positivity,by positivity⟩

lemma odd_ratio (m i : ℕ) :
    (m:ℤ)*(allOnes m (2*i+1)).1 ≤ ((i:ℤ)+1)*(allOnes m (2*i+1)).2 := by
  induction i with
  | zero => simp [allOnes,digitCol,col,act]
  | succ i ih =>
    rw [show 2*(i+1)+1 = 2*i+1+1+1 by omega,allOnes_next,allOnes_next]
    simp only [Nat.cast_succ]
    have h := (allOnes_pos m (2*i+1)).1
    have hh := mul_le_mul_of_nonneg_left ih (show 0 ≤ (m:ℤ)^2 by positivity)
    linarith only [hh,show 0 ≤ ((i:ℤ)+1)*m*(allOnes m (2*i+1)).1 by positivity]

lemma units_as_column (m i : ℕ) :
    digitCol m (List.replicate i 1) (1,1) =
    (((units m i).1:ℤ),((units m i).2:ℤ)) := by
  induction i with
  | zero => rfl
  | succ i ih =>
    rw [List.replicate_succ,units]
    change act (1,m) (digitCol m (List.replicate i 1) (1,1)) = _
    rw [ih]
    simp [act]

lemma units_as_sum (m i : ℕ) :
    ((units m i).1:ℤ) = (allOnes m i).1 + (allOnes m i).2 := by
  have h := transpose (fun j => (j,m)) (List.replicate i 1) (1,1) (1,0)
  rw [List.reverse_replicate] at h
  change dot (1,0) (digitCol m (List.replicate i 1) (1,1)) =
    dot (1,1) (allOnes m i) at h
  rw [units_as_column] at h
  simpa [dot] using h

theorem central_comparison {m : ℕ} (hm : 3 ≤ m) :
    ((m:ℤ)+1)*(units m (2*m-3)).1 ≤ 2*centralValue m := by
  let i := 2*m-3
  let x := (allOnes m i).1
  let y := (allOnes m i).2
  have h1 : 0 < x := (allOnes_pos m i).1
  have h2 : 0 ≤ y := (allOnes_pos m i).2
  have h3 : (m:ℤ)*x ≤ (↑(m-2:ℕ)+1)*y := by
    have h := odd_ratio m (m-2)
    rw [show 2*(m-2)+1=i by unfold i; omega] at h
    exact h
  have hxy : x ≤ y := by
    have ht : ((m-2:ℕ):ℤ)+1 ≤ m := by omega
    exact le_of_mul_le_mul_left (h3.trans (mul_le_mul_of_nonneg_right ht h2))
      (show (0:ℤ) < m by omega)
  have he : centralValue m = x+m*y := by
    change (allOnes m (2*(m-1))).1 = _
    rw [show 2*(m-1)=i+1 by unfold i; omega,allOnes_next]
  rw [units_as_sum,he]
  change ((m:ℤ)+1)*(x+y) ≤ 2*(x+m*y)
  nlinarith [mul_le_mul_of_nonneg_left hxy (show 0 ≤ (m:ℤ)-1 by omega)]

end Boomerang.Projection

namespace Boomerang
open Projection

theorem prime_power_continuant {b m p e : ℕ}
    (hb : 0 < b) (hm : 3 ≤ m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : centralValue m < (p:ℤ)) :
    a (b*(b+1)) = 2*(b+1) := by
  have hpos : 0 < centralValue m := (allOnes_pos m (2*(m-1))).1
  apply prime_power_central hb hm hp he form
  · have ht := central_comparison hm
    have h : ((m:ℤ)+1)*(units m (2*m-3)).1 < m*(p:ℤ) := by
      nlinarith [show (3:ℤ) ≤ m by omega]
    exact_mod_cast h
  · intro hd
    exact (not_le.mpr large) (Int.le_of_dvd hpos hd)

end Boomerang

#print Boomerang.Projection.central_comparison
#print axioms Boomerang.Projection.central_comparison
#print Boomerang.prime_power_continuant
#print axioms Boomerang.prime_power_continuant

/-! Only a linear number of projected strings above the second cutoff. -/
namespace Boomerang.Projection
variable {m p : ℕ}

def singleTwo (k i : ℕ) : List ℕ :=
  List.replicate i 1 ++ 2 :: List.replicate (k-1-i) 1

def nearWords (m : ℕ) : List (List ℕ) :=
  let n := 2*m-3
  List.replicate (n+1) 1 :: List.replicate n 1 ::
    (List.range n).map (singleTwo n)

def nearProduct (m : ℕ) : ℕ :=
  ((nearWords m).map (fun w =>
    if (totals w).1 < m ∧ (totals w).2 < m then blockValue m w else 1)).prod

lemma pos_length (w : List ℕ) (pos : ∀ j ∈ w, 0 < j) : w.length ≤ w.sum := by
  induction w with
  | nil => simp
  | cons j w ih =>
    have h := pos j (by simp)
    have ht := ih (fun i hi => pos i (by simp [hi]))
    rw [List.length_cons,List.sum_cons]
    omega

lemma one_extra (w : List ℕ) (pos : ∀ j ∈ w, 0 < j) (hs : w.sum = w.length + 1) :
    ∃ i < w.length, w = singleTwo w.length i := by
  induction w with
  | nil => simp at hs
  | cons j w ih =>
    have hj := pos j (by simp)
    have ht : ∀ i ∈ w, 0 < i := fun i hi => pos i (by simp [hi])
    have hw := pos_length w ht
    rw [List.length_cons,List.sum_cons] at hs
    by_cases h : j=1
    · obtain ⟨i,hi,he⟩ := ih ht (by omega)
      refine ⟨i+1,by simp [hi],?_⟩
      rw [List.length_cons,singleTwo,List.replicate_succ,List.cons_append]
      unfold singleTwo at he
      rw [h,show w.length+1-1-(i+1)=w.length-1-i by omega]
      exact congrArg (List.cons 1) he
    · refine ⟨0,by simp,?_⟩
      rw [List.length_cons,singleTwo,show j=2 by omega]
      simpa using congrArg (List.cons 2) (full_digits ht (by omega))

lemma near_mem (hm : 3 ≤ m) {w : List ℕ} (hf : fits m w) (hl : 2*m-4 < w.length) :
    w ∈ nearWords m := by
  obtain ⟨_,pos,h1,h2⟩ := hf
  have len := pos_length w pos
  have hs := total_sum w
  change w ∈ List.replicate (2*m-3+1) 1 :: List.replicate (2*m-3) 1 ::
    (List.range (2*m-3)).map (singleTwo (2*m-3))
  rw [List.mem_cons,List.mem_cons]
  by_cases hu : w.sum = w.length
  · have he := full_digits pos hu.le
    rcases (show w.length=2*m-3+1 ∨ w.length=2*m-3 by omega) with h|h
    · left; rwa [h] at he
    · right; left; rwa [h] at he
  · obtain ⟨i,hi,he⟩ := one_extra w pos (by omega)
    rw [show w.length=2*m-3 by omega] at hi he
    exact Or.inr (Or.inr (List.mem_map.mpr ⟨i,List.mem_range.mpr hi,he.symm⟩))

lemma divides_block {w : List ℕ} (h : resonates m p w) : p ∣ blockValue m w := by
  have aux {z : ℤ} (hz : primeFactor p z) : p ∣ z.natAbs := by
    simpa using Int.natAbs_dvd_natAbs.mpr hz.2
  unfold blockValue
  dsimp only
  rcases h with h|⟨h1,h⟩|⟨h1,h⟩
  · exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (aux h) _) _
  · rw [ite_eq_left h1]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (aux h) _) _
  · rw [ite_eq_left h1]
    exact dvd_mul_of_dvd_right (aux h) _

theorem near_dvd (hm : 3 ≤ m) (h : blockPrime p m)
    (large : (m+1)^2*(units m (2*m-4)).1 < m^2*p) : p ∣ nearProduct m := by
  obtain ⟨w,hf,hd,hl⟩ := long_block (by omega : 0 < m) h
    (show 2*(m-1) = (2*m-4)+2 by omega) large
  have hw := near_mem hm hf hl
  apply dvd_trans (divides_block hd)
  apply divides_entries
  exact List.mem_map.mpr ⟨w,hw,ite_eq_left hf.2.2⟩

lemma near_cube (hm : 3 ≤ m) (large : (m+1)^2*(units m (2*m-4)).1 < m^2*p) :
    3^(2*(m-1)) < (m*(m*p-1))^3 := by
  have hlow := unit_lower hm (2*m-4)
  have hbase : 3^(2*m-4) < p := by
    by_contra! hle
    have h := Nat.mul_le_mul (Nat.pow_le_pow_left (Nat.le_succ m) 2) (hle.trans hlow)
    exact (not_le.mpr large) h
  have hmp : 2 ≤ m*p := by
    have hh : 1 ≤ p := Nat.zero_lt_of_lt hbase
    nlinarith
  have h1 : p ≤ m*(m*p-1) := by
    have h2 := Nat.mul_le_mul_right (m*p-1) (show 2 ≤ m by omega)
    have h3 := Nat.le_mul_of_pos_left p (by omega : 0 < m)
    omega
  have h2 : 2*(m-1) ≤ (2*m-4)*3 := by omega
  calc
    _ ≤ (3:ℕ)^((2*m-4)*3) := Nat.pow_le_pow_right (by decide) h2
    _ = ((3:ℕ)^(2*m-4))^3 := pow_mul _ _ _
    _ < _ := Nat.pow_lt_pow_left (hbase.trans_le h1) (by decide)

end Boomerang.Projection

namespace Boomerang
open Projection

theorem prime_power_near {b m p e : ℕ}
    (hb : 0 < b) (hm : 3 ≤ m) (hp : p.Prime) (he : 0 < e)
    (form : b = m*p^e ∨ b+1 = m*p^e)
    (large : (m+1)^2*(units m (2*m-4)).1 < m^2*p)
    (clear : ¬ p ∣ nearProduct m) :
    a (b*(b+1)) = 2*(b+1) :=
  prime_power_blocks hb (by omega) hp he form (near_cube hm large)
    (fun h => clear (near_dvd hm h large))

end Boomerang

#print Boomerang.Projection.near_dvd
#print axioms Boomerang.Projection.near_dvd
#print Boomerang.prime_power_near
#print axioms Boomerang.prime_power_near

namespace Boomerang
open Projection

lemma small_factor_list {p t : ℕ} (hp : p.Prime) (hl : t < p) (l : List ℕ)
    (h : l.all (fun x => decide (0 < x ∧ x ≤ t)) = true) :
    ¬ p ∣ l.prod := by
  induction l with
  | nil => exact hp.not_dvd_one
  | cons x l ih =>
    simp only [List.all_cons,Bool.and_eq_true,decide_eq_true_eq] at h
    rw [List.prod_cons,hp.dvd_mul]
    rintro (hd|hd)
    · exact (not_le.mpr hl) ((Nat.le_of_dvd h.1.1 hd).trans h.1.2)
    · exact ih h.2 hd

lemma near_from_factors {b m p e t : ℕ} (hb : 0 < b) (hm : 3 ≤ m)
    (hp : p.Prime) (he : 0 < e) (form : b = m*p^e ∨ b+1 = m*p^e)
    (hl : t < p) (limit : (m+1)^2*(units m (2*m-4)).1 < m^2*(t+1))
    (l : List ℕ) (h : l.all (fun x => decide (0 < x ∧ x ≤ t)) = true)
    (dv : nearProduct m ∣ l.prod) :
    a (b*(b+1)) = 2*(b+1) := by
  apply prime_power_near hb hm hp he form (limit.trans_le (Nat.mul_le_mul_left _ hl))
  exact fun hd => small_factor_list hp hl l h (hd.trans dv)

end Boomerang

namespace Boomerang

private def thirteenFactors : List ℕ :=
  [41,19827308581104102535795241,44206949188779375079398240,
   44441614001295296285221919,44626463881687395552860199,44765880447161843926891040,
   44863168379446389089441079,44920633757815448500509839,2,
   22469819360795164649974320,401,263699431391741285290037,
   15864194544907596801407557,44920633757815448500509839,44863168379446389089441079,
   44765880447161843926891040,44626463881687395552860199,44441614001295296285221919]

set_option maxHeartbeats 1000000 in
theorem thirteen_prime_large {b p e : ℕ} (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 13*p^e ∨ b+1 = 13*p^e)
    (large : 44920633757815448500509839 < p) :
    a (b*(b+1)) = 2*(b+1) := by
  apply near_from_factors hb (by decide : 3 ≤ 13) hp he form large
    (by decide +kernel) thirteenFactors (by decide +kernel)
  decide +kernel

end Boomerang

#print Boomerang.thirteen_prime_large
#print axioms Boomerang.thirteen_prime_large

namespace Boomerang

private def nineteenFactors : List ℕ :=
  [10877,1507238875308856982802628172628878982736621,8,
   78111386801717048568481701554777304198724194,173,3621393588433840886671306881395530335881603,
   9,69764681785175191903613322257960021447814151,8,
   78631192906774821821614076662951042022319434,9,70001806286616970521154886066335493262047527,
   2239,281729787836341681598793241736810722187353,8,
   78923546361494207499031953273086977915094178,73,8654917614937177120657239017502817586738623,
   9,70228833749164429436942381695211694470643223,8,
   79017837773942594050639108024176349019338346,25,59134478394269350150397420255289297579133267,
   17,12592738557273661702924104587965344421701067,9,
   70228833749164429436942381695211694470643223,73,8654917614937177120657239017502817586738623,
   8,78923546361494207499031953273086977915094178,2239,
   281729787836341681598793241736810722187353,9,70001806286616970521154886066335493262047527,
   8,78631192906774821821614076662951042022319434,9,
   69764681785175191903613322257960021447814151,173,3621393588433840886671306881395530335881603]

set_option maxHeartbeats 1000000 in
theorem nineteen_prime_large {b p e : ℕ} (hb : 0 < b) (hp : p.Prime) (he : 0 < e)
    (form : b = 19*p^e ∨ b+1 = 19*p^e)
    (large : 82296211229863015090577420122963843244615222 < p) :
    a (b*(b+1)) = 2*(b+1) := by
  apply near_from_factors hb (by decide : 3 ≤ 19) hp he form large
    (by decide +kernel) nineteenFactors (by decide +kernel)
  decide +kernel

end Boomerang

#print Boomerang.nineteen_prime_large
#print axioms Boomerang.nineteen_prime_large

namespace Boomerang.Projection.Cyclic
variable {p q e T : ℕ}

def tr (f : ℕ → Vec) (rs : List ℕ) : ℤ :=
  (col f rs (1,0)).1 + (col f rs (0,1)).2

def scale (f : ℕ → Vec) (rs : List ℕ) : ℤ :=
  (rs.map (fun r => (f r).2)).prod

lemma linear (f : ℕ → Vec) (rs : List ℕ) (v : Vec) :
    col f rs v =
      (v.1*(col f rs (1,0)).1 + v.2*(col f rs (0,1)).1,
       v.1*(col f rs (1,0)).2 + v.2*(col f rs (0,1)).2) := by
  induction rs with
  | nil => simp [col]
  | cons r rs ih =>
    change act (f r) (col f rs v) = (_, _)
    rw [ih]
    simp only [col,List.foldr_cons,act,Prod.mk.injEq]
    constructor <;> ring

lemma rotate (f : ℕ → Vec) (a b : List ℕ) : tr f (a++b) = tr f (b++a) := by
  unfold tr
  simp only [Five.col_append]
  rw [linear f a (col f b (1,0)),linear f a (col f b (0,1)),
    linear f b (col f a (1,0)),linear f b (col f a (0,1))]
  ring

lemma det (f : ℕ → Vec) (rs : List ℕ) :
    (col f rs (1,0)).1 * (col f rs (0,1)).2 -
    (col f rs (1,0)).2 * (col f rs (0,1)).1 =
      (-1:ℤ)^rs.length * scale f rs ^ 2 := by
  induction rs with
  | nil => norm_num [col,scale]
  | cons i rs ih =>
    have hs : scale f (i::rs) = (f i).2 * scale f rs := by simp [scale]
    rw [hs,List.length_cons,pow_succ]
    simp only [col,List.foldr_cons,act] at ih ⊢
    linear_combination -(f i).2^2 * ih

lemma characteristic (f : ℕ → Vec) (rs : List ℕ) (u : ℤ)
    (h : col f rs (1,1) = (u,u)) :
    u * tr f rs = u^2 + (-1:ℤ)^rs.length * scale f rs ^ 2 := by
  rw [linear] at h
  simp only [one_mul,Prod.mk.injEq] at h
  rw [← det]
  unfold tr
  linear_combination (u-(col f rs (0,1)).2) * h.1 + (col f rs (0,1)).1 * h.2

lemma light_coeff (hp : p.Prime) (hq : q=p^e) (i : ℕ) (hi : p ≤ den q i) :
    IsCoprime (p:ℤ) (num q i:ℤ) ∧ (p:ℤ) ∣ (den q i:ℤ)*T := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have hd : p ∣ den q i := by
    obtain ⟨k,_,hk⟩ := (Nat.dvd_prime_pow hp).mp (show den q i ∣ p^e from hq ▸ den_dvd q i)
    cases k with
    | zero => simp only [pow_zero] at hk; have := hp.one_lt; omega
    | succ k => rw [hk,pow_succ]; exact dvd_mul_left _ _
  refine ⟨Nat.isCoprime_iff_coprime.mpr ?_,dvd_mul_of_dvd_left (by exact_mod_cast hd) _⟩
  exact (Nat.Coprime.of_dvd_right hd
    (Nat.coprime_div_gcd_div_gcd (Nat.gcd_pos_of_pos_right i hq0))).symm


lemma peel (hp : p.Prime) (hq : q=p^e) (a b : List ℕ) (i : ℕ)
    (hi : p ≤ den q i)
    (h : (p:ℤ) ∣ (col (Projection.norm q T) (a ++ i::b) (1,0)).1) :
    (p:ℤ) ∣ (col (Projection.norm q T) a (1,0)).1 ∨
    (p:ℤ) ∣ (col (Projection.norm q T) b (1,0)).1 := by
  let f := Projection.norm q T
  obtain ⟨hc,hd⟩ := light_coeff (T:=T) hp hq i hi
  let X := col f a (1,0)
  let Y := col f a (0,1)
  let Z := col f b (1,0)
  have dvd : (p:ℤ) ∣ (num q i:ℤ) * (X.1 * Z.1) := by
    rw [Five.col_append] at h
    change (p:ℤ) ∣ (col f a (act (f i) Z)).1 at h
    rw [linear] at h
    change (p:ℤ) ∣ ((num q i:ℤ)*Z.1 + den q i*(T:ℤ)*Z.2)*X.1 +
        (den q i*(T:ℤ)*Z.1)*Y.1 at h
    convert dvd_sub h (dvd_mul_of_dvd_left hd (Z.2*X.1+Z.1*Y.1)) using 1
    ring
  exact (Nat.prime_iff_prime_int.mp hp).dvd_or_dvd (hc.dvd_of_dvd_mul_left dvd)

lemma trace_peel (hp : p.Prime) (hq : q=p^e) (i : ℕ) (rs : List ℕ)
    (hi : p ≤ den q i)
    (h : (p:ℤ) ∣ tr (Projection.norm q T) (i::rs)) :
    (p:ℤ) ∣ (col (Projection.norm q T) rs (1,0)).1 := by
  obtain ⟨hc,hd⟩ := light_coeff (T:=T) hp hq i hi
  apply hc.dvd_of_dvd_mul_left
  let x := col (Projection.norm q T) rs (1,0)
  let y := col (Projection.norm q T) rs (0,1)
  change (p:ℤ) ∣ (num q i:ℤ)*x.1 + den q i*(T:ℤ)*x.2 + den q i*(T:ℤ)*y.1 at h
  change (p:ℤ) ∣ (num q i:ℤ)*x.1
  convert dvd_sub h (dvd_mul_of_dvd_left hd (x.2+y.1)) using 1
  ring

def pole (p q T : ℕ) (w : List ℕ) : Prop :=
  w ≠ [] ∧ (∀ r ∈ w, q ∣ r) ∧
    (p:ℤ) ∣ (digitCol T (w.map (num q)) (1,0)).1

lemma entire (hp : p.Prime) (hq : q=p^e) (a : List ℕ)
    (ha : ∀ r ∈ a, den q r < p)
    (h : (p:ℤ) ∣ (col (Projection.norm q T) a (1,0)).1) :
    pole p q T a := by
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  refine ⟨?_, fun r hr => (den_one hq0 r).mp (unit_digit hp hq (ha r hr)).1, ?_⟩
  · rintro rfl
    exact factor_not_one hp ⟨one_ne_zero,h⟩
  rw [← high_col hp hq T a ha]
  suffices col (proj q p T) a (1,0) = col (Projection.norm q T) a (1,0) by rw [this]; exact h
  clear h
  induction a with
  | nil => rfl
  | cons i rs ih =>
    change act (proj q p T i) (col _ rs (1,0)) = act _ (col _ rs (1,0))
    rw [ih (fun r hr => ha r (by simp [hr]))]
    simp [proj,ha i (by simp)]

lemma locate (hp : p.Prime) (hq : q=p^e) (rs : List ℕ)
    (h : (p:ℤ) ∣ (col (Projection.norm q T) rs (1,0)).1) :
    ∃ x w y, rs = x ++ w ++ y ∧ pole p q T w ∧
      (x = [] ∨ ∃ u r, x = u ++ [r] ∧ ¬ q ∣ r) ∧
      (y = [] ∨ ∃ r v, y = r :: v ∧ ¬ q ∣ r) := by
  by_cases hit : ∃ r ∈ rs, p ≤ den q r
  · obtain ⟨a,i,b,hs,ha,hi⟩ := light_split q p rs hit
    rw [hs] at h ⊢
    have hi₀ : ¬ q ∣ i := by
      intro hv
      rw [(den_one (hq.symm ▸ pow_pos hp.pos e) i).mpr hv] at hi
      exact hp.one_lt.not_ge hi
    rcases peel hp hq a b i hi h with h1|h2
    · exact ⟨[],a,i::b,rfl,entire hp hq a ha h1, Or.inl rfl, Or.inr ⟨i,b,rfl,hi₀⟩⟩
    · obtain ⟨x,w,y,hw,hp',hx,hy⟩ := locate hp hq b h2
      refine ⟨a ++ i::x,w,y,by simp [hw],hp',Or.inr ?_,hy⟩
      rcases hx with rfl|⟨u,r,hx,hr⟩
      · exact ⟨a,i,rfl,hi₀⟩
      · exact ⟨a ++ i::u,r,by simp [hx],hr⟩
  · push Not at hit
    exact ⟨[],rs,[],by simp,entire hp hq rs hit h,Or.inl rfl,Or.inl rfl⟩
termination_by rs.length
decreasing_by rw [hs,List.length_append,List.length_cons]; omega

theorem trace_block (hp : p.Prime) (hq : q=p^e) (rs : List ℕ)
    (h : (p:ℤ) ∣ tr (Projection.norm q T) rs)
    (a b : List ℕ) (i : ℕ) (split : rs = a ++ i::b) (hi : ¬ q ∣ i) :
    ∃ x w y, b ++ a = x ++ w ++ y ∧ pole p q T w ∧
      (x = [] ∨ ∃ u r, x = u ++ [r] ∧ ¬ q ∣ r) ∧
      (y = [] ∨ ∃ r v, y = r :: v ∧ ¬ q ∣ r) := by
  rw [split,rotate,List.cons_append] at h
  have hl : p ≤ den q i := by
    by_contra! hu
    exact hi ((den_one (hq.symm ▸ pow_pos hp.pos e) i).mp (unit_digit hp hq hu).1)
  exact locate hp hq _ (trace_peel hp hq _ _ hl h)

#print trace_block
#print axioms trace_block

/-- Divisibility of both the normalized eigenvalue u and its complementary factor
by p suffices for a maximal vanishing high block. -/
theorem return_block (hp : p.Prime) (hq : q=p^e) (rs : List ℕ)
    (u : ℤ) (hu : u ≠ 0) (hret : col (Projection.norm q T) rs (1,1) = (u,u))
    (hu₁ : (p:ℤ) ∣ u) (hu₂ : u * p ∣ scale (Projection.norm q T) rs ^ 2)
    (a b : List ℕ) (i : ℕ) (split : rs = a ++ i::b) (hi : ¬ q ∣ i) :
    ∃ x w y, b ++ a = x ++ w ++ y ∧ pole p q T w ∧
      (x = [] ∨ ∃ u r, x = u ++ [r] ∧ ¬ q ∣ r) ∧
      (y = [] ∨ ∃ r v, y = r :: v ∧ ¬ q ∣ r) := by
  apply trace_block hp hq rs _ a b i split hi
  have hv := characteristic _ _ _ hret
  obtain ⟨v,hv'⟩ := hu₂
  have ht : tr (Projection.norm q T) rs = u + p * ((-1:ℤ)^rs.length * v) := by
    apply mul_left_cancel₀ hu
    rw [hv,hv']
    ring
  rw [ht]
  exact dvd_add hu₁ (dvd_mul_right _ _)

#print return_block
#print axioms return_block
end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

def units275 (r : ℕ) : ℕ :=
  if 25 ∣ r then 6*(r/25) else if 5 ∣ r then 1 else 0

lemma high275 {r : ℕ} (hr : 0 < r) (hq : 25 ∣ r) :
    6 ≤ units275 r ∧ 25 * units275 r = 6*r := by
  rw [units275, ite_eq_left hq]
  omega

lemma factor275 (r : ℕ) (hr : 0 < r) :
    (5:ℤ)^2 ∣ (5:ℤ)^(units275 r) * (Projection.norm 25 3036 r).2 := by
  by_cases hq : 25 ∣ r
  · exact dvd_mul_of_dvd_left (pow_dvd_pow 5 (le_trans (by decide : 2 ≤ 6) (high275 hr hq).1)) _
  by_cases hp : 5 ∣ r
  · have hv : 5 ≤ den 25 r := by
      by_contra! hh
      exact hq ((den_one (by decide : 0 < 25) r).mp
        ((below_prime (by decide : Nat.Prime 5) (by decide : 25 = 5^2) r).mp hh))
    have hd := (light_coeff (T:=3036) (by decide : Nat.Prime 5)
        (by decide : 25 = 5^2) r hv).2
    rw [units275,ite_eq_right hq,ite_eq_left hp,pow_one,pow_two]
    exact mul_dvd_mul (dvd_refl _) hd
  · have hg : Nat.gcd r 25 = 1 := by
      have hc : Nat.Coprime r 5 := ((Nat.Prime.coprime_iff_not_dvd (by decide : Nat.Prime 5)).mpr hp).symm
      exact (hc.pow_right 2).gcd_eq_one
    simp [units275,hq,hp,Projection.norm,den,hg]

lemma pole275 (w : List ℕ) (hr : ∀ r ∈ w, 0 < r) (hw : pole 5 25 3036 w) :
    19 ≤ (w.map units275).sum := by
  have hv := fun r h => high275 (hr r h) (hw.2.1 r h)
  have hn := hw.1
  have hd := hw.2.2
  by_contra! hs
  have hl : w = [25] ∨ w = [50] ∨ w = [75] ∨ w = [25,25] ∨
      w = [25,50] ∨ w = [50,25] ∨ w = [25,25,25] := by
    match w with
    | [] => exact False.elim (hn rfl)
    | [r] =>
      have := hv r (by simp)
      simp at hs ⊢
      omega
    | [r,s] =>
      have hx := hv r (by simp)
      have hy := hv s (by simp)
      simp at hs ⊢
      omega
    | [r,s,t] =>
      have hx := hv r (by simp)
      have hy := hv s (by simp)
      have hz := hv t (by simp)
      simp at hs ⊢
      omega
    | r::s::t::u::ws =>
      have hx := hv r (by simp)
      have hy := hv s (by simp)
      have hz := hv t (by simp)
      have hu := hv u (by simp)
      simp at hs
      omega
  rcases hl with rfl|rfl|rfl|rfl|rfl|rfl|rfl <;> exact (by decide : ¬ _ ) hd

lemma trace_of_denominator {p z : ℕ} (f : ℕ → Vec) (rs : List ℕ)
    (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (p:ℤ) a) (hb : IsCoprime (p:ℤ) b)
    (hret : col f rs (1,1) = (u,u))
    (hratio : (p:ℤ)^z * (u*b) = scale f rs * a)
    (hd : (p:ℤ)^(z+1) ∣ scale f rs) (hp : 0 < p) :
    (p:ℤ) ∣ tr f rs := by
  have hpu : (p:ℤ) ∣ u := by
    apply hb.dvd_of_dvd_mul_right
    apply (mul_dvd_mul_iff_left (show (p:ℤ)^z ≠ 0 by positivity)).mp
    rw [hratio, ← pow_succ]
    exact dvd_mul_of_dvd_left hd _
  have ht := characteristic f rs u hret
  have hv : (tr f rs - u) * a = (-1:ℤ)^rs.length * scale f rs * p^z * b := by
    apply mul_left_cancel₀ hu
    linear_combination a * ht - ((-1:ℤ)^rs.length * scale f rs) * hratio
  have hpt : (p:ℤ) ∣ tr f rs - u := by
    apply ha.dvd_of_dvd_mul_right
    rw [hv]
    have he : (p:ℤ) ∣ scale f rs :=
      dvd_trans (dvd_pow_self _ (Nat.succ_ne_zero z)) hd
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_of_dvd_right he _) _) _
  simpa using dvd_add hpt hpu

lemma trace_of_numerator {p z : ℕ} (f : ℕ → Vec) (rs : List ℕ)
    (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (p:ℤ) a) (hb : IsCoprime (p:ℤ) b)
    (hret : col f rs (1,1) = (u,u))
    (hratio : u*b = scale f rs * p^z * a)
    (hd : (p:ℤ)^(z+1) ∣ scale f rs) :
    (p:ℤ) ∣ tr f rs := by
  obtain ⟨d,hd'⟩ := hd
  rw [pow_succ] at hd'
  have hpu : (p:ℤ) ∣ u := by
    apply hb.dvd_of_dvd_mul_right
    rw [hratio, hd']
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_left _ _) _) _) _
  have ht := characteristic f rs u hret
  have hv : (tr f rs - u) * a = (-1:ℤ)^rs.length * p * d * b := by
    apply mul_left_cancel₀ hu
    linear_combination a * ht - ((-1:ℤ)^rs.length * p * d) * hratio +
      ((-1:ℤ)^rs.length * scale f rs * a) * hd'
  have hpt : (p:ℤ) ∣ tr f rs - u := by
    apply ha.dvd_of_dvd_mul_right
    rw [hv]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (dvd_mul_left _ _) _) _
  simpa using dvd_add hpt hpu

lemma discounted_scale {p e : ℕ} (f : ℕ → Vec) (c : ℕ → ℕ) (rs : List ℕ)
    (h : ∀ r ∈ rs, (p:ℤ)^e ∣ (p:ℤ)^(c r) * (f r).2) :
    (p:ℤ)^(e*rs.length) ∣ (p:ℤ)^((rs.map c).sum) * scale f rs := by
  induction rs with
  | nil => simp [scale]
  | cons r rs ih =>
    have hh := mul_dvd_mul (h r (by simp)) (ih (fun a ha => h a (by simp [ha])))
    have hs : scale f (r::rs) = (f r).2 * scale f rs := by simp [scale]
    rw [List.length_cons,show e*(rs.length+1)=e+e*rs.length by ring,pow_add,
      List.map_cons,List.sum_cons,pow_add,hs]
    convert hh using 1
    ring

/-- A cost lower bound from a cyclic pole, valid for either sign of
the exponent of the multiplier. The cost is measured in integer units. -/
theorem cost_bonus {p q e T z h extra : ℕ} (hp : p.Prime) (hq : q=p^e)
    (c d : ℕ → ℕ) (rs : List ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (p:ℤ) a) (hb : IsCoprime (p:ℤ) b)
    (hret : col (Projection.norm q T) rs (1,1) = (u,u))
    (hratio : (p:ℤ)^z * (u*b) = scale (Projection.norm q T) rs * a ∨
        u*b = scale (Projection.norm q T) rs * p^z * a)
    (hscale : ∀ r ∈ rs, (p:ℤ)^e ∣ (p:ℤ)^(d r) * (Projection.norm q T r).2)
    (hhigh : ∀ r ∈ rs, q ∣ r → e ≤ d r)
    (hbonus : (rs.map d).sum + extra ≤ (rs.map c).sum)
    (hgap : ∀ w : List ℕ, (∀ r ∈ w, r ∈ rs) → pole p q T w → h ≤ (w.map c).sum) :
    min h (e*rs.length+extra-z) ≤ (rs.map c).sum := by
  by_contra! low
  have hp0 := hp.pos
  have hd : (p:ℤ)^(z+1) ∣ scale (Projection.norm q T) rs := by
    have hg := discounted_scale (p:=p) (e:=e) _ d rs hscale
    have hle : (rs.map d).sum + (z+1) ≤ e*rs.length := by omega
    have hh := dvd_trans (pow_dvd_pow (p:ℤ) hle) hg
    rw [pow_add] at hh
    exact (mul_dvd_mul_iff_left (by positivity : (p:ℤ)^((rs.map d).sum) ≠ 0)).mp hh
  have ht : (p:ℤ) ∣ tr (Projection.norm q T) rs := by
    rcases hratio with h₁ | h₂
    · exact trace_of_denominator _ rs u a b hu ha hb hret h₁ hd hp0
    · exact trace_of_numerator _ rs u a b hu ha hb hret h₂ hd
  have light : ∃ r ∈ rs, ¬q ∣ r := by
    by_contra! allhigh
    have aux : ∀ xs : List ℕ, (∀ r ∈ xs, e ≤ d r) →
        e*xs.length ≤ (xs.map d).sum := by
      intro xs
      induction xs with
      | nil => simp
      | cons i xs ih =>
        intro hx
        have h₁ := hx i (by simp)
        have h₂ := ih fun r h => hx r (by simp [h])
        simp only [List.length_cons,Nat.mul_add,Nat.mul_one,List.map_cons,List.sum_cons]
        omega
    have := aux rs fun r hr => hhigh r hr (allhigh r hr)
    omega
  obtain ⟨r,hr',hn⟩ := light
  obtain ⟨l,t,split⟩ := List.append_of_mem hr'
  obtain ⟨x,w,y,hw,hw',_⟩ := trace_block (T:=T) hp hq rs ht l t r split hn
  have sub : ∀ i ∈ w, i ∈ rs := by
    intro i hi
    have hmem : i ∈ t ++ l := by rw [hw]; simp [hi]
    rw [split]
    simp at hmem ⊢
    tauto
  have hprice := hgap w sub hw'
  have he := congrArg (fun v : List ℕ => (v.map c).sum) hw
  rw [split] at low
  simp only [List.map_append, List.map_cons, List.sum_append, List.sum_cons] at low he
  omega

#print cost_bonus
#print axioms cost_bonus

theorem cost_bound {p q e T z h : ℕ} (hp : p.Prime) (hq : q=p^e)
    (c : ℕ → ℕ) (rs : List ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (p:ℤ) a) (hb : IsCoprime (p:ℤ) b)
    (hret : col (Projection.norm q T) rs (1,1) = (u,u))
    (hratio : (p:ℤ)^z * (u*b) = scale (Projection.norm q T) rs * a ∨
        u*b = scale (Projection.norm q T) rs * p^z * a)
    (hscale : ∀ r ∈ rs, (p:ℤ)^e ∣ (p:ℤ)^(c r) * (Projection.norm q T r).2)
    (hhigh : ∀ r ∈ rs, q ∣ r → e ≤ c r)
    (hgap : ∀ w : List ℕ, (∀ r ∈ w, r ∈ rs) → pole p q T w → h ≤ (w.map c).sum) :
    min h (e*rs.length-z) ≤ (rs.map c).sum := by
  exact cost_bonus (extra:=0) hp hq c c rs u a b hu ha hb hret hratio hscale hhigh
    (by simp) hgap

#print cost_bound
#print axioms cost_bound

/-- A multiplier exponent of -39 or 39 at 5 forces at least 76 units
of the excess budget in the normalized product for 275 * 276. -/
theorem price275 (rs : List ℕ) (hr : ∀ r ∈ rs, 0 < r)
    (hlen : 29 ≤ rs.length) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (5:ℤ) a) (hb : IsCoprime (5:ℤ) b)
    (hret : col (Projection.norm 25 3036) rs (1,1) = (u,u))
    (hratio : (5:ℤ)^39 * (u*b) = scale (Projection.norm 25 3036) rs * a ∨
        u*b = scale (Projection.norm 25 3036) rs * 5^39 * a) :
    76 ≤ 4*(rs.map units275).sum := by
  have hh : min 19 (2*rs.length-39) ≤ (rs.map units275).sum := by
    apply cost_bound (T:=3036) (z:=39) (by decide : Nat.Prime 5)
      (by decide : 25 = 5^2) units275 rs u a b hu ha hb hret hratio
    · exact fun r h => factor275 r (hr r h)
    · exact fun r h hq => le_trans (by decide : 2 ≤ 6) (high275 (hr r h) hq).1
    · exact fun w sub hw => pole275 w (fun r h => hr r (sub r h)) hw
  omega

#print price275
#print axioms price275

theorem allocation275 (r : ℕ) (hr : 1 ≤ r) (h : r ≤ 247) :
    4*units275 r + (if 4 ∣ r then 3 else 0) + (if 3 ∣ r then 2 else 0)
      + (if 11 ∣ r then 10 else 0) ≤ r-1 := by
  have checked : ∀ i : Fin 248, 1 ≤ i.val →
      4*units275 i.val + (if 4 ∣ i.val then 3 else 0) + (if 3 ∣ i.val then 2 else 0)
        + (if 11 ∣ i.val then 10 else 0) ≤ i.val-1 := by decide +kernel
  exact checked ⟨r,by omega⟩ hr

#print allocation275
#print axioms allocation275

end Boomerang.Projection.Cyclic

namespace Boomerang.Wide

/-- The integer tests shared by the subtotal and inner-run loops. -/
def Hit (s x y : ℤ) : Prop :=
  let u := x*y
  let d := x-y
  let e := 2*x*y-s^2
  let t := 2*x*y+min (3*d) (x-1)
  2 ≤ s ∧ x < s ∧ y < x ∧ 0 < y ∧ s ≤ 2*y ∧ 7*s ≤ 10*x ∧
  0 < |e| ∧ |e| ≤ 2*d ∧ |e| ≤ 3*d ∧ -x < e ∧ e ≤ x ∧
  2*x*y ≤ s^2+x ∧ s^2+x < 2*x*(y+1) ∧
  s^2 ≤ t ∧ t < (s+1)^2 ∧
  ∃ z : ℤ, z^2 = u*(u*d^2+4*e*((s-x)*(s-y))) ∧
    z^2 = (u*(x+y)-2*s*e)^2-4*(s^2-u)^3

private theorem orderedHit {s x y : ℤ}
    (hy : 0 < y) (hd : y < x) (hxs : x < s) (hs : s ≤ 2*y)
    (he : 0 < |2*x*y-s^2|) (hu : |2*x*y-s^2| ≤ 2*(x-y))
    (z : ℤ) (hz : z^2 = x*y*(x*y*(x-y)^2+4*(2*x*y-s^2)*((s-x)*(s-y)))) :
    Hit s x y := by
  have hl := abs_le.mp hu
  have hsq : s^2 < 2*x^2 := by
    nlinarith only [hl.1, mul_pos (show 0 < x-1 by omega) (sub_pos.mpr hd)]
  have ht : 7*s ≤ 10*x := by
    by_contra! h
    nlinarith only [hsq, sq_nonneg x, mul_pos (sub_pos.mpr h) (show 0 < 7*s+10*x by omega)]
  have hh : s^2+x < 2*x*(y+1) := by linarith only [hl.1,hs,hxs]
  have htop : 2*x*y+min (3*(x-y)) (x-1) < (s+1)^2 := by
    linarith only [hl.2,hs,hxs, min_le_right (3*(x-y)) (x-1)]
  unfold Hit
  dsimp only
  refine ⟨by omega,hxs,hd,hy,hs,ht,he,hu,by omega,by omega,by omega,by omega,hh,
    ?_,htop,z,hz,?_⟩
  · rw [← sub_le_iff_le_add']
    apply le_min <;> omega
  · rw [hz]
    ring

/-- The square descends through any positive common scale. -/
theorem scaled_hit {g s x y : ℤ} (hg : 0 < g) (hx : 0 < x) (hy : 0 < y)
    (hxs : x < s) (hys : y < s) (h1 : s ≤ 2*x) (h2 : s ≤ 2*y)
    (he : 0 < |2*(g*x)*(g*y)-(g*s)^2|)
    (hu : |2*(g*x)*(g*y)-(g*s)^2| ≤ 2*|g*x-g*y|)
    (k : ℤ) (hk : k^2 = (g*x)*(g*y)*((g*x)*(g*y)*(g*x-g*y)^2+
        4*(2*(g*x)*(g*y)-(g*s)^2)*((g*s-g*x)*(g*s-g*y)))) :
    Hit s x y ∨ Hit s y x := by
  have hpos := sq_pos_of_pos hg
  rw [show 2*(g*x)*(g*y)-(g*s)^2 = g^2*(2*x*y-s^2) by ring,
      abs_mul, abs_of_pos hpos] at he hu
  rw [← mul_sub, abs_mul, abs_of_pos hg] at hu
  have he' := pos_of_mul_pos_right he hpos.le
  have hu' : |2*x*y-s^2| ≤ 2*|x-y| := by
    apply le_of_mul_le_mul_left _ hg
    nlinarith only [hu, mul_nonneg (show 0 ≤ g^2-g by nlinarith) (abs_nonneg (2*x*y-s^2))]
  let D := x*y*(x*y*(x-y)^2+4*(2*x*y-s^2)*((s-x)*(s-y)))
  have hs : k^2 = (g^3)^2*D := by rw [hk]; dsimp [D]; ring
  have hd : (g^3)^2 ∣ k^2 := ⟨D,hs⟩
  obtain ⟨z,hz⟩ := (IsIntegrallyClosed.pow_dvd_pow_iff (by decide : (2:ℕ) ≠ 0)).mp hd
  have hZ : z^2 = D := by
    rw [hz,mul_pow] at hs
    exact mul_left_cancel₀ (by positivity : (g^3)^2 ≠ 0) hs
  rcases lt_or_ge y x with h|h
  · rw [abs_of_pos (sub_pos.mpr h)] at hu'
    exact .inl (orderedHit hy h hxs h2 he' hu' z hZ)
  · rw [abs_of_nonpos (sub_nonpos.mpr h), neg_sub] at hu'
    have hlt : x < y := by omega
    rw [show 2*x*y = 2*y*x by ring] at he' hu'
    right
    apply orderedHit hx hlt hys h1 he' hu' z
    rw [hZ]
    dsimp [D]
    ring

#print Hit
#print scaled_hit
#print axioms scaled_hit

end Boomerang.Wide

namespace Boomerang.Wide

/-- A balanced return of length at most four yields a hit at each common scale. -/
theorem coverage {n : ℕ} (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ r ∈ rs, 0 < r)
    (bal : let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
           t.1 = t.2 ∧ t.1^2 ≤ 4*n)
    (ret : rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 = 1) :
    ∃ a x y c : ℕ, rs = [a,x,y,c] ∧
      ∀ g s u v : ℤ, 0 < g → (x:ℤ)+c = g*s → (x:ℤ) = g*u → (y:ℤ) = g*v →
        Hit s u v ∨ Hit s v u := by
  obtain ⟨a,x,y,c,rfl,hx,hy,he,hu,k,hk⟩ := interval rs ne len pos bal ret
  refine ⟨a,x,y,c,rfl,?_⟩
  intro g s u v hg h h1 h2
  have ha := pos a (by simp)
  have hb := pos x (by simp)
  have hd := pos y (by simp)
  have hc := pos c (by simp)
  simp only [List.foldr_cons,List.foldr_nil,zero_add] at bal
  rw [h,h1,h2] at he hu hk
  apply scaled_hit hg _ _ _ _ _ _ he hu k hk
  · exact pos_of_mul_pos_right (by omega : 0 < g*u) hg.le
  · exact pos_of_mul_pos_right (by omega : 0 < g*v) hg.le
  · exact lt_of_mul_lt_mul_left (by omega : g*u < g*s) hg.le
  · exact lt_of_mul_lt_mul_left (by omega : g*v < g*s) hg.le
  · apply le_of_mul_le_mul_left _ hg
    rw [mul_left_comm g 2 u]
    omega
  · apply le_of_mul_le_mul_left _ hg
    rw [mul_left_comm g 2 v]
    omega

#print coverage
#print axioms coverage

/-- The finite hypothesis is the exclusion tested by the two enumerations. -/
theorem bounded {n S : ℕ} (empty : ∀ s x y : ℤ, s ≤ S → ¬Hit s x y)
    (rs : List ℕ) (ne : rs ≠ []) (len : rs.length ≤ 4)
    (pos : ∀ r ∈ rs, 0 < r)
    (bal : let t := rs.foldr (fun r (t : ℕ × ℕ) => (t.2 + r, t.1)) (0, 0)
           t.1 = t.2 ∧ t.1^2 ≤ 4*n ∧ t.1 ≤ S) :
    rs.foldr (fun (r : ℕ) (z : ℚ) => z⁻¹ + r / n) 1 ≠ 1 := by
  intro ret
  obtain ⟨a,x,y,c,rfl,h⟩ := coverage rs ne len pos ⟨bal.1,bal.2.1⟩ ret
  simp only [List.foldr_cons,List.foldr_nil,zero_add] at bal
  have hs : (x:ℤ)+c ≤ S := by omega
  rcases h 1 ((x:ℤ)+c) x y (by decide) (one_mul _).symm (one_mul _).symm
    (one_mul _).symm with H|H
  · exact empty _ _ _ hs H
  · exact empty _ _ _ hs H

#print bounded
#print axioms bounded

end Boomerang.Wide

namespace Boomerang.Projection.Cyclic

lemma required_high {p q e T : ℕ} (hp : p.Prime) (hq : q=p^e)
    {rs : List ℕ} (ne : rs ≠ []) {u : ℤ}
    (hret : col (Projection.norm q T) rs (1,1) = (u,u)) :
    ∃ r ∈ rs, q ∣ r := by
  by_contra! no
  let f := Projection.norm q T
  have hq0 : 0 < q := hq.symm ▸ pow_pos hp.pos e
  have aux : ∀ w : List ℕ, (∀ r ∈ w, r ∈ rs) →
      (¬(p:ℤ) ∣ (col f w (1,1)).1) ∧ (w ≠ [] → (p:ℤ) ∣ (col f w (1,1)).2) := by
    intro w
    induction w with
    | nil => exact fun _ => ⟨(Nat.prime_iff_prime_int.mp hp).not_dvd_one,by simp⟩
    | cons r w ih =>
      intro sub
      have ht := (ih fun j h => sub j (by simp [h])).1
      have hl : p ≤ den q r := by
        by_contra! h
        exact no r (sub r (by simp)) ((den_one hq0 r).mp ((below_prime hp hq r).mp h))
      obtain ⟨a,b⟩ := light_coeff (T:=T) hp hq r hl
      let v := col f w (1,1)
      change (¬(p:ℤ) ∣ (num q r:ℤ)*v.1 + den q r*(T:ℤ)*v.2) ∧
          (r::w ≠ [] → (p:ℤ) ∣ den q r*(T:ℤ)*v.1)
      constructor
      · intro h
        apply ht
        apply a.dvd_of_dvd_mul_left
        simpa only [add_sub_cancel_right] using dvd_sub h (dvd_mul_of_dvd_left b v.2)
      · exact fun _ => dvd_mul_of_dvd_left b _
  have h := aux rs fun _ h => h
  change col f rs (1,1) = (u,u) at hret
  rw [hret] at h
  exact h.1 (h.2 ne)

lemma simple_price {p T z h : ℕ} (hp : p.Prime)
    (c : ℕ → ℕ) (rs : List ℕ) (ne : rs ≠ []) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (p:ℤ) a) (hb : IsCoprime (p:ℤ) b)
    (hret : col (Projection.norm p T) rs (1,1) = (u,u))
    (hratio : (p:ℤ)^z * (u*b) = scale (Projection.norm p T) rs * a ∨
        u*b = scale (Projection.norm p T) rs * p^z * a)
    (hh : ∀ r ∈ rs, p ∣ r → 1 ≤ c r)
    (hg : ∀ w : List ℕ, (∀ r ∈ w, r ∈ rs) → pole p p T w → h ≤ (w.map c).sum) :
    min h (max 1 (rs.length-z)) ≤ (rs.map c).sum := by
  have hq : p=p^1 := by simp
  have hscale : ∀ r ∈ rs, (p:ℤ)^1 ∣ (p:ℤ)^(c r)*(Projection.norm p T r).2 := by
    intro r hr
    by_cases high : p ∣ r
    · exact dvd_mul_of_dvd_left (pow_dvd_pow _ (hh r hr high)) _
    have hl : p ≤ den p r := by
      by_contra! h
      exact high ((den_one hp.pos r).mp ((below_prime hp hq r).mp h))
    rw [pow_one]
    exact dvd_mul_of_dvd_right (light_coeff (T:=T) hp hq r hl).2 _
  have h₁ := cost_bound (T:=T) (z:=z) hp hq c rs u a b hu ha hb hret hratio hscale hh hg
  obtain ⟨r,hr,hd⟩ := required_high (T:=T) hp hq ne hret
  have hj := hh r hr hd
  have h₂ : 1 ≤ (rs.map c).sum := by
    obtain ⟨l,t,rfl⟩ := List.append_of_mem hr
    simp only [List.map_append,List.map_cons,List.sum_append,List.sum_cons]
    omega
  omega

def ord16 (r : ℕ) : ℕ :=
  if 16 ∣ r then 4 else if 8 ∣ r then 3 else if 4 ∣ r then 2 else if 2 ∣ r then 1 else 0

def fee16 (r : ℕ) : ℕ :=
  if 32 ∣ r then 30 else if 16 ∣ r then 15 else ord16 r

lemma bonus16 {rs : List ℕ} (hit : ∃ r ∈ rs, 16 ∣ r) :
    (rs.map ord16).sum + 11 ≤ (rs.map fee16).sum := by
  have base : ∀ w : List ℕ, (w.map ord16).sum ≤ (w.map fee16).sum := by
    intro w
    induction w with
    | nil => simp
    | cons r w ih =>
      simp only [List.map_cons,List.sum_cons]
      have h : ord16 r ≤ fee16 r := by
        unfold fee16 ord16
        split_ifs <;> omega
      omega
  obtain ⟨r,hr,hd⟩ := hit
  obtain ⟨l,t,rfl⟩ := List.append_of_mem hr
  have hl := base l
  have ht := base t
  have hj : ord16 r + 11 ≤ fee16 r := by
    simp only [ord16,fee16,hd,ite_true]
    split <;> decide
  simp only [List.map_append,List.map_cons,List.sum_append,List.sum_cons]
  omega

lemma pole16 (w : List ℕ) (hw : pole 2 16 4641 w) : 30 ≤ (w.map fee16).sum := by
  have hh : ∀ i ∈ w, 15 ≤ fee16 i := by
    intro i hi
    simp only [fee16,hw.2.1 i hi,ite_true]
    split <;> decide
  match w with
  | [] => exact False.elim (hw.1 rfl)
  | [r] =>
    have h := hw.2.1 r (by simp)
    have hn : (2:ℤ) ∣ (num 16 r : ℤ) := by
      simpa [digitCol,col,act] using hw.2.2
    have hn' : 2 ∣ num 16 r := by exact_mod_cast hn
    rw [num,Nat.gcd_eq_right h] at hn'
    have hd : 32 ∣ r := by omega
    simp [fee16,hd]
  | r::t::l =>
    have h := hh r (by simp)
    have hj := hh t (by simp)
    simp only [List.map_cons,List.sum_cons]
    omega

/-- The dyadic charge for B = 272. The multiplier may have either sign of valuation. -/
theorem price272_16 (rs : List ℕ) (ne : rs ≠ []) (hs : ∀ r ∈ rs, r < 272)
    (z : ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (2:ℤ) a) (hb : IsCoprime (2:ℤ) b)
    (hret : col (Projection.norm 16 4641) rs (1,1) = (u,u))
    (hratio : (2:ℤ)^z * (u*b) = scale (Projection.norm 16 4641) rs * a ∨
        u*b = scale (Projection.norm 16 4641) rs * 2^z * a) :
    min 30 (max 15 (4*rs.length+11-z)) ≤ (rs.map fee16).sum := by
  have hit := required_high (T:=4641) (by decide : Nat.Prime 2) (by decide : 16 = 2^4) ne hret
  have hbonus := bonus16 hit
  have hl : min 30 (4*rs.length+11-z) ≤ (rs.map fee16).sum := by
    apply cost_bonus (T:=4641) (z:=z) (extra:=11) (by decide : Nat.Prime 2)
      (by decide : 16 = 2^4) fee16 ord16 rs u a b hu ha hb hret hratio
    · have tab : ∀ i : Fin 272, (2:ℤ)^4 ∣ (2:ℤ)^(ord16 i.val) *
          (Projection.norm 16 4641 i.val).2 := by decide +kernel
      exact fun r h => tab ⟨r,hs r h⟩
    · exact fun r _ h => by simp [ord16,h]
    · exact hbonus
    · exact fun w _ h => pole16 w h
  obtain ⟨r,hr,hd⟩ := hit
  have hj : 4 ≤ (rs.map ord16).sum := by
    obtain ⟨l,t,rfl⟩ := List.append_of_mem hr
    have h : ord16 r = 4 := by simp [ord16,hd]
    simp only [List.map_append,List.map_cons,List.sum_append,List.sum_cons,h]
    omega
  omega

#print fee16
#print ord16
#print price272_16
#print axioms price272_16

def units272_3 (r : ℕ) : ℕ :=
  if 3 ∣ r then if r = 21 then 1 else min 3 (r/3) else 0

private def low272_3 (i : Fin 3) : ℕ := if i.val = 2 then 21 else (i.val+1)*3

private lemma table3 (r : ℕ) (hr : 0 < r ∧ r < 272) (hd : 3 ∣ r) :
    1 ≤ units272_3 r ∧ (units272_3 r < 3 → ∃ i : Fin 3, r = low272_3 i) := by
  have tab : ∀ a : Fin 272, 0 < a.val → 3 ∣ a.val →
      1 ≤ units272_3 a.val ∧ (units272_3 a.val < 3 → ∃ i : Fin 3, a.val = low272_3 i) := by decide +kernel
  exact tab ⟨r,hr.2⟩ hr.1 hd

private lemma pole272_3 (w : List ℕ) (hr : ∀ r ∈ w, 0 < r ∧ r < 272)
    (hw : pole 3 3 24752 w) : 3 ≤ (w.map units272_3).sum := by
  have hv := fun r h => table3 r (hr r h) (hw.2.1 r h)
  have hd := hw.2.2
  by_contra! hs
  match w with
  | [] => exact hw.1 rfl
  | [r1] =>
    have hc : ∀ i1 : Fin 3,
        ([low272_3 i1].map units272_3).sum < 3 →
        ¬ (3:ℤ) ∣ (digitCol 24752 ([low272_3 i1].map (num 3)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    exact hc i1 hs hd
  | [r1,r2] =>
    have hc : ∀ i1 i2 : Fin 3,
        ([low272_3 i1,low272_3 i2].map units272_3).sum < 3 →
        ¬ (3:ℤ) ∣ (digitCol 24752 ([low272_3 i1,low272_3 i2].map (num 3)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    obtain ⟨i2,rfl⟩ := (hv r2 (by simp)).2 (by omega)
    exact hc i1 i2 hs hd
  | r1::r2::r3::tail =>
    have h1 := (hv r1 (by simp)).1
    have h2 := (hv r2 (by simp)).1
    have h3 := (hv r3 (by simp)).1
    simp only [List.map_cons,List.sum_cons] at hs
    omega

theorem price272_3 (rs : List ℕ) (ne : rs ≠ []) (hs : ∀ r ∈ rs, 0 < r ∧ r < 272)
    (z : ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (3:ℤ) a) (hb : IsCoprime (3:ℤ) b)
    (hret : col (Projection.norm 3 24752) rs (1,1) = (u,u))
    (hratio : (3:ℤ)^z * (u*b) = scale (Projection.norm 3 24752) rs * a ∨
        u*b = scale (Projection.norm 3 24752) rs * 3^z * a) :
    min 3 (max 1 (rs.length-z)) ≤ (rs.map units272_3).sum := by
  apply simple_price (T:=24752) (z:=z) (by decide : Nat.Prime 3) units272_3 rs ne u a b hu ha hb hret hratio
  · exact fun r h hd => (table3 r (hs r h) hd).1
  · exact fun w sub hw => pole272_3 w (fun r h => hs r (sub r h)) hw

#print units272_3
#print price272_3
#print axioms price272_3

def units272_7 (r : ℕ) : ℕ :=
  if 7 ∣ r then min 5 (r/7) else 0

private def low272_7 (i : Fin 4) : ℕ := (i.val+1)*7

private lemma table7 (r : ℕ) (hr : 0 < r ∧ r < 272) (hd : 7 ∣ r) :
    1 ≤ units272_7 r ∧ (units272_7 r < 5 → ∃ i : Fin 4, r = low272_7 i) := by
  have tab : ∀ a : Fin 272, 0 < a.val → 7 ∣ a.val →
      1 ≤ units272_7 a.val ∧ (units272_7 a.val < 5 → ∃ i : Fin 4, a.val = low272_7 i) := by decide +kernel
  exact tab ⟨r,hr.2⟩ hr.1 hd

private lemma pole272_7 (w : List ℕ) (hr : ∀ r ∈ w, 0 < r ∧ r < 272)
    (hw : pole 7 7 10608 w) : 5 ≤ (w.map units272_7).sum := by
  have hv := fun r h => table7 r (hr r h) (hw.2.1 r h)
  have hd := hw.2.2
  by_contra! hs
  match w with
  | [] => exact hw.1 rfl
  | [r1] =>
    have hc : ∀ i1 : Fin 4,
        ([low272_7 i1].map units272_7).sum < 5 →
        ¬ (7:ℤ) ∣ (digitCol 10608 ([low272_7 i1].map (num 7)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    exact hc i1 hs hd
  | [r1,r2] =>
    have hc : ∀ i1 i2 : Fin 4,
        ([low272_7 i1,low272_7 i2].map units272_7).sum < 5 →
        ¬ (7:ℤ) ∣ (digitCol 10608 ([low272_7 i1,low272_7 i2].map (num 7)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    obtain ⟨i2,rfl⟩ := (hv r2 (by simp)).2 (by omega)
    exact hc i1 i2 hs hd
  | [r1,r2,r3] =>
    have hc : ∀ i1 i2 i3 : Fin 4,
        ([low272_7 i1,low272_7 i2,low272_7 i3].map units272_7).sum < 5 →
        ¬ (7:ℤ) ∣ (digitCol 10608 ([low272_7 i1,low272_7 i2,low272_7 i3].map (num 7)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    obtain ⟨i2,rfl⟩ := (hv r2 (by simp)).2 (by omega)
    obtain ⟨i3,rfl⟩ := (hv r3 (by simp)).2 (by omega)
    exact hc i1 i2 i3 hs hd
  | [r1,r2,r3,r4] =>
    have hc : ∀ i1 i2 i3 i4 : Fin 4,
        ([low272_7 i1,low272_7 i2,low272_7 i3,low272_7 i4].map units272_7).sum < 5 →
        ¬ (7:ℤ) ∣ (digitCol 10608 ([low272_7 i1,low272_7 i2,low272_7 i3,low272_7 i4].map (num 7)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    obtain ⟨i2,rfl⟩ := (hv r2 (by simp)).2 (by omega)
    obtain ⟨i3,rfl⟩ := (hv r3 (by simp)).2 (by omega)
    obtain ⟨i4,rfl⟩ := (hv r4 (by simp)).2 (by omega)
    exact hc i1 i2 i3 i4 hs hd
  | r1::r2::r3::r4::r5::tail =>
    have h1 := (hv r1 (by simp)).1
    have h2 := (hv r2 (by simp)).1
    have h3 := (hv r3 (by simp)).1
    have h4 := (hv r4 (by simp)).1
    have h5 := (hv r5 (by simp)).1
    simp only [List.map_cons,List.sum_cons] at hs
    omega

theorem price272_7 (rs : List ℕ) (ne : rs ≠ []) (hs : ∀ r ∈ rs, 0 < r ∧ r < 272)
    (z : ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (7:ℤ) a) (hb : IsCoprime (7:ℤ) b)
    (hret : col (Projection.norm 7 10608) rs (1,1) = (u,u))
    (hratio : (7:ℤ)^z * (u*b) = scale (Projection.norm 7 10608) rs * a ∨
        u*b = scale (Projection.norm 7 10608) rs * 7^z * a) :
    min 5 (max 1 (rs.length-z)) ≤ (rs.map units272_7).sum := by
  apply simple_price (T:=10608) (z:=z) (by decide : Nat.Prime 7) units272_7 rs ne u a b hu ha hb hret hratio
  · exact fun r h hd => (table7 r (hs r h) hd).1
  · exact fun w sub hw => pole272_7 w (fun r h => hs r (sub r h)) hw

#print units272_7
#print price272_7
#print axioms price272_7

def units272_13 (r : ℕ) : ℕ :=
  if 13 ∣ r then min 2 (r/13) else 0

private def low272_13 (i : Fin 1) : ℕ := (i.val+1)*13

private lemma table13 (r : ℕ) (hr : 0 < r ∧ r < 272) (hd : 13 ∣ r) :
    1 ≤ units272_13 r ∧ (units272_13 r < 2 → ∃ i : Fin 1, r = low272_13 i) := by
  have tab : ∀ a : Fin 272, 0 < a.val → 13 ∣ a.val →
      1 ≤ units272_13 a.val ∧ (units272_13 a.val < 2 → ∃ i : Fin 1, a.val = low272_13 i) := by decide +kernel
  exact tab ⟨r,hr.2⟩ hr.1 hd

private lemma pole272_13 (w : List ℕ) (hr : ∀ r ∈ w, 0 < r ∧ r < 272)
    (hw : pole 13 13 5712 w) : 2 ≤ (w.map units272_13).sum := by
  have hv := fun r h => table13 r (hr r h) (hw.2.1 r h)
  have hd := hw.2.2
  by_contra! hs
  match w with
  | [] => exact hw.1 rfl
  | [r1] =>
    have hc : ∀ i1 : Fin 1,
        ([low272_13 i1].map units272_13).sum < 2 →
        ¬ (13:ℤ) ∣ (digitCol 5712 ([low272_13 i1].map (num 13)) (1,0)).1 := by decide +kernel
    have short := hs
    simp only [List.map_cons,List.map_nil,List.sum_cons,List.sum_nil] at short
    obtain ⟨i1,rfl⟩ := (hv r1 (by simp)).2 (by omega)
    exact hc i1 hs hd
  | r1::r2::tail =>
    have h1 := (hv r1 (by simp)).1
    have h2 := (hv r2 (by simp)).1
    simp only [List.map_cons,List.sum_cons] at hs
    omega

theorem price272_13 (rs : List ℕ) (ne : rs ≠ []) (hs : ∀ r ∈ rs, 0 < r ∧ r < 272)
    (z : ℕ) (u a b : ℤ) (hu : u ≠ 0)
    (ha : IsCoprime (13:ℤ) a) (hb : IsCoprime (13:ℤ) b)
    (hret : col (Projection.norm 13 5712) rs (1,1) = (u,u))
    (hratio : (13:ℤ)^z * (u*b) = scale (Projection.norm 13 5712) rs * a ∨
        u*b = scale (Projection.norm 13 5712) rs * 13^z * a) :
    min 2 (max 1 (rs.length-z)) ≤ (rs.map units272_13).sum := by
  apply simple_price (T:=5712) (z:=z) (by decide : Nat.Prime 13) units272_13 rs ne u a b hu ha hb hret hratio
  · exact fun r h hd => (table13 r (hs r h) hd).1
  · exact fun w sub hw => pole272_13 w (fun r h => hs r (sub r h)) hw

#print units272_13
#print price272_13
#print axioms price272_13

theorem allocation272 (r : ℕ) (hr : 0 < r) (hs : r < 272) :
    2*units272_3 r + 6*units272_7 r + 12*units272_13 r + fee16 r ≤ r-1 := by
  have tab : ∀ i : Fin 272, 0 < i.val →
      2*units272_3 i.val + 6*units272_7 i.val + 12*units272_13 i.val + fee16 i.val ≤ i.val-1 :=
    by decide +kernel
  exact tab ⟨r,hs⟩ hr

#print allocation272
#print axioms allocation272

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

/-- The multiplier of a returning fold is the first entry divided by N^k. -/
def rawTop (N : ℕ) (rs : List ℕ) : ℤ :=
  (col (fun r => ((r:ℤ),(N:ℤ))) rs (1,1)).1

/-- The absolute p-adic valuation is z. -/
def ValuationAt (p z : ℕ) (x y : ℤ) : Prop :=
  ∃ a b : ℤ, IsCoprime (p:ℤ) a ∧ IsCoprime (p:ℤ) b ∧
    ((p:ℤ)^z * (x*b) = y*a ∨ x*b = y*p^z*a)

lemma same_scale (q T : ℕ) (rs : List ℕ) :
    let f := Projection.norm q T
    let g := fun r : ℕ => ((r:ℤ),((q*T:ℕ):ℤ))
    let v := col f rs (1,1)
    let w := col g rs (1,1)
    let d := ((q*T:ℕ):ℤ)^rs.length
    w.1 * scale f rs = d*v.1 ∧ w.2 * scale f rs = d*v.2 := by
  induction rs with
  | nil => simp [col,scale]
  | cons r rs ih =>
    let f := Projection.norm q T
    let N : ℤ := (q*T:ℕ)
    let g := fun i : ℕ => ((i:ℤ),N)
    let v := col f rs (1,1)
    let w := col g rs (1,1)
    let D := scale f rs
    let d := N^rs.length
    change w.1*D = d*v.1 ∧ w.2*D = d*v.2 at ih
    have h : (r:ℤ)*(f r).2 = N*(f r).1 := by
      have hn : (q:ℤ)*num q r = r*den q r := by exact_mod_cast num_den q r
      change (r:ℤ)*(den q r * (T:ℤ)) = ((q*T:ℕ):ℤ)*num q r
      rw [Nat.cast_mul]
      linear_combination -(T:ℤ)*hn
    have hp : scale f (r::rs) = (f r).2*D := by simp [D,scale]
    change ((r:ℤ)*w.1+N*w.2)*scale f (r::rs) =
      N^(r::rs).length*((f r).1*v.1+(f r).2*v.2) ∧
      (N*w.1)*scale f (r::rs) = N^(r::rs).length*((f r).2*v.1)
    rw [hp,List.length_cons,pow_succ]
    change _ = d*N*_ ∧ _ = d*N*_
    constructor
    · linear_combination ((r:ℤ)*(f r).2)*ih.1 + (N*(f r).2)*ih.2 + (d*v.1)*h
    · linear_combination (N*(f r).2)*ih.1

theorem normalized_return {q T p z : ℕ} (hq : 0 < q) (ht : 0 < T)
    (rs : List ℕ) (pos : ∀ r ∈ rs, 0 < r)
    (ret : rs.foldr (fun (r : ℕ) (x : ℚ) => x⁻¹ + r/(q*T:ℕ)) 1 = 1)
    (val : ValuationAt p z (rawTop (q*T) rs) (((q*T:ℕ):ℤ)^rs.length)) :
    ∃ u : ℤ, 0 < u ∧ col (Projection.norm q T) rs (1,1) = (u,u) ∧
      ValuationAt p z u (scale (Projection.norm q T) rs) := by
  let f := Projection.norm q T
  let v := col f rs (1,1)
  let M := rawTop (q*T) rs
  let d := ((q*T:ℕ):ℤ)^rs.length
  let D := scale f rs
  obtain ⟨hx,hy,h⟩ := den_reps hq ht rs pos
  change 0 < v.1 at hx
  change 0 < v.2 at hy
  rw [ret] at h
  have eq : v.1 = v.2 := by
    apply Int.cast_injective (α:=ℚ)
    exact (div_eq_one_iff_eq (by positivity : (v.2:ℚ) ≠ 0)).mp h.symm
  have hm : M*D=d*v.1 := (same_scale q T rs).1
  have hd : d ≠ 0 := by dsimp [d]; positivity
  obtain ⟨a,b,ha,hb,hv⟩ := val
  refine ⟨v.1,hx,Prod.ext rfl eq.symm,a,b,ha,hb,?_⟩
  change (p:ℤ)^z*(M*b)=d*a ∨ M*b=d*p^z*a at hv
  change (p:ℤ)^z*(v.1*b)=D*a ∨ v.1*b=D*p^z*a
  rcases hv with h₁|h₂
  · left
    apply mul_left_cancel₀ hd
    linear_combination D*h₁ - ((p:ℤ)^z*b)*hm
  · right
    apply mul_left_cancel₀ hd
    linear_combination D*h₂ - b*hm

#print ValuationAt
#print rawTop
#print normalized_return
#print axioms normalized_return

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

lemma sum_fees272 (rs : List ℕ) (hs : ∀ r ∈ rs, 0 < r ∧ r < 272) :
    rs.length + 2*(rs.map units272_3).sum + 6*(rs.map units272_7).sum +
      12*(rs.map units272_13).sum + (rs.map fee16).sum ≤ rs.sum := by
  induction rs with
  | nil => simp
  | cons r t ih =>
    obtain ⟨a,b⟩ := hs r (by simp)
    have h := allocation272 r a b
    have hi := ih fun i h => hs i (by simp [h])
    simp only [List.map_cons,List.sum_cons,List.length_cons]
    omega

/-- Simultaneous prime-power charges on a returning fold at N = 272 * 273. -/
theorem total272 (rs : List ℕ) (ne : rs ≠ []) (hs : ∀ r ∈ rs, 0 < r ∧ r < 272)
    (ret : rs.foldr (fun (r : ℕ) (x : ℚ) => x⁻¹ + r/74256) 1 = 1)
    (z2 z3 z7 z13 : ℕ)
    (v2 : ValuationAt 2 z2 (rawTop 74256 rs) (74256^rs.length))
    (v3 : ValuationAt 3 z3 (rawTop 74256 rs) (74256^rs.length))
    (v7 : ValuationAt 7 z7 (rawTop 74256 rs) (74256^rs.length))
    (v13 : ValuationAt 13 z13 (rawTop 74256 rs) (74256^rs.length)) :
    rs.length + 2*min 3 (max 1 (rs.length-z3)) + 6*min 5 (max 1 (rs.length-z7)) +
      12*min 2 (max 1 (rs.length-z13)) + min 30 (max 15 (4*rs.length+11-z2)) ≤ rs.sum := by
  have hp : ∀ r ∈ rs, 0 < r := fun r h => (hs r h).1
  obtain ⟨u2,hu2,he2,a2,b2,ha2,hb2,h2⟩ :=
    normalized_return (q:=16) (T:=4641) (p:=2) (z:=z2) (by decide) (by decide)
      rs hp (by norm_num at ret ⊢; exact ret) (by norm_num; exact v2)
  have bnd2 := price272_16 rs ne (fun r h => (hs r h).2) z2 u2 a2 b2 hu2.ne' ha2 hb2 he2 h2
  obtain ⟨u3,hu3,he3,a3,b3,ha3,hb3,h3⟩ :=
    normalized_return (q:=3) (T:=24752) (p:=3) (z:=z3) (by decide) (by decide)
      rs hp (by norm_num at ret ⊢; exact ret) (by norm_num; exact v3)
  have bnd3 := price272_3 rs ne hs z3 u3 a3 b3 hu3.ne' ha3 hb3 he3 h3
  obtain ⟨u7,hu7,he7,a7,b7,ha7,hb7,h7⟩ :=
    normalized_return (q:=7) (T:=10608) (p:=7) (z:=z7) (by decide) (by decide)
      rs hp (by norm_num at ret ⊢; exact ret) (by norm_num; exact v7)
  have bnd7 := price272_7 rs ne hs z7 u7 a7 b7 hu7.ne' ha7 hb7 he7 h7
  obtain ⟨u13,hu13,he13,a13,b13,ha13,hb13,h13⟩ :=
    normalized_return (q:=13) (T:=5712) (p:=13) (z:=z13) (by decide) (by decide)
      rs hp (by norm_num at ret ⊢; exact ret) (by norm_num; exact v13)
  have bnd13 := price272_13 rs ne hs z13 u13 a13 b13 hu13.ne' ha13 hb13 he13 h13
  exact le_trans (Nat.add_le_add (Nat.add_le_add (Nat.add_le_add
    (Nat.add_le_add_left (Nat.mul_le_mul_left 2 bnd3) _)
    (Nat.mul_le_mul_left 6 bnd7)) (Nat.mul_le_mul_left 12 bnd13)) bnd2)
      (sum_fees272 rs hs)

#print total272
#print axioms total272

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

private def light13 (r : ℕ) : ℕ := if 13 ∣ r then 0 else 1

private lemma scale13 (rs : List ℕ) (hr : ∀ r ∈ rs, r < 169) :
    scale (Projection.norm 13 5712) rs =
      (13:ℤ)^(rs.map light13).sum * 5712^rs.length := by
  have tab : ∀ i : Fin 169, (Projection.norm 13 5712 i.val).2 =
      (13:ℤ)^(light13 i.val) * 5712 := by decide +kernel
  induction rs with
  | nil => simp [scale]
  | cons r rs ih =>
    have h := tab ⟨r,hr r (by simp)⟩
    have ht := ih (fun j hj => hr j (by simp [hj]))
    change (Projection.norm 13 5712 r).2 * scale (Projection.norm 13 5712) rs = _
    simp only [List.map_cons,List.sum_cons,List.length_cons,pow_add,pow_one]
    rw [ht]
    change (Projection.norm 13 5712 r).2 = (13:ℤ)^(light13 r) * 5712 at h
    rw [h]
    ring

private lemma almost_all_light (rs : List ℕ) (hr : ∀ r ∈ rs, 0 < r ∧ r < 169)
    (he : ∀ l i, rs = l ++ [i] → i ≤ 102)
    (hc : rs.length ≤ (rs.map light13).sum+1) :
    let w := col (Projection.norm 13 5712) rs (1,1)
    (¬ (13:ℤ) ∣ w.1) ∧ (rs.length ≤ (rs.map light13).sum → rs ≠ [] → (13:ℤ) ∣ w.2) := by
  let f := Projection.norm 13 5712
  have ht : ∀ i : Fin 169, 0 < i.val →
      (¬(13:ℤ) ∣ (Projection.norm 13 5712 i.val).1) ∧
      (¬13 ∣ i.val → (13:ℤ) ∣ (Projection.norm 13 5712 i.val).2) ∧
      (13 ∣ i.val → i.val ≤ 102 → ¬(13:ℤ) ∣
        (Projection.norm 13 5712 i.val).1 + (Projection.norm 13 5712 i.val).2) := by decide +kernel
  have count : ∀ v : List ℕ, (v.map light13).sum ≤ v.length := by
    intro v
    induction v with
    | nil => simp
    | cons i v ih =>
      simp only [List.map_cons,List.sum_cons,List.length_cons,light13]
      split <;> omega
  induction rs with
  | nil => exact ⟨by decide, by simp⟩
  | cons r rs ih =>
    have h := hr r (by simp)
    have le : light13 r ≤ 1 := by unfold light13; split <;> decide
    simp only [List.map_cons,List.sum_cons,List.length_cons] at hc
    obtain ⟨ha,hb⟩ := ih (fun i hi => hr i (by simp [hi]))
      (fun l i eq => he (r::l) i (by rw [eq]; rfl)) (by omega)
    have hi : (¬(13:ℤ) ∣ (f r).1) ∧ (¬13 ∣ r → (13:ℤ) ∣ (f r).2) ∧
        (13 ∣ r → r ≤ 102 → ¬(13:ℤ) ∣ (f r).1 + (f r).2) := ht ⟨r,h.2⟩ h.1
    let v := col f rs (1,1)
    change (¬(13:ℤ) ∣ (f r).1*v.1 + (f r).2*v.2) ∧
      ((r::rs).length ≤ ((r::rs).map light13).sum → r::rs ≠ [] → (13:ℤ) ∣ (f r).2*v.1)
    constructor
    · intro hd
      have hv : (13:ℤ) ∣ (f r).2*v.2 := by
        by_cases high : 13 ∣ r
        · by_cases ne : rs = []
          · subst rs
            change (13:ℤ) ∣ (f r).1*1+(f r).2*1 at hd
            simp only [mul_one] at hd
            exact (hi.2.2 high (he [] r rfl) hd).elim
          have hl : light13 r = 0 := by simp [light13,high]
          exact dvd_mul_of_dvd_right (hb (by omega) ne) _
        · exact dvd_mul_of_dvd_left (hi.2.1 high) _
      have hm : (13:ℤ) ∣ (f r).1*v.1 := by simpa using dvd_sub hd hv
      exact ha (((Nat.prime_iff_prime_int.mp (by decide : Nat.Prime 13)).dvd_or_dvd hm).resolve_left hi.1)
    · intro hle _
      simp only [List.map_cons,List.sum_cons,List.length_cons] at hle
      apply dvd_mul_of_dvd_left
      apply hi.2.1
      intro high
      have := count rs
      have hl : light13 r = 0 := by simp [light13,high]
      omega

/-- At the remaining 243 candidate, the positive valuation of 50 at 13
requires at least 52 digits under the energy-derived size bounds. -/
theorem length243 (rs : List ℕ) (hr : ∀ r ∈ rs, 0 < r ∧ r < 169)
    (he : ∀ l i, rs = l ++ [i] → i ≤ 102)
    (ret : rs.foldr (fun (r : ℕ) (x : ℚ) => x⁻¹ + r/74256) 1 = 1)
    (a b : ℤ) (hb : IsCoprime (13:ℤ) b)
    (val : rawTop 74256 rs*b = 74256^rs.length * 13^50 * a) :
    52 ≤ rs.length := by
  let f := Projection.norm 13 5712
  let D := scale f rs
  let v := col f rs (1,1)
  let d := (74256:ℤ)^rs.length
  have hs : D=(13:ℤ)^(rs.map light13).sum * 5712^rs.length :=
    scale13 rs (fun r h => (hr r h).2)
  have hD : D ≠ 0 := by rw [hs]; positivity
  have hm : rawTop 74256 rs*D=d*v.1 := by
    have m := (same_scale 13 5712 rs).1
    change rawTop (13*5712) rs*D = (((13*5712:ℕ):ℤ)^rs.length)*v.1 at m
    norm_num at m
    exact m
  have hv : v.1*b=D*13^50*a := by
    apply mul_left_cancel₀ (show d ≠ 0 by dsimp [d]; positivity)
    change rawTop 74256 rs*b=d*13^50*a at val
    linear_combination D*val - b*hm
  have htop : (13:ℤ) ∣ v.1 := by
    apply hb.dvd_of_dvd_mul_right
    rw [hv]
    exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (dvd_pow_self _ (by decide : 50 ≠ 0)) _) _
  obtain ⟨_,hy,h⟩ := den_reps (by decide : 0 < 13) (by decide : 0 < 5712)
    rs (fun r h => (hr r h).1)
  change 0 < v.2 at hy
  have eq : v.1 = v.2 := by
    apply Int.cast_injective (α:=ℚ)
    apply (div_eq_one_iff_eq (by positivity : (v.2:ℚ) ≠ 0)).mp
    norm_num at h
    exact h.symm.trans ret
  have hc := characteristic f rs v.1 (Prod.ext rfl eq.symm)
  change v.1*tr f rs = v.1^2+(-1:ℤ)^rs.length*D^2 at hc
  have hd : (13:ℤ)^50 ∣ (-1:ℤ)^rs.length*D := by
    apply (show IsCoprime ((13:ℤ)^50) b from hb.pow_left).dvd_of_dvd_mul_right
    refine ⟨(tr f rs-v.1)*a,?_⟩
    apply mul_left_cancel₀ hD
    linear_combination (tr f rs-v.1)*hv - b*hc
  have hu : (13:ℤ)^50 ∣ D := by
    have hi : ((-1:ℤ)^rs.length)^2 = 1 := by rw [← pow_mul,mul_comm,pow_mul]; norm_num
    have ht := dvd_mul_of_dvd_left hd ((-1:ℤ)^rs.length)
    rwa [mul_right_comm,← pow_two,hi,one_mul] at ht
  rw [hs] at hu
  have cop : IsCoprime (13:ℤ) 5712 :=
    Nat.isCoprime_iff_coprime.mpr (by decide : Nat.Coprime 13 5712)
  have hh := (show IsCoprime ((13:ℤ)^50) (5712^rs.length) from cop.pow_left.pow_right).dvd_of_dvd_mul_right hu
  have hlen : 50 ≤ (rs.map light13).sum := by
    have hle := Int.le_of_dvd (by positivity : 0 < (13:ℤ)^(rs.map light13).sum) hh
    exact (Nat.pow_le_pow_iff_right (by decide : 1 < 13)).mp (by exact_mod_cast hle)
  by_contra! hbad
  exact (almost_all_light rs hr he (by omega)).1 htop

#print length243
#print axioms length243

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

/-- The raw run matrix has first row (i,N) and second row (N,0). -/
def runMat (N : ℤ) (i : ℕ) : Vec := (i,N)

private lemma pull_factor {p N T : ℤ} {e : ℕ} (hp : p ≠ 0) (hN : N = p^e*T)
    (hT : IsCoprime p T) (l : List ℕ) (v : Vec) (j : ℕ)
    (hx : p^(2*e*l.length+j) ∣ (col (runMat N) l v).1)
    (hy : p^(2*e*l.length+j) ∣ (col (runMat N) l v).2) :
    p^j ∣ v.1 ∧ p^j ∣ v.2 := by
  induction l with
  | nil => simpa [col] using And.intro hx hy
  | cons r l ih =>
    let w := col (runMat N) l v
    let k := 2*e*l.length+j
    have h : 2*e*(r::l).length+j = k+e*2 := by simp only [List.length_cons,k]; ring
    rw [h,pow_add,pow_mul] at hx hy
    change p^k * (p^e)^2 ∣ (r:ℤ)*w.1 + N*w.2 at hx
    change p^k * (p^e)^2 ∣ N*w.1 at hy
    have cancel : ∀ a : ℤ, p^k * (p^e)^2 ∣ N^2*a → p^k ∣ a := by
      intro a ha
      have hc : IsCoprime (p^k) (T^2) := hT.pow_left.pow_right
      apply hc.dvd_of_dvd_mul_left
      apply (mul_dvd_mul_iff_right (show (p^e)^2 ≠ 0 from pow_ne_zero _ (pow_ne_zero _ hp))).mp
      convert ha using 1
      rw [hN]
      ring
    apply ih
    · apply cancel
      convert dvd_mul_of_dvd_left hy N using 1
      change N^2*w.1 = _
      ring
    · apply cancel
      convert dvd_sub (dvd_mul_of_dvd_left hx N) (dvd_mul_of_dvd_left hy (r:ℤ)) using 1
      change N^2*w.2 = _
      ring

/-- Pull the known divisibility of the entire image back through the
remaining list l and then use the bottom entry at the next digit r. -/
theorem gain_prefix {p N T : ℤ} {e : ℕ} (hp : p ≠ 0) (hN : N = p^e*T)
    (hT : IsCoprime p T) (l rs : List ℕ) (r j z : ℕ) (v : Vec)
    (bound : 2*e*l.length+(e+j) ≤ e*(l ++ r::rs).length+z)
    (u a b : ℤ) (hb : IsCoprime p b)
    (image : col (runMat N) (l ++ r::rs) v = (u,u*v.2))
    (val : u*b = N^(l ++ r::rs).length * p^z * a) :
    p^j ∣ (col (runMat N) rs v).1 := by
  let d := 2*e*l.length+(e+j)
  have hu : p^d ∣ u := by
    apply (show IsCoprime (p^d) b from hb.pow_left).dvd_of_dvd_mul_right
    rw [val]
    apply dvd_mul_of_dvd_left
    apply dvd_trans (pow_dvd_pow p bound)
    rw [pow_add,pow_mul]
    exact mul_dvd_mul (pow_dvd_pow_of_dvd (show p^e ∣ N from ⟨T,hN⟩) _) (dvd_refl _)
  have eq : col (runMat N) l (col (runMat N) (r::rs) v) = (u,u*v.2) := by
    simpa only [col,List.foldr_append] using image
  have h := (pull_factor hp hN hT l (col (runMat N) (r::rs) v) (e+j)
    (by rw [eq]; exact hu) (by rw [eq]; exact dvd_mul_of_dvd_left hu _)).2
  change p^(e+j) ∣ N*(col (runMat N) rs v).1 at h
  apply (show IsCoprime (p^j) T from hT.pow_left).dvd_of_dvd_mul_left
  apply (mul_dvd_mul_iff_left (pow_ne_zero e hp)).mp
  rw [← mul_assoc,← hN,← pow_add]
  exact h

/-- The transpose exchanges the common multiplier with the signed
complementary multiplier on the vector (1,-1). -/
theorem dual_gain (N p : ℤ) (z : ℕ) (rs : List ℕ) (u a b : ℤ)
    (hn : N ≠ 0) (image : col (runMat N) rs (1,1) = (u,u))
    (val : p^z * (u*b) = N^rs.length * a) :
    ∃ w : ℤ, col (runMat N) rs.reverse (1,-1) = (w,-w) ∧
      w*a = N^rs.length * p^z * ((-1:ℤ)^rs.length*b) := by
  let f := runMat N
  have h := characteristic f rs u image
  have sd : scale f rs = N^rs.length := by
    simp [scale,f,runMat]
  rw [sd] at h
  change col f rs (1,1) = (u,u) at image
  rw [linear] at image
  simp only [one_mul,Prod.mk.injEq] at image
  refine ⟨tr f rs-u,?_,?_⟩
  · have h₁ := transpose f rs (1,0) (1,-1)
    have h₂ := transpose f rs (0,1) (1,-1)
    simp only [dot,one_mul,zero_mul,add_zero,zero_add,neg_one_mul] at h₁ h₂
    change col f rs.reverse (1,-1) = _
    apply Prod.ext
    · simp only [← h₁,tr]
      linear_combination -image.2
    · simp only [← h₂,tr]
      linear_combination image.1
  · apply mul_left_cancel₀ (pow_ne_zero rs.length hn)
    linear_combination -(tr f rs-u)*val + (p^z*b)*h

#print runMat
#print gain_prefix
#print axioms gain_prefix
#print dual_gain
#print axioms dual_gain

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

private def mat243 (r : ℕ) : Vec := (r,74256)

/-- If a return at N=74256 has multiplier divisible by 13^50 at 13,
its chronological prefix rs before digit r satisfies this congruence.
Lists here are in reverse chronological order. -/
theorem prefix243 (l rs : List ℕ) (r j : ℕ)
    (bound : 2*l.length+(j+1) ≤ (l ++ r::rs).length+50)
    (pos : ∀ i ∈ l ++ r::rs, 0 < i)
    (ret : (l ++ r::rs).foldr (fun (i : ℕ) (x : ℚ) => x⁻¹ + i/74256) 1 = 1)
    (u v : ℤ) (hv : IsCoprime (13:ℤ) v)
    (val : rawTop 74256 (l ++ r::rs)*v = 74256^(l ++ r::rs).length * 13^50 * u) :
    (13:ℤ)^j ∣ rawTop 74256 rs := by
  let w := l ++ r::rs
  have hr : (col mat243 w (1,1)).1 = (col mat243 w (1,1)).2 := by
    obtain ⟨_,hy,h⟩ := den_reps (by decide : 0 < 1) (by decide : 0 < 74256) w pos
    have eq : Projection.norm 1 ((74256:ℕ):ℤ) = mat243 := by
      funext i
      simp [mat243,Projection.norm,den,num]
    rw [eq] at h hy
    apply Int.cast_injective (α:=ℚ)
    apply (div_eq_one_iff_eq (by positivity : ((col mat243 w (1,1)).2:ℚ) ≠ 0)).mp
    norm_num at h
    exact h.symm.trans ret
  apply gain_prefix (p:=13) (e:=1) (N:=74256) (T:=5712)
    (by decide) (by decide) (Nat.isCoprime_iff_coprime.mpr (by decide : Nat.Coprime 13 5712))
    l rs r j 50 (1,1) (by omega) (rawTop 74256 w) u v hv _ val
  change col mat243 w (1,1) = (rawTop 74256 w,rawTop 74256 w*1)
  rw [mul_one]
  exact Prod.ext rfl hr.symm

#print prefix243
#print axioms prefix243

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

private lemma first_units (a b : ℕ) (ha : 0 < a ∧ a ≤ 102) (hb : 0 < b ∧ b < 169)
    (h2 : (13:ℤ)^2 ∣ (b:ℤ)*((a:ℤ)+74256)+74256^2) :
    13 ∣ a ∧ 13 ∣ b := by
  have hd : (13:ℤ)^2 ∣ (b:ℤ)*((a:ℤ)+74256) := by
    simpa using dvd_sub h2 (by decide : (13:ℤ)^2 ∣ 74256^2)
  clear h2
  have hp : Prime (13:ℤ) := Nat.prime_iff_prime_int.mp (by decide : Nat.Prime 13)
  have he := hp.dvd_or_dvd (dvd_trans (dvd_pow_self 13 (by decide : 2 ≠ 0)) hd)
  rcases he with ⟨x,hx⟩|⟨x,hx⟩
  · rw [hx,mul_assoc,pow_two] at hd
    have hh := hp.dvd_or_dvd ((mul_dvd_mul_iff_left (by decide : (13:ℤ) ≠ 0)).mp hd)
    clear hd
    omega
  · rw [hx,← mul_assoc,mul_comm (b:ℤ) 13,mul_assoc,pow_two] at hd
    have hh := hp.dvd_or_dvd ((mul_dvd_mul_iff_left (by decide : (13:ℤ) ≠ 0)).mp hd)
    clear hd
    omega

/-- At k at most 53 the first two chronological runs together cost at least 48. -/
theorem first_two243 (l : List ℕ) (a b c d : ℕ)
    (hl : l.length ≤ 49) (ha : 0 < a ∧ a ≤ 102) (hb : 0 < b ∧ b < 169)
    (hc : 0 < c ∧ c < 169) (height : a+c ≤ b+102)
    (pos : ∀ r ∈ l ++ [d,c,b,a], 0 < r)
    (ret : (l ++ [d,c,b,a]).foldr (fun (r : ℕ) (x : ℚ) => x⁻¹ + r/74256) 1 = 1)
    (u v : ℤ) (hv : IsCoprime (13:ℤ) v)
    (val : rawTop 74256 (l ++ [d,c,b,a])*v = 74256^(l.length+4) * 13^50 * u) :
    13 ∣ a ∧ 13 ∣ b ∧ 52 ≤ a+b := by
  have h3 := prefix243 l [c,b,a] d 4 (by simp; omega) pos ret u v hv
    (by simpa using val)
  have eq : (l ++ [d]) ++ c::[b,a] = l ++ [d,c,b,a] := by simp
  have h2 := prefix243 (l ++ [d]) [b,a] c 2 (by simp; omega)
    (by rw [eq]; exact pos) (by rw [eq]; exact ret) u v hv
    (by rw [eq]; simpa using val)
  have div : 13 ∣ a ∧ 13 ∣ b := by
    apply first_units a b ha hb
    simpa [rawTop,col,act,pow_two] using h2
  refine ⟨div.1,div.2,?_⟩
  by_contra! bad
  have cases : a=13 ∧ b=13 ∨ a=13 ∧ b=26 ∨ a=26 ∧ b=13 := by omega
  clear h2 pos ret val
  rcases cases with ⟨rfl,rfl⟩|⟨rfl,rfl⟩|⟨rfl,rfl⟩
  · have tab : ∀ i : Fin 169, 13+i.val ≤ 13+102 →
        ¬ (13:ℤ)^4 ∣ rawTop 74256 [i.val,13,13] := by decide +kernel
    exact tab ⟨c,hc.2⟩ height h3
  · have tab : ∀ i : Fin 169, 13+i.val ≤ 26+102 →
        ¬ (13:ℤ)^4 ∣ rawTop 74256 [i.val,26,13] := by decide +kernel
    exact tab ⟨c,hc.2⟩ height h3
  · have tab : ∀ i : Fin 169, 26+i.val ≤ 13+102 →
        ¬ (13:ℤ)^4 ∣ rawTop 74256 [i.val,13,26] := by decide +kernel
    exact tab ⟨c,hc.2⟩ height h3

#print first_two243
#print axioms first_two243

end Boomerang.Projection.Cyclic

namespace Boomerang.Projection.Cyclic

private def evens (rs : List ℕ) : ℕ := (rs.map fun i => if 2 ∣ i then 1 else 0).sum

private lemma parity_lower (rs : List ℕ) :
    ((totals rs).1+(rs.length+1)/2)%2 + ((totals rs).2+rs.length/2)%2 ≤ evens rs := by
  induction rs with
  | nil => decide
  | cons r rs ih =>
    simp only [evens,List.map_cons,List.sum_cons] at ih ⊢
    rw [totals_cons,List.length_cons]
    simp only
    split <;> omega

private lemma even_factor (rs : List ℕ) :
    (2:ℤ)^evens rs ∣ (col (runMat 48620) rs (1,1)).1 ∧
    (2:ℤ)^evens rs ∣ (col (runMat 48620) rs (1,1)).2 := by
  induction rs with
  | nil => simp [evens,col]
  | cons r rs ih =>
    let a : ℕ := if 2 ∣ r then 1 else 0
    have dr : (2:ℤ)^a ∣ (r:ℤ) := by
      dsimp only [a]
      split
      · rw [pow_one]; omega
      · simp
    have dn : (2:ℤ)^a ∣ 48620 := by unfold a; split <;> decide
    have e : evens (r::rs) = a+evens rs := rfl
    rw [e,pow_add]
    exact ⟨dvd_add (mul_dvd_mul dr ih.1) (mul_dvd_mul dn ih.2),mul_dvd_mul dn ih.1⟩

/-- The negative 2-exponent of magnitude 59 rules out 31 runs at
N=48620 when both parity totals are even. -/
theorem exclude31 (rs : List ℕ) (len : rs.length = 31)
    (ev : 2 ∣ (totals rs).1 ∧ 2 ∣ (totals rs).2)
    (pos : ∀ r ∈ rs, 0 < r)
    (ret : rs.foldr (fun (i : ℕ) (x : ℚ) => x⁻¹ + i/48620) 1 = 1)
    (a b : ℤ) (ha : IsCoprime (2:ℤ) a)
    (val : 2^59 * (rawTop 48620 rs*b) = 48620^rs.length * a) : False := by
  let f := runMat 48620
  have image : col f rs (1,1) = (rawTop 48620 rs,rawTop 48620 rs) := by
    obtain ⟨_,hy,h⟩ := den_reps (by decide : 0 < 1) (by decide : 0 < 48620) rs pos
    have eq : Projection.norm 1 ((48620:ℕ):ℤ) = f := by
      funext i
      simp [f,runMat,Projection.norm,den,num]
    rw [eq] at h hy
    refine Prod.ext rfl (Eq.symm ?_)
    apply Int.cast_injective (α:=ℚ)
    apply (div_eq_one_iff_eq (by positivity : ((col f rs (1,1)).2:ℚ) ≠ 0)).mp
    norm_num at h
    exact h.symm.trans ret
  obtain ⟨w,hw,hval⟩ := dual_gain 48620 2 59 rs _ a b (by decide) image val
  match rs with
  | [] => simp at len
  | [_] => simp at len
  | r::t::l =>
    have hr : (4:ℤ) ∣ (r:ℤ) := by
      have e : (r::t::l).reverse = l.reverse ++ t::[r] := by simp
      have h := gain_prefix (N:=48620) (p:=2) (e:=2) (T:=12155)
        (by decide) (by decide) (Nat.isCoprime_iff_coprime.mpr (by decide : Nat.Coprime 2 12155))
        l.reverse [r] t 3 59 (1,-1) (by simp at len ⊢; omega) w ((-1)^(r::t::l).length*b)
        a ha (by rw [← e]; simpa using hw) (by rw [← e,List.length_reverse]; exact hval)
      norm_num [col,act,runMat] at h
      omega
    have h4 : (4:ℤ) ∣ (col f (t::l) (1,1)).1 ∧ (4:ℤ) ∣ (col f (t::l) (1,1)).2 := by
      have bound := parity_lower (t::l)
      rw [totals_cons] at ev
      rw [List.length_cons] at len
      have hd := pow_dvd_pow (2:ℤ) (show 2 ≤ evens (t::l) by omega)
      exact ⟨dvd_trans hd (even_factor _).1,dvd_trans hd (even_factor _).2⟩
    have h16 : (16:ℤ) ∣ rawTop 48620 (r::t::l) :=
      dvd_add (mul_dvd_mul hr h4.1) (mul_dvd_mul (by decide : (4:ℤ) ∣ 48620) h4.2)
    have bad : (2:ℤ)^63 ∣ 48620^31 := by
      apply (show IsCoprime ((2:ℤ)^63) a from ha.pow_left).dvd_of_dvd_mul_right
      rw [← len,← val]
      exact mul_dvd_mul (dvd_refl ((2:ℤ)^59)) (dvd_mul_of_dvd_left h16 b)
    exact (by decide : ¬(2:ℤ)^63 ∣ 48620^31) bad

#print exclude31
#print axioms exclude31

end Boomerang.Projection.Cyclic
