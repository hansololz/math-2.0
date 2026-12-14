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
    ((col (proj q 5 t) rs (1,0)).2 = 0 ∨ ∃ a, rs = q::a) := by
  have hq0 : 0 < q := by rw [hq]; positivity
  have hp : Nat.Prime 5 := by decide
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
      · have hh : proj q 5 t q = (1,t) := by simp [proj,hd,Projection.norm,hu]
        simp only [col,List.foldr_cons,hh,act] at hx hy ⊢
        simp [hx,hy]
      · exact (apart ⟨[],a,rfl⟩).elim
    · have hh : proj q 5 t i = (1,0) := by simp [proj,below_prime hp hq,hd]
      simp only [col,List.foldr_cons,hh,act] at hx ⊢
      simp [hx]

theorem central {T : ℕ} (hq : q = 5^e) (he : 0 < e) (hT : 0 < T)
    (rs : List ℕ) (ne : rs ≠ []) (pos : ∀ i ∈ rs, 0 < i)
    (bal : (totals rs).1 = (totals rs).2) (sm : (totals rs).1 < 2*q)
    (sz : (totals rs).1^2+(totals rs).1 < q*T)
    (ret : value (q*T) rs = 1) :
    ∃ a b : List ℕ, a ≠ [] ∧ b ≠ [] ∧ rs = a.reverse ++ q::q::b := by
  have hp : Nat.Prime 5 := by decide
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
  have hd : 5 ∣ q := hq.symm ▸ dvd_pow_self 5 he.ne'
  have h := reduce_difference hp hq hd (Int.ModEq.refl (T:ℤ)) hT _ pos ret
  obtain ⟨a,_⟩ := light_end hp hq (pos l (by simp)) (by omega) (T:ℤ)
  obtain ⟨b,_⟩ := light_end hp hq (pos r (by simp)) (by omega) (T:ℤ)
  have hx : dot (1,-1) (col (proj q 5 T) (l::rs++[r]) (1,1)) =
      (col (proj q 5 T) rs (1,0)).1 := by
    simp [col,List.foldr_append,a,b,dot,act]
  change (5:ℤ) ∣ dot (1,-1) (col (proj q 5 T) (l::rs++[r]) (1,1)) at h
  rw [hx] at h
  have hpair : ∃ a b, rs = a ++ q::q::b := by
    by_contra hh
    have hsm : (totals (l::rs++[r])).1 < 2*q ∧ (totals (l::rs++[r])).2 < 2*q :=
      ⟨sm,by rw [← bal]; exact sm⟩
    have hf := (isolated (t := T) hq rs (fun i hi => pos i (by simp [rs] at hi; simp [hi]))
      (fun i hi => run_lt _ hsm i (by simp [hi])) hh).1
    rw [hf] at h
    norm_num at h
  obtain ⟨u,v,hu⟩ := hpair
  refine ⟨(l::u).reverse,v++[r],by simp,by simp,?_⟩
  change l::(rs++[r]) = _
  rw [hu]
  simp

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
