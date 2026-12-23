import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Data.Nat.Bitwise
import Mathlib.Data.Finset.Lattice.Fold
import Mathlib.Order.Lattice.Nat
import Mathlib.Tactic.ByContra
import Mathlib.Data.Nat.BitIndices
import Mathlib.Data.Finset.Grade
import Mathlib.Data.Finset.Powerset
import Mathlib.Combinatorics.Enumerative.DoubleCounting
import Mathlib.Tactic.Linarith
import Mathlib.Analysis.Complex.ExponentialBounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/-!
Local research on A352923. The definitions are those of @max-otc's statement
in open-math-agents (ba7c801458f368fd65dc5ac5f859456c3543702b).
The greedy properties here also appear in @eoin-or's first reduction.
We include position zero in all comparison lemmas.
-/
namespace OMA.S_oeis_a352923

noncomputable def build : ℕ → List ℕ
  | 0 => [1]
  | k + 1 => build k ++ [sInf {m : ℕ | 0 < m ∧ m ∉ build k ∧ m &&& (build k).getLastD 0 = 0}]

noncomputable def c (s : ℕ) : ℕ :=
  if s = 0 then 0 else (build (s - 1)).getLastD 0

def Goal : Prop := ∀ n : ℕ, 1 ≤ n → ∀ s : ℕ, 1 ≤ s → c s = 2 ^ n - 1 →
    n ≤ max (c (s - 1) / 2 ^ n) (c (s + 1) / 2 ^ n)

end OMA.S_oeis_a352923

namespace Binary
open OMA.S_oeis_a352923

@[simp] theorem c0 : c 0 = 0 := rfl
@[simp] theorem c1 : c 1 = 1 := rfl

lemma build_succ (i : ℕ) : build (i+1) = build i ++ [c (i+2)] := by
  simp [c, build]

lemma seen (i y : ℕ) : y ∈ build i ↔ ∃ j, 0 < j ∧ j ≤ i+1 ∧ c j = y := by
  induction i with
  | zero =>
    simp only [build, List.mem_singleton]
    constructor
    · rintro rfl
      exact ⟨1, by decide, le_rfl, rfl⟩
    · rintro ⟨j,hj,h,rfl⟩
      have : j = 1 := by omega
      rw [this, c1]
  | succ i ih =>
    rw [build_succ, List.mem_append, ih, List.mem_singleton]
    constructor
    · rintro (⟨j,hj,h,e⟩|e)
      · exact ⟨j,hj,by omega,e⟩
      · exact ⟨i+2, by omega, le_rfl, e.symm⟩
    · rintro ⟨j,hj,h,e⟩
      by_cases k : j ≤ i+1
      · exact Or.inl ⟨j,hj,k,e⟩
      · right
        obtain rfl : j = i+2 := by omega
        exact e.symm

def Available (i y : ℕ) := (∀ j ≤ i, c j ≠ y) ∧ y &&& c i = 0

lemma step (i : ℕ) : IsLeast {y | Available i y} (c (i+1)) := by
  cases i with
  | zero =>
    constructor
    · simp [Available]
    · intro z hz
      have := hz.1 0 (by omega)
      rw [c0] at this
      rw [c1]
      omega
  | succ i =>
    let D := {y : ℕ | 0 < y ∧ y ∉ build i ∧ y &&& (build i).getLastD 0 = 0}
    have E : {y | Available (i+1) y} = D := by
      ext y
      change Available (i+1) y ↔ 0 < y ∧ y ∉ build i ∧ y &&& c (i+1) = 0
      rw [seen]
      constructor
      · rintro ⟨h,d⟩
        have hz := h 0 (by omega)
        rw [c0] at hz
        exact ⟨by omega, fun ⟨j,_,hj,e⟩ => h j hj e, d⟩
      · rintro ⟨hy,h,d⟩
        refine ⟨fun j hj eq => ?_,d⟩
        by_cases hj0 : j=0
        · simp [hj0] at eq
          omega
        · exact h ⟨j,by omega,hj,eq⟩
    have ex : {y | Available (i+1) y}.Nonempty := by
      let b := (Finset.range (i+2)).sup c
      have bound : ∀ j ≤ i+1, c j < 2^b := by
        intro j hj
        exact lt_of_le_of_lt (Finset.le_sup (f := c) (Finset.mem_range.mpr (show j < i+2 by omega)))
          b.lt_two_pow_self
      refine ⟨2^b,fun j hj => (bound j hj).ne,?_⟩
      apply Nat.eq_of_testBit_eq
      intro k
      rw [Nat.testBit_and, Nat.testBit_two_pow, Nat.zero_testBit]
      by_cases e : b=k
      · subst k
        simp [Nat.testBit_lt_two_pow (bound (i+1) le_rfl)]
      · simp [e]
    rw [E] at ex ⊢
    have val : c (i+1+1) = sInf D := by simp [c,build,D]
    rw [val]
    exact ⟨Nat.sInf_mem ex, fun y hy => Nat.sInf_le hy⟩

lemma fresh {i j : ℕ} (h : i ≤ j) : c i ≠ c (j+1) := (step j).1.1 i h

lemma injective : Function.Injective c := by
  intro i j e
  rcases lt_trichotomy i j with h|h|h
  · cases j with
    | zero => omega
    | succ k => exact (fresh (by omega : i ≤ k) e).elim
  · exact h
  · cases i with
    | zero => omega
    | succ k => exact (fresh (by omega : j ≤ k) e.symm).elim

lemma before {i y : ℕ} (d : y &&& c i = 0) (h : y < c (i+1)) :
    ∃ j ≤ i, c j = y := by
  by_contra! H
  exact h.not_ge ((step i).2 ⟨H,d⟩)

lemma submask {i j : ℕ} (h : c i &&& c j = c i) : i ≤ j := by
  by_contra! e
  cases j with
  | zero =>
    simp at h
    have := injective (h.symm.trans c0.symm)
    omega
  | succ j =>
    have d : c i &&& c j = 0 := by
      rw [← h, Nat.and_assoc, (step j).1.2, Nat.and_zero]
    have l : c i ≤ c (j+1) := h ▸ Nat.and_le_right
    have r : c (j+1) ≤ c i := (step j).2 ⟨fun k hk eq => by
      have := injective eq
      omega, d⟩
    have := injective (l.antisymm r)
    omega

lemma next_lt {i j : ℕ} (h : c i &&& c j = c i) (ne : i ≠ j) :
    c (i+1) < c (j+1) := by
  have hlt := lt_of_le_of_ne (submask h) ne
  have a : Available i (c (j+1)) := by
    refine ⟨fun k hk => fresh (hk.trans hlt.le), ?_⟩
    rw [Nat.and_comm, ← h, Nat.and_assoc, Nat.and_comm (c j), (step j).1.2, Nat.and_zero]
  exact lt_of_le_of_ne ((step i).2 a) (fun e => ne (Nat.succ.inj (injective e)))

def opp (n a : ℕ) := (2^n-1) ^^^ a

lemma opp_lt {a n : ℕ} (ha : a < 2^n) : opp n a < 2^n :=
  Nat.xor_lt_two_pow (by omega) ha

lemma opp_opp (n a : ℕ) : opp n (opp n a) = a := by
  simp [opp]

lemma low_compat {n a y : ℕ} (ha : a < 2^n) :
    a &&& y = a &&& (y % 2^n) := by
  rw [← Nat.and_two_pow_sub_one_eq_mod, Nat.and_comm y, ← Nat.and_assoc,
    Nat.and_two_pow_sub_one_of_lt_two_pow ha]

lemma disjoint_residue {n a y : ℕ} (ha : a < 2^n) (hy : y % 2^n = opp n a) :
    a &&& y = 0 := by
  rw [low_compat ha, hy, opp, Nat.and_xor_distrib_left,
    Nat.and_two_pow_sub_one_of_lt_two_pow ha, Nat.and_self, Nat.xor_self]

lemma subset_opp {n a b : ℕ} (hb : b < 2^n) (d : b &&& a = 0) :
    b &&& opp n a = b := by
  rw [opp, Nat.and_xor_distrib_left, Nat.and_two_pow_sub_one_of_lt_two_pow hb, d,
    Nat.xor_zero]

/-- The order comparison between two complementary low residues is observable
    from the block of the next term, provided one member is low. -/
theorem return_iff {n i j : ℕ} (hi : c i < 2^n)
    (hj : c j % 2^n = opp n (c i)) :
    c (j+1) < 2^n ↔ j < i := by
  constructor
  · intro h
    have d := (step j).1.2
    rw [low_compat h, hj] at d
    have u := subset_opp h d
    rw [opp_opp] at u
    exact submask u
  · intro h
    have a : Available j (c i) :=
      ⟨fun k hk e => (hk.trans_lt h).ne (injective e), disjoint_residue hi hj⟩
    exact lt_of_le_of_lt ((step j).2 a) hi

def Returns (n v : ℕ) : Prop := ∃ j, c j = v ∧ c (j+1) < 2^n

lemma column_mod {n a : ℕ} (ha : a < 2^n) (q : ℕ) :
    (2^n*q + opp n a) % 2^n = opp n a := by
  rw [Nat.mul_add_mod, Nat.mod_eq_of_lt (opp_lt ha)]

lemma high_subset {n a b : ℕ} (ha : a < 2^n) (h : b &&& a = 0) :
    b &&& (2^n*(b/2^n) + opp n a) = b := by
  have hb := Nat.mod_lt b (show 0 < 2^n by omega)
  have hd : (b%2^n) &&& a = 0 := by
    have hh := congrArg (fun z => z % 2^n) h
    simpa only [Nat.and_mod_two_pow, Nat.mod_eq_of_lt ha, Nat.zero_mod] using hh
  have hl := subset_opp hb hd
  generalize he : b/2^n = q
  have ex : b = 2^n*q + b%2^n := by rw [← he, Nat.div_add_mod]
  rw [Nat.two_pow_add_eq_or_of_lt (opp_lt ha)]
  conv_lhs =>
    lhs
    rw [ex, Nat.two_pow_add_eq_or_of_lt hb]
  rw [Nat.and_or_distrib_right, Nat.and_or_distrib_left, Nat.and_self,
      Nat.and_or_distrib_left, hl]
  apply Nat.eq_of_testBit_eq
  intro i
  conv_rhs => rw [ex, Nat.two_pow_add_eq_or_of_lt hb]
  simp only [Nat.testBit_or, Nat.testBit_and]
  generalize Nat.testBit (2^n*q) i = u
  generalize Nat.testBit (opp n a) i = v
  generalize Nat.testBit (b%2^n) i = w
  cases u <;> cases v <;> cases w <;> rfl

theorem column_iff {n i : ℕ} (hn : 1 ≤ n) (hi : c i < 2^n) (k : ℕ) :
    k ≤ c (i+1) / 2^n ↔ ∀ q < k, Returns n (2^n*q + opp n (c i)) := by
  constructor
  · intro hk q hq
    have hm := column_mod hi q
    have lt : 2^n*q + opp n (c i) < c (i+1) := by
      have h2 := (Nat.le_div_iff_mul_le (by omega : 0 < 2^n)).mp
        (show q+1 ≤ c (i+1)/2^n from hq.trans_le hk)
      rw [Nat.mul_comm, Nat.mul_succ] at h2
      exact lt_of_lt_of_le (Nat.add_lt_add_left (opp_lt hi) _) h2
    obtain ⟨j,hj,e⟩ := before ((Nat.and_comm _ _).trans (disjoint_residue hi hm)) lt
    have e' : c j % 2^n = opp n (c i) := by rw [e]; exact hm
    refine ⟨j,e,(return_iff hi e').mpr (lt_of_le_of_ne hj ?_)⟩
    intro hji
    subst j
    have h0 := disjoint_residue hi e'
    rw [Nat.and_self] at h0
    have z := injective (h0.trans c0.symm)
    subst i
    simp [opp] at e'
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hn
    simp only [pow_one] at this
    omega
  · intro hall
    by_contra! h
    obtain ⟨j,e,r⟩ := hall _ h
    have earlier := (return_iff hi (j:=j) (by rw [e, column_mod hi])).mp r
    have later : i+1 ≤ j := submask (by rw [e]; exact high_subset hi (step i).1.2)
    omega

theorem mersenne_column {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (k : ℕ) :
    k ≤ c (s+1) / 2^n ↔ ∀ q < k, Returns n (2^n*q) := by
  have pos : 0 < 2^n := Nat.pow_pos (by decide)
  have h := column_iff hn (show c s < 2^n by omega) k
  simpa only [opp, hs, Nat.xor_self, Nat.add_zero] using h

#check column_iff
#print axioms column_iff
#check mersenne_column
#print axioms mersenne_column
end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

def ball (n k : ℕ) := ((range n).powerset).filter (fun s => s.card < k)

lemma in_ball {n k : ℕ} {s : Finset ℕ} : s ∈ ball n k ↔ s ⊆ range n ∧ s.card < k := by
  simp [ball]

lemma erasures (x : Finset ℕ) : (x.image x.erase).card = x.card := by
  apply card_image_of_injOn
  intro a ha b hb h
  change a ∈ x at ha
  change b ∈ x at hb
  change x.erase a = x.erase b at h
  by_contra ne
  have h' : a ∈ x.erase b := mem_erase.mpr ⟨ne,ha⟩
  rw [← h] at h'
  exact notMem_erase _ _ h'

def insertions (n : ℕ) (x : Finset ℕ) :=
  (range n \ x).image (fun a => insert a x)

lemma insertions_size {n : ℕ} {x : Finset ℕ} (hx : x ⊆ range n) :
    (insertions n x).card = n-x.card := by
  unfold insertions
  rw [card_image_of_injOn, card_sdiff_of_subset hx, card_range]
  intro a ha b _ h
  change insert a x = insert b x at h
  have h' : a ∈ insert b x := h ▸ mem_insert_self a x
  exact (mem_insert.mp h').resolve_right (mem_sdiff.mp ha).2

theorem rank_compare {C D : Finset (Finset ℕ)} {n : ℕ}
    (hC : ∀ x ∈ C, x ⊆ range n) (hD : ∀ x ∈ D, x ⊆ range n)
    (h : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) (k : ℕ) :
    C.card*(k+1) + (ball n k).card*(n-k) ≤
    D.card*(n-k) + (ball n (k+1)).card*(k+1) := by
  classical
  have u : (C \ ball n (k+1)).card*(k+1) ≤ (D \ ball n k).card*(n-k) := by
    apply card_mul_le_card_mul (fun x y => y ⋖ x)
    · intro x hx
      obtain ⟨xc,xl⟩ := mem_sdiff.mp hx
      have xr : k+1 ≤ x.card := le_of_not_gt (fun e => xl (in_ball.mpr ⟨hC x xc,e⟩))
      refine xr.trans ((erasures x).symm.le.trans (card_le_card ?_))
      intro y hy
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hy
      have cover := covBy_iff_exists_erase.mpr (show ∃ a' ∈ x, x.erase a' = x.erase a from ⟨a,ha,rfl⟩)
      refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨h x xc _ cover, ?_⟩,cover⟩
      intro he
      have := (in_ball.mp he).2
      rw [card_erase_of_mem ha] at this
      omega
    · intro y hy
      obtain ⟨yd,yl⟩ := mem_sdiff.mp hy
      have yr : k ≤ y.card := le_of_not_gt (fun e => yl (in_ball.mpr ⟨hD y yd,e⟩))
      refine le_trans ?_ (show n-y.card ≤ n-k by omega)
      rw [← insertions_size (hD y yd)]
      apply card_le_card
      intro x hx
      obtain ⟨hxc,cyx⟩ := mem_filter.mp hx
      obtain ⟨a,ha,rfl⟩ := covBy_iff_exists_insert.mp cyx
      exact mem_image.mpr ⟨a, mem_sdiff.mpr
        ⟨hC _ (mem_sdiff.mp hxc).1 (mem_insert_self _ _),ha⟩,rfl⟩
  have l : (ball n k \ D).card*(n-k) ≤ (ball n (k+1) \ C).card*(k+1) := by
    apply card_mul_le_card_mul (fun y x => y ⋖ x)
    · intro y hy
      obtain ⟨yl,yd⟩ := mem_sdiff.mp hy
      obtain ⟨yr,yk⟩ := in_ball.mp yl
      refine le_trans (show n-k ≤ n-y.card by omega) ?_
      rw [← insertions_size yr]
      apply card_le_card
      intro x hx
      obtain ⟨a,ha,rfl⟩ := mem_image.mp hx
      obtain ⟨ar,ay⟩ := mem_sdiff.mp ha
      have cover : y ⋖ insert a y := covBy_iff_exists_insert.mpr ⟨a,ay,rfl⟩
      refine mem_filter.mpr ⟨mem_sdiff.mpr ⟨in_ball.mpr
        ⟨insert_subset ar yr, ?_⟩, fun e => yd (h _ e _ cover)⟩,cover⟩
      rw [card_insert_of_notMem ay]
      omega
    · intro x hx
      have xr := (in_ball.mp (mem_sdiff.mp hx).1).2
      refine le_trans ?_ (le_of_lt xr)
      rw [← erasures x]
      apply card_le_card
      intro y hy
      obtain ⟨a,ha,rfl⟩ := covBy_iff_exists_erase.mp (mem_filter.mp hy).2
      exact mem_image.mpr ⟨a,ha,rfl⟩
  have e1 : (C \ ball n (k+1)).card + (ball n (k+1)).card =
      (ball n (k+1) \ C).card + C.card := by
    rw [card_sdiff_add_card, card_sdiff_add_card, union_comm]
  have e2 : (D \ ball n k).card + (ball n k).card =
      (ball n k \ D).card + D.card := by
    rw [card_sdiff_add_card, card_sdiff_add_card, union_comm]
  have e3 := congrArg (· * (k+1)) e1
  have e4 := congrArg (· * (n-k)) e2

  simp only [Nat.add_mul] at e3 e4
  omega

end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

def bits (v : ℕ) := v.bitIndices.toFinset

lemma bits_inj : Function.Injective bits := by
  intro a b h
  apply Nat.eq_of_testBit_eq
  intro i
  have hi : i ∈ bits a ↔ i ∈ bits b := by rw [h]
  simpa [bits] using hi

lemma bits_sub {x y : ℕ} : bits x ⊆ bits y ↔ x &&& y = x := by
  simp only [bits, Finset.subset_iff, List.mem_toFinset, Nat.mem_bitIndices]
  constructor
  · intro h
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_and]
    cases e : x.testBit i
    · simp
    · simp [h e]
  · intro h i hi
    have hh := congrArg (fun a => Nat.testBit a i) h
    simpa [Nat.testBit_and,hi] using hh

lemma bits_low {n x : ℕ} (h : x < 2^n) : bits x ⊆ range n := by
  intro i hi
  rw [mem_range]
  have hb : x.testBit i := by simpa [bits] using hi
  by_contra! hn
  have he := Nat.testBit_lt_two_pow (show x < 2^i from
    h.trans_le (Nat.pow_le_pow_right (by decide : 0<2) hn))
  simp [he] at hb

lemma full_bits (n : ℕ) :
    (range (2^n)).image bits = (range n).powerset := by
  apply eq_of_subset_of_card_le
  · intro a ha
    obtain ⟨x,hx,rfl⟩ := mem_image.mp ha
    exact mem_powerset.mpr (bits_low (mem_range.mp hx))
  · rw [card_image_of_injective _ bits_inj,card_powerset,card_range,card_range]

lemma appears {n s : ℕ} (_hn : 1 ≤ n) (hs : c s = 2^n-1) {y : ℕ} (hy : y < 2^n) :
    ∃ j ≤ s, c j = y := by
  by_cases eq : y=c s
  · exact ⟨s, le_rfl, eq.symm⟩
  have lt : y < c s := by omega
  cases s with
  | zero => simp at lt
  | succ s =>
    have hh : y &&& c (s+1) = y := by rw [hs, Nat.and_two_pow_sub_one_of_lt_two_pow hy]
    have d : y &&& c s = 0 := by
      rw [← hh, Nat.and_assoc, (step s).1.2, Nat.and_zero]
    obtain ⟨j,hj,e⟩ := before d lt
    exact ⟨j,by omega,e⟩

noncomputable def face (n i : ℕ) := bits (opp n (c i))
noncomputable def remFace (n i : ℕ) := bits (c (i+1) % 2^n)
noncomputable def blk (n i : ℕ) := c (i+1) / 2^n

lemma face_inj (n : ℕ) : Function.Injective (face n) := by
  intro i j h
  have e := congrArg (opp n) (bits_inj h)
  rw [opp_opp,opp_opp] at e
  exact injective e

lemma face_exists {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    {x : Finset ℕ} (hx : x ⊆ range n) :
    ∃ j ≤ s, c j < 2^n ∧ face n j = x := by
  have h := mem_powerset.mpr hx
  rw [← full_bits] at h
  obtain ⟨v,hv,rfl⟩ := mem_image.mp h
  have ho := opp_lt (mem_range.mp hv)
  obtain ⟨j,hj,he⟩ := appears hn hs ho
  exact ⟨j,hj,he.symm ▸ ho,by rw [face,he,opp_opp]⟩

lemma rem_sub {n i : ℕ} (hi : c i < 2^n) : remFace n i ⊆ face n i := by
  have d : (c (i+1) % 2^n) &&& c i = 0 := by
    rw [Nat.and_comm, ← low_compat hi, Nat.and_comm, (step i).1.2]
  exact bits_sub.mpr (subset_opp (Nat.mod_lt _ (by omega : 0 < 2^n)) d)

lemma next_of_face {n i j : ℕ} (hi : c i < 2^n)
    (h : face n j ⊆ face n i) (ne : face n j ≠ face n i) :
    c (i+1) < c (j+1) := by
  have a := bits_sub.mp h
  have d := disjoint_residue hi (y:=opp n (c i)) (Nat.mod_eq_of_lt (opp_lt hi))
  have d' : c i &&& opp n (c j) = 0 := by
    rw [← a, Nat.and_comm (opp n (c j)), ← Nat.and_assoc, d, Nat.zero_and]
  have g := subset_opp hi d'
  rw [opp_opp] at g
  exact next_lt g (fun e => ne (congrArg (face n) e.symm))

lemma jump {n i j : ℕ} (hi : c i < 2^n) (h : face n j ⊆ face n i)
    (ne : face n j ≠ face n i) (r : face n j ⊆ remFace n i) :
    blk n i < blk n j := by
  have lt := next_of_face hi h ne
  have le : c (j+1) % 2^n ≤ c (i+1) % 2^n := by
    have hj : c j < 2^n := by
      have hx := bits_sub.mp h
      have hle : opp n (c j) ≤ opp n (c i) := hx ▸ Nat.and_le_right
      have he := opp_lt (hle.trans_lt (opp_lt hi))
      rwa [opp_opp] at he
    have hd := bits_sub.mp (Subset.trans (rem_sub hj) r)
    exact hd ▸ Nat.and_le_right
  unfold blk
  by_contra! bad
  have e := Nat.mul_le_mul_left (2^n) bad
  have := Nat.mod_add_div (c (i+1)) (2^n)
  have := Nat.mod_add_div (c (j+1)) (2^n)
  omega

end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

noncomputable def positions (n s q : ℕ) :=
  (range (s+1)).filter (fun i => c i < 2^n ∧ q ≤ blk n i)
noncomputable def masks (n s q : ℕ) := (positions n s q).image (face n)

lemma mem_pos {n s q i : ℕ} : i ∈ positions n s q ↔
    i ≤ s ∧ c i < 2^n ∧ q ≤ blk n i := by
  simp [positions]

lemma masks_size (n s q : ℕ) : (masks n s q).card = (positions n s q).card :=
  card_image_of_injective _ (face_inj n)

lemma inject_by_rem {n q i j : ℕ} (hi : blk n i = q) (hj : blk n j = q)
    (hr : remFace n i = remFace n j) : i = j := by
  have eq : c (i+1) % 2^n = c (j+1) % 2^n := bits_inj hr
  unfold blk at hi hj
  have es := Nat.mod_add_div (c (i+1)) (2^n)
  rw [eq, hi, ← hj, Nat.mod_add_div] at es
  exact (Nat.succ.inj (injective es)).symm

lemma rank_data {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (q : ℕ) :
    ∃ C D : Finset (Finset ℕ),
      (∀ x ∈ C, x ⊆ range n) ∧ (∀ x ∈ D, x ⊆ range n) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      (positions n s q).card ≤ C.card + D.card ∧
      D.card = (positions n s (q+1)).card := by
  classical
  let A := positions n s q
  let H := A.filter (fun i => q < blk n i ∨ remFace n i = face n i)
  let C := H.image (face n)
  let D := masks n s (q+1)
  have ha (i) (e : i ∈ A) : c i < 2^n := (mem_pos.mp e).2.1
  have hc : ∀ x ∈ C, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (ha i (mem_filter.mp hi).1))
  have hd : ∀ x ∈ D, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (mem_pos.mp hi).2.1)
  have closed : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D := by
    intro x hx y hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨ia,choice⟩ := mem_filter.mp hi
    obtain ⟨j,js,jl,rfl⟩ := face_exists hn hs (hy.le.trans (hc _ (mem_image_of_mem _ hi)))
    have le : face n j ⊆ face n i := hy.le
    have ne : face n j ≠ face n i := hy.ne
    refine mem_image.mpr ⟨j,mem_pos.mpr ⟨js,jl,?_⟩,rfl⟩
    rcases choice with above|exactFace
    · exact above.trans_le (Nat.div_le_div_right (next_of_face (ha i ia) le ne).le)
    · have e := jump (ha i ia) le ne (exactFace.symm ▸ le)
      exact lt_of_le_of_lt (mem_pos.mp ia).2.2 e
  have strict {i} (e : i ∈ A \ H) : blk n i = q ∧ remFace n i ≠ face n i := by
    obtain ⟨ia,neg⟩ := mem_sdiff.mp e
    have hh : ¬(q < blk n i ∨ remFace n i = face n i) :=
      fun h => neg (mem_filter.mpr ⟨ia,h⟩)
    exact ⟨le_antisymm (le_of_not_gt (fun h => hh (.inl h))) (mem_pos.mp ia).2.2,
      fun h => hh (.inr h)⟩
  have bound : (A \ H).card ≤ D.card := by
    apply card_le_card_of_injOn (remFace n)
    · intro i hi
      have hl := ha i (mem_sdiff.mp hi).1
      have hsub := rem_sub hl
      obtain ⟨j,js,jl,e⟩ := face_exists hn hs (hsub.trans (bits_low (opp_lt hl)))
      obtain ⟨eq,ne⟩ := strict hi
      have hlt := jump hl (j:=j) (by rw [e]; exact hsub) (by rw [e]; exact ne) (by rw [e])
      rw [eq] at hlt
      exact mem_image.mpr ⟨j,mem_pos.mpr ⟨js,jl,hlt⟩,e⟩
    · intro i hi j hj he
      exact inject_by_rem (strict hi).1 (strict hj).1 he
  have count : C.card = H.card := card_image_of_injective _ (face_inj n)
  have partition := card_sdiff_add_card_eq_card (show H ⊆ A from filter_subset _ _)
  exact ⟨C,D,hc,hd,closed,show A.card ≤ C.card + D.card by omega,masks_size _ _ _⟩

theorem rank_step {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (q k : ℕ) :
    (positions n s q).card * (k+1) + (ball n k).card * (n-k) ≤
    (positions n s (q+1)).card * ((n-k)+(k+1)) +
      (ball n (k+1)).card * (k+1) := by
  obtain ⟨C,D,hc,hd,closed,count,sizes⟩ := rank_data hn hs q
  have key := rank_compare hc hd closed k
  have bound := Nat.mul_le_mul_right (k+1) count
  rw [Nat.add_mul] at bound
  rw [← sizes, Nat.mul_add _ (n-k) (k+1)]
  omega

#check rank_step
#print axioms rank_step

end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

theorem one_size {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    (positions n s 1).card + (positions n s 1).card = 2^n := by
  let A := positions n s 1
  let X := A.image (face n)
  let Y := A.image (fun i => bits (c i))
  have hp : 0 < 2^n := Nat.pow_pos (by decide)
  have large (i : ℕ) : 1 ≤ blk n i ↔ 2^n ≤ c (i+1) := by
    rw [blk, Nat.le_div_iff_mul_le hp, Nat.one_mul]
  have opposite {i j : ℕ} (hi : c i < 2^n) (hj : c j = opp n (c i)) :
      1 ≤ blk n i ↔ j ≤ i := by
    have h1 : c j % 2^n = opp n (c i) := by rw [hj, Nat.mod_eq_of_lt (opp_lt hi)]
    rw [large, ← not_lt, return_iff (i:=j) (j:=i) (n:=n)
      (by rw [hj]; exact opp_lt hi) (by rw [hj,opp_opp,Nat.mod_eq_of_lt hi])]
    have ne : i ≠ j := by
      intro e
      subst j
      have z := disjoint_residue hi h1
      rw [Nat.and_self] at z
      rw [z] at hj
      simp [opp] at hj
      have he := Nat.pow_le_pow_right (by decide : 0 < 2) hn
      simp only [pow_one] at he
      omega
    omega
  have dis : Disjoint X Y := by
    apply disjoint_left.mpr
    intro z hx hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨j,hj,ej⟩ := mem_image.mp hy
    obtain ⟨_,il,ig⟩ := mem_pos.mp hi
    obtain ⟨_,jl,jg⟩ := mem_pos.mp hj
    have e : c j = opp n (c i) := bits_inj ej
    have h1 := (opposite il e).mp ig
    have h2 := (opposite jl (i:=j) (j:=i) (by rw [e,opp_opp])).mp jg
    have eq := h2.antisymm h1

    subst j
    have z := disjoint_residue il (y:=c i) (by rw [Nat.mod_eq_of_lt il]; exact e)
    rw [Nat.and_self] at z
    rw [z] at e
    simp [opp] at e
    have he := Nat.pow_le_pow_right (by decide : 0 < 2) hn
    simp only [pow_one] at he
    omega
  have eq : X ∪ Y = (range n).powerset := by
    apply Subset.antisymm
    · intro z hz
      apply mem_powerset.mpr
      rcases mem_union.mp hz with hx | hy
      · obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
        exact bits_low (opp_lt (mem_pos.mp hi).2.1)
      · obtain ⟨j,hj,rfl⟩ := mem_image.mp hy
        exact bits_low (mem_pos.mp hj).2.1
    · intro z hz
      obtain ⟨i,is',il,rfl⟩ := face_exists hn hs (mem_powerset.mp hz)
      obtain ⟨j,js,e⟩ := appears hn hs (opp_lt il)
      rcases le_total j i with le|le
      · exact mem_union_left _ (mem_image.mpr ⟨i,mem_pos.mpr
          ⟨is',il,(opposite il e).mpr le⟩,rfl⟩)
      · have jl : c j < 2^n := by rw [e]; exact opp_lt il
        have e' : c i = opp n (c j) := by rw [e,opp_opp]
        exact mem_union_right _ (mem_image.mpr ⟨j,mem_pos.mpr
          ⟨js,jl,(opposite jl e').mpr le⟩,congrArg bits e⟩)
  have hx : X.card = A.card := card_image_of_injective _ (face_inj n)
  have hy : Y.card = A.card := card_image_of_injective _ (bits_inj.comp injective)
  have cnt := congrArg Finset.card eq
  rw [card_union_of_disjoint dis,hx,hy,card_powerset,card_range] at cnt
  exact cnt

lemma top_mult {n s : ℕ} (hs : c s = 2^n-1) {z : ℕ} (h : z &&& c s = 0) :
    z = z / 2^n * 2^n := by
  rw [hs,Nat.and_two_pow_sub_one_eq_mod] at h
  have e := Nat.mod_add_div z (2^n)
  rw [h,zero_add,Nat.mul_comm] at e
  exact e.symm

theorem last_size {n s : ℕ} (hs : c s = 2^n-1) :
    (positions n s (c (s+1)/2^n)).card ≤ 1 := by
  have hp : 0 < 2^n := Nat.pow_pos (by decide)
  apply card_le_one.mpr
  have only (i : ℕ) (hi : i ∈ positions n s (c (s+1)/2^n)) : i=s := by
    obtain ⟨_,il,ig⟩ := mem_pos.mp hi
    by_contra ne
    have sub : c i &&& c s = c i := by rw [hs,Nat.and_two_pow_sub_one_of_lt_two_pow il]
    have lt := next_lt sub ne
    have h := (Nat.le_div_iff_mul_le hp).mp ig
    rw [← top_mult hs (step s).1.2] at h
    omega
  exact fun _ ha _ hb => (only _ ha).trans (only _ hb).symm

theorem previous_size {n s : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) :
    (positions n s (c (s-1)/2^n)).card ≤ 2 := by
  have hp : 0 < 2^n := Nat.pow_pos (by decide)
  have hn4 : 4 ≤ 2^n := Nat.pow_le_pow_right (by decide : 0 < 2) hn
  have hs2 : 2 ≤ s := by
    by_contra! h
    have : s=0 ∨ s=1 := by omega
    rcases this with e|e <;> rw [e] at hs <;> simp at hs <;> omega
  have dis : c (s-1) &&& c s = 0 := by
    have h := (step (s-1)).1.2
    rw [show s-1+1=s by omega,Nat.and_comm] at h
    exact h
  have eq := top_mult hs dis
  have lower : 2^n ≤ c (s-1) := by
    have h0 : c (s-1) ≠ 0 := fun he => by
      have := injective (he.trans c0.symm)
      omega
    have pos : 1 ≤ c (s-1) / 2^n := by
      by_contra! h
      rw [Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ h),zero_mul] at eq
      contradiction
    exact (Nat.le_div_iff_mul_le hp).mp pos |>.trans' (by rw [one_mul])
  refine (card_le_card (t:={s-2,s}) ?_).trans (by simpa using card_insert_le (s-2) ({s} : Finset ℕ))
  intro i hi
  obtain ⟨le,il,ig⟩ := mem_pos.mp hi
  simp only [mem_insert,mem_singleton]
  have e : i ≠ s-1 := fun he => by rw [he] at il; omega
  by_contra! bad
  have before_last : i+1 < s-1 := by omega
  have av : Available i (c (s-1)) := by
    refine ⟨fun j hj hj' => by have := injective hj'; omega,?_⟩
    have small : c i &&& c s = c i := by rw [hs,Nat.and_two_pow_sub_one_of_lt_two_pow il]
    rw [← small,Nat.and_comm (c i),← Nat.and_assoc,dis,Nat.zero_and]
  have l := (step i).2 av
  have g := (Nat.le_div_iff_mul_le hp).mp ig
  rw [← eq] at g
  have := injective (l.antisymm g)
  omega

#check one_size
#print axioms one_size
#check last_size
#print axioms last_size
#check previous_size
#print axioms previous_size
end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

noncomputable def wt (R : ℝ) (n : ℕ) : ℕ → ℝ
  | 0 => 1
  | k+1 => wt R n k * min 1 (R*((k:ℝ)+1)/(n+1))

lemma wt_pos {R : ℝ} (hR : 0 < R) (n k : ℕ) : 0 < wt R n k := by
  induction k with
  | zero => simp [wt]
  | succ k ih =>
    rw [wt]
    exact mul_pos ih (lt_min (by norm_num) (by positivity))

lemma wt_anti {R : ℝ} (hR : 0 < R) (n : ℕ) : Antitone (wt R n) := by
  apply antitone_nat_of_succ_le
  intro k
  rw [wt]
  exact mul_le_of_le_one_right (wt_pos hR _ _).le (min_le_left _ _)

lemma wt_rec {R : ℝ} (hR : 0 < R) (n k : ℕ) :
    ((n:ℝ)+1)*wt R n (k+1) ≤ R*(k+1:ℝ)*wt R n k := by
  rw [wt, ← mul_assoc, mul_comm _ (wt R n k), mul_assoc, mul_comm _ (wt R n k)]
  have h : (n+1:ℝ)*min 1 (R*(k+1:ℝ)/(n+1)) ≤ R*(k+1:ℝ) := by
    rw [mul_comm]
    exact (le_div_iff₀ (by positivity : 0 < (n+1:ℝ))).mp (min_le_right _ _)
  nlinarith [mul_le_mul_of_nonneg_left h (wt_pos hR n k).le]

noncomputable def rate (R : ℝ) (n : ℕ) : ℝ := ((n:ℝ)+1)/R

lemma wt_formula {R : ℝ} (hR : 0 < R) {n k : ℕ} (h : (k:ℝ) ≤ rate R n) :
    wt R n k * ((rate R n)^k / k.factorial) = 1 := by
  induction k with
  | zero => simp [wt]
  | succ k ih =>
    push_cast at h
    specialize ih (by linarith)
    have g : R*((k:ℝ)+1)/(n+1) ≤ 1 := by
      rw [div_le_iff₀ (by positivity : (0:ℝ)<n+1)]
      unfold rate at h
      rw [le_div_iff₀ hR] at h
      linarith
    rw [wt, min_eq_right g, pow_succ, Nat.factorial_succ]
    push_cast
    refine Eq.trans ?_ ih
    unfold rate
    field_simp

noncomputable def price (R : ℝ) (n k : ℕ) := wt R n (k+1) / (k+1:ℝ)

lemma pay (R : ℝ) (n k : ℕ) : ((k:ℝ)+1)*price R n k = wt R n (k+1) := by
  unfold price
  field_simp

lemma price_nonneg {R : ℝ} (hR : 0 < R) (n k : ℕ) : 0 ≤ price R n k := by
  exact div_nonneg (wt_pos hR _ _).le (by positivity)

lemma total_price {R : ℝ} (hR : 0 < R) {n k : ℕ} (hk : k ≤ n) :
    ((↑(n-k):ℝ) * price R n k) + wt R n (k+1) ≤ R*wt R n k := by
  rw [Nat.cast_sub hk]
  apply le_of_mul_le_mul_left _ (show 0 < (k+1:ℝ) by positivity)
  rw [mul_add,mul_left_comm _ _ (price R n k), pay]
  nlinarith [wt_rec hR n k]

end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

noncomputable def mass (R : ℝ) (n : ℕ) (D : Finset (Finset ℕ)) := ∑ x ∈ D, wt R n x.card

lemma weighted_closed {R : ℝ} (hR : 0 < R) {C D : Finset (Finset ℕ)} {n : ℕ}
    (hC : ∀ x ∈ C, x ⊆ range n) (hD : ∀ x ∈ D, x ⊆ range n)
    (h : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) :
    mass R n C ≤ 1 + ∑ y ∈ D, (↑(n-y.card):ℝ)*price R n y.card := by
  classical
  let a (x y : Finset ℕ) := if y ⋖ x then price R n y.card else (0:ℝ)
  have col (y : Finset ℕ) (hy : y ∈ D) :
      (∑ x ∈ C, a x y) ≤ (↑(n-y.card):ℝ) * price R n y.card := by
    have sub : C.filter (fun x => y ⋖ x) ⊆ insertions n y := by
      intro x hx
      obtain ⟨xc,yx⟩ := mem_filter.mp hx
      obtain ⟨b,hb,rfl⟩ := covBy_iff_exists_insert.mp yx
      exact mem_image.mpr ⟨b,mem_sdiff.mpr
        ⟨hC _ xc (mem_insert_self _ _),hb⟩,rfl⟩
    unfold a
    rw [← sum_filter, sum_const, nsmul_eq_mul]
    apply mul_le_mul_of_nonneg_right _ (price_nonneg hR _ _)
    exact_mod_cast (card_le_card sub).trans (insertions_size (hD y hy)).le
  have row (x : Finset ℕ) (hx : x ∈ C.erase ∅) : wt R n x.card ≤ ∑ y ∈ D, a x y := by
    obtain ⟨ne,xc⟩ := mem_erase.mp hx
    have ex : D.filter (fun y => y ⋖ x) = x.image x.erase := by
      ext y
      rw [mem_filter, mem_image]
      exact ⟨fun z => covBy_iff_exists_erase.mp z.2, fun z =>
        ⟨h x xc _ (covBy_iff_exists_erase.mpr z),covBy_iff_exists_erase.mpr z⟩⟩
    unfold a
    rw [← sum_filter, ex]
    have r : (∑ y ∈ x.image x.erase, price R n y.card) =
        ∑ _ ∈ x.image x.erase, price R n (x.card-1) := by
      apply sum_congr rfl
      intro z hz
      obtain ⟨b,hb,rfl⟩ := mem_image.mp hz
      rw [card_erase_of_mem hb]
    rw [r, sum_const, nsmul_eq_mul, erasures]
    have pos := card_pos.mpr (nonempty_iff_ne_empty.mpr ne)
    obtain ⟨k,hk⟩ := Nat.exists_eq_succ_of_ne_zero (Nat.ne_of_gt pos)
    rw [hk,Nat.succ_sub_one,Nat.cast_succ,pay]
  have u : mass R n C ≤ 1 + ∑ x ∈ C.erase ∅, wt R n x.card := by
    unfold mass
    by_cases e : ∅ ∈ C
    · rw [← add_sum_erase _ _ e,card_empty,wt]
    · rw [erase_eq_of_notMem e]
      linarith
  refine u.trans (add_le_add_right ?_ _)
  refine (sum_le_sum row).trans ?_
  rw [sum_comm]
  apply sum_le_sum
  intro y hy
  refine le_trans ?_ (col y hy)
  apply sum_le_sum_of_subset_of_nonneg (erase_subset _ _)
  intro x _ _
  unfold a
  split
  · exact price_nonneg hR _ _
  · exact le_rfl

theorem mass_step {R : ℝ} (hR : 0 < R) {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (q : ℕ) :
    mass R n (masks n s q) ≤ 1 + R * mass R n (masks n s (q+1)) := by
  classical
  let A := positions n s q
  let H := A.filter (fun i => q < blk n i ∨ remFace n i = face n i)
  let C := H.image (face n)
  let D := masks n s (q+1)
  have ha (i) (e : i ∈ A) : c i < 2^n := (mem_pos.mp e).2.1
  have hc : ∀ x ∈ C, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (ha i (mem_filter.mp hi).1))
  have hd : ∀ x ∈ D, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (mem_pos.mp hi).2.1)
  have closed : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D := by
    intro x hx y hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨ia,choice⟩ := mem_filter.mp hi
    obtain ⟨j,js,jl,rfl⟩ := face_exists hn hs (hy.le.trans (hc _ (mem_image_of_mem _ hi)))
    have le : face n j ⊆ face n i := hy.le
    have ne : face n j ≠ face n i := hy.ne
    refine mem_image.mpr ⟨j,mem_pos.mpr ⟨js,jl,?_⟩,rfl⟩
    rcases choice with above|exactFace
    · exact above.trans_le (Nat.div_le_div_right (next_of_face (ha i ia) le ne).le)
    · have e := jump (ha i ia) le ne (exactFace.symm ▸ le)
      exact lt_of_le_of_lt (mem_pos.mp ia).2.2 e
  have strict {i} (e : i ∈ A \ H) : blk n i = q ∧ remFace n i ≠ face n i := by
    obtain ⟨ia,neg⟩ := mem_sdiff.mp e
    have hh : ¬(q < blk n i ∨ remFace n i = face n i) :=
      fun h => neg (mem_filter.mpr ⟨ia,h⟩)
    exact ⟨le_antisymm (le_of_not_gt (fun h => hh (.inl h))) (mem_pos.mp ia).2.2,
      fun h => hh (.inr h)⟩
  have sm : (∑ i ∈ A \ H, wt R n (face n i).card) ≤ ∑ y ∈ D, wt R n (y.card+1) := by
    let E := (A \ H).image (remFace n)
    have sub : E ⊆ D := by
      intro y hy
      obtain ⟨i,hi,rfl⟩ := mem_image.mp hy
      have hl := ha i (mem_sdiff.mp hi).1
      have hsub := rem_sub hl
      obtain ⟨j,js,jl,e⟩ := face_exists hn hs (hsub.trans (bits_low (opp_lt hl)))
      obtain ⟨eq,ne⟩ := strict hi
      have hlt := jump hl (j:=j) (by rw [e]; exact hsub) (by rw [e]; exact ne) (by rw [e])
      rw [eq] at hlt
      exact mem_image.mpr ⟨j,mem_pos.mpr ⟨js,jl,hlt⟩,e⟩
    refine le_trans ?_ (sum_le_sum_of_subset_of_nonneg sub (fun _ _ _ => (wt_pos hR _ _).le))
    have inj : Set.InjOn (remFace n) ↑(A \ H) :=
      fun _ hi _ hj he => inject_by_rem (strict hi).1 (strict hj).1 he
    unfold E
    rw [sum_image inj]
    apply sum_le_sum
    intro i hi
    apply wt_anti hR
    have ssub : remFace n i ⊂ face n i :=
      ⟨rem_sub (ha i (mem_sdiff.mp hi).1), fun sub' =>
        (strict hi).2 (Subset.antisymm (rem_sub (ha i (mem_sdiff.mp hi).1)) sub')⟩
    exact card_lt_card ssub
  have sumBound : (∑ y ∈ D, (↑(n-y.card):ℝ)*price R n y.card) +
      (∑ y ∈ D, wt R n (y.card+1)) ≤ R * mass R n D := by
    unfold mass
    rw [← sum_add_distrib,mul_sum]
    apply sum_le_sum
    intro y hy
    exact total_price hR (by simpa using card_le_card (hd y hy))
  have split : mass R n (masks n s q) = (∑ i ∈ A \ H, wt R n (face n i).card) + mass R n C := by
    change mass R n (A.image (face n)) = _ + mass R n (H.image (face n))
    unfold mass
    rw [sum_image (face_inj n).injOn, sum_image (face_inj n).injOn]
    exact (sum_sdiff (show H ⊆ A from filter_subset _ _)).symm
  rw [split]
  change _ ≤ 1 + R * mass R n D
  linarith only [sm,weighted_closed hR hc hd closed,sumBound]

end Binary

namespace Binary
open Finset OMA.S_oeis_a352923

lemma mass_upper {R : ℝ} (hR : 0 < R) (n : ℕ) (D : Finset (Finset ℕ)) :
    mass R n D ≤ D.card := by
  calc
    _ ≤ ∑ _ ∈ D, (1:ℝ) := by
      apply sum_le_sum
      intro x _
      simpa only [wt] using (wt_anti hR n (Nat.zero_le x.card))
    _ = _ := by simp

lemma iterate_mass {R : ℝ} (hR : 1 < R) {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (j q : ℕ) :
    mass R n (masks n s q) + 1/(R-1) ≤
      R^j * (mass R n (masks n s (q+j)) + 1/(R-1)) := by
  have hr : 0 < R := by linarith
  have h1 : R * (1/(R-1)) = 1 + 1/(R-1) := by
    have hne : R-1 ≠ 0 := by linarith
    field_simp
    ring
  induction j with
  | zero => simp
  | succ j ih =>
    rw [pow_succ,mul_assoc,← Nat.add_assoc]
    refine ih.trans (mul_le_mul_of_nonneg_left ?_ (by positivity))
    rw [mul_add,h1]
    linarith only [mass_step hr hn hs (q+j)]

/-- Above a fixed mean, the largest Poisson mass can only get smaller. -/
lemma peak_point {k : ℕ} (hk : 0 < k) {x : ℝ} (hx : 0 ≤ x) :
    x^k ≤ (k:ℝ)^k * Real.exp (x-k) := by
  have hk' : 0 < (k:ℝ) := by exact_mod_cast hk
  have a : x ≤ (k:ℝ) * Real.exp (x/k-1) := by
    rw [mul_comm, ← div_le_iff₀ hk']
    linarith [Real.add_one_le_exp (x/k-1)]
  have b : (k:ℝ)*(x/k-1) = x-k := by field_simp
  simpa only [mul_pow, ← Real.exp_nat_mul, b] using pow_le_pow_left₀ hx a k

lemma peak_move {k j : ℕ} (hk : 0 < k) (hj : k ≤ j) :
    (j:ℝ)^j/j.factorial ≤ (k:ℝ)^k/k.factorial * Real.exp ((j:ℝ)-k) := by
  induction j, hj using Nat.le_induction with
  | base => simp
  | succ j h ih =>
    have p := peak_point (hk.trans_le h) (show (0:ℝ) ≤ j+1 by positivity)
    rw [show (j:ℝ)+1-j=1 by ring] at p
    rw [Nat.cast_succ,Nat.factorial_succ,Nat.cast_mul,Nat.cast_succ,pow_succ]
    rw [show (j:ℝ)+1-k = (j:ℝ)-k+1 by ring, Real.exp_add, ← mul_assoc]
    calc
      _ = ((j:ℝ)+1)^j / j.factorial := by field_simp
      _ ≤ ((j:ℝ)^j * Real.exp 1) / j.factorial :=
        div_le_div_of_nonneg_right p (by positivity)
      _ = ((j:ℝ)^j / j.factorial) * Real.exp 1 := by ring
      _ ≤ _ := mul_le_mul_of_nonneg_right ih (Real.exp_pos _).le

lemma peak_estimate {k j : ℕ} (hk : 0 < k) (hj : k ≤ j) {x A : ℝ} (hx : 0 < x)
    (p : (k:ℝ)^k / k.factorial ≤ A * Real.exp k) :
    x^j/j.factorial ≤ A * Real.exp x := by
  calc
    _ ≤ ((j:ℝ)^j * Real.exp (x-j)) / j.factorial := by
        exact div_le_div_of_nonneg_right (peak_point (hk.trans_le hj) hx.le) (by positivity)
    _ = ((j:ℝ)^j / j.factorial) * Real.exp (x-j) := by ring
    _ ≤ (A * Real.exp k * Real.exp ((j:ℝ)-k)) * Real.exp (x-j) :=
        mul_le_mul_of_nonneg_right ((peak_move hk hj).trans
          (mul_le_mul_of_nonneg_right p (Real.exp_pos _).le)) (Real.exp_pos _).le
    _ = _ := by rw [mul_assoc, mul_assoc, ← Real.exp_add, ← Real.exp_add]; ring_nf

lemma peak_bound {R A : ℝ} (hR : 0 < R) {n k : ℕ} (hk : 0 < k)
    (h : (k:ℝ) ≤ rate R n) (p : (k:ℝ)^k / k.factorial ≤ A * Real.exp k) (j : ℕ) :
    1 ≤ wt R n j * (A * Real.exp (rate R n)) := by
  have hr : 0 < rate R n := by unfold rate; positivity
  have aux (i : ℕ) (hi : k ≤ i) (hs : (i:ℝ) ≤ rate R n) :
      1 ≤ wt R n i * (A * Real.exp (rate R n)) :=
    (wt_formula hR hs).symm.le.trans (mul_le_mul_of_nonneg_left
      (peak_estimate hk hi hr p) (wt_pos hR _ _).le)
  induction j with
  | zero =>
    have ha : 0 < A := pos_of_mul_pos_left ((by positivity : (0:ℝ) < (k:ℝ)^k / k.factorial).trans_le p)
      (Real.exp_pos _).le
    exact (aux k le_rfl h).trans (mul_le_mul_of_nonneg_right (wt_anti hR n (Nat.zero_le _))
      (by positivity))
  | succ j ih =>
    by_cases h1 : ((j+1:ℕ):ℝ) ≤ rate R n
    · by_cases h2 : k ≤ j+1
      · exact aux _ h2 h1
      · have ha : 0 < A := pos_of_mul_pos_left
          ((by positivity : (0:ℝ) < (k:ℝ)^k / k.factorial).trans_le p) (Real.exp_pos _).le
        exact (aux k le_rfl h).trans
          (mul_le_mul_of_nonneg_right (wt_anti hR n (by omega)) (by positivity))
    · push_cast at h1
      have g : 1 ≤ R*((j:ℝ)+1)/(n+1) := by
        rw [le_div_iff₀ (by positivity : (0:ℝ)<n+1)]
        unfold rate at h1
        rw [le_div_iff₀ hR] at h1
        nlinarith
      rw [wt,min_eq_left g,mul_one]
      exact ih

lemma peak_start {R A : ℝ} (hR : 0 < R) {n s k : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (hk : 0 < k) (h : (k:ℝ) ≤ rate R n) (p : (k:ℝ)^k / k.factorial ≤ A * Real.exp k) :
    (2:ℝ)^n ≤ 2 * mass R n (masks n s 1) * (A * Real.exp (rate R n)) := by
  have sz : ((masks n s 1).card:ℝ) + (masks n s 1).card = (2:ℝ)^n := by
    rw [masks_size]
    exact_mod_cast one_size hn hs
  have h1 : ((masks n s 1).card:ℝ) ≤ mass R n (masks n s 1) * (A * Real.exp (rate R n)) := by
    unfold mass
    rw [sum_mul]
    simpa using sum_le_sum (s:=masks n s 1) (fun x _ => peak_bound hR hk h p x.card)
  linarith only [sz,h1]

lemma peak_const {A : ℝ} (hA : 0 ≤ A) (k : ℕ)
    (p : (k:ℝ)^k / k.factorial ≤ A*(2718/1000:ℝ)^k) :
    (k:ℝ)^k / k.factorial ≤ A * Real.exp k := by
  have he : Real.exp (k:ℝ) = Real.exp 1 ^ k := by rw [← Real.exp_nat_mul,mul_one]
  rw [he]
  exact p.trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_left₀ (by norm_num) (by linarith [Real.exp_one_gt_d9]) _) hA)

lemma small_peak {n s t k u : ℕ} {A : ℝ} (hA : 0 < A)
    (hn : 1 ≤ n) (hs : c s = 2^n-1) (ht : 1 ≤ t)
    (hb : (positions n s t).card ≤ 2)
    (hk : 0 < k) (h : 3*k ≤ n+1) (hu : n ≤ u)
    (p : (k:ℝ)^k / k.factorial ≤ A*(2718/1000:ℝ)^k)
    (check : ((5:ℝ)/3*A)^3 * (2719/1000) * (3*(2719/1000)/8)^u < 1) :
    n < 3*t := by
  by_contra! hg
  have h0 : (k:ℝ) ≤ rate 3 n := by
    have : (3:ℝ)*k ≤ n+1 := by exact_mod_cast h
    unfold rate
    linarith
  have h1 := peak_start (by norm_num : (0:ℝ)<3) hn hs hk h0 (peak_const hA.le k p)
  obtain ⟨j,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show t ≠ 0 by omega)
  have hu' : mass 3 n (masks n s (j+1)) ≤ 2 := by
    refine (mass_upper (by norm_num) n _).trans ?_
    rw [masks_size]
    exact_mod_cast hb
  have h2 := iterate_mass (by norm_num : (1:ℝ)<3) hn hs j 1
  rw [Nat.add_comm 1 j] at h2
  have h3 : 2 * mass 3 n (masks n s 1) ≤ 3^(j+1) * (5/3:ℝ) := by
    rw [pow_succ]
    have h4 := mul_le_mul_of_nonneg_left hu' (show 0 ≤ (3:ℝ)^j by positivity)
    linarith only [h2,h4]
  have e := h1.trans (mul_le_mul_of_nonneg_right h3 (by positivity))
  have c1 : Real.exp (rate 3 n) ^ 3 ≤ (2719/1000:ℝ)^(n+1) := by
    have a : (3:ℕ) * rate 3 n = ((n+1:ℕ):ℝ) * 1 := by unfold rate; push_cast; ring
    rw [← Real.exp_nat_mul, a, Real.exp_nat_mul]
    exact pow_le_pow_left₀ (Real.exp_pos 1).le (by linarith [Real.exp_one_lt_d9]) _
  have e' : (8:ℝ)^n ≤ 3^n * (5/3*A)^3 * (2719/1000)^(n+1) := by
    calc
      _ = ((2:ℝ)^n)^3 := by rw [← pow_mul,Nat.mul_comm,pow_mul]; norm_num
      _ ≤ _ := pow_le_pow_left₀ (by positivity) e 3
      _ = (3:ℝ)^(3*(j+1)) * (5/3*A)^3 * Real.exp (rate 3 n)^3 := by
        rw [Nat.mul_comm 3 (j+1),pow_mul]
        ring
      _ ≤ _ := mul_le_mul (mul_le_mul_of_nonneg_right (pow_le_pow_right₀ (by norm_num) hg)
        (by positivity)) c1 (by positivity) (by positivity)
  have e'' : 1 ≤ (5/3*A)^3 * (2719/1000) * (3*(2719/1000)/8)^n := by
    rw [div_pow,← mul_div_assoc,le_div_iff₀ (by positivity),mul_pow (3:ℝ) (2719/1000)]
    rw [pow_succ (2719/1000:ℝ) n] at e'
    linarith only [e']
  exact check.not_ge (e''.trans (mul_le_mul_of_nonneg_left
    (pow_le_pow_right₀ (by norm_num) hu) (by positivity)))

lemma small_third {n s t : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) (ht : 1 ≤ t)
    (hb : (positions n s t).card ≤ 2) (h : n ≤ 136) : n < 3*t := by
  by_cases l : n ≤ 22
  · apply small_peak (by norm_num : (0:ℝ)<37/100) (by omega) hs ht hb
      (by decide : 0<1) (by omega) l <;> norm_num [Nat.factorial]
  · apply small_peak (by norm_num : (0:ℝ)<7/50) (by omega) hs ht hb
      (by decide : 0<8) (by omega) h <;> norm_num [Nat.factorial]

/-- Arithmetic mean bound on a string of consecutive factors, by pairing ends. -/
lemma fall_mean (n k : ℕ) (h : k ≤ n) :
    (n.descFactorial k:ℝ) ≤ ((n:ℝ)+1-((k:ℝ)+1)/2)^k := by
  induction k using Nat.twoStepInduction generalizing n with
  | zero => simp
  | one => simp
  | more k ih _ =>
    obtain ⟨m,rfl⟩ := Nat.exists_eq_succ_of_ne_zero (show n ≠ 0 by omega)
    have km : k ≤ m := by omega
    have km' : (k:ℝ) ≤ m := by exact_mod_cast km
    let b := (m:ℝ)+1-((k:ℝ)+1)/2
    have bp : 0 < b := by unfold b; linarith
    have e : ((↑(m+1:ℕ):ℝ)+1-((↑(k+2:ℕ):ℝ)+1)/2) = b := by unfold b; push_cast; ring
    rw [e,Nat.succ_descFactorial_succ,Nat.descFactorial_succ,Nat.cast_mul,Nat.cast_mul,
        Nat.cast_sub km,Nat.cast_succ,← mul_assoc,pow_add,mul_comm (b^k)]
    have p : ((m:ℝ)+1)*(m-k) ≤ b^2 := by
      unfold b
      nlinarith [sq_nonneg ((k:ℝ)+1)]
    exact mul_le_mul p (ih m km) (by positivity) (sq_nonneg b)

noncomputable def term (n j : ℕ) : ℝ :=
  (n.descFactorial j:ℝ) * ((11/4:ℝ)/(n+1))^j

lemma term_eq {n j : ℕ} (h : 11*j ≤ 4*(n+1)) :
    (n.choose j:ℝ) * wt (11/4) n j = term n j := by
  have a : (j:ℝ) ≤ rate (11/4) n := by
    have : (11:ℝ)*j ≤ 4*(n+1) := by exact_mod_cast h
    unfold rate
    linarith
  have b := wt_formula (by norm_num : (0:ℝ)<11/4) a
  have g : (11/4:ℝ)/(n+1) = (rate (11/4) n)⁻¹ := by unfold rate; rw [inv_div]
  unfold term
  rw [Nat.descFactorial_eq_factorial_mul_choose,Nat.cast_mul,g,inv_pow]
  have hp : 0 < rate (11/4) n := by unfold rate; positivity
  have hq : (0:ℝ) < j.factorial := by positivity
  field_simp at b ⊢
  nlinarith only [congrArg (fun x : ℝ => x * (n.choose j:ℝ)) b]

lemma term_step {n j : ℕ} (h : 32*(j+1) ≤ 9*(n+1)) :
    (7/4:ℝ) * term n j ≤ term n (j+1) := by
  have hj : j ≤ n := by omega
  have h' : (32:ℝ)*(j+1) ≤ 9*(n+1) := by exact_mod_cast h
  have h1 : (7/4:ℝ) ≤ ((n:ℝ)-j)*((11/4:ℝ)/(n+1)) := by
    rw [← mul_div_assoc,le_div_iff₀ (by positivity)]
    linarith
  unfold term
  rw [Nat.descFactorial_succ,Nat.cast_mul,Nat.cast_sub hj,pow_succ]
  convert mul_le_mul_of_nonneg_right h1 (by positivity :
    (0:ℝ) ≤ (n.descFactorial j:ℝ) * ((11/4:ℝ)/(n+1))^j) using 1
  ring

lemma terms_sum {n a : ℕ} (h : 32*a ≤ 9*(n+1)) :
    (∑ j ∈ range a, term n j) + 4/7 ≤ 2 * term n a := by
  induction a with
  | zero => norm_num [term]
  | succ a ih =>
    specialize ih (by omega)
    rw [sum_range_succ]
    have ha : 0 ≤ term n a := by unfold term; positivity
    linarith [term_step h]

lemma cutoff_term (n : ℕ) (a : ℕ) (h : a = 9*(n+1)/32) :
    term n a ≤ (11/4 * (55/64:ℝ))^a := by
  have h1 : 9*(n+1) ≤ 32*(a+1) := by omega
  have h2 : (9:ℝ)*(n+1) ≤ 32*(a+1) := by exact_mod_cast h1
  unfold term
  refine (mul_le_mul_of_nonneg_right (fall_mean n a (by omega)) (by positivity)).trans ?_
  rw [← mul_pow]
  apply pow_le_pow_left₀ _ _ a
  · have h3 : (a:ℝ) ≤ n := by exact_mod_cast (show a ≤ n by omega)
    apply mul_nonneg _ (by positivity)
    linarith
  · rw [← mul_div_assoc,div_le_iff₀ (by positivity)]
    linarith

lemma low_ratio {n k : ℕ} (h : 4*k ≤ n+1) :
    wt (11/4) n k = (11/16:ℝ)^k * wt 4 n k := by
  induction k with
  | zero => simp [wt]
  | succ k ih =>
    have h' : (4:ℝ)*(k+1) ≤ n+1 := by exact_mod_cast h
    have a : (11/4:ℝ)*(k+1)/(n+1) ≤ 1 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    have b : (4:ℝ)*(k+1)/(n+1) ≤ 1 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    simp only [wt, min_eq_right a, min_eq_right b, ih (by omega),pow_succ]
    ring

lemma flat_four {n j : ℕ} (h : (n+1)/4 ≤ j) :
    wt 4 n j = wt 4 n ((n+1)/4) := by
  induction j, h using Nat.le_induction with
  | base => rfl
  | succ j hj ih =>
    have h1 : n+1 ≤ 4*(j+1) := by omega
    have h2 : (n:ℝ)+1 ≤ 4*(j+1) := by exact_mod_cast h1
    have h3 : 1 ≤ (4:ℝ)*(j+1)/(n+1) := by
      rw [le_div_iff₀ (by positivity)]
      linarith
    rw [wt,min_eq_left h3,mul_one,ih]

lemma between_ratio {n l a : ℕ} (hl : 4*l ≤ n+1) (hla : l ≤ a)
    (ha : 32*a ≤ 9*(n+1)) :
    wt (11/4) n a ≤ ((11/16:ℝ)^l * (99/128)^(a-l)) * wt 4 n l := by
  induction a, hla using Nat.le_induction with
  | base => rw [Nat.sub_self,pow_zero,mul_one,low_ratio hl]
  | succ a h ih =>
    have h1 : (32:ℝ)*(a+1) ≤ 9*(n+1) := by exact_mod_cast ha
    have h2 : (11/4:ℝ)*(a+1)/(n+1) ≤ 99/128 := by
      rw [div_le_iff₀ (by positivity)]
      linarith
    rw [wt,Nat.succ_sub h,pow_succ]
    have h3 := mul_le_mul_of_nonneg_left ((min_le_right (1:ℝ) _).trans h2)
      (wt_pos (by norm_num : (0:ℝ)<11/4) n a).le
    refine h3.trans ((mul_le_mul_of_nonneg_right (ih (by omega)) (by norm_num : (0:ℝ) ≤ 99/128)).trans ?_)
    exact le_of_eq (by ring)

lemma switch_mass (n : ℕ) {D : Finset (Finset ℕ)} (hd : ∀ x ∈ D, x ⊆ range n)
    {l a : ℕ} (hl : l = (n+1)/4) (ha : a = 9*(n+1)/32) :
    mass (11/4) n D + 1/((11/4)-1) ≤
      2 * (11/4 * (55/64:ℝ))^a + ((11/16)^l * (99/128)^(a-l)) * mass 4 n D := by
  classical
  let F (j : ℕ) := if j < a then wt (11/4) n j else 0
  let b := (11/16:ℝ)^l * (99/128)^(a-l)
  have pos (j : ℕ) : 0 ≤ F j := by
    unfold F
    split
    · exact (wt_pos (by norm_num) _ _).le
    · exact le_rfl
  have hD : D ⊆ (range n).powerset := fun x hx => mem_powerset.mpr (hd x hx)
  have hs : (∑ x ∈ D, F x.card) ≤ ∑ j ∈ range a, term n j := by
    refine (sum_le_sum_of_subset_of_nonneg hD (fun x _ _ => pos x.card)).trans ?_
    rw [sum_powerset_apply_card,card_range]
    have e : (∑ j ∈ range (n+1), n.choose j • F j) =
        ∑ j ∈ range a, n.choose j • F j := by
      symm
      apply sum_subset (range_mono (by omega))
      intro j _ hj
      rw [mem_range] at hj
      simp [F,hj]
    rw [e]
    exact le_of_eq (sum_congr rfl (fun j hj => by
      rw [nsmul_eq_mul,show F j = wt (11/4) n j from by simp [F,mem_range.mp hj]]
      have : j < a := mem_range.mp hj
      exact term_eq (by omega)))
  have main : mass (11/4) n D ≤ (∑ x ∈ D, F x.card) + b * mass 4 n D := by
    unfold mass
    rw [mul_sum,← sum_add_distrib]
    apply sum_le_sum
    intro x _
    unfold F
    split
    · exact le_add_of_nonneg_right (mul_nonneg (by unfold b; positivity)
        (wt_pos (by norm_num) _ _).le)
    · rename_i hx
      rw [zero_add,flat_four (by omega : (n+1)/4 ≤ x.card),← hl]
      exact (wt_anti (by norm_num : (0:ℝ)<11/4) n (le_of_not_gt hx)).trans
        (between_ratio (by omega) (by omega) (by omega))
  have u := terms_sum (by omega : 32*a ≤ 9*(n+1))
  have v := cutoff_term n a ha
  change _ ≤ 2 * (11/4*(55/64:ℝ))^a + b * mass 4 n D
  linarith only [hs,main,u,v]

lemma large_peak_const :
    (50:ℝ)^50 / (Nat.factorial 50:ℝ) ≤ (1/16:ℝ) * Real.exp 50 := by
  have e := peak_const (by norm_num : (0:ℝ) ≤ 1/16) 50 (by norm_num [Nat.factorial])
  norm_num [Nat.factorial] at e ⊢
  exact e

lemma grow_exp (n : ℕ) :
    Real.exp (rate (11/4) n)^1056 ≤ ((2719/1000:ℝ)^384)^(n+1) := by
  have c : (1056:ℕ)*rate (11/4) n = (↑(n+1:ℕ):ℝ)*((384:ℕ)*1) := by
    unfold rate
    push_cast
    ring
  rw [← Real.exp_nat_mul,c, Real.exp_nat_mul,Real.exp_nat_mul]
  exact pow_le_pow_left₀ (by positivity) (pow_le_pow_left₀ (Real.exp_pos _).le
    (by linarith [Real.exp_one_lt_d9]) _) _

lemma by_power {n K : ℕ} {x y z : ℝ} (hx : 0 ≤ x) (hz : 0 ≤ z)
    (h0 : Real.exp (rate (11/4) n)^K ≤ z^(n+1))
    (hb : z * y < 2^K) (hy : 0 ≤ y) (hg : x^K ≤ y^(n+1)) :
    Real.exp (rate (11/4) n) * x < (2:ℝ)^(n+1) := by
  have hn : (Real.exp (rate (11/4) n) * x)^K < ((2:ℝ)^(n+1))^K := by
    rw [mul_pow,← pow_mul (2:ℝ),Nat.mul_comm _ K,pow_mul]
    refine (mul_le_mul h0 hg (by positivity) (by positivity)).trans_lt ?_
    rw [← mul_pow]
    exact pow_lt_pow_left₀ hb (by positivity) (by omega)
  exact lt_of_not_ge (fun e => hn.not_ge (pow_le_pow_left₀ (by positivity) e _))

lemma product_compare {x y : ℝ} {a b i j K N : ℕ} (hx : 0 ≤ x) (hy : 0 ≤ y)
    (h1 : x^(a*K) ≤ x^(i*N)) (h2 : y^(b*K) ≤ y^(j*N)) :
    (x^a * y^b)^K ≤ (x^i * y^j)^N := by
  rw [mul_pow, mul_pow _ _ N,← pow_mul,← pow_mul,← pow_mul,← pow_mul]
  exact mul_le_mul h1 h2 (by positivity) (by positivity)

lemma first_part {n d a : ℕ} (hd : 12*d ≤ n+1) (ha : 32*a ≤ 9*(n+1)) :
    Real.exp (rate (11/4) n) * ((11/4:ℝ)^d * (11/4*(55/64))^a) < 2^(n+1) := by
  refine by_power (K:=1056) (n:=n) (z:=(2719/1000:ℝ)^384)
    (y:=(11/4:ℝ)^88 * (11/4*(55/64))^297) (by positivity) (by positivity)
    (grow_exp n) ?_ (by positivity) ?_
  · rw [show 384=192*2 by decide,show 297=99*3 by decide,show 1056=132*8 by decide,
        pow_mul,pow_mul _ 99,pow_mul _ 132]
    norm_num
  exact product_compare (K:=1056) (N:=n+1) (a:=d) (b:=a) (i:=88) (j:=297) (x:=11/4) (y:=11/4*(55/64)) (by norm_num) (by norm_num) (pow_le_pow_right₀ (by norm_num) (by omega))
    (pow_le_pow_right₀ (by norm_num) (by omega))

lemma second_part {n t b : ℕ} (ht : 3*t ≤ n+1) (hb : n+1 ≤ 32*b) :
    Real.exp (rate (11/4) n) * ((11/4:ℝ)^t * (99/128)^b) < 2^(n+1) := by
  refine by_power (K:=1056) (n:=n) (z:=(2719/1000:ℝ)^384)
    (y:=(11/4:ℝ)^352 * (99/128)^33) (by positivity) (by positivity)
    (grow_exp n) ?_ (by positivity) ?_
  · rw [show 384=192*2 by decide,show 352=176*2 by decide,show 1056=132*8 by decide,
        pow_mul,pow_mul _ 176,pow_mul _ 132]
    norm_num
  exact product_compare (K:=1056) (N:=n+1) (a:=t) (b:=b) (i:=352) (j:=33) (x:=11/4) (y:=99/128) (by norm_num) (by norm_num) (pow_le_pow_right₀ (by norm_num) (by omega))
    (pow_le_pow_of_le_one (by norm_num) (by norm_num) (by omega))

lemma price_ratio {d l t : ℕ} (hd : d ≤ t) (he : t ≤ d+l+1) :
    ((11/4:ℝ)^d)*((11/16)^l * 4^(t-d)) ≤ (16/11)*(11/4)^t := by
  let R : ℝ := 11/4
  have a : (11/16:ℝ)^l * 4^(t-d) ≤ (11/16)^(t-d) * (16/11) * 4^(t-d) := by
    apply mul_le_mul_of_nonneg_right _ (by positivity)
    have h := pow_le_pow_of_le_one (by norm_num : (0:ℝ) ≤ 11/16)
      (by norm_num : (11/16:ℝ) ≤ 1) (by omega : t-d ≤ l+1)
    rw [pow_succ] at h
    linarith
  refine (mul_le_mul_of_nonneg_left a (by positivity : (0:ℝ) ≤ (11/4)^d)).trans ?_
  have e : (11/16:ℝ)^(t-d) * 4^(t-d) = R^(t-d) := by
    rw [← mul_pow]
    norm_num [R]
  calc
    _ = 16/11 * (R^d * ((11/16)^(t-d)*4^(t-d))) := by unfold R; ring
    _ ≤ _ := by rw [e,← pow_add,Nat.add_sub_of_le hd]

lemma second_cost {n t d l a : ℕ} (ht : t = n/3) (hd : d = (n+1)/12)
    (hl : l = (n+1)/4) (ha : a = 9*(n+1)/32) (hn : 137 ≤ n) :
    Real.exp (rate (11/4) n) *
      ((11/4:ℝ)^d * (((11/16)^l * (99/128)^(a-l)) * 4^(t-d))) < 2 * 2^(n+1) := by
  have g := price_ratio (by omega : d ≤ t) (by omega : t ≤ d+l+1)
  have u := second_part (by omega : 3*t ≤ n+1) (by omega : n+1 ≤ 32*(a-l+1))
  have v := mul_le_mul_of_nonneg_left g (by positivity :
    (0:ℝ) ≤ Real.exp (rate (11/4) n) * (99/128)^(a-l))
  rw [pow_succ (99/128:ℝ)] at u
  have p : 0 < (2:ℝ)^(n+1) := by positivity
  linarith only [u,v,p]

lemma final_phase {n s d t : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (hd : d+1 ≤ t) (hb : (positions n s t).card ≤ 2) :
    mass 4 n (masks n s (1+d)) ≤ (4:ℝ)^(t-d) := by
  obtain ⟨j,hj⟩ := Nat.exists_eq_add_of_le (by omega : 1+d ≤ t)
  subst t
  have u := iterate_mass (by norm_num : (1:ℝ)<4) hn hs j (1+d)
  have v : mass 4 n (masks n s (1+d+j)) ≤ 2 := by
    refine (mass_upper (by norm_num) n _).trans ?_
    rw [masks_size]
    exact_mod_cast hb
  have b := mul_le_mul_of_nonneg_left v (by positivity : (0:ℝ) ≤ 4^j)
  rw [show 1+d+j-d=j+1 by omega,pow_succ]
  linarith only [u,b,show 0<(4:ℝ)^j by positivity]

theorem large_third {n s t : ℕ} (hn : 137 ≤ n) (hs : c s = 2^n-1)
    (hb : (positions n s t).card ≤ 2) : n < 3*t := by
  by_contra! h
  let N := n+1
  let d := N/12
  let l := N/4
  let a := 9*N/32
  let D := masks n s (1+d)
  let R : ℝ := 11/4
  let E := Real.exp (rate R n)
  let B := (11/16:ℝ)^l * (99/128)^(a-l)
  have h1 : 1 ≤ n := by omega
  have hn' : 138 ≤ N := by omega
  have hr : 0 < R := by norm_num [R]
  have epos : 0 < E := Real.exp_pos _
  have p : (↑(50:ℕ):ℝ) ≤ rate R n := by
    unfold rate R
    have b : (137:ℝ) ≤ n := by exact_mod_cast hn
    norm_num
    linarith
  have start := peak_start (A:=1/16) hr h1 hs (by decide : 0<50) p (by simpa only [Nat.cast_ofNat] using large_peak_const)
  have iter : mass R n (masks n s 1) ≤ R^d * (mass R n D + 1/(R-1)) :=
    (le_add_of_nonneg_right (by norm_num [R])).trans (iterate_mass (by norm_num [R]) h1 hs d 1)
  have hD : ∀ x ∈ D, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (mem_pos.mp hi).2.1)
  have sw := switch_mass n hD (rfl : l = (n+1)/4) (rfl : a = 9*(n+1)/32)
  have sub : positions n s (n/3) ⊆ positions n s t := by
    intro i hi
    obtain ⟨is,il,ib⟩ := mem_pos.mp hi
    exact mem_pos.mpr ⟨is,il,by omega⟩
  have tail : mass 4 n D ≤ (4:ℝ)^(n/3-d) :=
    final_phase h1 hs (by omega) ((card_le_card sub).trans hb)
  have comb : mass R n (masks n s 1) ≤
      R^d * (2 * (R * (55/64))^a + B * 4^(n/3-d)) := by
    exact iter.trans (mul_le_mul_of_nonneg_left (sw.trans
      (add_le_add_right (mul_le_mul_of_nonneg_left tail (by positivity)) _)) (by positivity))
  have p1 : E * (R^d * (R * (55/64))^a) < (2:ℝ)^N :=
    first_part (by omega) (by omega)
  have p2 : E * (R^d * (B * 4^(n/3-d))) < (2:ℝ) * 2^N :=
    second_cost rfl rfl rfl rfl hn
  have u := mul_le_mul_of_nonneg_left comb epos.le
  have et : (2:ℝ)^N = 2^n * 2 := pow_succ _ _
  change (2:ℝ)^n ≤ 2 * mass R n (masks n s 1) * (1/16 * E) at start
  linarith only [start,u,p1,p2,et]

theorem third_bound {n s t : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1)
    (ht : 1 ≤ t) (hb : (positions n s t).card ≤ 2) : n < 3*t := by
  by_cases h : n ≤ 136
  · exact small_third hn hs ht hb h
  · exact large_third (by omega) hs hb

theorem successor_third {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    n < 3*(c (s+1)/2^n) := by
  have pos : 1 ≤ c (s+1) / 2^n := by
    by_contra! h
    have e := top_mult hs (step s).1.2
    rw [Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ h),zero_mul] at e
    exact fresh (Nat.zero_le s) (c0.trans e.symm)
  by_cases h : n = 1
  · omega
  · exact third_bound (by omega) hs pos ((last_size hs).trans (by decide))

theorem predecessor_third {n s : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) :
    n < 3*(c (s-1)/2^n) := by
  have pos : 1 ≤ c (s-1) / 2^n := by
    have hn4 : 4 ≤ 2^n := Nat.pow_le_pow_right (by decide : 0<2) hn
    have hs2 : 2 ≤ s := by
      by_contra! h
      have : s=0 ∨ s=1 := by omega
      rcases this with e|e <;> rw [e] at hs <;> simp at hs <;> omega
    have d := (step (s-1)).1.2
    rw [show s-1+1=s by omega, Nat.and_comm] at d
    by_contra! h
    have e := top_mult hs d
    rw [Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ h), zero_mul] at e
    have := injective (e.trans c0.symm)
    omega
  exact third_bound hn hs pos (previous_size hn hs)

#check successor_third
#print axioms successor_third
#check predecessor_third
#print axioms predecessor_third

/-- Keeping the block of a compatible source and filling all its available
low bits produces the greatest compatible member of that block. -/
def roof (n x y : ℕ) := 2^n*(x/2^n) + opp n (y%2^n)

lemma roof_properties {x y : ℕ} (n : ℕ) (h : x &&& y = 0) :
    x &&& roof n x y = x ∧ roof n x y &&& y = 0 ∧
      roof n x y / 2^n = x / 2^n ∧ roof n x y % 2^n = opp n (y%2^n) := by
  have hp : 0 < 2^n := by positivity
  have hy := Nat.mod_lt y hp
  have hx := Nat.mod_lt x hp
  have hxy : x &&& (y%2^n) = 0 := by
    rw [← Nat.and_two_pow_sub_one_eq_mod,← Nat.and_assoc,h,Nat.zero_and]
  have e : (2^n*(x/2^n)) &&& x = 2^n*(x/2^n) := by
    have w : x = 2^n*(x/2^n) ||| (x%2^n) := by
      rw [← Nat.two_pow_add_eq_or_of_lt hx,Nat.div_add_mod]
    conv_lhs => rhs; rw [w]
    apply Nat.eq_of_testBit_eq
    intro i
    rw [Nat.testBit_and,Nat.testBit_or]
    cases (2^n*(x/2^n)).testBit i <;> simp
  have d : (2^n*(x/2^n)) &&& y = 0 := by
    rw [← e,Nat.and_assoc,h,Nat.and_zero]
  have other : opp n (y%2^n) &&& y = 0 :=
    disjoint_residue (opp_lt hy) (opp_opp n (y%2^n)).symm
  refine ⟨high_subset hy hxy,?_,?_,column_mod hy _⟩
  · unfold roof
    rw [Nat.two_pow_add_eq_or_of_lt (opp_lt hy),Nat.and_or_distrib_right,d,other]
    simp
  · unfold roof
    rw [Nat.mul_add_div hp,Nat.div_eq_of_lt (opp_lt hy),Nat.add_zero]

lemma roof_covered {i n : ℕ} (h : c i / 2^n < c (i+2) / 2^n) :
    c i % 2^n = opp n (c (i+1)%2^n) := by
  have d : c i &&& c (i+1) = 0 := (Nat.and_comm _ _).trans (step i).1.2
  obtain ⟨u,v,w,e⟩ := roof_properties n d
  have a : roof n (c i) (c (i+1)) < c (i+2) := by
    by_contra! hn
    exact h.not_ge (w ▸ Nat.div_le_div_right hn)
  obtain ⟨j,hj,hv⟩ := before (i:=i+1) v a
  have le : i ≤ j := submask (by rw [hv]; exact u)
  have ne : j ≠ i+1 := by
    intro eq
    rw [eq] at hv
    rw [← hv, Nat.and_self] at v
    have := injective (v.trans c0.symm)
    omega
  rw [show j=i by omega] at hv
  exact (congrArg (fun x => x % 2^n) hv).trans e

/-- Along either parity of the sequence, a rise over a block boundary
occurs exactly when there is a numerical rise and the intervening edge
filled every low bit. This covers arbitrary sources in high excursions. -/
theorem rise_iff (i n : ℕ) :
    c i / 2^n < c (i+2) / 2^n ↔
      c i < c (i+2) ∧ c i % 2^n = opp n (c (i+1)%2^n) := by
  constructor
  · intro h
    exact ⟨lt_of_not_ge (fun e => h.not_ge (Nat.div_le_div_right e)),roof_covered h⟩
  · rintro ⟨lt,h⟩
    have d : (c (i+2)%2^n) &&& (c (i+1)%2^n) = 0 := by
      rw [← Nat.and_mod_two_pow,(step (i+1)).1.2,Nat.zero_mod]
    have u := subset_opp (Nat.mod_lt _ (show 0<2^n by positivity)) d
    rw [← h] at u
    have r : c (i+2)%2^n ≤ c i%2^n := u ▸ Nat.and_le_right
    by_contra! bad
    have w := Nat.mul_le_mul_left (2^n) bad
    exact lt.not_ge (by
      calc
        c (i+2) = 2^n*(c (i+2)/2^n) + c (i+2)%2^n := (Nat.div_add_mod _ _).symm
        _ ≤ 2^n*(c i/2^n) + c i%2^n := Nat.add_le_add w r
        _ = _ := Nat.div_add_mod _ _)

#check rise_iff
#print axioms rise_iff

/-- The two neighbour quotients are distinct, including at width one. -/
lemma neighbours_ne {n s : ℕ} (hs : c s = 2^n-1) :
    c (s-1)/2^n ≠ c (s+1)/2^n := by
  have h1 : c (s-1) &&& c s = 0 := by
    cases s with
    | zero => simp
    | succ s => exact (Nat.and_comm _ _).trans (step s).1.2
  intro h
  have e := top_mult hs h1
  rw [h, ← top_mult hs (step s).1.2] at e
  have := injective e
  omega

/-- Both quotients reach k iff every earlier multiple goes to a
    proper submask of the Mersenne term. -/
theorem strict_column_iff {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (k : ℕ) :
    k ≤ min (c (s-1)/2^n) (c (s+1)/2^n) ↔
      ∀ q < k, ∃ j, c j = 2^n*q ∧ c (j+1) < 2^n-1 := by
  have pos : 1 ≤ s := by
    by_contra! bad
    have : s = 0 := by omega
    have := Nat.pow_le_pow_right (by decide : 0 < 2) hn
    simp only [pow_one] at this
    simp only [show s=0 by omega, c0] at hs
    omega
  have prev : c (s-1) = 2^n*(c (s-1)/2^n) := by
    rw [mul_comm]
    apply top_mult hs
    have e := (step (s-1)).1.2
    rw [show s-1+1=s by omega, Nat.and_comm] at e
    exact e
  rw [le_min_iff, mersenne_column hn hs]
  constructor
  · rintro ⟨h,h'⟩ q hq
    obtain ⟨j,e,r⟩ := h' q hq
    refine ⟨j,e,?_⟩
    by_contra! bad
    have eq : j+1=s := injective (by omega)
    rw [show j=s-1 by omega, prev] at e
    have ne := Nat.eq_of_mul_eq_mul_left (show 0<2^n by positivity) e
    omega
  · intro hall
    refine ⟨?_,?_⟩
    · by_contra! bad
      obtain ⟨j,e,r⟩ := hall _ bad
      have uj := injective (e.trans prev.symm)
      rw [uj,show s-1+1=s by omega,hs] at r
      omega
    · intro q hq
      obtain ⟨j,e,r⟩ := hall q hq
      exact ⟨j,e,by omega⟩

/-- Cut at the last occurrence t of any proper low word.
    This avoids analysing the final excursion. -/
theorem last_proper_iff {n s t : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (ht : c t < 2^n-1) (last : ∀ i, c i < 2^n-1 → i ≤ t) (k : ℕ) :
    k ≤ min (c (s-1)/2^n) (c (s+1)/2^n) ↔
      ∀ q < k, ∃ j < t, c j = 2^n*q := by
  rw [strict_column_iff hn hs]
  constructor
  · intro h q hq
    obtain ⟨j,e,r⟩ := h q hq
    exact ⟨j,last _ r,e⟩
  · intro h q hq
    obtain ⟨j,hj,e⟩ := h q hq
    have av : Available j (c t) := by
      refine ⟨fun l hl he => (hl.trans_lt hj).ne (injective he),?_⟩
      rw [low_compat (by omega : c t < 2^n), e, Nat.mul_mod_right, Nat.and_zero]
    exact ⟨j,e,lt_of_le_of_lt ((step j).2 av) ht⟩

theorem sufficient_cut {n s t : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (ht : c t < 2^n-1)
    (cut : ∀ q < n-1, ∃ j < t, c j = 2^n*q) :
    n ≤ max (c (s-1)/2^n) (c (s+1)/2^n) := by
  have h := (strict_column_iff hn hs (n-1)).mpr (by
    intro q hq
    obtain ⟨j,hj,e⟩ := cut q hq
    have av : Available j (c t) := by
      refine ⟨fun l hl he => (hl.trans_lt hj).ne (injective he),?_⟩
      rw [low_compat (by omega : c t < 2^n), e, Nat.mul_mod_right, Nat.and_zero]
    exact ⟨j,e,lt_of_le_of_lt ((step j).2 av) ht⟩)
  have := neighbours_ne hs
  omega

#check strict_column_iff
#print axioms strict_column_iff
#check last_proper_iff
#print axioms last_proper_iff
#check sufficient_cut
#print axioms sufficient_cut

open Finset Real

/-- Counting the coordinates in all the code words. Each closed word
has all its immediate predecessors in D. We allow every member of D
as a second kind of word, with a new coordinate set. -/
lemma rank_budget {C D : Finset (Finset ℕ)} {n : ℕ}
    (hC : ∀ x ∈ C, x ⊆ range n) (hD : ∀ x ∈ D, x ⊆ range n)
    (h : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) :
    (∑ x ∈ C, x.card) + (∑ y ∈ D, (y.card+1)) ≤ D.card*(n+1) := by
  classical
  have f (x : Finset ℕ) (hx : x ∈ C) :
      (D.filter (fun y => y ⋖ x)).card = x.card := by
    rw [← erasures x]
    congr 1
    ext y
    rw [mem_filter, mem_image]
    exact ⟨fun z => covBy_iff_exists_erase.mp z.2, fun z =>
      ⟨h x hx _ (covBy_iff_exists_erase.mpr z),covBy_iff_exists_erase.mpr z⟩⟩
  have g (y : Finset ℕ) (hy : y ∈ D) :
      (C.filter (fun x => y ⋖ x)).card + (y.card+1) ≤ n+1 := by
    have sub : C.filter (fun x => y ⋖ x) ⊆ insertions n y := by
      intro x hx
      obtain ⟨xc,yx⟩ := mem_filter.mp hx
      obtain ⟨b,hb,rfl⟩ := covBy_iff_exists_insert.mp yx
      exact mem_image.mpr ⟨b,mem_sdiff.mpr
        ⟨hC _ xc (mem_insert_self _ _),hb⟩,rfl⟩
    have a := (card_le_card sub).trans (insertions_size (hD y hy)).le
    have t := card_le_card (hD y hy)
    rw [card_range] at t
    omega
  have aux : (∑ x ∈ C, x.card) =
      ∑ y ∈ D, (C.filter (fun x => y ⋖ x)).card := by
    calc
      _ = ∑ x ∈ C, (D.filter (fun y => y ⋖ x)).card :=
        sum_congr rfl (fun x hx => (f x hx).symm)
      _ = _ := by
        simp only [card_filter]
        rw [sum_comm]
  rw [aux, ← sum_add_distrib]
  exact (sum_le_sum g).trans (by simp)

lemma expo_cube {C : Finset (Finset ℕ)} {n : ℕ}
    (hC : ∀ x ∈ C, x ⊆ range n) (a : ℝ) :
    (∑ x ∈ C, exp (-a) ^ x.card) ≤ (1 + exp (-a))^n := by
  have h := Finset.prod_one_add (f := fun _ : ℕ => exp (-a)) (range n)
  simp only [prod_const, card_range] at h
  rw [h]
  exact sum_le_sum_of_subset_of_nonneg (fun x hx => mem_powerset.mpr (hC x hx))
    (fun _ _ _ => by positivity)

lemma expo_affine {C : Finset (Finset ℕ)} {n : ℕ}
    (hC : ∀ x ∈ C, x ⊆ range n) (a z : ℝ) (b : ℕ) :
    C.card * (z+1) - a * (∑ x ∈ C, ((x.card+b : ℕ) : ℝ)) ≤
      exp z * exp (-a)^b * (1+exp (-a))^n := by
  refine le_trans ?_ (mul_le_mul_of_nonneg_left (expo_cube hC a)
    (by positivity : 0 ≤ exp z * exp (-a)^b))
  have const : (C.card:ℝ)*(z+1) = ∑ _ ∈ C, (z+1) := by rw [sum_const,nsmul_eq_mul]
  rw [const, mul_sum, ← sum_sub_distrib, mul_sum]
  refine sum_le_sum fun x _ => ?_
  have e := Real.add_one_le_exp (z + (↑(x.card+b : ℕ) : ℝ)*(-a))
  rw [exp_add, exp_nat_mul, add_comm x.card b, pow_add, ← mul_assoc] at e
  push_cast at e ⊢
  linarith

/-- Numerical properties needed for the uniform entropy bound.
    The initial layer can contain more than half of an arbitrary cube. -/
structure Growth (n : ℕ) where
  count : ℕ → ℕ
  anti : Antitone count
  start : 2^n ≤ count 1 + count 1
  cap : count 1 ≤ 2^n
  layer : ∀ q, ∃ (C D : Finset (Finset ℕ)) (e : ℕ),
      (∀ x ∈ C, x ⊆ range n) ∧ (∀ x ∈ D, x ⊆ range n) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      count q ≤ C.card + D.card + 2*e ∧ D.card + e = count (q+1) ∧
      (e = 0 ∨ 2 * count q ≤ 2^n)

noncomputable def initialGrowth {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) : Growth n where
  count q := (positions n s q).card
  anti := by
    intro a b h
    apply card_le_card
    intro i hi
    obtain ⟨u,v,w⟩ := mem_pos.mp hi
    exact mem_pos.mpr ⟨u,v,h.trans w⟩
  start := (one_size hn hs).symm.le
  cap := by have := one_size hn hs; omega
  layer q := by
    obtain ⟨C,D,hc,hd,cl,ct,sz⟩ := rank_data hn hs q
    exact ⟨C,D,0,hc,hd,cl,by simpa using ct,sz,Or.inl rfl⟩

lemma Growth.rank {n : ℕ} (s : Growth n) (q k : ℕ) (hk : 2*k+1 ≤ n) :
    s.count q * (k+1) + (ball n k).card * (n-k) ≤
    s.count (q+1) * ((n-k)+(k+1)) + (ball n (k+1)).card * (k+1) := by
  obtain ⟨C,D,e,hc,hd,closed,count,sizes,_⟩ := s.layer q
  have key := rank_compare hc hd closed k
  have bound := Nat.mul_le_mul_right (k+1) count
  rw [Nat.add_mul,Nat.add_mul,Nat.mul_comm 2 e,Nat.mul_assoc] at bound
  have slack := Nat.mul_le_mul_left e (show 2*(k+1) ≤ n-k+(k+1) by omega)
  rw [← sizes, Nat.add_mul, Nat.mul_add D.card (n-k) (k+1)]
  omega

lemma half_charge {n : ℕ} {a w : ℝ} (hw : 0 < w) (h : 2*w ≤ 2^n) :
    2*(Real.log w - (n+1:ℝ)*Real.log (1+exp (-a)) + 1) ≤ a*(n+1:ℝ) := by
  have z := Real.add_one_le_exp (-Real.log 2)
  rw [Real.exp_neg,Real.exp_log (by norm_num : (0:ℝ)<2)] at z
  have u := Real.log_le_log (by positivity) h
  rw [Real.log_mul (by norm_num) hw.ne',Real.log_pow] at u
  have l : 2 * exp (-a/2) ≤ 1+exp (-a) := by
    have m : exp (-a/2)^2 = exp (-a) := by
      rw [sq,← Real.exp_add,show -a/2 + -a/2 = -a by ring]
    nlinarith [sq_nonneg (exp (-a/2) - 1)]
  have b := Real.log_le_log (by positivity) l
  rw [Real.log_mul (by norm_num) (by positivity),Real.log_exp] at b
  linarith only [z,u,mul_le_mul_of_nonneg_left b (show 0 ≤ (n+1:ℝ) by positivity)]

/-- Dual entropy inequality for one greedy layer. The parameter a can be
    chosen separately at every quotient threshold. -/
theorem Growth.entropy_step {n : ℕ} (s : Growth n)
    (q : ℕ) {a : ℝ} (ha : 0 ≤ a) :
    let w : ℝ := s.count q
    let v : ℝ := s.count (q+1)
    w * (Real.log w - (n+1:ℝ)*Real.log (1+exp (-a))) ≤ a*(n+1:ℝ)*v := by
  obtain ⟨C,D,e,hC,hD,closed,count,sizes,cap⟩ := s.layer q
  let w : ℝ := s.count q
  let v : ℝ := s.count (q+1)
  let z := Real.log w - (n+1:ℝ)*Real.log (1+exp (-a))
  change w*z ≤ a*(n+1:ℝ)*v
  have hw : 0 ≤ w := by unfold w; positivity
  have hv : 0 ≤ v := by unfold v; positivity
  by_cases hz : z ≤ 0
  · exact (mul_nonpos_of_nonneg_of_nonpos hw hz).trans (by positivity)
  by_cases hw0 : w=0
  · rw [hw0,zero_mul]; positivity
  have top : exp z * (1+exp (-a))^(n+1) = w := by
    unfold z
    rw [exp_sub,exp_log (lt_of_le_of_ne hw (Ne.symm hw0))]
    have h : exp ((n+1:ℝ)*Real.log (1+exp (-a))) = (1+exp (-a))^(n+1) := by
      rw [← Nat.cast_add_one, exp_nat_mul,exp_log (by positivity)]
    rw [h,div_mul_cancel₀ _ (by positivity)]
  have small : w*(z+1) ≤ ((C.card:ℝ)+D.card+2*e)*(z+1) := by
    apply mul_le_mul_of_nonneg_right _ (by linarith)
    unfold w
    exact_mod_cast count
  have slack : (e:ℝ)*(2*(z+1)) ≤ (e:ℝ)*(a*(n+1:ℝ)) := by
    rcases cap with rfl|cap
    · simp
    apply mul_le_mul_of_nonneg_left _ (by positivity)
    exact half_charge (lt_of_le_of_ne hw (Ne.symm hw0)) (by unfold w; exact_mod_cast cap)
  have total : (∑ x ∈ C, (x.card:ℝ)) + (∑ y ∈ D, ((y.card:ℝ)+1)) ≤ (D.card:ℝ)*(n+1:ℝ) := by
    exact_mod_cast rank_budget hC hD closed
  have c := expo_affine hC a z 0
  have d := expo_affine hD a z 1
  simp only [Nat.add_zero, Nat.cast_add, Nat.cast_one, pow_zero, pow_one, mul_one] at c d
  rw [pow_succ] at top
  unfold v
  rw [← sizes,Nat.cast_add]
  linarith only [small,slack,c,d,top,mul_le_mul_of_nonneg_left total ha]

theorem entropy_step {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (q : ℕ) {a : ℝ} (ha : 0 ≤ a) :
    let w : ℝ := (positions n s q).card
    let v : ℝ := (positions n s (q+1)).card
    w * (Real.log w - (n+1:ℝ)*Real.log (1+exp (-a))) ≤ a*(n+1:ℝ)*v :=
  (initialGrowth hn hs).entropy_step q ha

#check entropy_step
#print axioms entropy_step

/-- An integer upper bound propagated backwards through the ranks.
    a is |ball n k|, b is n choose k. We may skip a rank without
    using a quotient step. Fuel bounds the reduction in the kernel. -/
def certLoop (n : ℕ) : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → Bool
  | 0, _, _, _, _, _ => false
  | fuel+1, k, a, b, v, r =>
    if r = 0 then decide (2*v < 2^n) else
    if n < 2*k+1 then false else
    if a+b < v then certLoop n fuel (k+1) (a+b) (b*(n-k)/(k+1)) v r
    else certLoop n fuel (k+1) (a+b) (b*(n-k)/(k+1))
      ((v*(n+1)+(a+b)*(k+1)-a*(n-k))/(k+1)) (r-1)

def depth (n : ℕ) := if n < 800 then 71*n/200 else 7*n/20

def cert (n : ℕ) := certLoop n (n+2) 1 1 n 2 (depth n-1)

def certRange (lo : ℕ) : ℕ → Bool
  | 0 => true
  | len+1 => cert (lo+len) && certRange lo len

lemma ball_card_succ (n k : ℕ) :
    (ball n (k+1)).card = (ball n k).card + n.choose k := by
  have e : ball n (k+1) = ball n k ∪ powersetCard k (range n) := by
    ext x
    rw [mem_union,in_ball,in_ball,mem_powersetCard]
    constructor
    · rintro ⟨h,l⟩
      by_cases g : x.card=k
      · exact Or.inr ⟨h,g⟩
      · exact Or.inl ⟨h,by omega⟩
    · rintro (⟨h,l⟩|⟨h,l⟩) <;> exact ⟨h,by omega⟩
  have h : Disjoint (ball n k) (powersetCard k (range n)) := by
    apply disjoint_left.mpr
    intro x h g
    exact (in_ball.mp h).2.ne (mem_powersetCard.mp g).2
  rw [e,card_union_of_disjoint h,card_powersetCard,card_range]

lemma certLoop_bound {n : ℕ} (s : Growth n)
    (fuel k a b v r : ℕ)
    (ha : a = (ball n k).card) (hb : b = n.choose k)
    (h : certLoop n fuel k a b v r = true) :
    v < s.count (r+1) := by
  induction fuel generalizing k a b v r with
  | zero => simp [certLoop] at h
  | succ f ih =>
    rw [certLoop] at h
    split at h
    · rename_i hr
      subst r
      simp only [decide_eq_true_eq] at h
      have e := s.start
      change v < s.count 1
      omega
    split at h
    · contradiction
    rename_i hk
    have aa : a+b = (ball n (k+1)).card := by rw [ball_card_succ,ha,hb]
    have bb : b*(n-k)/(k+1) = n.choose (k+1) := by
      rw [hb,← Nat.choose_succ_right_eq,Nat.mul_div_cancel _ (by omega)]
    split at h
    · exact ih _ _ _ _ _ aa bb h
    · have step := ih _ _ _ _ _ aa bb h
      have rpos : 0 < r := by omega
      rw [Nat.sub_add_cancel rpos] at step
      have lt := (Nat.div_lt_iff_lt_mul (show 0 < k+1 by omega)).mp step
      have u := s.rank r k (by omega)
      rw [← ha,← aa,show n-k+(k+1)=n+1 by omega] at u
      by_contra! bad
      have k1 := Nat.mul_le_mul_right (n+1) bad
      omega

lemma cert_applies {n t : ℕ} (s : Growth n)
    (ht : s.count t ≤ 2) (h : cert n = true) : 7*n < 20*t := by
  have a : (ball n 1).card = 1 := by
    rw [show 1=0+1 by rfl,ball_card_succ]
    simp [ball]
  have e := certLoop_bound s (n+2) 1 1 n 2 (depth n-1)
    a.symm (by simp) h
  by_contra! bad
  have l : 7*n/20 ≤ depth n := by unfold depth; split <;> omega
  exact e.not_ge ((s.anti (show t ≤ depth n-1+1 by omega)).trans ht)

lemma certRange_spec {lo len : ℕ} (h : certRange lo len = true)
    {n : ℕ} (hl : lo ≤ n) (hu : n < lo+len) : cert n = true := by
  induction len with
  | zero => omega
  | succ k ih =>
    rw [certRange, Bool.and_eq_true] at h
    by_cases e : n=lo+k
    · rw [e]; exact h.1
    exact ih h.2 (by omega)

/-- A local lower bound on the number of quotient steps. The parameter
    is the inverse entropy of the logarithmic size. -/
def Arc (l u h : ℝ) : Prop :=
  ∃ F : ℝ → ℝ, F l = 0 ∧ F u = h ∧
    ∀ x y, l ≤ x → x < y → y ≤ u →
      F x ≤ F y ∧ (-log y) * (F y - F x) ≤ binEntropy y - binEntropy x

lemma arc_append {l m u h k : ℝ} (hl : 0 ≤ l) (hm : l < m) (hu : m < u)
    (left : Arc l m h) (right : Arc m u k) : Arc l u (h+k) := by
  classical
  obtain ⟨F,a,b,f⟩ := left
  obtain ⟨G,c,d,g⟩ := right
  let H := fun x => if x ≤ m then F x else h + G x
  have left' (x) (hx : x ≤ m) : H x = F x := by simp [H,hx]
  have right' (x) (hx : m ≤ x) : H x = h + G x := by
    rcases hx.eq_or_lt with rfl|e
    · rw [left' _ le_rfl,b,c,add_zero]
    · simp [H,e.not_ge]
  refine ⟨H,(left' _ hm.le).trans a,by rw [right' _ hu.le,d],?_⟩
  intro x y hx lt hy
  by_cases lo : y ≤ m
  · rw [left' _ (lt.le.trans lo),left' _ lo]
    exact f x y hx lt lo
  by_cases hi : m ≤ x
  · rw [right' _ hi,right' _ (hi.trans lt.le),add_sub_add_left_eq_sub]
    exact ⟨add_le_add_right (g x y hi lt hy).1 _,(g x y hi lt hy).2⟩
  rw [left' _ (le_of_not_ge hi),right' _ (le_of_not_ge lo)]
  obtain ⟨l1,l2⟩ := f x m hx (lt_of_not_ge hi) le_rfl
  obtain ⟨r1,r2⟩ := g m y le_rfl (lt_of_not_ge lo) hy
  rw [b] at l1 l2
  rw [c] at r1 r2
  have p := Real.log_le_log (hl.trans_lt hm) (le_of_not_ge lo)
  have e := mul_le_mul_of_nonneg_right (neg_le_neg p) (sub_nonneg.mpr l1)
  constructor <;> linarith

def Gap (a b x : ℝ) : Prop :=
  (-log x)*(a-b*x) ≤ log (1-x) - log x

lemma gap_interp {l u x a b : ℝ} (hl : 0 ≤ l) (hu : u < 1) (lt : l < u)
    (ha : 1 ≤ a) (hb : 0 ≤ b) (hz : l=0 → a=1)
    (gl : Gap a b l) (gu : Gap a b u) (xl : l ≤ x) (xu : x ≤ u) :
    Gap a b x := by
  let p := (u-x)/(u-l)
  let q := (x-l)/(u-l)
  have pp : 0 ≤ p := div_nonneg (by linarith) (by linarith)
  have qp : 0 ≤ q := div_nonneg (by linarith) (by linarith)
  have unit : p+q=1 := by
    unfold p q
    rw [← add_div, div_eq_iff (by linarith : u-l ≠ 0)]
    ring
  have mix : p*l+q*u=x := by
    unfold p q
    field_simp
    ring
  have hm : p*(1-l)+q*(1-u)=1-x := by linarith
  have one := strictConcaveOn_log_Ioi.concaveOn.2
    (show 1-l ∈ Set.Ioi (0:ℝ) from show 0 < 1-l by linarith)
    (show 1-u ∈ Set.Ioi (0:ℝ) from show 0 < 1-u by linarith) pp qp unit
  have neg := concaveOn_negMulLog.2
    (show l ∈ Set.Ici (0:ℝ) from hl)
    (show u ∈ Set.Ici (0:ℝ) from hl.trans lt.le) pp qp unit
  have two : (a-1)*(p*log l+q*log u) ≤ (a-1)*log x := by
    rcases hl.eq_or_lt with e|e
    · simp [hz e.symm]
    have t := strictConcaveOn_log_Ioi.concaveOn.2
      (show l ∈ Set.Ioi (0:ℝ) from e)
      (show u ∈ Set.Ioi (0:ℝ) from e.trans lt) pp qp unit
    simp only [smul_eq_mul,mix] at t
    exact mul_le_mul_of_nonneg_left t (by linarith)
  simp only [smul_eq_mul,hm] at one
  simp only [smul_eq_mul,mix,negMulLog] at neg
  unfold Gap at gl gu ⊢
  linarith only [one,two,mul_le_mul_of_nonneg_left neg hb,
    mul_le_mul_of_nonneg_left gl pp,mul_le_mul_of_nonneg_left gu qp]

lemma arc_line {l u a b : ℝ} (hl : 0 ≤ l) (hu : u ≤ 2⁻¹) (lt : l < u)
    (ha : 1 ≤ a) (hb : 0 ≤ b) (hz : l=0 → a=1) (hu' : 0 ≤ a-b*u)
    (gl : Gap a b l) (gu : Gap a b u) :
    Arc l u ((u-l)*((a-b*l)+(a-b*u))/2) := by
  let F := fun x : ℝ => (x-l)*((a-b*l)+(a-b*x))/2
  have cont : Continuous F := by unfold F; fun_prop
  have der (x : ℝ) : HasDerivAt F (a-b*x) x := by
    have t := (((hasDerivAt_id' x).sub_const l).mul
      ((((hasDerivAt_id' x).const_mul b).const_sub a).const_add (a-b*l))).div_const 2
    convert t using 1
    ring
  refine ⟨F,by simp [F],rfl,?_⟩
  intro x y hx lt' hy
  have pos (z : ℝ) (hz : z ≤ u) : 0 ≤ a-b*z :=
    hu'.trans (sub_le_sub_left (mul_le_mul_of_nonneg_left hz hb) a)
  have inc : F x ≤ F y := by
    have m : MonotoneOn F (Set.Icc x y) := by
      apply monotoneOn_of_deriv_nonneg (convex_Icc x y) cont.continuousOn
      · exact fun z _ => (der z).differentiableAt.differentiableWithinAt
      · intro z hz
        rw [interior_Icc] at hz
        rw [(der z).deriv]
        exact pos z (hz.2.le.trans hy)
    exact m ⟨le_rfl,lt'.le⟩ ⟨lt'.le,le_rfl⟩ lt'.le
  let G := fun z : ℝ => binEntropy z - (-log y)*F z
  have dG (z : ℝ) (h : z ∈ interior (Set.Icc x y)) :
      HasDerivAt G (log (1-z)-log z-(-log y)*(a-b*z)) z := by
    rw [interior_Icc] at h
    have p := hl.trans_lt (hx.trans_lt h.1)
    have t : z < 1 := (h.2.trans_le hy).trans (by linarith)
    exact (hasDerivAt_binEntropy p.ne' t.ne).sub ((der z).const_mul _)
  have m : MonotoneOn G (Set.Icc x y) := by
    apply monotoneOn_of_deriv_nonneg (convex_Icc x y)
    · exact (binEntropy_continuous.sub (cont.const_mul _)).continuousOn
    · exact fun z hz => (dG z hz).differentiableAt.differentiableWithinAt
    intro z h
    rw [(dG z h).deriv]
    rw [interior_Icc] at h
    have low := hx.trans h.1.le
    have up := h.2.le.trans hy
    have cmp := neg_le_neg (Real.log_le_log (hl.trans_lt (hx.trans_lt h.1)) h.2.le)
    exact sub_nonneg.mpr ((mul_le_mul_of_nonneg_right cmp (pos z up)).trans
      (gap_interp hl (by norm_num at hu; linarith) lt ha hb hz gl gu low up))
  have e := m (show x ∈ Set.Icc x y from ⟨le_rfl,lt'.le⟩)
    (show y ∈ Set.Icc x y from ⟨lt'.le,le_rfl⟩) lt'.le
  unfold G at e
  exact ⟨inc, by linarith⟩

def knot (i a : ℕ) : Bool :=
  decide (i ≤ 64 ∧ a ≤ 16384 ∧ (i=0 → a=16384) ∧
    128^a * i^(16384-a) ≤ (128-i)^16384)

def traceOK (i a : ℕ) : List ℕ → Bool
  | [] => true
  | b :: bs => knot (i+1) b && decide (b ≤ a ∧ 16384+i*b ≤ (i+1)*a) &&
    traceOK (i+1) b bs

def numer (a : ℕ) : List ℕ → ℕ
  | [] => 0
  | b :: bs => a + b + numer b bs

def nodes : List ℕ :=
  [16357, 16321, 16280, 16233, 16182, 16126, 16066, 16002, 15934, 15861,
   15784, 15702, 15616, 15526, 15431, 15331, 15227, 15118, 15003, 14884,
   14759, 14629, 14493, 14351, 14204, 14050, 13889, 13722, 13549, 13368,
   13179, 12984, 12780, 12568, 12347, 12118, 11880, 11632, 11374, 11106,
   10827, 10537, 10235, 9921, 9594, 9254, 8901, 8532, 8149, 7750,
   7335, 6902, 6451, 5981, 5491, 4980, 4448, 3892, 3312, 2706,
   2073, 1413, 722, 0]

set_option maxHeartbeats 5000000 in
lemma trace_pass : knot 0 16384 = true ∧ traceOK 0 16384 nodes = true ∧
    nodes.length = 64 ∧ numer 16384 nodes = 1471128 := by
  decide +kernel

lemma knot_generic {i w K : ℕ} (hi : i ≤ 64) (hw : w ≤ K) (hK : 0 < K)
    (hp : 128^w * i^(K-w) ≤ (128-i)^K) :
    (-log ((i:ℝ)/128))*(w/K:ℝ) ≤ log (1-(i:ℝ)/128) - log ((i:ℝ)/128) := by
  by_cases z : i=0
  · simp [z]
  have hi' : (0:ℝ) < i := by exact_mod_cast Nat.pos_of_ne_zero z
  have ht : (i:ℝ) < 128 := by exact_mod_cast (by omega : i < 128)
  have hp' : (128:ℝ)^w * (i:ℝ)^(K-w) ≤ (128-(i:ℝ))^K := by
    have e := Nat.cast_le (α := ℝ) |>.mpr hp
    push_cast [show i ≤ 128 by omega] at e
    exact e
  have hl := Real.log_le_log (by positivity) hp'
  rw [Real.log_mul (by positivity) (by positivity), Real.log_pow, Real.log_pow, Real.log_pow,
    Nat.cast_sub hw] at hl
  rw [show 1-(i:ℝ)/128=(128-(i:ℝ))/128 by ring,Real.log_div hi'.ne' (by norm_num),
    Real.log_div (by linarith only [ht]) (by norm_num)]
  have pk : (0:ℝ) < K := by exact_mod_cast hK
  rw [← mul_div_assoc,div_le_iff₀ pk]
  linarith only [hl]

lemma knot_spec {i w : ℕ} (h : knot i w = true) :
    i ≤ 64 ∧ w ≤ 16384 ∧ (i=0 → w=16384) ∧
      (-log ((i:ℝ)/128))*(w/16384:ℝ) ≤ log (1-(i:ℝ)/128) - log ((i:ℝ)/128) := by
  unfold knot at h
  obtain ⟨hi,hw,hz,hp⟩ := of_decide_eq_true h
  have e := knot_generic hi hw (by decide) hp
  push_cast at e
  exact ⟨hi,hw,hz,e⟩

lemma knot_arc {i w v : ℕ} (h : knot i w = true) (g : knot (i+1) v = true)
    (e : v ≤ w ∧ 16384+i*v ≤ (i+1)*w) :
    Arc ((i:ℝ)/128) ((i+1:ℝ)/128) ((w+v:ℝ)/4194304) := by
  obtain ⟨hi,hw,hz,hl⟩ := knot_spec h
  obtain ⟨hj,hv,_,hr⟩ := knot_spec g
  let a : ℝ := (w+i*((w:ℝ)-v))/16384
  let b : ℝ := ((w:ℝ)-v)/128
  have al : a-b*((i:ℝ)/128) = w/16384 := by unfold a b; ring
  have ar : a-b*((i+1:ℝ)/128) = v/16384 := by unfold a b; ring
  have ha : 1 ≤ a := by
    have u : (16384:ℝ)+i*v ≤ (i+1:ℝ)*w := by exact_mod_cast e.2
    unfold a
    linarith
  have hb : 0 ≤ b := div_nonneg (sub_nonneg.mpr (by exact_mod_cast e.1)) (by norm_num)
  have eq : (w+v:ℝ)/4194304 =
      ((i+1:ℝ)/128-i/128)*((a-b*((i:ℝ)/128))+(a-b*((i+1:ℝ)/128)))/2 := by
    rw [al,ar]
    ring
  rw [eq]
  have t : (i:ℝ)+1 ≤ 64 := by exact_mod_cast hj
  apply arc_line (by positivity) (by linarith) (by linarith) ha hb
  · intro zero
    have z : i=0 := by exact_mod_cast (by linarith : (i:ℝ)=0)
    unfold a
    rw [hz z,z]
    norm_num
  · rw [ar]; positivity
  · unfold Gap; rw [al]; exact hl
  · unfold Gap; rw [ar]; push_cast at hr; exact hr

lemma trace_arc {i w : ℕ} {L : List ℕ} (h : knot i w = true)
    (t : traceOK i w L = true) (nonempty : L ≠ []) :
    Arc ((i:ℝ)/128) (((i+L.length:ℕ):ℝ)/128) ((numer w L:ℝ)/4194304) := by
  induction L generalizing i w with
  | nil => contradiction
  | cons v L ih =>
    simp only [traceOK,Bool.and_eq_true,decide_eq_true_eq] at t
    have left := knot_arc h t.1.1 t.1.2
    by_cases e : L=[]
    · subst L
      simpa only [numer,Nat.add_zero,List.length_cons,List.length_nil,
        Nat.cast_add,Nat.cast_one,Nat.cast_zero,zero_add] using left
    have right := ih t.1.1 t.2 e
    have pos : (0:ℝ) < L.length := by exact_mod_cast List.length_pos_iff.mpr e
    push_cast at right
    have u := arc_append (by positivity : (0:ℝ) ≤ (i:ℝ)/128)
      (by linarith : (i:ℝ)/128 < (i+1:ℝ)/128) (by linarith :
       (i+1:ℝ)/128 < (i+1+L.length:ℝ)/128) left right
    rw [List.length_cons,numer]
    push_cast
    convert u using 1 <;> ring

theorem existence_arc : Arc 0 (2:ℝ)⁻¹ (1471128/4194304) := by
  obtain ⟨k,t,len,num⟩ := trace_pass
  have a := trace_arc k t (by
    intro e
    have ne := congrArg List.length e
    rw [len] at ne
    exact (by decide : (64:ℕ) ≠ 0) ne)
  rw [len,num] at a
  norm_num at a ⊢
  exact a

noncomputable def level (n : ℕ) (s : Growth n) (q : ℕ) : ℝ := max 1 (s.count q:ℝ)

lemma level_pos (n : ℕ) (s : Growth n) (q : ℕ) : 0 < level n s q := lt_of_lt_of_le zero_lt_one (le_max_left _ _)

lemma level_anti {i j : ℕ} (n : ℕ) (s : Growth n) (h : i ≤ j) : level n s j ≤ level n s i := by
  apply max_le_max le_rfl
  apply Nat.cast_le.mpr
  exact s.anti h

lemma level_drop {n q : ℕ} (s : Growth n)
    {x : ℝ} (hx : 0 < x) (hu : x < 2⁻¹)
    (ex : log (level n s q) = (n+1:ℝ)*binEntropy x) :
    level n s q * x ≤ level n s (q+1) := by
  by_cases e : s.count q=0
  · rw [level,e,Nat.cast_zero,max_eq_left (by norm_num : (0:ℝ) ≤ 1),one_mul]
    exact le_trans (by linarith : x ≤ 1) (le_max_left _ _)
  let a := log (1-x) - log x
  have b : 0 < 1-x := by linarith
  have pa : 0 < a := sub_pos.mpr (Real.log_lt_log hx (by linarith))
  have h := s.entropy_step q pa.le
  have eq : level n s q = (s.count q:ℝ) :=
    max_eq_right (by exact_mod_cast (Nat.one_le_iff_ne_zero.mpr e))
  dsimp only at h
  rw [← eq,ex] at h
  have ae : log (1+exp (-a)) = -log (1-x) := by
    unfold a
    rw [neg_sub,exp_sub,exp_log hx,exp_log b,← Real.log_inv]
    congr 1
    field_simp
    ring
  have he : binEntropy x = a*x-log (1-x) := by
    unfold a binEntropy
    rw [Real.log_inv,Real.log_inv]
    ring
  rw [he,ae] at h
  apply le_trans _ (le_max_right _ _)
  apply le_of_mul_le_mul_left _ (show 0 < a*(n+1:ℝ) by positivity)
  linarith only [h]

lemma level_down {n q : ℕ} (s : Growth n)
    {F : ℝ → ℝ}
    (budget : ∀ x y, 0 ≤ x → x < y → y ≤ 2⁻¹ →
      F x ≤ F y ∧ (-log y) * (F y - F x) ≤ binEntropy y - binEntropy x)
    {x : ℝ} (hl : 0 ≤ x) (hu : x < 2⁻¹)
    (ex : log (level n s q) = (n+1:ℝ)*binEntropy x) :
    ∃ y : ℝ, 0 ≤ y ∧ y < 2⁻¹ ∧ log (level n s (q+1)) = (n+1:ℝ)*binEntropy y ∧
      (n+1:ℝ)*F x ≤ (n+1:ℝ)*F y + 1 := by
  have hp : 0 < (n+1:ℝ) := by positivity
  have upper := Real.log_le_log (level_pos n s (q+1)) (level_anti n s (Nat.le_succ q))
  have mem : log (level n s (q+1))/(n+1:ℝ) ∈ Set.Icc (binEntropy 0) (binEntropy x) := by
    rw [Set.mem_Icc,binEntropy_zero,div_le_iff₀ hp,mul_comm _ (n+1:ℝ),← ex]
    exact ⟨div_nonneg (Real.log_nonneg (le_max_left _ _)) hp.le,upper⟩
  obtain ⟨y,⟨ly,uy⟩,hy⟩ := intermediate_value_Icc hl binEntropy_continuous.continuousOn mem
  have eq : log (level n s (q+1)) = (n+1:ℝ)*binEntropy y := by
    rw [hy]
    field_simp
  refine ⟨y,ly,uy.trans_lt hu,eq,?_⟩
  rcases uy.eq_or_lt with rfl|lt
  · linarith
  have px := ly.trans_lt lt
  have a := level_drop s px hu ex
  have b := Real.log_le_log (mul_pos (level_pos n s q) px) a
  rw [Real.log_mul (level_pos n s q).ne' px.ne',ex,eq] at b
  have low : 0 < -log x := neg_pos.mpr (Real.log_neg px (by linarith))
  obtain ⟨_,gap⟩ := budget y x ly lt hu.le
  apply le_of_mul_le_mul_left _ low
  linarith only [b,mul_le_mul_of_nonneg_left gap hp.le]

lemma level_iter {n : ℕ} (s : Growth n)
    {F : ℝ → ℝ}
    (budget : ∀ x y, 0 ≤ x → x < y → y ≤ 2⁻¹ →
      F x ≤ F y ∧ (-log y) * (F y - F x) ≤ binEntropy y - binEntropy x)
    (r q : ℕ) {x : ℝ} (hl : 0 ≤ x) (hu : x < 2⁻¹)
    (ex : log (level n s q) = (n+1:ℝ)*binEntropy x) :
    ∃ y : ℝ, 0 ≤ y ∧ y < 2⁻¹ ∧ log (level n s (q+r)) = (n+1:ℝ)*binEntropy y ∧
      (n+1:ℝ)*F x ≤ (n+1:ℝ)*F y + r := by
  induction r generalizing q x with
  | zero => exact ⟨x,hl,hu,ex,by simp⟩
  | succ r ih =>
    obtain ⟨z,l,u,e,h⟩ := level_down s budget hl hu ex
    obtain ⟨y,l',u',e',h'⟩ := ih (q+1) l u e
    refine ⟨y,l',u',?_,?_⟩
    · rw [show q+r.succ=q+1+r by omega]; exact e'
    · push_cast; linarith

lemma first_log {n : ℕ} (s : Growth n) :
    ((n:ℝ)-1)*log 2 ≤ log (level n s 1) := by
  have e := s.start
  have hp : 1 ≤ s.count 1 := by
    have : 0 < 2^n := by positivity
    omega
  have a : (2:ℝ)^n ≤ 2*level n s 1 := by
    rw [level,max_eq_right (by exact_mod_cast hp : (1:ℝ) ≤ s.count 1),two_mul]
    exact_mod_cast e
  have b := Real.log_le_log (by positivity) a
  rw [Real.log_mul (by norm_num) (level_pos _ _ _).ne',Real.log_pow] at b
  linarith

lemma start_level {n : ℕ} (s : Growth n) :
    ∃ x : ℝ, 0 ≤ x ∧ x < 2⁻¹ ∧ log (level n s 1) = (n+1:ℝ)*binEntropy x := by
  have hp : 0 < (n+1:ℝ) := by positivity
  have le : log (level n s 1)/(n+1:ℝ) < binEntropy 2⁻¹ := by
    rw [div_lt_iff₀ hp, binEntropy_two_inv]
    have mx : level n s 1 ≤ (2:ℝ)^n := max_le (one_le_pow₀ (by norm_num)) (by exact_mod_cast s.cap)
    have up := Real.log_le_log (level_pos _ _ _) mx
    rw [Real.log_pow] at up
    linarith [Real.log_pos (show (1:ℝ)<2 by norm_num)]
  have low : binEntropy 0 ≤ log (level n s 1)/(n+1:ℝ) := by
    rw [binEntropy_zero]
    exact div_nonneg (Real.log_nonneg (le_max_left _ _)) hp.le
  obtain ⟨x,⟨hx,ux⟩,ex⟩ := intermediate_value_Icc (by norm_num : (0:ℝ)≤2⁻¹)
    binEntropy_continuous.continuousOn (show log (level n s 1)/(n+1:ℝ) ∈
      Set.Icc (binEntropy 0) (binEntropy 2⁻¹) from ⟨low,le.le⟩)
  refine ⟨x,hx,lt_of_le_of_ne ux (by intro e; rw [e] at ex; linarith),?_⟩
  rw [ex]
  field_simp

lemma end_arc {n t : ℕ} {s : Growth n} (hn : 1100 ≤ n) (ht : s.count t ≤ 2)
    {F : ℝ → ℝ} (f0 : F 0 = 0)
    (budget : ∀ x y, 0 ≤ x → x < y → y ≤ 2⁻¹ →
      F x ≤ F y ∧ (-log y) * (F y - F x) ≤ binEntropy y - binEntropy x)
    {y : ℝ} (ly : 0 ≤ y) (uy : y < 2⁻¹)
    (ey : log (level n s t) = (n+1:ℝ)*binEntropy y) :
    (n+1:ℝ)*F y ≤ 1/8 := by
  rcases ly.eq_or_lt with e|pos
  · rw [← e,f0]; norm_num
  have h2 : 0 < log 2 := Real.log_pos (by norm_num)
  have v : level n s t ≤ 2 := max_le (by norm_num) (by exact_mod_cast ht)
  have upper := Real.log_le_log (level_pos n s t) v
  rw [ey] at upper
  have nm : (1100:ℝ) ≤ n := by exact_mod_cast hn
  have small : y ≤ 1/256 := by
    have one := Real.log_nonpos (show 0 ≤ 1-y by linarith) (by linarith)
    have two := Real.log_le_log pos uy.le
    rw [Real.log_inv] at two
    have bound : y*log 2 ≤ binEntropy y := by
      unfold binEntropy
      rw [Real.log_inv,Real.log_inv]
      nlinarith [mul_le_mul_of_nonneg_left two pos.le,
        mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 1-y by linarith) one]
    by_contra! bad
    have u : log 2 < (n+1:ℝ)*(y*log 2) := by
      rw [← mul_assoc]
      exact lt_mul_of_one_lt_left h2 (by nlinarith)
    exact u.not_ge ((mul_le_mul_of_nonneg_left bound (by positivity)).trans upper)
  have low : 8*log 2 ≤ -log y := by
    have c := Real.log_le_log pos small
    rw [show (1:ℝ)/256 = (2^8)⁻¹ by norm_num,Real.log_inv,Real.log_pow] at c
    push_cast at c
    linarith
  obtain ⟨h,g⟩ := budget 0 y le_rfl pos uy.le
  rw [f0] at h
  rw [f0,sub_zero,binEntropy_zero,sub_zero] at g
  have key := (mul_le_mul_of_nonneg_right low h).trans g
  apply le_of_mul_le_mul_left _ h2
  linarith only [upper,mul_le_mul_of_nonneg_left key (show 0 ≤ (n+1:ℝ) by positivity)]

theorem Growth.large_bound {n t : ℕ} (hn : 1100 ≤ n) (s : Growth n)
    (ht : s.count t ≤ 2) : 7*n < 20*t := by
  obtain ⟨F,f0,fend,budget⟩ := existence_arc
  obtain ⟨x,l,u,e⟩ := start_level s
  have pos : 1 ≤ t := by
    by_contra! bad
    have sm := (s.anti (show t ≤ 1 by omega)).trans ht
    have big : 8 ≤ 2^n := Nat.pow_le_pow_right (by decide : 0 < 2) (by omega : 3 ≤ n)
    have sz := s.start
    omega
  obtain ⟨y,ly,uy,ey,upper⟩ := level_iter s budget (t-1) 1 l u e
  rw [show 1+(t-1)=t by omega] at ey
  have fin := end_arc hn ht f0 budget ly uy ey
  have r := (budget x _ l u le_rfl).2
  rw [Real.log_inv,neg_neg,binEntropy_two_inv,fend] at r
  have first := first_log s
  have start : (n+1:ℝ)*(1471128/4194304-F x) ≤ 2 := by
    apply le_of_mul_le_mul_left _ (Real.log_pos (by norm_num : (1:ℝ)<2))
    linarith only [first,e,mul_le_mul_of_nonneg_left r (show 0 ≤ (n+1:ℝ) by positivity)]
  rw [Nat.cast_sub pos,Nat.cast_one] at upper
  have hn' : (1100:ℝ) ≤ n := by exact_mod_cast hn
  have goal : (7:ℝ)*n < 20*t := by linarith only [hn',fin,upper,start]
  exact_mod_cast goal

theorem large_entropy_bound {n s t : ℕ} (hn : 1100 ≤ n) (hs : c s = 2^n-1)
    (ht : (positions n s t).card ≤ 2) : 7*n < 20*t :=
  Growth.large_bound hn (initialGrowth (by omega) hs) ht

#check large_entropy_bound
#print axioms large_entropy_bound

/-- Split the numerical certificate into small independent batches,
    to keep the kernel checks within modest memory bounds. -/
def Covered (lo hi : ℕ) : Prop := ∀ n, lo ≤ n → n < hi → cert n = true

lemma covered_extend {lo hi : ℕ} (len : ℕ) (a : certRange lo len = true)
    (b : Covered (lo+len) hi) : Covered lo hi := by
  intro n hl hu
  rcases lt_or_ge n (lo+len) with h|h
  · exact certRange_spec a hl h
  · exact b n h hu

set_option maxHeartbeats 80000000 in
set_option maxRecDepth 12000 in
theorem covered_small : Covered 3 1100 := by
  apply covered_extend 47
  · decide +kernel
  iterate 21
    apply covered_extend 50
    · decide +kernel
  intro n hl hu
  omega

theorem Growth.bound {n t : ℕ} (hn : 3 ≤ n) (s : Growth n)
    (ht : s.count t ≤ 2) : 7*n < 20*t := by
  by_cases h : n < 1100
  · exact cert_applies s ht (covered_small n hn h)
  exact Growth.large_bound (by omega) s ht

theorem entropy_bound {n s t : ℕ} (hn : 3 ≤ n) (hs : c s = 2^n-1)
    (ht : (positions n s t).card ≤ 2) : 7*n < 20*t :=
  Growth.bound hn (initialGrowth (by omega) hs) ht

theorem successor_bound {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    7*n < 20*(c (s+1)/2^n) := by
  by_cases h : n < 3
  · have e := successor_third hn hs
    omega
  exact entropy_bound (by omega) hs ((last_size hs).trans (by decide))

theorem predecessor_bound {n s : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) :
    7*n < 20*(c (s-1)/2^n) := by
  by_cases h : n < 3
  · have e := predecessor_third hn hs
    omega
  exact entropy_bound (by omega) hs (previous_size hn hs)

theorem both_bound {n s : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) :
    7*n < 20*min (c (s-1)/2^n) (c (s+1)/2^n) := by
  have a := predecessor_bound hn hs
  have b := successor_bound (by omega : 1 ≤ n) hs
  omega

#check covered_small
#print axioms covered_small
#check successor_bound
#print successor_bound
#print axioms successor_bound
#check predecessor_bound
#print predecessor_bound
#print axioms predecessor_bound
#check both_bound
#print both_bound
#print axioms both_bound


/-! General masks. The ordinal counts smaller compatible numbers, including zero. -/

def ordinal (K y : ℕ) : ℕ := ((range y).filter fun j => j &&& K = 0).card

def outer (K y : ℕ) := y ^^^ (K &&& y)

lemma ordinal_mono (K : ℕ) : Monotone (ordinal K) := by
  intro a b hab
  exact card_le_card (filter_subset_filter _ (range_mono hab))

lemma ordinal_strict {K x y : ℕ} (h : x &&& K = 0) (l : x < y) :
    ordinal K x < ordinal K y := by
  apply card_lt_card
  refine ⟨filter_subset_filter _ (range_mono l.le),fun rev => ?_⟩
  have e := rev (mem_filter.mpr ⟨mem_range.mpr l,h⟩)
  exact (lt_irrefl x) (mem_range.mp (mem_filter.mp e).1)

lemma outside (K y : ℕ) : outer K y &&& K = 0 := by
  rw [outer,Nat.and_comm,Nat.and_xor_distrib_left,← Nat.and_assoc,
    Nat.and_self,Nat.xor_self]

lemma bits_and (x y : ℕ) : bits (x &&& y) = bits x ∩ bits y := by
  ext i
  simp [bits]

lemma bits_outer (K y : ℕ) : bits (outer K y) = bits y \ bits K := by
  ext i
  simp only [bits,outer,List.mem_toFinset,Nat.mem_bitIndices,Nat.testBit_xor,
    Nat.testBit_and,mem_sdiff]
  cases K.testBit i <;> cases y.testBit i <;> decide

lemma sum_bits (x : ℕ) : ∑ i ∈ bits x, 2^i = x := by
  unfold bits
  rw [List.sum_toFinset _ Nat.bitIndices_nodup,Nat.sum_map_two_pow_bitIndices]

lemma split_outer (K y : ℕ) : outer K y + (K &&& y) = y := by
  have h := Finset.sum_sdiff (f:=fun i : ℕ => (2:ℕ)^i)
    (show bits y ∩ bits K ⊆ bits y from inter_subset_left)
  have d : bits y \ (bits y ∩ bits K) = bits y \ bits K := by
    ext i
    simp only [mem_sdiff,mem_inter]
    tauto
  change (∑ i ∈ bits y \ (bits y ∩ bits K), (2:ℕ)^i) +
    (∑ i ∈ bits y ∩ bits K, (2:ℕ)^i) = ∑ i ∈ bits y, (2:ℕ)^i at h
  rw [d,← bits_outer,inter_comm,← bits_and,sum_bits,sum_bits,sum_bits] at h
  exact h

lemma sub_appears {s y : ℕ} (sub : bits y ⊆ bits (c s)) :
    ∃ j ≤ s, c j = y := by
  have h := bits_sub.mp sub
  by_cases eq : y=c s
  · exact ⟨s,le_rfl,eq.symm⟩
  have le : y ≤ c s := h ▸ Nat.and_le_right
  have lt := lt_of_le_of_ne le eq
  cases s with
  | zero => simp at lt
  | succ s =>
    have d : y &&& c s = 0 := by
      rw [← h,Nat.and_assoc,(step s).1.2,Nat.and_zero]
    obtain ⟨j,hj,e⟩ := before d lt
    exact ⟨j,by omega,e⟩

noncomputable def support (s : ℕ) := bits (c s)
noncomputable def missing (s i : ℕ) := support s \ bits (c i)
noncomputable def inside (s i : ℕ) := bits (c s &&& c (i+1))
noncomputable def label (s i : ℕ) := ordinal (c s) (outer (c s) (c (i+1)))
noncomputable def slice (s q : ℕ) := (range (s+1)).filter
  (fun i => bits (c i) ⊆ support s ∧ q ≤ label s i)

lemma mem_slice {s q i : ℕ} : i ∈ slice s q ↔
    i ≤ s ∧ bits (c i) ⊆ support s ∧ q ≤ label s i := by
  simp only [slice,mem_filter,mem_range,Nat.lt_succ_iff]

lemma appear_set {s : ℕ} {A : Finset ℕ} (sub : A ⊆ support s) :
    ∃ j ≤ s, bits (c j) = A := by
  have e := mem_powerset.mpr (sub.trans (bits_low (c s).lt_two_pow_self))
  rw [← full_bits] at e
  obtain ⟨y,_,rfl⟩ := mem_image.mp e
  obtain ⟨j,hj,he⟩ := sub_appears sub
  exact ⟨j,hj,congrArg bits he⟩

lemma missing_eq {s i : ℕ} (h : bits (c i) ⊆ support s) :
    support s \ missing s i = bits (c i) := by
  rw [missing,Finset.sdiff_sdiff_eq_self h]

lemma missing_exists {s : ℕ} {A : Finset ℕ} (sub : A ⊆ support s) :
    ∃ j ≤ s, bits (c j) ⊆ support s ∧ missing s j = A := by
  obtain ⟨j,hj,e⟩ := appear_set (s:=s) (show support s \ A ⊆ support s from sdiff_subset)
  exact ⟨j,hj,by rw [e]; exact sdiff_subset,by rw [missing,e,Finset.sdiff_sdiff_eq_self sub]⟩

lemma inside_sub (s i : ℕ) : inside s i ⊆ missing s i := by
  rw [inside,bits_and]
  intro j hj
  obtain ⟨a,b⟩ := mem_inter.mp hj
  refine mem_sdiff.mpr ⟨a,fun g => ?_⟩
  have e : j ∈ bits (c (i+1)) ∩ bits (c i) := mem_inter.mpr ⟨b,g⟩
  rw [← bits_and,(step i).1.2] at e
  simp [bits] at e

lemma label_inj {s i j : ℕ} (h : label s i = label s j) (e : inside s i = inside s j) :
    i = j := by
  unfold label at h
  have eq : outer (c s) (c (i+1)) = outer (c s) (c (j+1)) := by
    rcases lt_trichotomy (outer (c s) (c (i+1))) (outer (c s) (c (j+1))) with l|l|l
    · exact ((ordinal_strict (outside _ _) l).ne h).elim
    · exact l
    · exact ((ordinal_strict (outside _ _) l).ne h.symm).elim
  have v := bits_inj e
  have a := split_outer (c s) (c (i+1))
  rw [eq,v,split_outer] at a
  exact Nat.succ.inj (injective a.symm)


lemma missing_order {s i j : ℕ} (hi : bits (c i) ⊆ support s)
    (hj : bits (c j) ⊆ support s) (le : missing s j ⊆ missing s i) :
    c i &&& c j = c i := by
  apply bits_sub.mp
  rw [← missing_eq hi,← missing_eq hj]
  exact sdiff_subset_sdiff (Subset.refl _) le

lemma label_jump {s i j : ℕ} (hi : bits (c i) ⊆ support s)
    (hj : bits (c j) ⊆ support s) (le : missing s j ⊆ inside s i)
    (ne : missing s j ≠ missing s i) :
    label s i < label s j := by
  have a := next_lt (missing_order hi hj (le.trans (inside_sub s i)))
    (show i ≠ j by intro e; subst j; contradiction)
  have b := bits_sub.mp ((inside_sub s j).trans le)
  have v : c s &&& c (j+1) ≤ c s &&& c (i+1) := b ▸ Nat.and_le_right
  exact ordinal_strict (outside _ _) (by
    have k := split_outer (c s) (c (i+1))
    have l := split_outer (c s) (c (j+1))
    omega)


lemma renumber {A : Finset ℕ} {C D : Finset (Finset ℕ)}
    (hc : ∀ x ∈ C, x ⊆ A) (hd : ∀ x ∈ D, x ⊆ A)
    (closed : ∀ x ∈ C, ∀ y, y ⊆ x → y ≠ x → y ∈ D) :
    ∃ C' D' : Finset (Finset ℕ),
      (∀ x ∈ C', x ⊆ range A.card) ∧ (∀ x ∈ D', x ⊆ range A.card) ∧
      (∀ x ∈ C', ∀ y, y ⋖ x → y ∈ D') ∧ C'.card = C.card ∧ D'.card = D.card := by
  classical
  let e : A ≃ range A.card := Finset.equivOfCardEq (card_range _).symm
  let f := fun i : ℕ => if h : i ∈ A then (e ⟨i,h⟩).val else 0
  have inj {i j : ℕ} (hi : i ∈ A) (hj : j ∈ A) (h : f i = f j) : i=j := by
    simp only [f,dite_eq_left hi,dite_eq_left hj] at h
    exact congrArg Subtype.val (e.injective (Subtype.ext h))
  have sub {x y : Finset ℕ} (hx : x ⊆ A) (hy : y ⊆ A)
      (h : x.image f ⊆ y.image f) : x ⊆ y := by
    intro i hi
    obtain ⟨j,hj,e1⟩ := mem_image.mp (h (mem_image_of_mem f hi))
    rwa [inj (hy hj) (hx hi) e1] at hj
  have size {B : Finset (Finset ℕ)} (hb : ∀ x ∈ B, x ⊆ A) :
      (B.image (Finset.image f)).card = B.card := by
    apply card_image_iff.mpr
    intro x hx y hy h
    exact Subset.antisymm (sub (hb x hx) (hb y hy) (le_of_eq h))
      (sub (hb y hy) (hb x hx) (ge_of_eq h))
  have small {B : Finset (Finset ℕ)} (hb : ∀ x ∈ B, x ⊆ A) :
      ∀ x ∈ B.image (Finset.image f), x ⊆ range A.card := by
    intro x hx i hi
    obtain ⟨y,hy,rfl⟩ := mem_image.mp hx
    obtain ⟨j,hj,rfl⟩ := mem_image.mp hi
    rw [show f j = (e ⟨j,hb y hy hj⟩).val by simp [f,hb y hy hj]]
    exact (e ⟨j,hb y hy hj⟩).property
  refine ⟨_,_,small hc,small hd,?_,size hc,size hd⟩
  intro x hx y hy
  obtain ⟨x,hC,rfl⟩ := mem_image.mp hx
  let z := x.filter (fun i => f i ∈ y)
  have eq : z.image f = y := by
    ext i
    constructor
    · intro h
      obtain ⟨j,hj,rfl⟩ := mem_image.mp h
      exact (mem_filter.mp hj).2
    · intro h
      obtain ⟨j,hj,rfl⟩ := mem_image.mp (hy.le h)
      exact mem_image.mpr ⟨j,mem_filter.mpr ⟨hj,h⟩,rfl⟩
  exact mem_image.mpr ⟨z,closed x hC z (filter_subset _ _) (fun a => hy.ne
    (eq.symm.trans (congrArg (Finset.image f) a))),eq⟩

lemma mask_data (s q : ℕ) :
    ∃ C D : Finset (Finset ℕ),
      (∀ x ∈ C, x ⊆ range (support s).card) ∧ (∀ x ∈ D, x ⊆ range (support s).card) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      (slice s q).card ≤ C.card + D.card ∧ D.card = (slice s (q+1)).card := by
  let B := slice s (q+1)
  let L := slice s q \ B
  let C := L.image (inside s)
  let D := B.image (missing s)
  have hc : ∀ x ∈ C, x ⊆ support s := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact (inside_sub s i).trans sdiff_subset
  have hd : ∀ x ∈ D, x ⊆ support s := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact sdiff_subset
  have exactq {i} (h : i ∈ L) : label s i = q := by
    obtain ⟨a,b⟩ := mem_sdiff.mp h
    obtain ⟨u,v,w⟩ := mem_slice.mp a
    exact le_antisymm (Nat.le_of_not_lt (fun z => b (mem_slice.mpr ⟨u,v,z⟩))) w
  have close : ∀ x ∈ C, ∀ y, y ⊆ x → y ≠ x → y ∈ D := by
    intro x hx y hy ne
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    have sub := (mem_slice.mp (mem_sdiff.mp hi).1).2.1
    obtain ⟨j,hj,js,rfl⟩ := missing_exists (s:=s) (hy.trans ((inside_sub s i).trans sdiff_subset))
    have diff : missing s j ≠ missing s i :=
      fun a => ne (Subset.antisymm hy (by rw [a]; exact inside_sub s i))
    have jump := label_jump sub js hy diff
    rw [exactq hi] at jump
    exact mem_image.mpr ⟨j,mem_slice.mpr ⟨hj,js,jump⟩,rfl⟩
  have dsize : D.card = B.card := by
    apply card_image_iff.mpr
    intro i hi j hj h
    apply injective
    apply bits_inj
    rw [← missing_eq (mem_slice.mp hi).2.1,← missing_eq (mem_slice.mp hj).2.1,h]
  have csize : C.card = L.card := by
    apply card_image_iff.mpr
    intro i hi j hj h
    exact label_inj ((exactq hi).trans (exactq hj).symm) h
  have sub : B ⊆ slice s q := by
    intro i hi
    obtain ⟨a,b,e⟩ := mem_slice.mp hi
    exact mem_slice.mpr ⟨a,b,by omega⟩
  obtain ⟨C',D',hc',hd',cl',cs,ds⟩ := renumber hc hd close
  refine ⟨C',D',hc',hd',cl',?_,ds.trans dsize⟩
  rw [cs,ds,csize,dsize]
  exact (card_sdiff_add_card_eq_card sub).symm.le

lemma later_label {s i j : ℕ} (hj : bits (c j) = missing s i) (le : j ≤ i) :
    1 ≤ label s i := by
  let z := outer (c s) (c (i+1))
  have hz : 0 < z := by
    by_contra! h
    have h0 : outer (c s) (c (i+1)) = 0 := Nat.eq_zero_of_le_zero h
    have eq := split_outer (c s) (c (i+1))
    rw [h0,zero_add] at eq
    have sub : bits (c (i+1)) ⊆ bits (c j) := by
      rw [hj,← eq]
      exact inside_sub s i
    have := submask (bits_sub.mp sub)
    omega
  have g := ordinal_strict (K:=c s) (by simp) hz
  exact Nat.succ_le_of_lt (lt_of_le_of_lt (Nat.zero_le _) g)

lemma slice_half (s : ℕ) :
    2^(support s).card ≤ (slice s 1).card + (slice s 1).card := by
  let X := (slice s 1).image (fun i => bits (c i))
  let Y := (slice s 1).image (missing s)
  have cover : (support s).powerset ⊆ X ∪ Y := by
    intro A h
    have sub := mem_powerset.mp h
    obtain ⟨i,hi,si,rfl⟩ := missing_exists (s:=s) sub
    obtain ⟨j,hj,eq⟩ := appear_set (s:=s) sub
    apply mem_union.mpr
    rcases le_total i j with before | after
    · have e : bits (c i) = missing s j := by
        rw [missing,eq,missing_eq si]
      left
      exact mem_image.mpr ⟨j,mem_slice.mpr ⟨hj,by rw [eq]; exact sub,later_label e before⟩,eq⟩
    · right
      exact mem_image.mpr ⟨i,mem_slice.mpr ⟨hi,si,later_label eq after⟩,rfl⟩
  rw [← card_powerset]
  exact (card_le_card cover).trans ((card_union_le X Y).trans (Nat.add_le_add
    (show X.card ≤ (slice s 1).card from card_image_le)
    (show Y.card ≤ (slice s 1).card from card_image_le)))

lemma slice_cap (s q : ℕ) : (slice s q).card ≤ 2^(support s).card := by
  rw [← card_powerset]
  let f := fun i => bits (c i)
  have h : (slice s q).image f ⊆ (support s).powerset := by
    intro A hA
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hA
    exact mem_powerset.mpr (mem_slice.mp hi).2.1
  have v := card_le_card h
  rw [card_image_of_injective _ (show Function.Injective f from bits_inj.comp injective)] at v
  exact v

noncomputable def maskGrowth (s : ℕ) : Growth (support s).card where
  count q := (slice s q).card
  anti := by
    intro a b h
    apply card_le_card
    intro i hi
    obtain ⟨u,v,w⟩ := mem_slice.mp hi
    exact mem_slice.mpr ⟨u,v,h.trans w⟩
  start := slice_half s
  cap := slice_cap s 1
  layer q := by
    obtain ⟨C,D,hc,hd,cl,ct,sz⟩ := mask_data s q
    exact ⟨C,D,0,hc,hd,cl,by simpa using ct,sz,Or.inl rfl⟩

lemma small_label {s i z : ℕ} (h : c (i+1) < z) :
    label s i < ordinal (c s) z := by
  have e := split_outer (c s) (c (i+1))
  exact ordinal_strict (outside _ _) (by omega)

lemma mask_last_size (s : ℕ) :
    (slice s (ordinal (c s) (c (s+1)))).card ≤ 1 := by
  refine (card_le_card (t:={s}) ?_).trans (by simp)
  intro i hi
  obtain ⟨_,sub,h⟩ := mem_slice.mp hi
  apply mem_singleton.mpr
  by_contra ne
  exact h.not_gt (small_label (next_lt (bits_sub.mp sub) ne))

lemma mask_previous_size {s : ℕ} (hs : 2 ≤ s) :
    (slice s (ordinal (c s) (c (s-1)))).card ≤ 2 := by
  have dis : c (s-1) &&& c s = 0 := by
    have h := (step (s-1)).1.2
    rw [show s-1+1=s by omega,Nat.and_comm] at h
    exact h
  refine (card_le_card (t:={s-2,s}) ?_).trans (by simpa using card_insert_le (s-2) ({s} : Finset ℕ))
  intro i hi
  obtain ⟨le,sub,h⟩ := mem_slice.mp hi
  have ee := bits_sub.mp sub
  have e : i ≠ s-1 := by
    intro eq
    rw [eq,dis] at ee
    have := injective (c0.trans ee)
    omega
  simp only [mem_insert,mem_singleton]
  by_contra! bad
  have before_last : i+1 < s-1 := by omega
  have av : Available i (c (s-1)) := by
    refine ⟨fun j hj hj' => by have := injective hj'; omega,?_⟩
    rw [← ee,Nat.and_comm (c i),← Nat.and_assoc,dis,Nat.zero_and]
  have lt : c (i+1) < c (s-1) :=
    lt_of_le_of_ne ((step i).2 av) (fun eq => before_last.ne (injective eq))
  exact h.not_gt (small_label lt)

lemma index_of_support {s : ℕ} (h : 2 ≤ (bits (c s)).card) : 2 ≤ s := by
  by_contra! bad
  have e : s = 0 ∨ s = 1 := by omega
  rcases e with rfl|rfl
  · simp [bits] at h
  · rw [c1] at h
    exact (by decide : ¬2 ≤ (bits 1).card) h

theorem arbitrary_neighbours {s : ℕ} (h : 2 ≤ (bits (c s)).card) :
    7*(bits (c s)).card <
      20*min (ordinal (c s) (c (s-1))) (ordinal (c s) (c (s+1))) := by
  have hs := index_of_support h
  by_cases many : 3 ≤ (bits (c s)).card
  · have a := Growth.bound many (maskGrowth s) (t:=ordinal (c s) (c (s-1))) (mask_previous_size hs)
    have b := Growth.bound many (maskGrowth s) (t:=ordinal (c s) (c (s+1))) ((mask_last_size s).trans (by decide))
    omega
  have pos : ∀ i, 0 < i → 0 < ordinal (c s) (c i) := by
    intro i hi
    have a : 0 < c i := Nat.pos_of_ne_zero (fun e => hi.ne' (injective (e.trans c0.symm)))
    have z := ordinal_strict (K:=c s) (by simp) a
    exact lt_of_le_of_lt (Nat.zero_le _) z
  have a := pos (s-1) (by omega)
  have b := pos (s+1) (by omega)
  omega

#check arbitrary_neighbours
#print arbitrary_neighbours
#print axioms arbitrary_neighbours

end Binary

namespace Binary.Cut
open Finset OMA.S_oeis_a352923

/-- First missing row of column d immediately before position t. -/
noncomputable def gap (n t d : ℕ) :=
  sInf {q : ℕ | ∀ j < t, c j ≠ 2^n*q + d}

lemma absent (n t d : ℕ) : ∀ j < t, c j ≠ 2^n*gap n t d + d := by
  let b := (range t).sup c
  have h : {q : ℕ | ∀ j < t, c j ≠ 2^n*q+d}.Nonempty := by
    refine ⟨b+1,?_⟩
    intro j hj
    have le : c j ≤ b := le_sup (f:=c) (mem_range.mpr hj)
    have u := Nat.mul_le_mul_right (b+1) (show 1 ≤ 2^n by exact Nat.pow_pos (by decide))
    omega
  exact Nat.sInf_mem h

lemma gap_le {n t d q : ℕ} (h : ∀ j < t, c j ≠ 2^n*q+d) : gap n t d ≤ q :=
  Nat.sInf_le (s:={q : ℕ | ∀ j < t, c j ≠ 2^n*q+d}) h

noncomputable def height (n t i : ℕ) := gap n t (opp n (c i))
noncomputable def power (n s t : ℕ) :=
  ∑ i ∈ (positions n s 0).filter (fun i => t ≤ i), 2^(height n t i)

noncomputable def cell (n t q i : ℕ) : ℕ :=
  if i < t then if q ≤ blk n i then 2^q else 0
  else 2^(min (height n t i) q)

noncomputable def massAt (n s t q : ℕ) :=
  ∑ i ∈ positions n s 0, cell n t q i

def rounded (a q : ℕ) := (a + 2^q - 1) / 2^q

lemma rounded_le {a q v : ℕ} : rounded a q ≤ v ↔ a ≤ 2^q*v := by
  have hp : 0 < 2^q := by positivity
  rw [rounded,← Nat.lt_succ_iff,Nat.div_lt_iff_lt_mul hp,Nat.succ_mul,Nat.mul_comm v]
  omega

noncomputable def size (n s t q : ℕ) := rounded (massAt n s t q) q

lemma size_upper (n s t q : ℕ) : massAt n s t q ≤ 2^q * size n s t q :=
  rounded_le.mp le_rfl

lemma cell_up (n t q i : ℕ) : cell n t (q+1) i ≤ 2 * cell n t q i := by
  unfold cell
  split
  · by_cases h : q+1 ≤ blk n i
    · rw [ite_eq_left h, ite_eq_left (by omega : q ≤ blk n i),pow_succ']
    · rw [ite_eq_right h]; omega
  · rw [← pow_succ']
    exact Nat.pow_le_pow_right (by decide) (by omega)

lemma size_anti (n s t : ℕ) : Antitone (size n s t) := by
  apply antitone_nat_of_succ_le
  intro q
  apply rounded_le.mpr
  have h := Nat.mul_le_mul_left 2 (size_upper n s t q)
  rw [← Nat.mul_assoc,← pow_succ'] at h
  refine le_trans ?_ h
  unfold massAt
  rw [mul_sum]
  exact sum_le_sum fun i _ => cell_up n t q i

noncomputable def usedLayer (n s t q : ℕ) := (positions n s 0).filter
  (fun i => i < t ∧ blk n i = q)

noncomputable def full (n s t q : ℕ) := (positions n s 0).filter
  (fun i => 2^q ≤ cell n t q i)

lemma full_le (n s t q : ℕ) : (full n s t q).card ≤ size n s t q := by
  have a : 2^q*(full n s t q).card ≤ massAt n s t q := by
    calc
      _ = ∑ _i ∈ full n s t q, 2^q := by simp [Nat.mul_comm]
      _ ≤ ∑ i ∈ full n s t q, cell n t q i :=
        sum_le_sum fun _ hi => (mem_filter.mp hi).2
      _ ≤ _ := sum_le_sum_of_subset (filter_subset _ _)
  exact Nat.le_of_mul_le_mul_left (a.trans (size_upper _ _ _ _)) (by positivity)

lemma cell_eq (n t q i : ℕ) :
    cell n t q i + (if 2^(q+1) ≤ cell n t (q+1) i then 2^q else 0) =
    cell n t (q+1) i + (if i < t ∧ blk n i = q then 2^q else 0) := by
  have hp : 0 < 2^q := by positivity
  unfold cell
  by_cases h : i < t
  · simp only [h,true_and]
    rcases lt_trichotomy (blk n i) q with e|e|e
    · simp [e.not_ge,show ¬q+1 ≤ blk n i by omega,e.ne]
    · simp [e]
    · simp [e.le,show q+1 ≤ blk n i from e,e.ne',pow_succ]; omega
  · simp only [h,false_and,ite_false]
    by_cases g : q+1 ≤ height n t i
    · rw [min_eq_right g,min_eq_right (by omega : q ≤ height n t i),ite_eq_left le_rfl,pow_succ]
      omega
    · have l : 2^(height n t i) < 2^(q+1) :=
        Nat.pow_lt_pow_right (by decide) (by omega)
      rw [min_eq_left (by omega : height n t i ≤ q+1),
          min_eq_left (by omega : height n t i ≤ q),ite_eq_right l.not_ge]

lemma mass_eq (n s t q : ℕ) :
    massAt n s t q + 2^q * (full n s t (q+1)).card =
    massAt n s t (q+1) + 2^q * (usedLayer n s t q).card := by
  have h := sum_congr (show positions n s 0 = positions n s 0 from rfl) (fun i _ => cell_eq n t q i)
  simp only [sum_add_distrib,← sum_filter,sum_const,smul_eq_mul] at h
  unfold massAt full usedLayer
  simpa only [Nat.mul_comm] using h

lemma size_step (n s t q : ℕ) :
    size n s t q + (full n s t (q+1)).card ≤
    (usedLayer n s t q).card + 2*size n s t (q+1) := by
  have a := full_le n s t (q+1)
  have b := mass_eq n s t q
  have k := size_upper n s t (q+1)
  rw [pow_succ,Nat.mul_assoc] at k
  have h := b.le.trans (Nat.add_le_add_right k _)
  rw [add_comm (2^q * _),← Nat.mul_add] at h
  apply le_of_le_of_eq _ (Nat.sub_add_cancel (by omega :
    (full n s t (q+1)).card ≤ (usedLayer n s t q).card + 2*size n s t (q+1)))
  apply Nat.add_le_add_right
  apply rounded_le.mpr
  rw [Nat.mul_sub]
  omega

end Binary.Cut

namespace Binary.Cut
open Finset OMA.S_oeis_a352923

lemma mem_full {n s t q i : ℕ} : i ∈ full n s t q ↔
    i ∈ positions n s 0 ∧ q ≤ (if i < t then blk n i else height n t i) := by
  rw [full,mem_filter,cell]
  by_cases b : i < t
  · rw [ite_eq_left b,ite_eq_left b]
    by_cases h : q ≤ blk n i
    · simp [h]
    · simp [h]
  · rw [ite_eq_right b,ite_eq_right b]
    rw [Nat.pow_le_pow_iff_right (by decide : 1 < 2)]
    simp

lemma earlier_jump {n t i j : ℕ} (ht : i < t) (hi : c i < 2^n) (hj : c j < 2^n)
    (sub : face n j ⊆ remFace n i) (ne : face n j ≠ remFace n i) :
    blk n i < height n t j := by
  have a := bits_sub.mp (sub.trans (rem_sub hi))
  have d := disjoint_residue hi (y:=opp n (c i)) (Nat.mod_eq_of_lt (opp_lt hi))
  have d' : c i &&& opp n (c j) = 0 := by
    rw [← a,Nat.and_comm (opp n (c j)),← Nat.and_assoc,d,Nat.zero_and]
  have r : opp n (c j) < c (i+1) % 2^n := by
    have v := bits_sub.mp sub
    exact lt_of_le_of_ne (v ▸ Nat.and_le_right) (fun h => ne (congrArg bits h))
  by_contra! bad
  let y := 2^n*height n t j + opp n (c j)
  have ok : y &&& c i = 0 := by
    unfold y
    rw [Nat.and_comm,low_compat hi,column_mod hj,d']
  have small : y < c (i+1) := by
    have h := Nat.mul_le_mul_left (2^n) bad
    unfold blk at h
    have := Nat.mod_add_div (c (i+1)) (2^n)
    unfold y
    omega
  obtain ⟨k,hk,e⟩ := before ok small
  exact absent n t (opp n (c j)) k (hk.trans_lt ht) e

lemma layer {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t q : ℕ) :
    ∃ C D : Finset (Finset ℕ),
      (∀ x ∈ C, x ⊆ range n) ∧ (∀ x ∈ D, x ⊆ range n) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      C.card = (usedLayer n s t q).card ∧ D.card = (full n s t (q+1)).card := by
  let C := (usedLayer n s t q).image (remFace n)
  let D := (full n s t (q+1)).image (face n)
  have hc : ∀ x ∈ C, x ⊆ range n := by
    intro x hx
    obtain ⟨i,_,rfl⟩ := mem_image.mp hx
    exact bits_low (Nat.mod_lt _ (by positivity))
  have hd : ∀ x ∈ D, x ⊆ range n := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact bits_low (opp_lt (mem_pos.mp (mem_full.mp hi).1).2.1)
  have cs : C.card = (usedLayer n s t q).card := by
    apply card_image_iff.mpr
    intro i hi j hj h
    exact inject_by_rem (mem_filter.mp hi).2.2 (mem_filter.mp hj).2.2 h
  refine ⟨C,D,hc,hd,?_,cs,card_image_of_injective _ (face_inj n)⟩
  intro x hx y hy
  obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
  obtain ⟨j,js,jl,rfl⟩ := face_exists hn hs (hy.le.trans (hc _ (mem_image_of_mem _ hi)))
  obtain ⟨a,it,eq⟩ := mem_filter.mp hi
  have il := (mem_pos.mp a).2.1
  have sub := hy.le.trans (rem_sub il)
  have ne : face n j ≠ face n i := fun e => hy.ne
    (Subset.antisymm hy.le (by rw [e]; exact rem_sub il))
  refine mem_image.mpr ⟨j,mem_full.mpr ⟨mem_pos.mpr ⟨js,jl,Nat.zero_le _⟩,?_⟩,rfl⟩
  rw [← eq]
  split
  · exact jump il sub ne hy.le
  · exact earlier_jump it il jl hy.le hy.ne

lemma initial {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t : ℕ) :
    2^n ≤ 2*size n s t 1 := by
  have h : (usedLayer n s t 0).card ≤ (full n s t 1).card := by
    let u := fun i => bits (c i)
    rw [← card_image_of_injective _ (show Function.Injective u from bits_inj.comp injective),
        ← card_image_of_injective _ (face_inj n)]
    apply card_le_card
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨a,it,eq⟩ := mem_filter.mp hi
    have il := (mem_pos.mp a).2.1
    obtain ⟨j,js,e⟩ := appears hn hs (opp_lt il)
    have jl := e.trans_lt (opp_lt il)
    have ej : opp n (c j) = c i := by rw [e,opp_opp]
    refine mem_image.mpr ⟨j,mem_full.mpr ⟨mem_pos.mpr ⟨js,jl,Nat.zero_le _⟩,?_⟩,
      congrArg bits ej⟩
    split
    · have lt : c (i+1) < 2^n := by
        exact (Nat.div_eq_zero_iff_lt (by positivity : 0 < 2^n)).mp eq
      have ij := (return_iff jl (show c i % 2^n = opp n (c j) by rw [ej,Nat.mod_eq_of_lt il])).mp lt
      have k := (return_iff il (show c j % 2^n = opp n (c i) by rw [Nat.mod_eq_of_lt jl,e])).not.mpr (not_lt_of_ge ij.le)
      rw [blk,Nat.le_div_iff_mul_le (by positivity),one_mul]
      exact le_of_not_gt k
    · have v := absent n t (opp n (c j)) i it
      unfold height
      by_contra! bad
      have z := Nat.eq_zero_of_le_zero (Nat.le_of_lt_succ bad)
      rw [z,Nat.mul_zero,zero_add,ej] at v
      exact v rfl
  have g : (positions n s 0).image c = range (2^n) := by
    ext y
    constructor
    · intro h
      obtain ⟨i,hi,rfl⟩ := mem_image.mp h
      exact mem_range.mpr (mem_pos.mp hi).2.1
    · intro hy
      obtain ⟨i,hi,rfl⟩ := appears hn hs (mem_range.mp hy)
      exact mem_image.mpr ⟨i,mem_pos.mpr ⟨hi,mem_range.mp hy,Nat.zero_le _⟩,rfl⟩
  have k := congrArg Finset.card g
  rw [card_image_of_injective _ injective,card_range] at k
  have a : size n s t 0 = 2^n := by
    simp [size,rounded,massAt,cell,k]
  have step := size_step n s t 0
  rw [a,zero_add] at step
  omega

end Binary.Cut

namespace Binary.Cut
open Finset OMA.S_oeis_a352923

noncomputable def profile {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t : ℕ) :
    Growth n where
  count q := min (size n s t q) (2^(n-1))
  anti := by
    intro a b h
    exact min_le_min (size_anti n s t h) le_rfl
  start := by
    have a := initial hn hs t
    have b : 2^n = 2^(n-1)*2 := by rw [← pow_succ,Nat.sub_add_cancel hn]
    omega
  cap := by
    exact (min_le_right _ _).trans (Nat.pow_le_pow_right (by decide) (by omega))
  layer q := by
    have cap : 2*min (size n s t q) (2^(n-1)) ≤ 2^n := by
      have b : 2^n = 2^(n-1)*2 := by rw [← pow_succ,Nat.sub_add_cancel hn]
      omega
    by_cases h : size n s t (q+1) ≤ 2^(n-1)
    · obtain ⟨C,D,hc,hd,cl,cs,ds⟩ := layer hn hs t q
      have a := full_le n s t (q+1)
      have b := size_step n s t q
      refine ⟨C,D,size n s t (q+1) - D.card,hc,hd,cl,?_,?_,Or.inr cap⟩ <;> omega
    · refine ⟨∅,∅,2^(n-1),by simp,by simp,by simp,?_,?_,Or.inr cap⟩ <;>
        simp only [card_empty] <;> omega

lemma processed_lt {n t i : ℕ} (ht : c t < 2^n) (it : i < t) (hi : c i < 2^n) :
    blk n i < gap n t 0 := by
  let g := gap n t 0
  have fresh0 : ∀ j < t, c j ≠ 2^n*g := by
    simpa only [Nat.add_zero] using absent n t 0
  have pos : 1 ≤ g := by
    have a := fresh0 0 (by omega)
    by_contra! bad
    rw [show g=0 by omega,Nat.mul_zero] at a
    exact a c0
  have big : 2^n ≤ 2^n*g := by simpa using Nat.mul_le_mul_left (2^n) pos
  have av : Available i (2^n*g) := by
    refine ⟨fun j hj => fresh0 j (hj.trans_lt it),?_⟩
    rw [Nat.and_comm,low_compat hi,Nat.mul_mod_right,Nat.and_zero]
  have lt : c (i+1) < 2^n*g := by
    apply lt_of_le_of_ne ((step i).2 av)
    by_cases e : i+1=t
    · rw [e]; omega
    exact fresh0 _ (by omega)
  rw [blk,Nat.div_lt_iff_lt_mul (by positivity),Nat.mul_comm]
  exact lt

lemma gap_power {n s t : ℕ} (hs : c s = 2^n-1) (ts : t ≤ s) :
    2^(gap n t 0) ≤ power n s t := by
  have pos : 0 < 2^n := by positivity
  have mem : s ∈ (positions n s 0).filter (fun i => t ≤ i) :=
    mem_filter.mpr ⟨mem_pos.mpr ⟨le_rfl,by omega,Nat.zero_le _⟩,ts⟩
  have eq : height n t s = gap n t 0 := by simp [height,opp,hs]
  rw [← eq]
  exact single_le_sum (f:=fun i => 2^(height n t i)) (fun _ _ => Nat.zero_le _) mem

lemma at_gap {n s t q : ℕ} (hs : c s = 2^n-1) (ts : t ≤ s) (ht : c t < 2^n)
    (h : power n s t < 2^(q+1)) : size n s t q ≤ 2 := by
  have le : gap n t 0 ≤ q := by
    have a := (gap_power hs ts).trans_lt h
    rw [Nat.pow_lt_pow_iff_right (by decide : 1 < 2)] at a
    omega
  have a : massAt n s t q ≤ power n s t := by
    unfold massAt power
    rw [sum_filter]
    refine sum_le_sum ?_
    intro i hi
    by_cases it : i < t
    · have small := (processed_lt ht it (mem_pos.mp hi).2.1).trans_le le
      simp [cell,it,small.not_ge,not_le.mpr it]
    · rw [cell,ite_eq_right it,ite_eq_left (not_lt.mp it)]
      exact Nat.pow_le_pow_right (by decide) (min_le_left _ _)
  apply rounded_le.mpr
  rw [← pow_succ]
  exact a.trans h.le

/-- All low-visit cuts retain an exponentially large column potential. -/
theorem potential_bound {n s t : ℕ} (hn : 3 ≤ n) (hs : c s = 2^n-1)
    (ts : t ≤ s) (ht : c t < 2^n) : 2^(7*n/20+1) ≤ power n s t := by
  by_contra! h
  have sm := at_gap (q:=7*n/20) hs ts ht h
  have u : (profile (by omega : 1 ≤ n) hs t).count (7*n/20) ≤ 2 :=
    (min_le_left _ _).trans sm
  have := Growth.bound hn (profile (by omega : 1 ≤ n) hs t) u
  omega

#check potential_bound
#print potential_bound
#print axioms potential_bound

end Binary.Cut

namespace Binary.Cut
open Finset OMA.S_oeis_a352923

/-- Increase in the column of the current term if its opposite low word is pending. -/
noncomputable def credit (n t : ℕ) : ℕ :=
  if c (t+1) < 2^n then
    2^gap n (t+1) (c t % 2^n) - 2^gap n t (c t % 2^n)
  else 0

noncomputable def debit (n t : ℕ) : ℕ :=
  if c t < 2^n then 2^height n t t else 0

lemma gap_mono {a b : ℕ} (h : a ≤ b) (n d : ℕ) : gap n a d ≤ gap n b d :=
  gap_le fun j hj => absent n b d j (hj.trans_le h)

lemma gap_same {n d t : ℕ} (hd : d < 2^n) (ne : c t % 2^n ≠ d) :
    gap n (t+1) d = gap n t d := by
  refine le_antisymm (gap_le ?_) (gap_mono (Nat.le_succ t) _ _)
  intro i hi e
  by_cases h : i=t
  · subst i
    apply ne
    rw [e,Nat.mul_add_mod,Nat.mod_eq_of_lt hd]
  exact absent n t d i (by omega) e

lemma one_column {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t : ℕ) :
    ∃ j ∈ positions n s 0, c t % 2^n = opp n (c j) := by
  have p := Nat.mod_lt (c t) (show 0 < 2^n by positivity)
  obtain ⟨j,hj,e⟩ := appears hn hs (opp_lt p)
  exact ⟨j, mem_pos.mpr ⟨hj,e.trans_lt (opp_lt p),Nat.zero_le _⟩,by rw [e,opp_opp]⟩

lemma height_incr {n t i : ℕ} (hi : c i < 2^n) (lt : t < i)
    (h : c t % 2^n = opp n (c i)) :
    2^height n (t+1) i = 2^height n t i + credit n t := by
  have le := Nat.pow_le_pow_right (by decide : 0 < 2)
    (gap_mono (Nat.le_succ t) n (opp n (c i)))
  rw [credit,ite_eq_left ((return_iff hi h).mpr lt),h,height,height]
  rw [Nat.succ_eq_add_one] at le
  omega

lemma edge {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t : ℕ) :
    power n s (t+1) + debit n t = power n s t + credit n t := by
  let A := positions n s 0
  let L := A.filter fun i => t ≤ i
  let R := A.filter fun i => t+1 ≤ i
  have remove : (∑ i ∈ R, 2^height n t i) + debit n t = power n s t := by
    change _ = ∑ i ∈ L, 2^height n t i
    by_cases small : c t < 2^n
    · have ts : t ≤ s := by
        obtain ⟨j,hj,e⟩ := appears hn hs small
        rwa [← injective e]
      have eq : L = insert t R := by
        ext i
        simp only [L,R,mem_insert,mem_filter]
        have : t ∈ A := mem_pos.mpr ⟨ts,small,Nat.zero_le _⟩
        by_cases e : i=t
        · simp [e,this]
        · have u : t ≤ i ↔ t+1 ≤ i := by omega
          simp [e,u]
      have nt : t ∉ R := by simp [R]
      rw [eq,sum_insert nt,debit,ite_eq_left small,add_comm]
    · have eq : L=R := by
        ext i
        simp only [L,R,mem_filter]
        by_cases e : i=t
        · subst i
          have : t ∉ A := fun h => small (mem_pos.mp h).2.1
          simp [this]
        · have u : t ≤ i ↔ t+1 ≤ i := by omega
          rw [u]
      rw [eq,debit,ite_eq_right small,add_zero]
  obtain ⟨j,hj,eq⟩ := one_column hn hs t
  have aux : ∀ i ∈ R, i ≠ j → 2^height n (t+1) i = 2^height n t i := by
    intro i hi ne
    have il := (mem_pos.mp (mem_filter.mp hi).1).2.1
    have v : c t % 2^n ≠ opp n (c i) := by
      intro bad
      exact ne (face_inj n (congrArg bits (bad.symm.trans eq)))
    rw [height,height,gap_same (opp_lt il) v]
  have inc : power n s (t+1) = (∑ i ∈ R, 2^height n t i) + credit n t := by
    change (∑ i ∈ R, 2^height n (t+1) i) = _
    by_cases lt : t < j
    · have jR : j ∈ R := mem_filter.mpr ⟨hj,lt⟩
      have same : (∑ i ∈ R.erase j, 2^height n (t+1) i) =
          ∑ i ∈ R.erase j, 2^height n t i := by
        apply sum_congr rfl
        intro i hi
        exact aux i (mem_erase.mp hi).2 (mem_erase.mp hi).1
      rw [← add_sum_erase R _ jR,← add_sum_erase R (fun i => 2^height n t i) jR,
          same,height_incr (mem_pos.mp hj).2.1 lt eq]
      omega
    · have neg := (return_iff (mem_pos.mp hj).2.1 eq).not.mpr lt
      rw [credit,ite_eq_right neg,add_zero]
      apply sum_congr rfl
      intro i hi
      exact aux i hi (by have := (mem_filter.mp hi).2; omega)
  omega

lemma zero_power {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    power n s 0 = 2^n := by
  have z : ∀ i, height n 0 i = 0 := fun _ =>
    Nat.eq_zero_of_le_zero (gap_le fun _ h => (Nat.not_lt_zero _ h).elim)
  have g : (positions n s 0).image c = range (2^n) := by
    ext y
    constructor
    · intro h
      obtain ⟨i,hi,rfl⟩ := mem_image.mp h
      exact mem_range.mpr (mem_pos.mp hi).2.1
    · intro hy
      obtain ⟨i,hi,rfl⟩ := appears hn hs (mem_range.mp hy)
      exact mem_image.mpr ⟨i,mem_pos.mpr ⟨hi,mem_range.mp hy,Nat.zero_le _⟩,rfl⟩
  have k := congrArg Finset.card g
  rw [card_image_of_injective _ injective,card_range] at k
  simp [power,z,k]

end Binary.Cut

namespace Binary.Cut
open Finset OMA.S_oeis_a352923

lemma low_cost {n i : ℕ} (hn : 1 ≤ n) (hi : c i < 2^n) :
    debit n i = 2^(blk n i) := by
  have a : height n i i ≤ blk n i := by
    apply gap_le
    intro j hj e
    have incl : c (i+1) &&& c j = c (i+1) := by
      rw [e]
      exact high_subset hi (step i).1.2
    have := submask incl
    omega
  have b : blk n i ≤ height n i i := by
    by_contra! bad
    obtain ⟨j,e,h⟩ := (column_iff hn hi (blk n i)).mp le_rfl (height n i i) bad
    have lt := (return_iff hi (j:=j) (by rw [e,column_mod hi])).mp h
    exact absent n i (opp n (c i)) j lt e
  rw [debit,ite_eq_left hi,a.antisymm b]

lemma new_row {n t : ℕ} (hi : c t < 2^n) :
    gap n (t+1) (c (t+1)%2^n) = blk n t := by
  have hp : 0 < 2^n := by positivity
  apply le_antisymm
  · apply gap_le
    intro j hj e
    rw [blk,Nat.div_add_mod] at e
    exact hj.ne (injective e)
  · by_contra! h
    let g := gap n (t+1) (c (t+1)%2^n)
    let y := 2^n*g + c (t+1)%2^n
    have small : y < c (t+1) := by
      have k := Nat.mul_lt_mul_of_pos_left h hp
      have u := Nat.div_add_mod (c (t+1)) (2^n)
      unfold blk at k
      unfold y g
      omega
    have dis : y &&& c t = 0 := by
      unfold y
      rw [Nat.and_comm,low_compat hi,Nat.mul_add_mod,Nat.mod_mod,← low_compat hi,
          Nat.and_comm,(step t).1.2]
    obtain ⟨j,hj,e⟩ := before dis small
    exact absent n (t+1) (c (t+1)%2^n) j (Nat.lt_succ_of_le hj) e

lemma fill {n t : ℕ} (e : gap n t (c t%2^n) = c t / 2^n) :
    c t / 2^n + 1 ≤ gap n (t+1) (c t%2^n) := by
  have le := gap_mono (Nat.le_succ t) n (c t%2^n)
  rw [e] at le
  apply Nat.succ_le_of_lt
  refine lt_of_le_of_ne le ?_
  intro eq
  have a := absent n (t+1) (c t%2^n) t (Nat.lt_succ_self _)
  rw [← eq,Nat.div_add_mod] at a
  exact a rfl

lemma low_credit {n t : ℕ} (hi : c t < 2^n) (next : c (t+1) < 2^n) :
    credit n t = 1 := by
  have g : gap n t (c t % 2^n) = 0 := by
    apply Nat.eq_zero_of_le_zero
    apply gap_le
    intro j hj e
    rw [Nat.mul_zero,zero_add,Nat.mod_eq_of_lt hi] at e
    exact hj.ne (injective e)
  have lo := fill (n:=n) (t:=t) (by rw [g,(Nat.div_eq_zero_iff_lt (by positivity : 0 < 2^n)).mpr hi])
  have up : gap n (t+1) (c t % 2^n) ≤ 1 := by
    apply gap_le
    intro j hj e
    rw [Nat.mod_eq_of_lt hi] at e
    have small : c t < c j := by rw [e,Nat.mul_one]; omega
    have sub : c t &&& c j = c t := by
      rw [low_compat hi,e,Nat.mul_add_mod,Nat.mod_eq_of_lt hi,Nat.and_self]
    have a := submask sub
    have : j=t := by omega
    rw [this] at small
    exact lt_irrefl _ small
  rw [Nat.div_eq_of_lt hi] at lo
  have e : gap n (t+1) (c t%2^n) = 1 := le_antisymm up lo
  rw [credit,ite_eq_left next,g,e]
  decide

theorem low_low {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) {t : ℕ}
    (hi : c t < 2^n) (next : c (t+1) < 2^n) :
    power n s (t+1) = power n s t := by
  have a := edge hn hs t
  have small : blk n t = 0 := (Nat.div_eq_zero_iff_lt (by positivity : 0 < 2^n)).mpr next
  rw [low_cost hn hi,small,low_credit hi next,pow_zero] at a
  omega

theorem isolated {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) {t : ℕ}
    (hi : c t < 2^n) (mid : 2^n ≤ c (t+1)) (next : c (t+2) < 2^n) :
    power n s t ≤ power n s (t+2) := by
  have a := edge hn hs t
  have b := edge hn hs (t+1)
  have g := new_row hi
  have grow := Nat.pow_le_pow_right (by decide : 0 < 2) (fill (n:=n) (t:=t+1) g)
  rw [pow_succ] at grow
  rw [low_cost hn hi,credit,ite_eq_right mid.not_gt] at a
  rw [debit,ite_eq_right mid.not_gt,credit,ite_eq_left next,g] at b
  unfold blk at a b
  change power n s t ≤ power n s (t+1+1)
  omega

theorem isolated_prefix {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) {t : ℕ}
    (ht : c t < 2^n) (h : ∀ j < t, c j < 2^n ∨ c (j+1) < 2^n) :
    2^n ≤ power n s t := by
  induction t using Nat.strong_induction_on with
  | ind i ih =>
    cases i with
    | zero => exact (zero_power hn hs).ge
    | succ i =>
      by_cases a : c i < 2^n
      · rw [low_low hn hs a ht]
        exact ih i (by omega) a fun j hj => h j (by omega)
      cases i with
      | zero => simp at a
      | succ i =>
        have l := (h i (by omega)).resolve_right a
        exact (ih i (by omega) l (fun j hj => h j (by omega))).trans
          (isolated hn hs l (not_lt.mp a) ht)

end Binary.Cut
namespace Binary.Cut
open Finset OMA.S_oeis_a352923

lemma adjacent {n j : ℕ} (a : c j < 2^(n+1)) (b : c (j+1) < 2^(n+1)) :
    c j < 2^n ∨ c (j+1) < 2^n := by
  by_contra! h
  have bad := congrArg (fun x : ℕ => x.testBit n) (step j).1.2
  simp [Nat.testBit_and,Nat.testBit_of_two_pow_le_and_two_pow_add_one_gt h.1 a,
    Nat.testBit_of_two_pow_le_and_two_pow_add_one_gt h.2 b] at bad

theorem first_two_rows {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) {t : ℕ}
    (ht : c t < 2^n) (h : ∀ j < t, c j < 2^(n+1)) :
    2^n ≤ power n s t := by
  apply isolated_prefix hn hs ht
  intro j hj
  apply adjacent (h j hj)
  rcases eq_or_lt_of_le (Nat.succ_le_of_lt hj) with eq|lt
  · rw [show j+1=t from eq]
    exact ht.trans (Nat.pow_lt_pow_right (by decide : 1 < 2) (Nat.lt_succ_self n))
  · exact h _ lt

noncomputable def remain (n s t : ℕ) :=
  ((positions n s 0).filter fun i => t ≤ i).card

lemma ceiling {n s t q : ℕ} (h : ∀ j < t, c j ≠ 2^n*q) :
    power n s t ≤ remain n s t * 2^q := by
  unfold power remain
  rw [← smul_eq_mul,← sum_const]
  apply sum_le_sum
  intro i hi
  apply Nat.pow_le_pow_right (by decide : 0 < 2)
  have l := (mem_pos.mp (mem_filter.mp hi).1).2.1
  apply gap_le
  intro j hj eq
  have sub : 2^n*q &&& c j = 2^n*q := by
    rw [eq,Nat.two_pow_add_eq_or_of_lt (opp_lt l)]
    apply Nat.eq_of_testBit_eq
    intro k
    simp only [Nat.testBit_and,Nat.testBit_or]
    cases (2^n*q).testBit k <;> simp
  obtain ⟨k,hk,e⟩ := sub_appears (bits_sub.mpr sub)
  exact h k (hk.trans_lt hj) e

theorem before_two {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) {t : ℕ}
    (ht : c t < 2^n) (h : ∀ j < t, c j < 2^(n+1)) :
    2^n ≤ remain n s t * 4 := by
  apply (first_two_rows hn hs ht h).trans
  apply ceiling (q:=2)
  intro j hj
  rw [← pow_succ]
  exact (h j hj).ne

#check edge
#check isolated_prefix
#check first_two_rows
#check before_two
#print axioms edge
#print axioms isolated_prefix
#print axioms first_two_rows
#print axioms before_two
end Binary.Cut
namespace Binary.Cut
open Finset OMA.S_oeis_a352923

/-! Charges on maximal runs with at least two high terms. -/
noncomputable def charge (n t : ℕ) : ℕ :=
  if c t < 2^n ∧ 2^n ≤ c (t+1) ∧ 2^n ≤ c (t+2) then 2^blk n t else 0

noncomputable def rebate (n t : ℕ) : ℕ :=
  if 2^n ≤ c (t-1) ∧ 2^n ≤ c t ∧ c (t+1) < 2^n ∧
      gap n t (c t % 2^n) = c t / 2^n then 2^(c t / 2^n) else 0

noncomputable def transit (n t : ℕ) : ℕ :=
  if c (t-1) < 2^n ∧ 2^n ≤ c t ∧ c (t+1) < 2^n then 2^(c t / 2^n) else 0

noncomputable def direct (n t : ℕ) : ℕ :=
  if c t < 2^n ∧ c (t+1) < 2^n then 1 else 0

lemma outgoing {n : ℕ} (hn : 1 ≤ n) (t : ℕ) :
    debit n t = direct n t + charge n t + transit n (t+1) := by
  by_cases a : c t < 2^n
  · rw [low_cost hn a]
    by_cases b : c (t+1) < 2^n
    · simp [blk,direct,charge,transit,a,b,Nat.div_eq_of_lt b,b.not_ge]
    by_cases d : c (t+1+1) < 2^n
    · simp [blk,direct,charge,transit,a,b,not_lt.mp b,show t+2=t+1+1 from rfl,d,d.not_ge]
    · simp [blk,direct,charge,transit,a,b,not_lt.mp b,show t+2=t+1+1 from rfl,d,not_lt.mp d]
  · simp [debit,direct,charge,transit,a]

lemma covered_credit {n t : ℕ} (a : c (t+1) < 2^n)
    (g : gap n t (c t % 2^n) = c t / 2^n) : 2^(c t / 2^n) ≤ credit n t := by
  have grow := Nat.pow_le_pow_right (by decide : 0 < 2) (fill g)
  rw [pow_succ] at grow
  rw [credit,ite_eq_left a,g]
  omega

lemma incoming (n t : ℕ) :
    direct n t + transit n t + rebate n t ≤ credit n t := by
  by_cases a : c (t+1) < 2^n
  · by_cases b : c t < 2^n
    · simp [low_credit b a,direct,transit,rebate,a,b,b.not_ge]
    have h := not_lt.mp b
    by_cases z : c (t-1) < 2^n
    · have e : t-1+1=t := by
        have : t ≠ 0 := by
          intro eq
          simp [eq] at b
        omega
      have g := new_row z
      rw [blk,e] at g
      simpa [direct,transit,rebate,z,z.not_ge,b,h,a] using covered_credit a g
    by_cases g : gap n t (c t % 2^n) = c t / 2^n
    · simpa [direct,transit,rebate,z,not_lt.mp z,b,h,a,g] using covered_credit a g
    · simp [direct,transit,rebate,b,z,g]
  · simp [direct,transit,rebate,a]

theorem excursion_bound {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (t : ℕ) :
    2^n + ∑ i ∈ range t, rebate n i ≤
    power n s t + transit n t + ∑ i ∈ range t, charge n i := by
  induction t with
  | zero => simp [zero_power hn hs,transit]
  | succ t ih =>
    rw [sum_range_succ,sum_range_succ]
    have a := edge hn hs t
    rw [outgoing hn] at a
    have b := incoming n t
    omega

theorem final_power {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    power n s s = 2^(c (s+1) / 2^n) := by
  have h : c s < 2^n := by
    have : 0 < 2^n := by positivity
    omega
  have eq : ((positions n s 0).filter fun i => s ≤ i) = {s} := by
    ext i
    rw [mem_filter,mem_singleton]
    constructor
    · exact fun a => le_antisymm (mem_pos.mp a.1).1 a.2
    · rintro rfl
      exact ⟨mem_pos.mpr ⟨le_rfl,h,Nat.zero_le _⟩,le_rfl⟩
  have a := low_cost hn h
  rw [debit,ite_eq_left h] at a
  rw [power,eq,sum_singleton]
  exact a

theorem sufficient_rebates {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (budget : ∑ i ∈ range s, charge n i < (∑ i ∈ range s, rebate n i) + 2^(n-1)) :
    n ≤ c (s+1) / 2^n := by
  have h : c s < 2^n := by
    have : 0 < 2^n := by positivity
    omega
  have z : transit n s = 0 := by simp [transit,h.not_ge]
  have a := excursion_bound hn hs s
  rw [final_power hn hs,z] at a
  have mul : 2^n = 2^(n-1)*2 := by rw [← pow_succ,Nat.sub_add_cancel hn]
  have cmp : 2^(n-1) < 2^(c (s+1) / 2^n) := by omega
  rw [Nat.pow_lt_pow_iff_right (by decide : 1 < 2)] at cmp
  omega

#check excursion_bound
#print axioms excursion_bound
#check final_power
#print axioms final_power
#check sufficient_rebates
#print axioms sufficient_rebates
end Binary.Cut
namespace Binary
open OMA.S_oeis_a352923

theorem second_high_iff {n i : ℕ} (hi : c i < 2^n) :
    2^n ≤ c (i+2) ↔ c (i+1) % 2^n = opp n (c i) := by
  constructor
  · intro a
    have b : c i / 2^n < c (i+2) / 2^n := by
      rw [Nat.div_eq_of_lt hi]
      exact Nat.div_pos a (by positivity)
    have h := roof_covered b
    rw [Nat.mod_eq_of_lt hi] at h
    rw [h,opp_opp]
  · intro a
    exact not_lt.mp fun h => (show ¬ (i+1 < i) by omega) ((return_iff hi a).mp h)

def FirstZero (q k : ℕ) : Prop := q.testBit k = false ∧ ∀ j < k, q.testBit j = true

lemma FirstZero.unique {q k l : ℕ} (a : FirstZero q k) (b : FirstZero q l) : k=l := by
  rcases lt_trichotomy k l with h|h|h
  · have e := b.2 k h
    simp [a.1] at e
  · exact h
  · have e := a.2 l h
    simp [b.1] at e

theorem jump_structure {n i : ℕ} (hi : c i < 2^n) (hz : 2^n ≤ c (i+2)) :
    ∃ k u : ℕ, FirstZero (c (i+1)/2^n) k ∧
      u &&& c i = u ∧ c (i+2) = 2^(n+k) + u ∧ c (i+2)/2^n = 2^k := by
  let z := c (i+2)
  have nz : z ≠ 0 := ne_of_gt (lt_of_lt_of_le (by positivity : 0 < 2^n) hz)
  have h := (Nat.le_log2 nz).mpr hz
  obtain ⟨k,eq⟩ := Nat.exists_eq_add_of_le h
  have a : 2^(n+k) ≤ z := by rw [← eq]; exact Nat.log2_self_le nz
  have b : z < 2^(n+k+1) := by rw [← eq]; exact Nat.lt_log2_self
  have lb : c i < 2^(n+k) :=
    hi.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega))
  have oppEq := (second_high_iff lb).mp a
  have u := Nat.mod_lt z (by positivity : 0 < 2^(n+k))
  have overlap : z % 2^(n+k) &&& (c (i+1)%2^(n+k)) = 0 := by
    rw [← Nat.and_mod_two_pow,show z &&& c (i+1) = 0 from (step (i+1)).1.2,Nat.zero_mod]
  have sub := subset_opp u overlap
  rw [oppEq,opp_opp] at sub
  have decomp : z = 2^(n+k) + z % 2^(n+k) := by
    have l : 1 ≤ z/2^(n+k) := Nat.div_pos a (by positivity)
    have r : z/2^(n+k) < 2 := by
      rw [Nat.div_lt_iff_lt_mul (by positivity),mul_comm,← pow_succ]
      exact b
    have e := Nat.div_add_mod z (2^(n+k))
    rw [show z/2^(n+k)=1 by omega,mul_one] at e
    exact e.symm
  refine ⟨k,z%2^(n+k),?_,sub,decomp,?_⟩
  · constructor
    · have bit := congrArg (fun v : ℕ => v.testBit (n+k)) (step (i+1)).1.2
      have zbit : (c (i+2)).testBit (n+k) = true :=
        Nat.testBit_of_two_pow_le_and_two_pow_add_one_gt a b
      rw [Nat.testBit_div_two_pow,add_comm k n]
      simpa [Nat.testBit_and,zbit] using bit
    · intro j hj
      have bit := congrArg (fun v : ℕ => v.testBit (n+j)) oppEq
      have e : (c i).testBit (n+j) = false :=
        Nat.testBit_lt_two_pow (hi.trans_le (Nat.pow_le_pow_right (by decide : 0 < 2) (by omega)))
      rw [Nat.testBit_div_two_pow,add_comm j n]
      simpa [opp,Nat.testBit_mod_two_pow,Nat.testBit_xor,
        Nat.testBit_two_pow_sub_one,e,hj] using bit
  · have sm : z%2^(n+k) < 2^n := (show z%2^(n+k) ≤ c i by
      exact sub ▸ Nat.and_le_right).trans_lt hi
    change z / 2^n = 2^k
    rw [pow_add] at sm
    rw [decomp,pow_add,Nat.mul_add_div (by positivity),Nat.div_eq_of_lt sm,add_zero]

#check second_high_iff
#print axioms second_high_iff
#check jump_structure
#print axioms jump_structure
end Binary
namespace Binary.Cut
open Finset OMA.S_oeis_a352923

theorem proper_ceiling {n s t : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    (ht : c t < 2^n-1) :
    power n s t ≤ remain n s t * 2^(min (c (s-1)/2^n) (c (s+1)/2^n)) := by
  have ts : t < s := by
    obtain ⟨j,hj,e⟩ := appears hn hs (show c t < 2^n by omega)
    have := injective e
    by_contra! bad
    have h : t=s := by omega
    rw [h,hs] at ht
    omega
  have prev : c (s-1) &&& c s = 0 := by
    cases s with
    | zero => simp
    | succ s => exact (Nat.and_comm _ _).trans (step s).1.2
  apply ceiling
  intro j hj eq
  rcases min_choice (c (s-1)/2^n) (c (s+1)/2^n) with l|r
  · rw [l,mul_comm,← top_mult hs prev] at eq
    have := injective eq
    omega
  · rw [r,mul_comm,← top_mult hs (step s).1.2] at eq
    have := injective eq
    omega

theorem proper_budget {n s t : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1)
    (ht : c t < 2^n-1)
    (budget : remain n s t * 2^(n-2) + ∑ i ∈ range t, charge n i <
      2^n + ∑ i ∈ range t, rebate n i) :
    n ≤ max (c (s-1)/2^n) (c (s+1)/2^n) := by
  have h : 1 ≤ n := by omega
  have l : c t < 2^n := by omega
  have z : transit n t = 0 := by simp [transit,l.not_ge]
  have a := excursion_bound h hs t
  rw [z,add_zero] at a
  have big : remain n s t * 2^(n-2) < power n s t := by omega
  by_contra! bad
  have ne := neighbours_ne hs
  have small : min (c (s-1)/2^n) (c (s+1)/2^n) ≤ n-2 := by omega
  exact big.not_ge ((proper_ceiling h hs ht).trans
    (Nat.mul_le_mul_left _ (Nat.pow_le_pow_right (by decide : 0 < 2) small)))

#check proper_ceiling
#print axioms proper_ceiling
#check proper_budget
#print axioms proper_budget
end Binary.Cut
namespace Binary.Diagonal
open Finset OMA.S_oeis_a352923 Real

noncomputable def sectionAt (n s q d : ℕ) :=
  (positions n s q).filter fun i => face n i ⊆ range d

lemma section_start (n s q : ℕ) : sectionAt n s q n = positions n s q := by
  apply filter_true_of_mem
  exact fun _ hi => bits_low (opp_lt (mem_pos.mp hi).2.1)

lemma from_bits {d x : ℕ} (h : bits x ⊆ range d) : x < 2^d := by
  have u := mem_powerset.mpr h
  rw [← full_bits] at u
  obtain ⟨y,hy,e⟩ := mem_image.mp u
  rw [← bits_inj e]
  exact mem_range.mp hy

lemma trimmed {x : Finset ℕ} {k : ℕ} (h : x ⊆ range (k+1)) :
    x.erase k ⊆ range k := by
  intro j hj
  obtain ⟨ne,hx⟩ := mem_erase.mp hj
  have := mem_range.mp (h hx)
  exact mem_range.mpr (by omega)

lemma projection_bound (n k : ℕ) {A : Finset ℕ} {D : Finset (Finset ℕ)}
    (h : ∀ i ∈ A, (face n i).erase k ∈ D) : A.card ≤ 2 * D.card := by
  classical
  let F := fun i => (decide (k ∈ face n i), (face n i).erase k)
  have cap : A.card ≤ ((univ : Finset Bool) ×ˢ D).card := by
    apply card_le_card_of_injOn F
    · intro i hi
      exact mem_product.mpr ⟨mem_univ _,h i hi⟩
    intro i hi j hj e
    change F i = F j at e
    obtain ⟨a,b⟩ := Prod.mk.inj e
    apply face_inj n
    ext l
    by_cases eq : l=k
    · subst l
      have z := congrArg (fun u : Bool => u = true) a
      simpa only [decide_eq_true_eq] using z.to_iff
    · have h' : l ∈ (face n i).erase k ↔ l ∈ (face n j).erase k := by rw [b]
      simpa [eq] using h'
  simpa using cap

/-- Shrink the dimension at the same time as we raise the quotient.
    Upper-half remainders force the projection itself into the next layer. -/
theorem shrink {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) (q k : ℕ)
    (kn : k < n) :
    ∃ C D : Finset (Finset ℕ),
      (∀ x ∈ C, x ⊆ range k) ∧ (∀ x ∈ D, x ⊆ range k) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      (sectionAt n s q (k+1)).card ≤ C.card + 2 * D.card ∧
      D.card = (sectionAt n s (q+1) k).card := by
  classical
  let A := sectionAt n s q (k+1)
  let D := (sectionAt n s (q+1) k).image (face n)
  let B := A.filter fun i => (face n i).erase k ∈ D
  let C := (A \ B).image (remFace n)
  have cut {i} (hi : i ∈ A \ B) : c i < 2^n ∧ blk n i = q ∧ remFace n i ⊆ range k := by
    obtain ⟨ia,neg⟩ := mem_sdiff.mp hi
    obtain ⟨ip,small⟩ := mem_filter.mp ia
    obtain ⟨_,il,iq⟩ := mem_pos.mp ip
    have tr := trimmed small
    have sub : (face n i).erase k ⊆ range n :=
      tr.trans (range_mono (Nat.le_of_lt kn))
    obtain ⟨j,js,jl,e⟩ := face_exists hn hs sub
    have lt : blk n j ≤ q := by
      by_contra! bad
      have jD : j ∈ sectionAt n s (q+1) k :=
        mem_filter.mpr ⟨mem_pos.mpr ⟨js,jl,bad⟩,e.symm ▸ tr⟩
      exact neg (mem_filter.mpr ⟨ia,mem_image.mpr ⟨j,jD,e⟩⟩)
    have le : c (i+1) ≤ c (j+1) := by
      by_cases eq : face n j = face n i
      · rw [face_inj n eq]
      exact (next_of_face il (by rw [e]; exact erase_subset _ _) eq).le
    have eqi : blk n i = q := le_antisymm ((Nat.div_le_div_right le).trans lt) iq
    have eqj : blk n j = q := le_antisymm lt (iq.trans (Nat.div_le_div_right le))
    have cmp : c (i+1)%2^n ≤ c (j+1)%2^n := by
      have a := Nat.mod_add_div (c (i+1)) (2^n)
      have b := Nat.mod_add_div (c (j+1)) (2^n)
      unfold blk at eqi eqj
      rw [eqi] at a
      rw [eqj] at b
      omega
    have low : remFace n j ⊆ range k := (rem_sub jl).trans (e.symm ▸ tr)
    exact ⟨il,eqi,bits_low (cmp.trans_lt (from_bits low))⟩
  have hc : ∀ x ∈ C, x ⊆ range k := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact (cut hi).2.2
  have hd : ∀ x ∈ D, x ⊆ range k := by
    intro x hx
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    exact (mem_filter.mp hi).2
  have closed : ∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D := by
    intro x hx y hy
    obtain ⟨i,hi,rfl⟩ := mem_image.mp hx
    obtain ⟨il,ei,r⟩ := cut hi
    have yr := hy.le.trans r
    obtain ⟨j,js,jl,rfl⟩ := face_exists hn hs (yr.trans (range_mono kn.le))
    have ne : face n j ≠ face n i := fun eq =>
      hy.ne (Subset.antisymm hy.le (eq.symm ▸ rem_sub il))
    have h := jump il (hy.le.trans (rem_sub il)) ne hy.le
    rw [ei] at h
    exact mem_image.mpr ⟨j,mem_filter.mpr ⟨mem_pos.mpr ⟨js,jl,h⟩,yr⟩,rfl⟩
  have ce : C.card = (A \ B).card := by
    apply card_image_of_injOn
    exact fun _ hi _ hj e => inject_by_rem (cut hi).2.1 (cut hj).2.1 e
  have cp := projection_bound n k (A:=B) (D:=D) fun _ hi => (mem_filter.mp hi).2
  have sum := card_sdiff_add_card_eq_card (show B ⊆ A from filter_subset _ _)
  exact ⟨C,D,hc,hd,closed,show A.card ≤ C.card + 2*D.card by omega,
    card_image_of_injective _ (face_inj n)⟩

#check shrink
#print axioms shrink
end Binary.Diagonal
namespace Binary.Diagonal
open Finset OMA.S_oeis_a352923 Real

def Step (k w v : ℕ) := ∃ C D : Finset (Finset ℕ),
      (∀ x ∈ C, x ⊆ range k) ∧ (∀ x ∈ D, x ⊆ range k) ∧
      (∀ x ∈ C, ∀ y, y ⋖ x → y ∈ D) ∧
      w ≤ C.card + 2 * D.card ∧ D.card = v

lemma dual {k w v : ℕ} (h : Step k w v) {a : ℝ} (ha : 0 ≤ a)
    (vw : v < w) :
    ((w:ℝ)-v) * (log ((w:ℝ)-v) - (k+1:ℝ)*log (1+exp (-a))) ≤ a*(k+1:ℝ)*v := by
  obtain ⟨C,D,hC,hD,closed,count,rfl⟩ := h
  let y : ℝ := (w:ℝ)-D.card
  let z := log y - (k+1:ℝ)*log (1+exp (-a))
  have hy : 0 < y := sub_pos.mpr (by exact_mod_cast vw)
  change y*z ≤ _
  by_cases hz : z ≤ 0
  · exact (mul_nonpos_of_nonneg_of_nonpos hy.le hz).trans (by positivity)
  have top : exp z * (1+exp (-a))^(k+1) = y := by
    unfold z
    rw [exp_sub,exp_log hy]
    have h : exp ((k+1:ℝ)*log (1+exp (-a))) = (1+exp (-a))^(k+1) := by
      rw [← Nat.cast_add_one, exp_nat_mul,exp_log (by positivity)]
    rw [h,div_mul_cancel₀ _ (by positivity)]
  have yl : y ≤ (C.card:ℝ)+D.card := by
    unfold y
    have : (w:ℝ) ≤ C.card+2*(D.card:ℝ) := by exact_mod_cast count
    linarith only [this]
  have small := mul_le_mul_of_nonneg_right yl (show 0 ≤ z+1 by linarith)
  have total : (∑ x ∈ C, (x.card:ℝ)) + (∑ x ∈ D, ((x.card:ℝ)+1)) ≤ (D.card:ℝ)*(k+1:ℝ) := by
    exact_mod_cast rank_budget hC hD closed
  have c := expo_affine hC a z 0
  have d := expo_affine hD a z 1
  simp only [Nat.add_zero, Nat.cast_add, Nat.cast_one, pow_zero, pow_one, mul_one] at c d
  rw [pow_succ] at top
  linarith only [small,c,d,top,mul_le_mul_of_nonneg_left total ha]

noncomputable def L (w : ℕ) : ℝ := log (2*(w:ℝ)/3)

lemma fast {k w v : ℕ} (h : Step k w v) (hw : 0 < w)
    {x : ℝ} (h1 : 0 < x) (h2 : x ≤ 2048) (drop : (4096+x)*v ≤ x*w) :
    L w ≤ (k+1:ℝ) * (12*log 2 - (x*log x + (4096-x)*log (4096-x))/4096) := by
  have y : 0 < 4096-x := by linarith only [h2]
  have wp : (0:ℝ) < w := by exact_mod_cast hw
  have vp : (0:ℝ) ≤ v := by positivity
  have le : 3*(v:ℝ) ≤ w := by
    apply le_of_mul_le_mul_left _ h1
    linarith only [drop,mul_le_mul_of_nonneg_right h2 vp]
  have small : v < w := by
    have : (v:ℝ) < w := by linarith only [le,wp]
    exact_mod_cast this
  let a := log (4096-x) - log x
  have ha : 0 ≤ a := sub_nonneg.mpr (Real.log_le_log h1 (by linarith only [h2]))
  have e : log (1+exp (-a)) = 12*log 2 - log (4096-x) := by
    unfold a
    rw [neg_sub,exp_sub,exp_log h1,exp_log y]
    have z : 1+x/(4096-x)=2^(12:ℕ)/(4096-x) := by
      field_simp
      ring
    rw [z,Real.log_div (by positivity) y.ne',Real.log_pow]
    norm_num
  have bound := dual h ha small
  rw [e] at bound
  have extra : a*((k:ℝ)+1)*v ≤ a*(k+1:ℝ)*x*((w:ℝ)-v)/4096 := by
    have f : 4096*(v:ℝ) ≤ x*((w:ℝ)-v) := by linarith only [drop]
    linarith only [mul_le_mul_of_nonneg_left f
      (show 0 ≤ a*((k:ℝ)+1) by positivity)]
  have pos : 0 < (w:ℝ)-v := by linarith only [le,wp]
  refine (Real.log_le_log (show 0 < 2*(w:ℝ)/3 by positivity)
      (show 2*(w:ℝ)/3 ≤ (w:ℝ)-v by linarith only [le])).trans ?_
  apply le_of_mul_le_mul_left _ pos
  unfold a at extra
  linarith only [bound,extra]

end Binary.Diagonal

namespace Binary.Diagonal
open Real

noncomputable def ent (x : ℝ) : ℝ :=
  12*log 2 - (x*log x + (4096-x)*log (4096-x))/4096

structure Node where
  i : ℕ
  l : ℕ
  m : ℕ
  u : ℕ
  A : ℕ
  B : ℕ

def ok (a b : ℕ) (p : Node) : Bool :=
  let ⟨i,l,m,u,A,B⟩ := p
  decide (0 < i ∧ 2*i ≤ 4096 ∧ a ≤ A ∧ A ≤ 1000*B ∧
    2^l ≤ i^8192 ∧ 2^m ≤ (4096-i)^8192 ∧ (4096+i)^8192 ≤ 2^u ∧
    A*u ≤ A*l+(68719476736+B)*8192 ∧
    (A-a)*12*8192*4096+b*8192*4096 ≤ B*8192*4096+(A-a)*(i*l+(4096-i)*m))

lemma lower_log {x : ℝ} (_hx : 0 < x) (l : ℕ) (h : 2^l ≤ x^8192) :
    (l:ℝ)*log 2 ≤ 8192*log x := by
  have e := Real.log_le_log (by positivity) h
  rw [Real.log_pow,Real.log_pow] at e
  norm_num at e
  exact e

lemma upper_log {x : ℝ} (hx : 0 < x) (l : ℕ) (h : x^8192 ≤ 2^l) :
    8192*log x ≤ (l:ℝ)*log 2 := by
  have e := Real.log_le_log (by positivity) h
  rw [Real.log_pow,Real.log_pow] at e
  norm_num at e
  exact e

lemma support_ineq {a b : ℕ} {p : Node} (cert : ok a b p = true) :
    let x : ℝ := p.i
    let A : ℝ := p.A
    let B : ℝ := p.B
    0 < x ∧ x ≤ 2048 ∧ (a:ℝ) ≤ A ∧ A ≤ 1000*B ∧
    A*(log (4096+x)-log x) ≤ (68719476736+B)*log 2 ∧
    (A-a)*ent x ≤ (B-b)*log 2 := by
  rcases p with ⟨i,l,m,u,A,B⟩
  unfold ok at cert
  dsimp only at cert ⊢
  obtain ⟨hi,hi',ha,hb,hl,hm,hu,c,d⟩ := of_decide_eq_true cert
  have x : (0:ℝ) < i := by exact_mod_cast hi
  have y : (i:ℝ) ≤ 2048 := by exact_mod_cast (show i ≤ 2048 by omega)
  have z : 0 < 4096-(i:ℝ) := by linarith only [y]
  have l' := lower_log x l (by exact_mod_cast hl)
  have m' := lower_log z m (by
    have e := Nat.cast_le (α:=ℝ) |>.mpr hm
    push_cast [show i ≤ 4096 by omega] at e
    exact e)
  have u' := upper_log (by positivity : 0 < 4096+(i:ℝ)) u (by exact_mod_cast hu)
  have t : (0:ℝ) < log 2 := log_pos (by norm_num)
  have inc : (a:ℝ) ≤ A := by exact_mod_cast ha
  refine ⟨x,y,inc,by exact_mod_cast hb,?_,?_⟩
  · have e := Nat.cast_le (α:=ℝ) |>.mpr c
    push_cast at e
    linarith only [mul_le_mul_of_nonneg_right e t.le,
      mul_le_mul_of_nonneg_left l' (Nat.cast_nonneg (α:=ℝ) A),
      mul_le_mul_of_nonneg_left u' (Nat.cast_nonneg (α:=ℝ) A)]
  · have low : (i:ℝ)*l*log 2 + (4096-(i:ℝ))*m*log 2 ≤
        8192*((i:ℝ)*log i+(4096-(i:ℝ))*log (4096-(i:ℝ))) := by
      linarith only [mul_le_mul_of_nonneg_left l' x.le,mul_le_mul_of_nonneg_left m' z.le]
    have e := Nat.cast_le (α:=ℝ) |>.mpr d
    push_cast [ha,show i ≤ 4096 by omega] at e
    unfold ent
    linarith only [mul_le_mul_of_nonneg_right e t.le,
      mul_le_mul_of_nonneg_left low (sub_nonneg.mpr inc)]

inductive Route : ℕ → ℕ → ℕ → Prop
  | stop {d w : ℕ} (hd : 500 ≤ d) (hw : w ≤ 2) : Route d w 0
  | next {d w v r : ℕ} (e : Step d w v) (rest : Route d v r) : Route (d+1) w (r+1)

noncomputable def term (a b d w : ℕ) : ℝ :=
  (a:ℝ)*L w - (b:ℝ)*d*log 2

def Valid (a b : ℕ) : Prop :=
  ∀ {d w r : ℕ}, Route d w r → term a b d w ≤ (r:ℝ)*68719476736*log 2

lemma base_line : Valid 0 0 := by
  intro d w r _
  simp only [term,Nat.cast_zero,zero_mul,sub_zero]
  positivity

lemma end_line {a b d w : ℕ} (bound : (a:ℝ) ≤ 1000*(b:ℝ))
    (hd : 500 ≤ d) (hw : w ≤ 2) : term a b d w ≤ 0 := by
  have z : (0:ℝ) < log 2 := log_pos (by norm_num)
  have top : L w ≤ log 2 / 2 := by
    by_cases e : w=0
    · simp [L,e]
      positivity
    have h : (w:ℝ) ≤ 2 := by exact_mod_cast hw
    have pos : 0 < (w:ℝ) := by exact_mod_cast Nat.pos_of_ne_zero e
    have est : log ((4:ℝ)/3) ≤ log 2 / 2 := by
      have t := Real.log_le_log (by norm_num : (0:ℝ) < (4/3)^2)
        (show ((4:ℝ)/3)^2 ≤ 2 by norm_num)
      rw [Real.log_pow] at t
      norm_num at t
      linarith
    exact (Real.log_le_log (show 0 < 2*(w:ℝ)/3 by positivity) (by linarith only [h])).trans est
  have dd : (500:ℝ) ≤ d := by exact_mod_cast hd
  have cmp : (a:ℝ) ≤ 2*(b:ℝ)*d := by
    linarith only [bound,mul_le_mul_of_nonneg_left dd (Nat.cast_nonneg (α:=ℝ) b)]
  unfold term
  linarith only [mul_le_mul_of_nonneg_left top (Nat.cast_nonneg (α:=ℝ) a),
    mul_le_mul_of_nonneg_right cmp z.le]

end Binary.Diagonal

namespace Binary.Diagonal
open Real
lemma slow {x : ℝ} {w v : ℕ} (hw : 0 < w) (h : 0 < x)
    (small : x*w < (4096+x)*v) :
    L w - L v ≤ log (4096+x) - log x := by
  have wpos : (0:ℝ) < w := by exact_mod_cast hw
  have vpos : (0:ℝ) < v := by
    by_contra! bad
    have := mul_nonpos_of_nonneg_of_nonpos (show 0 ≤ 4096+x by positivity) bad
    exact (mul_pos h wpos).not_ge (small.le.trans this)
  unfold L
  rw [← Real.log_div (by positivity) (by positivity),← Real.log_div (by positivity) h.ne']
  apply Real.log_le_log (by positivity)
  rw [div_le_div_iff₀ (by positivity) h]
  linarith only [small]

lemma carry {a b : ℕ} (prior : Valid a b) (p : Node) (cert : ok a b p = true) :
    Valid p.A p.B := by
  obtain ⟨h1,h2,inc,cap,ratio,bend⟩ := support_ineq cert
  have z : 0 < log 2 := log_pos (by norm_num)
  intro d w r path
  induction path with
  | stop hd hw =>
    simp only [Nat.cast_zero,zero_mul]
    exact end_line cap hd hw
  | @next d w v r e rest ih =>
    by_cases hw : 0 < w
    · by_cases cut : (4096+(p.i:ℝ))*v ≤ (p.i:ℝ)*w
      · have head : term p.A p.B (d+1) w ≤ term a b (d+1) w := by
          have top : L w ≤ ((d:ℝ)+1)*ent p.i := fast e hw h1 h2 cut
          unfold term
          rw [Nat.cast_add_one]
          linarith only [mul_le_mul_of_nonneg_left top (sub_nonneg.mpr inc),
            mul_le_mul_of_nonneg_left bend (show 0 ≤ (d:ℝ)+1 by positivity)]
        exact head.trans (prior (.next e rest))
      · have gap := slow hw h1 (lt_of_not_ge cut)
        unfold term at ih ⊢
        rw [Nat.cast_add_one,Nat.cast_add_one]
        linarith only [ih,ratio,
          mul_le_mul_of_nonneg_left gap (Nat.cast_nonneg (α:=ℝ) p.A)]
    · have eq : w=0 := by omega
      simp only [term,L,eq,Nat.cast_zero,mul_zero,zero_div,Real.log_zero]
      exact le_trans (sub_nonpos.mpr (by positivity)) (by positivity)

def pass (A B : ℕ) : ℕ → ℕ → List Node → Bool
  | a,b,[] => decide (a=A ∧ b=B)
  | a,b,p::ps => ok a b p && pass A B p.A p.B ps

lemma advance {a b A B : ℕ} (prior : Valid a b) (rows : List Node)
    (cert : pass A B a b rows = true) : Valid A B := by
  induction rows generalizing a b with
  | nil =>
    obtain ⟨rfl,rfl⟩ := of_decide_eq_true (show decide (a=A ∧ b=B) = true from cert)
    exact prior
  | cons p ps ih =>
    rw [pass,Bool.and_eq_true] at cert
    exact ih (carry prior p cert.1) cert.2

#check carry
#print axioms carry
end Binary.Diagonal

namespace Binary.Diagonal
open Real Finset OMA.S_oeis_a352923

def block0 : List Node :=
  [ ⟨1,0,98301,98307,5728021461,18878465⟩,
    ⟨3,12984,98295,98313,6599947664,26486920⟩,
    ⟨5,19021,98289,98319,7102614361,33344756⟩,
    ⟨6,21176,98286,98322,7301079816,36517347⟩,
    ⟨8,24576,98280,98328,7637835756,43421548⟩,
    ⟨10,27213,98275,98333,7921302901,50428336⟩,
    ⟨11,28339,98272,98336,8048789017,53849053⟩,
    ⟨13,30314,98266,98342,8282624823,61089856⟩,
    ⟨15,32005,98260,98348,8493902305,68482326⟩,
    ⟨17,33484,98254,98353,8687860124,76030885⟩,
    ⟨18,34160,98251,98356,8779416752,79771049⟩,
    ⟨20,35405,98246,98362,8953203653,87510863⟩,
    ⟨22,36531,98240,98368,9116408963,95389122⟩,
    ⟨23,37057,98237,98371,9194694859,99312401⟩,
    ⟨25,38042,98231,98376,9345141578,107399730⟩,
    ⟨27,38952,98225,98382,9488424605,115615340⟩,
    ⟨29,39796,98220,98388,9625293325,123929823⟩,
    ⟨30,40197,98217,98391,9691706825,128080271⟩,
    ⟨32,40960,98211,98396,9820825728,136595837⟩,
    ⟨34,41676,98205,98402,9944989968,145208441⟩,
    ⟨35,42019,98202,98405,10005582424,149513815⟩,
    ⟨37,42675,98196,98411,10123558940,158291955⟩,
    ⟨39,43298,98190,98416,10238393830,167216518⟩,
    ⟨40,43597,98188,98419,10294336292,171649270⟩,
    ⟨42,44173,98182,98425,10403858282,180684343⟩,
    ⟨44,44723,98176,98431,10510633374,189836895⟩,
    ⟨46,45249,98170,98436,10615021071,199117711⟩,
    ⟨47,45503,98167,98439,10666067829,203736962⟩,
    ⟨49,45995,98161,98445,10766366082,213128368⟩,
    ⟨51,46468,98155,98451,10864585463,222630946⟩,
    ⟨52,46698,98152,98454,10912990239,227388847⟩,
    ⟨54,47144,98147,98459,11008317005,237040250⟩,
    ⟨56,47573,98141,98465,11101377310,246745688⟩,
    ⟨58,47988,98135,98471,11192911693,256568308⟩,
    ⟨59,48190,98132,98474,11238007284,261475203⟩,
    ⟨61,48584,98126,98479,11327261203,271453165⟩,
    ⟨63,48965,98120,98485,11414698975,281486801⟩,
    ⟨64,49152,98117,98488,11458108119,286531833⟩,
    ⟨66,49515,98112,98493,11543561270,296702940⟩,
    ⟨68,49868,98106,98499,11627656020,306956363⟩ ]
def block1 : List Node :=
  [ ⟨69,50041,98103,98502,11669314323,312095703⟩,
    ⟨71,50378,98097,98508,11751328850,322449241⟩,
    ⟨73,50707,98091,98513,11832773811,332962822⟩,
    ⟨75,51026,98085,98519,11912572837,343489787⟩,
    ⟨76,51183,98082,98522,11952241226,348778565⟩,
    ⟨78,51490,98076,98527,12030843803,359478339⟩,
    ⟨80,51789,98070,98533,12108136955,370214896⟩,
    ⟨81,51936,98067,98536,12146498743,375596685⟩,
    ⟨83,52224,98062,98542,12222368701,386440442⟩,
    ⟨85,52505,98056,98547,12297585411,397396743⟩,
    ⟨87,52780,98050,98553,12371827769,408412974⟩,
    ⟨88,52915,98047,98556,12408596981,413918629⟩,
    ⟨90,53181,98041,98561,12481983519,425104821⟩,
    ⟨92,53441,98035,98567,12554276224,436317807⟩,
    ⟨93,53568,98032,98570,12589882686,441888092⟩,
    ⟨95,53820,98026,98575,12661449506,453273836⟩,
    ⟨97,54066,98020,98581,12731807021,464652849⟩,
    ⟨98,54187,98017,98584,12766695705,470341285⟩,
    ⟨100,54426,98011,98590,12836185418,481852953⟩,
    ⟨102,54660,98005,98595,12905257804,493475125⟩,
    ⟨104,54890,98000,98601,12973577660,505139122⟩,
    ⟨105,55003,97997,98604,13007401568,510957318⟩,
    ⟨107,55226,97991,98609,13074992057,522757206⟩,
    ⟨109,55444,97985,98615,13141432689,534526027⟩,
    ⟨110,55552,97982,98618,13174598565,540442920⟩,
    ⟨112,55765,97976,98623,13240828510,552426135⟩,
    ⟨114,55975,97970,98629,13306467651,564467506⟩,
    ⟨116,56180,97964,98635,13371160527,576497412⟩,
    ⟨117,56282,97961,98637,13403915750,582629172⟩,
    ⟨119,56482,97955,98643,13467952825,594776081⟩,
    ⟨121,56679,97949,98649,13531632126,607012564⟩,
    ⟨122,56776,97946,98651,13563537841,613182826⟩,
    ⟨124,56968,97940,98657,13626475122,625508786⟩,
    ⟨126,57157,97934,98663,13689001278,637906937⟩,
    ⟨128,57344,97928,98668,13751788927,650509305⟩,
    ⟨129,57435,97925,98671,13782362508,656682981⟩,
    ⟨131,57617,97919,98677,13843950206,669267829⟩,
    ⟨133,57796,97913,98682,13905412352,681974612⟩,
    ⟨134,57885,97910,98685,13935999815,688334847⟩,
    ⟨136,58060,97904,98691,13996531857,701065975⟩ ]
def block2 : List Node :=
  [ ⟨138,58233,97898,98696,14057259622,713982261⟩,
    ⟨139,58318,97895,98699,14087099827,720364347⟩,
    ⟨141,58487,97889,98704,14147192073,733358178⟩,
    ⟨143,58653,97884,98710,14206343019,746280385⟩,
    ⟨145,58817,97878,98716,14265271581,759291676⟩,
    ⟨146,58899,97875,98718,14295303164,765957431⟩,
    ⟨148,59059,97869,98724,14353500663,779010057⟩,
    ⟨150,59218,97863,98730,14411820680,792224768⟩,
    ⟨151,59297,97860,98732,14441358314,798951626⟩,
    ⟨153,59452,97854,98738,14498889683,812185876⟩,
    ⟨155,59606,97848,98743,14556910391,825665110⟩,
    ⟨157,59757,97842,98749,14613849714,839022783⟩,
    ⟨158,59832,97839,98752,14642296002,845728393⟩,
    ⟨160,59981,97833,98757,14699550859,859354335⟩,
    ⟨162,60128,97827,98763,14756076838,872933991⟩,
    ⟨163,60200,97824,98766,14783904221,879650487⟩,
    ⟨165,60344,97818,98771,14840310540,893391078⟩,
    ⟨167,60487,97812,98777,14896356165,907168475⟩,
    ⟨168,60557,97809,98780,14923926703,913976682⟩,
    ⟨170,60697,97803,98785,14979818527,927902179⟩,
    ⟨172,60835,97796,98791,15034903775,941754675⟩,
    ⟨174,60972,97790,98796,15090423550,955838250⟩,
    ⟨175,61040,97787,98799,15117920678,962843443⟩,
    ⟨177,61174,97781,98804,15172817398,976948887⟩,
    ⟨179,61307,97775,98810,15227281252,991061450⟩,
    ⟨180,61373,97772,98813,15254450928,998131024⟩,
    ⟨182,61503,97766,98818,15308674394,1012357373⟩,
    ⟨184,61633,97760,98824,15362873509,1026693758⟩,
    ⟨186,61760,97754,98829,15416601388,1041020929⟩,
    ⟨187,61824,97751,98832,15443613270,1048252747⟩,
    ⟨189,61949,97745,98838,15496608689,1062554263⟩,
    ⟨191,62074,97739,98843,15550446096,1077197155⟩,
    ⟨192,62136,97736,98846,15577060248,1084463904⟩,
    ⟨194,62258,97730,98851,15630134589,1099067578⟩,
    ⟨196,62379,97724,98857,15682681785,1113636811⟩,
    ⟨197,62439,97721,98860,15708864691,1120923767⟩,
    ⟨199,62559,97715,98865,15761983584,1135818187⟩,
    ⟨201,62677,97709,98871,15814089468,1150537207⟩,
    ⟨203,62794,97703,98876,15866567432,1165470296⟩,
    ⟨204,62852,97700,98879,15892472104,1172868540⟩ ]
def block3 : List Node :=
  [ ⟨206,62967,97694,98884,15944562304,1187852891⟩,
    ⟨208,63082,97688,98890,15996543006,1202912421⟩,
    ⟨209,63138,97685,98893,16021947106,1210298509⟩,
    ⟨211,63251,97678,98898,16073992171,1225542664⟩,
    ⟨213,63362,97672,98904,16124942443,1240570177⟩,
    ⟨215,63473,97666,98909,16176732688,1255950455⟩,
    ⟨216,63528,97663,98912,16202267471,1263559422⟩,
    ⟨218,63636,97657,98917,16253110407,1278812849⟩,
    ⟨220,63744,97651,98923,16303800706,1294122513⟩,
    ⟨221,63798,97648,98926,16329271008,1301840647⟩,
    ⟨223,63904,97642,98931,16379973380,1317306419⟩,
    ⟨225,64010,97636,98937,16430510341,1332822422⟩,
    ⟨226,64062,97633,98939,16455902357,1340643691⟩,
    ⟨228,64167,97627,98945,16506436201,1356309180⟩,
    ⟨230,64270,97620,98950,16556793100,1372025307⟩,
    ⟨232,64372,97614,98956,16606446175,1387619765⟩,
    ⟨233,64423,97611,98958,16631911316,1395642564⟩,
    ⟨235,64524,97605,98964,16681530682,1411372471⟩,
    ⟨237,64624,97599,98969,16731472201,1427302166⟩,
    ⟨238,64674,97596,98972,16756297087,1435244640⟩,
    ⟨240,64773,97590,98977,16806193672,1451305537⟩,
    ⟨242,64871,97584,98983,16855342010,1467220855⟩,
    ⟨244,64968,97578,98988,16904803625,1483333242⟩,
    ⟨245,65016,97575,98991,16929108820,1491274261⟩,
    ⟨247,65113,97568,98997,16978499833,1507511589⟩,
    ⟨249,65208,97562,99002,17027657200,1523766359⟩,
    ⟨250,65255,97559,99005,17051799538,1531772585⟩,
    ⟨252,65349,97553,99010,17100867563,1548138382⟩,
    ⟨254,65443,97547,99016,17149687279,1564513871⟩,
    ⟨256,65536,97541,99021,17198811290,1581084305⟩,
    ⟨257,65582,97538,99024,17222923648,1589240628⟩,
    ⟨259,65673,97532,99029,17271376272,1605721865⟩,
    ⟨261,65764,97525,99035,17319559905,1622207545⟩,
    ⟨262,65809,97522,99037,17344043887,1630607527⟩,
    ⟨264,65899,97516,99043,17392097544,1647183543⟩,
    ⟨266,65988,97510,99048,17440442631,1663950195⟩,
    ⟨267,66033,97507,99051,17464722193,1672393063⟩,
    ⟨269,66121,97501,99056,17512926924,1689244976⟩,
    ⟨271,66208,97494,99062,17560252760,1705882664⟩,
    ⟨273,66295,97488,99067,17608448428,1722914854⟩ ]
def block4 : List Node :=
  [ ⟨274,66339,97485,99070,17632651667,1731490273⟩,
    ⟨276,66425,97479,99075,17680688162,1748598032⟩,
    ⟨278,66510,97473,99081,17727815176,1765468104⟩,
    ⟨279,66552,97470,99083,17751778959,1774068349⟩,
    ⟨281,66637,97464,99089,17799322199,1791217116⟩,
    ⟨283,66721,97457,99094,17847146415,1808559265⟩,
    ⟨285,66804,97451,99099,17894642062,1825868163⟩,
    ⟨286,66845,97448,99102,17917878546,1834357282⟩,
    ⟨288,66928,97442,99108,17965172312,1851720166⟩,
    ⟨290,67009,97436,99113,18012121115,1869040878⟩,
    ⟨291,67050,97433,99116,18035693583,1877758427⟩,
    ⟨293,67131,97426,99121,18083049513,1895361390⟩,
    ⟨295,67211,97420,99126,18130050534,1912916186⟩,
    ⟨296,67251,97417,99129,18153333692,1921633060⟩,
    ⟨298,67331,97411,99135,18200103429,1939225592⟩,
    ⟨300,67410,97405,99140,18247138524,1957000974⟩,
    ⟨302,67489,97398,99145,18294442709,1974966428⟩,
    ⟨303,67528,97395,99148,18317550181,1983762612⟩,
    ⟨305,67605,97389,99153,18363964204,2001512366⟩,
    ⟨307,67683,97383,99159,18410637498,2019442442⟩,
    ⟨308,67721,97380,99161,18434069162,2028464485⟩,
    ⟨310,67798,97373,99167,18480481744,2046420706⟩,
    ⟨312,67874,97367,99172,18527152179,2064557555⟩,
    ⟨314,67949,97361,99177,18573420038,2082618109⟩,
    ⟨315,67987,97358,99180,18596646565,2091704456⟩,
    ⟨317,68061,97351,99186,18641963326,2109516005⟩,
    ⟨319,68136,97345,99191,18688867790,2128031715⟩,
    ⟨320,68173,97342,99194,18711740993,2137080558⟩,
    ⟨322,68246,97336,99199,18757679038,2155332746⟩,
    ⟨324,68320,97330,99204,18804547316,2174033924⟩,
    ⟨325,68356,97326,99207,18827051925,2183035342⟩,
    ⟨327,68428,97320,99212,18872932420,2201464625⟩,
    ⟨329,68501,97314,99218,18919060224,2220070738⟩,
    ⟨331,68572,97308,99223,18964743677,2238574834⟩,
    ⟨332,68608,97304,99226,18987674766,2247884838⟩,
    ⟨334,68679,97298,99231,19033726939,2266659184⟩,
    ⟨336,68749,97292,99236,19079323287,2285324176⟩,
    ⟨337,68784,97289,99239,19101856751,2294567133⟩,
    ⟨339,68854,97282,99244,19147816839,2313501016⟩,
    ⟨341,68924,97276,99250,19193309326,2332317532⟩ ]
def block5 : List Node :=
  [ ⟨343,68993,97270,99255,19239041577,2351308936⟩,
    ⟨344,69027,97267,99258,19261277206,2360561257⟩,
    ⟨346,69096,97260,99263,19307370752,2379821787⟩,
    ⟨348,69164,97254,99268,19352983081,2398956208⟩,
    ⟨349,69198,97251,99271,19375512119,2408425604⟩,
    ⟨351,69266,97245,99276,19421482049,2427822617⟩,
    ⟨353,69333,97238,99282,19466225076,2446779956⟩,
    ⟨354,69366,97235,99284,19489048217,2456468648⟩,
    ⟨356,69433,97229,99289,19534878475,2475998332⟩,
    ⟨358,69499,97223,99295,19579458540,2495067535⟩,
    ⟨360,69565,97216,99300,19625015201,2514633007⟩,
    ⟨361,69598,97213,99303,19647503623,2524309292⟩,
    ⟨363,69663,97207,99308,19692658245,2543811069⟩,
    ⟨365,69728,97200,99313,19738045351,2563491003⟩,
    ⟨366,69760,97197,99316,19760063104,2573055626⟩,
    ⟨368,69825,97191,99321,19805796340,2592995050⟩,
    ⟨370,69889,97185,99327,19850229211,2612438245⟩,
    ⟨372,69952,97178,99332,19894886079,2632055616⟩,
    ⟨373,69984,97175,99335,19917295568,2641917579⟩,
    ⟨375,70047,97169,99340,19962289038,2661789475⟩,
    ⟨377,70110,97162,99345,20007510612,2681838297⟩,
    ⟨378,70141,97159,99348,20029420667,2691569337⟩,
    ⟨380,70204,97153,99353,20074981624,2711875728⟩,
    ⟨382,70266,97146,99358,20119983722,2732008427⟩,
    ⟨384,70328,97140,99364,20164415555,2751955158⟩,
    ⟨385,70358,97137,99366,20186710816,2761981682⟩,
    ⟨387,70419,97131,99371,20231472150,2782181188⟩,
    ⟨389,70480,97124,99377,20275651633,2802191385⟩,
    ⟨390,70511,97121,99379,20299029873,2812797969⟩,
    ⟨392,70571,97115,99385,20342727805,2832691110⟩,
    ⟨394,70631,97108,99390,20387452932,2853125666⟩,
    ⟨395,70661,97105,99393,20409486489,2863209520⟩,
    ⟨397,70721,97099,99398,20454539922,2883897454⟩,
    ⟨399,70780,97092,99403,20498992189,2904382328⟩,
    ⟨401,70839,97086,99408,20543660578,2925034869⟩,
    ⟨402,70869,97083,99411,20566073439,2935414390⟩,
    ⟨404,70928,97076,99416,20611070410,2956325737⟩,
    ⟨406,70986,97070,99421,20655448367,2977016714⟩,
    ⟨407,71015,97067,99424,20677294127,2987218682⟩,
    ⟨409,71073,97060,99429,20721993389,3008165423⟩ ]
def block6 : List Node :=
  [ ⟨411,71131,97054,99435,20766059587,3028881488⟩,
    ⟨413,71188,97047,99440,20810337563,3049768483⟩,
    ⟨414,71217,97044,99442,20833408363,3060668659⟩,
    ⟨416,71274,97038,99448,20877148382,3081399550⟩,
    ⟨418,71330,97031,99453,20921096295,3102299525⟩,
    ⟨419,71358,97028,99456,20942712491,3112595481⟩,
    ⟨421,71415,97022,99461,20987840110,3134156532⟩,
    ⟨423,71471,97015,99466,21032313201,3155475423⟩,
    ⟨424,71499,97012,99469,21054188132,3165977618⟩,
    ⟨426,71554,97006,99474,21098096959,3187123253⟩,
    ⟨428,71610,96999,99479,21143097201,3208865051⟩,
    ⟨430,71665,96993,99484,21187424110,3230346424⟩,
    ⟨431,71692,96989,99487,21208773314,3240710553⟩,
    ⟨433,71747,96983,99492,21253411655,3262445429⟩,
    ⟨435,71801,96977,99497,21297362062,3283909456⟩,
    ⟨436,71828,96973,99500,21318961426,3294475973⟩,
    ⟨438,71883,96967,99505,21364123593,3316634336⟩,
    ⟨440,71936,96960,99510,21407683332,3338074560⟩,
    ⟨442,71990,96954,99516,21451442939,3359675894⟩,
    ⟨443,72017,96951,99518,21474311032,3370980748⟩,
    ⟨445,72070,96944,99523,21518378557,3392833633⟩,
    ⟨447,72123,96938,99529,21561725350,3414391056⟩,
    ⟨448,72149,96935,99531,21583932916,3425451381⟩,
    ⟨450,72202,96928,99536,21628509552,3447720543⟩,
    ⟨452,72254,96922,99542,21671423544,3469220246⟩,
    ⟨453,72281,96918,99544,21694824531,3480962864⟩,
    ⟨455,72333,96912,99549,21738977621,3503181340⟩,
    ⟨457,72384,96905,99555,21781443683,3524615834⟩,
    ⟨459,72436,96899,99560,21825996859,3547166187⟩,
    ⟨460,72462,96896,99562,21848823473,3558735683⟩,
    ⟨462,72513,96889,99568,21891775551,3580570573⟩,
    ⟨464,72564,96883,99573,21935879116,3603052445⟩,
    ⟨465,72590,96879,99575,21958966900,3614839893⟩,
    ⟨467,72640,96873,99581,22001442393,3636585216⟩,
    ⟨469,72691,96866,99586,22046048595,3659487739⟩,
    ⟨471,72741,96860,99591,22089882461,3682054526⟩,
    ⟨472,72766,96857,99593,22112359448,3693641785⟩,
    ⟨474,72816,96850,99599,22155509875,3715950632⟩,
    ⟨476,72866,96843,99604,22199839394,3738934610⟩,
    ⟨477,72891,96840,99606,22222570938,3750735985⟩ ]
def block7 : List Node :=
  [ ⟨479,72940,96834,99612,22265215573,3772934125⟩,
    ⟨481,72989,96827,99617,22309045395,3795813889⟩,
    ⟨482,73014,96824,99619,22332030874,3807828124⟩,
    ⟨484,73063,96817,99624,22376159117,3830958117⟩,
    ⟨486,73112,96811,99630,22419474848,3853720777⟩,
    ⟨488,73160,96804,99635,22462982191,3876647963⟩,
    ⟨489,73184,96801,99637,22485312723,3888430672⟩,
    ⟨491,73233,96794,99643,22529110642,3911603840⟩,
    ⟨493,73281,96788,99648,22573101490,3934938181⟩,
    ⟨494,73305,96785,99650,22595680561,3946930051⟩,
    ⟨496,73352,96778,99655,22638935230,3969965814⟩,
    ⟨498,73400,96771,99661,22682379134,3993164677⟩,
    ⟨500,73447,96765,99666,22726011951,4016522698⟩,
    ⟨501,73471,96762,99668,22748939965,4028811873⟩,
    ⟨503,73518,96755,99673,22792864040,4052417671⟩,
    ⟨505,73565,96748,99679,22835929406,4075623425⟩,
    ⟨506,73588,96745,99681,22858055921,4087561003⟩,
    ⟨508,73635,96739,99686,22902459870,4111575764⟩,
    ⟨510,73681,96732,99691,22945996872,4135183744⟩,
    ⟨512,73728,96725,99697,22989723085,4158955736⟩,
    ⟨513,73751,96722,99699,23012189641,4171184496⟩,
    ⟨515,73797,96715,99704,23056203418,4195203681⟩,
    ⟨517,73842,96709,99709,23099327920,4218794178⟩,
    ⟨518,73865,96706,99712,23120956083,4230639462⟩,
    ⟨520,73911,96699,99717,23165444517,4255066870⟩,
    ⟨522,73956,96692,99722,23209036742,4279063389⟩,
    ⟨523,73979,96689,99725,23230899821,4291112473⟩,
    ⟨525,74024,96682,99730,23274773434,4315353087⟩,
    ⟨527,74069,96676,99735,23318834968,4339754014⟩,
    ⟨529,74114,96669,99740,23363087403,4364321825⟩,
    ⟨530,74136,96666,99743,23384171479,4376040729⟩,
    ⟨532,74180,96659,99748,23427592270,4400235077⟩,
    ⟨534,74225,96653,99753,23472316273,4425211964⟩,
    ⟨535,74247,96649,99755,23494748885,4437756489⟩,
    ⟨537,74291,96643,99760,23538637854,4462355238⟩,
    ⟨539,74335,96636,99766,23581582559,4486483477⟩,
    ⟨541,74379,96629,99771,23625844377,4511411989⟩,
    ⟨542,74400,96626,99773,23647473551,4523607544⟩,
    ⟨544,74444,96619,99778,23692018407,4548784291⟩,
    ⟨546,74487,96613,99783,23735604518,4573473935⟩ ]
def block8 : List Node :=
  [ ⟨547,74509,96609,99786,23757464049,4585872236⟩,
    ⟨549,74552,96603,99791,23801325899,4610804562⟩,
    ⟨551,74595,96596,99796,23845373681,4635901943⟩,
    ⟨552,74617,96593,99799,23867464152,4648502058⟩,
    ⟨554,74659,96586,99804,23910623516,4673178090⟩,
    ⟨556,74702,96579,99809,23955135926,4698687048⟩,
    ⟨558,74744,96573,99814,23998658158,4723682447⟩,
    ⟨559,74765,96569,99816,24021075444,4736573187⟩,
    ⟨561,74808,96563,99822,24064871999,4761810886⟩,
    ⟨563,74850,96556,99827,24108852189,4787212856⟩,
    ⟨564,74871,96553,99829,24131504733,4800310268⟩,
    ⟨566,74913,96546,99834,24175763685,4825958664⟩,
    ⟨568,74954,96539,99839,24219005973,4851075468⟩,
    ⟨570,74996,96533,99844,24263632833,4877050198⟩,
    ⟨571,75016,96529,99847,24284198314,4889035025⟩,
    ⟨573,75058,96522,99852,24329103098,4915262304⟩,
    ⟨575,75099,96516,99857,24372975632,4940939609⟩,
    ⟨576,75120,96512,99860,24394977591,4953832054⟩,
    ⟨578,75160,96506,99865,24437894554,4979032171⟩,
    ⟨580,75201,96499,99870,24482219255,5005116382⟩,
    ⟨581,75222,96496,99872,24505683409,5018938309⟩,
    ⟨583,75262,96489,99877,24549048238,5044539669⟩,
    ⟨585,75303,96482,99882,24593836311,5071038730⟩,
    ⟨587,75343,96475,99887,24637560771,5096965107⟩,
    ⟨588,75363,96472,99890,24658859771,5109606958⟩,
    ⟨590,75403,96465,99895,24702850431,5135773846⟩,
    ⟨592,75443,96459,99900,24747020059,5162099143⟩,
    ⟨593,75463,96455,99902,24769804020,5175694218⟩,
    ⟨595,75503,96448,99908,24812978110,5201510910⟩,
    ⟨597,75543,96442,99913,24857601344,5228246013⟩,
    ⟨599,75582,96435,99918,24901127056,5254379227⟩,
    ⟨600,75602,96432,99920,24924237472,5268268242⟩,
    ⟨602,75641,96425,99925,24968031273,5294643314⟩,
    ⟨604,75681,96418,99930,25013298119,5321961997⟩,
    ⟨605,75700,96415,99933,25034051426,5334498876⟩,
    ⟨607,75739,96408,99938,25078290414,5361278847⟩,
    ⟨609,75778,96401,99943,25122709745,5388223583⟩,
    ⟨610,75797,96398,99945,25144983998,5401748068⟩,
    ⟨612,75836,96391,99950,25189674989,5428939122⟩,
    ⟨614,75875,96384,99955,25234548956,5456297053⟩ ]
def block9 : List Node :=
  [ ⟨616,75913,96377,99960,25278279780,5483012753⟩,
    ⟨617,75932,96374,99963,25299542442,5496014528⟩,
    ⟨619,75970,96367,99968,25343533432,5522968981⟩,
    ⟨621,76009,96360,99973,25389041764,5550908620⟩,
    ⟨622,76028,96357,99975,25411862855,5564932420⟩,
    ⟨624,76066,96350,99980,25456303646,5592296385⟩,
    ⟨626,76103,96343,99985,25499569823,5618990858⟩,
    ⟨628,76141,96337,99990,25544364153,5646678135⟩,
    ⟨629,76160,96333,99993,25566145580,5660155542⟩,
    ⟨631,76197,96326,99998,25609843555,5687247687⟩,
    ⟨633,76235,96319,100003,25655087726,5715352987⟩,
    ⟨634,76253,96316,100005,25677087373,5729031479⟩,
    ⟨636,76291,96309,100010,25722604986,5757386995⟩,
    ⟨638,76328,96302,100015,25766921318,5785047834⟩,
    ⟨640,76365,96296,100020,25811412292,5812866743⟩,
    ⟨641,76383,96292,100023,25832326493,5825957629⟩,
    ⟨643,76420,96285,100028,25877080695,5854024370⟩,
    ⟨645,76457,96278,100033,25922014049,5882257057⟩,
    ⟨646,76475,96275,100035,25944544834,5896426132⟩,
    ⟨648,76512,96268,100040,25989747985,5924906882⟩,
    ⟨650,76548,96261,100045,26033712552,5952659965⟩,
    ⟨651,76566,96258,100048,26055044386,5966137557⟩,
    ⟨653,76602,96251,100053,26099264759,5994128961⟩,
    ⟨655,76639,96244,100058,26145093336,6023191826⟩,
    ⟨657,76675,96237,100063,26189667217,6051511653⟩,
    ⟨658,76693,96234,100065,26212738199,6066182102⟩,
    ⟨660,76728,96227,100070,26256129418,6093825618⟩,
    ⟨662,76764,96220,100075,26301142000,6122554657⟩,
    ⟨663,76782,96217,100078,26322982994,6136506155⟩,
    ⟨665,76818,96210,100083,26368260071,6165480607⟩,
    ⟨667,76853,96203,100088,26412248688,6193682234⟩,
    ⟨669,76888,96196,100092,26457882420,6222991976⟩,
    ⟨670,76906,96192,100095,26480026234,6237228385⟩,
    ⟨672,76941,96186,100100,26524446822,6265833806⟩,
    ⟨674,76976,96179,100105,26569040386,6294602255⟩,
    ⟨675,76994,96175,100107,26592891758,6310004126⟩,
    ⟨677,77029,96168,100112,26637752459,6339024242⟩,
    ⟨679,77064,96161,100117,26682788571,6368209413⟩,
    ⟨680,77081,96158,100120,26703862740,6381877473⟩,
    ⟨682,77116,96151,100125,26749157820,6411306016⟩ ]
def block10 : List Node :=
  [ ⟨684,77151,96144,100130,26794630723,6440901608⟩,
    ⟨686,77185,96137,100135,26838758627,6469672495⟩,
    ⟨687,77202,96134,100137,26861646044,6484606765⟩,
    ⟨689,77237,96127,100142,26907562189,6514618961⟩,
    ⟨691,77271,96120,100147,26952120923,6543794534⟩,
    ⟨692,77288,96116,100149,26975233178,6558941927⟩,
    ⟨694,77322,96109,100154,27020053187,6588366816⟩,
    ⟨696,77356,96102,100159,27065046156,6617955820⟩,
    ⟨698,77390,96096,100164,27110210872,6647703735⟩,
    ⟨699,77407,96092,100167,27132074797,6662117794⟩,
    ⟨701,77441,96085,100172,27177500597,6692115803⟩,
    ⟨703,77474,96078,100177,27221528074,6721240047⟩,
    ⟨704,77491,96075,100179,27245178574,6736896739⟩,
    ⟨706,77525,96068,100184,27291043568,6767309913⟩,
    ⟨708,77558,96061,100189,27335497398,6796836940⟩,
    ⟨709,77575,96057,100191,27359378363,6812713336⟩,
    ⟨711,77608,96050,100196,27404091673,6842488929⟩,
    ⟨713,77641,96043,100201,27448975099,6872427346⟩,
    ⟨715,77674,96036,100206,27494029554,6902529358⟩,
    ⟨716,77691,96033,100208,27518232425,6918711683⟩,
    ⟨718,77724,96026,100213,27563549141,6949060451⟩,
    ⟨720,77757,96019,100218,27609039221,6979574773⟩,
    ⟨721,77773,96015,100221,27630216864,6993793304⟩,
    ⟨723,77806,96008,100226,27675964695,7024557503⟩,
    ⟨725,77839,96001,100231,27721888227,7055489230⟩,
    ⟨727,77871,95994,100235,27767988898,7086590613⟩,
    ⟨728,77887,95991,100238,27789450104,7101079817⟩,
    ⟨730,77920,95984,100243,27835811150,7132429064⟩,
    ⟨732,77952,95977,100248,27880686883,7162822429⟩,
    ⟨733,77968,95973,100250,27904019517,7178638851⟩,
    ⟨735,78000,95966,100255,27949152392,7209281382⟩,
    ⟨737,78033,95959,100260,27996135500,7241229291⟩,
    ⟨738,78049,95956,100262,28019691934,7257258731⟩,
    ⟨740,78081,95949,100267,28065258187,7288313565⟩,
    ⟨742,78112,95941,100272,28109302756,7318383259⟩,
    ⟨744,78144,95934,100277,28155211837,7349774192⟩,
    ⟨745,78160,95931,100280,28177374951,7364939028⟩,
    ⟨747,78192,95924,100284,28225254475,7397750055⟩,
    ⟨749,78223,95917,100289,28269883585,7428381077⟩,
    ⟨750,78239,95913,100292,28292257450,7443750017⟩ ]
def block11 : List Node :=
  [ ⟨752,78271,95906,100297,28338863664,7475812702⟩,
    ⟨754,78302,95899,100301,28385648315,7508047347⟩,
    ⟨756,78333,95892,100306,28430870189,7539252594⟩,
    ⟨757,78349,95889,100309,28453540451,7554906603⟩,
    ⟨759,78380,95881,100314,28499015696,7586359481⟩,
    ⟨761,78411,95874,100319,28544660380,7617976830⟩,
    ⟨762,78427,95871,100321,28569304565,7635058684⟩,
    ⟨764,78458,95864,100326,28615209318,7666924310⟩,
    ⟨766,78489,95857,100331,28661285762,7698956323⟩,
    ⟨768,78520,95850,100336,28707534801,7731155495⟩,
    ⟨769,78535,95846,100338,28730722056,7747311959⟩,
    ⟨771,78566,95839,100343,28777233140,7779767173⟩,
    ⟨773,78596,95832,100348,28822121229,7811136178⟩,
    ⟨774,78611,95828,100350,28845525172,7827504676⟩,
    ⟨776,78642,95821,100355,28892471375,7860385444⟩,
    ⟨778,78672,95814,100360,28937780037,7892165531⟩,
    ⟨779,78688,95810,100362,28963222012,7910024472⟩,
    ⟨781,78718,95803,100367,29008789360,7942056574⟩,
    ⟨783,78748,95796,100372,29054524154,7974252550⟩,
    ⟨785,78778,95789,100377,29100427255,8006613143⟩,
    ⟨786,78793,95785,100379,29124361059,8023499073⟩,
    ⟨788,78823,95778,100384,29170522355,8056113171⟩,
    ⟨790,78853,95771,100389,29216854169,8088893796⟩,
    ⟨791,78868,95768,100391,29241010538,8105995655⟩,
    ⟨793,78898,95760,100396,29287603945,8139032738⟩,
    ⟨795,78928,95753,100401,29334370113,8172238285⟩,
    ⟨797,78958,95746,100406,29381309943,8205613068⟩,
    ⟨798,78972,95742,100408,29403901107,8221688320⟩,
    ⟨800,79002,95735,100413,29451101908,8255320989⟩,
    ⟨802,79031,95728,100418,29496581218,8287772107⟩,
    ⟨803,79046,95725,100420,29521280184,8305406401⟩,
    ⟨805,79076,95717,100425,29568921305,8339471135⟩,
    ⟨807,79105,95710,100430,29614825509,8372338936⟩,
    ⟨808,79120,95707,100432,29639755500,8390199683⟩,
    ⟨810,79149,95699,100437,29685916834,8423320819⟩,
    ⟨812,79178,95692,100442,29732246098,8456607375⟩,
    ⟨814,79207,95685,100447,29778744147,8490060092⟩,
    ⟨815,79222,95681,100449,29803998354,8508242145⟩,
    ⟨817,79250,95674,100454,29848807545,8540547092⟩,
    ⟨819,79279,95667,100459,29895732869,8574422455⟩ ]
def block12 : List Node :=
  [ ⟨820,79294,95663,100461,29921219422,8592834241⟩,
    ⟨822,79323,95656,100466,29968409945,8626969978⟩,
    ⟨824,79351,95649,100471,30013797788,8659845688⟩,
    ⟨826,79380,95642,100476,30061329959,8694319263⟩,
    ⟨827,79394,95638,100478,30085159369,8711614591⟩,
    ⟨829,79423,95631,100483,30132955883,8746349791⟩,
    ⟨831,79451,95624,100488,30178927415,8779802567⟩,
    ⟨832,79466,95620,100490,30204980499,8798774000⟩,
    ⟨834,79494,95613,100495,30251208642,8832480380⟩,
    ⟨836,79522,95606,100500,30297602394,8866351271⟩,
    ⟨837,79536,95602,100502,30321871246,8884081926⟩,
    ⟨839,79565,95595,100507,30370550090,8919690743⟩,
    ⟨841,79593,95587,100512,30417374001,8953990883⟩,
    ⟨843,79621,95580,100516,30466412961,8989959156⟩,
    ⟨844,79635,95576,100519,30488948378,9006499574⟩,
    ⟨846,79663,95569,100524,30536199822,9041224497⟩,
    ⟨848,79691,95562,100528,30585687198,9077638030⟩,
    ⟨849,79705,95558,100531,30608428927,9094383230⟩,
    ⟨851,79732,95551,100535,30656114048,9129539444⟩,
    ⟨853,79760,95544,100540,30703972119,9164866604⟩,
    ⟨855,79788,95536,100545,30752006600,9200372021⟩,
    ⟨856,79802,95533,100547,30777133412,9218954984⟩,
    ⟨858,79829,95525,100552,30823332343,9253169279⟩,
    ⟨860,79857,95518,100557,30871803986,9289109998⟩,
    ⟨861,79870,95515,100559,30895045510,9306352924⟩,
    ⟨863,79898,95507,100564,30943781590,9342558220⟩,
    ⟨865,79925,95500,100569,30990566719,9377356682⟩,
    ⟨866,79939,95496,100571,31016152592,9396399765⟩,
    ⟨868,79966,95489,100576,31063193876,9431454147⟩,
    ⟨870,79993,95482,100581,31110402051,9466675295⟩,
    ⟨872,80020,95474,100586,31157780523,9502070413⟩,
    ⟨873,80034,95471,100588,31183689854,9521436504⟩,
    ⟨875,80061,95463,100593,31231329029,9557091578⟩,
    ⟨877,80088,95456,100597,31281314674,9594547026⟩,
    ⟨878,80102,95452,100600,31305283956,9612519179⟩,
    ⟨880,80128,95445,100605,31351169349,9646965497⟩,
    ⟨882,80155,95438,100609,31401604604,9684871479⟩,
    ⟨884,80182,95430,100614,31450025924,9721310580⟩,
    ⟨885,80195,95427,100616,31474298187,9739586166⟩,
    ⟨887,80222,95419,100621,31522982166,9776289037⟩ ]
def block13 : List Node :=
  [ ⟨889,80249,95412,100626,31571841209,9813165883⟩,
    ⟨890,80262,95408,100628,31596334494,9831664416⟩,
    ⟨892,80288,95401,100633,31643223963,9867118911⟩,
    ⟨894,80315,95393,100638,31692522772,9904441758⟩,
    ⟨896,80341,95386,100643,31739748161,9940236054⟩,
    ⟨897,80355,95382,100645,31766804511,9960755630⟩,
    ⟨899,80381,95375,100650,31814288252,9996808492⟩,
    ⟨901,80407,95367,100654,31864213528,10034762926⟩,
    ⟨902,80420,95364,100657,31886963753,10052066902⟩,
    ⟨904,80446,95356,100661,31937156750,10090291784⟩,
    ⟨906,80473,95349,100666,31987532416,10128697347⟩,
    ⟨907,80486,95345,100669,32010489389,10146210197⟩,
    ⟨909,80512,95338,100673,32061136140,10184889197⟩,
    ⟨911,80538,95330,100678,32109657326,10221990372⟩,
    ⟨913,80563,95323,100683,32156028443,10257487654⟩,
    ⟨914,80576,95319,100685,32181596732,10277072177⟩,
    ⟨916,80602,95312,100690,32230546163,10314606679⟩,
    ⟨918,80628,95304,100694,32282014725,10354120369⟩,
    ⟨919,80641,95301,100697,32305469005,10372135370⟩,
    ⟨921,80667,95293,100702,32354861098,10410118249⟩,
    ⟨923,80692,95286,100706,32404429505,10448278651⟩,
    ⟨925,80718,95278,100711,32454177097,10486622227⟩,
    ⟨926,80731,95275,100713,32480301982,10506767676⟩,
    ⟨928,80756,95267,100718,32527936308,10543543844⟩,
    ⟨930,80782,95260,100723,32578127254,10582334248⟩,
    ⟨931,80794,95256,100725,32602089052,10600864684⟩,
    ⟨933,80820,95249,100730,32652548068,10639926590⟩,
    ⟨935,80845,95241,100734,32703191602,10679177779⟩,
    ⟨936,80858,95237,100737,32727369313,10697927388⟩,
    ⟨938,80883,95230,100742,32775856169,10735568146⟩,
    ⟨940,80908,95222,100746,32826950408,10775279392⟩,
    ⟨942,80933,95215,100751,32875783981,10813273135⟩,
    ⟨943,80946,95211,100753,32902711589,10834235233⟩,
    ⟨945,80971,95204,100758,32951808157,10872494457⟩,
    ⟨947,80996,95196,100763,33001078414,10910933057⟩,
    ⟨948,81008,95192,100765,33025775791,10930212267⟩,
    ⟨950,81033,95185,100770,33075305753,10968915557⟩,
    ⟨952,81058,95177,100774,33127500740,11009747459⟩,
    ⟨954,81083,95170,100779,33177387819,11048813119⟩,
    ⟨955,81095,95166,100781,33202394733,11068406898⟩ ]
def block14 : List Node :=
  [ ⟨957,81120,95159,100786,33252546030,11107741311⟩,
    ⟨959,81144,95151,100791,33300356919,11145283078⟩,
    ⟨960,81157,95147,100793,33328107020,11167084476⟩,
    ⟨962,81181,95140,100798,33376171990,11204884340⟩,
    ⟨964,81206,95132,100802,33429486555,11246858535⟩,
    ⟨965,81218,95128,100805,33452394161,11264903690⟩,
    ⟨967,81243,95121,100809,33505993025,11307166274⟩,
    ⟨969,81267,95113,100814,33554662246,11345584657⟩,
    ⟨971,81291,95106,100819,33603497035,11384171959⟩,
    ⟨972,81304,95102,100821,33631842087,11406580640⟩,
    ⟨974,81328,95094,100826,33680941395,11445439686⟩,
    ⟨976,81352,95087,100830,33732805277,11486526827⟩,
    ⟨977,81364,95083,100833,33756202546,11505072504⟩,
    ⟨979,81388,95075,100837,33808341234,11546444732⟩,
    ⟨981,81412,95068,100842,33858046451,11585923967⟩,
    ⟨983,81437,95060,100847,33910553333,11627671726⟩,
    ⟨984,81449,95056,100849,33936875004,11648611044⟩,
    ⟨986,81473,95049,100854,33987023019,11688542447⟩,
    ⟨988,81497,95041,100858,34039999280,11730770587⟩,
    ⟨989,81508,95037,100861,34061242160,11747713148⟩,
    ⟨991,81532,95030,100865,34114490937,11790222153⟩,
    ⟨993,81556,95022,100870,34165258873,11830793025⟩,
    ⟨994,81568,95018,100872,34192046728,11852211502⟩,
    ⟨996,81592,95011,100877,34243083717,11893056162⟩,
    ⟨998,81616,95003,100882,34294300518,11934086959⟩,
    ⟨1000,81639,94995,100886,34345698993,11975307019⟩,
    ⟨1001,81651,94992,100889,34370104450,11994887207⟩,
    ⟨1003,81675,94984,100893,34424491896,12038565899⟩,
    ⟨1005,81698,94976,100898,34473614801,12078057955⟩,
    ⟨1006,81710,94973,100900,34500971481,12100059730⟩,
    ⟨1008,81733,94965,100905,34550349943,12139813928⟩,
    ⟨1010,81757,94957,100909,34605409748,12184186289⟩,
    ⟨1012,81780,94950,100914,34655137770,12224298422⟩,
    ⟨1013,81792,94946,100916,34682833463,12246649625⟩,
    ⟨1015,81815,94938,100921,34732824395,12287034849⟩,
    ⟨1017,81838,94930,100926,34782986642,12327599562⟩,
    ⟨1018,81850,94927,100928,34810922752,12350199078⟩,
    ⟨1020,81873,94919,100932,34864153717,12393304722⟩,
    ⟨1022,81896,94911,100937,34914760504,12434326336⟩,
    ⟨1024,81920,94904,100942,34968362674,12477812667⟩ ]
def block15 : List Node :=
  [ ⟨1025,81931,94900,100944,34993817693,12498474413⟩,
    ⟨1027,81954,94892,100949,35044866198,12539951175⟩,
    ⟨1029,81977,94884,100953,35098941219,12583930073⟩,
    ⟨1030,81989,94880,100956,35124620518,12604824701⟩,
    ⟨1032,82011,94873,100960,35176117110,12646763880⟩,
    ⟨1034,82034,94865,100965,35227792130,12688889087⟩,
    ⟨1035,82046,94861,100967,35256573395,12712362279⟩,
    ⟨1037,82069,94853,100972,35308525601,12754773685⟩,
    ⟨1039,82091,94846,100976,35360656298,12797368259⟩,
    ⟨1041,82114,94838,100981,35412968442,12840151634⟩,
    ⟨1042,82125,94834,100983,35439189696,12861607163⟩,
    ⟨1044,82148,94826,100988,35491776184,12904676500⟩,
    ⟨1046,82171,94819,100992,35547479145,12950335886⟩,
    ⟨1047,82182,94815,100995,35570991691,12969618319⟩,
    ⟨1049,82205,94807,100999,35626987728,13015582757⟩,
    ⟨1051,82227,94799,101004,35677266025,13056893400⟩,
    ⟨1053,82250,94791,101008,35733656540,13103268550⟩,
    ⟨1054,82261,94788,101011,35757458152,13122849968⟩,
    ⟨1056,82283,94780,101015,35811156463,13167069025⟩,
    ⟨1058,82306,94772,101020,35865043740,13211483782⟩,
    ⟨1059,82317,94768,101022,35892055393,13233757656⟩,
    ⟨1061,82339,94760,101027,35943215621,13275983901⟩,
    ⟨1063,82361,94753,101031,35997569763,13320883065⟩,
    ⟨1064,82372,94749,101034,36021786333,13340896379⟩,
    ⟨1066,82395,94741,101038,36079460506,13388602148⟩,
    ⟨1068,82417,94733,101043,36131247605,13431477598⟩,
    ⟨1070,82439,94725,101047,36186272033,13477074778⟩,
    ⟨1071,82450,94721,101050,36210787554,13497399303⟩,
    ⟨1073,82472,94713,101054,36266097882,13543295585⟩,
    ⟨1075,82494,94706,101059,36318514689,13586825170⟩,
    ⟨1076,82505,94702,101061,36346333351,13609937530⟩,
    ⟨1078,82527,94694,101066,36399023367,13653752538⟩,
    ⟨1080,82549,94686,101070,36455008398,13700348770⟩,
    ⟨1082,82571,94678,101075,36508068763,13744549680⟩,
    ⟨1083,82582,94674,101077,36536229339,13768018581⟩,
    ⟨1085,82603,94666,101082,36586426807,13809891059⟩,
    ⟨1087,82625,94659,101086,36643089399,13857192380⟩,
    ⟨1088,82636,94655,101089,36668335568,13878276713⟩,
    ⟨1090,82658,94647,101093,36725295757,13925887923⟩,
    ⟨1092,82679,94639,101098,36776102684,13968393789⟩ ]
def block16 : List Node :=
  [ ⟨1093,82690,94635,101100,36804750636,13992371314⟩,
    ⟨1095,82712,94627,101104,36862209601,14040503609⟩,
    ⟨1097,82733,94619,101109,36913461995,14083474634⟩,
    ⟨1099,82755,94611,101114,36968101417,14129323792⟩,
    ⟨1100,82766,94607,101116,36997100950,14153668094⟩,
    ⟨1102,82787,94600,101120,37052027329,14199812452⟩,
    ⟨1104,82809,94592,101125,37107144429,14246155268⟩,
    ⟨1105,82819,94588,101127,37133145727,14268027167⟩,
    ⟨1107,82841,94580,101132,37188547053,14314668059⟩,
    ⟨1109,82862,94572,101136,37244142674,14361512429⟩,
    ⟨1111,82883,94564,101141,37296647083,14405789677⟩,
    ⟨1112,82894,94560,101143,37326253176,14430766699⟩,
    ⟨1114,82915,94552,101148,37379029528,14475328609⟩,
    ⟨1116,82936,94544,101152,37435296960,14522877932⟩,
    ⟨1117,82947,94540,101154,37465161498,14548125242⟩,
    ⟨1119,82968,94532,101159,37518398946,14593169167⟩,
    ⟨1121,82989,94524,101164,37571815034,14638401468⟩,
    ⟨1122,83000,94520,101166,37601935739,14663917386⟩,
    ⟨1124,83021,94512,101170,37658991217,14712289817⟩,
    ⟨1126,83042,94504,101175,37712876043,14758011215⟩,
    ⟨1128,83063,94496,101179,37770326758,14806797624⟩,
    ⟨1129,83073,94492,101182,37794040078,14826943159⟩,
    ⟨1131,83094,94485,101186,37851778847,14876028990⟩,
    ⟨1133,83115,94477,101191,37906309796,14922424616⟩,
    ⟨1134,83125,94473,101193,37933641369,14945688335⟩,
    ⟨1136,83146,94465,101197,37991880933,14995298988⟩,
    ⟨1138,83167,94457,101202,38046885448,15042190631⟩,
    ⟨1140,83188,94449,101207,38102076680,15089278111⟩,
    ⟨1141,83198,94445,101209,38129739537,15112888841⟩,
    ⟨1143,83219,94437,101213,38188685609,15163239189⟩,
    ⟨1145,83239,94429,101218,38240875262,15207854360⟩,
    ⟨1146,83250,94425,101220,38272264836,15234697961⟩,
    ⟨1148,83270,94417,101225,38324722337,15279594257⟩,
    ⟨1150,83291,94409,101229,38384377221,15330689108⟩,
    ⟨1152,83312,94401,101234,38440720130,15378983491⟩,
    ⟨1153,83322,94397,101236,38468960831,15403199574⟩,
    ⟨1155,83342,94388,101240,38525599350,15451809541⟩,
    ⟨1157,83363,94380,101245,38582432141,15500622330⟩,
    ⟨1158,83373,94376,101247,38610918642,15525098436⟩,
    ⟨1160,83393,94368,101252,38664471304,15571147413⟩ ]
def block17 : List Node :=
  [ ⟨1162,83414,94360,101256,38725373133,15623553959⟩,
    ⟨1163,83424,94356,101258,38754106440,15648288677⟩,
    ⟨1165,83444,94348,101263,38808123436,15694823986⟩,
    ⟨1167,83464,94340,101267,38865936553,15744667363⟩,
    ⟨1169,83485,94332,101272,38923949408,15794718592⟩,
    ⟨1170,83495,94328,101274,38953028020,15819815888⟩,
    ⟨1172,83515,94320,101279,39007694666,15867033036⟩,
    ⟨1174,83535,94312,101283,39066203916,15917606652⟩,
    ⟨1175,83545,94308,101285,39095531607,15942965978⟩,
    ⟨1177,83565,94300,101290,39150666868,15990675882⟩,
    ⟨1179,83585,94292,101294,39209678275,16041777241⟩,
    ⟨1181,83605,94284,101299,39265190257,16089883178⟩,
    ⟨1182,83615,94279,101301,39294870158,16115615259⟩,
    ⟨1184,83635,94271,101305,39354393573,16167258425⟩,
    ⟨1186,83655,94263,101310,39410387784,16215874379⟩,
    ⟨1187,83665,94259,101312,39440323762,16241875002⟩,
    ⟨1189,83685,94251,101317,39496603472,16290790894⟩,
    ⟨1191,83705,94243,101321,39556841265,16343183876⟩,
    ⟨1192,83715,94239,101323,39587036314,16369455812⟩,
    ⟨1194,83735,94231,101328,39643803452,16418881924⟩,
    ⟨1196,83755,94223,101332,39704563581,16471821369⟩,
    ⟨1198,83774,94214,101337,39757911984,16518341646⟩,
    ⟨1199,83784,94210,101339,39788468394,16544996246⟩,
    ⟨1201,83804,94202,101343,39849751118,16598490167⟩,
    ⟨1203,83823,94194,101348,39903555262,16645489814⟩,
    ⟨1204,83833,94190,101350,39934372958,16672419152⟩,
    ⟨1206,83853,94182,101355,39992311584,16723081534⟩,
    ⟨1208,83873,94174,101359,40054327128,16777345062⟩,
    ⟨1210,83892,94165,101363,40112674243,16828439732⟩,
    ⟨1211,83902,94161,101366,40139967393,16852348283⟩,
    ⟨1213,83921,94153,101370,40198606581,16903751565⟩,
    ⟨1215,83941,94145,101375,40257444265,16955362537⟩,
    ⟨1216,83951,94141,101377,40288902018,16982965473⟩,
    ⟨1218,83970,94133,101381,40348046628,17034898246⟩,
    ⟨1220,83989,94124,101386,40403435671,17083571406⟩,
    ⟨1221,83999,94120,101388,40435162049,17111459894⟩,
    ⟨1223,84018,94112,101392,40494812114,17163929719⟩,
    ⟨1225,84038,94104,101397,40554665282,17216611477⟩,
    ⟨1227,84057,94096,101401,40614724251,17269509766⟩,
    ⟨1228,84067,94091,101403,40646837868,17297806137⟩ ]
def block18 : List Node :=
  [ ⟨1230,84086,94083,101408,40703185760,17347489053⟩,
    ⟨1232,84105,94075,101412,40763760719,17400934247⟩,
    ⟨1233,84115,94071,101415,40792097023,17425943003⟩,
    ⟨1235,84134,94063,101419,40852979110,17479710754⟩,
    ⟨1237,84153,94054,101423,40914076029,17533708448⟩,
    ⟨1239,84172,94046,101428,40971291589,17584308380⟩,
    ⟨1240,84182,94042,101430,41004065217,17613301203⟩,
    ⟨1242,84201,94034,101435,41061572054,17664206466⟩,
    ⟨1244,84220,94025,101439,41123398647,17718975573⟩,
    ⟨1245,84229,94021,101441,41152321915,17744605883⟩,
    ⟨1247,84248,94013,101446,41210317295,17796030691⟩,
    ⟨1249,84267,94005,101450,41272665375,17851349576⟩,
    ⟨1250,84276,94000,101452,41301834896,17877241548⟩,
    ⟨1252,84295,93992,101457,41360324388,17929191130⟩,
    ⟨1254,84314,93984,101461,41423204279,17985074507⟩,
    ⟨1256,84333,93975,101465,41486308550,18041196859⟩,
    ⟨1257,84342,93971,101468,41511610206,18063706418⟩,
    ⟨1259,84361,93963,101472,41575027995,18120159987⟩,
    ⟨1261,84380,93955,101477,41634419512,18173061156⟩,
    ⟨1262,84389,93950,101479,41664188142,18199587638⟩,
    ⟨1264,84408,93942,101483,41728150000,18256617168⟩,
    ⟨1266,84427,93934,101488,41788051634,18310058046⟩,
    ⟨1268,84445,93925,101492,41848158106,18363720437⟩,
    ⟨1269,84455,93921,101494,41882589358,18394468586⟩,
    ⟨1271,84473,93913,101499,41938687455,18444597070⟩,
    ⟨1273,84492,93905,101503,42003631320,18502663449⟩,
    ⟨1274,84501,93900,101505,42034016581,18529841862⟩,
    ⟨1276,84520,93892,101510,42094945523,18584371463⟩,
    ⟨1278,84538,93884,101514,42156079652,18639118013⟩,
    ⟨1280,84557,93875,101518,42221810732,18698019825⟩,
    ⟨1281,84566,93871,101521,42248166650,18721644548⟩,
    ⟨1283,84584,93863,101525,42309820200,18776942211⟩,
    ⟨1285,84603,93854,101529,42376110420,18836436957⟩,
    ⟨1286,84612,93850,101532,42402690755,18860299581⟩,
    ⟨1288,84630,93842,101536,42464869623,18916153861⟩,
    ⟨1290,84649,93833,101540,42531725338,18976247469⟩,
    ⟨1291,84658,93829,101543,42558532643,19000350374⟩,
    ⟨1293,84676,93820,101547,42621247322,19056776142⟩,
    ⟨1295,84694,93812,101551,42684175264,19113426393⟩,
    ⟨1297,84713,93804,101556,42747315325,19170297682⟩ ]
def block19 : List Node :=
  [ ⟨1298,84722,93799,101558,42778964771,19198815609⟩,
    ⟨1300,84740,93791,101562,42842432569,19256036043⟩,
    ⟨1302,84758,93782,101567,42901566166,19309383822⟩,
    ⟨1303,84767,93778,101569,42933482009,19338184974⟩,
    ⟨1305,84785,93770,101573,42997484407,19395973488⟩,
    ⟨1307,84803,93761,101578,43057116646,19449850869⟩,
    ⟨1309,84822,93753,101582,43126156567,19512259601⟩,
    ⟨1310,84831,93749,101584,43158458013,19541466514⟩,
    ⟨1312,84849,93740,101589,43218605296,19595886138⟩,
    ⟨1314,84867,93732,101593,43283594975,19654718767⟩,
    ⟨1315,84876,93727,101595,43316172514,19684220563⟩,
    ⟨1317,84894,93719,101599,43381502804,19743414420⟩,
    ⟨1319,84911,93710,101604,43437687164,19794355275⟩,
    ⟨1320,84920,93706,101606,43470535581,19824145910⟩,
    ⟨1322,84938,93698,101610,43536409470,19883919101⟩,
    ⟨1324,84956,93689,101615,43597787368,19939646772⟩,
    ⟨1326,84974,93681,101619,43664108192,19999893487⟩,
    ⟨1327,84983,93676,101621,43697353690,20030104649⟩,
    ⟨1329,85001,93668,101626,43759255513,20086385435⟩,
    ⟨1331,85018,93659,101630,43821365383,20142891642⟩,
    ⟨1332,85027,93655,101632,43854889138,20173398526⟩,
    ⟨1334,85045,93646,101636,43922123283,20234618405⟩,
    ⟨1336,85063,93638,101641,43984765393,20291685458⟩,
    ⟨1338,85080,93629,101645,44047618853,20348981065⟩,
    ⟨1339,85089,93625,101647,44081544342,20379914283⟩,
    ⟨1341,85107,93616,101652,44144717796,20437549136⟩,
    ⟨1343,85125,93608,101656,44212980914,20499857675⟩,
    ⟨1344,85133,93603,101658,44242310301,20526638710⟩,
    ⟨1346,85151,93595,101663,44306016323,20584837416⟩,
    ⟨1348,85168,93586,101667,44369938453,20643269180⟩,
    ⟨1349,85177,93582,101669,44404441316,20674816012⟩,
    ⟨1351,85195,93573,101673,44473640597,20738122112⟩,
    ⟨1353,85212,93565,101678,44533151582,20792592839⟩,
    ⟨1355,85230,93556,101682,44602814936,20856391347⟩,
    ⟨1356,85238,93552,101684,44632744317,20883808548⟩,
    ⟨1358,85256,93543,101689,44697759215,20943398898⟩,
    ⟨1360,85273,93535,101693,44762991217,21003218063⟩,
    ⟨1361,85282,93530,101695,44798204425,21035519508⟩,
    ⟨1363,85299,93522,101699,44863774945,21095697715⟩,
    ⟨1365,85317,93513,101704,44929567498,21156111960⟩ ]
def block20 : List Node :=
  [ ⟨1367,85334,93504,101708,44995585559,21216768131⟩,
    ⟨1368,85343,93500,101710,45031220831,21249516349⟩,
    ⟨1370,85360,93491,101715,45092471112,21305836380⟩,
    ⟨1372,85377,93483,101719,45159041064,21367077107⟩,
    ⟨1373,85386,93478,101721,45194977239,21400146458⟩,
    ⟨1375,85403,93470,101725,45261894924,21461754826⟩,
    ⟨1377,85420,93461,101730,45323870894,21518845321⟩,
    ⟨1378,85429,93457,101732,45360108564,21552233460⟩,
    ⟨1380,85446,93448,101736,45427593170,21614445719⟩,
    ⟨1382,85463,93439,101740,45495310968,21676907131⟩,
    ⟨1384,85480,93430,101745,45558028739,21734788089⟩,
    ⟨1385,85489,93426,101747,45594700539,21768638666⟩,
    ⟨1387,85506,93417,101751,45662994197,21831712319⟩,
    ⟨1389,85523,93409,101756,45726241035,21890151038⟩,
    ⟨1390,85531,93404,101758,45757939404,21919449377⟩,
    ⟨1392,85548,93396,101762,45826796873,21983121470⟩,
    ⟨1394,85565,93387,101766,45895893798,22047048585⟩,
    ⟨1396,85582,93378,101771,45959890193,22106287711⟩,
    ⟨1397,85590,93374,101773,45991962117,22135982608⟩,
    ⟨1399,85607,93365,101777,46061636888,22200526742⟩,
    ⟨1401,85624,93356,101781,46131554870,22265329421⟩,
    ⟨1402,85633,93352,101784,46163901783,22295315464⟩,
    ⟨1404,85650,93343,101788,46234174340,22360492198⟩,
    ⟨1406,85666,93334,101792,46299263337,22420894429⟩,
    ⟨1408,85683,93325,101796,46370015189,22486584635⟩,
    ⟨1409,85692,93321,101799,46402748241,22516981507⟩,
    ⟨1411,85708,93312,101803,46468384986,22577966668⟩,
    ⟨1413,85725,93303,101807,46539732858,22644290821⟩,
    ⟨1414,85733,93299,101809,46572743255,22674983783⟩,
    ⟨1416,85750,93290,101814,46638933773,22736557461⟩,
    ⟨1418,85767,93281,101818,46710884224,22803521639⟩,
    ⟨1419,85775,93277,101820,46744173684,22834510906⟩,
    ⟨1421,85792,93268,101824,46816495216,22901867418⟩,
    ⟨1423,85808,93259,101829,46877894394,22959081136⟩,
    ⟨1425,85825,93250,101833,46950696246,23026952160⟩,
    ⟨1426,85833,93246,101835,46984380007,23058361262⟩,
    ⟨1428,85850,93237,101839,47057558706,23126629973⟩,
    ⟨1430,85866,93228,101844,47119686336,23184618513⟩,
    ⟨1431,85875,93224,101846,47159313562,23221611753⟩,
    ⟨1433,85891,93215,101850,47227432730,23285235049⟩ ]
def block21 : List Node :=
  [ ⟨1435,85908,93206,101854,47301481868,23354428278⟩,
    ⟨1437,85924,93197,101859,47364349237,23413202110⟩,
    ⟨1438,85932,93193,101861,47398717511,23445339089⟩,
    ⟨1440,85949,93184,101865,47473384268,23515189282⟩,
    ⟨1442,85965,93175,101869,47542547848,23579922798⟩,
    ⟨1443,85973,93170,101871,47577214450,23612378163⟩,
    ⟨1445,85990,93162,101876,47646722336,23677475295⟩,
    ⟨1447,86006,93153,101880,47716464823,23742823387⟩,
    ⟨1448,86014,93148,101882,47751421857,23775586989⟩,
    ⟨1450,86031,93139,101886,47827368544,23846798688⟩,
    ⟨1452,86047,93130,101891,47891848573,23907287033⟩,
    ⟨1454,86063,93121,101895,47962420048,23973520604⟩,
    ⟨1455,86071,93117,101897,47997790185,24006722907⟩,
    ⟨1457,86087,93108,101901,48068718165,24073334430⟩,
    ⟨1459,86104,93099,101905,48145823866,24145777526⟩,
    ⟨1460,86112,93094,101908,48175553425,24173716856⟩,
    ⟨1462,86128,93086,101912,48247079535,24240960689⟩,
    ⟨1464,86144,93077,101916,48318849137,24308463766⟩,
    ⟨1466,86160,93068,101920,48390863310,24376227093⟩,
    ⟨1467,86168,93063,101922,48426960063,24410202078⟩,
    ⟨1469,86184,93054,101927,48493305591,24472675355⟩,
    ⟨1471,86200,93045,101931,48565920750,24541082263⟩,
    ⟨1472,86209,93041,101933,48608385409,24581091157⟩,
    ⟨1474,86225,93032,101937,48681385491,24649899343⟩,
    ⟨1476,86241,93023,101942,48748523006,24713208777⟩,
    ⟨1477,86249,93018,101944,48785230643,24747832218⟩,
    ⟨1479,86265,93009,101948,48858842342,24817293828⟩,
    ⟨1481,86281,93000,101952,48932706786,24887023271⟩,
    ⟨1483,86297,92991,101956,49006825104,24957021593⟩,
    ⟨1484,86304,92986,101959,49031588283,24980415180⟩,
    ⟨1486,86320,92977,101963,49106058282,25050795446⟩,
    ⟨1488,86336,92968,101967,49180784851,25121447094⟩,
    ⟨1489,86344,92964,101969,49218239461,25156865010⟩,
    ⟨1491,86360,92955,101973,49293349991,25227919922⟩,
    ⟨1493,86376,92946,101978,49362430321,25293296442⟩,
    ⟨1495,86392,92937,101982,49438041588,25364882195⟩,
    ⟨1496,86400,92932,101984,49475943108,25400774412⟩,
    ⟨1498,86415,92923,101988,49545610793,25466777766⟩,
    ⟨1500,86431,92914,101992,49621865561,25539049875⟩,
    ⟨1501,86439,92909,101994,49660089958,25575286363⟩ ]
def block22 : List Node :=
  [ ⟨1503,86455,92900,101999,49730348155,25641916297⟩,
    ⟨1505,86471,92891,102003,49807249875,25714874468⟩,
    ⟨1506,86478,92886,102005,49839371426,25745357265⟩,
    ⟨1508,86494,92877,102009,49916661653,25818731950⟩,
    ⟨1510,86510,92868,102013,49994221091,25892389668⟩,
    ⟨1512,86525,92859,102018,50059065589,25953997773⟩,
    ⟨1513,86533,92854,102020,50098061922,25991056101⟩,
    ⟨1515,86549,92845,102024,50176266021,26065400789⟩,
    ⟨1517,86564,92836,102028,50248197754,26133810627⟩,
    ⟨1518,86572,92832,102030,50287525801,26171218313⟩,
    ⟨1520,86588,92822,102035,50359819527,26240012063⟩,
    ⟨1522,86603,92813,102039,50432351087,26309059810⟩,
    ⟨1524,86619,92804,102043,50511743511,26384665345⟩,
    ⟨1525,86627,92799,102045,50551542261,26422573873⟩,
    ⟨1527,86642,92790,102049,50624699257,26492283696⟩,
    ⟨1529,86658,92781,102053,50704776931,26568614190⟩,
    ⟨1530,86665,92776,102056,50731532917,26594124721⟩,
    ⟨1532,86681,92767,102060,50811998563,26670870665⟩,
    ⟨1534,86696,92758,102064,50886012527,26741490125⟩,
    ⟨1536,86712,92749,102068,50967029116,26818816613⟩,
    ⟨1537,86719,92744,102070,51000871073,26851125297⟩,
    ⟨1539,86735,92735,102074,51082303030,26928893160⟩,
    ⟨1541,86750,92726,102079,51150388212,26993938902⟩,
    ⟨1542,86758,92721,102081,51191335056,27033065631⟩,
    ⟨1544,86773,92712,102085,51266603598,27105014756⟩,
    ⟨1546,86788,92702,102089,51342128826,27177241181⟩,
    ⟨1547,86796,92698,102091,51383423318,27216736601⟩,
    ⟨1549,86811,92689,102095,51459331256,27289363465⟩,
    ⟨1551,86826,92679,102100,51528565042,27355633428⟩,
    ⟨1553,86842,92670,102104,51611918617,27435442935⟩,
    ⟨1554,86849,92665,102106,51646737701,27468789513⟩,
    ⟨1556,86864,92656,102110,51723533554,27542363177⟩,
    ⟨1558,86880,92647,102114,51807598133,27622924383⟩,
    ⟨1559,86887,92642,102116,51842714504,27656585177⟩,
    ⟨1561,86902,92633,102121,51913115711,27724091137⟩,
    ⟨1563,86917,92623,102125,51990812645,27798623693⟩,
    ⟨1565,86933,92614,102129,52075864516,27880234836⟩,
    ⟨1566,86940,92609,102131,52111393702,27914334511⟩,
    ⟨1568,86955,92600,102135,52189756450,27989569030⟩,
    ⟨1570,86970,92591,102139,52268382756,28065081129⟩ ]
def block23 : List Node :=
  [ ⟨1571,86978,92586,102141,52311377938,28106380647⟩,
    ⟨1573,86993,92577,102146,52383218846,28175410371⟩,
    ⟨1575,87008,92567,102150,52462506052,28251625149⟩,
    ⟨1576,87015,92563,102152,52498630685,28286354891⟩,
    ⟨1578,87030,92553,102156,52578314086,28362991388⟩,
    ⟨1580,87045,92544,102160,52658266692,28439910600⟩,
    ⟨1582,87060,92534,102164,52738496475,28517126141⟩,
    ⟨1583,87068,92530,102166,52782365554,28559350796⟩,
    ⟨1585,87083,92520,102171,52855673553,28629937641⟩,
    ⟨1587,87098,92511,102175,52936574418,28707858775⟩,
    ⟨1588,87105,92506,102177,52973438032,28743372144⟩,
    ⟨1590,87120,92497,102181,53054745304,28821724318⟩,
    ⟨1592,87135,92487,102185,53136335718,28900378313⟩,
    ⟨1594,87150,92478,102189,53218203526,28979322439⟩,
    ⟨1595,87157,92473,102191,53255508133,29015302229⟩,
    ⟨1597,87172,92464,102195,53337788502,29094683014⟩,
    ⟨1599,87187,92454,102200,53412839592,29167115158⟩,
    ⟨1600,87194,92450,102202,53450449632,29203417318⟩,
    ⟨1602,87209,92440,102206,53533411081,29283522042⟩,
    ⟨1604,87223,92431,102210,53609081610,29356610434⟩,
    ⟨1605,87231,92426,102212,53654594280,29400576598⟩,
    ⟨1607,87246,92416,102216,53738267546,29481434540⟩,
    ⟨1609,87260,92407,102220,53814587913,29555210177⟩,
    ⟨1611,87275,92397,102225,53891154562,29629248937⟩,
    ⟨1612,87282,92393,102227,53929524682,29666356563⟩,
    ⟨1614,87297,92383,102231,54014163498,29748237825⟩,
    ⟨1616,87312,92374,102235,54099092851,29830421045⟩,
    ⟨1617,87319,92369,102237,54137793752,29867877658⟩,
    ⟨1619,87333,92359,102241,54215395031,29943012172⟩,
    ⟨1621,87348,92350,102245,54301037846,30025953049⟩,
    ⟨1623,87363,92340,102249,54386983019,30109213355⟩,
    ⟨1624,87370,92335,102251,54426147227,30147161068⟩,
    ⟨1626,87384,92326,102256,54496808500,30215647289⟩,
    ⟨1628,87399,92316,102260,54583452845,30299650795⟩,
    ⟨1629,87406,92311,102262,54622935937,30337937362⟩,
    ⟨1631,87421,92302,102266,54710023324,30422405131⟩,
    ⟨1633,87435,92292,102270,54789467459,30499486858⟩,
    ⟨1634,87442,92287,102272,54829284203,30538126381⟩,
    ⟨1636,87457,92278,102276,54917107826,30623372493⟩,
    ⟨1638,87471,92268,102280,54997224186,30701164497⟩ ]
def block24 : List Node :=
  [ ⟨1640,87486,92259,102284,55085644995,30787038723⟩,
    ⟨1641,87493,92254,102286,55125938329,30826178258⟩,
    ⟨1643,87507,92244,102291,55198643805,30896825757⟩,
    ⟨1645,87522,92234,102295,55287796659,30983479813⟩,
    ⟨1646,87529,92230,102297,55328420313,31022968478⟩,
    ⟨1648,87543,92220,102301,55409878617,31102177150⟩,
    ⟨1650,87558,92210,102305,55499789575,31189629327⟩,
    ⟨1652,87572,92201,102309,55581804562,31269421437⟩,
    ⟨1653,87579,92196,102311,55622910847,31309420066⟩,
    ⟨1655,87593,92186,102315,55705337313,31389651185⟩,
    ⟨1657,87608,92176,102319,55796317797,31478232141⟩,
    ⟨1658,87615,92172,102321,55837774961,31518599263⟩,
    ⟨1660,87629,92162,102326,55912581123,31591461346⟩,
    ⟨1662,87643,92152,102330,55995965277,31672703688⟩,
    ⟨1664,87658,92143,102334,56087995533,31762386356⟩,
    ⟨1665,87665,92138,102336,56129935176,31803262397⟩,
    ⟨1667,87679,92128,102340,56214033343,31885252616⟩,
    ⟨1669,87693,92118,102344,56298414193,31967543082⟩,
    ⟨1670,87700,92113,102346,56340707231,32008794518⟩,
    ⟨1672,87714,92104,102350,56425506760,32091523868⟩,
    ⟨1674,87728,92094,102354,56510591888,32174556096⟩,
    ⟨1675,87735,92089,102356,56553238208,32216179495⟩,
    ⟨1677,87749,92079,102360,56638753968,32299668068⟩,
    ⟨1679,87764,92069,102364,56733147196,32391845172⟩,
    ⟨1681,87778,92060,102369,56810631907,32467526458⟩,
    ⟨1682,87785,92055,102371,56853777818,32509674052⟩,
    ⟨1684,87799,92045,102375,56940295733,32594213524⟩,
    ⟨1686,87813,92035,102379,57027106402,32679062309⟩,
    ⟨1687,87820,92030,102381,57070618301,32721596639⟩,
    ⟨1689,87834,92020,102385,57157870394,32806911461⟩,
    ⟨1691,87848,92011,102389,57245410443,32892524394⟩,
    ⟨1693,87862,92001,102393,57333247513,32978450463⟩,
    ⟨1694,87869,91996,102395,57377274290,33021525015⟩,
    ⟨1696,87883,91986,102399,57465559223,33107922884⟩,
    ⟨1698,87897,91976,102403,57554144301,33194636696⟩,
    ⟨1699,87904,91971,102405,57598546312,33238106281⟩,
    ⟨1701,87917,91961,102409,57678672957,33316574106⟩,
    ⟨1703,87931,91951,102414,57759047677,33395304455⟩,
    ⟨1704,87938,91947,102416,57803799977,33439143390⟩,
    ⟨1706,87952,91937,102420,57893540264,33527073624⟩ ]
def block25 : List Node :=
  [ ⟨1708,87966,91927,102424,57983586763,33615325196⟩,
    ⟨1710,87980,91917,102428,58073940759,33703899252⟩,
    ⟨1711,87987,91912,102430,58119230135,33748301688⟩,
    ⟨1713,88000,91902,102434,58200958601,33828452519⟩,
    ⟨1715,88014,91892,102438,58292064482,33917820395⟩,
    ⟨1716,88021,91887,102440,58337731045,33962620914⟩,
    ⟨1718,88035,91877,102444,58429305334,34052478900⟩,
    ⟨1720,88049,91867,102448,58521193542,34142665087⟩,
    ⟨1722,88062,91857,102452,58604169066,34224125909⟩,
    ⟨1723,88069,91852,102454,58650374733,34269493056⟩,
    ⟨1725,88083,91842,102458,58743030450,34360486976⟩,
    ⟨1727,88097,91832,102462,58836004635,34451813131⟩,
    ⟨1728,88104,91827,102464,58882608450,34497595694⟩,
    ⟨1730,88117,91817,102468,58966709697,34580236505⟩,
    ⟨1732,88131,91807,102472,59060462451,34672380200⟩,
    ⟨1733,88138,91802,102474,59107456847,34718572747⟩,
    ⟨1735,88151,91792,102479,59182828214,34792676908⟩,
    ⟨1737,88165,91782,102483,59277337306,34885615495⟩,
    ⟨1739,88179,91772,102487,59372172641,34978893156⟩,
    ⟨1740,88185,91767,102489,59410199126,35016300645⟩,
    ⟨1742,88199,91757,102493,59505502355,35110070465⟩,
    ⟨1744,88212,91747,102497,59591563948,35194767771⟩,
    ⟨1745,88219,91742,102499,59639489383,35241937863⟩,
    ⟨1747,88233,91732,102503,59735594859,35336546048⟩,
    ⟨1749,88246,91722,102507,59822381432,35422000511⟩,
    ⟨1751,88260,91712,102511,59919129683,35517280725⟩,
    ⟨1752,88267,91707,102513,59967626827,35565046187⟩,
    ⟨1754,88280,91697,102517,60055145778,35651264286⟩,
    ⟨1756,88294,91687,102521,60152711013,35747395772⟩,
    ⟨1757,88300,91682,102523,60191832985,35785948136⟩,
    ⟨1759,88314,91672,102527,60289882386,35882586052⟩,
    ⟨1761,88327,91661,102531,60378433898,35969887900⟩,
    ⟨1762,88334,91656,102533,60427746924,36018508931⟩,
    ⟨1764,88347,91646,102537,60516738650,36106270511⟩,
    ⟨1766,88361,91636,102541,60615946808,36204122598⟩,
    ⟨1768,88374,91626,102545,60705537254,36292506716⟩,
    ⟨1769,88381,91621,102547,60755429265,36341730658⟩,
    ⟨1771,88394,91611,102551,60845466122,36430579892⟩,
    ⟨1773,88407,91601,102555,60935794293,36519734405⟩,
    ⟨1774,88414,91595,102557,60986102139,36569395646⟩ ]
def block26 : List Node :=
  [ ⟨1776,88427,91585,102561,61076889628,36659033763⟩,
    ⟨1778,88441,91575,102565,61178101013,36758977697⟩,
    ⟨1780,88454,91565,102569,61269501774,36849250992⟩,
    ⟨1781,88461,91560,102571,61320402664,36899527365⟩,
    ⟨1783,88474,91550,102575,61412260657,36990275160⟩,
    ⟨1785,88487,91539,102579,61504425656,37081349235⟩,
    ⟨1786,88494,91534,102581,61555752459,37132071713⟩,
    ⟨1788,88507,91524,102585,61648379270,37223624262⟩,
    ⟨1790,88520,91514,102590,61730968212,37305269693⟩,
    ⟨1792,88533,91504,102594,61824167548,37397420224⟩,
    ⟨1793,88540,91498,102596,61876075677,37448750769⟩,
    ⟨1795,88553,91488,102600,61969751801,37541400163⟩,
    ⟨1797,88566,91478,102604,62063733250,37634366937⟩,
    ⟨1798,88573,91473,102606,62116072357,37686143796⟩,
    ⟨1800,88586,91462,102610,62210535371,37779613602⟩,
    ⟨1802,88599,91452,102614,62305306750,37873403404⟩,
    ⟨1803,88606,91447,102616,62358086094,37925638765⟩,
    ⟨1805,88619,91437,102620,62453334825,38019920346⟩,
    ⟨1807,88632,91426,102624,62548904023,38114540000⟩,
    ⟨1809,88645,91416,102628,62644785855,38209483300⟩,
    ⟨1810,88651,91411,102630,62687500361,38251783952⟩,
    ⟨1812,88665,91400,102634,62794565455,38357828543⟩,
    ⟨1814,88678,91390,102638,62891256218,38453611254⟩,
    ⟨1815,88684,91385,102640,62934331347,38496285994⟩,
    ⟨1817,88697,91375,102644,63031485050,38592549876⟩,
    ⟨1819,88710,91364,102648,63128966799,38689158426⟩,
    ⟨1821,88723,91354,102652,63226768555,38786096898⟩,
    ⟨1822,88730,91349,102654,63281236776,38840086359⟩,
    ⟨1824,88743,91338,102658,63379543427,38937548019⟩,
    ⟨1826,88755,91328,102662,63467206002,39024472712⟩,
    ⟨1827,88762,91323,102664,63522120981,39078927303⟩,
    ⟨1829,88775,91312,102668,63621234139,39177228086⟩,
    ⟨1831,88788,91302,102672,63720673601,39275864119⟩,
    ⟨1832,88794,91297,102674,63764974107,39319810448⟩,
    ⟨1834,88807,91286,102678,63864901491,39418956929⟩,
    ⟨1836,88820,91276,102682,63965158314,39518441300⟩,
    ⟨1838,88833,91265,102685,64076952532,39629393684⟩,
    ⟨1839,88839,91260,102687,64121784849,39673891989⟩,
    ⟨1841,88852,91249,102691,64222912014,39774282953⟩,
    ⟨1843,88865,91239,102695,64324373291,39875015771⟩ ]
def block27 : List Node :=
  [ ⟨1844,88871,91234,102697,64369575149,39919896557⟩,
    ⟨1846,88884,91223,102701,64471535966,40021149784⟩,
    ⟨1848,88897,91213,102705,64573834104,40122747546⟩,
    ⟨1850,88910,91202,102709,64676480795,40224707651⟩,
    ⟨1851,88916,91197,102711,64722211128,40270135388⟩,
    ⟨1853,88929,91186,102715,64825364142,40372621661⟩,
    ⟨1855,88942,91176,102719,64928859076,40475456308⟩,
    ⟨1856,88948,91171,102721,64974967567,40521273790⟩,
    ⟨1858,88961,91160,102725,65078973660,40624638677⟩,
    ⟨1860,88974,91149,102729,65183335104,40728371697⟩,
    ⟨1861,88980,91144,102731,65229829903,40774589549⟩,
    ⟨1863,88993,91134,102735,65334697259,40878839882⟩,
    ⟨1865,89005,91123,102739,65428222473,40971832767⟩,
    ⟨1867,89018,91112,102743,65533779621,41076803209⟩,
    ⟨1868,89024,91107,102745,65580807489,41123572527⟩,
    ⟨1870,89037,91096,102749,65686887576,41229083133⟩,
    ⟨1872,89050,91086,102753,65793320856,41334951450⟩,
    ⟨1873,89056,91081,102755,65840739319,41382120913⟩,
    ⟨1875,89068,91070,102759,65935806640,41476705968⟩,
    ⟨1877,89081,91059,102763,66043105063,41583472908⟩,
    ⟨1879,89094,91049,102767,66150761361,41690601401⟩,
    ⟨1880,89100,91043,102769,66198729776,41738340319⟩,
    ⟨1882,89112,91033,102773,66294890280,41834050623⟩,
    ⟨1884,89125,91022,102777,66403423068,41942087196⟩,
    ⟨1885,89131,91017,102779,66451777541,41990222957⟩,
    ⟨1887,89144,91006,102783,66560850200,42098813777⟩,
    ⟨1889,89156,90995,102787,66658127840,42195677145⟩,
    ⟨1890,89163,90990,102789,66719069906,42256359024⟩,
    ⟨1892,89175,90979,102793,66816832031,42353718895⟩,
    ⟨1894,89188,90968,102797,66927173297,42463616698⟩,
    ⟨1896,89200,90958,102800,67037893552,42573901232⟩,
    ⟨1897,89206,90952,102802,67087228140,42623046921⟩,
    ⟨1899,89219,90942,102806,67198500773,42733896068⟩,
    ⟨1901,89231,90931,102810,67297741487,42832773222⟩,
    ⟨1902,89237,90925,102812,67347479590,42882334231⟩,
    ⟨1904,89250,90915,102816,67459662336,42994119365⟩,
    ⟨1906,89262,90904,102820,67559715141,43093831112⟩,
    ⟨1908,89275,90893,102824,67672642937,43206382537⟩,
    ⟨1909,89281,90888,102826,67722956849,43256530409⟩,
    ⟨1911,89293,90877,102830,67823829244,43357082893⟩ ]
def block28 : List Node :=
  [ ⟨1913,89306,90866,102834,67937682462,43470582877⟩,
    ⟨1914,89312,90861,102836,67988408958,43521153483⟩,
    ⟨1916,89324,90850,102840,68090108509,43622552880⟩,
    ⟨1918,89336,90839,102844,68192131397,43724286804⟩,
    ⟨1920,89349,90828,102848,68307283663,43839119720⟩,
    ⟨1921,89355,90823,102850,68358589321,43890284359⟩,
    ⟨1923,89367,90812,102854,68461449971,43992873821⟩,
    ⟨1925,89379,90801,102858,68564638062,44095801150⟩,
    ⟨1926,89386,90795,102859,68642236924,44173206136⟩,
    ⟨1928,89398,90784,102863,68745992608,44276713508⟩,
    ⟨1930,89410,90774,102867,68850068546,44380544313⟩,
    ⟨1931,89416,90768,102869,68902231453,44432588662⟩,
    ⟨1933,89428,90757,102873,69006810733,44536940538⟩,
    ⟨1935,89441,90746,102877,69124849512,44654727128⟩,
    ⟨1937,89453,90735,102881,69230127638,44759790101⟩,
    ⟨1938,89459,90730,102883,69282888137,44812443474⟩,
    ⟨1940,89471,90719,102887,69388665432,44918015384⟩,
    ⟨1942,89483,90708,102891,69494780502,45023933540⟩,
    ⟨1943,89489,90702,102893,69547966014,45077024297⟩,
    ⟨1945,89502,90691,102897,69667936076,45196783487⟩,
    ⟨1947,89514,90680,102901,69774937437,45303605231⟩,
    ⟨1949,89526,90669,102905,69882280889,45410776685⟩,
    ⟨1950,89532,90664,102906,69949538976,45477927350⟩,
    ⟨1952,89544,90653,102910,70057433926,45585657769⟩,
    ⟨1954,89556,90642,102914,70165674140,45693740448⟩,
    ⟨1955,89562,90636,102916,70219925407,45747916317⟩,
    ⟨1957,89574,90625,102920,70328691280,45856538136⟩,
    ⟨1959,89586,90614,102924,70437805472,45965514645⟩,
    ⟨1960,89592,90609,102926,70492489499,46020129586⟩,
    ⟨1962,89604,90598,102930,70602122890,46129630886⟩,
    ⟨1964,89617,90587,102934,70725868246,46253226809⟩,
    ⟨1966,89629,90575,102938,70836249390,46363487514⟩,
    ⟨1967,89635,90570,102940,70891568709,46418746125⟩,
    ⟨1969,89647,90559,102944,71002475639,46529536762⟩,
    ⟨1971,89659,90548,102947,71127670725,46654606345⟩,
    ⟨1972,89665,90542,102949,71183459623,46710342312⟩,
    ⟨1974,89677,90531,102953,71295307930,46822089193⟩,
    ⟨1976,89689,90520,102957,71407515370,46934199282⟩,
    ⟨1978,89700,90509,102961,71506002176,47032610039⟩,
    ⟨1979,89706,90503,102963,71562406866,47088973927⟩ ]
def block29 : List Node :=
  [ ⟨1981,89718,90492,102967,71675489551,47201978473⟩,
    ⟨1983,89730,90481,102971,71788935640,47315349536⟩,
    ⟨1984,89736,90475,102973,71845797637,47372176502⟩,
    ⟨1986,89748,90464,102977,71959797015,47486108557⟩,
    ⟨1988,89760,90453,102981,72074162977,47600409583⟩,
    ⟨1989,89766,90447,102982,72145831364,47672040270⟩,
    ⟨1991,89778,90436,102986,72260801212,47786951781⟩,
    ⟨1993,89790,90425,102990,72376141065,47902234942⟩,
    ⟨1995,89802,90413,102994,72491864061,48017909824⟩,
    ⟨1996,89808,90408,102996,72549861994,48075882148⟩,
    ⟨1998,89819,90397,103000,72651593438,48177575646⟩,
    ⟨2000,89831,90385,103004,72768221042,48294167770⟩,
    ⟨2001,89837,90380,103006,72826672574,48352599818⟩,
    ⟨2003,89849,90368,103010,72943870264,48469766007⟩,
    ⟨2005,89861,90357,103014,73061445647,48587309714⟩,
    ⟨2007,89872,90346,103017,73179411680,48705250625⟩,
    ⟨2008,89878,90340,103019,73238540447,48764368481⟩,
    ⟨2010,89890,90329,103023,73357083634,48882888910⟩,
    ⟨2012,89902,90317,103027,73476021440,49001810057⟩,
    ⟨2013,89908,90312,103029,73535631407,49061409458⟩,
    ⟨2015,89920,90300,103033,73655151461,49180914025⟩,
    ⟨2017,89931,90289,103037,73760058184,49285811663⟩,
    ⟨2018,89937,90283,103039,73820141308,49345890870⟩,
    ⟨2020,89949,90272,103043,73940597419,49466336571⟩,
    ⟨2022,89960,90261,103046,74061454623,49587187717⟩,
    ⟨2024,89972,90249,103050,74182714696,49708445969⟩,
    ⟨2025,89978,90243,103052,74243495439,49769226801⟩,
    ⟨2027,89990,90232,103056,74365349898,49891077680⟩,
    ⟨2029,90001,90221,103060,74472305982,49998033497⟩,
    ⟨2030,90007,90215,103062,74533563333,50059291491⟩,
    ⟨2032,90019,90203,103066,74656385795,50182118170⟩,
    ⟨2034,90030,90192,103070,74764191656,50289929905⟩,
    ⟨2036,90042,90181,103073,74903247377,50428987201⟩,
    ⟨2037,90048,90175,103075,74965216940,50490957967⟩,
    ⟨2039,90059,90163,103079,75073924561,50599675826⟩,
    ⟨2041,90071,90152,103083,75198537933,50724294699⟩,
    ⟨2042,90077,90146,103085,75261000366,50786760174⟩,
    ⟨2044,90088,90135,103089,75370560931,50896326813⟩,
    ⟨2046,90100,90123,103093,75496165156,51021938533⟩,
    ⟨2048,90112,90112,103097,75622175865,51147949242⟩ ]
set_option maxHeartbeats 200000000 in
set_option maxRecDepth 12000 in
theorem last_line : Valid 75622175865 51147949242 := by
  have p0 : Valid 0 0 := @base_line
  have p1 : Valid 11627656020 306956363 := advance p0 block0 (by decide +kernel)
  have p2 : Valid 13996531857 701065975 := advance p1 block1 (by decide +kernel)
  have p3 : Valid 15892472104 1172868540 := advance p2 block2 (by decide +kernel)
  have p4 : Valid 17608448428 1722914854 := advance p3 block3 (by decide +kernel)
  have p5 : Valid 19193309326 2332317532 := advance p4 block4 (by decide +kernel)
  have p6 : Valid 20721993389 3008165423 := advance p5 block5 (by decide +kernel)
  have p7 : Valid 22222570938 3750735985 := advance p6 block6 (by decide +kernel)
  have p8 : Valid 23735604518 4573473935 := advance p7 block7 (by decide +kernel)
  have p9 : Valid 25234548956 5456297053 := advance p8 block8 (by decide +kernel)
  have p10 : Valid 26749157820 6411306016 := advance p9 block9 (by decide +kernel)
  have p11 : Valid 28292257450 7443750017 := advance p10 block10 (by decide +kernel)
  have p12 : Valid 29895732869 8574422455 := advance p11 block11 (by decide +kernel)
  have p13 : Valid 31522982166 9776289037 := advance p12 block12 (by decide +kernel)
  have p14 : Valid 33202394733 11068406898 := advance p13 block13 (by decide +kernel)
  have p15 : Valid 34968362674 12477812667 := advance p14 block14 (by decide +kernel)
  have p16 : Valid 36776102684 13968393789 := advance p15 block15 (by decide +kernel)
  have p17 : Valid 38664471304 15571147413 := advance p16 block16 (by decide +kernel)
  have p18 : Valid 40646837868 17297806137 := advance p17 block17 (by decide +kernel)
  have p19 : Valid 42747315325 19170297682 := advance p18 block18 (by decide +kernel)
  have p20 : Valid 44929567498 21156111960 := advance p19 block19 (by decide +kernel)
  have p21 : Valid 47227432730 23285235049 := advance p20 block20 (by decide +kernel)
  have p22 : Valid 49660089958 25575286363 := advance p21 block21 (by decide +kernel)
  have p23 : Valid 52268382756 28065081129 := advance p22 block22 (by decide +kernel)
  have p24 : Valid 54997224186 30701164497 := advance p23 block23 (by decide +kernel)
  have p25 : Valid 57893540264 33527073624 := advance p24 block24 (by decide +kernel)
  have p26 : Valid 60986102139 36569395646 := advance p25 block25 (by decide +kernel)
  have p27 : Valid 64324373291 39875015771 := advance p26 block26 (by decide +kernel)
  have p28 : Valid 67823829244 43357082893 := advance p27 block27 (by decide +kernel)
  have p29 : Valid 71562406866 47088973927 := advance p28 block28 (by decide +kernel)
  have p30 : Valid 75622175865 51147949242 := advance p29 block29 (by decide +kernel)
  exact @p30

#check last_line
#print axioms last_line

theorem path {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1)
    {r q d : ℕ} (low : r+500 ≤ d) (high : d ≤ n)
    (cap : (positions n s (q+r)).card ≤ 2) :
    Route d (sectionAt n s q d).card r := by
  induction r generalizing q d with
  | zero =>
    rw [Nat.add_zero] at cap
    exact Route.stop (by omega) ((Finset.card_le_card (Finset.filter_subset _ _)).trans cap)
  | succ r ih =>
    cases d with
    | zero => omega
    | succ d =>
      refine Route.next (shrink hn hs q d (by omega)) ?_
      apply ih (by omega) (by omega)
      rwa [show q+1+r=q+r.succ by omega]

lemma finish {n w r : ℕ} (hn : 800 ≤ n) (h : w+w=2^n)
    (route : Route n w r) : 71*n < 200*(r+1) := by
  have e := last_line route
  have hh : 2*(w:ℝ)=2^n := by rw [two_mul]; exact_mod_cast h
  have z : 0 < log 2 := log_pos (by norm_num)
  have log3 : 5*log 3 ≤ 8*log 2 := by
    have a := Real.log_le_log (by norm_num : (0:ℝ) < 3^5)
      (by norm_num : (3:ℝ)^5 ≤ 2^8)
    rw [Real.log_pow,Real.log_pow] at a
    norm_num at a
    exact a
  unfold term L at e
  rw [hh,Real.log_div (by positivity) (by norm_num),Real.log_pow] at e
  push_cast at e
  by_contra! bad
  have h1 : (800:ℝ) ≤ n := by exact_mod_cast hn
  have h2 : 200*((r:ℝ)+1) ≤ 71*(n:ℝ) := by exact_mod_cast bad
  linarith only [e,z,log3,mul_le_mul_of_nonneg_right h1 z.le,
    mul_le_mul_of_nonneg_right h2 z.le]

theorem layer_bound {n s t : ℕ} (hn : 3 ≤ n) (hs : c s = 2^n-1)
    (ht : (positions n s t).card ≤ 2) : 71*n < 200*t := by
  have h : 1 ≤ n := by omega
  by_cases small : n < 800
  · let g := initialGrowth h hs
    have cap : g.count t ≤ 2 := ht
    have start : (ball n 1).card = 1 := by
      rw [show 1=0+1 by rfl,ball_card_succ]
      simp [ball]
    have check := covered_small n hn (by omega)
    unfold cert depth at check
    rw [ite_eq_left small] at check
    have l := certLoop_bound g (n+2) 1 1 n 2 (71*n/200-1) start.symm (by simp) check
    by_contra! bad
    exact l.not_ge ((g.anti (show t ≤ 71*n/200-1+1 by omega)).trans cap)
  have init := entropy_bound hn hs ht
  cases t with
  | zero => omega
  | succ r =>
    by_contra! bad
    have hpath : Route n (sectionAt n s 1 n).card r := by
      apply path h hs (by omega) le_rfl
      rwa [add_comm 1 r]
    rw [section_start] at hpath
    exact bad.not_gt (finish (by omega) (one_size h hs) hpath)

theorem successor {n s : ℕ} (hn : 1 ≤ n) (hs : c s = 2^n-1) :
    71*n < 200*(c (s+1)/2^n) := by
  by_cases h : n < 3
  · have e := successor_bound hn hs
    omega
  exact layer_bound (by omega) hs ((last_size hs).trans (by decide))

theorem both {n s : ℕ} (hn : 2 ≤ n) (hs : c s = 2^n-1) :
    71*n < 200*min (c (s-1)/2^n) (c (s+1)/2^n) := by
  by_cases h : n < 3
  · have e := both_bound hn hs
    omega
  have a := layer_bound (by omega) hs (previous_size hn hs)
  have b := successor (by omega : 1 ≤ n) hs
  omega

#check layer_bound
#print axioms layer_bound
#check successor
#print successor
#print axioms successor
#check both
#print both
#print axioms both
end Binary.Diagonal

namespace Binary.Trace
open OMA.S_oeis_a352923

def free (x : ℕ) : ℕ → ℕ
  | 0 => 1
  | k+1 =>
    let a := free x k
    if x.testBit k then a else a ||| (a <<< (2^k : ℕ))

lemma covers (x z w : ℕ) (h : z < 2^w) (e : z &&& x = 0) :
    (free x w).testBit z = true := by
  induction w generalizing z with
  | zero =>
    rw [pow_zero] at h
    obtain rfl : z = 0 := by omega
    simp [free]
  | succ w ih =>
    simp only [free]
    by_cases hz : z < 2^w
    · split <;> simp [ih z hz e]
    have bit := Nat.testBit_of_two_pow_le_and_two_pow_add_one_gt (le_of_not_gt hz) h
    have hx := congrArg (fun v : ℕ => v.testBit w) e
    simp [bit] at hx
    have hp : 0 < 2^w := Nat.two_pow_pos w
    have he : (z % 2^w) &&& x = 0 := by
      apply Nat.eq_of_testBit_eq
      intro j
      have g := congrArg (fun v : ℕ => v.testBit j) e
      simp only [Nat.testBit_and,Nat.zero_testBit] at g
      simp [Bool.and_assoc,g]
    have a := ih _ (Nat.mod_lt z hp) he
    rw [Nat.mod_eq_sub_mod (by omega)] at a
    rw [pow_succ] at h
    rw [Nat.mod_eq_of_lt (by omega)] at a
    simp [hx,Nat.testBit_or,Nat.testBit_shiftLeft,le_of_not_gt hz,a]

/-- Proposed position and two neighbour quotients. The checker verifies them. -/
def table : ℕ → ℕ × ℕ × ℕ
  | 1 => (1,0,1)
  | 2 => (4,1,2)
  | 3 => (16,4,3)
  | 4 => (28,3,4)
  | 5 => (76,6,5)
  | 6 => (162,6,7)
  | 7 => (418,8,7)
  | 8 => (650,8,9)
  | 9 => (1892,10,9)
  | 10 => (3555,10,11)
  | 11 => (7252,11,12)
  | 12 => (20059,14,13)
  | 13 => (39786,14,13)
  | 14 => (84653,16,15)
  | 15 => (174566,18,15)
  | 16 => (343911,18,17)
  | _ => (0,0,0)

def valid (w x a y : ℕ) : Bool :=
  decide (y < 2^w) && (y &&& x == 0) && !(a.testBit y) &&
    (((free x w &&& (((1 : ℕ) <<< y) - 1)) ||| a) == a)

def hit (n i prev y : ℕ) : Bool :=
  (i == (table n).1) && (prev == (table n).2.1 * 2^n) &&
    (y == (table n).2.2 * 2^n) && decide (n ≤ y / 2^n) && decide (n ≤ prev / 2^n + 1)

/-- Each 26-bit packet has a 21-bit proposed next term and a 5-bit width. -/
def run (stop target prior last bits : ℕ) : ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → ℕ → Bool
  | 0, i, n, prev, x, a, _ =>
    (i == stop) && (n == target) && (prev == prior) && (x == last) && (a == bits)
  | l+1, i, n, prev, x, a, code =>
    let y := code % 2097152
    if valid ((code >>> 21) % 32) x a y then
      if x+1 == 2^n then
        if hit n i prev y then
          run stop target prior last bits l (i+1) (n+1) x y (a ||| ((1 : ℕ) <<< y)) (code >>> 26)
        else false
      else run stop target prior last bits l (i+1) n x y (a ||| ((1 : ℕ) <<< y)) (code >>> 26)
    else false

def Seen (i a : ℕ) : Prop :=
  ∀ z, a.testBit z = true ↔ ∃ j ≤ i, c j = z

lemma insert {i a : ℕ} (ha : Seen i a) :
    Seen (i+1) (a ||| ((1 : ℕ) <<< c (i+1))) := by
  intro z
  simp only [Nat.shiftLeft_eq,one_mul,Nat.testBit_or,Bool.or_eq_true,ha z,
    Nat.testBit_two_pow,decide_eq_true_eq]
  constructor
  · rintro (⟨j,h,e⟩|e)
    · exact ⟨j,by omega,e⟩
    · exact ⟨i+1,le_rfl,by omega⟩
  · rintro ⟨j,h,rfl⟩
    rcases Nat.eq_or_lt_of_le h with rfl | h
    · right; rfl
    · exact Or.inl ⟨_,by omega,rfl⟩

lemma correct {i w a y : ℕ} (ha : Seen i a)
    (h : valid w (c i) a y = true) : y = c (i+1) := by
  simp only [valid,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq,
    Bool.not_eq_true',Nat.shiftLeft_eq,one_mul] at h
  obtain ⟨⟨⟨less,dis⟩,absent⟩,complete⟩ := h
  have le : c (i+1) ≤ y := by
    apply (step i).2
    refine ⟨?_,dis⟩
    intro j hj eq
    have present := (ha y).mpr ⟨j,hj,eq⟩
    rw [absent] at present
    contradiction
  by_contra! ne
  have lt := lt_of_le_of_ne le ne.symm
  have ok := covers (c i) _ w (lt.trans less) (step i).1.2
  have e := congrArg (fun v : ℕ => v.testBit (c (i+1))) complete
  simp [ok,lt] at e
  obtain ⟨j,hj,eq⟩ := (ha _).mp e
  exact fresh hj eq

def Holds (n : ℕ) : Prop :=
  let s := (table n).1
  c s = 2^n - 1 ∧ c (s-1) = (table n).2.1 * 2^n ∧ c (s+1) = (table n).2.2 * 2^n ∧
    n ≤ c (s+1) / 2^n ∧ n ≤ c (s-1) / 2^n + 1

def State (i n prev x a : ℕ) : Prop :=
  c (i-1) = prev ∧ c i = x ∧ Seen i a ∧ ∀ k, 1 ≤ k → k < n → Holds k

theorem sound {stop target prior last bits l i n prev x a code : ℕ}
    (st : State i n prev x a)
    (h : run stop target prior last bits l i n prev x a code = true) :
    State stop target prior last bits := by
  induction l generalizing i n prev x a code with
  | zero =>
    simp only [run,Bool.and_eq_true,beq_iff_eq] at h
    obtain ⟨⟨⟨⟨rfl,rfl⟩,rfl⟩,rfl⟩,rfl⟩ := h
    exact st
  | succ l ih =>
    obtain ⟨rfl,rfl,ha,old⟩ := st
    rw [run] at h
    split at h
    · rename_i good
      rw [correct ha good] at h
      have next := insert ha
      split at h
      · rename_i isM
        split at h
        · rename_i check
          simp only [hit,Bool.and_eq_true,decide_eq_true_eq,beq_iff_eq] at check
          have key : c i = 2^n-1 := by
            simp only [beq_iff_eq] at isM
            omega
          refine ih ⟨rfl,rfl,next,?_⟩ h
          intro k hk hg
          by_cases eq : k = n
          · subst k
            obtain ⟨⟨⟨⟨pos,left⟩,right⟩,succ⟩,pred⟩ := check
            unfold Holds
            rw [← pos]
            exact ⟨key,left,right,succ,pred⟩
          · exact old k hk (by omega)
        · contradiction
      · exact ih ⟨rfl,rfl,next,old⟩ h
    · contradiction

lemma initial : Seen 0 1 := by
  intro z
  have bit : (2^0 : ℕ).testBit z = decide (0 = z) := Nat.testBit_two_pow
  simp [show (1 : ℕ).testBit z = decide (0 = z) by simpa using bit]

theorem start : State 0 1 0 0 1 :=
  ⟨rfl,rfl,initial,fun k hk h => by omega⟩

theorem finish {i n prev x a : ℕ} (st : State i n prev x a) :
    ∀ k, 1 ≤ k → k < n → Holds k := by
  obtain ⟨_,_,_,h⟩ := st
  exact h

open Lean Meta Elab Tactic in
/-- The metaprogram proposes a final state per batch. The kernel checks
    the whole batch by reduction, exactly as for decide +kernel. -/
elab "checkGreedy " steps:num batch:num : tactic => do
  let mut left := steps.getNat
  let mut n := 1
  let mut prev := 0
  let mut x := 0
  let mut a := 1
  let mut st := mkConst ``start
  if batch.getNat == 0 then throwError "empty batch"
  while left > 0 do
    let size := min left batch.getNat
    let old := #[steps.getNat-left,n,prev,x,a]
    let mut code := 0
    for j in [:size] do
      let b := free x (a.log2.log2 + 2)
      let u := b ^^^ (b &&& a)
      let y := (u ^^^ (u &&& (u-1))).log2
      if y ≥ 2097152 then throwError "increase packet width"
      code := code ||| ((y + (y.log2+1)*2097152) <<< (26*j))
      if x+1 == 2^n then n := n+1
      prev := x
      x := y
      a := a ||| ((1 : ℕ) <<< y)
    let args := (#[steps.getNat-left+size,n,prev,x,a,size] ++ old ++ #[code]).map mkRawNatLit
    let e ← mkEq (mkAppN (mkConst ``run) args) (mkConst ``Bool.true)
    let pf ← mkEqRefl (mkConst ``Bool.true)
    let verified ← withOptions (Elab.async.set · false) do
      mkAuxLemma [] e pf
    st := mkApp2 (mkAppN (mkConst ``sound) args) st (mkConst verified)
    left := left-size
  let result := mkApp (mkAppN (mkConst ``finish) (#[steps.getNat,n,prev,x,a].map mkRawNatLit)) st
  closeMainGoalUsing `checkGreedy fun _ _ => pure result

set_option maxHeartbeats 1500000000 in
set_option maxRecDepth 12000 in
theorem passed : ∀ k, 1 ≤ k → k < 17 → Holds k := by checkGreedy 343912 512

theorem neighbours {n s : ℕ} (hn : 1 ≤ n) (le : n ≤ 16) (hs : c s = 2^n-1) :
    s = (table n).1 ∧ c (s-1) = (table n).2.1 * 2^n ∧ c (s+1) = (table n).2.2 * 2^n ∧
    n ≤ c (s+1) / 2^n ∧ n ≤ c (s-1) / 2^n + 1 := by
  have e := passed n hn (by omega)
  have pos := injective (hs.trans e.1.symm)
  exact ⟨pos,by rw [pos]; exact e.2⟩

theorem finite : ∀ n : ℕ, 1 ≤ n → n ≤ 16 → ∀ s : ℕ, 1 ≤ s → c s = 2 ^ n - 1 →
    n ≤ max (c (s-1) / 2^n) (c (s+1) / 2^n) := by
  intro n hn le s _ hs
  exact (neighbours hn le hs).2.2.2.1.trans (le_max_right _ _)

theorem reduce : Goal ↔
    ∀ n : ℕ, 17 ≤ n → ∀ s : ℕ, 1 ≤ s → c s = 2 ^ n - 1 →
      n ≤ max (c (s-1) / 2^n) (c (s+1) / 2^n) := by
  constructor
  · intro h n hn
    exact h n (by omega)
  · intro h n hn
    by_cases small : n ≤ 16
    · exact finite n hn small
    · exact h n (by omega)

#print Holds
#check sound
#print axioms sound
#check passed
#print axioms passed
#check neighbours
#print neighbours
#print axioms neighbours
#check finite
#print finite
#print axioms finite
#check reduce
#print reduce
#print axioms reduce

end Binary.Trace

