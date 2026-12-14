import Mathlib

namespace Merge
def step (n : ℕ) := n+n/n.maxPrimeFac+1

def edge (B y : ℕ) : Prop :=
  ∃ p q : ℕ, p.Prime ∧ 0<q ∧ q.maxPrimeFac ≤ p ∧
    p*q ≤ B ∧ B ≤ (p+1)*q ∧ (p+1)*q+1=y

lemma productStep {p q : ℕ} (hp : p.Prime) (hq : 0<q) (le : q.maxPrimeFac≤p) :
    step (p*q) = (p+1)*q+1 := by
  unfold step
  rw [Nat.maxPrimeFac_mul hp.ne_zero hq.ne', hp.maxPrimeFac_eq_self,
      max_eq_left le, Nat.mul_div_cancel_left _ hp.pos]
  ring

theorem crossing (B y : ℕ) (hB : 3≤B) :
    (∃ n, 1≤n ∧ n≤B ∧ B<step n ∧ step n=y) ↔ edge B y := by
  constructor
  · rintro ⟨n,hn,hb,hx,rfl⟩
    have hn' : 1<n := by
      by_contra! bad
      have : n=1 := by omega
      subst n
      simp [step] at hx
      omega
    let p := n.maxPrimeFac
    have hp : p.Prime := Nat.prime_maxPrimeFac_of_one_lt hn'
    obtain ⟨q,hq⟩ := (Nat.maxPrimeFac_dvd : p ∣ n)
    have qp : 0<q := Nat.pos_of_mul_pos_left (hq ▸ hn : 0<p*q)
    have le : q.maxPrimeFac≤p := by
      have e : (p*q).maxPrimeFac = p := congrArg Nat.maxPrimeFac hq.symm
      rw [Nat.maxPrimeFac_mul hp.ne_zero qp.ne',hp.maxPrimeFac_eq_self] at e
      omega
    have s := productStep hp qp le
    rw [← hq] at s
    exact ⟨p,q,hp,qp,le,le_trans (le_of_eq hq.symm) hb,by omega,s.symm⟩
  · rintro ⟨p,q,hp,hq,le,u,v,rfl⟩
    have s := productStep hp hq le
    exact ⟨p*q,Nat.mul_pos hp.pos hq,u,by omega,s⟩

theorem twoChoices {B p q : ℕ} (hq : 0<q) :
    (p*q≤B ∧ B≤(p+1)*q) ↔
    (p=B/q ∨ (p+1=B/q ∧ B%q=0)) := by
  have nonneg := Nat.zero_le (B%q)
  have t := Nat.mod_add_div B q
  have u := Nat.mod_lt B hq
  constructor
  · rintro ⟨l,r⟩
    have h := (Nat.le_div_iff_mul_le hq).2 l
    by_cases e : p=B/q
    · exact Or.inl e
    right
    have d := Nat.mul_le_mul_left q (show p+1≤B/q by omega)
    rw [mul_comm (p+1)] at r
    have h1 : q*(p+1)=q*(B/q) := by omega
    exact ⟨Nat.eq_of_mul_eq_mul_left hq h1,by omega⟩
  · rintro (e|⟨e,v⟩)
    · subst p
      rw [add_mul,one_mul,mul_comm (B/q)]
      constructor <;> omega
    · have h := Nat.mul_le_mul_left q (show p≤B/q by omega)
      rw [← e] at t
      constructor <;> nlinarith

def hits (a b : ℕ) := ∃ n : ℕ, step^[n] a = b

lemma trans {a b c : ℕ} (u : hits a b) (v : hits b c) : hits a c := by
  obtain ⟨m,rfl⟩ := u
  obtain ⟨n,rfl⟩ := v
  exact ⟨n+m,by rw [Function.iterate_add_apply]⟩

lemma reach (B : ℕ) (hB : 3≤B) (a : ℕ) (ha : 1≤a) (h : a≤B) :
    ∃ y, edge B y ∧ hits a y := by
  by_cases t : B<step a
  · exact ⟨step a,(crossing B _ hB).mp ⟨a,ha,h,t,rfl⟩,1,rfl⟩
  have s : a<step a := Nat.lt_succ_of_le (Nat.le_add_right _ _)
  obtain ⟨y,hy,hit⟩ := reach B hB (step a) (by omega) (by omega)
  exact ⟨y,hy,trans ⟨1,rfl⟩ hit⟩
termination_by B-a
decreasing_by omega

theorem criterion :
    (∀ a b, 1≤a → 1≤b → ∃ i j : ℕ, ∀ k : ℕ, step^[i+k] a = step^[j+k] b) ↔
    (∀ B ≥ 3, ∃ z, ∀ y, edge B y → hits y z) := by
  constructor
  · intro merge B hB
    have aux (N : ℕ) : ∃ z, 1≤z ∧ ∀ y, 1≤y → y≤N → hits y z := by
      induction N with
      | zero => exact ⟨1,le_rfl,fun _ _ _ => by omega⟩
      | succ n ih =>
        obtain ⟨z,hz,H⟩ := ih
        obtain ⟨i,j,e⟩ := merge z (n+1) hz (by omega)
        have hij : step^[i] z = step^[j] (n+1) := e 0
        have pos (m : ℕ) : 1 ≤ step^[m] z := by
          induction m with
          | zero => exact hz
          | succ m ih => rw [Function.iterate_succ_apply']; exact Nat.succ_pos _
        refine ⟨step^[i] z,pos i,?_⟩
        intro y hy le
        by_cases l : y≤n
        · exact trans (H y hy l) ⟨i,rfl⟩
        have : y=n+1 := by omega
        exact ⟨j,by rw [this,hij]⟩
    obtain ⟨z,_,H⟩ := aux (2*B+1)
    refine ⟨z,fun y hy => ?_⟩
    obtain ⟨n,_,hn,_,rfl⟩ := (crossing B y hB).mpr hy
    apply H (step n) (Nat.succ_pos _)
    unfold step
    have := Nat.div_le_self n n.maxPrimeFac
    omega
  · intro join a b ha hb
    let B := a+b+3
    have hB : 3≤B := by unfold B; omega
    obtain ⟨z,hz⟩ := join B hB
    obtain ⟨x,hx,rx⟩ := reach B hB a ha (by unfold B;omega)
    obtain ⟨y,hy,ry⟩ := reach B hB b hb (by unfold B;omega)
    obtain ⟨i,hi⟩ := trans rx (hz x hx)
    obtain ⟨j,hj⟩ := trans ry (hz y hy)
    exact ⟨i,j,fun k => by
      rw [add_comm i,add_comm j,Function.iterate_add_apply,Function.iterate_add_apply,hi,hj]⟩

#print axioms crossing
#print axioms twoChoices
#print axioms criterion
end Merge

namespace Merge

lemma largeDiv {i j t : ℕ} (ht : 0 < t) (hi : t ≤ i) (hj : t ≤ j) :
    t  ≤  (i*j)/(i*j).maxPrimeFac := by
  have ip : 0 < i := by omega
  have jp : 0 < j := by omega
  have p : 0  <  (i*j).maxPrimeFac :=
    Nat.one_le_maxPrimeFac_iff.mpr (Nat.mul_pos ip jp)
  apply (Nat.le_div_iff_mul_le p).mpr
  rw [Nat.maxPrimeFac_mul ip.ne' jp.ne']
  rcases le_total i.maxPrimeFac j.maxPrimeFac with h|h
  · rw [max_eq_right h]
    exact Nat.mul_le_mul hi Nat.maxPrimeFac_le
  · rw [max_eq_left h, mul_comm i]
    exact Nat.mul_le_mul hj Nat.maxPrimeFac_le

lemma interval {t n : ℕ} (ht : 0 < t)
    (lo : (2*t).factorial*(t+1)+t  ≤  n)
    (hi : n  ≤  (2*t).factorial*(t+1)+2*t) : t ≤  n/n.maxPrimeFac := by
  let i := n-(2*t).factorial*(t+1)
  have il : t ≤ i := by unfold i; omega
  have ih : i ≤ 2*t := by unfold i; omega
  obtain ⟨u,hu⟩ := Nat.dvd_factorial (show 0 < i by omega) ih
  have up : 0 < u := by
    have h := Nat.factorial_pos (2*t)
    rw [hu] at h
    exact Nat.pos_of_mul_pos_left h
  have e : n=i*(u*(t+1)+1) := by
    rw [mul_add, mul_one, ← mul_assoc, ← hu]
    unfold i
    omega
  rw [e]
  apply largeDiv ht il
  nlinarith

lemma getInterval {a t : ℕ} (ht : 0 < t) (ha : a < t)
    (small : ∀ n : ℕ, step^[n] a / (step^[n] a).maxPrimeFac  <  t) : False := by
  classical
  let B := (2*t).factorial*(t+1)+t
  have grows (n : ℕ) : n  ≤  step^[n] a := by
    induction n with
    | zero => exact Nat.zero_le _
    | succ n ih =>
      rw [Function.iterate_succ_apply']
      exact Nat.succ_le_succ (le_trans ih (Nat.le_add_right _ _))
  have ex : ∃ n, B  ≤  step^[n] a := ⟨B,grows B⟩
  let m := Nat.find ex
  have top : B  ≤  step^[m] a := Nat.find_spec ex
  have mp : 0 < m := by
    by_contra! bad
    rw [show m=0 by omega] at top
    change B  ≤  a at top
    unfold B at top
    omega
  have prior : step^[m-1] a  <  B := lt_of_not_ge (Nat.find_min ex (show m-1 < m by omega))
  have e : step^[m] a = step (step^[m-1] a) :=
    calc
      _ = step^[m-1+1] a := by rw [Nat.sub_add_cancel mp]
      _ = _ := Function.iterate_succ_apply' _ _ _
  have hi : step^[m] a  ≤  (2*t).factorial*(t+1)+2*t := by
    have u := small (m-1)
    change step^[m] a = step^[m-1] a + step^[m-1] a / (step^[m-1] a).maxPrimeFac + 1 at e
    unfold B at prior
    omega
  exact (not_lt_of_ge (interval ht top hi)) (small m)

theorem unboundedCofactor (a K N : ℕ) :
    ∃ n ≥ N, K  <  step^[n] a / (step^[n] a).maxPrimeFac := by
  by_contra! h
  let b := step^[N] a
  apply getInterval (a:=b) (t:=b+K+1) (by omega) (by omega)
  intro n
  have s := h (n+N) (by omega)
  rw [Function.iterate_add_apply] at s
  unfold b
  omega

#print axioms unboundedCofactor
end Merge


namespace Encoding

def Valid (M n : ℕ) : List ℕ → List ℕ → Prop
  | [], [] => True
  | t :: ts, q :: qs =>
      (∃ p, n = p*q ∧ Nat.Coprime p M) ∧
      q = Nat.gcd q M * t ∧
      Valid (Nat.lcm M q) (n+q+1) ts qs
  | _, _ => False

lemma cancel {M n q : ℕ} (h : ∃ p, n = p*q ∧ Nat.Coprime p M) :
    Nat.gcd n M = Nat.gcd q M := by
  obtain ⟨p,rfl,cp⟩ := h
  rw [Nat.gcd_comm, Nat.mul_comm p, Nat.gcd_comm q]
  exact Nat.Coprime.gcd_mul_right_cancel_right q cp

theorem injective {ts qs rs : List ℕ} {M n m : ℕ}
    (con : n ≡ m [MOD M]) (a : Valid M n ts qs) (b : Valid M m ts rs) :
    qs = rs := by
  induction ts generalizing qs rs M n m with
  | nil =>
    cases qs <;> cases rs <;> simp_all [Valid]
  | cons t ts ih =>
    cases qs with
    | nil => simp [Valid] at a
    | cons q qs =>
      cases rs with
      | nil => simp [Valid] at b
      | cons r rs =>
        simp only [Valid] at a b
        have e : q = r := by
          have h := con.gcd_eq
          rw [cancel a.1, cancel b.1] at h
          exact a.2.1.trans ((congrArg (· * t) h).trans b.2.1.symm)
        subst r
        have cm : n ≡ m [MOD q] := by
          obtain ⟨p,hp,_⟩ := a.1
          obtain ⟨s,hs,_⟩ := b.1
          simp [Nat.ModEq,hp,hs]
        have cl := Nat.modEq_and_modEq_iff_modEq_lcm.mp ⟨con,cm⟩
        exact congrArg (List.cons q) (ih ((cl.add_right q).add_right 1) a.2.2 b.2.2)

#print axioms injective
end Encoding
