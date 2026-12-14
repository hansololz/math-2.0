import Mathlib

namespace Orbit
def F (x y : ℕ) := Nat.gcd x y + (x+y) / Nat.gcd x y

lemma eqn {x y z : ℕ} (_hx : 0 < x) (h : F x y = z) :
    Nat.gcd x y * z = Nat.gcd x y ^ 2 + x + y := by
  subst z
  unfold F
  rw [mul_add, Nat.mul_div_cancel' (dvd_add (Nat.gcd_dvd_left x y) (Nat.gcd_dvd_right x y))]
  ring

lemma twice {x d : ℕ} (h : d ∣ x) (lt : d < x) : 2*d ≤ x := by
  obtain ⟨k,rfl⟩ := h
  have : 2 ≤ k := by
    by_contra! hk
    interval_cases k <;> simp at lt
  rw [mul_comm 2]
  exact Nat.mul_le_mul_left d this

set_option maxHeartbeats 4000000 in
theorem sorted (a b c : ℕ) (ha : 0<a) (ab : a≤b) (bc : b≤c)
    (hc : F a b = c) (hb : F a c = b) (h : F b c = a) :
    a=27 ∧ b=32 ∧ c=60 := by
  have A := eqn (by omega : 0<b) h
  have B := eqn ha hb
  have C := eqn ha hc
  clear h hb hc
  have fd := Nat.gcd_dvd_left b c
  have fc := Nat.gcd_dvd_right b c
  have ed := Nat.gcd_dvd_left a c
  have ec := Nat.gcd_dvd_right a c
  have da := Nat.le_of_dvd ha (Nat.gcd_dvd_left a b)
  have dp := Nat.gcd_pos_of_pos_left b ha
  have fp := Nat.gcd_pos_of_pos_left c (show 0<b by omega)
  have ep := Nat.gcd_pos_of_pos_left c ha
  have ea := Nat.le_of_dvd ha ed
  generalize hf : Nat.gcd b c = f at *
  generalize he : Nat.gcd a c = e at *
  generalize hd : Nat.gcd a b = d at *
  have f2 : 2≤f := by
    by_contra! bad
    have : f=1 := by omega
    subst this
    simp at A
    omega
  have fa : f<a := by
    by_contra! bad
    nlinarith [Nat.mul_le_mul_left f bad]
  have cb : b<c := by
    by_contra! bad
    have : c=b := by omega
    subst this
    rw [Nat.gcd_self] at hf
    omega
  have gap := Nat.le_of_dvd (Nat.sub_pos_of_lt cb) (Nat.dvd_sub fc fd)
  have d1 : d=1 := by
    by_contra! bad
    have t := Nat.mul_le_mul_left d (show b+2≤c by omega)
    have v : 2*b+d*d ≤ d*b+2*d := by
      nlinarith [Nat.mul_le_mul_left (d-2) (show d≤b by omega),
        Nat.sub_add_cancel (show 2≤d by omega),
        congrArg (fun x => x*b) (Nat.sub_add_cancel (show 2≤d by omega)),
        congrArg (fun x => x*d) (Nat.sub_add_cancel (show 2≤d by omega))]
    have : a=b := by nlinarith
    subst this
    rw [Nat.gcd_self] at hd
    have : c=a+2 := by
      subst hd
      apply Nat.eq_of_mul_eq_mul_left ha
      nlinarith
    have : f=2 := by omega
    subst this
    nlinarith
  subst d1
  have cc : c=a+b+1 := by nlinarith
  have e2 : 2≤e := by
    by_contra! bad
    have : e=1 := by omega
    subst this
    nlinarith
  have eb := twice (show e ∣ b+1 by
    have t := Nat.dvd_sub ec ed
    rwa [show c-a=b+1 by omega] at t) (by omega)
  have af := twice (show f ∣ a+1 by
    have t := Nat.dvd_sub fc fd
    rwa [show c-b=a+1 by omega] at t) (by omega)
  have e7 : e≤7 := by
    by_contra! bad
    nlinarith [Nat.mul_le_mul_left e eb, Nat.mul_le_mul_left e (show 8≤e by omega),
      Nat.mul_le_mul (show 3≤e by omega) eb]
  have bound : b≤2*a+5 := by
    interval_cases e <;> nlinarith
  have f11 : f≤11 := by
    by_contra! bad
    nlinarith [Nat.mul_le_mul_left f af, Nat.mul_le_mul_left f (show 12≤f by omega)]
  interval_cases e <;> interval_cases f <;> norm_num at A B <;> omega

#print axioms sorted
end Orbit

namespace Escape
open Orbit

def safe (p : ℕ) : ℕ → ℕ → ℕ → Bool
  | 0, a, b => a == 5 && b == 17
  | n+1, a, b => (!(a == 0 && b == 0)) && safe p n b ((a+b+1)%p)

def Guard (p a b : ℕ) := ∃ n, safe p (n+1) (a%p) (b%p) = true

lemma step {p a b : ℕ} (hp : 17 < p) (start : Guard p 5 17) (h : Guard p a b) :
    (¬ (p ∣ a ∧ p ∣ b)) ∧ Guard p b (a+b+1) := by
  obtain ⟨n, hn⟩ := h
  rw [safe, Bool.and_eq_true] at hn
  constructor
  · rintro ⟨u,v⟩
    simp [Nat.mod_eq_zero_of_dvd u, Nat.mod_eq_zero_of_dvd v] at hn
  · have r : (a%p+b%p+1)%p=(a+b+1)%p := by
      rw [← Nat.mod_add_mod (a%p+b%p) p 1, ← Nat.add_mod a b p, Nat.mod_add_mod]
    rw [r] at hn
    cases n with
    | succ n => exact ⟨n,hn.2⟩
    | zero =>
      have h0 := hn.2
      simp [safe] at h0
      unfold Guard
      rw [h0.1,h0.2]
      obtain ⟨k,hk⟩ := start
      rw [Nat.mod_eq_of_lt (show 5<p by omega), Nat.mod_eq_of_lt hp] at hk
      exact ⟨k,hk⟩

set_option maxRecDepth 10000
set_option maxHeartbeats 2000000
lemma s179 : Guard 179 5 17 := ⟨177, by decide +kernel⟩
lemma s181 : Guard 181 5 17 := ⟨89, by decide +kernel⟩

def inv (a b : ℕ) : Prop :=
  a*(a+b+3) = b*(b+1)+179 ∨ b*(b+1) = a*(a+b+3)+181

lemma nextInv {a b : ℕ} (h : inv a b) : inv b (a+b+1) := by
  rcases h with h|h
  · right; nlinarith
  · left; nlinarith

def st : ℕ → ℕ × ℕ
  | 0 => (5,17)
  | n+1 => ((st n).2, F (st n).1 (st n).2)

theorem escape (n : ℕ) :
    inv (st n).1 (st n).2 ∧ Guard 179 (st n).1 (st n).2 ∧
    Guard 181 (st n).1 (st n).2 ∧ n+5 ≤ (st n).1 ∧ (st n).1 < (st n).2 := by
  induction n with
  | zero => exact ⟨by unfold inv; decide, s179, s181, by decide, by decide⟩
  | succ n ih =>
    obtain ⟨hi,h1,h2,h3,h4⟩ := ih
    have t1 := step (by decide) s179 h1
    have t2 := step (by decide) s181 h2
    generalize ha : (st n).1 = a at *
    generalize hb : (st n).2 = b at *
    have u := dvd_mul_of_dvd_left (Nat.gcd_dvd_left a b) (a+b+3)
    have v := dvd_mul_of_dvd_left (Nat.gcd_dvd_right a b) (b+1)
    have hg : Nat.gcd a b = 1 := by
      rcases hi with h|h
      · rw [h] at u
        have d := (Nat.dvd_add_right v).mp u
        rcases (Nat.dvd_prime (by decide : Nat.Prime 179)).mp d with q|q
        · exact q
        · exact False.elim (t1.1 (q ▸ (show Nat.gcd a b ∣ a ∧ Nat.gcd a b ∣ b from
             ⟨Nat.gcd_dvd_left a b,Nat.gcd_dvd_right a b⟩)))
      · rw [h] at v
        have d := (Nat.dvd_add_right u).mp v
        rcases (Nat.dvd_prime (by decide : Nat.Prime 181)).mp d with q|q
        · exact q
        · exact False.elim (t2.1 (q ▸ (show Nat.gcd a b ∣ a ∧ Nat.gcd a b ∣ b from
             ⟨Nat.gcd_dvd_left a b,Nat.gcd_dvd_right a b⟩)))
    have hf : F a b = a+b+1 := by simp [F,hg,add_comm]
    rw [st]
    simp only [ha,hb,hf]
    exact ⟨nextInv hi,t1.2,t2.2,by omega,by omega⟩

theorem tends : Filter.Tendsto (fun n => (st n).1) Filter.atTop Filter.atTop := by
  apply Filter.tendsto_atTop.2
  intro k
  filter_upwards [Filter.eventually_ge_atTop k] with n hn
  have := (escape n).2.2.2.1
  omega

#print axioms tends
end Escape

namespace Return
open Orbit
set_option maxHeartbeats 2000000

lemma gap {a b c d : ℕ} (h : a ≤ b) (k : c ≤ d) : a*d+b*c ≤ a*c+b*d := by
  obtain ⟨x,rfl⟩ := Nat.exists_eq_add_of_le h
  obtain ⟨y,rfl⟩ := Nat.exists_eq_add_of_le k
  nlinarith

lemma gt1 {u v : ℕ} (hu : 0<u) (h : Nat.gcd u v ≠ 1) : 2 ≤ Nat.gcd u v := by
  have := Nat.gcd_pos_of_pos_left v hu
  omega

lemma eqtwo {x y : ℕ} (hx : 0<x) (h : Nat.gcd x (x+y) ≠ 1) :
    2 ≤ Nat.gcd x (x+y) ∧ Nat.gcd x (x+y) ∣ y := by
  exact ⟨gt1 hx h,(Nat.dvd_add_right (Nat.gcd_dvd_left x (x+y))).mp
    (Nat.gcd_dvd_right x (x+y))⟩

lemma jump {x y z : ℕ} (hx : 0<x) (xy : x<y) (yz : y<z)
    (hg : Nat.gcd x y ≠ 1) (f : F x y = z) : x+2=y ∧ y+1=z ∧ 2 ∣ y := by
  have e := eqn hx f
  have s := gt1 hx hg
  have l := Nat.gcd_dvd_left x y
  have r := Nat.gcd_dvd_right x y
  have p := Nat.le_of_dvd hx l
  have q := Nat.le_of_dvd (Nat.sub_pos_of_lt xy) (Nat.dvd_sub r l)
  generalize Nat.gcd x y = g at *
  have small : g=2 := by
    by_contra! bad
    have u := gap (show 2≤g by omega) (show 2*g≤y by omega)
    have v := gap (show 3≤g by omega) (show 0≤g by omega)
    nlinarith [Nat.mul_le_mul_left g (show y+1≤z by omega)]
  subst g
  norm_num at e
  exact ⟨by omega,by omega,r⟩

lemma noPeak {B A u v M : ℕ}
    (b : 0<B) (a : 0<A) (hu : 0<u) (hv : 0<v)
    (bM : B≤M) (aM : A≤M) (um : u<M) (vm : v<M) (ne : u≠v)
    (f : F B A=u) (g : F A u=v) (h : F u v=M)
    (n1 : Nat.gcd B A ≠ 1) (n2 : Nat.gcd A u ≠ 1)
    (n3 : Nat.gcd u v ≠ 1) (n4 : Nat.gcd v M ≠ 1) : False := by
  have vu : v<u := by
    by_contra! bad
    have w := (jump hu (show u<v by omega) vm n3 h).2.1
    rw [← w] at n4
    simp at n4
  have j := jump hv vu um (by rwa [Nat.gcd_comm]) (by
    unfold F at *
    rwa [Nat.gcd_comm, add_comm v u])
  obtain ⟨ju,jm,ev⟩ := j
  have mm : M=v+3 := by omega
  have ht := n4
  rw [mm] at ht
  have r := eqtwo hv ht
  have d : 3 ∣ v := by
    have t := Nat.le_of_dvd (by decide : 0<3) r.2
    have w := Nat.gcd_dvd_left v (v+3)
    generalize Nat.gcd v (v+3) = k at *
    have : k=3 := by
      rcases r with ⟨r,s⟩
      interval_cases k <;> norm_num at *
    rwa [this] at w
  have c := eqn a g
  have p := gt1 a n2
  have l := Nat.gcd_dvd_right A u
  have k := Nat.le_of_dvd hu l
  generalize Nat.gcd A u = t at *
  have lt : t<u := by
    by_contra! bad
    have : t=u := by omega
    nlinarith
  have t2 := twice l lt
  have t3 : t≠3 := by rintro rfl; omega
  have big : 15≤M := by
    by_contra! bad
    have : v=6 := by omega
    have : t≤4 := by omega
    interval_cases t <;> norm_num at c <;> omega
  have tEq : t=2 := by
    by_contra! bad
    have w := gap (show 4≤t by omega) (show t+4≤v by omega)
    nlinarith
  subst t
  norm_num at c
  have aa : A+9=M := by omega
  have z := eqn b f
  have k2 := gt1 b n1
  have kA := Nat.le_of_dvd a (Nat.gcd_dvd_right B A)
  generalize Nat.gcd B A = w at *
  nlinarith [gap k2 kA]

#print axioms noPeak
end Return

namespace Return
open Orbit
set_option maxHeartbeats 2000000

theorem returns (a : ℕ → ℕ) (pos : ∀ n, 0<a n)
    (recF : ∀ n, F (a n) (a (n+1)) = a (n+2)) (N : ℕ) :
    ∃ n ≥ N, Nat.gcd (a n) (a (n+1)) = 1 := by
  classical
  by_contra! never
  have ne : ∀ n ≥ N, a n ≠ a (n+1) := by
    intro n hn he
    have t := recF n
    rw [he] at t
    have p := pos (n+1)
    have s : a (n+2) = a (n+1)+2 := by
      apply Nat.eq_of_mul_eq_mul_left p
      have h := eqn p t
      rw [Nat.gcd_self] at h
      nlinarith
    have d := never (n+1) (by omega)
    change Nat.gcd (a (n+1)) (a (n+2)) ≠ 1 at d
    rw [s] at d
    obtain ⟨q,r⟩ := eqtwo p d
    have e : Nat.gcd (a (n+1)) (a (n+2))=2 := by
      rw [s]
      exact le_antisymm (Nat.le_of_dvd (by decide) r) q
    have w := eqn p (recF (n+1))
    change Nat.gcd (a (n+1)) (a (n+2)) * a (n+3) =
      Nat.gcd (a (n+1)) (a (n+2)) ^ 2 + a (n+1) + a (n+2) at w
    rw [e] at w
    have u := never (n+2) (by omega)
    change Nat.gcd (a (n+2)) (a (n+3)) ≠ 1 at u
    rw [show a (n+3)=a (n+2)+1 by omega] at u
    simp at u
  have drop : ∀ n ≥ N, ∀ K, a n ≤ K → a (n+1) ≤ K →
      a (n+2) ≤ K → a (n+3) ≤ K → a (n+4) < K := by
    intro n hn K h0 h1 h2 h3
    by_contra! bad
    have dn := ne (n+3) (by omega)
    change a (n+3) ≠ a (n+4) at dn
    have lt : a (n+2)<a (n+4) := by
      by_contra! bad2
      have same : a (n+2)=a (n+4) := by omega
      have t := recF (n+3)
      change F (a (n+3)) (a (n+4)) = a (n+5) at t
      rw [← same] at t
      have u := recF (n+2)
      unfold F at t u
      rw [Nat.gcd_comm, add_comm (a (n+3)) (a (n+2))] at t
      exact ne (n+4) (by omega) (u.symm.trans t)
    exact noPeak (pos n) (pos (n+1)) (pos (n+2)) (pos (n+3))
      (h0.trans bad) (h1.trans bad) lt (by omega) (ne (n+2) (by omega))
      (recF n) (recF (n+1)) (recF (n+2)) (never n hn)
      (never (n+1) (by omega)) (never (n+2) (by omega)) (never (n+3) (by omega))
  let P := fun K : ℕ => ∃ n ≥ N, a n ≤ K ∧ a (n+1) ≤ K ∧ a (n+2) ≤ K ∧ a (n+3) ≤ K
  have ex : ∃ K, P K := by
    exact ⟨a N+a (N+1)+a (N+2)+a (N+3),N,le_rfl,by omega,by omega,by omega,by omega⟩
  let K := Nat.find ex
  obtain ⟨n,hn,h0,h1,h2,h3⟩ := (show P K from Nat.find_spec ex)
  have h4 := drop n hn K h0 h1 h2 h3
  have h5 := drop (n+1) (by omega) K h1 h2 h3 h4.le
  have h6 := drop (n+2) (by omega) K h2 h3 h4.le h5.le
  have h7 := drop (n+3) (by omega) K h3 h4.le h5.le h6.le
  have sm : P (K-1) := by
    refine ⟨n+4,by omega, Nat.le_sub_one_of_lt h4, Nat.le_sub_one_of_lt h5, Nat.le_sub_one_of_lt h6, Nat.le_sub_one_of_lt h7⟩
  have : K ≤ K-1 := Nat.find_min' ex sm
  omega

#print axioms returns
end Return


namespace PeriodBound
open Orbit
def iter (x y : ℕ) : ℕ → ℕ
  | 0 => y
  | n+1 => iter y (F x y) n

lemma common {k : ℕ} {P : ℕ → ℕ → Prop}
    (h : ∀ i, 0 < i → ∃ b, ∀ m, P i m → m ≤ b) :
    ∃ b, ∀ i, 0 < i → i ≤ k → ∀ m, P i m → m ≤ b := by
  induction k with
  | zero => exact ⟨0,fun i hi h' => by omega⟩
  | succ k ih =>
    obtain ⟨a,ha⟩ := ih
    obtain ⟨b,hb⟩ := h (k+1) (by omega)
    refine ⟨a+b,fun i hi le m H => ?_⟩
    by_cases e : i=k+1
    · subst i
      exact (hb m H).trans (by omega)
    exact (ha i hi (by omega) m H).trans (by omega)

lemma dividesBound {u v g : ℕ} (hu : g ∣ u) (hv : g ∣ v) (e : u ≠ v) :
    g ≤ u+v := by
  rcases lt_or_gt_of_ne e with h|h
  · have d := Nat.le_of_dvd (show 0 < v-u by omega) (Nat.dvd_sub hv hu)
    omega
  · have d := Nat.le_of_dvd (show 0 < u-v by omega) (Nat.dvd_sub hu hv)
    omega

lemma smallG {x y Q a b u v m : ℕ} (hx : Q*x=a*m+u) (hy : Q*y=b*m+v)
    (ne : a*v ≠ b*u) : Nat.gcd x y ≤ a*v+b*u := by
  have d1 : Nat.gcd x y ∣ a*(Q*y) :=
    dvd_mul_of_dvd_right (dvd_mul_of_dvd_right (Nat.gcd_dvd_right x y) Q) a
  have d2 : Nat.gcd x y ∣ b*(Q*x) :=
    dvd_mul_of_dvd_right (dvd_mul_of_dvd_right (Nat.gcd_dvd_left x y) Q) b
  have e1 : a*(Q*y)=a*b*m+a*v := by rw [hy];ring
  have e2 : b*(Q*x)=a*b*m+b*u := by rw [hx];ring
  rw [e1] at d1
  rw [e2] at d2
  rcases lt_or_gt_of_ne ne with h|h
  · have d := Nat.dvd_sub d2 d1
    rw [Nat.add_sub_add_left] at d
    have := Nat.le_of_dvd (by omega : 0 < b*u-a*v) d
    omega
  · have d := Nat.dvd_sub d1 d2
    rw [Nat.add_sub_add_left] at d
    have := Nat.le_of_dvd (by omega : 0 < a*v-b*u) d
    omega

lemma proportional {x y a b : ℕ} (xx : 0 < x) (_aa : 0 < a)
    (eq : a*y=b*x) :
    a * Nat.gcd x y = x * Nat.gcd a b ∧
    Nat.gcd a b * ((x+y)/Nat.gcd x y) = a+b := by
  have e : a * Nat.gcd x y = x * Nat.gcd a b := by
    rw [← Nat.gcd_mul_left, ← Nat.gcd_mul_left, eq, Nat.mul_comm a x, Nat.mul_comm b x]
  refine ⟨e, Nat.eq_of_mul_eq_mul_left xx ?_⟩
  rw [← Nat.mul_assoc, ← e, Nat.mul_assoc,
    Nat.mul_div_cancel' (dvd_add (Nat.gcd_dvd_left x y) (Nat.gcd_dvd_right x y))]
  rw [Nat.mul_add, eq]
  ring


def Sat (p Q a b u v Y m : ℕ) : Prop :=
  ∃ x y : ℕ, 0 < x ∧ 0 < y ∧ Q*x=a*m+u ∧ Q*y=b*m+v ∧ iter x y p = Y*m

set_option maxHeartbeats 3000000 in
lemma affine (p : ℕ) :
    ∀ Q a b u v Y : ℕ, 0 < Q → 0 < a → 0 < b → (p=0 → 0 < v) →
    ∃ K, ∀ m, Sat p Q a b u v Y m → m ≤ K := by
  induction p with
  | zero =>
    intro Q a b u v Y _ _ _ pos
    refine ⟨v, ?_⟩
    rintro m ⟨x,y,_,_,_,hy,ret⟩
    change y = Y*m at ret
    rw [ret, ← Nat.mul_assoc] at hy
    have h := pos rfl
    have lt : b < Q*Y := by
      by_contra! le
      have := Nat.mul_le_mul_right m le
      omega
    have z := Nat.mul_le_mul_right m lt
    rw [Nat.succ_mul] at z
    omega
  | succ p ih =>
    intro Q a b u v Y hQ ha hb _
    by_cases eq : a*v=b*u
    · let d := Nat.gcd a b
      have hd : 0 < d := Nat.gcd_pos_of_pos_left b ha
      obtain ⟨K,hK⟩ := ih (d*a*Q) (d*a*b) (d*d*a) (d*a*v)
        (d*d*u+a*Q*(a+b)) Y (by positivity) (by positivity) (by positivity)
        (fun _ => by positivity)
      refine ⟨K, ?_⟩
      rintro m ⟨x,y,hx,hy,ex,ey,ret⟩
      have xy : a*y=b*x := by
        apply Nat.eq_of_mul_eq_mul_left hQ
        calc
          Q*(a*y) = a*(Q*y) := by ring
          _ = a*b*m+a*v := by rw [ey];ring
          _ = b*(Q*x) := by rw [ex,eq];ring
          _ = Q*(b*x) := by ring
      obtain ⟨g1,g2⟩ := proportional hx ha xy
      change a*Nat.gcd x y=x*d at g1
      change d*((x+y)/Nat.gcd x y)=a+b at g2
      have hg := Nat.gcd_pos_of_pos_left y hx
      refine hK m ⟨y,F x y,hy,lt_of_lt_of_le hg (Nat.le_add_right _ _),?_,?_,ret⟩
      · rw [Nat.mul_assoc (d*a) Q, ey]; ring
      · unfold F
        calc
          _ = d*Q*(a*Nat.gcd x y) + a*Q*(d*((x+y)/Nat.gcd x y)) := by ring
          _ = d*d*(Q*x)+a*Q*(a+b) := by rw [g1,g2];ring
          _ = _ := by rw [ex];ring
    · obtain ⟨K,hK⟩ := common (k:=a*v+b*u)
        (P:= fun i => Sat p (i*Q) (i*b) (a+b) (i*v) (u+v+Q*i^2) Y)
        (fun i hi => ih _ _ _ _ _ _ (by positivity) (by positivity) (by positivity)
          (fun _ => by positivity))
      refine ⟨K, ?_⟩
      rintro m ⟨x,y,hx,hy,ex,ey,ret⟩
      have hg := Nat.gcd_pos_of_pos_left y hx
      refine hK _ hg (smallG ex ey eq) m ⟨y,F x y,hy,lt_of_lt_of_le hg (Nat.le_add_right _ _),?_,?_,ret⟩
      · rw [Nat.mul_assoc,ey];ring
      · calc
          _ = Q*(Nat.gcd x y*F x y) := by ring
          _ = Q*x+Q*y+Q*Nat.gcd x y^2 := by rw [Orbit.eqn hx rfl];ring
          _ = _ := by rw [ex,ey];ring

structure Cyc (p : ℕ) (a : ℕ → ℕ) : Prop where
  len : 0 < p
  pos : ∀ i, 0 < a i
  per : Function.Periodic a p
  recF : ∀ i, F (a i) (a (i+1)) = a (i+2)

def G (a : ℕ → ℕ) (i : ℕ) := Nat.gcd (a i) (a (i+1))

variable {p : ℕ} {a b : ℕ → ℕ}

lemma gper (h : Cyc p a) : Function.Periodic (G a) p := by
  intro i
  unfold G
  rw [show i+p+1=i+1+p by omega,h.per i,h.per (i+1)]

lemma maxPos (f : ℕ → ℕ) (hp : 0 < p) (per : Function.Periodic f p) :
    ∃ k, ∀ i, f i ≤ f k := by
  obtain ⟨k,_,hk⟩ := Finset.exists_max_image (Finset.range p) f (Finset.nonempty_range_iff.mpr hp.ne')
  refine ⟨k,fun i => ?_⟩
  rw [← per.map_mod_nat i]
  exact hk _ (Finset.mem_range.mpr (Nat.mod_lt i hp))

lemma ratio (ha : Cyc p a) (hb : Cyc p b) :
    ∃ k, ∀ i, a i * b (k+2) ≤ a (k+2) * b i := by
  let R := fun j : ℕ => (a j : ℚ)/(b j : ℚ)
  have per : Function.Periodic R p := by
    intro i
    unfold R
    rw [ha.per i,hb.per i]
  obtain ⟨j,_,hj⟩ := Finset.exists_max_image (Finset.range p) R
    (Finset.nonempty_range_iff.mpr ha.len.ne')
  have hp := ha.len
  let k := j+p+p-2
  refine ⟨k, fun i => ?_⟩
  have rr : R i ≤ R (k+2) := by
    rw [show k+2=j+p+p by unfold k;omega,per (j+p),per j,← per.map_mod_nat i]
    exact hj _ (Finset.mem_range.mpr (Nat.mod_lt i hp))
  have t := (div_le_div_iff₀ (show (0:ℚ) < (b i:ℚ) by exact_mod_cast hb.pos i)
    (show (0:ℚ) < (b (k+2):ℚ) by exact_mod_cast hb.pos (k+2))).mp rr
  exact_mod_cast t


lemma compare (ha : Cyc p a) (hb : Cyc p b)
    (larger : ∀ j, G b j ≤ G a j)
    (maximal : ∀ j, G a j ≤ G a 0) (i : ℕ) :
    a i ≤ G a 0 * b i := by
  obtain ⟨k,ht⟩ := ratio ha hb
  let g := G a k
  let h := G b k
  let D := b (k+2)
  let N := a (k+2)
  have gh : h ≤ g := larger k
  have hp : 0 < h := Nat.gcd_pos_of_pos_left _ (hb.pos k)
  have gp : 0 < g := hp.trans_le gh
  have dp : 0 < D := hb.pos _
  have ee : g*N=g^2+a k+a (k+1) := eqn (ha.pos k) (ha.recF k)
  have ff : h*D=h^2+b k+b (k+1) := eqn (hb.pos k) (hb.recF k)
  have aux : g+b k+b (k+1) ≤ g*D := by
    have u : h ≤ h^2 := by simpa [pow_two] using (Nat.le_mul_of_pos_right h hp)
    have v := Nat.mul_le_mul_right (D-1) gh
    rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_one, Nat.mul_one] at v
    have gg := Nat.le_mul_of_pos_right g dp
    omega
  have sum : g*N*D + N*g ≤ g^2*D + N*(g*D) := by
    calc
      _ = g^2*D+(a k*D + a (k+1)*D)+N*g := by rw [ee];ring
      _ ≤ g^2*D+(N*b k + N*b (k+1))+N*g := by
        exact Nat.add_le_add (Nat.add_le_add le_rfl (Nat.add_le_add (ht k) (ht (k+1)))) le_rfl
      _ = g^2*D+N*(g+b k+b (k+1)) := by ring
      _ ≤ _ := Nat.add_le_add le_rfl (Nat.mul_le_mul_left N aux)
  have sm : N ≤ g*D := by
    rw [show N*(g*D)=g*N*D by ring] at sum
    have t : N*g ≤ g^2*D := by omega
    rw [show g^2*D=g*D*g by ring] at t
    exact Nat.le_of_mul_le_mul_right t gp
  apply Nat.le_of_mul_le_mul_right _ dp
  calc
    a i*D ≤ N*b i := ht i
    _ ≤ (G a 0*D)*b i :=
      Nat.mul_le_mul_right _ (sm.trans (Nat.mul_le_mul_right _ (maximal k)))
    _ = _ := by ring


lemma iter_eq (h : Cyc p a) (n i : ℕ) :
    iter (a i) (a (i+1)) n = a (i+1+n) := by
  induction n generalizing i with
  | zero => rfl
  | succ n ih =>
    rw [iter,h.recF]
    rw [show i+1+n.succ=(i+1)+1+n by omega]
    exact ih (i+1)

lemma uniform (p K : ℕ) (hp : 0 < p) :
    ∃ B, ∀ x y m, 0 < x → 0 < y → x ≤ K → y ≤ K →
      iter (x*m) (y*m) p=y*m → m ≤ B := by
  let T := fun x y m => iter (x*m) (y*m) p=y*m
  have h : ∀ x, 0 < x → ∃ C, ∀ m, (∃ y, 0 < y ∧ y ≤ K ∧ T x y m ∧ 0 < m) → m ≤ C := by
    intro x hx
    have s : ∀ y, 0 < y → ∃ b, ∀ m, (T x y m ∧ 0 < m) → m ≤ b := by
      intro y hy
      obtain ⟨b,hb⟩ := affine p 1 x y 0 0 y (by decide) hx hy (by omega)
      refine ⟨b, ?_⟩
      rintro m ⟨e,hm⟩
      exact hb m ⟨x*m,y*m,by positivity,by positivity,by simp,by simp,e⟩
    obtain ⟨b,hb⟩ := common (k:=K) (P:=fun y m => T x y m ∧ 0 < m) s
    refine ⟨b, ?_⟩
    rintro m ⟨y,hy,yk,he,hm⟩
    exact hb y hy yk m ⟨he,hm⟩
  obtain ⟨B,hB⟩ := common (k:=K)
    (P:=fun x m => ∃ y, 0 < y ∧ y ≤ K ∧ T x y m ∧ 0 < m) h
  refine ⟨B,fun x y m hx hy xk yk e => ?_⟩
  by_cases hm : 0 < m
  · exact hB x hx xk m ⟨y,hy,yk,e,hm⟩
  omega


set_option maxHeartbeats 3000000 in
lemma oriented (p : ℕ) (hp : 0 < p) :
    ∃ C, ∀ a, Cyc p a → (∀ j, G a j ≤ G a 0) → ∀ i, a i ≤ C := by
  by_contra! nope
  choose f hf hm i hi using nope
  let w : ℕ → Fin p → ℕ := fun n j => G (f n) j.val
  obtain ⟨r,hr⟩ := wellQuasiOrdered_le.exists_monotone_subseq w
  let b := f (r 0)
  have hb : Cyc p b := hf _
  obtain ⟨j,hj⟩ := maxPos b hp hb.per
  let K := b j
  obtain ⟨B,hB⟩ := uniform p K hp
  let n := r (B*K)
  have large : B*K ≤ n := r.strictMono.id_le _
  let a := f n
  have ha : Cyc p a := hf _
  have dominates : ∀ l, G b l ≤ G a l := by
    intro l
    rw [← (gper hb).map_mod_nat l, ← (gper ha).map_mod_nat l]
    exact hr 0 (B*K) (Nat.zero_le _) ⟨l%p,Nat.mod_lt l hp⟩
  let m := G a 0
  have mp : 0 < m := Nat.gcd_pos_of_pos_left _ (ha.pos 0)
  have bound : ∀ l, a l ≤ m*K :=
    fun l => (compare ha hb dominates (hm n) l).trans (Nat.mul_le_mul_left m (hj l))
  have d0 : m ∣ a 0 := Nat.gcd_dvd_left _ _
  have d1 : m ∣ a 1 := Nat.gcd_dvd_right _ _
  let x := a 0/m
  let y := a 1/m
  have xx : x*m=a 0 := Nat.div_mul_cancel d0
  have yy : y*m=a 1 := Nat.div_mul_cancel d1
  have hx : 0 < x := by
    by_contra! bad
    rw [show x=0 from Nat.eq_zero_of_le_zero bad,Nat.zero_mul] at xx
    exact (ha.pos 0).ne xx
  have hy : 0 < y := by
    by_contra! bad
    rw [show y=0 from Nat.eq_zero_of_le_zero bad,Nat.zero_mul] at yy
    exact (ha.pos 1).ne yy
  have xk : x ≤ K := Nat.le_of_mul_le_mul_right
    (show x*m ≤ K*m by rw [xx,Nat.mul_comm K]; exact bound 0) mp
  have yk : y ≤ K := Nat.le_of_mul_le_mul_right
    (show y*m ≤ K*m by rw [yy,Nat.mul_comm K]; exact bound 1) mp
  have ret : iter (x*m) (y*m) p = y*m := by
    rw [xx,yy]
    exact (iter_eq ha p 0).trans (ha.per 1)
  have mb := hB x y m hx hy xk yk ret
  exact (not_lt_of_ge ((bound (i n)).trans ((Nat.mul_le_mul_right _ mb).trans large))) (hi n)

theorem finiteHeight (p : ℕ) (hp : 0 < p) :
    ∃ C, ∀ a : ℕ → ℕ, (∀ i, 0 < a i) →
      (∀ i, F (a i) (a (i+1)) = a (i+2)) →
      (∀ i, a (i+p) = a i) → ∀ i, a i ≤ C := by
  obtain ⟨C,hC⟩ := oriented p hp
  refine ⟨C,fun a pos eq per i => ?_⟩
  have ha : Cyc p a := ⟨hp,pos,per,eq⟩
  obtain ⟨k,hk⟩ := maxPos _ hp (gper ha)
  let b := fun j => a (k+j)
  have hb : Cyc p b := by
    refine ⟨hp,fun j => pos _,?_,?_⟩
    · intro j
      simp only [b,← Nat.add_assoc]
      exact per _
    · intro j
      simp only [b,← Nat.add_assoc]
      exact eq _
  have maxb : ∀ j, G b j ≤ G b 0 := by
    intro j
    simpa only [G,b,Nat.add_zero,← Nat.add_assoc] using hk (k+j)
  have e := hC b hb maxb (i+k*p-k)
  have le : k ≤ k*p := Nat.le_mul_of_pos_right _ hp
  have cyc : a (i+k*p) = a i := (ha.per.nat_mul k) i
  unfold b at e
  rw [show k+(i+k*p-k)=i+k*p by omega,cyc] at e
  exact e

#print axioms finiteHeight

end PeriodBound

namespace Drift

open PeriodBound
variable {v : ℕ → ℤ} {g : ℕ → ℕ} {p : ℕ}

def Eqn (g : ℕ → ℕ) (v : ℕ → ℤ) : Prop :=
  ∀ i, (g i : ℤ) * v (i+2) = v i + v (i+1)

def det (v : ℕ → ℤ) (p i : ℕ) : ℤ :=
  v i * v (i+1+p) - v (i+1) * v (i+p)

lemma shifted (e : Eqn g v) (per : Function.Periodic g p) (i : ℕ) :
    (g i : ℤ) * v (i+2+p) = v (i+p) + v (i+1+p) := by
  rw [show i+2+p=i+p+2 by omega, show i+1+p=i+p+1 by omega]
  simpa only [per i] using e (i+p)

lemma zeroDet (hp : 0<p) (pos : ∀ i, 0<g i) (per : Function.Periodic g p)
    (big : ∃ i, 1 < g i) (e : Eqn g v) (i : ℕ) : det v p i = 0 := by
  classical
  have eq : ∀ n, (g n : ℤ) * det v p (n+1) = -det v p n := by
    intro n
    unfold det
    linear_combination v (n+1) * shifted e per n - v (n+1+p) * e n
  have ab : ∀ n, g n * (det v p (n+1)).natAbs = (det v p n).natAbs := by
    intro n
    simpa [Int.natAbs_mul] using congrArg Int.natAbs (eq n)
  by_contra ne
  let P (t : ℕ) := ∃ n, (det v p n).natAbs = t ∧ 0<t
  have ex : ∃ t, P t := ⟨_,i,rfl,Int.natAbs_pos.mpr ne⟩
  let m := Nat.find ex
  obtain ⟨j,hj,hm⟩ := (show P m from Nat.find_spec ex)
  have step (n : ℕ) (hn : (det v p n).natAbs = m) :
      (det v p (n+1)).natAbs = m ∧ g n = 1 := by
    have h := (ab n).trans hn
    have ht : 0 < (det v p (n+1)).natAbs := by
      by_contra! hz
      rw [Nat.eq_zero_of_le_zero hz, mul_zero] at h
      omega
    have lo : m ≤ (det v p (n+1)).natAbs := Nat.find_min' ex ⟨n+1,rfl,ht⟩
    have up := Nat.le_mul_of_pos_left (det v p (n+1)).natAbs (pos n)
    have he : (det v p (n+1)).natAbs = m := by omega
    rw [he] at h
    exact ⟨he, Nat.eq_of_mul_eq_mul_right hm (h.trans (one_mul m).symm)⟩
  have allj : ∀ n, j ≤ n → (det v p n).natAbs = m := by
    intro n hn
    induction n, hn using Nat.le_induction with
    | base => exact hj
    | succ n _ ih => exact (step n ih).1
  obtain ⟨w,hw⟩ := big
  have le : j ≤ w+j*p := by have := Nat.le_mul_of_pos_right j hp; omega
  have H := (step _ (allj _ le)).2
  have eqw : g (w+j*p) = g w := (per.nat_mul j) w
  rw [eqw] at H
  omega

lemma transfer (e : Eqn g v) (i k : ℕ) (a b : ℤ) :
    ∃ c d : ℤ, a*v i+b*v (i+1) = c*v (i+k)+d*v (i+k+1) := by
  induction k with
  | zero => exact ⟨a,b,rfl⟩
  | succ k ih =>
    obtain ⟨c,d,h⟩ := ih
    refine ⟨d-c,c*g (i+k),?_⟩
    rw [h]
    linear_combination -c * e (i+k)

lemma signAt (e : Eqn g v) (p : ℕ) (zero : ∀ i, det v p i = 0)
    (nz : ∃ i, v i ≠ 0) :
    ∃ i : ℕ, ∃ s : ℤ, (s=1 ∨ s= -1) ∧ v (i+p)=s*v i ∧ v (i+1+p)=s*v (i+1) := by
  classical
  let P (t : ℕ) := ∃ (i : ℕ) (a b : ℤ), (a*v i+b*v (i+1)).natAbs = t ∧ 0<t
  obtain ⟨j,hj⟩ := nz
  have ex : ∃ t, P t := ⟨(v j).natAbs,j,1,0,by simp,Int.natAbs_pos.mpr hj⟩
  let m := Nat.find ex
  obtain ⟨i,a,b,ha,hm⟩ := (show P m from Nat.find_spec ex)
  obtain ⟨c,d,h⟩ := transfer e i p a b
  rw [show i+p+1=i+1+p by omega] at h
  let z := a*v i+b*v (i+1)
  let u := a*v (i+p)+b*v (i+1+p)
  let w := c*v i+d*v (i+1)
  have dz := zero i
  unfold det at dz
  have prod : u*w=z*z := by
    change u*w=(a*v i+b*v (i+1))*z
    rw [h]
    unfold u w z
    linear_combination (b*c-a*d) * dz
  have hprod : u.natAbs*w.natAbs=m*m := by
    have t := congrArg Int.natAbs prod
    change z.natAbs = m at ha
    simpa only [Int.natAbs_mul,ha] using t
  have pp : 0 < u.natAbs * w.natAbs := hprod.symm ▸ Nat.mul_pos hm hm
  have pu := Nat.pos_of_mul_pos_right pp
  have pw := Nat.pos_of_mul_pos_left pp
  have lu : m ≤ u.natAbs := Nat.find_min' ex ⟨i+p,a,b,by
    change _ = (a*v (i+p)+b*v (i+1+p)).natAbs
    rw [show i+p+1=i+1+p by omega],by omega⟩
  have lw : m ≤ w.natAbs := Nat.find_min' ex ⟨i,c,d,rfl,by omega⟩
  have eu : u.natAbs = m := by
    by_contra bad
    have t := Nat.mul_lt_mul_of_pos_right (show m < u.natAbs by omega) hm
    have t' := Nat.mul_le_mul_left u.natAbs lw
    omega
  change z.natAbs = m at ha
  have zn : z ≠ 0 := by omega
  have sg : ∃ s : ℤ, (s=1 ∨ s= -1) ∧ u=s*z := by
    have or : u=z ∨ u= -z := by omega
    rcases or with h1|h1
    · exact ⟨1,Or.inl rfl,by simpa using h1⟩
    · exact ⟨-1,Or.inr rfl,by simpa using h1⟩
  obtain ⟨s,hs,hsu⟩ := sg
  refine ⟨i,s,hs,?_,?_⟩
  · apply mul_left_cancel₀ zn
    unfold u z at *
    linear_combination v i * hsu - b * dz
  · apply mul_left_cancel₀ zn
    unfold u z at *
    linear_combination v (i+1) * hsu + a * dz


lemma propagate (e : Eqn g v) (pos : ∀ i, 0<g i) (per : Function.Periodic g p)
    {s : ℤ} (i : ℕ) (h : v (i+p)=s*v i) (k : v (i+1+p)=s*v (i+1)) :
    ∀ n, v (n+p)=s*v n := by
  let P (n : ℕ) := v (n+p)=s*v n ∧ v (n+1+p)=s*v (n+1)
  have back : ∀ n, P (n+1) → P n := by
    intro n pair
    obtain ⟨a,b⟩ := pair
    refine ⟨?_,a⟩
    have t := shifted e per n
    rw [b,a] at t
    linear_combination s * e n - t
  have base : P 0 := by
    have down : ∀ j, P j → P 0 := by
      intro j
      induction j with
      | zero => exact id
      | succ j ih => exact fun z => ih (back j z)
    exact down i ⟨h,k⟩
  have up : ∀ n, P n := by
    intro n
    induction n with
    | zero => exact base
    | succ n ih =>
      obtain ⟨a,b⟩ := ih
      refine ⟨b,?_⟩
      apply mul_left_cancel₀ (show (g n : ℤ) ≠ 0 by have := pos n; omega)
      have t := shifted e per n
      rw [a,b] at t
      linear_combination t - s * e n
  exact fun n => (up n).1

theorem alternative (a : ℕ → ℕ) (pos : ∀ i, 0<a i)
    (step : ∀ i, Orbit.F (a i) (a (i+1)) = a (i+2))
    (hp : 0<p) (per : Function.Periodic (G a) p) (big : ∃ i, 1 < G a i) :
    Function.Periodic a (2*p) ∨
    Function.Periodic (fun i => (a (i+p) : ℤ) - a i) p := by
  let v (i : ℕ) : ℤ := (a (i+p) : ℤ) - a i
  have gp : ∀ i, 0<G a i := fun i => Nat.gcd_pos_of_pos_left _ (pos i)
  have E (i : ℕ) : (G a i : ℤ)*a (i+2) = (G a i : ℤ)^2+a i+a (i+1) := by
    unfold G
    exact_mod_cast Orbit.eqn (pos i) (step i)
  have e : Eqn (G a) v := by
    intro i
    have t := E (i+p)
    rw [per i,show i+p+2=i+2+p by omega,show i+p+1=i+1+p by omega] at t
    unfold v
    linear_combination t - E i
  by_cases nz : ∃ i, v i ≠ 0
  · obtain ⟨i,s,sg,h,k⟩ := signAt e p (zeroDet hp gp per big e) nz
    have allv := propagate e gp per i h k
    rcases sg with rfl|rfl
    · right
      intro n
      simpa only [one_mul] using allv n
    · left
      intro n
      have t := allv n
      unfold v at t
      rw [show n+2*p=n+p+p by omega]
      omega
  · push Not at nz
    right
    change Function.Periodic v p
    intro n
    rw [nz,nz]

#print axioms alternative

end Drift


namespace Mixed
open PeriodBound

def q (x y : ℤ) := 2*x*x+3*x*y-3*y*y

lemma square (x : ℤ) (h : 3 ∣ x*x) : 3 ∣ x := by
  rcases (show Prime (3 : ℤ) by norm_num).dvd_or_dvd h with d|d <;> exact d

lemma nz (x y : ℤ) (hx : 0<x) : q x y ≠ 0 := by
  classical
  let P (n : ℕ) := ∃ u v : ℤ, 0 < u ∧ q u v = 0 ∧ u.natAbs = n
  intro h
  have ex : ∃ n, P n := ⟨_,x,y,hx,h,rfl⟩
  let n := Nat.find ex
  obtain ⟨u,v,hu,he,ha⟩ := (show P n from Nat.find_spec ex)
  unfold q at he
  have u3 : 3 ∣ u*u := by
    refine ⟨u*u+u*v-v*v,?_⟩
    linear_combination -he
  obtain ⟨s,hs⟩ := square u u3
  subst u
  have v3 : 3 ∣ v*v := by
    refine ⟨2*s*s+s*v,?_⟩
    apply mul_left_cancel₀ (show (3:ℤ) ≠ 0 by decide)
    linear_combination -he
  obtain ⟨t,ht⟩ := square v v3
  subst v
  have st : q s t = 0 := by
    unfold q
    apply mul_left_cancel₀ (show (9:ℤ) ≠ 0 by decide)
    linear_combination he
  have le : n ≤ s.natAbs := Nat.find_min' ex ⟨s,t,by omega,st,rfl⟩
  omega

def rank (x y : ℕ) : ℕ := if y%4=0 then 0 else if x%4=0 then 2 else 1

def weight (x y : ℕ) : ℕ :=
  if rank x y = 1 then (3*((y:ℤ)-x)-4).natAbs else (q ((x:ℤ)+3) ((y:ℤ)+3)).natAbs

lemma downOne (x y z : ℕ) (h : 2*z=4+x+y) (r : rank x y = 1)
    (t : rank y z = 1) : weight y z < weight x y := by
  simp only [weight, r, t, ite_true]
  omega

lemma downThree (x y z w u : ℕ) (h : 2*z=4+x+y)
    (h1 : w=1+y+z) (h2 : u=1+z+w) (r : rank x y ≠ 1) (t : rank w u ≠ 1) :
    weight w u < weight x y := by
  simp only [weight, ite_eq_right r, ite_eq_right t]
  have eq : 2*q ((w:ℤ)+3) ((u:ℤ)+3) = -q ((x:ℤ)+3) ((y:ℤ)+3) := by
    have hz : (x:ℤ) = 2*z-4-y := by omega
    rw [h2,h1]
    push_cast
    rw [hz]
    unfold q
    ring
  have ne := nz ((x:ℤ)+3) ((y:ℤ)+3) (by omega)
  omega

variable {a : ℕ → ℕ}

lemma preserve (x y z : ℕ) (pos : 0<x) (step : Orbit.F x y=z)
    (h : x%2=0 ∨ y%2=0) : y%2=0 ∨ z%2=0 := by
  by_cases ye : y%2=0
  · exact Or.inl ye
  right
  have e := Orbit.eqn pos step
  have dv := Nat.gcd_dvd_right x y
  obtain ⟨m,hm⟩ := dv
  have go : Nat.gcd x y % 2 = 1 := by
    by_contra bad
    have he : 2 ∣ Nat.gcd x y := by omega
    have : 2 ∣ y := dvd_trans he (Nat.gcd_dvd_right x y)
    omega
  by_contra nz
  obtain ⟨i,hi⟩ : ∃ i, Nat.gcd x y = 2*i+1 := ⟨Nat.gcd x y / 2,by omega⟩
  obtain ⟨j,hj⟩ : ∃ j, y = 2*j+1 := ⟨y/2,by omega⟩
  obtain ⟨k,hk⟩ : ∃ k, z = 2*k+1 := ⟨z/2,by omega⟩
  rw [hi,hj,hk] at e
  ring_nf at e
  omega

def Mark (a : ℕ → ℕ) (n : ℕ) := a n % 2=0 ∧ a (n+1) % 2=0

lemma markG (x y : ℕ) (h : x%2=0 ∧ y%2=0) : 2 ∣ Nat.gcd x y :=
  Nat.dvd_gcd (by omega) (by omega)

lemma cap (a : ℕ → ℕ) (pos : ∀ n, 0<a n)
    (step : ∀ n, Orbit.F (a n) (a (n+1)) = a (n+2))
    (N : ℕ) (bd : ∀ n ≥ N, G a n ≤ 2) (n : ℕ) (hn : N ≤ n) :
    (Mark a n → 2*a (n+2)=4+a n+a (n+1)) ∧
    (¬Mark a n → a (n+2)=1+a n+a (n+1)) ∧
    ¬(a n %4=0 ∧ a (n+1)%4=0) := by
  have base := Orbit.eqn (pos n) (step n)
  have lo := Nat.gcd_pos_of_pos_left (a (n+1)) (pos n)
  have hi := bd n hn
  unfold G at hi
  refine ⟨fun h => ?_, fun h => ?_,fun h => ?_⟩
  · have d := markG _ _ h
    rw [show Nat.gcd (a n) (a (n+1))=2 by omega] at base
    omega
  · have ne : Nat.gcd (a n) (a (n+1)) ≠ 2 := by
      intro e
      have x := Nat.gcd_dvd_left (a n) (a (n+1))
      have y := Nat.gcd_dvd_right (a n) (a (n+1))
      rw [e] at x y
      apply h
      unfold Mark
      omega
    rw [show Nat.gcd (a n) (a (n+1))=1 by omega] at base
    omega
  · have d : 4 ∣ Nat.gcd (a n) (a (n+1)) := Nat.dvd_gcd (by omega) (by omega)
    omega

theorem frequent (a : ℕ → ℕ) (pos : ∀ n, 0<a n)
    (step : ∀ n, Orbit.F (a n) (a (n+1)) = a (n+2))
    (seed : a 0%2=0 ∨ a 1%2=0) (N : ℕ) :
    ∃ i ≥ N, 3 ≤ Nat.gcd (a i) (a (i+1)) := by
  classical
  by_contra! bad
  have bd : ∀ n ≥ N, G a n ≤ 2 := by
    intro n hn
    have := bad n hn
    unfold G
    omega
  have ca := cap a pos step N bd
  have mixed : ∀ n, a n%2=0 ∨ a (n+1)%2=0 := by
    intro n
    induction n with
    | zero => exact seed
    | succ n ih => exact preserve _ _ _ (pos n) (step n) ih
  have visit : ∃ i ≥ N, Mark a i := by
    by_contra! no
    have u := (ca N le_rfl).2.1 (no N le_rfl)
    have v := (ca (N+1) (by omega)).2.1 (no (N+1) (by omega))
    have m := mixed N
    have f := no N le_rfl
    have g := no (N+1) (by omega)
    have h := no (N+2) (by omega)
    unfold Mark at f g h
    change a (N+2) = 1+a N+a (N+1) at u
    change a (N+3) = 1+a (N+1)+a (N+2) at v
    change ¬(a (N+1)%2=0 ∧ a (N+2)%2=0) at g
    change ¬(a (N+2)%2=0 ∧ a (N+3)%2=0) at h
    omega
  let R (n : ℕ) := rank (a n) (a (n+1))
  let W (n : ℕ) := weight (a n) (a (n+1))
  let P (r : ℕ) := ∃ i ≥ N, Mark a i ∧ R i = r
  obtain ⟨j,hj,mj⟩ := visit
  have rp : ∃ r, P r := ⟨_,j,hj,mj,rfl⟩
  let r := Nat.find rp
  let U (w : ℕ) := ∃ i ≥ N, Mark a i ∧ R i = r ∧ W i = w
  have wp : ∃ w, U w := by
    obtain ⟨i,hi,mi,ri⟩ := (show P r from Nat.find_spec rp)
    exact ⟨_,i,hi,mi,ri,rfl⟩
  obtain ⟨i,hi,mi,ri,wi⟩ := (show U (Nat.find wp) from Nat.find_spec wp)
  have minimal (k : ℕ) (hk : N ≤ k) (mk : Mark a k) (le : R k ≤ R i) :
      W i ≤ W k := by
    have low : r ≤ R k := Nat.find_min' rp ⟨k,hk,mk,rfl⟩
    rw [wi]
    exact Nat.find_min' wp ⟨k,hk,mk,by omega,rfl⟩
  have e := (ca i hi).1 mi
  have f := (ca i hi).2.2
  unfold Mark at mi
  by_cases even : a (i+2)%2=0
  · have mk : Mark a (i+1) := ⟨mi.2,even⟩
    have rr : R i = 1 := by unfold R rank; split_ifs <;> omega
    have le : R (i+1) ≤ R i := by rw [rr]; unfold R rank; split_ifs <;> omega
    have eq : R (i+1)=1 := by
      have : r ≤ R (i+1) := Nat.find_min' rp ⟨i+1,by omega,mk,rfl⟩
      omega
    exact (Nat.not_lt_of_le (minimal (i+1) (by omega) mk le)) (downOne _ _ _ e rr eq)
  · have e1 : a (i+3)=1+a (i+1)+a (i+2) := (ca (i+1) (by omega)).2.1 (fun z => even z.2)
    have e2 : a (i+3+1)=1+a (i+2)+a (i+3) := (ca (i+2) (by omega)).2.1 (fun z => even z.1)
    have mk : Mark a (i+3) := by unfold Mark; omega
    have t := (ca (i+3) (by omega)).2.2
    have le : R (i+3) ≤ R i := by unfold R rank; split_ifs <;> omega
    have rr : R i ≠ 1 := by unfold R rank; split_ifs <;> omega
    have ne : R (i+3) ≠ 1 := by
      have : r ≤ R (i+3) := Nat.find_min' rp ⟨i+3,by omega,mk,rfl⟩
      omega
    exact (Nat.not_lt_of_le (minimal (i+3) (by omega) mk le))
      (downThree _ _ _ _ _ e e1 e2 rr ne)

#print axioms frequent
end Mixed


namespace Mixed
open PeriodBound

def OddRule (x y z : ℕ) :=
  z=1+x+y ∨ (3 ∣ x ∧ 3 ∣ y ∧ 3*z=9+x+y)

lemma smallOdd (x y z : ℕ) (hx : 0<x) (h : Orbit.F x y=z)
    (hi : Nat.gcd x y ≤ 3) (mix : (x+y)%2=1) : OddRule x y z := by
  have E := Orbit.eqn hx h
  have lo := Nat.gcd_pos_of_pos_left y hx
  have ne : Nat.gcd x y ≠ 2 := by
    intro e
    have d := Nat.gcd_dvd_left x y
    have f := Nat.gcd_dvd_right x y
    rw [e] at d f
    omega
  rcases (show Nat.gcd x y=1 ∨ Nat.gcd x y=3 by omega) with e|e
  · rw [e] at E
    exact Or.inl (by omega)
  · have d := Nat.gcd_dvd_left x y
    have f := Nat.gcd_dvd_right x y
    rw [e] at d f E
    exact Or.inr ⟨d,f,by omega⟩

lemma smallMark (x y z : ℕ) (hx : 0<x) (h : Orbit.F x y=z)
    (hi : Nat.gcd x y ≤ 3) (even : x%2=0 ∧ y%2=0) :
    2*z=4+x+y ∧ ¬(x%4=0 ∧ y%4=0) ∧ ¬(3 ∣ x ∧ 3 ∣ y) := by
  have E := Orbit.eqn hx h
  have lo := Nat.gcd_pos_of_pos_left y hx
  have d := markG x y even
  rw [show Nat.gcd x y=2 by omega] at E
  refine ⟨by omega,fun a => ?_,fun a => ?_⟩
  · have : 4 ∣ Nat.gcd x y := Nat.dvd_gcd (by omega) (by omega)
    omega
  · have : 3 ∣ Nat.gcd x y := Nat.dvd_gcd a.1 a.2
    omega

lemma control (x y z w u : ℕ) (even : x%2=0 ∧ y%2=0) (oz : z%2≠0)
    (h : 2*z=4+x+y) (h₁ : OddRule y z w) (h₂ : OddRule z w u)
    (no : ¬(w%4=0 ∧ u%4=0)) :
    rank w u ≤ rank x y := by
  have eq : u%4=y%4 := by
    unfold OddRule at h₁ h₂
    rcases h₁ with e|e <;> rcases h₂ with f|f <;> omega
  unfold rank
  split_ifs <;> omega

lemma keep (x y z w : ℕ) (h : 2*z=4+x+y) (h₁ : OddRule y z w)
    (_no : ¬(3 ∣ x ∧ 3 ∣ y)) (d : 3 ∣ x) : 3 ∣ w := by
  rcases h₁ with e|e <;> omega

lemma gain (x y z w u : ℕ) (h : 2*z=4+x+y)
    (h₁ : OddRule y z w) (h₂ : OddRule z w u)
    (_no : ¬(3 ∣ x ∧ 3 ∣ y)) (lock : 3 ∣ w → 3 ∣ x) :
    7*(x+2*y) < 6*(w+2*u) := by
  rcases h₁ with e|e <;> rcases h₂ with f|f <;> omega

theorem geometric (a : ℕ → ℕ) (pos : ∀ n, 0<a n)
    (step : ∀ n, Orbit.F (a n) (a (n+1)) = a (n+2))
    (seed : a 0%2=0 ∨ a 1%2=0) (N : ℕ)
    (bd : ∀ i ≥ N, Nat.gcd (a i) (a (i+1)) ≤ 3) :
    ∃ i ≥ N, ∀ j : ℕ, 7*(a (i+3*j)+2*a (i+3*j+1)) <
      6*(a (i+3*j+3)+2*a (i+3*j+4)) := by
  classical
  have mixed : ∀ n, a n%2=0 ∨ a (n+1)%2=0 := by
    intro n
    induction n with
    | zero => exact seed
    | succ n ih => exact preserve _ _ _ (pos n) (step n) ih
  have visit : ∃ i ≥ N, Mark a i := by
    by_contra! no
    have f := no N le_rfl
    have g := no (N+1) (by omega)
    have h := no (N+2) (by omega)
    unfold Mark at f g h
    change ¬(a (N+1)%2=0 ∧ a (N+2)%2=0) at g
    change ¬(a (N+2)%2=0 ∧ a (N+3)%2=0) at h
    have t := mixed N
    have e := smallOdd _ _ _ (pos N) (step N) (bd N le_rfl) (by omega)
    have u : a (N+2)%2=0 := by rcases e with e|e <;> omega
    have e' : OddRule (a (N+1)) (a (N+2)) (a (N+3)) :=
      smallOdd _ _ _ (pos (N+1)) (step (N+1)) (bd (N+1) (by omega))
        (show (a (N+1)+a (N+2))%2=1 by omega)
    rcases e' with e'|e' <;> omega
  let R (n : ℕ) := rank (a n) (a (n+1))
  let W (n : ℕ) := weight (a n) (a (n+1))
  let P (r : ℕ) := ∃ i ≥ N, Mark a i ∧ R i = r
  obtain ⟨j,hj,mj⟩ := visit
  have rp : ∃ r, P r := ⟨_,j,hj,mj,rfl⟩
  let r := Nat.find rp
  have low (k : ℕ) (hk : N ≤ k) (mk : Mark a k) : r ≤ R k :=
    Nat.find_min' rp ⟨k,hk,mk,rfl⟩
  let Good (i : ℕ) := N ≤ i ∧ Mark a i ∧ R i = r
  have ex : ∃ i, Good i := (show P r from Nat.find_spec rp)
  have nr : r ≠ 1 := by
    intro rr
    let U (w : ℕ) := ∃ i, Good i ∧ W i=w
    have wp : ∃ w, U w := by
      obtain ⟨i,hi⟩ := ex
      exact ⟨_,i,hi,rfl⟩
    obtain ⟨i,⟨hi,mi,ri⟩,wi⟩ := (show U (Nat.find wp) from Nat.find_spec wp)
    have m := smallMark _ _ _ (pos i) (step i) (bd i hi) mi
    have e := m.1
    have f := m.2.1
    have t : R i = 1 := ri.trans rr
    unfold R rank at t
    unfold Mark at mi
    have even : a (i+2)%2=0 := by split_ifs at t <;> omega
    have mk : Mark a (i+1) := ⟨mi.2,even⟩
    have le := low (i+1) (by omega) mk
    have b : R (i+1) ≤ 1 := by
      change rank (a (i+1)) (a (i+2)) ≤ 1
      unfold rank
      split_ifs at * <;> omega
    have l : Nat.find wp ≤ W (i+1) :=
      Nat.find_min' wp ⟨i+1,⟨by omega,mk,by omega⟩,rfl⟩
    rw [← wi] at l
    exact (Nat.not_lt_of_le l) (downOne _ _ _ e (ri.trans rr) (show R (i+1)=1 by omega))

  let Best (i : ℕ) := Good i ∧ (∀ k, Good k → 3 ∣ a k → 3 ∣ a i)
  have be : ∃ i, Best i := by
    by_cases b : ∃ i, Good i ∧ 3 ∣ a i
    · obtain ⟨i,h,d⟩ := b
      exact ⟨i,h,fun _ _ _ => d⟩
    · obtain ⟨i,h⟩ := ex
      exact ⟨i,h,fun k hk d => False.elim (b ⟨k,hk,d⟩)⟩
  have advance (i : ℕ) (h : Best i) :
      Best (i+3) ∧ 7*(a i+2*a (i+1)) < 6*(a (i+3)+2*a (i+4)) := by
    obtain ⟨⟨hi,mi,ri⟩,b⟩ := h
    obtain ⟨e,f,th⟩ := smallMark _ _ _ (pos i) (step i) (bd i hi) mi
    unfold Mark at mi
    have ne : a (i+2)%2 ≠ 0 := by
      intro ev
      have t : R i = 1 := by unfold R rank; split_ifs <;> omega
      omega
    have h1 : OddRule (a (i+1)) (a (i+2)) (a (i+3)) :=
      smallOdd _ _ _ (pos (i+1)) (step (i+1)) (bd (i+1) (by omega))
        (show (a (i+1)+a (i+2))%2=1 by omega)
    have ew : a (i+3)%2=0 := by rcases h1 with h1|h1 <;> omega
    have h2 : OddRule (a (i+2)) (a (i+3)) (a (i+4)) :=
      smallOdd _ _ _ (pos (i+2)) (step (i+2)) (bd (i+2) (by omega))
        (show (a (i+2)+a (i+3))%2=1 by omega)
    have eu : a (i+4)%2=0 := by rcases h2 with h2|h2 <;> omega
    have mk : Mark a (i+3) := ⟨ew,eu⟩
    have no := (smallMark _ _ _ (pos (i+3)) (step (i+3)) (bd (i+3) (by omega)) mk).2.1
    have le : R (i+3) ≤ R i := control _ _ _ _ _ mi ne e h1 h2 no
    have lo := low (i+3) (by omega) mk
    have good : Good (i+3) := ⟨by omega,mk,by omega⟩
    exact ⟨⟨good,fun k hk d => keep _ _ _ _ e h1 th (b k hk d)⟩,
      gain _ _ _ _ _ e h1 h2 th (b _ good)⟩
  obtain ⟨i,h⟩ := be
  refine ⟨i,h.1.1,?_⟩
  have all : ∀ j : ℕ, Best (i+3*j) := by
    intro j
    induction j with
    | zero => simpa using h
    | succ j ih =>
      rw [show i+3*(j+1)=i+3*j+3 by omega]
      exact (advance _ ih).1
  intro k
  exact (advance _ (all k)).2

#print axioms geometric

theorem periodic_large (a : ℕ → ℕ) (pos : ∀ n, 0<a n)
    (step : ∀ n, Orbit.F (a n) (a (n+1)) = a (n+2))
    (seed : a 0%2=0 ∨ a 1%2=0) (p : ℕ) (hp : 0<p)
    (per : Function.Periodic a p) (N : ℕ) :
    ∃ i ≥ N, 4 ≤ Nat.gcd (a i) (a (i+1)) := by
  by_contra! bad
  obtain ⟨i,_,h⟩ := geometric a pos step seed N (fun n hn => by have := bad n hn; omega)
  let w (j : ℕ) := a (i+3*j)+2*a (i+3*j+1)
  have up (j : ℕ) : w j < w (j+1) := by
    have t := h j
    unfold w
    rw [show i+3*(j+1)=i+3*j+3 by omega,show i+3*j+3+1=i+3*j+4 by omega]
    omega
  have strict : StrictMono w := strictMono_nat_of_lt_succ up
  have big := strict hp
  have t1 : a (i+3*p)=a i := (per.nat_mul 3) i
  have t2 : a (i+1+3*p)=a (i+1) := (per.nat_mul 3) (i+1)
  unfold w at big
  rw [show i+3*p+1=i+1+3*p by omega,t1,t2] at big
  simp at big

#print axioms periodic_large
end Mixed


namespace Peak

open Orbit

theorem twoPrimes (y M z w : ℕ) (hy : 0<y) (hm : y<M)
    (step : F y M = z) (next : F M z = w) (hz : z ≤ M) (hw : w ≤ M) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p ≠ q ∧ p ∣ M ∧ q ∣ M := by
  let g := Nat.gcd y M
  have e : g*z = g*g+y+M := by simpa only [pow_two] using eqn hy step
  have pg : 0 < g := Nat.gcd_pos_of_pos_left _ hy
  have gy : g ∣ y := Nat.gcd_dvd_left _ _
  have gm : g ∣ M := Nat.gcd_dvd_right _ _
  have ne : g ≠ 1 := by
    intro t
    rw [t] at e
    omega
  have ng : Nat.gcd M z ≠ 1 := by
    intro h
    have t := eqn (show 0<M by omega) next
    rw [h] at t
    omega
  obtain ⟨p,hp,ph⟩ := Nat.exists_prime_and_dvd ng
  have pm := dvd_trans ph (Nat.gcd_dvd_left M z)
  have pz := dvd_trans ph (Nat.gcd_dvd_right M z)
  obtain ⟨m,em⟩ := gm
  have nm : m ≠ 1 := by
    intro h
    have := Nat.le_of_dvd hy gy
    rw [h,mul_one] at em
    omega
  by_cases pd : p ∣ g
  · obtain ⟨q,hq,qd⟩ := Nat.exists_prime_and_dvd nm
    have qm : q ∣ M := em.symm ▸ dvd_mul_of_dvd_right qd g
    refine ⟨p,q,hp,hq,?_,pm,qm⟩
    rintro rfl
    have bigM : g*p ∣ M := by rw [em]; exact mul_dvd_mul_left _ qd
    have bigZ := mul_dvd_mul_left g pz
    have bigG := mul_dvd_mul_left g pd
    have bigY : g*p ∣ y := by
      rw [e] at bigZ
      have e' : g*g+y+M = (g*g+M)+y := by omega
      rw [e'] at bigZ
      exact (Nat.dvd_add_right (dvd_add bigG bigM)).mp bigZ
    have dd : g*p ∣ g := Nat.dvd_gcd bigY bigM
    have le := Nat.le_of_dvd pg dd
    have gt := Nat.mul_lt_mul_of_pos_left hp.one_lt pg
    omega
  · obtain ⟨q,hq,qd⟩ := Nat.exists_prime_and_dvd ne
    exact ⟨p,q,hp,hq,fun h => pd (h.symm ▸ qd),pm,dvd_trans qd (Nat.gcd_dvd_right y M)⟩

#print axioms twoPrimes
end Peak
