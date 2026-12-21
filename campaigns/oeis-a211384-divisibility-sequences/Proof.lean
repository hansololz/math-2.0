import Mathlib.NumberTheory.Divisors
import Mathlib.Algebra.GCDMonoid.Finset
import Mathlib.Algebra.IsPrimePow
import Mathlib.Data.Nat.Factorization.PrimePow
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.IntervalCases
import Mathlib.NumberTheory.LSeries.PrimesInAP
import Mathlib.NumberTheory.Chebyshev
import Mathlib.NumberTheory.Bertrand
import Mathlib.NumberTheory.LSeries.WeakPNT
import Mathlib.Analysis.Normed.Group.Tannery
import Mathlib.Tactic.Linarith
import Mathlib.NumberTheory.Harmonic.Bounds
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.ReduceModChar

/-!
Local adaptation of the statement and three reductions at
https://github.com/lefttosolve2/open-math-agents/tree/c52913e9ca86b2b5676162851feb4bc34c55d936
Copyright 2026 Guillaume Baud and the Left to Solve contributors.
Apache License 2.0. See NOTICE and LICENSE-OMA.
The cuts below keep the sequence and needed helpers and omit the open theorem.
Imports are consolidated for local Mathlib 4.36.0.
-/
/-!
# Consecutive terms at composite indices in OEIS A211384

Source: https://oeis.org/A211384
Credit: @luciusacarr
-/

namespace OMA.S_oeis_a211384

/-- The table through index `steps + 2`, with a dummy entry at index zero.
The constraint from `d = n` is automatic. For the proper divisors, take
the least common multiple of their terms and round up strictly. -/
def terms : ℕ → Array ℕ
  | 0 => #[0, 1, 3]
  | steps + 1 =>
    let prev := terms steps
    let n := steps + 3
    let multiple := (List.range n).foldl (fun acc d =>
      if 0 < d ∧ n % d = 0 then Nat.lcm acc (prev[d]?.getD 1) else acc) 1
    let last := prev[n - 1]?.getD 0
    prev.push ((last / multiple + 1) * multiple)

def a (n : ℕ) : ℕ :=
  (terms (n - 2))[n]?.getD 0
end OMA.S_oeis_a211384

-- reductions/oeis-a211384.R1.lean by @simondev-yt-bot
namespace OMA.A211384

open OMA.S_oeis_a211384

private theorem terms_size (k : ℕ) : (terms k).size = k + 3 := by
  induction k with
  | zero => rfl
  | succ k ih => simp [terms, ih, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

private theorem terms_one (k : ℕ) : (terms k)[1]? = some 1 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have hlt : 1 < (terms k).size := by rw [terms_size]; omega
    rw [terms, Array.getElem?_push_lt hlt]
    simpa only [getElem?_pos (terms k) 1 hlt] using ih

private theorem terms_two (k : ℕ) : (terms k)[2]? = some 3 := by
  induction k with
  | zero => rfl
  | succ k ih =>
    have hlt : 2 < (terms k).size := by rw [terms_size]; omega
    rw [terms, Array.getElem?_push_lt hlt]
    simpa only [getElem?_pos (terms k) 2 hlt] using ih

private theorem pushed_value (xs : Array ℕ) (i x : ℕ) (hi : i = xs.size) :
    (xs.push x)[i]?.getD 0 = x := by
  subst i
  rw [getElem?_pos (xs.push x) xs.size (by simp), Array.getElem_push_eq]
  rfl

private theorem prime_fold (n : ℕ) (hp : n.Prime) (xs : Array ℕ)
    (hone : xs[1]? = some 1) (ds : List ℕ) (hds : ∀ d ∈ ds, d < n) :
    ds.foldl (fun acc d =>
      if 0 < d ∧ n % d = 0 then Nat.lcm acc (xs[d]?.getD 1) else acc) 1 = 1 := by
  induction ds with
  | nil => rfl
  | cons d ds ih =>
    have hlt := hds d (by simp)
    have htail : ∀ q ∈ ds, q < n := fun q hq => hds q (by simp [hq])
    rw [List.foldl_cons]
    by_cases h : 0 < d ∧ n % d = 0
    · have hd := (Nat.dvd_prime hp).mp (Nat.dvd_of_mod_eq_zero h.2)
      have : d = 1 := hd.resolve_right (ne_of_lt hlt)
      subst d
      simpa [hone, h] using ih htail
    · simpa [h] using ih htail

/-- After the special initial value at two, every prime index increases the sequence by one. -/
theorem prime_increment (n : ℕ) (hn : 3 ≤ n) (hp : n.Prime) :
    a n = a (n - 1) + 1 := by
  obtain ⟨k, rfl⟩ : ∃ k, n = k + 3 := ⟨n - 3, by omega⟩
  have hprev : k + 3 - 1 - 2 = k := by omega
  have hcurr : k + 3 - 2 = k + 1 := by omega
  have hfold := prime_fold (k + 3) hp (terms k) (terms_one k) (List.range (k + 3))
    (fun d hd => List.mem_range.mp hd)
  rw [a, a, hcurr, hprev, terms, hfold]
  rw [pushed_value _ _ _ (terms_size k).symm]
  simp [show k + 3 - 1 = k + 2 by omega]
end OMA.A211384

-- reductions/oeis-a211384.R1.H1.R1.lean by @ssseeesss83
namespace OMA.R_oeis_a211384_R1_H1_R1

open OMA.S_oeis_a211384

private theorem table_size (s : ℕ) : (terms s).size = s + 3 := by
  induction s with
  | zero => rfl
  | succ s ih => simp [terms, ih, Nat.add_assoc, Nat.add_comm, Nat.add_left_comm]

private theorem table_prefix {i t s : ℕ} (h : t ≤ s) (hi : i < t + 3) :
    (terms s)[i]? = (terms t)[i]? := by
  induction s, h using Nat.le_induction with
  | base => rfl
  | succ s hs ih =>
    have hb : i < (terms s).size := by rw [table_size]; omega
    rw [terms, Array.getElem?_push_lt hb]
    simpa only [getElem?_pos (terms s) i hb] using ih

private theorem table_entry {s i : ℕ} (hi : i < s + 3) :
    (terms s)[i]? = some (a i) := by
  have hb : i < (terms (i - 2)).size := by rw [table_size]; omega
  rw [table_prefix (show i - 2 ≤ s by omega) (by omega), a, getElem?_pos (terms (i - 2)) i hb]
  rfl

/-- The array fold in the definition rounds to the next multiple of the lcm of earlier terms. -/
theorem recurrence (n : ℕ) (hn : 3 ≤ n) :
    a n = (a (n - 1) / n.properDivisors.lcm a + 1) * n.properDivisors.lcm a := by
  obtain ⟨s, rfl⟩ : ∃ s, n = s + 3 := ⟨n - 3, by omega⟩
  let step := fun (acc d : ℕ) =>
    if 0 < d ∧ (s + 3) % d = 0 then Nat.lcm acc ((terms s)[d]?.getD 1) else acc
  have spec (ds : List ℕ) (acc z : ℕ) (bounded : ∀ d ∈ ds, d < s + 3) :
      ds.foldl step acc ∣ z ↔ acc ∣ z ∧
        ∀ d ∈ ds, d ∈ (s + 3).properDivisors → a d ∣ z := by
    induction ds generalizing acc with
    | nil => simp
    | cons d ds ih =>
      have hd := bounded d (by simp)
      have ht : ∀ e ∈ ds, e < s + 3 := fun e he => bounded e (by simp [he])
      rw [List.foldl_cons, ih _ ht]
      by_cases hm : d ∈ (s + 3).properDivisors
      · have hp := Nat.pos_of_mem_properDivisors hm
        have hmod := Nat.mod_eq_zero_of_dvd (Nat.mem_properDivisors.mp hm).1
        simp [step, hp, hmod, table_entry hd, Nat.lcm_dvd_iff, (Nat.mem_properDivisors.mp hm).1, hd, and_assoc]
      · have hskip : ¬ (0 < d ∧ (s + 3) % d = 0) :=
          fun h => hm (Nat.mem_properDivisors.mpr ⟨Nat.dvd_of_mod_eq_zero h.2, hd⟩)
        have hnd : ¬ d ∣ s + 3 := fun h => hm (Nat.mem_properDivisors.mpr ⟨h, hd⟩)
        simp [step, hskip, hnd]
  have eqv (z : ℕ) : (List.range (s + 3)).foldl step 1 ∣ z ↔
      (s + 3).properDivisors.lcm a ∣ z := by
    rw [spec _ _ _ (fun _ => List.mem_range.mp), Finset.lcm_dvd_iff]
    simp only [one_dvd, true_and, List.mem_range]
    exact ⟨fun h d hd => h d (Nat.mem_properDivisors.mp hd).2 hd, fun h d _ => h d⟩
  have hlcm := Nat.dvd_antisymm ((eqv _).mpr dvd_rfl) ((eqv _).mp dvd_rfl)
  have hp : (terms s)[s + 3 - 1]? = some (a (s + 3 - 1)) := table_entry (by omega)
  conv_lhs => rw [a, show s + 3 - 2 = s + 1 by omega, terms]
  change (((terms s).push ((_ / (List.range (s + 3)).foldl step 1 + 1) * _))[s + 3]?).getD 0 = _
  rw [hlcm, hp]
  simp only [Option.getD_some]
  rw [← table_size s, Array.getElem?_push_size]
  rfl

/-- Divisibility of positive indices is inherited by the sequence terms. -/
theorem term_dvd {d n : ℕ} (hd : d ∣ n) : a d ∣ a n := by
  by_cases hn : 3 ≤ n
  · have hle := Nat.le_of_dvd (by omega : 0 < n) hd
    rcases Nat.lt_or_ge d n with h | h
    · have hm := Finset.dvd_lcm (f := a) (Nat.mem_properDivisors.mpr ⟨hd, h⟩)
      rw [recurrence n hn]
      exact dvd_trans hm (dvd_mul_left _ _)
    · have heq : d = n := by omega
      simp [heq]
  · obtain rfl | rfl | rfl : n = 0 ∨ n = 1 ∨ n = 2 := by omega
    · exact dvd_zero _
    · simp [Nat.eq_one_of_dvd_one hd]
    · rcases (Nat.dvd_prime Nat.prime_two).mp hd with hd | hd <;> subst d <;> decide

private theorem unit_iff_lcm {n : ℕ} (hn : 3 ≤ n) :
    a n = a (n - 1) + 1 ↔ n.properDivisors.lcm a ∣ a (n - 1) + 1 := by
  conv_lhs => rw [recurrence n hn]
  constructor
  · intro h
    rw [← h]
    exact dvd_mul_left _ _
  · intro h
    rw [← Nat.succ_div_of_dvd h, Nat.div_mul_cancel h]

/-- One division by a prime gives every maximal proper divisor, and these suffice. -/
theorem unit_iff_prime_cofactors {n : ℕ} (hn : 3 ≤ n) :
    a n = a (n - 1) + 1 ↔
      ∀ p : ℕ, p.Prime → p ∣ n → a (n / p) ∣ a (n - 1) + 1 := by
  rw [unit_iff_lcm hn, Finset.lcm_dvd_iff]
  constructor
  · intro h p hp hd
    exact h _ (Nat.mem_properDivisors.mpr ⟨Nat.div_dvd_of_dvd hd, Nat.div_lt_self (by omega) hp.one_lt⟩)
  · intro h d hmem
    obtain ⟨hd, hlt⟩ := Nat.mem_properDivisors.mp hmem
    obtain ⟨c, hc⟩ := hd
    have hc1 : c ≠ 1 := by rintro rfl; simp_all
    obtain ⟨p, hp, t, ht⟩ := Nat.exists_prime_and_dvd hc1
    have heq : n = (d * t) * p := by rw [hc, ht]; ac_rfl
    have hp_n : p ∣ n := heq ▸ dvd_mul_left _ _
    apply dvd_trans (term_dvd (d := d) (n := n / p) ?_) (h p hp hp_n)
    rw [heq, Nat.mul_div_cancel _ hp.pos]
    exact dvd_mul_right _ _

/-- At a prime power the largest proper divisor alone gives the exact lcm. -/
theorem prime_power_lcm {p k : ℕ} (hp : p.Prime) :
    (p ^ (k + 1)).properDivisors.lcm a = a (p ^ k) := by
  apply Nat.dvd_antisymm
  · apply Finset.lcm_dvd
    intro d hd
    obtain ⟨j, hj, rfl⟩ := (Nat.mem_properDivisors_prime_pow hp _).mp hd
    exact term_dvd (pow_dvd_pow p (by omega : j ≤ k))
  · exact Finset.dvd_lcm ((Nat.mem_properDivisors_prime_pow hp _).mpr ⟨k, Nat.lt_succ_self k, rfl⟩)

theorem unit_iff_prime_power {p k : ℕ} (hp : p.Prime) (hn : 3 ≤ p ^ (k + 1)) :
    a (p ^ (k + 1)) = a (p ^ (k + 1) - 1) + 1 ↔
      a (p ^ k) ∣ a (p ^ (k + 1) - 1) + 1 := by
  rw [unit_iff_lcm hn, prime_power_lcm hp]
end OMA.R_oeis_a211384_R1_H1_R1

-- reductions/oeis-a211384.R1.H1.R1.H2.R1.lean by @woud420
namespace OMA.R_oeis_a211384_R1_H1_R1_H2_R1

open OMA.S_oeis_a211384
open OMA.R_oeis_a211384_R1_H1_R1

lemma term_pos (n : ℕ) (hn : 1 ≤ n) : 0 < a n := by
  induction n using Nat.strong_induction_on with
  | ind n ih =>
    by_cases hn3 : 3 ≤ n
    · let L := n.properDivisors.lcm a
      have hL : 0 < L := by
        apply Nat.pos_of_ne_zero
        apply Finset.lcm_ne_zero_iff.mpr
        intro d hd
        have hdpos := Nat.pos_of_mem_properDivisors hd
        have hdlt := (Nat.mem_properDivisors.mp hd).2
        exact Nat.ne_of_gt (ih d hdlt hdpos)
      rw [recurrence n hn3]
      exact Nat.mul_pos (Nat.succ_pos _) hL
    · have : n = 1 ∨ n = 2 := by omega
      rcases this with rfl | rfl <;> decide

lemma term_step (n : ℕ) : a n < a (n + 1) := by
  by_cases hn : 2 ≤ n
  · let L := (n + 1).properDivisors.lcm a
    have hL : 0 < L := by
      apply Nat.pos_of_ne_zero
      apply Finset.lcm_ne_zero_iff.mpr
      intro d hd
      exact Nat.ne_of_gt (term_pos d (Nat.pos_of_mem_properDivisors hd))
    have hmod := Nat.mod_lt (a n) hL
    have hdiv := Nat.mod_add_div (a n) L
    rw [Nat.mul_comm L (a n / L)] at hdiv
    rw [recurrence (n + 1) (by omega), Nat.add_sub_cancel]
    change a n < (a n / L + 1) * L
    rw [Nat.add_mul, Nat.one_mul]
    omega
  · have : n = 0 ∨ n = 1 := by omega
    rcases this with rfl | rfl <;> decide

lemma term_strictMono : StrictMono a := strictMono_nat_of_lt_succ term_step

def H3 : Prop := ∀ n : ℕ, 26 ≤ n → ¬ 2 ∣ n → ¬ IsPrimePow n →
  ¬ (a (n - 1) + 1).Prime → IsPrimePow (a (n - 1) + 1) →
  ¬ 15 ∣ n → ¬ 33 ∣ n →
  (∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d) →
  (∀ d : ℕ, d < n → d ∣ n → Nat.Coprime (a d) (a (n - 1))) →
  ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n / p) ∣ a (n - 1) + 1
end OMA.R_oeis_a211384_R1_H1_R1_H2_R1

-- Local results
namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

lemma above_one {d : ℕ} (hd : 1 < d) : 1 < a d := by
  have h := term_strictMono hd
  rwa [show a 1 = 1 by decide] at h

/-- No divisibility relation between the two indices is needed. -/
theorem shared_base {n d e : ℕ} (hd : 1 < d) (hde : d < e)
    (hdn : d ∣ n) (hen : e ∣ n) (h : IsPrimePow (a n)) :
    ∃ r i j : ℕ, r.Prime ∧ 0 < i ∧ i < j ∧ a d = r ^ i ∧ a e = r ^ j := by
  obtain ⟨r, k, hr, _, he⟩ := (isPrimePow_nat_iff _).mp h
  have h1 := term_dvd hdn
  have h2 := term_dvd hen
  rw [← he] at h1 h2
  obtain ⟨i, _, hi⟩ := (Nat.dvd_prime_pow hr).mp h1
  obtain ⟨j, _, hj⟩ := (Nat.dvd_prime_pow hr).mp h2
  refine ⟨r, i, j, hr, ?_, ?_, hi, hj⟩
  · by_contra! hz
    have := above_one hd
    rw [hi, show i = 0 by omega, pow_zero] at this
    omega
  · have hm := term_strictMono hde
    rw [hi, hj] at hm
    exact lt_of_not_ge fun hji => (not_le_of_gt hm) (Nat.pow_le_pow_right hr.pos hji)

theorem cofactor_failure {n : ℕ} (hn : 3 ≤ n) (h : a n ≠ a (n-1) + 1) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n/p) ∣ a (n-1) + 1 := by
  by_contra! hnone
  exact h ((unit_iff_prime_cofactors hn).mpr hnone)

lemma three_dvd_of_even {n : ℕ} (hn : 2 ∣ n) : 3 ∣ a n := by
  exact (show a 2 = 3 by decide) ▸ term_dvd hn

lemma even_of_three {n : ℕ} (hn : 3 ∣ n) : 2 ∣ a n := by
  exact dvd_trans (show 2 ∣ a 3 by decide) (term_dvd hn)

lemma even_of_four {n : ℕ} (hn : 4 ∣ n) : 2 ∣ a n := by
  exact dvd_trans (show 2 ∣ a 4 by decide) (term_dvd hn)

lemma prime_residue {q : ℕ} (hq : q.Prime) (h3 : 3 < q) (ha : 2 ∣ a q) :
    q % 12 = 11 := by
  have hodd := hq.eq_two_or_odd.resolve_left (by omega)
  have hd3 : ¬ 3 ∣ q := fun h => by
    rcases (Nat.dvd_prime hq).mp h with h | h <;> omega
  have hi := prime_increment q (by omega) hq
  have hd4 : ¬ 4 ∣ q - 1 := fun h => by have := even_of_four h; omega
  have hd : ¬ 3 ∣ q - 1 := fun h => by have := even_of_three h; omega
  have h3r : q % 3 = 2 := by omega
  have h4r : q % 4 = 3 := by omega
  rw [← Nat.mod_mod_of_dvd q (by decide : 3 ∣ 12)] at h3r
  rw [← Nat.mod_mod_of_dvd q (by decide : 4 ∣ 12)] at h4r
  generalize ht : q % 12 = t at *
  have ht12 : t < 12 := ht ▸ Nat.mod_lt q (by decide)
  interval_cases t <;> norm_num at *

lemma two_base {n : ℕ} (h3 : 3 ∣ n) (h : IsPrimePow (a n)) :
    ∃ k : ℕ, 0 < k ∧ a n = 2 ^ k := by
  obtain ⟨r,k,hr,hk,hpow⟩ := (isPrimePow_nat_iff _).mp h
  have hd := even_of_three h3
  rw [← hpow] at hd
  have heq := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hr).mp
    (Nat.prime_two.dvd_of_dvd_pow hd)
  subst r
  exact ⟨k,hk,hpow.symm⟩

lemma even_exponent {k : ℕ} (hk : 2 ^ k % 3 = 1) : ∃ t : ℕ, k = 2*t := by
  have hpow : 4 ^ (k/2) % 3 = 1 := by rw [Nat.pow_mod]; simp
  refine ⟨k/2, ?_⟩
  by_contra h
  conv at hk => lhs; lhs; rhs; rw [show k = 2 * (k/2) + 1 by omega]
  rw [pow_succ, pow_mul, show (2:ℕ)^2 = 4 by decide, Nat.mul_mod, hpow] at hk
  contradiction

/-- Structural constraints on the part of H3 with 3 dividing the index. -/
theorem three_constraints {n : ℕ} (hn : 3 ≤ n) (ho : ¬ 2 ∣ n) (h3 : 3 ∣ n)
    (hu : a n = a (n-1) + 1) (hp : IsPrimePow (a n)) :
    (∃ t : ℕ, 0 < t ∧ a n = 4^t) ∧ ¬ 9 ∣ n ∧ n % 4 = 3 ∧
      ∀ q : ℕ, q.Prime → 3 < q → q ∣ n → q % 12 = 11 := by
  obtain ⟨k,hk,hpow⟩ := two_base h3 hp
  have he := even_of_three h3
  have h4 : ¬ 4 ∣ n-1 := fun h => by have := even_of_four h; omega
  refine ⟨?_, ?_, by omega, ?_⟩
  · have hmod := three_dvd_of_even (show 2 ∣ n-1 by omega)
    obtain ⟨t,ht⟩ := even_exponent (k := k) (by omega)
    exact ⟨t, by omega, by rw [hpow,ht,pow_mul]; rfl⟩
  · intro h9
    have hd := dvd_trans (by decide : 5 ∣ a 9) (term_dvd h9)
    rw [hpow] at hd
    exact (by decide : ¬ 5 ∣ 2) ((by decide : Nat.Prime 5).dvd_of_dvd_pow hd)
  · intro q hq hq3 hqn
    apply prime_residue hq hq3
    have hd := term_dvd hqn
    rw [hpow] at hd
    obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hd
    have hgt := above_one (d := q) (by omega)
    have hjp : j ≠ 0 := by
      intro hz
      rw [hj,hz,pow_zero] at hgt
      omega
    rw [hj]
    exact dvd_pow_self _ hjp

theorem three_times_prime {q : ℕ} (hq : q.Prime) (hl : 3 < q)
    (hp : IsPrimePow (a (3*q-1) + 1)) :
    ∃ p : ℕ, p.Prime ∧ p ∣ 3*q ∧ ¬ a (3*q/p) ∣ a (3*q-1) + 1 := by
  apply cofactor_failure (by omega)
  intro hu
  have hodd := hq.eq_two_or_odd.resolve_left (by omega)
  rw [← hu] at hp
  obtain ⟨_, _, hn, hq'⟩ := three_constraints (n := 3*q) (by omega)
    (by omega) (dvd_mul_right _ _) hu hp
  have := hq' q hq hl (dvd_mul_left _ _)
  omega

/-- Finite tests. These are hypotheses, not assumed axioms. -/
def PrimeScreen (B : ℕ) : Prop :=
  ∀ q : ℕ, q.Prime → 19 < q → q ≤ B →
    ∀ r j : ℕ, r.Prime → 2 ≤ j → a q ≠ r ^ j

def SquareScreen (B : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ^ 2 ≤ B →
    ∀ r j : ℕ, r.Prime → 2 ≤ j → a (p ^ 2) ≠ r ^ j

set_option maxRecDepth 8192 in
set_option maxHeartbeats 1000000 in
lemma small_pair (d q : ℕ) (hd : 1 < d) (hdq : d < q)
    (hq : q.Prime) (hb : q ≤ 19) : ¬ a d ∣ a q := by
  have h : ∀ u v : Fin 20, 1 < u.val → u.val < v.val → v.val.Prime →
      ¬ a u.val ∣ a v.val := by decide +kernel
  exact h ⟨d,by omega⟩ ⟨q,by omega⟩ hd hdq hq

/-- Every other nontrivial divisor forces the larger prime index above B. -/
theorem large_factor {B n d q : ℕ} (hs : PrimeScreen B)
    (hd : 1 < d) (hdq : d < q) (hq : q.Prime)
    (hdn : d ∣ n) (hqn : q ∣ n) (h : IsPrimePow (a n)) : B < q := by
  obtain ⟨r,i,j,hr,hi,hij,hdi,hqj⟩ := shared_base hd hdq hdn hqn h
  by_cases hb : q ≤ 19
  · exfalso
    apply small_pair d q hd hdq hq hb
    rw [hdi,hqj]
    exact pow_dvd_pow _ hij.le
  exact lt_of_not_ge fun hle => hs q hq (by omega) hle r j hr (by omega) hqj

theorem large_square {B n p : ℕ} (hs : SquareScreen B)
    (hp : p.Prime) (hd : p^2 ∣ n) (h : IsPrimePow (a n)) : B < p^2 := by
  have hlt : p < p^2 := by
    rw [pow_two]
    simpa only [Nat.mul_one] using Nat.mul_lt_mul_of_pos_left hp.one_lt hp.pos
  have hpn := dvd_trans (dvd_pow_self p (by decide : 2 ≠ 0)) hd
  obtain ⟨r,i,j,hr,hi,hij,_,hj⟩ := shared_base hp.one_lt hlt hpn hd h
  exact lt_of_not_ge fun hle => hs p hp hle r j hr (by omega) hj

lemma two_primes {n : ℕ} (hn : 2 ≤ n) (hm : ¬ IsPrimePow n) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p < q ∧ p ∣ n ∧ q ∣ n := by
  obtain ⟨u,hu,v,hv,huv⟩ := (Nat.not_isPrimePow_iff_nontrivial_of_two_le hn).mp hm
  obtain ⟨hup,hud,_⟩ := Nat.mem_primeFactors.mp hu
  obtain ⟨hvp,hvd,_⟩ := Nat.mem_primeFactors.mp hv
  rcases lt_or_gt_of_ne huv with h | h
  · exact ⟨u,v,hup,hvp,h,hud,hvd⟩
  · exact ⟨v,u,hvp,hup,h,hvd,hud⟩

theorem small_divisor_prime {B n d : ℕ} (hs : PrimeScreen B) (ht : SquareScreen B)
    (hd : 1 < d) (hdb : d ≤ B) (hdn : d ∣ n) (ha : IsPrimePow (a n)) :
    d.Prime := by
  by_cases h : IsPrimePow d
  · obtain ⟨p,k,hp,hk,rfl⟩ := (isPrimePow_nat_iff d).mp h
    rcases Nat.eq_or_lt_of_le (show 1 ≤ k from hk) with he | hlt
    · simpa [← he] using hp
    · have hd2 := pow_dvd_pow p (show 2 ≤ k from hlt)
      have hle := Nat.le_of_dvd (by omega : 0 < p ^ k) hd2
      have := large_square ht hp (dvd_trans hd2 hdn) ha
      omega
  obtain ⟨p,q,hp,hq,hlt,hpd,hqd⟩ := two_primes hd h
  have hle := Nat.le_of_dvd (by omega : 0 < d) hqd
  have := large_factor hs hp.one_lt hlt hq (dvd_trans hpd hdn) (dvd_trans hqd hdn) ha
  omega

/-- Below B² a mixed index with a prime-power value must be semiprime. -/
theorem semiprime_below_square {B n : ℕ} (hs : PrimeScreen B) (ht : SquareScreen B)
    (hn : 2 ≤ n) (hm : ¬ IsPrimePow n) (hb : n ≤ B ^ 2)
    (ha : IsPrimePow (a n)) :
    ∃ p q : ℕ, p.Prime ∧ q.Prime ∧ p < B ∧ B < q ∧ n = p*q := by
  obtain ⟨u,q,hu,hq,hlt,hun,hqn⟩ := two_primes hn hm
  have hlarge := large_factor hs hu.one_lt hlt hq hun hqn ha
  obtain ⟨p,hEq⟩ := hqn
  have hp : 1 < p := by
    rcases Nat.lt_trichotomy p 1 with he | he | he
    · rw [show p = 0 by omega, mul_zero] at hEq
      omega
    · rw [he, mul_one] at hEq
      exact (hm (hEq.symm ▸ hq.isPrimePow)).elim
    · exact he
  have hpb : p < B := by
    by_contra! hge
    have hmul := Nat.mul_lt_mul_of_pos_right hlarge (show 0 < p by omega)
    rw [hEq, pow_two] at hb
    exact (not_lt_of_ge (le_trans hb (Nat.mul_le_mul_left B hge))) hmul
  have he : n = p*q := hEq.trans (Nat.mul_comm q p)
  exact ⟨p,q,small_divisor_prime hs ht hp hpb.le ⟨q,he⟩ ha,hq,hpb,hlarge,he⟩

/-- The subcase 3 | n needs only the prime-index screen. -/
theorem three_below_square {B n : ℕ} (hs : PrimeScreen B)
    (hn : 3 < n) (ho : ¬ 2 ∣ n) (h3 : 3 ∣ n)
    (hb : n ≤ 3 * B ^ 2) (ha : IsPrimePow (a (n-1)+1)) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n/p) ∣ a (n-1)+1 := by
  apply cofactor_failure hn.le
  intro hu
  have hpow : IsPrimePow (a n) := hu.symm ▸ ha
  have h9 := (three_constraints hn.le ho h3 hu hpow).2.1
  obtain ⟨m,rfl⟩ := h3
  have hm : 1 < m := by omega
  have hprime := Nat.minFac_prime (show m ≠ 1 by omega)
  have hd := Nat.minFac_dvd m
  have hdn : m.minFac ∣ 3*m := dvd_mul_of_dvd_right hd _
  have hl : 3 < m.minFac := by
    have := hprime.two_le
    by_contra! hle
    rcases (show m.minFac = 2 ∨ m.minFac = 3 by omega) with h | h
    · rw [h] at hdn
      contradiction
    · rw [h] at hd
      omega
  by_cases hp : m.Prime
  · have h3m := Nat.le_of_dvd (by omega : 0 < m) hd
    obtain ⟨p,pp,hpd,hbad⟩ := three_times_prime hp (by omega) ha
    exact hbad ((unit_iff_prime_cofactors hn.le).mp hu p pp hpd)
  have hmin := Nat.minFac_sq_le_self (by omega : 0 < m) hp
  have hgt := large_factor hs (by decide : 1 < 3) hl hprime
    (dvd_mul_right 3 m) hdn hpow
  have hsq : B^2 < m.minFac^2 := Nat.pow_lt_pow_left hgt (by decide)
  omega

lemma pow_two_at_factor {n q : ℕ} (hp : IsPrimePow (a n)) (he : 2 ∣ a n)
    (hq : q.Prime) (hd : q ∣ n) : ∃ j : ℕ, 2 ≤ j ∧ a q = 2 ^ j := by
  obtain ⟨r,k,hr,_,hrk⟩ := (isPrimePow_nat_iff _).mp hp
  have hdv := term_dvd hd
  rw [← hrk] at he hdv
  have hr2 := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hr).mp
    (Nat.prime_two.dvd_of_dvd_pow he)
  subst r
  obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow Nat.prime_two).mp hdv
  have hmin := term_strictMono.monotone hq.two_le
  rw [show a 2 = 3 by decide,hj] at hmin
  refine ⟨j, ?_, hj⟩
  by_contra! h
  interval_cases j <;> norm_num at hmin

lemma even_prime_factor {B n q : ℕ} (hs : PrimeScreen B)
    (ho : ¬ 2 ∣ n) (h3 : ¬ 3 ∣ n)
    (hp : IsPrimePow (a n)) (he : 2 ∣ a n) (hq : q.Prime) (hd : q ∣ n) :
    B < q ∧ q % 4 = 3 := by
  have hl : 3 < q := by
    have := hq.two_le
    by_contra! hle
    rcases (show q = 2 ∨ q = 3 by omega) with e | e <;> subst q <;> contradiction
  obtain ⟨j,hj,heq⟩ := pow_two_at_factor hp he hq hd
  have h4 : a 3 ∣ a q := by
    rw [show a 3 = 2^2 by decide, heq]
    exact pow_dvd_pow 2 hj
  have hq19 : 19 < q :=
    lt_of_not_ge fun hle => small_pair 3 q (by decide) hl hq hle h4
  have hres := prime_residue hq hl (dvd_trans (by decide : 2 ∣ a 3) h4)
  refine ⟨lt_of_not_ge fun hle => hs q hq hq19 hle 2 j Nat.prime_two hj heq, ?_⟩
  rw [← Nat.mod_mod_of_dvd q (by decide : 4 ∣ 12), hres]

/-- If 3 does not divide n, the even prime-power case actually scales to B³.
No assumption that n has two distinct prime factors is needed. -/
theorem even_below_cube {B n : ℕ} (hs : PrimeScreen B)
    (hn : 3 < n) (hc : ¬ n.Prime) (ho : ¬ 2 ∣ n) (h3 : ¬ 3 ∣ n)
    (hb : n ≤ B ^ 3) (ha : IsPrimePow (a (n-1)+1)) (he : 2 ∣ a (n-1)+1) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n/p) ∣ a (n-1)+1 := by
  apply cofactor_failure hn.le
  intro hu
  rw [← hu] at ha he
  have h4 : ¬ 4 ∣ n-1 := fun h => by have := even_of_four h; omega
  have hres : n % 4 = 3 := by omega
  have hf := fun {q : ℕ} (hq : q.Prime) (hd : q ∣ n) =>
    even_prime_factor hs ho h3 ha he hq hd
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd (show n ≠ 1 by omega)
  obtain ⟨hbp,hp4⟩ := hf hp hd
  obtain ⟨m,hm⟩ := hd
  have hm0 : 0 < m := by
    by_contra! hz
    rw [show m = 0 by omega, mul_zero] at hm
    omega
  have hm1 : m ≠ 1 := by
    intro h
    rw [h, mul_one] at hm
    exact hc (hm.symm ▸ hp)
  have hmnp : ¬ m.Prime := by
    intro hmp
    have h4m := (hf hmp ⟨p,hm.trans (Nat.mul_comm p m)⟩).2
    rw [hm,Nat.mul_mod,hp4,h4m] at hres
    contradiction
  have hmn : m ∣ n := ⟨p,hm.trans (Nat.mul_comm p m)⟩
  have hbm := (hf (Nat.minFac_prime hm1) (dvd_trans (Nat.minFac_dvd m) hmn)).1
  have hlt : B^2 < m := lt_of_lt_of_le (Nat.pow_lt_pow_left hbm (by decide))
    (Nat.minFac_sq_le_self hm0 hmnp)
  rw [hm,show B^3 = B * B^2 by rw [pow_succ, Nat.mul_comm]] at hb
  exact (not_lt_of_ge hb) (lt_of_le_of_lt (Nat.mul_le_mul_left B hlt.le)
    (Nat.mul_lt_mul_of_pos_right hbp hm0))


section Density
open Filter ArithmeticFunction ArithmeticFunction.vonMangoldt
open scoped Topology

noncomputable def recip {m : ℕ} (u : ZMod m) (n : ℕ) : ℝ :=
  if n.Prime ∧ (n : ZMod m) = u then (n : ℝ)⁻¹ else 0

lemma scaled_bound {m : ℕ} (u : ZMod m) (n : ℕ) {x : ℝ} (hx : x ∈ Set.Ioc 1 2) :
    ‖(x-1) * (residueClass u n / (n : ℝ)^x)‖ ≤
      recip u n + (if n.Prime then 0 else residueClass u n) / (n : ℝ) := by
  have hx0 : 0 < x - 1 := sub_pos.mpr hx.1
  have hnn := residueClass_nonneg u n
  rw [Real.norm_of_nonneg (by positivity)]
  rcases n.eq_zero_or_pos with rfl | hn
  · simp [recip]
  have hnr : 0 < (n:ℝ) := Nat.cast_pos.mpr hn
  by_cases h : n.Prime
  · by_cases he : (n : ZMod m) = u
    · have hres : residueClass u n = Real.log n := by
        simp [residueClass, Set.indicator_of_mem, he, vonMangoldt_apply_prime h]
      have hle := (le_div_iff₀' hx0).mp (Real.log_le_rpow_div hnr.le hx0)
      rw [recip, ite_eq_left ⟨h,he⟩, ite_eq_left h, zero_div, add_zero, hres,
        ← mul_div_assoc, div_le_iff₀ (by positivity : 0 < (n : ℝ)^x)]
      calc
        _ ≤ (n : ℝ)^(x-1) := hle
        _ = (n : ℝ)⁻¹ * (n : ℝ)^x := by rw [sub_eq_neg_add,Real.rpow_add hnr, Real.rpow_neg_one]
    · simp [recip, h, he, residueClass, Set.indicator]
  · rw [recip, ite_eq_right (by simp [h]), zero_add, ite_eq_right h]
    calc
      _ ≤ 1 * (residueClass u n / (n : ℝ)^x) :=
        mul_le_mul_of_nonneg_right (by linarith [hx.2]) (by positivity)
      _ ≤ _ := by
        rw [one_mul]
        apply div_le_div_of_nonneg_left hnn hnr
        conv_lhs => rw [← Real.rpow_one n]
        exact Real.rpow_le_rpow_of_exponent_le (by norm_cast) hx.1.le

/-- Passage from the von Mangoldt series to ordinary prime reciprocals. -/
theorem reciprocal_diverges {m : ℕ} [NeZero m] {u : ZMod m} (hu : IsUnit u) :
    ¬ Summable (recip u) := by
  intro hs
  let f : ℝ → ℕ → ℝ := fun x n => (x-1)*(residueClass u n/(n:ℝ)^x)
  have hdom := hs.add (summable_residueClass_non_primes_div u)
  have hpoint (n : ℕ) : Tendsto (fun x => f x n) (𝓝[>] (1:ℝ)) (𝓝 0) := by
    rcases n.eq_zero_or_pos with rfl | hn
    · simp [f]
    have hcont : ContinuousAt (fun x => f x n) 1 := by
      unfold f
      exact (continuousAt_id.sub continuousAt_const).mul
        (continuousAt_const.div (Real.continuousAt_const_rpow (a := (n:ℝ)) (by positivity))
          (by change (n:ℝ) ^ (1:ℝ) ≠ 0; positivity))
    have h := hcont.continuousWithinAt (s := Set.Ioi (1:ℝ))
    simpa [ContinuousWithinAt, f] using h
  have hlim : Tendsto (fun x => ∑' n, f x n) (𝓝[>] (1:ℝ)) (𝓝 0) := by
    have h := tendsto_tsum_of_dominated_convergence (f := f) (g := fun _ => 0)
      hdom hpoint (by
        filter_upwards [Ioc_mem_nhdsGT (by norm_num : (1:ℝ) < 2)] with x hx
        exact fun n => scaled_bound u n hx)
    simpa using h
  obtain ⟨C,hC⟩ := LSeries_residueClass_lower_bound hu
  have hid : Tendsto (fun x : ℝ => x) (𝓝[>] 1) (𝓝 1) := tendsto_nhdsWithin_of_tendsto_nhds tendsto_id
  have hlim' : Tendsto (fun x => (m.totient:ℝ)⁻¹ - (x-1)*C)
      (𝓝[>] (1:ℝ)) (𝓝 (m.totient:ℝ)⁻¹) := by
    simpa using (tendsto_const_nhds (x := (m.totient:ℝ)⁻¹)).sub
      ((hid.sub (tendsto_const_nhds (x := (1:ℝ)))).mul (tendsto_const_nhds (x := C)))
  have hle : (m.totient:ℝ)⁻¹ ≤ 0 := by
    apply le_of_tendsto_of_tendsto hlim' hlim
    filter_upwards [Ioc_mem_nhdsGT (by norm_num : (1:ℝ) < 2)] with x hx
    have hpos := sub_pos.mpr hx.1
    have h := mul_le_mul_of_nonneg_left (hC hx) hpos.le
    rw [mul_sub, mul_div_cancel₀ _ hpos.ne'] at h
    simpa only [f,tsum_mul_left] using h
  have hm : 0 < m.totient := Nat.totient_pos.mpr (NeZero.pos m)
  exact (not_le_of_gt (by positivity : 0 < (m.totient:ℝ)⁻¹)) hle

#print reciprocal_diverges
#print axioms reciprocal_diverges

lemma prod_prime_mem {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime)
    {q : ℕ} (hq : q.Prime) (hd : q ∣ ∏ x ∈ s, x) : q ∈ s := by
  obtain ⟨p,hp,hdp⟩ := (hq.prime.dvd_finsetProd_iff (fun x : ℕ => x)).mp hd
  exact (Nat.prime_dvd_prime_iff_eq hq (hs p hp)).mp hdp ▸ hp

lemma totient_estimate {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) :
    (1 + ∑ p ∈ s, (p:ℝ)⁻¹) * ((∏ p ∈ s, p).totient : ℝ) ≤ ((∏ p ∈ s, p : ℕ):ℝ) := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert p s hps ih =>
    have hp := hs p (Finset.mem_insert_self _ _)
    have hpr : 0 < (p:ℝ) := Nat.cast_pos.mpr hp.pos
    have hs' : ∀ t ∈ s, t.Prime := fun t ht => hs t (Finset.mem_insert_of_mem ht)
    have hnd : ¬ p ∣ ∏ t ∈ s, t := fun hd => hps (prod_prime_mem hs' hp hd)
    have hadd : 0 ≤ ∑ t ∈ s, (t:ℝ)⁻¹ := by positivity
    have haux : (1 + ((p:ℝ)⁻¹ + ∑ t ∈ s, (t:ℝ)⁻¹)) * ((p:ℝ)-1) ≤
        (p:ℝ) * (1 + ∑ t ∈ s, (t:ℝ)⁻¹) := by
      nlinarith [mul_inv_cancel₀ hpr.ne', inv_pos.mpr hpr]
    rw [Finset.sum_insert hps, Finset.prod_insert hps,
        Nat.totient_mul_of_prime_of_not_dvd hp hnd, Nat.cast_mul, Nat.cast_mul,
        Nat.cast_sub (by have := hp.two_le; omega), Nat.cast_one, ← mul_assoc]
    exact (mul_le_mul_of_nonneg_right haux (by positivity)).trans
      (by rw [mul_assoc]; exact mul_le_mul_of_nonneg_left (ih hs') hpr.le)

/-- A finite block of primes equal to one modulo m, missed by few integers. -/
theorem prime_block (m : ℕ) [NeZero m] {ε : ℝ} (hε : 0 < ε) :
    ∃ D : ℕ, 0 < D ∧ (D.totient : ℝ) < ε * D ∧
      ∀ q : ℕ, q.Prime → q ∣ D → m ∣ q-1 := by
  have h : ∃ s : Finset ℕ, 1/ε < ∑ p ∈ s, recip (1 : ZMod m) p := by
    by_contra! hb
    apply reciprocal_diverges (isUnit_one (M := ZMod m))
    exact summable_of_sum_le (by
      intro p
      change 0 ≤ recip (1 : ZMod m) p
      unfold recip
      split <;> positivity) hb
  obtain ⟨s,hs⟩ := h
  let t := s.filter fun p : ℕ => p.Prime ∧ (p : ZMod m) = 1
  have ht (p : ℕ) (h : p ∈ t) : p.Prime := (Finset.mem_filter.mp h).2.1
  have hsum : 1/ε < ∑ p ∈ t, (p:ℝ)⁻¹ := by
    simpa only [t,Finset.sum_filter,recip] using hs
  let D := ∏ p ∈ t, p
  have hd : 0 < D := Finset.prod_pos (fun p h => (ht p h).pos)
  refine ⟨D, hd, ?_, ?_⟩
  · have hϕ := Nat.totient_pos.mpr hd
    have hle : (1/ε)*(D.totient:ℝ) < (D:ℝ) :=
      lt_of_lt_of_le (mul_lt_mul_of_pos_right (show 1/ε < 1 + ∑ p ∈ t, (p:ℝ)⁻¹ by linarith)
        (Nat.cast_pos.mpr hϕ)) (totient_estimate ht)
    rw [div_mul_eq_mul_div,one_mul,div_lt_iff₀ hε,mul_comm] at hle
    exact hle
  · intro q hq hqd
    have hmod : (q : ZMod m) = 1 := (Finset.mem_filter.mp (prod_prime_mem ht hq hqd)).2.2
    have hmo : (1 : ℕ) ≡ q [MOD m] := (ZMod.natCast_eq_natCast_iff 1 q m).mp
      (by simpa only [Nat.cast_one] using hmod.symm)
    exact (Nat.modEq_iff_dvd' (show 1 ≤ q from hq.pos)).mp hmo

#print prime_block
#print axioms prime_block

lemma two_terms_coprime {d q : ℕ} (hq : q.Prime) (hl : 3 ≤ q)
    (hd : d ∣ q-1) : Nat.Coprime (a d) (a q) := by
  rw [prime_increment q hl hq]
  exact (show Nat.Coprime (a (q-1)) (a (q-1)+1) by simp).of_dvd_left (term_dvd hd)

/-- Adjoining a prime factor q with d | q-1 forces another prime in the value. -/
theorem growth_at_link {d q n : ℕ} (hn : 0 < n)
    (hdn : d ∣ n) (hqn : q ∣ n) (hq : q.Prime) (hl : 3 ≤ q)
    (hd : d ∣ q-1) :
    (a d).primeFactors.card < (a n).primeFactors.card := by
  have han := (term_pos n hn).ne'
  have hs := Nat.primeFactors_mono (term_dvd hdn) han
  have hcop := two_terms_coprime hq hl hd
  obtain ⟨r,hr,hrd⟩ := Nat.exists_prime_and_dvd (above_one hq.one_lt).ne'
  apply Finset.card_lt_card
  refine ⟨hs, ?_⟩
  intro hsub
  have hrn := Nat.mem_primeFactors.mpr ⟨hr, dvd_trans hrd (term_dvd hqn), han⟩
  exact hr.ne_one (Nat.eq_one_of_dvd_coprimes hcop
    (Nat.dvd_of_mem_primeFactors (hsub hrn)) hrd)

theorem link_obstruction {d q n : ℕ} (hn : 3 ≤ n)
    (hd1 : 1 < d) (hdn : d ∣ n) (hqn : q ∣ n) (hq : q.Prime) (hl : 3 ≤ q)
    (hd : d ∣ q-1) (ha : IsPrimePow (a (n-1)+1)) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n/p) ∣ a (n-1)+1 := by
  apply cofactor_failure hn
  intro hu
  rw [← hu, isPrimePow_iff_card_primeFactors_eq_one] at ha
  have h := growth_at_link (by omega : 0 < n) hdn hqn hq hl hd
  have haz : (a d).primeFactors ≠ ∅ :=
    fun hz => by have := Nat.primeFactors_eq_empty.mp hz; have := above_one hd1; omega
  have := Finset.card_pos.mpr (Finset.nonempty_iff_ne_empty.mpr haz)
  omega

#print growth_at_link
#print axioms growth_at_link
#print link_obstruction
#print axioms link_obstruction

def bad (M k X : ℕ) : Finset ℕ :=
  (Finset.Ico 1 (1+X)).filter fun n => (a (Nat.gcd M n)).primeFactors.card < k

lemma lift_block {M D k X : ℕ}
    (hblock : ∀ q : ℕ, q.Prime → q ∣ D → 2*M ∣ q-1) :
    bad (M*D) (k+1) X ⊆ bad M k X ∪
      (Finset.Ico 1 (1+X)).filter (Nat.Coprime D) := by
  intro n hn
  obtain ⟨hmem,hbad⟩ := Finset.mem_filter.mp hn
  apply Finset.mem_union.mpr
  by_cases hc : D.Coprime n
  · exact Or.inr (Finset.mem_filter.mpr ⟨hmem,hc⟩)
  refine Or.inl (Finset.mem_filter.mpr ⟨hmem,?_⟩)
  have hpos : 0 < n := (Finset.mem_Ico.mp hmem).1
  obtain ⟨q,hq,hqd⟩ := Nat.exists_prime_and_dvd (show Nat.gcd D n ≠ 1 from hc)
  have hdD := dvd_trans hqd (Nat.gcd_dvd_left D n)
  have hdn := dvd_trans hqd (Nat.gcd_dvd_right D n)
  have hl := hblock q hq hdD
  have hq3 : 3 ≤ q := by
    have h2 := dvd_trans (dvd_mul_right 2 M) hl
    have := hq.two_le
    omega
  have hlink := dvd_trans (Nat.gcd_dvd_left M n) (dvd_trans (dvd_mul_left M 2) hl)
  have hgn := Nat.dvd_gcd
    (dvd_trans (Nat.gcd_dvd_left M n) (dvd_mul_right M D)) (Nat.gcd_dvd_right M n)
  have hqn := Nat.dvd_gcd (dvd_trans hdD (dvd_mul_left D M)) hdn
  have h := growth_at_link (Nat.gcd_pos_of_pos_right (M*D) hpos) hgn hqn hq hq3 hlink
  omega

lemma missed_block {X D : ℕ} (hD : 0 < D) (hDX : D ≤ X)
    {ε : ℝ} (hε : 0 < ε) (hr : (D.totient:ℝ) < ε / 4 * D) :
    (((Finset.Ico 1 (1+X)).filter (Nat.Coprime D)).card : ℝ) ≤ ε / 2 * X := by
  have hmul : D * (X / D + 1) ≤ 2 * X := by
    rw [Nat.mul_add, Nat.mul_one]
    have := Nat.mul_div_le X D
    omega
  calc
    _ ≤ ((D.totient * (X/D+1) : ℕ):ℝ) := by
      exact_mod_cast Nat.Ico_filter_coprime_le 1 X hD.ne'
    _ = (D.totient:ℝ) * ((X/D+1 : ℕ):ℝ) := Nat.cast_mul _ _
    _ ≤ (ε/4*D) * ((X/D+1 : ℕ):ℝ) := mul_le_mul_of_nonneg_right hr.le (by positivity)
    _ = ε/4 * ((D*(X/D+1) : ℕ):ℝ) := by rw [Nat.cast_mul D, mul_assoc]
    _ ≤ ε/4 * ((2*X : ℕ):ℝ) := mul_le_mul_of_nonneg_left (by exact_mod_cast hmul) (by positivity)
    _ = _ := by push_cast; ring

theorem finite_sieve (k : ℕ) {ε : ℝ} (hε : 0 < ε) :
    ∃ M N : ℕ, 0 < M ∧ ∀ X : ℕ, N ≤ X → ((bad M k X).card:ℝ) ≤ ε * X := by
  induction k generalizing ε with
  | zero =>
    refine ⟨1,1,by decide,?_⟩
    intro X _
    simp only [bad, Nat.not_lt_zero, Finset.filter_false, Finset.card_empty, Nat.cast_zero]
    positivity
  | succ k ih =>
    obtain ⟨M,N,hM,hprev⟩ := ih (half_pos hε)
    have : NeZero (2*M) := ⟨by positivity⟩
    obtain ⟨D,hD,hr,hblock⟩ := prime_block (2*M) (show 0 < ε/4 by positivity)
    refine ⟨M*D,max N D,by positivity,?_⟩
    intro X hX
    obtain ⟨hn,hd⟩ := max_le_iff.mp hX
    have h := (Finset.card_le_card (lift_block (k:=k) (X:=X) hblock)).trans
      (Finset.card_union_le _ _)
    have hr' := Nat.cast_le (α:=ℝ) |>.mpr h
    rw [Nat.cast_add] at hr'
    exact hr'.trans ((add_le_add (hprev X hn) (missed_block hD hd hε hr)).trans (by linarith))

#print bad
#print finite_sieve
#print axioms finite_sieve

/-- Any class of terms with a fixed upper bound on the number of distinct
prime divisors occurs at indices of natural density zero. -/
theorem bounded_factors_density_zero (k : ℕ) (P : ℕ → Prop) [DecidablePred P]
    (hP : ∀ n, 0 < n → P n → (a n).primeFactors.card < k) :
    Tendsto (fun X : ℕ => (((Finset.Ico 1 (1+X)).filter P).card : ℝ) / X)
      atTop (𝓝 0) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  obtain ⟨M,N,_,hM⟩ := finite_sieve k (half_pos hε)
  filter_upwards [eventually_ge_atTop N, eventually_ge_atTop 1] with X hn hx
  have hpos : 0 < (X:ℝ) := Nat.cast_pos.mpr hx
  have hsub : (Finset.Ico 1 (1+X)).filter P ⊆ bad M k X := by
    intro n h
    obtain ⟨hr,hp⟩ := Finset.mem_filter.mp h
    have hn0 : 0 < n := (Finset.mem_Ico.mp hr).1
    have hs := Nat.primeFactors_mono (term_dvd (Nat.gcd_dvd_right M n)) (term_pos n hn0).ne'
    exact Finset.mem_filter.mpr ⟨hr,lt_of_le_of_lt (Finset.card_le_card hs) (hP n hn0 hp)⟩
  rw [Real.dist_eq, sub_zero,abs_of_nonneg (by positivity)]
  apply lt_of_le_of_lt _ (half_lt_self hε)
  exact (div_le_iff₀ hpos).mpr (le_trans (by exact_mod_cast Finset.card_le_card hsub) (hM X hn))

theorem few_prime_factors (k : ℕ) :
    Tendsto (fun X : ℕ =>
      (((Finset.Ico 1 (1+X)).filter fun n : ℕ => (a n).primeFactors.card < k).card : ℝ) / X)
      atTop (𝓝 0) :=
  bounded_factors_density_zero k _ (fun _ _ h => h)

open scoped Classical in
theorem prime_power_density_zero :
    Tendsto (fun X : ℕ =>
      (((Finset.Ico 1 (1+X)).filter fun n : ℕ => IsPrimePow (a n)).card : ℝ) / X)
      atTop (𝓝 0) := by
  apply bounded_factors_density_zero 2
  intro n _ h
  rw [isPrimePow_iff_card_primeFactors_eq_one.mp h]
  decide

open scoped Classical in
theorem prime_power_jumps_density_zero :
    Tendsto (fun X : ℕ =>
      (((Finset.Ico 1 (1+X)).filter fun n : ℕ =>
        a n = a (n-1) + 1 ∧ IsPrimePow (a (n-1) + 1)).card : ℝ) / X)
      atTop (𝓝 0) := by
  apply bounded_factors_density_zero 2
  rintro n _ ⟨hu,h⟩
  rw [hu,isPrimePow_iff_card_primeFactors_eq_one.mp h]
  decide

#print recip
#print few_prime_factors
#print axioms few_prime_factors
#print prime_power_density_zero
#print axioms prime_power_density_zero
#print prime_power_jumps_density_zero
#print axioms prime_power_jumps_density_zero
end Density

#print PrimeScreen
#print SquareScreen
#print shared_base
#print axioms shared_base
#print prime_residue
#print axioms prime_residue
#print three_constraints
#print axioms three_constraints
#print three_times_prime
#print axioms three_times_prime
#print large_factor
#print axioms large_factor
#print large_square
#print axioms large_square
#print small_divisor_prime
#print axioms small_divisor_prime
#print semiprime_below_square
#print axioms semiprime_below_square
#print three_below_square
#print axioms three_below_square
#print even_prime_factor
#print axioms even_prime_factor
#print even_below_cube
#print axioms even_below_cube
/-- A common factor on opposite sides excludes the jump even if both
    indices tested are proper divisors of the consecutive indices. -/
theorem crossed_divisors {n u v : ℕ} (hu : u ∣ n) (hv : v ∣ n-1)
    (h : ¬ Nat.Coprime (a u) (a v)) : a n ≠ a (n-1) + 1 := by
  intro he
  have hcop : Nat.Coprime (a n) (a (n-1)) := by rw [he]; simp
  exact h ((hcop.of_dvd_left (term_dvd hu)).of_dvd_right (term_dvd hv))

/-- A witness for one power of p obstructs an infinite family of exponents. -/
theorem power_family {p j t d k : ℕ} (hj : j ≤ k) (ht : t ∣ k)
    (hd : p^t ≡ 1 [MOD d]) (h : ¬ Nat.Coprime (a (p^j)) (a d)) :
    a (p^k) ≠ a (p^k-1) + 1 := by
  apply crossed_divisors (pow_dvd_pow p hj) _ h
  obtain ⟨b, rfl⟩ := ht
  have hm := hd.pow b
  rw [one_pow, ← pow_mul] at hm
  exact hm.symm.dvd'

theorem obstructed_cofactor {p j t d k : ℕ} (hp : p.Prime) (hn : 3 ≤ p^(k+1))
    (hj : j ≤ k+1) (ht : t ∣ k+1)
    (hd : p^t ≡ 1 [MOD d]) (h : ¬ Nat.Coprime (a (p^j)) (a d)) :
    ¬ a (p^k) ∣ a (p^(k+1)-1) + 1 :=
  fun hc => power_family hj ht hd h ((unit_iff_prime_power hp hn).mpr hc)

set_option maxRecDepth 16384 in
set_option maxHeartbeats 2000000 in
theorem initial_families (k : ℕ) (hk : 2 ≤ k) :
    (2 ∣ k → a (2^k) ≠ a (2^k-1) + 1) ∧
    a (3^k) ≠ a (3^k-1) + 1 ∧
    (a (5^k) = a (5^k-1) + 1 ↔ k = 2) ∧
    a (7^k) ≠ a (7^k-1) + 1 ∧
    a (11^k) ≠ a (11^k-1) + 1 := by
  refine ⟨fun h => power_family (d := 3) hk h (by decide) (by decide +kernel), ?_, ?_, ?_, ?_⟩
  · by_cases h : k = 2
    · subst k; decide +kernel
    exact power_family (j := 3) (d := 2) (by omega) (one_dvd k) (by decide) (by decide +kernel)
  · by_cases h : k = 2
    · subst k; decide +kernel
    exact iff_of_false (power_family (j := 3) (d := 4) (by omega) (one_dvd k)
      (by decide) (by decide +kernel)) h
  · exact power_family (d := 6) hk (one_dvd k) (by decide) (by decide +kernel)
  · exact power_family (d := 10) hk (one_dvd k) (by decide) (by decide +kernel)

#print crossed_divisors
#print axioms crossed_divisors
#print power_family
#print axioms power_family
#print obstructed_cofactor
#print axioms obstructed_cofactor
#print initial_families
#print axioms initial_families
set_option maxRecDepth 32768 in
set_option maxHeartbeats 8000000 in
theorem value625 : a 625 = 5904632496 := by decide +kernel

#print value625
#print axioms value625

set_option maxRecDepth 32768 in
set_option maxHeartbeats 8000000 in
theorem small_three_blocks : 3 ∣ a 21 ∧ 3 ∣ a 27 ∧ 3 ∣ a 245 ∧ 3 ∣ a 625 := by
  rw [value625]
  decide +kernel

#print small_three_blocks
#print axioms small_three_blocks
theorem odd_obstruction {n d : ℕ} (ho : ¬ 2 ∣ n) (hd : d ∣ n) (h3 : 3 ∣ a d) :
    a n ≠ a (n-1) + 1 := by
  intro h
  have h1 := three_dvd_of_even (n := n-1) (by omega)
  have h2 := dvd_trans h3 (term_dvd hd)
  omega

set_option maxHeartbeats 2500000 in
set_option maxRecDepth 16384 in
private theorem seven_finite {n : ℕ}
    (hn : n = 15 ∨ n = 35 ∨ n = 75 ∨ n = 125 ∨ n = 175 ∨ n = 375 ∨ n = 875) :
    a n ≠ a (n-1) + 1 := by
  have hu : a 875 ≠ a (875-1) + 1 :=
    crossed_divisors (u := 125) (v := 38) (by decide) (by decide) (by decide +kernel)
  have hv : a 375 ≠ a (375-1) + 1 :=
    crossed_divisors (u := 3) (v := 11) (by decide) (by decide) (by decide +kernel)
  rcases hn with rfl | rfl | rfl | rfl | rfl | rfl | rfl
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · decide +kernel
  · exact hv
  · exact hu

/-- The complete unit-jump classification on odd 7-smooth indices above 7. -/
theorem odd_seven_smooth {n : ℕ} (i j k : ℕ) (he : n = 3^i * 5^j * 7^k)
    (hn : 7 < n) : a n = a (n-1) + 1 ↔ n = 25 := by
  refine ⟨fun hu => ?_, ?_⟩
  · have ho : ¬ 2 ∣ n := by
      rw [he]
      intro h
      rcases Nat.prime_two.dvd_mul.mp h with h | h
      · rcases Nat.prime_two.dvd_mul.mp h with h | h
        · exact (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow h)
        · exact (by decide : ¬ 2 ∣ 5) (Nat.prime_two.dvd_of_dvd_pow h)
      · exact (by decide : ¬ 2 ∣ 7) (Nat.prime_two.dvd_of_dvd_pow h)
    obtain ⟨h21,h27,h245,h625⟩ := small_three_blocks
    have cut : ∀ d, 3 ∣ a d → ¬ d ∣ n :=
      fun d h hd => odd_obstruction ho hd h hu
    have hi : i ≤ 2 := by
      by_contra! hi
      apply cut 27 h27
      rw [he]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_left (pow_dvd_pow 3
        (show 3 ≤ i by omega)) _) _
    have hj : j ≤ 3 := by
      by_contra! hj
      apply cut 625 h625
      rw [he]
      exact dvd_mul_of_dvd_left (dvd_mul_of_dvd_right (pow_dvd_pow 5
        (show 4 ≤ j by omega)) _) _
    have hs : ¬ (n = 15 ∨ n = 35 ∨ n = 75 ∨ n = 125 ∨ n = 175 ∨ n = 375 ∨ n = 875) :=
      fun h => seven_finite h hu
    by_cases hk : k = 0
    · subst k
      simp only [pow_zero,mul_one] at he
      by_cases hi2 : i = 2
      · subst i
        have h5 : 5^j ≡ 1 [MOD 4] := by
          simpa only [one_pow] using (show 5 ≡ 1 [MOD 4] by decide).pow j
        have hm : 4 ∣ n-1 := by
          rw [he]
          have h9 := (show 3^2 ≡ 1 [MOD 4] by decide).mul h5
          rw [one_mul] at h9
          exact h9.symm.dvd'
        exact False.elim (crossed_divisors (u := 3) (v := 4)
          (by rw [he]; exact dvd_mul_of_dvd_left (by decide) _) hm (by decide) hu)
      have hi1 : i ≤ 1 := by omega
      interval_cases i <;> interval_cases j <;> norm_num at he <;> omega
    · have hz : i = 0 := by
        by_contra hi0
        apply cut 21 h21
        rw [he]
        exact Nat.mul_dvd_mul (dvd_mul_of_dvd_left (dvd_pow_self 3 hi0) (5^j))
          (dvd_pow_self 7 hk)
      subst i
      simp only [pow_zero,one_mul] at he
      by_cases h2 : 2 ≤ k
      · by_cases hj0 : j = 0
        · subst j
          rw [pow_zero,one_mul] at he
          rw [he] at hu
          exact False.elim ((initial_families k h2).2.2.2.1 hu)
        apply False.elim (cut 245 h245 ?_)
        rw [he]
        exact Nat.mul_dvd_mul (dvd_pow_self 5 hj0) (pow_dvd_pow 7 h2)
      have hk1 : k = 1 := by omega
      subst k
      interval_cases j <;> norm_num at he <;> omega
  · rintro rfl
    decide +kernel

#print odd_obstruction
#print axioms odd_obstruction
#print odd_seven_smooth
#print axioms odd_seven_smooth
section Growth
open Finset

lemma residue_divisor {x W b c s : ℕ} (hd : x ∣ W * b^s) (hr : x ≡ c [MOD b]) :
    x ∣ W * c^s := by
  obtain ⟨u,v,hu,hv,he⟩ := Nat.dvd_mul.mp hd
  have hvx : v ∣ x := he ▸ dvd_mul_left _ _
  have hm : Nat.gcd x b ∣ c :=
    (hr.dvd_iff (Nat.gcd_dvd_right x b)).mp (Nat.gcd_dvd_left x b)
  have hg : Nat.gcd x (b^s) ∣ (Nat.gcd x b)^s :=
    gcd_pow_right_dvd_pow_gcd (a := x) (b := b) (k := s)
  exact Nat.dvd_mul.mpr ⟨u,v,hu,dvd_trans (Nat.dvd_gcd hvx hv)
    (dvd_trans hg (pow_dvd_pow_of_dvd hm s)),he⟩

private def geo (q j : ℕ) := ∑ i ∈ range j, q^i

private lemma geo_inj {j : ℕ} (hj : 2 ≤ j) : Function.Injective (fun q => geo q j) := by
  apply StrictMono.injective
  intro q r h
  unfold geo
  exact Finset.sum_lt_sum (fun i _ => Nat.pow_le_pow_left h.le i)
    ⟨1,mem_range.mpr hj,by simpa only [pow_one] using h⟩

private lemma geo_congr {q : ℕ} (hq : q ≡ 1 [MOD q-1]) (j : ℕ) :
    geo q j ≡ j [MOD q-1] := by
  induction j with
  | zero => simp only [geo,range_zero,sum_empty]; exact Nat.ModEq.refl _
  | succ j ih =>
    have ht := ih.add (hq.pow j)
    simpa only [geo,Finset.sum_range_succ,one_pow] using ht

lemma strict_lower (q : ℕ) (hq : 2 ≤ q) : q < a q := by
  induction q, hq using Nat.le_induction with
  | base => decide
  | succ q _ ih => exact Nat.lt_of_le_of_lt ih (term_step q)

/-- A finite obstruction to uniformly small common multiples of
    a(d) after allowing the exceptional factor d^s. -/
theorem divisor_count_obstruction (X W s : ℕ) (hW : 0 < W)
    (h : ∀ d : ℕ, 1 ≤ d → d ≤ X → a d ∣ W * d^s) :
    ((Icc 3 X).filter Nat.Prime).card ≤
      (∑ w ∈ W.divisors.erase 1, (W*(w-1)^s).divisors.card) +
      (∑ j ∈ Icc 2 s, (W*j^s).divisors.card) := by
  let P := (Icc 3 X).filter Nat.Prime
  let C := fun w => P.filter fun q => a (q-1) ∣ W*(w-1)^s
  let D := fun j => P.filter fun q => geo q j ∣ W*j^s
  have rangeQ : ∀ q ∈ P, 3 ≤ q ∧ q ≤ X :=
    fun q hq => mem_Icc.mp (mem_filter.mp hq).1
  have sub : P ⊆ ((W.divisors.erase 1).biUnion C) ∪ ((Icc 2 s).biUnion D) := by
    intro q hq
    obtain ⟨hl,hx⟩ := rangeQ q hq
    have hp := (mem_filter.mp hq).2
    have ha := prime_increment q hl hp
    have hd := h (q-1) (by omega) (by omega)
    have hr : q ≡ 1 [MOD q-1] := ((Nat.modEq_iff_dvd' (by omega : 1 ≤ q)).mpr dvd_rfl).symm
    obtain ⟨w,v,hw,hv,he⟩ := Nat.dvd_mul.mp (h q (by omega) hx)
    obtain ⟨j,hj,rfl⟩ := (Nat.dvd_prime_pow hp).mp hv
    by_cases hone : w = 1
    · subst w
      rw [one_mul] at he
      have hj2 : 2 ≤ j := by
        have := strict_lower q (by omega)
        by_contra! h1
        interval_cases j <;> simp only [pow_zero,pow_one] at he <;> omega
      apply mem_union.mpr
      right
      refine mem_biUnion.mpr ⟨j,mem_Icc.mpr ⟨hj2,hj⟩,mem_filter.mpr ⟨hq,?_⟩⟩
      have hm : geo q j * (q-1) = a (q-1) := by
        rw [geo,geom_sum_mul_of_one_le (by omega : 1 ≤ q) j,he,ha]
        omega
      exact residue_divisor (dvd_trans (show geo q j ∣ a (q-1) from
        hm ▸ dvd_mul_right _ _) hd) (geo_congr hr j)
    · have hwp := Nat.pos_of_dvd_of_pos hw hW
      have hr' := (hr.pow j).mul_left w
      rw [he,ha,one_pow,mul_one] at hr'
      have hc : a (q-1) ≡ w-1 [MOD q-1] := by
        apply Nat.ModEq.add_right_cancel (Nat.ModEq.refl 1)
        rwa [Nat.sub_add_cancel hwp]
      exact mem_union.mpr (Or.inl (mem_biUnion.mpr
        ⟨w,mem_erase.mpr ⟨hone,Nat.mem_divisors.mpr ⟨hw,hW.ne'⟩⟩,
          mem_filter.mpr ⟨hq,residue_divisor hd hc⟩⟩))
  refine (card_le_card sub).trans ((card_union_le _ _).trans (Nat.add_le_add
    (card_biUnion_le.trans (Finset.sum_le_sum ?_))
    (card_biUnion_le.trans (Finset.sum_le_sum ?_))))
  · intro w hw
    obtain ⟨hne,hwd⟩ := mem_erase.mp hw
    have hwpos := Nat.pos_of_dvd_of_pos (Nat.mem_divisors.mp hwd).1 hW
    have hwp : 0 < w-1 := by omega
    apply card_le_card_of_injOn (fun q => a (q-1))
    · intro q hq
      exact Nat.mem_divisors.mpr ⟨(mem_filter.mp hq).2,by positivity⟩
    · intro q hq r hr he
      have := (rangeQ q (mem_filter.mp hq).1).1
      have := (rangeQ r (mem_filter.mp hr).1).1
      have : q-1 = r-1 := term_strictMono.injective he
      omega
  · intro j hj
    have hl := (mem_Icc.mp hj).1
    have hjp : 0 < j := by omega
    apply card_le_card_of_injOn (fun q => geo q j)
    · intro q hq
      exact Nat.mem_divisors.mpr ⟨(mem_filter.mp hq).2,by positivity⟩
    · exact (geo_inj hl).injOn

#print divisor_count_obstruction
#print axioms divisor_count_obstruction
/-- An elementary uniform divisor bound with an explicit constant. -/
theorem divisor_power_bound (k n : ℕ) (hn : 0 < n) :
    n.divisors.card^k ≤ (k.factorial * 2^k)^(2^k) * n := by
  let U := k.factorial * 2^k
  have hu : 0 < U := Nat.mul_pos (Nat.factorial_pos _) (by positivity)
  have bound (p e : ℕ) (hp : 2 ≤ p) :
      (e+1)^k ≤ (if p < 2^k then U else 1) * p^e := by
    split
    · calc
        _ ≤ (e+k).descFactorial k := by
          simpa only [show e+k+1-k = e+1 by omega] using Nat.pow_sub_le_descFactorial (e+k) k
        _ = k.factorial * (e+k).choose k := Nat.descFactorial_eq_factorial_mul_choose _ _
        _ ≤ k.factorial * 2^(e+k) := Nat.mul_le_mul_left _ (Nat.choose_le_two_pow _ _)
        _ = U * 2^e := by rw [Nat.add_comm e k,pow_add,← mul_assoc]
        _ ≤ U * p^e := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hp _)
    · rename_i h
      rw [one_mul]
      calc
        _ ≤ (2^e)^k := Nat.pow_le_pow_left Nat.lt_two_pow_self _
        _ = (2^k)^e := by rw [← pow_mul,← pow_mul,Nat.mul_comm]
        _ ≤ p^e := Nat.pow_le_pow_left (by omega) _
  have hprod : (∏ p ∈ n.primeFactors, p ^ n.factorization p) = n := by
    rw [← Nat.prod_factorization_eq_prod_primeFactors (n := n) (fun p e => p^e)]
    exact Nat.prod_factorization_pow_eq_self hn.ne'
  have hc : (n.primeFactors.filter (· < 2^k)).card ≤ 2^k := by
    apply le_trans (b := (range (2^k)).card) _ (card_range _).le
    exact card_le_card fun p h => mem_range.mpr (mem_filter.mp h).2
  rw [Nat.card_divisors hn.ne', ← Finset.prod_pow]
  calc
    _ ≤ ∏ p ∈ n.primeFactors, (if p < 2^k then U else 1) * p ^ n.factorization p :=
      Finset.prod_le_prod fun p hp => bound _ _ (Nat.prime_of_mem_primeFactors hp).two_le
    _ = U ^ (n.primeFactors.filter (· < 2^k)).card * n := by
      rw [Finset.prod_mul_distrib,hprod,← Finset.prod_filter,Finset.prod_const]
    _ ≤ _ := Nat.mul_le_mul_right _ (Nat.pow_le_pow_right hu hc)

private lemma pi_square (X : ℕ) (hX : 4 ≤ X) :
    X ≤ (4 * X.primeCounting)^2 := by
  have hx : (1 : ℝ) < X := by exact_mod_cast (show 1 < X by omega)
  have ht : (0 : ℝ) < X := by linarith
  have hs := Real.sqrt_pos_of_pos ht
  have hl : Real.log X ≤ 2 * Real.sqrt X := by
    have h := Real.log_le_sub_one_of_pos hs
    rw [Real.log_sqrt ht.le] at h
    linarith
  have ha := (div_le_iff₀ (Real.log_pos hx)).mp (Chebyshev.pi_ge_of_four_le hX)
  have hb : Real.sqrt X ≤ 4 * X.primeCounting := by
    apply le_of_mul_le_mul_right _ hs
    have h₁ := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α := ℝ) X.primeCounting)
    have h₂ := mul_le_mul_of_nonneg_left
      (show (1:ℝ)/2 ≤ Real.log 2 by linarith [Real.log_two_gt_d9]) ht.le
    nlinarith [Real.sq_sqrt ht.le]
  have hc := pow_le_pow_left₀ hs.le hb 2
  rw [Real.sq_sqrt ht.le] at hc
  exact_mod_cast hc

private lemma pi_upper (X W s B M : ℕ) (hW : 0 < W) (hs : s ≤ X)
    (hb : W ≤ X^B) (hx : 1 ≤ X) (hm : 1 ≤ M)
    (ht : ∀ n : ℕ, n ≤ X^(B+(B+1)*s) → n.divisors.card ≤ M)
    (h : ∀ d : ℕ, 1 ≤ d → d ≤ X → a d ∣ W * d^s) :
    X.primeCounting ≤ (s+5)*M^2 := by
  have hw' : W ≤ X^(B+(B+1)*s) := hb.trans (Nat.pow_le_pow_right hx (by omega))
  have hi (u : ℕ) (hu : u ≤ X^(B+1)) : (W*u^s).divisors.card ≤ M := by
    apply ht
    rw [pow_add,pow_mul]
    exact Nat.mul_le_mul hb (Nat.pow_le_pow_left hu _)
  have h₁ : (∑ w ∈ W.divisors.erase 1, (W*(w-1)^s).divisors.card) ≤ M*M := by
    calc
      _ ≤ ∑ _w ∈ W.divisors.erase 1, M := by
        apply Finset.sum_le_sum
        intro w hw
        have hwd := (Nat.mem_divisors.mp (mem_erase.mp hw).2).1
        apply hi
        exact (Nat.sub_le w 1).trans ((Nat.le_of_dvd hW hwd).trans
          (hb.trans (Nat.pow_le_pow_right hx (by omega))))
      _ ≤ _ := by
        rw [Finset.sum_const,smul_eq_mul]
        exact Nat.mul_le_mul_right _ ((card_le_card (erase_subset _ _)).trans (ht W hw'))
  have h₂ : (∑ j ∈ Icc 2 s, (W*j^s).divisors.card) ≤ (s+1)*M := by
    calc
      _ ≤ ∑ _j ∈ Icc 2 s, M := by
        apply Finset.sum_le_sum
        intro j hj
        apply hi
        have hxp : X^1 ≤ X^(B+1) := Nat.pow_le_pow_right hx (by omega)
        rw [pow_one] at hxp
        exact (mem_Icc.mp hj).2.trans (hs.trans hxp)
      _ ≤ _ := by
        rw [Finset.sum_const,smul_eq_mul,Nat.card_Icc]
        exact Nat.mul_le_mul_right _ (by omega)
  have hc := (divisor_count_obstruction X W s hW h).trans (Nat.add_le_add h₁ h₂)
  have sub : X.primesLE ⊆ ((Icc 3 X).filter Nat.Prime) ∪ range 3 := by
    intro p hp
    obtain ⟨hl,hp⟩ := Nat.mem_primesLE.mp hp
    by_cases hh : 3 ≤ p
    · exact mem_union.mpr (.inl (mem_filter.mpr ⟨mem_Icc.mpr ⟨hh,hl⟩,hp⟩))
    exact mem_union.mpr (.inr (mem_range.mpr (by omega)))
  rw [← Nat.primesLE_card_eq_primeCounting]
  apply (card_le_card sub).trans
  apply (card_union_le _ _).trans
  rw [card_range]
  have hmm := Nat.le_mul_of_pos_right M hm
  have hmul := Nat.mul_le_mul_left (s+1) hmm
  nlinarith

/-- No fixed power on d and polynomially bounded common multiplier work
    throughout an arbitrarily long initial segment. -/
theorem no_polynomial_multiplier (B s : ℕ) :
    ∃ N : ℕ, ∀ X ≥ N, ∀ W : ℕ, 0 < W → W ≤ X^B →
      ∃ d : ℕ, 1 ≤ d ∧ d ≤ X ∧ ¬ a d ∣ W * d^s := by
  let D := B+(B+1)*s
  let k := 4*(D+1)
  let K := (4*(s+5))^2
  let L := (k.factorial*2^k)^(2^k)
  refine ⟨K^(D+1)*L+s+4,?_⟩
  intro X hX W hW hb
  by_contra! h
  have hx : 4 ≤ X := by omega
  let F := (range (X^D+1)).image (fun n => n.divisors.card)
  have h1 : 1 ∈ F := by
    refine mem_image.mpr ⟨1,mem_range.mpr ?_,by simp⟩
    have : 0 < X^D := by positivity
    omega
  have hne : F.Nonempty := ⟨1,h1⟩
  let M := F.max' hne
  have hm : 1 ≤ M := le_max' F 1 h1
  have ht (n : ℕ) (hn : n ≤ X^D) : n.divisors.card ≤ M :=
    le_max' F _ (mem_image.mpr ⟨n,mem_range.mpr (by omega),rfl⟩)
  obtain ⟨n,hn,he⟩ := mem_image.mp (show M ∈ F from max'_mem F hne)
  have hn0 : 0 < n := by
    by_contra! hz
    have hnz : n = 0 := by omega
    simp [hnz] at he
    omega
  have hnX : n ≤ X^D := by have := mem_range.mp hn; omega
  have hv : M^k ≤ L * X^D := by
    rw [← he]
    exact (divisor_power_bound k n hn0).trans (Nat.mul_le_mul_left _ hnX)
  have hpi := pi_upper X W s B M hW (by omega) hb (by omega) hm ht h
  have hlow : X ≤ K*M^4 := by
    apply (pi_square X hx).trans
    apply (Nat.pow_le_pow_left (Nat.mul_le_mul_left 4 hpi) 2).trans
    dsimp [K]
    exact le_of_eq (by ring)
  have hfinal : X*X^D ≤ (K^(D+1)*L)*X^D := by
    calc
      X*X^D = X^(D+1) := by rw [pow_succ,Nat.mul_comm]
      _ ≤ (K*M^4)^(D+1) := Nat.pow_le_pow_left hlow _
      _ = K^(D+1)*M^k := by
        rw [mul_pow]
        exact congrArg (K^(D+1) * ·) (pow_mul M 4 (D+1)).symm
      _ ≤ K^(D+1)*(L*X^D) := Nat.mul_le_mul_left _ hv
      _ = _ := by rw [mul_assoc]
  have := Nat.le_of_mul_le_mul_right hfinal (by positivity)
  omega

#print divisor_power_bound
#print axioms divisor_power_bound
#print no_polynomial_multiplier
#print axioms no_polynomial_multiplier
end Growth
/-- Even composite indices never have prime-power values. -/
theorem even_not_prime_power {n : ℕ} (hn : 2 < n) (he : 2 ∣ n) :
    ¬ IsPrimePow (a n) := by
  intro ha
  obtain ⟨m,hm⟩ := he
  have hm1 : 1 < m := by omega
  obtain ⟨q,hq,hqm⟩ := Nat.exists_prime_and_dvd hm1.ne'
  have hqn : q ∣ n := by rw [hm]; exact dvd_mul_of_dvd_right hqm 2
  have h3 := three_dvd_of_even (n := n) ⟨m,hm⟩
  obtain ⟨r,k,hr,_,hrk⟩ := (isPrimePow_nat_iff _).mp ha
  rw [← hrk] at h3
  have hreq := (Nat.prime_dvd_prime_iff_eq (by decide : Nat.Prime 3) hr).mp
    ((by decide : Nat.Prime 3).dvd_of_dvd_pow h3)
  subst r
  rcases hq.eq_two_or_odd with rfl | hodd
  · have h4 : 4 ∣ n := by omega
    have hv := even_of_four h4
    rw [← hrk] at hv
    exact (by decide : ¬ 2 ∣ 3) (Nat.prime_two.dvd_of_dvd_pow hv)
  · have hd := term_dvd hqn
    rw [← hrk] at hd
    obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow (by decide : Nat.Prime 3)).mp hd
    have hl := above_one hq.one_lt
    have hj0 : j ≠ 0 := fun h => by rw [hj,h,pow_zero] at hl; omega
    have h3q : 3 ∣ a q := by rw [hj]; exact dvd_pow_self _ hj0
    have hq2 := hq.two_le
    have h3p := three_dvd_of_even (n := q-1) (by omega)
    rw [prime_increment q (by omega) hq] at h3q
    omega

/-- The required numerical input is only containment. No surviving
    large value is asserted to be prime by a Fermat test. -/
def LeastScreen (C : ℕ) (S : Finset ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → 3 < p → p ≤ C → p ≠ 11 → (p ≤ 19 ∨ (a p).Prime) → p ∈ S

theorem mixed_candidates {B C n : ℕ} {S : Finset ℕ}
    (hs : PrimeScreen B) (ht : SquareScreen B) (hl : LeastScreen C S)
    (hcb : C ≤ B) (hb : n ≤ C*B) (hn : 3 < n) (ho : ¬ 2 ∣ n)
    (hm : ¬ IsPrimePow n) (hu : a n = a (n-1)+1) (ha : IsPrimePow (a n)) :
    ∃ p q r i j : ℕ, p ∈ S ∧ p.Prime ∧ q.Prime ∧ p ≤ C ∧ B < q ∧ n = p*q ∧
      ¬ p ∣ q-1 ∧ r.Prime ∧ 0 < i ∧ i < j ∧ a p = r^i ∧ a q = r^j := by
  have hb2 : n ≤ B^2 := by rw [pow_two]; exact hb.trans (Nat.mul_le_mul_right B hcb)
  obtain ⟨p,q,hp,hq,hpB,hqB,he⟩ := semiprime_below_square hs ht
    (by omega) hm hb2 ha
  have hpq : p < q := by omega
  have hpn : p ∣ n := ⟨q,he⟩
  have hqn : q ∣ n := ⟨p,he.trans (mul_comm _ _)⟩
  have hpc : p ≤ C := by
    by_contra! h
    have hh := Nat.mul_lt_mul_of_pos_left hqB hp.pos
    rw [he] at hb
    exact (not_lt_of_ge (hb.trans (Nat.mul_le_mul_right B h.le))) hh
  have hp3 : 3 < p := by
    have hp2 := hp.two_le
    by_contra! h
    rcases (show p=2 ∨ p=3 by omega) with h2 | h3
    · subst p; contradiction
    subst p
    have hq3 : 3 < q := by omega
    rw [he] at hu ha
    obtain ⟨u,pu,du,hbad⟩ := three_times_prime hq hq3 (hu ▸ ha)
    exact hbad ((unit_iff_prime_cofactors (by omega : 3 ≤ 3*q)).mp hu u pu du)
  obtain ⟨r,i,j,hr,hi,hij,hei,hej⟩ := shared_base hp.one_lt hpq hpn hqn ha
  have hneq : p ≠ 11 := by
    rintro rfl
    have h2 : 2 ∣ r^i := by rw [← hei]; decide
    have h11 : 11 ∣ r^i := by rw [← hei]; decide
    have e2 := (Nat.prime_dvd_prime_iff_eq Nat.prime_two hr).mp
      (Nat.prime_two.dvd_of_dvd_pow h2)
    have e11 := (Nat.prime_dvd_prime_iff_eq (by decide : Nat.Prime 11) hr).mp
      ((by decide : Nat.Prime 11).dvd_of_dvd_pow h11)
    omega
  have hsp : p ∈ S := by
    apply hl p hp hp3 hpc hneq
    by_cases h : p ≤ 19
    · exact Or.inl h
    have he1 : i = 1 := by
      by_contra hne
      exact hs p hp (by omega) hpB.le r i hr (by omega) hei
    exact Or.inr (by rw [hei,he1,pow_one]; exact hr)
  refine ⟨p,q,r,i,j,hsp,hp,hq,hpc,hqB,he,?_,hr,hi,hij,hei,hej⟩
  intro hd
  have hc := two_terms_coprime hq (by omega) hd
  rw [hei,hej] at hc
  exact hr.ne_one (Nat.eq_one_of_dvd_coprimes hc
    (dvd_pow_self r hi.ne') (dvd_pow_self r (show j ≠ 0 by omega)))

#print even_not_prime_power
#print axioms even_not_prime_power
#print LeastScreen
#print mixed_candidates
#print axioms mixed_candidates
/-- Multiples of d give an increasing sequence of multiples of a d. -/
lemma multiple_lower {d : ℕ} (hd : 0 < d) (m : ℕ) : a d * m ≤ a (d*m) := by
  induction m with
  | zero => simp
  | succ m ih =>
    obtain ⟨b,hb⟩ := term_dvd (dvd_mul_right d (m+1))
    have ht : d*m < d*(m+1) := Nat.mul_lt_mul_of_pos_left (by omega) hd
    have hv := ih.trans_lt (term_strictMono ht)
    rw [hb] at hv ⊢
    exact Nat.mul_le_mul_left _ (Nat.lt_of_mul_lt_mul_left hv)

/-- The factor s/(s+1) pays for replacing n/d by its floor. -/
lemma ratio_lower {n d s : ℕ} (hd : 0 < d) (hn : s*d ≤ n) :
    s*n*a d ≤ (s+1)*d*a n := by
  have hs := (Nat.le_div_iff_mul_le hd).mpr hn
  have hr : s*(n%d) ≤ d*(n/d) := by
    rw [mul_comm d]
    exact Nat.mul_le_mul hs (Nat.mod_lt n hd).le
  have hv : s*n ≤ (s+1)*(d*(n/d)) := by
    calc
      _ = s*(d*(n/d)+n%d) := congrArg (s*·) (Nat.div_add_mod n d).symm
      _ ≤ s*(d*(n/d))+d*(n/d) := by rw [mul_add]; exact Nat.add_le_add_left hr _
      _ = _ := by ring
  have hm := (multiple_lower hd (n/d)).trans (term_strictMono.monotone (Nat.mul_div_le n d))
  calc
    _ ≤ (s+1)*(d*(n/d))*a d := Nat.mul_le_mul_right _ hv
    _ = (s+1)*d*(a d*(n/d)) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ hm

private def strongPoint (d : ℕ) : Prop := 36*d*(2*d)^12 ≤ (a d)^12

private lemma next_strong {d : ℕ} (hd : 0 < d) (h : strongPoint d) :
    ∃ e, d < e ∧ e ≤ 36*d ∧ strongPoint e := by
  obtain ⟨p,hp,hl,hu⟩ := Nat.exists_prime_lt_and_le_two_mul (9*d) (by omega)
  have hp3 : 3 ≤ p := by omega
  have hc : Nat.Coprime (a 2) (a p) := two_terms_coprime hp hp3
    (by have := hp.eq_two_or_odd; omega)
  have hdiv := hc.mul_dvd_of_dvd_of_dvd
    (term_dvd (dvd_mul_right 2 p)) (term_dvd (dvd_mul_left p 2))
  have hm := Nat.le_of_dvd (term_pos (2*p) (by omega)) hdiv
  rw [show a 2 = 3 by decide] at hm
  let e := 2*p
  have he : e ≤ 36*d := by dsimp [e]; omega
  have hr : 27*e*a d ≤ 20*d*a e := by
    dsimp [e]
    have h1 := Nat.mul_le_mul_left 6 (ratio_lower hd hl.le)
    have h2 := Nat.mul_le_mul_left (20*d) hm
    nlinarith
  refine ⟨e,by dsimp [e]; omega,he,?_⟩
  have hv : 20^12*e ≤ 27^12*d := by omega
  unfold strongPoint at h ⊢
  apply Nat.le_of_mul_le_mul_left (c := (20*d)^12) _ (by positivity)
  calc
    _ = (20^12*e) * (36*(2*d)^12*e^12) := by ring
    _ ≤ (27^12*d) * (36*(2*d)^12*e^12) := Nat.mul_le_mul_right _ hv
    _ = (27*e)^12 * (36*d*(2*d)^12) := by ring
    _ ≤ (27*e)^12 * (a d)^12 := Nat.mul_le_mul_left _ h
    _ = (27*e*a d)^12 := (mul_pow _ _ _).symm
    _ ≤ (20*d*a e)^12 := Nat.pow_le_pow_left hr 12
    _ = _ := mul_pow _ _ _

/-- An explicit lower power law, independent of the analytic scaling argument. -/
theorem growth_thirteen (n : ℕ) (hn : 19 ≤ n) : n^13 ≤ (a n)^12 := by
  classical
  let S := (Finset.Icc 19 n).filter strongPoint
  have hbase : strongPoint 19 := by unfold strongPoint; decide +kernel
  have hne : S.Nonempty := ⟨19,Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨le_rfl,hn⟩,hbase⟩⟩
  let d := S.max' hne
  obtain ⟨hmem,h⟩ := Finset.mem_filter.mp (show d ∈ S from S.max'_mem hne)
  obtain ⟨h19,hnd⟩ := Finset.mem_Icc.mp hmem
  have hd : 0 < d := by omega
  obtain ⟨e,hde,hed,he⟩ := next_strong hd h
  have hx : n < e := by
    by_contra! hx
    have : e ∈ S := Finset.mem_filter.mpr ⟨Finset.mem_Icc.mpr ⟨by omega,hx⟩,he⟩
    exact (not_lt_of_ge (Finset.le_max' S e this)) hde
  have hr : n*a d ≤ 2*d*a n := by
    simpa using (ratio_lower (n := n) (s := 1) hd (by simpa using hnd))
  apply Nat.le_of_mul_le_mul_left (c := (2*d)^12) _ (by positivity)
  calc
    _ = n^12*(n*(2*d)^12) := by ring
    _ ≤ n^12*(36*d*(2*d)^12) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by omega))
    _ ≤ n^12*(a d)^12 := Nat.mul_le_mul_left _ h
    _ = (n*a d)^12 := (mul_pow _ _ _).symm
    _ ≤ (2*d*a n)^12 := Nat.pow_le_pow_left hr 12
    _ = _ := mul_pow _ _ _

#print growth_thirteen
#print axioms growth_thirteen
section PrimeGrowth
open Filter

private lemma prime_jump {k n m : ℕ} (hk : 2 ≤ k) (hn : k ≤ n) (hm : n ≤ m)
    (hp : (m+1).Prime) (h : a (k*(m+1)) < a k * a n) :
    a (k*m) + a n ≤ a (k*(m+1)) := by
  have hs := term_strictMono (Nat.mul_lt_mul_of_pos_left
    (show m < m+1 by omega) (show 0 < k by omega))
  obtain ⟨u,hu⟩ := term_dvd (dvd_mul_left (m+1) k)
  obtain ⟨v,hv⟩ := term_dvd (dvd_mul_left m k)
  have hinc : a (m+1) = a m + 1 := by
    simpa using prime_increment (m+1) (by omega) hp
  rw [mul_comm _ u,hinc,mul_add u,mul_one u] at hu
  rw [mul_comm _ v] at hv
  have ham := term_strictMono.monotone hm
  have huk : u < a k := by
    by_contra! ht
    have := Nat.mul_le_mul ht ham
    omega
  have hum := huk.trans_le (term_strictMono.monotone (hn.trans hm))
  have hvu : v < u := by
    rcases lt_trichotomy v u with hl|he|hl
    · exact hl
    · subst v
      have hd := Nat.dvd_sub (term_dvd (dvd_mul_right k (m+1))) (term_dvd (dvd_mul_right k m))
      rw [hu,hv,Nat.add_sub_cancel_left] at hd
      exact False.elim (huk.not_ge (Nat.le_of_dvd (by omega) hd))
    · have hh := Nat.mul_le_mul_right (a m) (show u+1 ≤ v from hl)
      rw [add_mul,one_mul] at hh
      omega
  have hh := Nat.mul_le_mul_right (a m) (show v+1 ≤ u from hvu)
  rw [add_mul,one_mul] at hh
  omega

/-- Each prime in (n,m] forces a large increase until the product is reached. -/
theorem growth_primes {k n m : ℕ} (hk : 2 ≤ k) (hn : k ≤ n) (hm : n ≤ m) :
    min (a k) (m.primeCounting - n.primeCounting) * a n ≤ a (k*m) := by
  induction m, hm using Nat.le_induction with
  | base => simp
  | succ m hm ih =>
    have hc : (m+1).primeCounting =
        m.primeCounting + if (m+1).Prime then 1 else 0 := by
      exact Nat.count_succ Nat.Prime (m+1)
    rw [hc]
    by_cases hp : (m+1).Prime
    · simp only [hp, ↓reduceIte]
      by_cases hh : a k * a n ≤ a (k*(m+1))
      · exact (Nat.mul_le_mul_right _ (min_le_left _ _)).trans hh
      have ht := prime_jump hk hn hm hp (lt_of_not_ge hh)
      refine le_trans (b := (min (a k) (m.primeCounting - n.primeCounting)+1) * a n)
        (Nat.mul_le_mul_right _ (by omega)) ?_
      rw [add_mul,one_mul]
      omega
    · simp only [hp, ↓reduceIte, add_zero]
      exact ih.trans (term_strictMono.monotone (Nat.mul_le_mul_left _ (by omega)))

#print growth_primes
#print axioms growth_primes

open Asymptotics in
private lemma primes_doubling (r : ℕ) :
    ∀ᶠ n : ℕ in atTop, r ≤ (2*n).primeCounting - n.primeCounting := by
  let f : ℕ → ℝ := fun n => n.primeCounting
  let g : ℕ → ℝ := fun n => Real.log n
  have hcast : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hx : f ~[atTop] (fun n => (n : ℝ) / g n) := by
    simpa [f,g,Function.comp_def] using Nat.isEquivalent_primeCounting.comp_tendsto hcast
  have hy : (fun n => f (2*n)) ~[atTop] (fun n => 2*(n : ℝ) / Real.log (2*n)) := by
    have h2 : Tendsto (fun n : ℕ => 2*n) atTop atTop :=
      tendsto_atTop.2 fun b => (eventually_ge_atTop b).mono fun n hn => by omega
    simpa [Function.comp_def,g] using hx.comp_tendsto h2
  have hg : (fun n : ℕ => Real.log (2*n)) ~[atTop] g := by
    have ht : Tendsto g atTop atTop := Real.tendsto_log_atTop.comp hcast
    have hc : (fun _ : ℕ => Real.log 2) =o[atTop] g :=
      isLittleO_const_left.mpr (Or.inr (tendsto_atTop_mono (f := g) (fun n => Real.le_norm_self (g n)) ht))
    apply ((IsEquivalent.refl (u := g) (l := atTop)).add_isLittleO hc).congr_left
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    simp [g,Real.log_mul (show (2 : ℝ) ≠ 0 by norm_num) (show (n : ℝ) ≠ 0 by positivity),add_comm]
  have hz : (fun n => f (2*n)) ~[atTop] (fun n => 2*f n) := by
    apply hy.trans
    have h1 := (IsEquivalent.refl (u := fun n : ℕ => 2*(n : ℝ)) (l := atTop)).div hg
    apply h1.trans
    apply ((IsEquivalent.refl (u := fun _ : ℕ => (2 : ℝ)) (l := atTop)).mul hx.symm).congr_left
    filter_upwards with n
    simp [mul_div_assoc]
  have hpos : ∀ᶠ n in atTop, 0 < 2*f n := by
    filter_upwards [Nat.tendsto_primeCounting.eventually (eventually_gt_atTop 0)] with n hn
    dsimp [f]
    positivity
  have hlim := (isEquivalent_iff_tendsto_one (hpos.mono fun _ h => h.ne')).mp hz
  filter_upwards [hlim.eventually_const_le (show (3:ℝ)/4 < 1 by norm_num),
    hpos, Nat.tendsto_primeCounting.eventually (eventually_ge_atTop (2*r))] with n h hn hr
  have ht := (le_div_iff₀ hn).mp h
  have hl : 3 * n.primeCounting ≤ 2 * (2*n).primeCounting := by
    dsimp [f] at ht
    have : 3 * (n.primeCounting : ℝ) ≤ 2 * ((2*n).primeCounting : ℝ) := by linarith
    exact_mod_cast this
  omega

/-- Eventual multiplicative growth with one fixed argument. -/
theorem growth_scale {k : ℕ} (hk : 2 ≤ k) :
    ∀ᶠ n : ℕ in atTop, a k * a n ≤ a (k*(2*n)) := by
  filter_upwards [primes_doubling (a k),eventually_ge_atTop k] with n h hn
  simpa only [min_eq_left h] using growth_primes hk hn (show n ≤ 2*n by omega)

private lemma cubic_step :
    ∀ᶠ n : ℕ in atTop, 2*n^3 * a (n/1250) ≤ (n/1250)^3 * a n := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (growth_scale (k := 625) (by decide))
  filter_upwards [eventually_ge_atTop (1250*(N+10))] with n hn
  let d := n/1250
  have hd : N ≤ d := by dsimp [d]; omega
  have hnd : n ≤ 1375*d := by dsimp [d]; omega
  have hm : a 625 * a d ≤ a n :=
    (hN d hd).trans (term_strictMono.monotone (by dsimp [d]; omega))
  have hnum : 2*1375^3 ≤ a 625 := by rw [value625]; decide
  calc
    _ ≤ 2*(1375*d)^3 * a d :=
      Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hnd _))
    _ = d^3 * ((2*1375^3) * a d) := by ring
    _ ≤ _ := Nat.mul_le_mul_left _ ((Nat.mul_le_mul_right _ hnum).trans hm)

/-- A(n)/n^3 tends to infinity, in integer form. -/
theorem growth_cubic (C : ℕ) : ∀ᶠ n : ℕ in atTop, C*n^3 ≤ a n := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 cubic_step
  let B := (N+1250)^3
  have hB : 0 < B := by dsimp [B]; positivity
  have lift_step (n M : ℕ) (hn : N+1250 ≤ n) (hm : M*(n/1250)^3 ≤ B*a (n/1250)) :
      (2*M)*n^3 ≤ B*a n := by
    have hd : 0 < (n/1250)^3 := Nat.pow_pos (by omega)
    apply Nat.le_of_mul_le_mul_left _ hd
    calc
      _ = 2*n^3 * (M*(n/1250)^3) := by ring
      _ ≤ 2*n^3 * (B*a (n/1250)) := Nat.mul_le_mul_left _ hm
      _ = B*(2*n^3 * a (n/1250)) := by ring
      _ ≤ B*((n/1250)^3 * a n) := Nat.mul_le_mul_left _ (hN n (by omega))
      _ = _ := by ring
  have base (n : ℕ) (hn : 1 ≤ n) : n^3 ≤ B*a n := by
    induction n using Nat.strong_induction_on with
    | ind n ih =>
      by_cases hn' : N+1250 ≤ n
      · have hh := lift_step n 1 hn' (by
          rw [one_mul]
          exact ih _ (Nat.div_lt_self hn (by decide)) (by omega))
        omega
      · exact (Nat.pow_le_pow_left (show n ≤ N+1250 by omega) 3).trans
          (Nat.le_mul_of_pos_right B (term_pos n hn))
  have hiter (j : ℕ) : ∀ᶠ n : ℕ in atTop, 2^j*n^3 ≤ B*a n := by
    induction j with
    | zero =>
      filter_upwards [eventually_ge_atTop 1] with n hn
      simpa only [pow_zero,one_mul] using base n hn
    | succ j ih =>
      obtain ⟨L,hL⟩ := eventually_atTop.1 ih
      filter_upwards [eventually_ge_atTop (N+1250+1250*L)] with n hn
      rw [pow_succ']
      exact lift_step n _ (by omega) (hL _ (by omega))
  filter_upwards [hiter (B*C)] with n hn
  apply Nat.le_of_mul_le_mul_left _ hB
  rw [← mul_assoc]
  exact (Nat.mul_le_mul_right _ Nat.lt_two_pow_self.le).trans hn

#print growth_scale
#print axioms growth_scale
#print growth_cubic
#print axioms growth_cubic

/-- For composite indices the square of the modulus dominates every constant
multiple of the cube of the index. -/
theorem modulus_lower (C : ℕ) : ∀ᶠ n : ℕ in atTop, ¬ n.Prime →
    C^2*n^3 ≤ (n.properDivisors.lcm a)^2 := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (growth_cubic C)
  filter_upwards [eventually_ge_atTop (N^2+2)] with n hn hp
  have hn0 : 0 < n := by omega
  let d := n / n.minFac
  have hnd : n ≤ d^2 := by
    calc
      _ = n.minFac*d := (Nat.mul_div_cancel' (Nat.minFac_dvd n)).symm
      _ ≤ d*d := Nat.mul_le_mul_right d (Nat.minFac_le_div hn0 hp)
      _ = _ := (sq d).symm
  have hdN : N ≤ d := by
    by_contra! h
    have := Nat.pow_le_pow_left h.le 2
    omega
  have hd : d ∈ n.properDivisors := Nat.mem_properDivisors.mpr
    ⟨Nat.div_dvd_of_dvd (Nat.minFac_dvd n),
      Nat.div_lt_self hn0 (Nat.minFac_prime (by omega)).one_lt⟩
  have hpos : 0 < n.properDivisors.lcm a := by
    apply Nat.pos_of_ne_zero
    exact Finset.lcm_ne_zero_iff.mpr fun e he =>
      (term_pos e (Nat.pos_of_mem_properDivisors he)).ne'
  calc
    _ ≤ C^2 * (d^2)^3 := Nat.mul_le_mul_left _ (Nat.pow_le_pow_left hnd _)
    _ = (C*d^3)^2 := by ring
    _ ≤ _ := Nat.pow_le_pow_left
      ((hN d hdN).trans (Nat.le_of_dvd hpos (Finset.dvd_lcm hd))) _

/-- Reciprocal moduli, restricted to composite indices, have a finite sum. -/
theorem summable_moduli :
    Summable fun n : ℕ => if 2 ≤ n ∧ ¬ n.Prime then
      1 / ((n.properDivisors.lcm a : ℕ) : ℝ) else 0 := by
  apply Summable.of_norm_bounded_eventually
    (Real.summable_one_div_nat_rpow.mpr (show (1 : ℝ) < 3/2 by norm_num))
  rw [Nat.cofinite_eq_atTop]
  filter_upwards [modulus_lower 1] with n hn
  split_ifs with hp
  · rw [Real.norm_of_nonneg (by positivity)]
    have hn0 : 0 < n := by have := hp.1; omega
    apply one_div_le_one_div_of_le (by positivity)
    apply le_of_sq_le_sq _ (by positivity)
    rw [← Real.rpow_mul_natCast (by positivity),
      show (3/2 : ℝ) * (↑(2 : ℕ) : ℝ) = ↑(3 : ℕ) by norm_num, Real.rpow_natCast]
    have ht := hn hp.2
    simp only [one_pow,one_mul] at ht
    exact_mod_cast ht
  · rw [norm_zero]
    positivity

#print modulus_lower
#print axioms modulus_lower
#print summable_moduli
#print axioms summable_moduli

end PrimeGrowth
/-- Divisors of the index give distinct divisors of the term. -/
theorem divisor_injection {n : ℕ} (hn : 0 < n) :
    n.divisors.card ≤ (a n).divisors.card := by
  apply Finset.card_le_card_of_injOn a _ term_strictMono.injective.injOn
  intro d hd
  exact Nat.mem_divisors.mpr ⟨term_dvd (Nat.mem_divisors.mp hd).1,(term_pos n hn).ne'⟩

theorem exponent_count {n r t : ℕ} (hn : 0 < n) (hr : r.Prime)
    (he : a n = r^t) : n.divisors.card ≤ t+1 := by
  have hc := divisor_injection hn
  rwa [he,Nat.divisors_prime_pow hr,Finset.card_map,Finset.card_range] at hc

private lemma base_le {n r t p C : ℕ} (hr : r.Prime) (he : a n = r^t)
    (hp : 1 < p) (hd : p ∣ n) (hc : p ≤ C) : r ≤ a C := by
  have h := term_dvd hd
  rw [he] at h
  obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hr).mp h
  have hgt := above_one hp
  have hpos : i ≠ 0 := by intro hz; rw [hi,hz,pow_zero] at hgt; omega
  refine le_trans ?_ (term_strictMono.monotone hc)
  rw [hi]
  exact Nat.le_of_dvd (Nat.pow_pos hr.pos) (dvd_pow_self _ hpos)

/-- A single comparison of term sizes bounds the exponent for all composites. -/
theorem exponent_composite {B C h n r t : ℕ} (hc : a C ^ h ≤ a B)
    (hn : 2 ≤ n) (hnp : ¬ n.Prime) (hl : B < n) (hu : n ≤ C^2)
    (hr : r.Prime) (he : a n = r^t) : h+1 ≤ t := by
  have hmin : n.minFac ≤ C := by
    by_contra! hh
    exact (not_lt_of_ge ((Nat.minFac_sq_le_self (by omega) hnp).trans hu))
      (Nat.pow_lt_pow_left hh (by decide))
  have hrC := base_le hr he (Nat.minFac_prime (by omega)).one_lt (Nat.minFac_dvd n) hmin
  apply (Nat.pow_lt_pow_iff_right hr.one_lt).mp
  rw [← he]
  exact ((Nat.pow_le_pow_left hrC h).trans hc).trans_lt (term_strictMono hl)

/-- For mixed indices the comparison only needs the smaller prime, and
    the larger prime supplies an extra step in the exponent. -/
theorem exponent_mixed {B C h n r t : ℕ} (hs : PrimeScreen B) (hc : a C ^ h ≤ a B)
    (hn : 2 ≤ n) (hm : ¬ IsPrimePow n) (hu : n ≤ C*B)
    (hr : r.Prime) (he : a n = r^t) : h+2 ≤ t := by
  obtain ⟨p,q,hp,hq,hpq,hpn,hqn⟩ := two_primes hn hm
  have ht : 0 < t := by
    have := above_one hn
    by_contra! hz
    rw [show t = 0 by omega,pow_zero] at he
    omega
  have ha : IsPrimePow (a n) := (isPrimePow_nat_iff _).mpr ⟨r,t,hr,ht,he.symm⟩
  have hbq := large_factor hs hp.one_lt hpq hq hpn hqn ha
  have hpqn := ((Nat.coprime_primes hp hq).mpr hpq.ne).mul_dvd_of_dvd_of_dvd hpn hqn
  have hm1 := Nat.le_of_dvd (by omega : 0 < n) hpqn
  have hpc : p ≤ C := by
    by_contra! hh
    have h1 := Nat.mul_lt_mul_of_pos_left hbq hp.pos
    have h2 := Nat.mul_le_mul_right B hh.le
    omega
  have hqn' : q < n := by
    have h' := Nat.mul_lt_mul_of_pos_right hp.one_lt hq.pos
    rw [one_mul] at h'
    exact h'.trans_le hm1
  have hrC := base_le hr he hp.one_lt hpn hpc
  have hd := term_dvd hqn
  rw [he] at hd
  obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow hr).mp hd
  have hh : h < j := (Nat.pow_lt_pow_iff_right hr.one_lt).mp (by
    rw [← hj]
    exact ((Nat.pow_le_pow_left hrC h).trans hc).trans_lt (term_strictMono hbq))
  have hjt : j < t := (Nat.pow_lt_pow_iff_right hr.one_lt).mp (by
    rw [← hj,← he]
    exact term_strictMono hqn')
  omega

/-- The existential conclusion of H3 for every exponent through h+1. -/
theorem mixed_cofactor_small_exponent {B C h n r t : ℕ} (hs : PrimeScreen B)
    (hc : a C ^ h ≤ a B) (hn : 3 ≤ n) (hm : ¬ IsPrimePow n) (hu : n ≤ C*B)
    (hr : r.Prime) (he : a (n-1)+1 = r^t) (ht : t ≤ h+1) :
    ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n/p) ∣ a (n-1)+1 := by
  apply cofactor_failure hn
  intro hj
  have := exponent_mixed hs hc (by omega) hm hu hr (hj.trans he)
  omega

#print mixed_cofactor_small_exponent
#print axioms mixed_cofactor_small_exponent
#print divisor_injection
#print axioms divisor_injection
#print exponent_count
#print axioms exponent_count
#print exponent_composite
#print axioms exponent_composite
#print exponent_mixed
#print axioms exponent_mixed

/-- If n is even and n-1 is prime, its two neighbors have terms divisible by
three. The first jump is one and the second must be at least two. -/
theorem after_odd_prime {p : ℕ} (hp : p.Prime) (hl : 3 ≤ p) :
    a (p+1) ≠ a p + 1 := by
  have := hp.eq_two_or_odd
  have h1 := three_dvd_of_even (n := p-1) (by omega)
  have h2 := three_dvd_of_even (n := p+1) (by omega)
  rw [prime_increment p hl hp]
  omega

/-- A composite index one above a power of two can remain a candidate
only if the exponent is divisible by four. -/
theorem after_power_two {k : ℕ} (hk : 3 ≤ k) (hm : ¬ 4 ∣ k) :
    a (2^k+1) ≠ a (2^k) + 1 := by
  by_cases he : 2 ∣ k
  · have h6 : 6 ≤ k := by omega
    have hd : 5 ∣ 2^k+1 := by
      have h : (2^4)^(k/4) ≡ 1 [MOD 5] := by
        simpa only [one_pow] using (show 2^4 ≡ 1 [MOD 5] by decide).pow (k/4)
      rw [show k = 4*(k/4)+2 by omega,pow_add,pow_mul]
      exact Nat.dvd_of_mod_eq_zero (show ((2^4)^(k/4)*2^2+1)%5 = 0 by
        rw [Nat.add_mod,Nat.mul_mod,show (2^4)^(k/4)%5 = 1 from h]; decide)
    apply crossed_divisors (u := 5) (v := 2^6) hd
    · rw [Nat.add_sub_cancel]
      exact pow_dvd_pow _ h6
    · decide +kernel
  · have hd : 3 ∣ 2^k+1 := by
      have h : (2^2)^(k/2) ≡ 1 [MOD 3] := by
        simpa only [one_pow] using (show 2^2 ≡ 1 [MOD 3] by decide).pow (k/2)
      rw [show k = 2*(k/2)+1 by omega,pow_add,pow_mul]
      exact Nat.dvd_of_mod_eq_zero (show ((2^2)^(k/2)*2^1+1)%3 = 0 by
        rw [Nat.add_mod,Nat.mul_mod,show (2^2)^(k/2)%3 = 1 from h]; decide)
    have h1 := even_of_three hd
    have h2 := even_of_four (show 4 ∣ 2^k from pow_dvd_pow 2 (show 2 ≤ k by omega))
    omega

#print after_odd_prime
#print axioms after_odd_prime
#print after_power_two
#print axioms after_power_two
/-- Eliminate the auxiliary premises of the tracker's H3 in both directions.
This equivalence does not prove either side. -/
theorem h3_iff : H3 ↔ ∀ n : ℕ, 2 ≤ n → a n = a (n-1)+1 →
    IsPrimePow (a n) → IsPrimePow n := by
  constructor
  · intro h n hn hu ha
    by_contra hm
    obtain ⟨p,q,hp,hq,hpq,hpn,hqn⟩ := two_primes hn hm
    have hs : PrimeScreen 19 := fun _ _ hl hb => by omega
    have hq19 := large_factor hs hp.one_lt hpq hq hpn hqn ha
    have hdiv := ((Nat.coprime_primes hp hq).mpr hpq.ne).mul_dvd_of_dvd_of_dvd hpn hqn
    have hx := Nat.le_of_dvd (by omega : 0 < n) hdiv
    have h2q := Nat.mul_le_mul_right q hp.two_le
    have hn26 : 26 ≤ n := by omega
    have ho : ¬ 2 ∣ n := fun he => even_not_prime_power (by omega) he ha
    have h15 : ¬ 15 ∣ n := by
      intro hd
      have := large_factor hs (by decide : 1 < 3) (by decide : 3 < 5) (by decide)
        (dvd_trans (by decide : 3 ∣ 15) hd) (dvd_trans (by decide : 5 ∣ 15) hd) ha
      omega
    have h33 : ¬ 33 ∣ n := by
      intro hd
      have := large_factor hs (by decide : 1 < 3) (by decide : 3 < 11) (by decide)
        (dvd_trans (by decide : 3 ∣ 33) hd) (dvd_trans (by decide : 11 ∣ 33) hd) ha
      omega
    have hc : ¬ (a (n-1)+1).Prime := by
      rw [← hu]
      intro hpr
      have ht := term_strictMono (show p < n by omega)
      have hl := above_one hp.one_lt
      rcases (Nat.dvd_prime hpr).mp (term_dvd hpn) with he|he <;> omega
    have hchain : ∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d := by
      intro d e hd he
      obtain ⟨r,k,hr,_,hk⟩ := (isPrimePow_nat_iff _).mp ha
      have hd' := term_dvd hd
      have he' := term_dvd he
      rw [← hk] at hd' he'
      obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hr).mp hd'
      obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow hr).mp he'
      rw [hi,hj]
      exact (le_total i j).imp (pow_dvd_pow r) (pow_dvd_pow r)
    have hcop : Nat.Coprime (a n) (a (n-1)) := by rw [hu]; simp
    obtain ⟨l,hl,hln,hbad⟩ := h n hn26 ho hm hc (hu ▸ ha) h15 h33 hchain
      (fun _ _ hd => hcop.of_dvd_left (term_dvd hd))
    exact hbad ((unit_iff_prime_cofactors (by omega : 3 ≤ n)).mp hu l hl hln)
  · intro h n hn _ hm _ ha _ _ _ _
    apply cofactor_failure (by omega)
    intro hu
    exact hm (h n (by omega) hu (hu.symm ▸ ha))

#print H3
#print h3_iff
#print axioms h3_iff

/-- The simultaneous tests at q and 5q permit arbitrarily large primes
for every fixed cutoff on the two predecessor divisors. -/
theorem seven_fixed_cutoff (D N : ℕ) :
    ∃ q > N, q.Prime ∧ 5 < q ∧
      (∀ d : ℕ, 0 < d → d ≤ D → d ∣ q-1 → ∀ j : ℕ, a d ∣ 7^j-1) ∧
      (∀ e : ℕ, 0 < e → e ≤ D → e ∣ 5*q-1 → ∀ t : ℕ, a e ∣ 7^(2*t)-1) := by
  let M := D.factorial
  have : NeZero M := ⟨(Nat.factorial_pos D).ne'⟩
  obtain ⟨q,hq,hprime,he⟩ := Nat.forall_exists_prime_gt_and_eq_mod
    (show IsUnit (-1 : ZMod M) from isUnit_one.neg) (max 5 N)
  obtain ⟨hq5,hqN⟩ := max_lt_iff.mp hq
  have hm : M ∣ q+1 := by
    apply (ZMod.natCast_eq_zero_iff _ _).mp
    rw [Nat.cast_add,Nat.cast_one,he,neg_add_cancel]
  have hd (d : ℕ) (h : 0 < d) (hl : d ≤ D) : d ∣ q+1 :=
    dvd_trans (Nat.dvd_factorial h hl) hm
  refine ⟨q,hqN,hprime,hq5,?_,?_⟩
  · intro d hp hl h j
    have h2 : d ∣ 2 := by
      simpa only [show q+1-(q-1) = 2 by omega] using Nat.dvd_sub (hd d hp hl) h
    apply dvd_trans (term_dvd h2)
    change 3 ∣ 7^j-1
    apply (Nat.modEq_iff_dvd' (Nat.one_le_pow j 7 (by decide))).mp
    simpa only [one_pow] using (show 1 ≡ 7 [MOD 3] by decide).pow j
  · intro d hp hl h t
    have h6 : d ∣ 6 := by
      simpa only [show 5*(q+1)-(5*q-1) = 6 by omega] using
        Nat.dvd_sub (dvd_mul_of_dvd_right (hd d hp hl) 5) h
    apply dvd_trans (term_dvd h6)
    change 12 ∣ 7^(2*t)-1
    rw [pow_mul]
    apply (Nat.modEq_iff_dvd' (Nat.one_le_pow t (7^2) (by decide))).mp
    simpa only [one_pow] using (show 1 ≡ 7^2 [MOD 12] by decide).pow t

#print seven_fixed_cutoff
#print axioms seven_fixed_cutoff

section Acceleration
open Filter
open scoped Topology

open Asymptotics in
private lemma prime_rate {c : ℕ} (hc : 0 < c) :
    Tendsto (fun n : ℕ => ((c*n).primeCounting : ℝ) / n.primeCounting)
      atTop (𝓝 (c : ℝ)) := by
  let f : ℕ → ℝ := fun n => n.primeCounting
  let g : ℕ → ℝ := fun n => Real.log n
  have hcast : Tendsto (fun n : ℕ => (n : ℝ)) atTop atTop := tendsto_natCast_atTop_atTop
  have hx : f ~[atTop] (fun n => (n : ℝ) / g n) := by
    simpa [f,g,Function.comp_def] using Nat.isEquivalent_primeCounting.comp_tendsto hcast
  have hy : (fun n => f (c*n)) ~[atTop] (fun n => (c:ℝ)*n / Real.log (c*n : ℝ)) := by
    have h2 : Tendsto (fun n : ℕ => c*n) atTop atTop :=
      tendsto_atTop.2 fun b => (eventually_ge_atTop b).mono fun n hn =>
        hn.trans (Nat.le_mul_of_pos_left n hc)
    simpa [Function.comp_def,g] using hx.comp_tendsto h2
  have hg : (fun n : ℕ => Real.log (c*n : ℝ)) ~[atTop] g := by
    have ht : Tendsto g atTop atTop := Real.tendsto_log_atTop.comp hcast
    have ho : (fun _ : ℕ => Real.log c) =o[atTop] g :=
      isLittleO_const_left.mpr (Or.inr (tendsto_atTop_mono (f := g) (fun n => Real.le_norm_self (g n)) ht))
    apply ((IsEquivalent.refl (u := g) (l := atTop)).add_isLittleO ho).congr_left
    filter_upwards [eventually_gt_atTop (0 : ℕ)] with n hn
    simp [g,Real.log_mul (show (c:ℝ) ≠ 0 by positivity)
      (show (n : ℝ) ≠ 0 by positivity),add_comm]
  have hz : (fun n => f (c*n)) ~[atTop] (fun n => (c:ℝ)*f n) := by
    apply hy.trans
    apply ((IsEquivalent.refl (u := fun n : ℕ => (c:ℝ)*n) (l := atTop)).div hg).trans
    apply ((IsEquivalent.refl (u := fun _ : ℕ => (c:ℝ)) (l := atTop)).mul hx.symm).congr_left
    filter_upwards with n
    simp [mul_div_assoc]
  have hpos : ∀ᶠ n in atTop, 0 < (c:ℝ)*f n := by
    filter_upwards [Nat.tendsto_primeCounting.eventually (eventually_gt_atTop 0)] with n hn
    dsimp [f]
    positivity
  have hlim := (isEquivalent_iff_tendsto_one (hpos.mono fun _ h => h.ne')).mp hz
  have hc' : (c:ℝ) ≠ 0 := by positivity
  apply (show Tendsto _ _ (𝓝 (c:ℝ)) from by
    simpa using hlim.const_mul (c:ℝ)).congr'
  filter_upwards with n
  change (c:ℝ) * (f (c*n) / ((c:ℝ) * f n)) = f (c*n) / f n
  rw [← mul_div_assoc,mul_div_mul_left _ _ hc']

private lemma prime_between_counts (l r : ℕ) (h : l.primeCounting < r.primeCounting) :
    ∃ p, p.Prime ∧ l < p ∧ p ≤ r := by
  induction r with
  | zero => have := Nat.monotone_primeCounting (Nat.zero_le l); omega
  | succ r ih =>
    by_cases he : l.primeCounting < r.primeCounting
    · obtain ⟨p,hp,hl,hr⟩ := ih he
      exact ⟨p,hp,hl,by omega⟩
    have hl : l < r+1 := lt_of_not_ge fun hle =>
      h.not_ge (Nat.monotone_primeCounting hle)
    refine ⟨r+1,?_,hl,le_rfl⟩
    have hd : (r+1).primeCounting =
        r.primeCounting + if (r+1).Prime then 1 else 0 :=
      Nat.count_succ Nat.Prime (r+1)
    split at hd <;> first | assumption | omega

private lemma narrow_primes {b c : ℕ} (hb : 0 < b) (hbc : b < c) :
    ∀ᶠ x : ℕ in atTop, ∃ r, r.Prime ∧ b*x < r ∧ r ≤ c*x := by
  have h := (prime_rate hb).eventually_lt (prime_rate (hb.trans hbc)) (by exact_mod_cast hbc)
  filter_upwards [h] with x hx
  apply prime_between_counts
  by_contra! hle
  have hy : ((c*x).primeCounting:ℝ) ≤ (b*x).primeCounting := by exact_mod_cast hle
  exact hx.not_ge (div_le_div_of_nonneg_right hy (by positivity))

private lemma mesh_primes (C : ℕ) :
    ∀ᶠ x : ℕ in atTop, ∀ b : ℕ, 0 < b → b ≤ C →
      ∃ r, r.Prime ∧ b*x < r ∧ r ≤ (b+1)*x := by
  induction C with
  | zero => exact Eventually.of_forall fun _ _ h h' => by omega
  | succ C ih =>
    filter_upwards [ih,narrow_primes (b:=C+1) (c:=C+2) (by omega) (by omega)] with x hx hp
    intro b hb hl
    rcases Nat.eq_or_lt_of_le hl with rfl|h
    · exact hp
    · exact hx b hb (by omega)


private lemma small_step (f : ℕ → ℕ) (s J M B : ℕ)
    (h : M*f (s+J) < J*B) :
    ∃ j, s ≤ j ∧ j < s+J ∧ M*f (j+1) < M*f j + B := by
  by_contra! hb
  have hg (k : ℕ) (hk : k ≤ J) : k*B ≤ M*f (s+k) := by
    induction k with
    | zero => simp
    | succ k ih =>
      have ht := hb (s+k) (by omega) (by omega)
      rw [Nat.succ_mul]
      rw [Nat.add_succ]
      exact (Nat.add_le_add_right (ih (by omega)) _).trans ht
  exact h.not_ge (hg J le_rfl)

private lemma small_mesh (C s J M B x : ℕ) (hb : 0 < B)
    (hj : (C+1)*M^2 < J)
    (hub : a (C*((s+J)*x)) ≤ M*B) :
    ∃ j, s ≤ j ∧ j < s+J ∧
      ∀ c, c ≤ C → M*a (c*((j+1)*x)) < M*a (c*(j*x)) + B := by
  let S := Finset.range (C+1)
  let F (j c : ℕ) := a (c*(j*x))
  let f (j : ℕ) := ∑ c ∈ S, F j c
  have hc : f (s+J) ≤ (C+1)*(M*B) := by
    have hm : ∀ c ∈ S, F (s+J) c ≤ M*B := by
      intro c h
      have hl : c ≤ C := Nat.le_of_lt_succ (Finset.mem_range.mp h)
      exact (term_strictMono.monotone (Nat.mul_le_mul_right _ hl)).trans hub
    simpa [S,f] using Finset.sum_le_card_nsmul S (F (s+J)) (M*B) hm
  have ht : M*f (s+J) < J*B := by
    calc
      _ ≤ M*((C+1)*(M*B)) := Nat.mul_le_mul_left M hc
      _ = ((C+1)*M^2)*B := by ring
      _ < _ := Nat.mul_lt_mul_of_pos_right hj hb
  obtain ⟨j,h1,h2,h3⟩ := small_step f s J M B ht
  refine ⟨j,h1,h2,?_⟩
  intro c h
  have hmem : c ∈ S := Finset.mem_range.mpr (by omega)
  have hf : ∀ d, F j d ≤ F (j+1) d :=
    fun d => term_strictMono.monotone
      (Nat.mul_le_mul_left d (Nat.mul_le_mul_right x (by omega)))
  have hall : (∑ d ∈ S, (F (j+1) d - F j d)) + f j = f (j+1) := by
    unfold f
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun d _ => Nat.sub_add_cancel (hf d))
  have hone : F (j+1) c - F j c ≤ ∑ d ∈ S, (F (j+1) d - F j d) :=
    Finset.single_le_sum (f:=fun d => F (j+1) d - F j d) (fun _ _ => Nat.zero_le _) hmem
  have ha : F (j+1) c + f j ≤ f (j+1) + F j c := by omega
  have hh := Nat.mul_le_mul_left M ha
  rw [mul_add,mul_add] at hh
  change M * F (j+1) c < M * F j c + B
  omega


/-- Two slowly varying sequences with integer quotient have equal quotients
at both endpoints if they change by less than the indicated amounts. -/
private lemma same_ratio {u v x y M B : ℕ}
    (hx : B ≤ x) (hxy : x ≤ y) (hv : v ≤ M)
    (hvar : M*y < M*x + B)
    (huv : u*x ≤ v*y) (hvu : v*y < u*x+B) : u = v := by
  rcases lt_trichotomy u v with hl|he|hg
  · have ht := (Nat.mul_le_mul (show u+1 ≤ v from hl) hxy)
    rw [add_mul,one_mul] at ht
    omega
  · exact he
  · have ht := Nat.mul_le_mul_right x (show v+1 ≤ u from hg)
    rw [add_mul,one_mul] at ht
    have ha := Nat.mul_le_mul hv (le_refl (y-x))
    rw [Nat.mul_sub,Nat.mul_sub] at ha
    have hb := Nat.mul_le_mul_left v hxy
    omega

private lemma scaled_ratio {k d y x n M : ℕ} (hn : 0 < n) (hk : 0 < k)
    (hd : n ≤ d*y) (hm : 0 < M)
    (h1 : M*a (d*(y+x)) < M*a (d*y)+a n)
    (h2 : M*a (k*d*(y+x)) < M*a (k*d*y)+a n)
    (hub : a (k*d*(y+x)) ≤ M*a n)
    (hprime : ∃ r, r.Prime ∧ d*y < r ∧ r ≤ d*(y+x)) (hn2 : 2 ≤ n) :
    ∃ u, 0 < u ∧ u*a k ≤ M ∧ a (k*d*y) = u*a k*a (d*y) := by
  rw [mul_assoc] at h2 hub
  rw [mul_assoc] at h2 ⊢
  have ha := term_pos n hn
  have hlow := term_strictMono.monotone hd
  have hpos : 0 < a (d*y) := ha.trans_le hlow
  obtain ⟨v,hv⟩ := term_dvd (dvd_mul_left (d*y) k)
  rw [mul_comm _ v] at hv
  have hratio (m : ℕ) (hl : d*y ≤ m) (hu : m ≤ d*(y+x)) :
      a (k*m) = v * a m ∧ v ≤ M := by
    obtain ⟨w,hw⟩ := term_dvd (dvd_mul_left m k)
    rw [mul_comm _ w] at hw
    have hwm : w ≤ M := by
      apply Nat.le_of_mul_le_mul_right _ ha
      calc
        _ ≤ w*a m := Nat.mul_le_mul_left w (hlow.trans (term_strictMono.monotone hl))
        _ = _ := hw.symm
        _ ≤ _ := (term_strictMono.monotone (Nat.mul_le_mul_left k hu)).trans hub
    have hw1 := Nat.mul_le_mul_left M (term_strictMono.monotone hu)
    have hw2 := Nat.mul_le_mul_left M
      (term_strictMono.monotone (Nat.mul_le_mul_left k hu))
    have hxy := term_strictMono.monotone (Nat.mul_le_mul_left k hl)
    have hdif : a (k*m) < a (k*(d*y)) + a n := by
      apply Nat.lt_of_mul_lt_mul_left (a := M)
      rw [mul_add]
      exact (hw2.trans_lt h2).trans_le
        (Nat.add_le_add_left (Nat.le_mul_of_pos_left _ hm) _)
    rw [hw,hv] at hxy hdif
    have hvw := same_ratio hlow (term_strictMono.monotone hl) hwm (hw1.trans_lt h1) hxy hdif
    exact ⟨hvw.symm ▸ hw,hvw.symm ▸ hwm⟩
  obtain ⟨r,hr,hl,hu⟩ := hprime
  obtain ⟨hvr,hvm⟩ := hratio r hl.le hu
  have hvprev := (hratio (r-1) (by omega) (by omega)).1
  have hdiv := Nat.dvd_sub (term_dvd (dvd_mul_right k r)) (term_dvd (dvd_mul_right k (r-1)))
  rw [hvr,hvprev,prime_increment r (by omega) hr,mul_add,mul_one,Nat.add_sub_cancel_left] at hdiv
  obtain ⟨u,hu⟩ := hdiv
  rw [mul_comm _ u] at hu
  have hvpos : 0 < v := by
    have hkp := term_pos (k*(d*y)) (Nat.mul_pos hk (hn.trans_le hd))
    rw [hv] at hkp
    exact Nat.pos_of_mul_pos_right hkp
  refine ⟨u,?_,hu ▸ hvm,?_⟩
  · by_contra! hz
    rw [hu,show u=0 by omega,zero_mul] at hvpos
    omega
  · rw [hv,hu]


private lemma force_link {u v A P R X Y : ℕ}
    (hr : R+1 < P) (hp : P ≤ A+1)
    (hx : 0 < X) (hxy : X < Y) (hsmall : R*Y < R*X + X)
    (hu : 0 < u) (hub : u*(A+1) ≤ R*P) (hvb : v*A ≤ R*P)
    (he : u*(A+1)*X = v*A*Y) :
    A*Y = (A+1)*X := by
  have huR : u ≤ R := Nat.le_of_mul_le_mul_right
    (hub.trans (Nat.mul_le_mul_left R hp)) (by omega)
  have huv : u = v := by
    rcases lt_trichotomy u v with hl|heq|hg
    · have hle := Nat.mul_le_mul_right A (show u+1 ≤ v from hl)
      rw [add_mul,one_mul] at hle
      have hlt : u*(A+1) < v*A := by rw [mul_add,mul_one]; omega
      have hbad := (Nat.mul_lt_mul_of_pos_right hlt hx).trans_le (Nat.mul_le_mul_left _ hxy.le)
      exact (hbad.ne he).elim
    · exact heq
    · have hle : v*A+P ≤ u*(A+1) := by
        have ht := Nat.mul_le_mul_right (A+1) (show v+1 ≤ u from hg)
        rw [add_mul,one_mul,mul_add,mul_one] at ht
        omega
      have hlt : v*A*(Y-X) < P*X := by
        calc
          _ ≤ R*P*(Y-X) := Nat.mul_le_mul_right _ hvb
          _ = P*(R*(Y-X)) := by ring
          _ < _ := Nat.mul_lt_mul_of_pos_left (by rw [Nat.mul_sub]; omega) (by omega)
      have ht := Nat.mul_le_mul_right X hle
      rw [add_mul,he] at ht
      rw [Nat.mul_sub] at hlt
      omega
  apply Nat.eq_of_mul_eq_mul_left hu
  rw [← mul_assoc,← mul_assoc,he,huv]


private def Linked (p D E y : ℕ) : Prop :=
  ∀ k d e : ℕ, k.Prime → p ≤ k → k ≤ 3*p → D ≤ d → d < e → e ≤ E →
    k*d = (k-1)*e → a (k-1)*a (e*y) = a k*a (d*y)

private lemma links_from_ratios {p D E y R : ℕ}
    (hp : 3 ≤ p) (hr : R+1 < a p) (hD : 0 < D) (hy : 0 < y)
    (hcoarse : R*a (E*y) < R*a (D*y) + a (D*y))
    (hratio : ∀ k d, 0 < k → k ≤ 3*p → D ≤ d → d ≤ E →
      ∃ u, 0 < u ∧ u*a k ≤ R*a p ∧ a (k*d*y) = u*a k*a (d*y)) :
    Linked p D E y := by
  intro k d e hprime hk hl hd hde he h
  obtain ⟨u,hu,hb,hv⟩ := hratio k d (by omega) hl hd (by omega)
  obtain ⟨v,_,hb',hv'⟩ := hratio (k-1) e (by omega) (by omega) (by omega) he
  have hp' := term_strictMono.monotone hk
  rw [h,hv'] at hv
  rw [prime_increment k (by omega) hprime] at hp' hb hv ⊢
  apply force_link hr hp' (term_pos (d*y) (Nat.mul_pos (hD.trans_le hd) hy))
    (term_strictMono (Nat.mul_lt_mul_of_pos_right hde hy)) _ hu hb hb' hv.symm
  have h1 := term_strictMono.monotone (Nat.mul_le_mul_right y hd)
  have h2 := term_strictMono.monotone (Nat.mul_le_mul_right y he)
  exact ((Nat.mul_le_mul_left R h2).trans_lt hcoarse).trans_le
    (Nat.add_le_add (Nat.mul_le_mul_left R h1) h1)

/-- Freeze the quotients on a fine interval inside the coarser one. -/
private lemma fine_links {p R D E n x s J : ℕ}
    (hp : 3 ≤ p) (hr : R+1 < a p) (hR : 0 < R)
    (hd : 0 < D) (hn : 2 ≤ n) (hx : 0 < x)
    (hlo : n ≤ D*(s*x)) (hhi : E*((s+J)*x) ≤ 2*n)
    (hJ : (3*p*E+1)*(R*a p)^2 < J)
    (hcoarse : R*a (E*((s+J)*x)) < R*a (D*(s*x)) + a n)
    (hup : a (6*p*n) ≤ R*a p*a n)
    (hmesh : ∀ b : ℕ, 0 < b → b ≤ E*(s+J) →
      ∃ r, r.Prime ∧ b*x < r ∧ r ≤ (b+1)*x) :
    ∃ y : ℕ, 0 < y ∧ Linked p D E y := by
  have ha := term_pos n (by omega)
  have hglobal : a (3*p*E*((s+J)*x)) ≤ R*a p*a n := by
    apply le_trans _ hup
    apply term_strictMono.monotone
    calc
      _ = (3*p)*(E*((s+J)*x)) := by ring
      _ ≤ (3*p)*(2*n) := Nat.mul_le_mul_left _ hhi
      _ = _ := by ring
  obtain ⟨j,hj,hj',hv⟩ := small_mesh (3*p*E) s J (R*a p) (a n) x ha hJ hglobal
  have hs : 0 < s := by
    by_contra! h
    simp [show s=0 by omega] at hlo
    omega
  have hj0 : 0 < j := by omega
  have hdj := Nat.mul_le_mul_left D (Nat.mul_le_mul_right x hj)
  have hej := Nat.mul_le_mul_left E (Nat.mul_le_mul_right x hj'.le)
  refine ⟨j*x,by positivity,links_from_ratios hp hr hd (by positivity) ?_ ?_⟩
  · exact ((Nat.mul_le_mul_left R (term_strictMono.monotone hej)).trans_lt hcoarse).trans_le
      (Nat.add_le_add (Nat.mul_le_mul_left R (term_strictMono.monotone hdj))
        (term_strictMono.monotone (hlo.trans hdj)))
  intro k d hk hl hD hE
  have hd0 : 0 < d := hd.trans_le hD
  have hdn : n ≤ d*(j*x) := (hlo.trans hdj).trans (Nat.mul_le_mul_right _ hD)
  have hbd : k*d ≤ 3*p*E := Nat.mul_le_mul hl hE
  have hin : j*x+x = (j+1)*x := (Nat.succ_mul j x).symm
  apply scaled_ratio (x:=x) (n:=n) (by omega) hk hdn (Nat.mul_pos hR (by omega)) _ _ _ _ hn
  · rw [hin]
    exact hv d (hE.trans (Nat.le_mul_of_pos_left _ (by positivity)))
  · rw [hin]
    exact hv (k*d) hbd
  · rw [hin]
    exact (term_strictMono.monotone
      (Nat.mul_le_mul hbd (Nat.mul_le_mul_right x hj'))).trans hglobal
  · obtain ⟨r,hp',h1,h2⟩ := hmesh (d*j) (by positivity) (Nat.mul_le_mul hE hj'.le)
    refine ⟨r,hp',by rwa [← mul_assoc],h2.trans ?_⟩
    rw [hin,← mul_assoc]
    exact Nat.mul_le_mul_right _ (by rw [mul_add,mul_one]; omega)


private lemma coarse_links {p R D E H J x : ℕ}
    (hp : 3 ≤ p) (hr : R+1 < a p) (hR : 0 < R)
    (hd : 0 < D) (hx : 0 < x) (hH : R^2 < H)
    (hspace : (4*H+1)*(E-D) ≤ D)
    (hJ : (3*p*E+1)*(R*a p)^2 < J)
    (hmesh : ∀ b : ℕ, 0 < b → b ≤ E*((4*H+1)*J) →
      ∃ r, r.Prime ∧ b*x < r ∧ r ≤ (b+1)*x)
    (hscale : a p*a (2*(H*(2*D*J*x))) ≤ a (6*p*(H*(2*D*J*x))))
    (hup : a (6*p*(H*(2*D*J*x))) < R*a p*a (H*(2*D*J*x))) :
    ∃ y : ℕ, 0 < y ∧ Linked p D E y := by
  let L := 2*D*J*x
  let n := H*L
  have hJ0 : 0 < J := by omega
  have hH0 : 0 < H := by omega
  have hL : 2 ≤ L := by
    have h := Nat.mul_pos (Nat.mul_pos hd hJ0) hx
    dsimp [L]
    rw [mul_assoc,mul_assoc]
    rw [mul_assoc] at h
    omega
  have hn : 2 ≤ n := hL.trans (Nat.le_mul_of_pos_left _ hH0)
  have ha := term_pos n (by omega)
  have h2 : a (2*n) < R*a n := by
    have ht := hscale.trans_lt hup
    rw [mul_comm R, mul_assoc (a p)] at ht
    exact Nat.lt_of_mul_lt_mul_left ht
  have hstep : R*a ((H+H)*L) < H*a n := by
    rw [← two_mul,mul_assoc]
    calc
      _ ≤ R*(R*a n) := Nat.mul_le_mul_left _ h2.le
      _ = R^2*a n := by ring
      _ < _ := Nat.mul_lt_mul_of_pos_right hH ha
  obtain ⟨i,hi,hi',hco⟩ := small_step (fun j => a (j*L)) H H R (a n) hstep
  let s := 2*i*J
  have hs : s+J = (2*i+1)*J := (Nat.succ_mul _ _).symm
  have hlo : D*(s*x) = i*L := by dsimp [s,L]; ring
  have he : (2*i+1)*E ≤ (2*i+2)*D := by
    have h := (Nat.mul_le_mul_right (E-D) (show 2*i+1 ≤ 4*H+1 by omega)).trans hspace
    rw [Nat.mul_sub] at h
    have heq : (2*i+2)*D = (2*i+1)*D+D := Nat.succ_mul _ _
    omega
  have hhi : E*((s+J)*x) ≤ (i+1)*L := by
    rw [hs]
    calc
      _ = ((2*i+1)*E)*J*x := by ring
      _ ≤ ((2*i+2)*D)*J*x := Nat.mul_le_mul_right _ (Nat.mul_le_mul_right _ he)
      _ = _ := by dsimp [L]; ring
  apply fine_links (n:=n) (s:=s) hp hr hR hd hn hx _ _ hJ _ hup.le
  · intro b hb hb'
    exact hmesh b hb (hb'.trans (Nat.mul_le_mul_left E (by
      rw [hs]
      exact Nat.mul_le_mul_right J (by omega))))
  · rw [hlo]
    exact Nat.mul_le_mul_right _ hi
  · exact hhi.trans (by
      dsimp [n]
      rw [← mul_assoc 2 H]
      exact Nat.mul_le_mul_right _ (by omega))
  · rw [hlo]
    exact (Nat.mul_le_mul_left _ (term_strictMono.monotone hhi)).trans_lt hco


private lemma ratio_conflict {A B x u v w z : ℕ}
    (hB : 3*(A+1) ≤ B) (hx : 0 < x) (hz : z ≤ w)
    (hu : B*u = (B+1)*x) (hv : B*v = (B+1)*u)
    (hw : B*w = (B+1)*v) (h : A*z = (A+1)*x) : False := by
  have hB0 : 0 < B := by omega
  have hlt : A*(B+1)^3 < (A+1)*B^3 := by
    have hle := Nat.mul_le_mul_right (3*B^2+3*B+1) hB
    nlinarith
  apply (Nat.mul_lt_mul_of_pos_right hlt hx).not_ge
  calc
    _ = B^3*((A+1)*x) := by ring
    _ = B^3*(A*z) := by rw [h]
    _ ≤ B^3*(A*w) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hz)
    _ = A*B^2*(B*w) := by ring
    _ = A*B*(B+1)*(B*v) := by rw [hw]; ring
    _ = A*(B+1)^2*(B*u) := by rw [hv]; ring
    _ = _ := by rw [hu]; ring

private lemma incompatible {p q y : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hp3 : 3 ≤ p) (hl : 2*p < q) (hu : q+2 ≤ 3*p) (hy : 0 < y)
    (h : Linked p ((p-1)*(q-1)^3) ((p-1)*q^3) y) : False := by
  have hc : Nat.Coprime (a 2) (a p) := two_terms_coprime hp hp3
    (by have := hp.eq_two_or_odd; omega)
  have ht := Nat.le_of_dvd (term_pos (2*p) (by omega))
    (hc.mul_dvd_of_dvd_of_dvd (term_dvd (dvd_mul_right 2 p))
      (term_dvd (dvd_mul_left p 2)))
  rw [show a 2 = 3 by decide] at ht
  have hB := ht.trans (term_strictMono.monotone (show 2*p ≤ q-1 by omega))
  let r := p-1
  let s := q-1
  have hr : 0 < r := by dsimp [r]; omega
  have hs : 0 < s := by dsimp [s]; omega
  have hq' : s < q := by dsimp [s]; omega
  have hp' : r < p := by dsimp [r]; omega
  have hq3 : 3 ≤ q := by omega
  have hq0 : 0 < q := by omega
  have h1 : r*s^3 < r*s^2*q := by
    rw [show r*s^3=r*s^2*s by ring]
    exact Nat.mul_lt_mul_of_pos_left hq' (by positivity)
  have h2 : r*s^2*q < r*s*q^2 := by
    rw [show r*s^2*q=r*s*q*s by ring,show r*s*q^2=r*s*q*q by ring]
    exact Nat.mul_lt_mul_of_pos_left hq' (by positivity)
  have h3 : r*s*q^2 < r*q^3 := by
    rw [show r*s*q^2=r*q^2*s by ring,show r*q^3=r*q^2*q by ring]
    exact Nat.mul_lt_mul_of_pos_left hq' (by positivity)
  have h4 : r*s^3 < p*s^3 := Nat.mul_lt_mul_of_pos_right hp' (by positivity)
  have h5 : p*s^3 ≤ r*q^3 := by
    have hqs : q=s+1 := by dsimp [s]; omega
    have hpr : p=r+1 := by dsimp [r]; omega
    have ht' : s ≤ 3*r := by omega
    rw [hpr,hqs]
    nlinarith [Nat.mul_le_mul_right (s^2) ht',Nat.zero_le (r*s)]
  have ha := h q (r*s^3) (r*s^2*q) hq (by omega) (by omega) le_rfl h1
    (h2.trans h3).le (by change q*(r*s^3)=s*(r*s^2*q); ring)
  have hb := h q (r*s^2*q) (r*s*q^2) hq (by omega) (by omega) h1.le h2 h3.le
    (by change q*(r*s^2*q)=s*(r*s*q^2); ring)
  have hc' := h q (r*s*q^2) (r*q^3) hq (by omega) (by omega) (h1.trans h2).le h3 le_rfl
    (by change q*(r*s*q^2)=s*(r*q^3); ring)
  have hd' := h p (r*s^3) (p*s^3) hp le_rfl (by omega) le_rfl h4 h5
    (by change p*(r*s^3)=r*(p*s^3); ring)
  rw [prime_increment p hp3 hp] at hd' hB
  rw [prime_increment q hq3 hq] at ha hb hc'
  exact ratio_conflict hB (term_pos (r*s^3*y) (Nat.mul_pos (Nat.mul_pos hr (Nat.pow_pos hs)) hy))
    (term_strictMono.monotone (Nat.mul_le_mul_right y h5)) ha hb hc' hd'


private lemma room {p q R : ℕ} (hR : 0 < R)
    (hp : 100*R^2 ≤ p) (hq : 2*p < q) :
    (4*(2*R^2)+1)*((p-1)*q^3-(p-1)*(q-1)^3) ≤ (p-1)*(q-1)^3 := by
  have hr : 0 < R^2 := by positivity
  let s := q-1
  have hs : 1 ≤ s := by dsimp [s]; omega
  have had : q^3-s^3 ≤ 7*s^2 := by
    have he : q=s+1 := by dsimp [s]; omega
    have ht : q^3 ≤ 7*s^2 + s^3 := by rw [he]; nlinarith
    omega
  rw [← Nat.mul_sub]
  change (4*(2*R^2)+1)*((p-1)*(q^3-s^3)) ≤ (p-1)*s^3
  calc
    _ ≤ (4*(2*R^2)+1)*((p-1)*(7*s^2)) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ had)
    _ = (p-1)*((7*(4*(2*R^2)+1))*s^2) := by ring
    _ ≤ (p-1)*(s*s^2) :=
      Nat.mul_le_mul_left _ (Nat.mul_le_mul_right _ (by dsimp [s]; omega))
    _ = _ := by ring

private lemma from_grid {L F K : ℕ} (hL : 0 < L)
    (h : ∀ᶠ x : ℕ in atTop, F*a (L*x) ≤ a (K*(L*x))) :
    ∀ᶠ n : ℕ in atTop, F*a n ≤ a (2*K*n) := by
  obtain ⟨X,hX⟩ := eventually_atTop.1 h
  filter_upwards [eventually_ge_atTop (X*L+L)] with n hn
  let x := n/L+1
  have hx : X ≤ x := Nat.le_succ_of_le ((Nat.le_div_iff_mul_le hL).mpr (by omega))
  have h1 : n ≤ L*x := by
    dsimp [x]
    rw [mul_add,mul_one]
    have hdiv := Nat.div_add_mod n L
    have hmod := Nat.mod_lt n hL
    omega
  have h2 : L*x ≤ 2*n := by
    dsimp [x]
    rw [mul_add,mul_one]
    have hdiv := Nat.mul_div_le n L
    omega
  calc
    _ ≤ F*a (L*x) := Nat.mul_le_mul_left _ (term_strictMono.monotone h1)
    _ ≤ _ := hX x hx
    _ ≤ _ := term_strictMono.monotone (by
      rw [show 2*K*n=K*(2*n) by ring]
      exact Nat.mul_le_mul_left _ h2)

private lemma accelerate_pair {p q R : ℕ} (hp : p.Prime) (hq : q.Prime)
    (hl : 2*p < q) (hu : q+2 ≤ 3*p) (hR : 0 < R) (hsize : 100*R^2 ≤ p) :
    ∀ᶠ n : ℕ in atTop, R*a p*a n ≤ a (12*p*n) := by
  let H := 2*R^2
  let D := (p-1)*(q-1)^3
  let E := (p-1)*q^3
  let J := (3*p*E+1)*(R*a p)^2+1
  have hR2 : 0 < R^2 := by positivity
  have hp3 : 3 ≤ p := by omega
  have hd : 0 < D := Nat.mul_pos (by omega) (Nat.pow_pos (by omega))
  have hH : R^2 < H := by dsimp [H]; omega
  have hJ : (3*p*E+1)*(R*a p)^2 < J := Nat.lt_succ_self _
  have hspace : (4*H+1)*(E-D) ≤ D := room hR hsize hl
  have hr : R+1 < a p := by
    have := strict_lower p (by omega)
    nlinarith
  have hL : 0 < H*(2*D*J) := by dsimp [H,J]; positivity
  rw [show 12*p=2*(6*p) by ring]
  apply from_grid hL
  obtain ⟨N,hN⟩ := eventually_atTop.1 (growth_scale (k:=p) (by omega))
  filter_upwards [mesh_primes (E*((4*H+1)*J)),eventually_gt_atTop N] with x hm hx
  rw [mul_assoc H]
  let n := H*(2*D*J*x)
  have hn : x ≤ n := by
    dsimp [n]
    rw [← mul_assoc]
    exact Nat.le_mul_of_pos_left _ hL
  have hs : a p*a (2*n) ≤ a (6*p*n) := by
    apply (hN (2*n) (by omega)).trans
    apply term_strictMono.monotone
    rw [show p*(2*(2*n))=4*(p*n) by ring,show 6*p*n=6*(p*n) by ring]
    omega
  by_contra! hub
  obtain ⟨y,hy,h⟩ := coarse_links hp3 hr hR hd (by omega) hH hspace hJ hm hs hub
  exact incompatible hp hq hp3 hl hu hy h

/-- For every sufficiently large prime p, with a threshold independent
of R, we may gain any factor R satisfying 100 R² ≤ p. -/
theorem growth_acceleration :
    ∀ᶠ p : ℕ in atTop, p.Prime → ∀ R : ℕ, 0 < R → 100*R^2 ≤ p →
      ∀ᶠ n : ℕ in atTop, R*a p*a n ≤ a (12*p*n) := by
  filter_upwards [narrow_primes (b:=2) (c:=3) (by decide) (by decide),
    eventually_ge_atTop (3:ℕ)] with p hex hp3
  intro hp R hR hsize
  obtain ⟨q,hq,hl,hu⟩ := hex
  have hne : q ≠ 3*p := by
    intro he
    have hd : 3 ∣ q := he.symm ▸ dvd_mul_right 3 p
    have := (Nat.dvd_prime hq).mp hd
    omega
  have hop := hp.eq_two_or_odd
  have hoq := hq.eq_two_or_odd
  exact accelerate_pair hp hq hl (by omega) hR hsize

#print growth_acceleration
#print axioms growth_acceleration


/-- Iterate a fixed-scale gain along powers of K and fill the gaps
by monotonicity. Only a single initial cutoff is needed. -/
private lemma iterate_gain {K F k : ℕ} (hK : 1 < K)
    (hF : 2*K^k ≤ F^4) (h : ∀ᶠ n : ℕ in atTop, F*a n ≤ a (K*n)) :
    ∀ᶠ n : ℕ in atTop, n^k ≤ (a n)^4 := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 h
  let L := N+1
  have hL : 0 < L := by dsimp [L]; omega
  have hK0 : 0 < K := by omega
  have hiter (j : ℕ) : (2*K^k)^j ≤ (a (K^j*L))^4 := by
    induction j with
    | zero =>
      rw [pow_zero,pow_zero,one_mul]
      exact Nat.pow_pos (term_pos L hL)
    | succ j ih =>
      have ht : N ≤ K^j*L := (Nat.le_succ N).trans
        (Nat.le_mul_of_pos_left L (Nat.pow_pos hK0))
      rw [pow_succ',pow_succ' K,mul_assoc K]
      exact (Nat.mul_le_mul hF ih).trans (by
        rw [← mul_pow]
        exact Nat.pow_le_pow_left (hN _ ht) _)
  let B := (K*L)^k
  filter_upwards [eventually_ge_atTop (K^B*L)] with n hn
  let j := Nat.log K (n/L)
  have hl : K^B ≤ n/L := (Nat.le_div_iff_mul_le hL).mpr hn
  have hj : B ≤ j := Nat.le_log_of_pow_le hK hl
  have hpos : 0 < n/L := (Nat.pow_pos hK0).trans_le hl
  have hd : K^j*L ≤ n := (Nat.le_div_iff_mul_le hL).mp (Nat.pow_log_le_self K hpos.ne')
  have hu : n < K^(j+1)*L := (Nat.div_lt_iff_lt_mul hL).mp (Nat.lt_pow_succ_log_self hK _)
  have hb : B ≤ 2^j := hj.trans Nat.lt_two_pow_self.le
  calc
    _ ≤ (K^(j+1)*L)^k := Nat.pow_le_pow_left hu.le k
    _ = B*(K^k)^j := by
      dsimp [B]
      rw [pow_succ,show K^j*K*L=(K*L)*K^j by ring,mul_pow (K*L),← pow_mul,
        mul_comm j k,pow_mul]
    _ ≤ 2^j*(K^k)^j := Nat.mul_le_mul_right _ hb
    _ = (2*K^k)^j := (mul_pow _ _ _).symm
    _ ≤ _ := hiter j
    _ ≤ _ := Nat.pow_le_pow_left (term_strictMono.monotone hd) _

theorem growth_fourth (k : ℕ) : ∀ᶠ n : ℕ in atTop, n^k ≤ (a n)^4 := by
  induction k with
  | zero =>
    filter_upwards [eventually_ge_atTop (1:ℕ)] with n hn
    rw [pow_zero]
    exact Nat.pow_pos (term_pos n hn)
  | succ k ih =>
    obtain ⟨N,hN⟩ := eventually_atTop.1 (ih.and growth_acceleration)
    let R := N+100+4*12^(k+1)
    have hR : 100 ≤ R := by dsimp [R]; omega
    have hR0 : 0 < R := by omega
    have hR3 : R ≤ R^3 := Nat.le_self_pow (by decide) R
    obtain ⟨p,hp,hpl,hpu⟩ := Nat.exists_prime_lt_and_le_two_mul (R^3) (by positivity)
    obtain ⟨hpow,hacc⟩ := hN p (by dsimp [R] at *; omega)
    have hsize : 100*R^2 ≤ p := by
      calc
        _ ≤ R*R^2 := Nat.mul_le_mul_right _ hR
        _ = _ := (pow_succ' R 2).symm
        _ ≤ _ := hpl.le
    apply iterate_gain (by omega : 1 < 12*p) _ (hacc hp R hR0 hsize)
    have hR4 : 2*12^(k+1)*p ≤ R^4 := by
      calc
        _ ≤ 2*12^(k+1)*(2*R^3) := Nat.mul_le_mul_left _ hpu
        _ = 4*12^(k+1)*R^3 := by ring
        _ ≤ R*R^3 := Nat.mul_le_mul_right _ (by dsimp [R]; omega)
        _ = _ := (pow_succ' R 3).symm
    calc
      _ = 2*12^(k+1)*p*p^k := by rw [mul_pow,pow_succ' p]; ring
      _ ≤ R^4*(a p)^4 := Nat.mul_le_mul hR4 hpow
      _ = _ := (mul_pow _ _ _).symm

#print growth_fourth
#print axioms growth_fourth

/-- A211384 exceeds every fixed polynomial scale. -/
theorem growth_superpolynomial (k C : ℕ) :
    ∀ᶠ n : ℕ in atTop, C*n^k ≤ a n := by
  filter_upwards [growth_fourth (4*(k+1)),eventually_ge_atTop C] with n hn hC
  by_contra! h
  apply (Nat.pow_lt_pow_left h (by decide : 4 ≠ 0)).not_ge
  calc
    _ ≤ (n*n^k)^4 := Nat.pow_le_pow_left (Nat.mul_le_mul_right _ hC) 4
    _ = n^(4*(k+1)) := by rw [← pow_succ',← pow_mul,mul_comm (k+1)]
    _ ≤ _ := hn

#print growth_superpolynomial
#print axioms growth_superpolynomial

end Acceleration


section FastModuli
open Filter

/-- At composite indices the actual modulus grows faster than any power. -/
theorem modulus_superpolynomial (k C : ℕ) : ∀ᶠ n : ℕ in atTop, ¬ n.Prime →
    C*n^k ≤ n.properDivisors.lcm a := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (growth_superpolynomial (2*k) C)
  filter_upwards [eventually_ge_atTop (N^2+2)] with n hn hp
  have hn0 : 0 < n := by omega
  let d := n / n.minFac
  have hnd : n ≤ d^2 := by
    calc
      _ = n.minFac*d := (Nat.mul_div_cancel' (Nat.minFac_dvd n)).symm
      _ ≤ d*d := Nat.mul_le_mul_right d (Nat.minFac_le_div hn0 hp)
      _ = _ := (sq d).symm
  have hdN : N ≤ d := by
    by_contra! h
    have := Nat.pow_le_pow_left h.le 2
    omega
  have hd : d ∈ n.properDivisors := Nat.mem_properDivisors.mpr
    ⟨Nat.div_dvd_of_dvd (Nat.minFac_dvd n),
      Nat.div_lt_self hn0 (Nat.minFac_prime (by omega)).one_lt⟩
  have hpos : 0 < n.properDivisors.lcm a := by
    apply Nat.pos_of_ne_zero
    exact Finset.lcm_ne_zero_iff.mpr fun e he =>
      (term_pos e (Nat.pos_of_mem_properDivisors he)).ne'
  calc
    _ ≤ C*(d^2)^k := Nat.mul_le_mul_left C (Nat.pow_le_pow_left hnd _)
    _ = C*d^(2*k) := by rw [pow_mul]
    _ ≤ _ := (hN d hdN).trans (Nat.le_of_dvd hpos (Finset.dvd_lcm hd))

/-- Every polynomial weight is allowed in the reciprocal-modulus series. -/
theorem summable_weighted_moduli (k : ℕ) :
    Summable fun n : ℕ => if 2 ≤ n ∧ ¬ n.Prime then
      (n:ℝ)^k / ((n.properDivisors.lcm a : ℕ) : ℝ) else 0 := by
  apply Summable.of_norm_bounded_eventually
    (Real.summable_one_div_nat_pow.mpr (show 1 < (2:ℕ) by decide))
  rw [Nat.cofinite_eq_atTop]
  filter_upwards [modulus_superpolynomial (k+2) 1] with n hn
  split_ifs with hp
  · rw [Real.norm_of_nonneg (by positivity)]
    have hn0 : 0 < n := by have := hp.1; omega
    have ht := hn hp.2
    rw [one_mul,pow_add] at ht
    have hpos : 0 < n.properDivisors.lcm a :=
      (Nat.mul_pos (Nat.pow_pos hn0) (Nat.pow_pos hn0)).trans_le ht
    rw [div_le_div_iff₀ (by exact_mod_cast hpos) (by positivity),one_mul]
    exact_mod_cast ht
  · rw [norm_zero]
    positivity

#print modulus_superpolynomial
#print axioms modulus_superpolynomial
#print summable_weighted_moduli
#print axioms summable_weighted_moduli

end FastModuli

section Residues
open Finset
noncomputable section

private lemma split_blocks (f : ℕ → ℝ) (D N : ℕ) :
    ∑ i ∈ range (D*N), f i =
      ∑ j ∈ range N, ∑ i ∈ range D, f (i+D*j) := by
  induction N with
  | zero => simp
  | succ n ih =>
    rw [Nat.mul_succ,sum_range_add,ih,sum_range_succ]
    simp only [add_comm (D*n)]

/-- A progression with step coprime to the modulus covers all residues. -/
private lemma full_period {p D : ℕ} (hp : 0 < p) (hD : p.Coprime D)
    (f : ℕ → ℝ) (r : ℕ) :
    ∑ j ∈ range p, f ((r+D*j)%p) = ∑ j ∈ range p, f j := by
  let g := fun j : ℕ => (r+D*j)%p
  have hmap : Set.MapsTo g ↑(range p) ↑(range p) :=
    fun j _ => mem_range.mpr (Nat.mod_lt _ hp)
  have hinj : Set.InjOn g ↑(range p) := by
    intro i hi j hj he
    have ht : r+D*i ≡ r+D*j [MOD p] := he
    exact (Nat.ModEq.cancel_left_of_coprime hD
      (Nat.ModEq.add_left_cancel (Nat.ModEq.refl _) ht)).eq_of_lt_of_lt
        (mem_range.mp hi) (mem_range.mp hj)
  exact sum_nbij g hmap hinj (surjOn_of_injOn_of_card_le g hmap hinj le_rfl)
    (fun _ _ => rfl)

private lemma sum_local_products (s : Finset ℕ) (hs : ∀ p ∈ s, Nat.Prime p)
    (f : ℕ → ℕ → ℝ) :
    ∑ n ∈ range (∏ p ∈ s, p), ∏ p ∈ s, f p (n%p) =
      ∏ p ∈ s, ∑ n ∈ range p, f p n := by
  induction s using Finset.induction_on with
  | empty => simp
  | @insert p s hnot ih =>
    have hp := hs p (mem_insert_self ..)
    have hs' : ∀ q ∈ s, Nat.Prime q := fun q h => hs q (mem_insert_of_mem h)
    let D := ∏ q ∈ s, q
    have hD : p.Coprime D := by
      refine Nat.coprime_prod_right_iff.mpr fun q hq =>
        hp.coprime_iff_not_dvd.mpr ?_
      exact fun h => hnot (((Nat.prime_dvd_prime_iff_eq hp (hs' q hq)).mp h).symm ▸ hq)
    rw [prod_insert hnot,prod_insert hnot, mul_comm p,split_blocks,sum_comm]
    rw [← ih hs',mul_sum]
    apply sum_congr rfl
    intro i _
    have hmod (j : ℕ) (q : ℕ) (hq : q ∈ s) : (i+D*j)%q = i%q := by
      have hd : q ∣ D*j := dvd_mul_of_dvd_left (dvd_prod_of_mem (fun x : ℕ => x) hq) _
      rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd hd,add_zero,Nat.mod_mod]
    rw [← full_period hp.pos hD (f p) i,sum_mul]
    apply sum_congr rfl
    intro j _
    rw [prod_insert hnot]
    exact congrArg (_ * ·) (prod_congr rfl (fun q hq => congrArg (f q) (hmod j q hq)))

/-- Fraction of classes forbidden at one prime. -/
private def rate (b : ℕ → Finset ℕ) (p : ℕ) : ℝ := ((b p).card:ℝ) / p

private def weight (b : ℕ → Finset ℕ) (d : ℕ) : ℝ :=
  ∏ p ∈ d.primeFactors, rate b p

private lemma weight_nonneg (b : ℕ → Finset ℕ) (d : ℕ) : 0 ≤ weight b d :=
  prod_nonneg fun _ _ => div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _)

private def chi (b : ℕ → Finset ℕ) (p n : ℕ) : ℝ :=
  rate b p - if n ∈ b p then 1 else 0

private lemma rate_mul (b : ℕ → Finset ℕ) {p : ℕ} (hp : p.Prime) :
    (p:ℝ) * rate b p = (b p).card := by
  have h : 0 < (p:ℝ) := by exact_mod_cast hp.pos
  rw [rate,mul_comm,div_mul_cancel₀ _ h.ne']

private lemma chi_zero {p : ℕ} (hp : p.Prime) (b : ℕ → Finset ℕ) (hb : b p ⊆ range p) :
    ∑ n ∈ range p, chi b p n = 0 := by
  simp only [chi,sum_sub_distrib,sum_ite_mem,inter_eq_right.mpr hb,sum_const,card_range,
    nsmul_eq_mul,mul_one,rate_mul b hp,sub_self]

private lemma chi_sq {p : ℕ} (hp : p.Prime) (b : ℕ → Finset ℕ) (hb : b p ⊆ range p) :
    ∑ n ∈ range p, chi b p n * chi b p n ≤ (p:ℝ) * rate b p := by
  have he (n : ℕ) : chi b p n * chi b p n =
      (rate b p)^2 + if n ∈ b p then 1 - 2*rate b p else 0 := by
    unfold chi
    split <;> ring
  simp only [he,sum_add_distrib,sum_ite_mem,inter_eq_right.mpr hb,sum_const,card_range,
    nsmul_eq_mul]
  rw [← rate_mul b hp]
  linarith only [show 0 ≤ (p:ℝ)*(rate b p)^2 from mul_nonneg (by positivity) (sq_nonneg _)]

private lemma chi_abs {p : ℕ} (hp : p.Prime) (b : ℕ → Finset ℕ)
    (hb : b p ⊆ range p) (i : ℕ) : |chi b p i| ≤ 1 := by
  have h : 0 < (p:ℝ) := by exact_mod_cast hp.pos
  have hc : (b p).card ≤ p := (card_le_card hb).trans_eq (card_range _)
  have hlo : 0 ≤ rate b p := by unfold rate; positivity
  have hhi : rate b p ≤ 1 := (div_le_one h).mpr (by exact_mod_cast hc)
  rw [abs_le]
  unfold chi
  split <;> constructor <;> linarith

private def kernelW (b : ℕ → Finset ℕ) (d n : ℕ) : ℝ :=
  ∏ p ∈ d.primeFactors, chi b p (n%p)

private lemma kernel_abs (b : ℕ → Finset ℕ) (hb : ∀ p : ℕ, p.Prime → b p ⊆ range p)
    (d n : ℕ) : |kernelW b d n| ≤ 1 := by
  rw [kernelW,abs_prod]
  calc
    _ ≤ ∏ _ ∈ d.primeFactors, (1:ℝ) := prod_le_prod₀ (fun _ _ => abs_nonneg _) fun p h =>
      chi_abs (Nat.prime_of_mem_primeFactors h) b (hb p (Nat.prime_of_mem_primeFactors h)) _
    _ = _ := by simp

private def per (d e : ℕ) := ∏ p ∈ d.primeFactors ∪ e.primeFactors, p

private lemma period_bounds {d e : ℕ} (hd : Squarefree d) (he : Squarefree e) :
    0 < per d e ∧ per d e ≤ d*e := by
  have hh : 0 < d*e := Nat.mul_pos (Nat.pos_of_ne_zero hd.ne_zero) (Nat.pos_of_ne_zero he.ne_zero)
  have hv : per d e ∣ d*e := by
    rw [per,← Nat.primeFactors_mul hd.ne_zero he.ne_zero]
    exact Nat.prod_primeFactors_dvd _
  exact ⟨Nat.pos_of_dvd_of_pos hv hh,Nat.le_of_dvd hh hv⟩

private lemma sum_diagonal (b : ℕ → Finset ℕ) (hbset : ∀ p : ℕ, p.Prime → b p ⊆ range p) {d : ℕ} (_hd : Squarefree d) :
    ∑ n ∈ range (per d d), kernelW b d n * kernelW b d n ≤
      (per d d:ℝ) * weight b d := by
  have hp (p : ℕ) (h : p ∈ d.primeFactors) := Nat.prime_of_mem_primeFactors h
  rw [per,union_idempotent]
  simp only [kernelW,← prod_mul_distrib]
  rw [sum_local_products _ hp (fun p n => chi b p n * chi b p n)]
  calc
    _ ≤ ∏ p ∈ d.primeFactors, (p:ℝ)*rate b p := by
      apply prod_le_prod₀
      · exact fun _ _ => sum_nonneg fun _ _ => mul_self_nonneg _
      · intro p h
        exact chi_sq (hp p h) b (hbset p (hp p h))
    _ = _ := by
      rw [prod_mul_distrib,← Nat.cast_prod]; rfl

private lemma sum_off_diagonal (b : ℕ → Finset ℕ) (hbset : ∀ p : ℕ, p.Prime → b p ⊆ range p) {d e : ℕ}
    (hd : Squarefree d) (he : Squarefree e) (hne : d ≠ e) :
    ∑ n ∈ range (per d e), kernelW b d n * kernelW b e n = 0 := by
  let S := d.primeFactors ∪ e.primeFactors
  let f (p i : ℕ) := (if p ∈ d.primeFactors then chi b p i else 1) *
    (if p ∈ e.primeFactors then chi b p i else 1)
  have hs (p : ℕ) (h : p ∈ S) : Nat.Prime p :=
    (mem_union.mp h).elim Nat.prime_of_mem_primeFactors Nat.prime_of_mem_primeFactors
  have hker (n : ℕ) : kernelW b d n * kernelW b e n = ∏ p ∈ S, f p (n%p) := by
    simp only [f,prod_mul_distrib,prod_ite_mem]
    rw [inter_eq_right.mpr (show d.primeFactors ⊆ S from subset_union_left),
        inter_eq_right.mpr (show e.primeFactors ⊆ S from subset_union_right)]
    rfl
  simp_rw [hker]
  rw [per,sum_local_products _ hs f]
  by_contra! ht
  apply hne
  have heq : d.primeFactors = e.primeFactors := by
    ext p
    constructor
    · intro h
      by_contra hn
      apply ht
      apply prod_eq_zero (mem_union_left _ h)
      simpa only [f,ite_eq_left h,ite_eq_right hn,mul_one,one_mul] using chi_zero (Nat.prime_of_mem_primeFactors h) b (hbset p (Nat.prime_of_mem_primeFactors h))
    · intro h
      by_contra hn
      apply ht
      apply prod_eq_zero (mem_union_right _ h)
      simpa only [f,ite_eq_left h,ite_eq_right hn,mul_one,one_mul] using chi_zero (Nat.prime_of_mem_primeFactors h) b (hbset p (Nat.prime_of_mem_primeFactors h))
  exact (Nat.prod_primeFactors_of_squarefree hd).symm.trans
    (by rw [heq,Nat.prod_primeFactors_of_squarefree he])


private lemma remainder_period (L N : ℕ) (hL : 0 < L) (f : ℕ → ℝ)
    (U V : ℝ) (hU : 0 ≤ U) (hV : 0 ≤ V)
    (hs : ∑ i ∈ range L, f i ≤ L * U)
    (hper : ∀ i j, f (i+L*j) = f i) (hub : ∀ i, f i ≤ V) :
    ∑ i ∈ range N, f i ≤ N*U + L*V := by
  have hh : ∑ i ∈ range (L*(N/L)), f i ≤ (N:ℝ)*U := by
    rw [split_blocks]
    simp only [hper,sum_const,card_range,nsmul_eq_mul]
    calc
      _ ≤ (↑(N/L):ℝ)*(L*U) := mul_le_mul_of_nonneg_left hs (by positivity)
      _ = (↑(L*(N/L)):ℝ)*U := by push_cast; ring
      _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast Nat.mul_div_le N L) hU
  rw [← Nat.div_add_mod N L, sum_range_add]
  rw [Nat.div_add_mod]
  apply add_le_add hh
  calc
    _ ≤ ∑ _ ∈ range (N%L), V := sum_le_sum fun _ _ => hub _
    _ = (↑(N%L):ℝ)*V := by simp
    _ ≤ _ := mul_le_mul_of_nonneg_right (by exact_mod_cast (Nat.mod_lt N hL).le) hV

private lemma corr_upper (b : ℕ → Finset ℕ) (hbset : ∀ p : ℕ, p.Prime → b p ⊆ range p) (X : ℕ) {d e : ℕ}
    (hd : Squarefree d) (he : Squarefree e) :
    ∑ n ∈ range X, kernelW b d n * kernelW b e n ≤
      (if d=e then (X:ℝ)*weight b d else 0) + d*e := by
  have hb := period_bounds hd he
  have hmod (k : ℕ) (hk : k.primeFactors ⊆ d.primeFactors ∪ e.primeFactors) (i j : ℕ) :
      kernelW b k (i + per d e * j) = kernelW b k i := by
    apply prod_congr rfl
    intro p hp
    have hpd : p ∣ per d e*j := dvd_mul_of_dvd_left
      (dvd_prod_of_mem (fun x : ℕ => x) (hk hp)) _
    rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd hpd,add_zero,Nat.mod_mod]
  refine le_trans (remainder_period (per d e) X hb.1
    (fun n => kernelW b d n * kernelW b e n) (if d=e then weight b d else 0) 1
    (by split; exact weight_nonneg b d; exact le_rfl) (by positivity) ?_ ?_ ?_) ?_
  · split
    · subst e
      exact sum_diagonal b hbset hd
    · rename_i hn
      rw [sum_off_diagonal b hbset hd he hn,mul_zero]
  · intro i j
    rw [hmod d subset_union_left,hmod e subset_union_right]
  · intro i
    apply (le_abs_self _).trans
    rw [abs_mul]
    exact (mul_le_mul (kernel_abs b hbset d i) (kernel_abs b hbset e i)
      (abs_nonneg _) zero_le_one).trans_eq (one_mul 1)
  · rw [mul_one,mul_ite,mul_zero]
    exact add_le_add le_rfl (by exact_mod_cast hb.2)

def sqset (Y : ℕ) : Finset ℕ :=
  (Icc 1 Y).filter Squarefree

/-- The squarefree harmonic sum appearing in the sieve bound. -/
def sieveMass (Y : ℕ) : ℝ := ∑ d ∈ sqset Y, (1:ℝ)/d

private lemma mass_ge_one {Y : ℕ} (hY : 1 ≤ Y) : 1 ≤ sieveMass Y := by
  have hm : 1 ∈ sqset Y := mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl,hY⟩,squarefree_one⟩
  simpa only [Nat.cast_one,div_one,sieveMass] using
    (single_le_sum (f:=fun d : ℕ => (1:ℝ)/d) (fun _ _ => by positivity) hm)

/-- Truncated sum of products of forbidden fractions. Empty sets omit a prime. -/
def residueMass (b : ℕ → Finset ℕ) (Y : ℕ) : ℝ :=
  ∑ d ∈ sqset Y, ∏ p ∈ d.primeFactors, ((b p).card:ℝ) / p

private lemma residueMass_ge_one (b : ℕ → Finset ℕ) {Y : ℕ} (hY : 1 ≤ Y) :
    1 ≤ residueMass b Y := by
  have hm : 1 ∈ sqset Y := mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl,hY⟩,squarefree_one⟩
  have h := single_le_sum (f:=weight b) (fun d _ => weight_nonneg b d) hm
  rw [show weight b 1 = 1 by simp [weight]] at h
  exact h

private def detector (b : ℕ → Finset ℕ) (Y n : ℕ) : ℝ :=
  ∑ d ∈ sqset Y, kernelW b d n

private lemma energy_bound (b : ℕ → Finset ℕ) (hbset : ∀ p : ℕ, p.Prime → b p ⊆ range p) (X Y : ℕ) :
    ∑ n ∈ range X, (detector b Y n)^2 ≤ X*residueMass b Y + (Y:ℝ)^4 := by
  let S := sqset Y
  have hcard : (S.card:ℝ) ≤ Y := by
    exact_mod_cast (show S.card ≤ Y from
      (card_le_card (filter_subset _ _)).trans (by rw [Nat.card_Icc]; omega))
  have hmem (d : ℕ) (hd : d ∈ S) : Squarefree d ∧ (d:ℝ) ≤ Y :=
    ⟨(mem_filter.mp hd).2,by exact_mod_cast (mem_Icc.mp (mem_filter.mp hd).1).2⟩
  have ht (n : ℕ) : (detector b Y n)^2 =
      ∑ d ∈ S, ∑ e ∈ S, kernelW b d n * kernelW b e n := by
    simp only [sq,detector,S,sum_mul,mul_sum]
    rw [sum_comm]
  simp_rw [ht]
  rw [sum_comm]
  calc
    _ ≤ ∑ d ∈ S, ((X:ℝ)*weight b d+(Y:ℝ)^3) := by
      apply sum_le_sum
      intro d hd
      rw [sum_comm]
      calc
        _ ≤ ∑ e ∈ S, ((if d=e then (X:ℝ)*weight b d else 0) + (Y:ℝ)^2) := by
          apply sum_le_sum
          intro e he
          refine (corr_upper b hbset X (hmem d hd).1 (hmem e he).1).trans ?_
          rw [sq]
          exact add_le_add le_rfl
            (mul_le_mul (hmem d hd).2 (hmem e he).2 (by positivity) (by positivity))
        _ = (X:ℝ)*weight b d + S.card*(Y:ℝ)^2 := by simp [sum_add_distrib,hd]
        _ ≤ _ := by
          rw [pow_succ' (Y:ℝ) 2]
          exact add_le_add le_rfl (mul_le_mul_of_nonneg_right hcard (by positivity))
    _ = (X:ℝ)*residueMass b Y + S.card*(Y:ℝ)^3 := by
      rw [sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul]
      rfl
    _ ≤ _ := by
      rw [pow_succ' (Y:ℝ) 3]
      exact add_le_add le_rfl (mul_le_mul_of_nonneg_right hcard (by positivity))

/-- Arbitrary sets of missing residues. Only prime moduli through Y
are tested. The detector bound is independent of the number of classes. -/
theorem missing_sets {X Y : ℕ} (hY : 1 ≤ Y) (T : Finset ℕ)
    (ht : T ⊆ range X) (b : ℕ → Finset ℕ) (hb : ∀ p : ℕ, p.Prime → b p ⊆ range p)
    (h : ∀ n ∈ T, ∀ p : ℕ, p.Prime → p ≤ Y → n%p ∉ b p) :
    (T.card:ℝ) * residueMass b Y ≤ X + (Y:ℝ)^4 := by
  have he (n : ℕ) (hn : n ∈ T) : detector b Y n = residueMass b Y := by
    apply sum_congr rfl
    intro d hd
    have hu := mem_Icc.mp (mem_filter.mp hd).1
    apply prod_congr rfl
    intro p hp
    have hp' := Nat.mem_primeFactors.mp hp
    have hl := (Nat.le_of_dvd hu.1 hp'.2.1).trans hu.2
    simp [chi,rate,h n hn p hp'.1 hl]
  have hl := residueMass_ge_one b hY
  apply le_of_mul_le_mul_right _ (by linarith : 0 < residueMass b Y)
  calc
    _ = ∑ _ ∈ T, (residueMass b Y)^2 := by simp [sq,mul_assoc]
    _ = ∑ n ∈ T, (detector b Y n)^2 := sum_congr rfl fun n hn => by rw [he n hn]
    _ ≤ ∑ n ∈ range X, (detector b Y n)^2 :=
      sum_le_sum_of_subset_of_nonneg ht (fun _ _ _ => sq_nonneg _)
    _ ≤ _ := energy_bound b hb X Y
    _ ≤ _ := by
      rw [add_mul]
      exact add_le_add le_rfl (le_mul_of_one_le_right (by positivity) hl)

#print residueMass
#print missing_sets
#print axioms missing_sets

/-- A sieve on a progression. The length bound concerns the parameters.
Only primes coprime to the common difference may carry exclusions. -/
theorem progression_missing_sets {X Y : ℕ} (hY : 1 ≤ Y) (a D : ℕ) (T : Finset ℕ)
    (ht : T ⊆ range X) (b : ℕ → Finset ℕ)
    (hb : ∀ p : ℕ, p.Prime → b p ⊆ range p)
    (hc : ∀ p : ℕ, p.Prime → ¬p.Coprime D → b p = ∅)
    (h : ∀ j ∈ T, ∀ p : ℕ, p.Prime → p ≤ Y → (a+D*j)%p ∉ b p) :
    (T.card:ℝ) * residueMass b Y ≤ X + (Y:ℝ)^4 := by
  classical
  let c := fun p : ℕ => (range p).filter (fun j => (a+D*j)%p ∈ b p)
  have count (p : ℕ) (hp : p.Prime) : ((c p).card:ℝ) = (b p).card := by
    by_cases hd : p.Coprime D
    · have he := full_period hp.pos hd (fun j => if j ∈ b p then (1:ℝ) else 0) a
      have hf : (range p).filter (fun j => j ∈ b p) = b p := by
        ext j
        rw [mem_filter]
        exact ⟨fun hj => hj.2, fun hj => ⟨hb p hp hj, hj⟩⟩
      simpa only [← sum_filter, sum_const, nsmul_eq_mul, mul_one, hf, c] using he
    · simp [c,hc p hp hd]
  have hm : residueMass b Y = residueMass c Y := by
    unfold residueMass
    apply sum_congr rfl
    intro d _
    apply prod_congr rfl
    intro p hp
    rw [count p (Nat.mem_primeFactors.mp hp).1]
  rw [hm]
  apply missing_sets hY T ht c (fun _ _ => filter_subset _ _)
  intro j hj p hp hle hjp
  have he : a+D*(j%p) ≡ a+D*j [MOD p] :=
    (Nat.ModEq.refl a).add ((Nat.mod_modEq j p).mul_left D)
  apply h j hj p hp hle
  rw [← show (a+D*(j%p))%p = (a+D*j)%p from he]
  exact (mem_filter.mp hjp).2

#print progression_missing_sets
#print axioms progression_missing_sets

/-- The input is an arbitrary interval subset with one prescribed
missing residue at each prime through Y. -/
theorem missing_residues {X Y : ℕ} (hY : 1 ≤ Y) (T : Finset ℕ)
    (ht : T ⊆ range X) (b : ℕ → ℕ)
    (h : ∀ n ∈ T, ∀ p : ℕ, p.Prime → p ≤ Y → n%p ≠ b p%p) :
    (T.card:ℝ) * sieveMass Y ≤ X + (Y:ℝ)^4 := by
  let f := fun p : ℕ => ({b p%p} : Finset ℕ)
  have he : sieveMass Y = residueMass f Y := by
    apply sum_congr rfl
    intro d hd
    simp only [f,card_singleton,Nat.cast_one,prod_div_distrib,prod_const_one]
    rw [← Nat.cast_prod,Nat.prod_primeFactors_of_squarefree (mem_filter.mp hd).2]
  rw [he]
  apply missing_sets hY T ht f
  · intro p hp
    exact singleton_subset_iff.mpr (mem_range.mpr (Nat.mod_lt _ hp.pos))
  · intro n hn p hp hl
    simpa only [f,mem_singleton] using h n hn p hp hl

#print sqset
#print sieveMass
#print missing_residues
#print axioms missing_residues


private lemma squares_bound (Y : ℕ) :
    ∑ i ∈ Icc 1 Y, (1:ℝ)/(i:ℝ)^2 ≤ 2 := by
  have h (n : ℕ) : (∑ i ∈ Icc 1 n, (1:ℝ)/(i:ℝ)^2) + 1/(n:ℝ) ≤ 2 := by
    induction n with
    | zero => simp
    | succ n ih =>
      rw [sum_Icc_succ_top (by omega)]
      by_cases hz : n=0
      · subst n; norm_num
      have hn : 0 < (n:ℝ) := by positivity
      have hlt : 1/(↑(n+1):ℝ)^2 + 1/(↑(n+1):ℝ) ≤ 1/(n:ℝ) := by
        push_cast
        field_simp
        nlinarith
      linarith
  exact (le_add_of_nonneg_right (by positivity : 0 ≤ 1/(Y:ℝ))).trans (h Y)

theorem sieveMass_lower (Y : ℕ) : Real.log (↑(Y+1):ℝ) ≤ 2*sieveMass Y := by
  classical
  have hs (n : ℕ) : ∃ v : ℕ × ℕ, 0 < n →
      0 < v.1 ∧ 0 < v.2 ∧ v.2^2*v.1=n ∧ Squarefree v.1 := by
    by_cases hn : 0 < n
    · obtain ⟨a,b,ha,hb,he,hf⟩ := Nat.sq_mul_squarefree_of_pos hn
      exact ⟨(a,b),fun _ => ⟨ha,hb,he,hf⟩⟩
    · exact ⟨(0,0),fun h => (hn h).elim⟩
  choose f hf using hs
  let g (v : ℕ × ℕ) := (1:ℝ)/(v.1:ℝ)*(1/(v.2:ℝ)^2)
  have hH : (harmonic Y : ℝ) = ∑ n ∈ Icc 1 Y, (1:ℝ)/n := by
    simp [harmonic_eq_sum_Icc, Rat.cast_sum, Rat.cast_inv, Rat.cast_natCast]
  refine (log_add_one_le_harmonic Y).trans ?_
  rw [hH]
  calc
    _ ≤ ∑ v ∈ sqset Y ×ˢ Icc 1 Y, g v := by
      apply sum_le_sum_of_injOn f
      · intro i hi j hj he
        have h1 := (hf i (mem_Icc.mp hi).1).2.2.1
        have h2 := (hf j (mem_Icc.mp hj).1).2.2.1
        rw [he] at h1
        exact h1.symm.trans h2
      · intro v hv
        obtain ⟨n,hn,rfl⟩ := mem_image.mp hv
        obtain ⟨ha,hb,he,hf'⟩ := hf n (mem_Icc.mp hn).1
        have ht := he.le.trans (mem_Icc.mp hn).2
        have h1 := (Nat.le_mul_of_pos_left _ (Nat.pow_pos hb)).trans ht
        have h2 := (Nat.le_self_pow (by decide : 2≠0) (f n).2).trans
          ((Nat.le_mul_of_pos_right _ ha).trans ht)
        exact mem_product.mpr
          ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨ha,h1⟩,hf'⟩,mem_Icc.mpr ⟨hb,h2⟩⟩
      · intro i hi
        have he := (hf i (mem_Icc.mp hi).1).2.2.1
        unfold g
        conv_lhs => rw [← he]
        push_cast
        rw [div_mul_div_comm,one_mul,mul_comm ((f i).1:ℝ)]
      · intros
        unfold g
        positivity
    _ = (∑ n ∈ Icc 1 Y, (1:ℝ)/(n:ℝ)^2) * sieveMass Y := by
      rw [sum_product,mul_comm]
      simp only [g,← mul_sum,← sum_mul,sieveMass]
    _ ≤ _ := mul_le_mul_of_nonneg_right (squares_bound Y)
      (sum_nonneg (fun _ _ => by positivity))

#print sieveMass_lower
#print axioms sieveMass_lower


/-- A necessary condition for a jump to a prime power. The chain of
divisor values and the predecessor coprimality conditions in H3 also
suffice, even when the power and jump conditions are removed. -/
def primeOverlap (n : ℕ) : Prop :=
  2 ≤ n ∧ ∀ p : ℕ, p.Prime → p ∣ n →
    Nat.Coprime (a p) (a (n-1)) ∧
    ∀ q : ℕ, q.Prime → q ∣ n → ¬Nat.Coprime (a p) (a q)

private lemma overlap_of_chain {n : ℕ} (hn : 2 ≤ n)
    (hchain : ∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d)
    (hcop : ∀ p : ℕ, p.Prime → p ∣ n → Nat.Coprime (a p) (a (n-1))) :
    primeOverlap n := by
  refine ⟨hn,fun p hp hd => ⟨hcop p hp hd,?_⟩⟩
  intro q hq he hc
  rcases hchain p q hd he with h|h
  · exact (above_one hp.one_lt).ne' (hc.eq_one_of_dvd h)
  · exact (above_one hq.one_lt).ne' (hc.symm.eq_one_of_dvd h)

theorem overlap_of_power_jump {n : ℕ} (hn : 2 ≤ n)
    (hj : a n = a (n-1)+1) (ha : IsPrimePow (a n)) :
    primeOverlap n := by
  obtain ⟨r,t,hr,_,ht⟩ := (isPrimePow_nat_iff _).mp ha
  apply overlap_of_chain hn
  · intro d e hd he
    have hd' := term_dvd hd
    have he' := term_dvd he
    rw [← ht] at hd' he'
    obtain ⟨u,_,hu⟩ := (Nat.dvd_prime_pow hr).mp hd'
    obtain ⟨v,_,hv⟩ := (Nat.dvd_prime_pow hr).mp he'
    rw [hu,hv]
    exact (le_total u v).imp (pow_dvd_pow r) (pow_dvd_pow r)
  · intro p _ hd
    exact (show Nat.Coprime (a n) (a (n-1)) by rw [hj]; simp).of_dvd_left (term_dvd hd)

theorem overlap_of_h3_conditions {n : ℕ} (hn : 26 ≤ n) (hm : ¬IsPrimePow n)
    (hchain : ∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d)
    (hcop : ∀ d : ℕ, d < n → d ∣ n → Nat.Coprime (a d) (a (n-1))) :
    primeOverlap n := by
  apply overlap_of_chain (by omega) hchain
  intro p hp hd
  have hne : p ≠ n := by
    rintro rfl
    exact hm hp.isPrimePow
  exact hcop p (lt_of_le_of_ne (Nat.le_of_dvd (by omega) hd) hne) hd

/-- For a fixed prime p dividing the index, the cofactor misses a
prescribed class modulo every other prime. -/
theorem overlap_missing {p q : ℕ} (hp : p.Prime) (hq : q.Prime) (hne : p ≠ q) :
    ∃ b : ℕ, ∀ n, primeOverlap n → p ∣ n → (n/p)%q ≠ b%q := by
  by_cases hc : Nat.Coprime (a p) (a q)
  · refine ⟨0,?_⟩
    intro n hn hd he
    have hv : q ∣ n/p := Nat.modEq_zero_iff_dvd.mp he
    exact (hn.2 p hp hd).2 q hq (hv.trans (Nat.div_dvd_of_dvd hd)) hc
  · obtain ⟨b,_,hb⟩ := Nat.exists_mul_mod_eq_one_of_coprime
      ((Nat.coprime_primes hp hq).mpr hne) hq.one_lt
    refine ⟨b,?_⟩
    intro n hn hd he
    have hm : p*(n/p) ≡ p*b [MOD q] := Nat.ModEq.mul_left p he
    rw [Nat.mul_div_cancel' hd] at hm
    have hmod : 1 ≡ n [MOD q] := by
      rw [Nat.ModEq,Nat.mod_eq_of_lt hq.one_lt,← hb]
      exact hm.symm
    have h1 := hn.1
    have ht : q ∣ n-1 := (Nat.modEq_iff_dvd' (by omega : 1 ≤ n)).mp hmod
    exact hc ((hn.2 p hp hd).1.of_dvd_right (term_dvd ht))

private lemma overlap_at_prime {X Y p : ℕ} (hY : 1 ≤ Y) (hp : p.Prime)
    (T : Finset ℕ) (ht : ∀ n ∈ T, n < X ∧ primeOverlap n ∧ p ∣ n) :
    (T.card:ℝ)*sieveMass Y ≤ 2*((X:ℝ)/p+1+(Y:ℝ)^4) := by
  classical
  let f := fun n : ℕ => n/p
  let U := T.image f
  have hinj : Set.InjOn f ↑T := by
    intro m hm n hn he
    have he' : m/p=n/p := he
    exact (Nat.mul_div_cancel' (ht m hm).2.2).symm.trans
      (by rw [he',Nat.mul_div_cancel' (ht n hn).2.2])
  have hU : U ⊆ range (X/p+1) := by
    intro m h
    obtain ⟨n,hn,rfl⟩ := mem_image.mp h
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (ht n hn).1.le))
  have hq (q : ℕ) : ∃ r : ℕ, q.Prime → q ≠ p → ∀ m ∈ U, m%q ≠ r%q := by
    by_cases h : q.Prime ∧ q ≠ p
    · obtain ⟨r,hr⟩ := overlap_missing hp h.1 (Ne.symm h.2)
      refine ⟨r,fun _ _ m hm => ?_⟩
      obtain ⟨n,hn,rfl⟩ := mem_image.mp hm
      exact hr n (ht n hn).2.1 (ht n hn).2.2
    · exact ⟨0,fun h1 h2 => (h ⟨h1,h2⟩).elim⟩
  choose r hr using hq
  let V := fun t : ℕ => U.filter (fun m => m%p ≠ t%p)
  have bound (t : ℕ) : ((V t).card:ℝ)*sieveMass Y ≤ (X:ℝ)/p+1+(Y:ℝ)^4 := by
    let b := fun q => if q=p then t else r q
    have hm : ∀ m ∈ V t, ∀ q : ℕ, q.Prime → q ≤ Y → m%q ≠ b q%q := by
      intro m h q hq _
      obtain ⟨hu,hv⟩ := mem_filter.mp h
      unfold b
      split
      · subst q; exact hv
      · rename_i hn; exact hr q hq hn m hu
    refine (missing_residues (X:=X/p+1) hY (V t) ((filter_subset _ _).trans hU) b hm).trans ?_
    rw [Nat.cast_add,Nat.cast_one]
    exact add_le_add (add_le_add Nat.cast_div_le le_rfl) le_rfl
  have sub : U ⊆ V 0 ∪ V 1 := by
    intro m hm
    by_cases h : m%p=0
    · exact mem_union_right _ (mem_filter.mpr ⟨hm,by rw [h,Nat.mod_eq_of_lt hp.one_lt]; decide⟩)
    · exact mem_union_left _ (mem_filter.mpr ⟨hm,by rw [Nat.zero_mod]; exact h⟩)
  have hc := (card_le_card sub).trans (card_union_le _ _)
  rw [show U.card=T.card from card_image_of_injOn hinj] at hc
  have hc' : (T.card:ℝ) ≤ (V 0).card + ((V 1).card:ℝ) := by exact_mod_cast hc
  refine (mul_le_mul_of_nonneg_right hc' ((by norm_num : (0:ℝ) ≤ 1).trans (mass_ge_one hY))).trans ?_
  rw [add_mul,two_mul]
  exact add_le_add (bound 0) (bound 1)

#print primeOverlap
#print overlap_of_power_jump
#print axioms overlap_of_power_jump
#print overlap_of_h3_conditions
#print axioms overlap_of_h3_conditions
#print overlap_missing
#print axioms overlap_missing


def littlePrimes (Y : ℕ) := (Icc 1 Y).filter Nat.Prime

/-- Reciprocals of all primes up to and including Y. -/
def primeMass (Y : ℕ) : ℝ := ∑ p ∈ littlePrimes Y, (1:ℝ)/p


/-- Sieve only the overlap predicate. No numerical hypothesis enters. -/
theorem overlap_sieve {X Y : ℕ} (hY : 1 ≤ Y) (T : Finset ℕ)
    (ht : T ⊆ range X) (hc : ∀ n ∈ T, primeOverlap n) :
    (T.card:ℝ)*Real.log (↑(Y+1):ℝ) ≤
      2*((X:ℝ)+(Y:ℝ)^4 + 2*((X:ℝ)*primeMass Y+Y*(1+(Y:ℝ)^4))) := by
  classical
  let P := littlePrimes Y
  let S := T.filter (fun n => ∀ p ∈ P, ¬p ∣ n)
  let U := fun p : ℕ => T.filter (p ∣ ·)
  have hsub : T ⊆ S ∪ P.biUnion U := by
    intro n hn
    by_cases h : ∀ p ∈ P, ¬ p ∣ n
    · exact mem_union_left _ (mem_filter.mpr ⟨hn,h⟩)
    · push Not at h
      obtain ⟨p,hp,hd⟩ := h
      exact mem_union_right _ (mem_biUnion.mpr ⟨p,hp,mem_filter.mpr ⟨hn,hd⟩⟩)
  have hsum : (T.card:ℝ) ≤ S.card + ∑ p ∈ P, ((U p).card:ℝ) := by
    have h := (card_le_card hsub).trans
      ((card_union_le _ _).trans (Nat.add_le_add_left card_biUnion_le _))
    exact_mod_cast h
  have hrough : (S.card:ℝ)*sieveMass Y ≤ X+(Y:ℝ)^4 := by
    apply missing_residues hY S ((filter_subset _ _).trans ht) (fun _ => 0)
    intro n hn p hp hb he
    exact (mem_filter.mp hn).2 p (mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,hb⟩,hp⟩)
      (Nat.modEq_zero_iff_dvd.mp he)
  have hcard : (P.card:ℝ) ≤ Y := by
    exact_mod_cast (show P.card ≤ Y from
      (card_le_card (filter_subset _ _)).trans (by rw [Nat.card_Icc]; omega))
  have hrest : (∑ p ∈ P, ((U p).card:ℝ))*sieveMass Y ≤
      2*((X:ℝ)*primeMass Y+Y*(1+(Y:ℝ)^4)) := by
    rw [sum_mul]
    calc
      _ ≤ ∑ p ∈ P, 2*((X:ℝ)*(1/p)+(1+(Y:ℝ)^4)) := by
        apply sum_le_sum
        intro p hp
        rw [mul_one_div,← add_assoc]
        apply overlap_at_prime hY (mem_filter.mp hp).2
        intro n hn
        obtain ⟨hn,hd⟩ := mem_filter.mp hn
        exact ⟨mem_range.mp (ht hn),hc n hn,hd⟩
      _ = 2*((X:ℝ)*primeMass Y+P.card*(1+(Y:ℝ)^4)) := by
        rw [← mul_sum,sum_add_distrib,← mul_sum,sum_const,nsmul_eq_mul]
        rfl
      _ ≤ _ := by gcongr
  have hm := mul_le_mul_of_nonneg_right hsum
    ((by norm_num : (0:ℝ) ≤ 1).trans (mass_ge_one hY))
  rw [add_mul] at hm
  have hl := mul_le_mul_of_nonneg_left (sieveMass_lower Y) (Nat.cast_nonneg (α:=ℝ) T.card)
  linarith only [hl,hm,hrough,hrest]

open scoped Classical in
theorem jump_power_sieve {X Y : ℕ} (hY : 1 ≤ Y) :
    (((range X).filter fun n : ℕ =>
      2 ≤ n ∧ a n = a (n-1)+1 ∧ IsPrimePow (a n)).card : ℝ)*Real.log (↑(Y+1):ℝ) ≤
      2*((X:ℝ)+(Y:ℝ)^4 + 2*((X:ℝ)*primeMass Y+Y*(1+(Y:ℝ)^4))) := by
  apply overlap_sieve hY _ (filter_subset _ _)
  intro n hn
  obtain ⟨_,hl,hj,ha⟩ := mem_filter.mp hn
  exact overlap_of_power_jump hl hj ha

#print littlePrimes
#print primeMass
#print overlap_sieve
#print axioms overlap_sieve
#print jump_power_sieve
#print axioms jump_power_sieve


private lemma sum_band {j : ℕ} (hj : 1 ≤ j) (T : Finset ℕ)
    (ht : ∀ p ∈ T, Nat.Prime p ∧ 2^j < p ∧ p ≤ 2^(j+1)) :
    ∑ p ∈ T, (1:ℝ)/p ≤ 4/(j:ℝ) := by
  have hlog : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hsub : T ⊆ Nat.primesLE (2^(j+1)) := by
    intro p hp
    exact Nat.mem_primesLE.mpr ⟨(ht p hp).2.2,(ht p hp).1⟩
  have hj' : 0 < (j:ℝ) := by exact_mod_cast hj
  have hz : 0 < (2:ℝ)^j := by positivity
  apply le_of_mul_le_mul_left _ (show 0 < (2:ℝ)^j * (j * Real.log 2) by positivity)
  rw [mul_sum]
  calc
    _ ≤ ∑ p ∈ T, Real.log p := by
      apply sum_le_sum
      intro p hp
      obtain ⟨hp,hlo,_⟩ := ht p hp
      have h : (2:ℝ)^j ≤ p := by exact_mod_cast hlo.le
      have hl := Real.log_le_log hz h
      rw [Real.log_pow] at hl
      rw [mul_one_div,div_le_iff₀ (hz.trans_le h),mul_comm (Real.log _)]
      exact mul_le_mul h hl (by positivity) (by positivity)
    _ ≤ ∑ p ∈ Nat.primesLE (2^(j+1)), Real.log p :=
      sum_le_sum_of_subset_of_nonneg hsub (fun p hp _ =>
        Real.log_nonneg (by exact_mod_cast (Nat.prime_of_mem_primesLE hp).one_lt.le))
    _ ≤ Real.log 4 * (↑(2^(j+1):ℕ):ℝ) := by
      rw [← Chebyshev.theta_eq_sum_primesLE_log]
      exact Chebyshev.theta_le_log4_mul_x (by positivity)
    _ = _ := by
      rw [show (4:ℝ) = 2^2 by norm_num,Real.log_pow]
      push_cast
      rw [pow_succ]
      field_simp

private lemma primeMass_bins (j : ℕ) :
    primeMass (2^(j+1)) ≤ 1 + 4*(harmonic j : ℝ) := by
  induction j with
  | zero =>
    have h : littlePrimes 2 = {2} := by
      ext p
      simp only [littlePrimes,mem_filter,mem_Icc,mem_singleton]
      exact ⟨fun h => le_antisymm h.1.2 h.2.two_le,by rintro rfl; decide⟩
    norm_num [primeMass,h,harmonic]
  | succ j ih =>
    let S := littlePrimes (2^(j+1))
    let T := littlePrimes (2^(j+1+1))
    have hs : S ⊆ T := by
      intro p hp
      obtain ⟨h,hp⟩ := mem_filter.mp hp
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,
        (mem_Icc.mp h).2.trans (Nat.pow_le_pow_right (by decide) (by omega))⟩,hp⟩
    have hband : ∀ p ∈ T \ S, Nat.Prime p ∧ 2^(j+1) < p ∧ p ≤ 2^(j+1+1) := by
      intro p hp
      obtain ⟨hp,hn⟩ := mem_sdiff.mp hp
      obtain ⟨h,hp⟩ := mem_filter.mp hp
      exact ⟨hp,lt_of_not_ge (fun hh => hn
        (mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,hh⟩,hp⟩)),(mem_Icc.mp h).2⟩
    have hsum := sum_band (by omega : 1 ≤ j+1) _ hband
    change (∑ p ∈ T, (1:ℝ)/p) ≤ _
    rw [← sum_sdiff hs]
    have hall := add_le_add hsum ih
    refine hall.trans (le_of_eq ?_)
    rw [harmonic_succ]
    push_cast
    ring

theorem primeMass_bound {Y : ℕ} (hY : 1 ≤ Y) :
    primeMass Y ≤ 9+4*Real.log (1+Real.log Y) := by
  let j := Nat.log 2 Y
  have hlog : 0 ≤ Real.log Y := Real.log_nonneg (by exact_mod_cast hY)
  have hu : Y ≤ 2^(j+1) := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) Y).le
  have hs : littlePrimes Y ⊆ littlePrimes (2^(j+1)) := by
    intro p hp
    obtain ⟨h,hp⟩ := mem_filter.mp hp
    exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,(mem_Icc.mp h).2.trans hu⟩,hp⟩
  have h : primeMass Y ≤ primeMass (2^(j+1)) :=
    sum_le_sum_of_subset_of_nonneg hs (fun _ _ _ => by positivity)
  refine (h.trans (primeMass_bins j)).trans ?_
  by_cases hj : j = 0
  · have := Real.log_nonneg (by linarith : 1 ≤ 1+Real.log Y)
    rw [hj]
    norm_num [harmonic]
    linarith
  have hl : (2:ℝ)^j ≤ Y := by exact_mod_cast Nat.pow_log_le_self 2 (by omega : Y ≠ 0)
  have hj' := Real.log_le_log (by positivity) hl
  rw [Real.log_pow] at hj'
  have h1 : (j:ℝ) ≤ 2*(1+Real.log Y) := by
    nlinarith [Real.log_two_gt_d9,Nat.cast_nonneg (α:=ℝ) j]
  have h2 := Real.log_le_log (by positivity) h1
  rw [Real.log_mul (by norm_num) (by positivity)] at h2
  linarith [harmonic_le_one_add_log j,Real.log_two_lt_d9]

#print primeMass_bound
#print axioms primeMass_bound


private lemma sieve_root {X : ℕ} (hX : 1 ≤ X) :
    ∃ Y : ℕ, 1 ≤ Y ∧ Y ≤ X ∧ (Y:ℝ)^5 ≤ X ∧ (Y:ℝ)^4 ≤ X ∧
      Real.log X ≤ 5*Real.log (↑(Y+1):ℝ) := by
  let T := (Icc 1 X).filter (fun y => y^5 ≤ X)
  have hs : T.Nonempty :=
    ⟨1,mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl,hX⟩,by simpa using hX⟩⟩
  let Y := T.max' hs
  obtain ⟨hm,hl⟩ := mem_filter.mp (show Y ∈ T from max'_mem T hs)
  obtain ⟨hY,hYX⟩ := mem_Icc.mp hm
  have hhi : X < (Y+1)^5 := by
    by_contra! hh
    have ht : Y+1 ≤ X := (Nat.le_self_pow (by decide : 5≠0) _).trans hh
    have ha : Y+1 ∈ T := mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega,ht⟩,hh⟩
    exact (Nat.lt_succ_self Y).not_ge (le_max' _ _ ha)
  have h4 := (Nat.pow_le_pow_right hY (by decide : 4 ≤ 5)).trans hl
  refine ⟨Y,hY,hYX,by exact_mod_cast hl,by exact_mod_cast h4,?_⟩
  have hh := Real.log_le_log (show (0:ℝ)<X by exact_mod_cast hX)
    (show (X:ℝ) ≤ (↑(Y+1):ℝ)^5 by exact_mod_cast hhi.le)
  rw [Real.log_pow] at hh
  norm_num at hh ⊢
  exact hh

/-- An upper bound on the number of indices in the overlap class,
including the full H3 hypotheses even when there is no jump. -/
theorem overlap_count {X : ℕ} (hX : 1 ≤ X) (T : Finset ℕ)
    (ht : T ⊆ range X) (hc : ∀ n ∈ T, primeOverlap n) :
    (T.card:ℝ)*Real.log X ≤ X*(240+80*Real.log (1+Real.log X)) := by
  obtain ⟨Y,hY,hYX,h5,h4,hl⟩ := sieve_root hX
  have hy : (Y:ℝ) ≤ X := by exact_mod_cast hYX
  have h1 := overlap_sieve hY T ht hc
  have h2 := Real.log_le_log (show (0:ℝ)<Y by exact_mod_cast hY) hy
  have h3 := Real.log_le_log (show 0 < 1+Real.log Y from
    add_pos_of_pos_of_nonneg one_pos (Real.log_nonneg (by exact_mod_cast hY)))
      (add_le_add le_rfl h2)
  have hp : primeMass Y ≤ 9+4*Real.log (1+Real.log X) := by
    linarith only [primeMass_bound hY,h3]
  have h6 := mul_le_mul_of_nonneg_left hp (Nat.cast_nonneg (α:=ℝ) X)
  have h7 := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α:=ℝ) T.card)
  linarith only [h7,h1,h6,hy,h4,h5]

open scoped Classical in
theorem jump_power_count (X : ℕ) (hX : 1 ≤ X) :
    (((range X).filter fun n : ℕ =>
      2 ≤ n ∧ a n = a (n-1)+1 ∧ IsPrimePow (a n)).card : ℝ)*Real.log X ≤
      X*(240+80*Real.log (1+Real.log X)) := by
  apply overlap_count hX _ (filter_subset _ _)
  intro n hn
  obtain ⟨_,hl,hj,ha⟩ := mem_filter.mp hn
  exact overlap_of_power_jump hl hj ha

open scoped Classical in
/-- Fixing a single base r removes the summation over a seed divisor. -/
theorem fixed_base_count (X r : ℕ) (hX : 1 ≤ X) (hr : r.Prime) :
    (((range X).filter fun n : ℕ =>
      2 ≤ n ∧ a n = a (n-1)+1 ∧ ∃ t : ℕ, a n = r^t).card : ℝ)*Real.log X ≤
      20*X := by
  classical
  let T := (range X).filter fun n : ℕ =>
    2 ≤ n ∧ a n = a (n-1)+1 ∧ ∃ t : ℕ, a n = r^t
  let b := fun p : ℕ => if r ∣ a p then 1 else 0
  have hm (n : ℕ) (hn : n ∈ T) (p : ℕ) (hp : p.Prime) :
      n%p ≠ b p%p := by
    obtain ⟨_,hl,hj,t,ht⟩ := mem_filter.mp hn
    unfold b
    split
    · rename_i hd
      intro he
      have hu : 1 ≡ n [MOD p] := (show n ≡ 1 [MOD p] from he).symm
      have hpn : p ∣ n-1 := (Nat.modEq_iff_dvd' (by omega : 1 ≤ n)).mp hu
      have hs : 0 < t := by
        by_contra! hz
        rw [show t=0 by omega,pow_zero] at ht
        exact (above_one hl).ne' ht
      have h1 : r ∣ a n := ht.symm ▸ dvd_pow_self r hs.ne'
      have hc : Nat.Coprime (a n) (a (n-1)) := by rw [hj]; simp
      exact hr.ne_one ((hc.of_dvd_left h1).eq_one_of_dvd (hd.trans (term_dvd hpn)))
    · rename_i hd
      intro he
      have hpn : p ∣ n := Nat.modEq_zero_iff_dvd.mp he
      have hdv := term_dvd hpn
      rw [ht] at hdv
      obtain ⟨j,_,heq⟩ := (Nat.dvd_prime_pow hr).mp hdv
      have hj' : j ≠ 0 := by
        intro h0
        rw [h0,pow_zero] at heq
        exact (above_one hp.one_lt).ne' heq
      exact hd (heq.symm ▸ dvd_pow_self r hj')
  obtain ⟨Y,hY,_,_,h4,hl⟩ := sieve_root hX
  have h1 := missing_residues hY T (filter_subset _ _) b (fun n hn p hp _ => hm n hn p hp)
  have h2 := mul_le_mul_of_nonneg_left hl (Nat.cast_nonneg (α:=ℝ) T.card)
  have h3 := mul_le_mul_of_nonneg_left (sieveMass_lower Y) (Nat.cast_nonneg (α:=ℝ) T.card)
  change (T.card:ℝ)*Real.log X ≤ 20*X
  linarith only [h1,h2,h3,h4]

#print overlap_count
#print axioms overlap_count
#print jump_power_count
#print axioms jump_power_count
#print fixed_base_count
#print axioms fixed_base_count

end
end Residues

section
noncomputable section
open Finset

section ManyFactors

/-- Uniform sieve when prime moduli belonging to S are exempt. -/
theorem missing_except {X Y : ℕ} (hY : 1 ≤ Y) (T : Finset ℕ)
    (ht : T ⊆ range X) (S : Finset ℕ) (hS : S ⊆ littlePrimes Y)
    (h : ∀ p ∈ littlePrimes Y, p ∉ S → ∃ b : ℕ, ∀ m ∈ T, m%p ≠ b%p) :
    (T.card:ℝ)*sieveMass Y ≤ (X+(Y:ℝ)^4)*∏ p ∈ S, ((p:ℝ)/(p-1)) := by
  classical
  induction S using Finset.induction_on generalizing T with
  | empty =>
    rw [prod_empty,mul_one]
    have he (p : ℕ) : ∃ b : ℕ, p ∈ littlePrimes Y → ∀ m ∈ T, m%p ≠ b%p := by
      by_cases hp : p ∈ littlePrimes Y
      · obtain ⟨b,hb⟩ := h p hp (notMem_empty p)
        exact ⟨b,fun _ => hb⟩
      · exact ⟨0,fun hh => (hp hh).elim⟩
    choose b hb using he
    apply missing_residues hY T ht b
    intro n hn p hp hpy
    exact hb p (mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,hpy⟩,hp⟩) n hn
  | @insert p S hp ih =>
    have hp' := (mem_filter.mp (hS (mem_insert_self p S))).2
    have hp1 : (1:ℝ) < p := by exact_mod_cast hp'.one_lt
    let U := fun b : ℕ => T.filter fun m => m%p ≠ b%p
    have hs : S ⊆ littlePrimes Y := (subset_insert p S).trans hS
    have hu (b : ℕ) : ((U b).card:ℝ)*sieveMass Y ≤
        (X+(Y:ℝ)^4)*∏ q ∈ S, ((q:ℝ)/(q-1)) := by
      apply ih (U b) ((filter_subset _ _).trans ht) hs
      intro q hq hn
      by_cases he : q=p
      · subst q; exact ⟨b,fun m hm => (mem_filter.mp hm).2⟩
      obtain ⟨r,hr⟩ := h q hq (by simp [he,hn])
      exact ⟨r,fun m hm => hr m (mem_filter.mp hm).1⟩
    have he (m : ℕ) :
        ∑ b ∈ range p, (if m%p ≠ b%p then (1:ℝ) else 0) = (p:ℝ)-1 := by
      calc
        _ = ∑ b ∈ range p, (1-(if b=m%p then (1:ℝ) else 0)) := by
          apply sum_congr rfl
          intro b hb
          rw [Nat.mod_eq_of_lt (mem_range.mp hb)]
          by_cases h : b=m%p <;> simp [h,Ne.symm]
        _ = _ := by simp [sum_sub_distrib,Nat.mod_lt m hp'.pos]
    have hc : (∑ b ∈ range p, ((U b).card:ℝ)) = (T.card:ℝ)*(p-1) := by
      calc
        _ = ∑ b ∈ range p, ∑ m ∈ T, if m%p ≠ b%p then (1:ℝ) else 0 := by
          simp only [← sum_filter, sum_const, nsmul_eq_mul, mul_one, U]
        _ = _ := by rw [sum_comm]; simp only [he,sum_const,nsmul_eq_mul]
    have hv := sum_le_sum (s:=range p) (fun b _ => hu b)
    rw [← sum_mul,hc,sum_const,card_range,nsmul_eq_mul] at hv
    rw [prod_insert hp]
    apply le_of_mul_le_mul_right _ (sub_pos.mpr hp1)
    have hne : (p:ℝ)-1 ≠ 0 := (sub_pos.mpr hp1).ne'
    calc
      _ = (T.card:ℝ)*(p-1)*sieveMass Y := by ring
      _ ≤ _ := hv
      _ = _ := by field_simp

/-- A set S of representative prime divisors. Every other small prime
dividing n has a term sharing a prime factor with one of the representatives. -/
def covers (Y n : ℕ) (S : Finset ℕ) : Prop :=
  (∀ p ∈ S, p ∣ n) ∧ ∀ q ∈ littlePrimes Y, q ∉ S → q ∣ n →
    ∃ p ∈ S, ¬ Nat.Coprime (a p) (a q)

def separated (S : Finset ℕ) : Prop :=
  ∀ p ∈ S, ∀ q ∈ S, p ≠ q → Nat.Coprime (a p) (a q)

theorem exists_cover (Y n : ℕ) : ∃ S ⊆ littlePrimes Y, covers Y n S ∧ separated S := by
  classical
  let V := (littlePrimes Y).powerset.filter fun S =>
    (∀ p ∈ S, p ∣ n) ∧ separated S
  have hv : ∅ ∈ V := mem_filter.mpr ⟨mem_powerset.mpr (empty_subset _),by simp [separated]⟩
  obtain ⟨S,hs,hmax⟩ := exists_max_image V card ⟨∅,hv⟩
  obtain ⟨hsub,hd,hs⟩ := mem_filter.mp hs
  have hss := mem_powerset.mp hsub
  refine ⟨S,hss,⟨hd,?_⟩,hs⟩
  intro q hq hqs hqn
  by_contra! h
  have he : insert q S ∈ V := by
    refine mem_filter.mpr ⟨mem_powerset.mpr (insert_subset hq hss),?_,?_⟩
    · intro p hp
      rcases mem_insert.mp hp with rfl | hp
      · exact hqn
      · exact hd _ hp
    · intro p hp r hr hpr
      rcases mem_insert.mp hp with e | hp'
      · subst p
        exact (h _ ((mem_insert.mp hr).resolve_left (Ne.symm hpr))).symm
      rcases mem_insert.mp hr with e | hr'
      · subst r; exact h _ hp'
      exact hs _ hp' _ hr' hpr
  simpa [card_insert_of_notMem hqs] using hmax _ he

theorem separated_le_factors {n Y : ℕ} {S : Finset ℕ} (hn : 2 ≤ n)
    (hS : S ⊆ littlePrimes Y) (hd : ∀ p ∈ S, p ∣ n) (hs : separated S) :
    S.card ≤ (a n).primeFactors.card := by
  let f := fun p : ℕ => (a p).minFac
  have hf (p : ℕ) (hp : p ∈ S) : (f p).Prime := by
    have h1 : 1 < a p := term_strictMono (mem_filter.mp (hS hp)).2.one_lt
    exact Nat.minFac_prime h1.ne'
  apply card_le_card_of_injOn f
  · intro p hp
    exact Nat.mem_primeFactors.mpr ⟨hf p hp,(Nat.minFac_dvd _).trans (term_dvd (hd p hp)),
      (term_pos n (by omega)).ne'⟩
  · intro p hp q hq he
    by_contra h
    exact Nat.Prime.not_coprime_iff_dvd.mpr
      ⟨f p,hf p hp,Nat.minFac_dvd _,by rw [he]; exact Nat.minFac_dvd _⟩ (hs p hp q hq h)

private lemma cover_sieve {X Y : ℕ} (hY : 1 ≤ Y)
    {T S : Finset ℕ} (hS : S ⊆ littlePrimes Y)
    (ht : ∀ n ∈ T, 2 ≤ n ∧ n < X ∧ Nat.Coprime (a n) (a (n-1)) ∧ covers Y n S) :
    (T.card:ℝ)*sieveMass Y ≤
      ((X:ℝ)/(∏ p ∈ S, p : ℕ)+1+(Y:ℝ)^4)*∏ p ∈ S, ((p:ℝ)/(p-1)) := by
  classical
  let d := ∏ p ∈ S, p
  have hd (n : ℕ) (hn : n ∈ T) : d ∣ n := by
    have hs : S ⊆ n.primeFactors := by
      intro p hp
      have hh := ht n hn
      exact Nat.mem_primeFactors.mpr ⟨(mem_filter.mp (hS hp)).2,hh.2.2.2.1 p hp,
        Nat.ne_of_gt (lt_of_lt_of_le (by decide) hh.1)⟩
    exact (prod_dvd_prod_of_subset _ _ (fun p => p) hs).trans (Nat.prod_primeFactors_dvd _)
  let f := fun n : ℕ => n/d
  let U := T.image f
  have hi : Set.InjOn f ↑T := by
    intro m hm n hn he
    have he' : m/d=n/d := he
    exact (Nat.mul_div_cancel' (hd m hm)).symm.trans
      (by rw [he',Nat.mul_div_cancel' (hd n hn)])
  have hu : U ⊆ range (X/d+1) := by
    intro m hm
    obtain ⟨n,hn,rfl⟩ := mem_image.mp hm
    exact mem_range.mpr (Nat.lt_succ_of_le (Nat.div_le_div_right (ht n hn).2.1.le))
  have hq (q : ℕ) (hq : q ∈ littlePrimes Y) (hne : q ∉ S) :
      ∃ b : ℕ, ∀ m ∈ U, m%q ≠ b%q := by
    have hpr := (mem_filter.mp hq).2
    by_cases h : ∃ p ∈ S, ¬ Nat.Coprime (a p) (a q)
    · obtain ⟨p,hp,hc⟩ := h
      have cop : d.Coprime q := Nat.Coprime.prod_left fun r hr =>
        (Nat.coprime_primes (mem_filter.mp (hS hr)).2 hpr).mpr
          (fun he => hne (he ▸ hr))
      obtain ⟨b,_,hb⟩ := Nat.exists_mul_mod_eq_one_of_coprime cop hpr.one_lt
      refine ⟨b,?_⟩
      intro m hm
      obtain ⟨n,hn,rfl⟩ := mem_image.mp hm
      intro he
      have hh : d*(n/d) ≡ d*b [MOD q] := Nat.ModEq.mul_left d he
      rw [Nat.mul_div_cancel' (hd n hn)] at hh
      have hmod : 1 ≡ n [MOD q] := by
        rw [Nat.ModEq,Nat.mod_eq_of_lt hpr.one_lt,← hb]
        exact hh.symm
      obtain ⟨hn2,_,hcop,hc'⟩ := ht n hn
      have hdq := (Nat.modEq_iff_dvd' (by omega : 1 ≤ n)).mp hmod
      exact hc (Nat.Coprime.of_dvd (term_dvd (hc'.1 p hp)) (term_dvd hdq) hcop)
    · refine ⟨0,?_⟩
      intro m hm
      obtain ⟨n,hn,rfl⟩ := mem_image.mp hm
      intro he
      have hv : q ∣ n/d := Nat.modEq_zero_iff_dvd.mp he
      exact h ((ht n hn).2.2.2.2 q hq hne (hv.trans (Nat.div_dvd_of_dvd (hd n hn))))
  have hm := missing_except hY U hu S hS hq
  rw [show U.card=T.card from card_image_of_injOn hi,Nat.cast_add,Nat.cast_one] at hm
  refine hm.trans (mul_le_mul_of_nonneg_right
    (add_le_add (add_le_add Nat.cast_div_le le_rfl) le_rfl) ?_)
  exact prod_nonneg fun p hp => div_nonneg (by positivity)
    (sub_nonneg.mpr (by exact_mod_cast (mem_filter.mp (hS hp)).2.pos))

private lemma cover_bound {X Y k : ℕ} (hY : 1 ≤ Y)
    (hX : Y^(k+4) ≤ X) {T S : Finset ℕ} (hS : S ⊆ littlePrimes Y)
    (hk : S.card ≤ k)
    (ht : ∀ n ∈ T, 2 ≤ n ∧ n < X ∧ Nat.Coprime (a n) (a (n-1)) ∧ covers Y n S) :
    (T.card:ℝ)*sieveMass Y ≤ 3*X*∏ p ∈ S, (1:ℝ)/(p-1) := by
  let d := ∏ p ∈ S, p
  have hd : 0 < d := prod_pos fun p hp => (mem_filter.mp (hS hp)).2.pos
  have hlo : d ≤ Y^k :=
    (prod_le_pow_card S (fun p => p) Y
      (fun p hp => (mem_Icc.mp (mem_filter.mp (hS hp)).1).2)).trans
      (Nat.pow_le_pow_right hY hk)
  have hdx : d*Y^4 ≤ X := by
    rw [pow_add] at hX
    exact (Nat.mul_le_mul_right _ hlo).trans hX
  have hey : 1 ≤ (Y:ℝ)^4 := one_le_pow₀ (by exact_mod_cast hY)
  have hd' : (0:ℝ) < d := by positivity
  have hye : (Y:ℝ)^4 ≤ (X:ℝ)/d := by
    rw [le_div_iff₀ hd',mul_comm]
    exact_mod_cast hdx
  have hle : (X:ℝ)/d+1+Y^4 ≤ 3*X/d := by
    rw [mul_div_assoc]
    linarith
  have hne : (0:ℝ) ≤ ∏ p ∈ S, ((p:ℝ)/(p-1)) :=
    prod_nonneg fun p hp => div_nonneg (by positivity)
      (sub_nonneg.mpr (by exact_mod_cast (mem_filter.mp (hS hp)).2.pos))
  refine (cover_sieve hY hS ht).trans ((mul_le_mul_of_nonneg_right hle hne).trans ?_)
  have hde : ∏ p ∈ S, (p:ℝ) = d := by simp [d]
  rw [prod_div_distrib,prod_div_distrib,prod_const_one,hde,
    ← mul_div_assoc,div_mul_cancel₀ _ hd'.ne',mul_one_div]

/-- Small separated sets are rare among coprime consecutive terms.
The parameter z can be chosen for the target number k. -/
theorem separated_sieve {X Y k : ℕ} (hY : 1 ≤ Y) (hX : Y^(k+4) ≤ X)
    (T : Finset ℕ) (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, 2 ≤ n ∧ Nat.Coprime (a n) (a (n-1)) ∧
      ∀ S ⊆ littlePrimes Y, (∀ p ∈ S, p ∣ n) → separated S → S.card ≤ k)
    {z : ℝ} (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    (T.card:ℝ)*z^k*Real.log (↑(Y+1):ℝ) ≤ 6*X*∏ p ∈ littlePrimes Y, (1+z/(p-1)) := by
  classical
  let P := littlePrimes Y
  let U := fun S : Finset ℕ => T.filter fun n => S.card ≤ k ∧ covers Y n S
  have hsub : T ⊆ P.powerset.biUnion U := by
    intro n hn
    obtain ⟨S,hs,hcover,hsep⟩ := exists_cover Y n
    exact mem_biUnion.mpr ⟨S,mem_powerset.mpr hs,mem_filter.mpr
      ⟨hn,(hc n hn).2.2 S hs hcover.1 hsep,hcover⟩⟩
  have hcard : (T.card:ℝ) ≤ ∑ S ∈ P.powerset, ((U S).card:ℝ) := by
    exact_mod_cast (card_le_card hsub).trans card_biUnion_le
  have hv : 0 ≤ sieveMass Y := by unfold sieveMass; positivity
  have hw (S : Finset ℕ) (hs : S ∈ P.powerset) :
      ((U S).card:ℝ)*sieveMass Y*z^k ≤ 3*X*∏ p ∈ S, z/(p-1) := by
    have hS := mem_powerset.mp hs
    by_cases hk : S.card ≤ k
    · have hu : ∀ n ∈ U S, 2 ≤ n ∧ n < X ∧ Nat.Coprime (a n) (a (n-1)) ∧ covers Y n S := by
        intro n hn
        obtain ⟨hn,_,hd⟩ := mem_filter.mp hn
        exact ⟨(hc n hn).1,mem_range.mp (ht hn),(hc n hn).2.1,hd⟩
      calc
        _ ≤ ((U S).card:ℝ)*sieveMass Y*z^S.card :=
          mul_le_mul_of_nonneg_left (pow_le_pow_of_le_one hz hz1 hk) (by positivity)
        _ ≤ _ := by
          have h := mul_le_mul_of_nonneg_right (cover_bound hY hX hS hk hu)
            (pow_nonneg hz S.card)
          refine h.trans_eq ?_
          rw [prod_div_distrib,prod_div_distrib,prod_const_one,prod_const]
          ring
    · have he : U S = ∅ := by ext; simp [U,hk]
      rw [he,card_empty,Nat.cast_zero,zero_mul,zero_mul]
      exact mul_nonneg (by positivity) (prod_nonneg fun p hp => div_nonneg hz
        (sub_nonneg.mpr (by exact_mod_cast (mem_filter.mp (hS hp)).2.pos)))
  have hu := sum_le_sum hw
  rw [← sum_mul,← sum_mul,← mul_sum,← prod_one_add] at hu
  have h := (mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right hcard hv)
    (pow_nonneg hz k)).trans hu
  have hl := mul_le_mul_of_nonneg_left (sieveMass_lower Y)
    (mul_nonneg (Nat.cast_nonneg (α:=ℝ) T.card) (pow_nonneg hz k))
  unfold P at h
  linarith only [h,hl]

theorem few_factors_sieve {X Y k : ℕ} (hY : 1 ≤ Y) (hX : Y^(k+4) ≤ X)
    (T : Finset ℕ) (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, 2 ≤ n ∧ Nat.Coprime (a n) (a (n-1)) ∧ (a n).primeFactors.card ≤ k)
    {z : ℝ} (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    (T.card:ℝ)*z^k*Real.log (↑(Y+1):ℝ) ≤ 6*X*∏ p ∈ littlePrimes Y, (1+z/(p-1)) := by
  apply separated_sieve hY hX T ht _ hz hz1
  intro n hn
  obtain ⟨hn,hcop,hk⟩ := hc n hn
  exact ⟨hn,hcop,fun _ hS hd hs => (separated_le_factors hn hS hd hs).trans hk⟩

open scoped Classical in
theorem jump_factors_sieve {X Y k : ℕ} (hY : 1 ≤ Y) (hX : Y^(k+4) ≤ X)
    {z : ℝ} (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    (((range X).filter fun n : ℕ =>
      2 ≤ n ∧ a n = a (n-1)+1 ∧ (a n).primeFactors.card ≤ k).card:ℝ)*
      z^k*Real.log (↑(Y+1):ℝ) ≤ 6*X*∏ p ∈ littlePrimes Y, (1+z/(p-1)) := by
  apply few_factors_sieve hY hX _ (filter_subset _ _) _ hz hz1
  intro n hn
  obtain ⟨_,hn,hj,hk⟩ := mem_filter.mp hn
  exact ⟨hn,by rw [hj]; simp,hk⟩

#print missing_except
#print axioms missing_except
#print covers
#print separated
#print exists_cover
#print axioms exists_cover
#print separated_le_factors
#print axioms separated_le_factors
#print separated_sieve
#print axioms separated_sieve
#print few_factors_sieve
#print axioms few_factors_sieve
#print jump_factors_sieve
#print axioms jump_factors_sieve

end ManyFactors
end
end

noncomputable section
open Finset

section Products

private lemma weighted_bins (j : ℕ) :
    ∑ p ∈ littlePrimes (2^j), Real.log p / p ≤ 4*j*Real.log 2 := by
  induction j with
  | zero => norm_num [littlePrimes,filter_singleton]
  | succ j ih =>
    let S := littlePrimes (2^j)
    let T := littlePrimes (2^(j+1))
    have hs : S ⊆ T := by
      intro p hp
      obtain ⟨h,hp⟩ := mem_filter.mp hp
      exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,
        (mem_Icc.mp h).2.trans (Nat.pow_le_pow_right (by decide) (by omega))⟩,hp⟩
    have hband (p : ℕ) (hp : p ∈ T \ S) : 2^j < p := by
      obtain ⟨hp,hn⟩ := mem_sdiff.mp hp
      have hpr := (mem_filter.mp hp).2
      exact lt_of_not_ge fun hh => hn
        (mem_filter.mpr ⟨mem_Icc.mpr ⟨hpr.pos,hh⟩,hpr⟩)
    have hsub : T \ S ⊆ Nat.primesLE (2^(j+1)) := by
      intro p hp
      obtain ⟨h,hp⟩ := mem_filter.mp (mem_sdiff.mp hp).1
      exact Nat.mem_primesLE.mpr ⟨(mem_Icc.mp h).2,hp⟩
    have hsum : ∑ p ∈ T \ S, Real.log p / p ≤ 4 * Real.log 2 := by
      apply le_of_mul_le_mul_right _ (by positivity : (0:ℝ)<2^j)
      rw [sum_mul]
      calc
        _ ≤ ∑ p ∈ T \ S, Real.log p := by
          apply sum_le_sum
          intro p hp
          have h : (2:ℝ)^j ≤ p := by exact_mod_cast (hband p hp).le
          have hpos : (0:ℝ) < p := lt_of_lt_of_le (by positivity) h
          have hl : 0 ≤ Real.log p := Real.log_nonneg ((one_le_pow₀ (by norm_num)).trans h)
          exact (mul_le_mul_of_nonneg_left h (div_nonneg hl hpos.le)).trans_eq
            (div_mul_cancel₀ _ hpos.ne')
        _ ≤ ∑ p ∈ Nat.primesLE (2^(j+1)), Real.log p :=
          sum_le_sum_of_subset_of_nonneg hsub (fun p hp _ =>
            Real.log_nonneg (by exact_mod_cast (Nat.prime_of_mem_primesLE hp).one_lt.le))
        _ ≤ Real.log 4 * (↑(2^(j+1):ℕ):ℝ) := by
          rw [← Chebyshev.theta_eq_sum_primesLE_log]
          exact Chebyshev.theta_le_log4_mul_x (by positivity)
        _ = _ := by
          rw [show (4:ℝ) = 2^2 by norm_num,Real.log_pow]
          push_cast
          rw [pow_succ]
          ring
    change (∑ p ∈ T, Real.log p / p) ≤ _
    rw [← sum_sdiff hs]
    exact (add_le_add hsum ih).trans_eq (by push_cast; ring)

private lemma log_primes {Y : ℕ} (hY : 2 ≤ Y) :
    ∑ p ∈ littlePrimes Y, Real.log p / p ≤ 8 * Real.log Y := by
  let j := Nat.log 2 Y
  have hu : Y ≤ 2^(j+1) := (Nat.lt_pow_succ_log_self (by decide : 1 < 2) Y).le
  have hs : littlePrimes Y ⊆ littlePrimes (2^(j+1)) := by
    intro p hp
    obtain ⟨h,hp⟩ := mem_filter.mp hp
    exact mem_filter.mpr ⟨mem_Icc.mpr ⟨hp.pos,(mem_Icc.mp h).2.trans hu⟩,hp⟩
  refine (sum_le_sum_of_subset_of_nonneg hs ?_).trans ((weighted_bins j.succ).trans ?_)
  · intro p hp _
    exact div_nonneg (Real.log_nonneg (by exact_mod_cast (mem_filter.mp hp).2.pos)) (by positivity)
  · have hl : (2:ℝ)^j ≤ Y := by exact_mod_cast Nat.pow_log_le_self 2 (by omega : Y ≠ 0)
    have hj' := Real.log_le_log (by positivity) hl
    rw [Real.log_pow] at hj'
    push_cast
    linarith [Real.log_le_log (by norm_num : 0 < (2:ℝ)) (by exact_mod_cast hY : (2:ℝ) ≤ Y)]

private def rprod (S : Finset ℕ) : ℕ := ∏ p ∈ S, p

private lemma rprod_pos {S : Finset ℕ} (hs : ∀ p ∈ S, Nat.Prime p) :
    0 < rprod S := prod_pos fun p hp => (hs p hp).pos

private lemma log_moment (P : Finset ℕ) (hp : ∀ p ∈ P, Nat.Prime p) :
    ∑ S ∈ P.powerset, Real.log (rprod S) / (rprod S : ℝ) ≤
    (∑ p ∈ P, Real.log p / p) * (∑ S ∈ P.powerset, (1:ℝ) / rprod S) := by
  induction P using Finset.induction_on with
  | empty => simp [rprod]
  | @insert p P hn ih =>
    have hp' := hp p (mem_insert_self _ _)
    have hpos : (0:ℝ) < p := by exact_mod_cast hp'.pos
    have hpr (q : ℕ) (hq : q ∈ P) : Nat.Prime q := hp q (mem_insert_of_mem hq)
    have hh := ih hpr
    have hl : 0 ≤ Real.log p := Real.log_nonneg (by exact_mod_cast hp'.pos)
    have he (S : Finset ℕ) (hs : S ∈ P.powerset) :
        rprod (insert p S) = p*rprod S :=
      prod_insert (fun h => hn (mem_powerset.mp hs h))
    have ht :
        (∑ S ∈ P.powerset, Real.log (rprod (insert p S)) / (rprod (insert p S) : ℝ)) =
          (Real.log p / p) * (∑ S ∈ P.powerset, (1:ℝ) / rprod S) +
          (1/(p:ℝ)) * (∑ S ∈ P.powerset, Real.log (rprod S) / (rprod S : ℝ)) := by
      rw [mul_sum,mul_sum,← sum_add_distrib]
      apply sum_congr rfl
      intro S hs
      have hs' : (0:ℝ) < rprod S := by
        exact_mod_cast rprod_pos (fun q hq => hpr q (mem_powerset.mp hs hq))
      rw [he S hs,Nat.cast_mul,Real.log_mul hpos.ne' hs'.ne']
      ring
    have hu : (∑ S ∈ P.powerset, (1:ℝ) / rprod (insert p S)) =
        (1/(p:ℝ)) * (∑ S ∈ P.powerset, (1:ℝ) / rprod S) := by
      rw [mul_sum]
      apply sum_congr rfl
      intro S hs
      rw [he S hs,Nat.cast_mul]
      ring
    rw [sum_powerset_insert hn,sum_powerset_insert hn,sum_insert hn,ht,hu]
    have h1 := mul_le_mul_of_nonneg_left hh (by positivity : (0:ℝ) ≤ 1/p)
    have h2 : 0 ≤ Real.log p / p * ((1/(p:ℝ)) * ∑ S ∈ P.powerset, (1:ℝ) / rprod S) :=
      by positivity
    linarith only [hh,h1,h2]

theorem squarefree_product {Y : ℕ} (hY : 2 ≤ Y) :
    ∏ p ∈ littlePrimes Y, (1+(1:ℝ)/p) ≤ 2*(1+16*Real.log Y) := by
  let P := littlePrimes Y
  let U := P.powerset
  let V := U.filter (fun S => rprod S ≤ Y^16)
  have hpr (p : ℕ) (hp : p ∈ P) : Nat.Prime p := (mem_filter.mp hp).2
  have hs (S : Finset ℕ) (h : S ∈ U) : ∀ p ∈ S, Nat.Prime p :=
    fun p hp => hpr p (mem_powerset.mp h hp)
  have hl : 0 < Real.log Y := Real.log_pos (by exact_mod_cast (by omega : 1 < Y))
  have hA : ∑ S ∈ V, (1:ℝ)/rprod S ≤ 1+16*Real.log Y := by
    have hh : (harmonic (Y^16) : ℝ) = ∑ n ∈ Icc 1 (Y^16), (1:ℝ)/n := by
      simp [harmonic_eq_sum_Icc,Rat.cast_sum,Rat.cast_inv,Rat.cast_natCast]
    refine le_trans ?_ ((harmonic_le_one_add_log (Y^16)).trans_eq
      (by rw [Nat.cast_pow,Real.log_pow]; norm_num))
    rw [hh]
    apply sum_le_sum_of_injOn rprod
    · intro S hS T hT he
      have h1 : (rprod S).primeFactors = S := Nat.primeFactors_prod (hs S (mem_filter.mp hS).1)
      have h2 : (rprod T).primeFactors = T := Nat.primeFactors_prod (hs T (mem_filter.mp hT).1)
      rw [he,h2] at h1
      exact h1.symm
    · intro n hn
      obtain ⟨S,hS,rfl⟩ := mem_image.mp hn
      obtain ⟨hS,hb⟩ := mem_filter.mp hS
      exact mem_Icc.mpr ⟨rprod_pos (hs S hS),hb⟩
    · intro i hi
      exact le_rfl
    · intro i hi _
      positivity
  have hB : 16*Real.log Y * (∑ S ∈ U \ V, (1:ℝ)/rprod S) ≤
      8*Real.log Y * (∑ S ∈ U, (1:ℝ)/rprod S) := by
    rw [mul_sum]
    calc
      _ ≤ ∑ S ∈ U \ V, Real.log (rprod S) / (rprod S : ℝ) := by
        apply sum_le_sum
        intro S hS
        obtain ⟨hS,hn⟩ := mem_sdiff.mp hS
        have hlt : Y^16 < rprod S := lt_of_not_ge fun h => hn (mem_filter.mpr ⟨hS,h⟩)
        have he := Real.log_le_log (by positivity : (0:ℝ)<(Y:ℝ)^16)
          (by exact_mod_cast hlt.le : (Y:ℝ)^16 ≤ rprod S)
        rw [Real.log_pow] at he
        norm_num at he
        rw [mul_one_div]
        exact div_le_div_of_nonneg_right he (by positivity)
      _ ≤ ∑ S ∈ U, Real.log (rprod S) / (rprod S : ℝ) := by
        refine sum_le_sum_of_subset_of_nonneg sdiff_subset (fun S hS _ => ?_)
        exact div_nonneg (Real.log_nonneg (by exact_mod_cast rprod_pos (hs S hS))) (by positivity)
      _ ≤ _ := (log_moment P hpr).trans (mul_le_mul_of_nonneg_right (log_primes hY) (by positivity))
  have hmass : (∏ p ∈ P, (1+(1:ℝ)/p)) = ∑ S ∈ U, (1:ℝ)/rprod S := by
    rw [prod_one_add]
    apply sum_congr rfl
    intro S _
    simp [rprod,prod_inv_distrib]
  have hsplit : (∑ S ∈ U \ V, (1:ℝ)/rprod S) + (∑ S ∈ V, (1:ℝ)/rprod S) =
      (∑ S ∈ U, (1:ℝ)/rprod S) := sum_sdiff (filter_subset _ _)
  change (∏ p ∈ P, (1+(1:ℝ)/p)) ≤ _
  rw [hmass]
  apply le_of_mul_le_mul_left _ hl
  linarith only [hB, mul_le_mul_of_nonneg_left hA hl.le, congrArg (Real.log Y * ·) hsplit]

private lemma diff_bound (Y : ℕ) :
    ∑ p ∈ Icc 2 Y, ((1:ℝ)/(p-1)-1/p) ≤ 1 := by
  cases Y with
  | zero => simp
  | succ Y =>
    have h (n : ℕ) :
        (∑ p ∈ Icc 2 (n+1), ((1:ℝ)/(p-1)-1/p)) = 1-1/((n:ℝ)+1) := by
      induction n with
      | zero => simp
      | succ n ih =>
        rw [sum_Icc_succ_top (by omega),ih]
        push_cast
        rw [add_sub_cancel_right]
        ring
    rw [h]
    exact sub_le_self _ (by positivity)

/-- An elementary upper bound with coefficient one on the iterated logarithm. -/
theorem shifted_prime_sum {Y : ℕ} (hY : 2 ≤ Y) :
    ∑ p ∈ littlePrimes Y, (1:ℝ)/(p-1) ≤
      Real.log (2*(1+16*Real.log Y))+2 := by
  have hs : littlePrimes Y ⊆ Icc 2 Y := by
    intro p hp
    exact mem_Icc.mpr ⟨(mem_filter.mp hp).2.two_le,(mem_Icc.mp (mem_filter.mp hp).1).2⟩
  have hd : (∑ p ∈ littlePrimes Y, ((1:ℝ)/(p-1)-1/p)) ≤ 1 := by
    refine (sum_le_sum_of_subset_of_nonneg hs ?_).trans (diff_bound Y)
    intro p hp _
    have hh : (2:ℝ) ≤ p := by exact_mod_cast (mem_Icc.mp hp).1
    exact sub_nonneg.mpr (one_div_le_one_div_of_le (by linarith) (by linarith))
  have he : ∑ p ∈ littlePrimes Y, Real.log (1+(1:ℝ)/p) ≤
      Real.log (2*(1+16*Real.log Y)) := by
    rw [← Real.log_prod (by intros; positivity)]
    exact Real.log_le_log (prod_pos fun _ _ => by positivity) (squarefree_product hY)
  calc
    _ ≤ ∑ p ∈ littlePrimes Y, (Real.log (1+(1:ℝ)/p) + 2*(1/(p-1)-1/p)) := by
      apply sum_le_sum
      intro p hp
      have hh : (2:ℝ) ≤ p := by exact_mod_cast (mem_Icc.mp (hs hp)).1
      have ht : (0:ℝ) < p-1 := by linarith
      have hp' : (0:ℝ) < p := by linarith
      have hl := Real.one_sub_inv_le_log_of_pos (by positivity : (0:ℝ)<1+1/p)
      refine le_trans ?_ (add_le_add_left hl _)
      field_simp
      nlinarith
    _ ≤ _ := by
      rw [sum_add_distrib,← mul_sum]
      linarith

theorem prime_product_bound {Y : ℕ} (hY : 2 ≤ Y) {z : ℝ} (hz : 0 ≤ z) :
    (∏ p ∈ littlePrimes Y, (1+z/(p-1))) ≤
      Real.exp (z*(Real.log (2*(1+16*Real.log Y))+2)) := by
  refine le_trans ?_ (Real.exp_le_exp.mpr
    (mul_le_mul_of_nonneg_left (shifted_prime_sum hY) hz))
  rw [mul_sum,Real.exp_sum]
  apply prod_le_prod₀
  · intro p hp
    have h : 0 ≤ (p:ℝ)-1 := sub_nonneg.mpr (by exact_mod_cast (mem_filter.mp hp).2.pos)
    positivity
  · intro p hp
    rw [mul_one_div,add_comm]
    exact Real.add_one_le_exp _

private lemma general_root {X : ℕ} (k : ℕ) (hX : 1 ≤ X) :
    ∃ Y : ℕ, 1 ≤ Y ∧ Y ≤ X ∧ Y^(k+4) ≤ X ∧
      1+Real.log X ≤ (k+6:ℝ)*Real.log (↑(Y+1):ℝ) := by
  let T := (Icc 1 X).filter (fun y => y^(k+4) ≤ X)
  have hs : T.Nonempty :=
    ⟨1,mem_filter.mpr ⟨mem_Icc.mpr ⟨le_rfl,hX⟩,by simpa using hX⟩⟩
  let Y := T.max' hs
  obtain ⟨hm,hl⟩ := mem_filter.mp (show Y ∈ T from max'_mem T hs)
  obtain ⟨hY,hYX⟩ := mem_Icc.mp hm
  have hhi : X < (Y+1)^(k+4) := by
    by_contra! hh
    have ht : Y+1 ≤ X := (Nat.le_self_pow (by omega : k+4≠0) _).trans hh
    have ha : Y+1 ∈ T := mem_filter.mpr ⟨mem_Icc.mpr ⟨by omega,ht⟩,hh⟩
    exact (Nat.lt_succ_self Y).not_ge (le_max' _ _ ha)
  refine ⟨Y,hY,hYX,hl,?_⟩
  have hh := Real.log_le_log (show (0:ℝ)<X by exact_mod_cast hX)
    (show (X:ℝ) ≤ (↑(Y+1):ℝ)^(k+4) by exact_mod_cast hhi.le)
  rw [Real.log_pow] at hh
  have hl' := Real.log_le_log (by norm_num : (0:ℝ)<2)
    (by exact_mod_cast (by omega : 2 ≤ Y+1) : (2:ℝ) ≤ ↑(Y+1))
  push_cast at hh hl' ⊢
  linarith [Real.log_two_gt_d9]

private lemma product_majorant {X Y : ℕ} (hY : 1 ≤ Y) (hYX : Y ≤ X)
    {z : ℝ} (hz : 0 ≤ z) :
    (∏ p ∈ littlePrimes Y, (1+z/(p-1))) ≤
      Real.exp (z*(6+Real.log (1+Real.log X))) := by
  have hlog : 0 ≤ Real.log X := Real.log_nonneg (by exact_mod_cast hY.trans hYX)
  by_cases h : Y=1
  · subst Y
    have he : littlePrimes 1 = ∅ := by norm_num [littlePrimes,filter_singleton]
    rw [he,prod_empty]
    exact Real.one_le_exp (mul_nonneg hz (add_nonneg (by norm_num)
      (Real.log_nonneg (by linarith))))
  have hlog' := Real.log_nonneg (by exact_mod_cast hY : (1:ℝ) ≤ Y)
  have hlo := Real.log_le_log (by positivity : (0:ℝ)<Y) (by exact_mod_cast hYX : (Y:ℝ) ≤ X)
  have hb := Real.log_le_log (by positivity : (0:ℝ)<2*(1+16*Real.log Y))
    (by linarith : 2*(1+16*Real.log Y) ≤ 2^5*(1+Real.log X))
  rw [Real.log_mul (by norm_num : (2:ℝ)^5 ≠ 0) (by positivity),Real.log_pow] at hb
  norm_num at hb
  refine (prime_product_bound (by omega : 2 ≤ Y) hz).trans
    (Real.exp_le_exp.mpr (mul_le_mul_of_nonneg_left ?_ hz))
  linarith [Real.log_two_lt_d9]

theorem factors_moment {X k : ℕ} (hX : 1 ≤ X) (T : Finset ℕ)
    (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, 2 ≤ n ∧ Nat.Coprime (a n) (a (n-1)) ∧ (a n).primeFactors.card ≤ k)
    {z : ℝ} (hz : 0 ≤ z) (hz1 : z ≤ 1) :
    (T.card:ℝ)*(1+Real.log X)*z^k ≤
      6*(k+6:ℝ)*X*Real.exp (z*(6+Real.log (1+Real.log X))) := by
  obtain ⟨Y,hY,hYX,h,hl⟩ := general_root k hX
  have hu := (few_factors_sieve hY h T ht hc hz hz1).trans
    (mul_le_mul_of_nonneg_left (product_majorant hY hYX hz) (by positivity))
  calc
    _ ≤ (T.card:ℝ)*((k+6:ℝ)*Real.log (↑(Y+1):ℝ))*z^k :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hl (by positivity)) (by positivity)
    _ = (k+6:ℝ)*((T.card:ℝ)*z^k*Real.log (↑(Y+1):ℝ)) := by ring
    _ ≤ _ := (mul_le_mul_of_nonneg_left hu
      (by positivity : 0 ≤ (k+6:ℝ))).trans_eq (by ring)

theorem factors_count {X k : ℕ} (hX : 1 ≤ X) (T : Finset ℕ)
    (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, 2 ≤ n ∧ Nat.Coprime (a n) (a (n-1)) ∧ (a n).primeFactors.card ≤ k) :
    (T.card:ℝ)*(1+Real.log X) ≤
      6*(k+6:ℝ)*X*Real.exp 1*(6+Real.log (1+Real.log X))^k := by
  have hlog : 0 ≤ Real.log X := Real.log_nonneg (by exact_mod_cast hX)
  have hll : 0 ≤ Real.log (1+Real.log X) := Real.log_nonneg (by linarith)
  let L := 6+Real.log (1+Real.log X)
  have h1 : 1 ≤ L := by unfold L; linarith
  have h2 : 0 < L := by linarith
  have hm := factors_moment hX T ht hc (inv_nonneg.mpr h2.le) (inv_le_one_of_one_le₀ h1)
  change (T.card:ℝ)*(1+Real.log X)*(L⁻¹)^k ≤ 6*(k+6:ℝ)*X*Real.exp (L⁻¹*L) at hm
  rw [inv_mul_cancel₀ h2.ne',inv_pow,← div_eq_mul_inv,div_le_iff₀ (by positivity)] at hm
  exact hm

/-- A uniform lower-tail bound for the number of distinct prime factors
of terms coprime to their predecessors. -/
theorem factors_tail {X k : ℕ} (hX : 1 ≤ X) (T : Finset ℕ)
    (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, 2 ≤ n ∧ Nat.Coprime (a n) (a (n-1)) ∧ (a n).primeFactors.card ≤ k)
    {t : ℝ} (hp : 0 < t) (hu : t ≤ 1)
    (hk : (k:ℝ) ≤ t^2*Real.log (1+Real.log X)) :
    (T.card:ℝ)*(1+Real.log X)^((1-t)^2:ℝ) ≤ 6*(k+6:ℝ)*X*Real.exp 6 := by
  have hlog : 0 ≤ Real.log X := Real.log_nonneg (by exact_mod_cast hX)
  have h0 : 0 < 1+Real.log X := by positivity
  let L := Real.log (1+Real.log X)
  have hL : 0 ≤ L := Real.log_nonneg (by linarith)
  have h2 : t^2 ≤ 1 := by nlinarith
  have hp' : 0 < t^2 := by positivity
  have h1 := mul_le_mul_of_nonneg_left (Real.one_sub_inv_le_log_of_pos hp) hp'.le
  have hw : t^2*(1-t⁻¹) = t^2-t := by field_simp
  rw [hw] at h1
  have h3 : t^2 + (1-t)^2 ≤ 1+t^2*Real.log (t^2) := by
    rw [Real.log_pow]
    norm_num
    linarith
  have h4 := mul_le_mul_of_nonpos_right hk (Real.log_nonpos hp'.le h2)
  have h5 := mul_le_mul_of_nonneg_right h3 hL
  have he : t^2*(6+L)+L*(1-t)^2 ≤ 6+L+k*Real.log (t^2) := by
    change t^2*L*Real.log (t^2) ≤ k*Real.log (t^2) at h4
    linarith only [h2,h4,h5]
  have hm := factors_moment hX T ht hc hp'.le h2
  let M := 6*(k+6:ℝ)*X
  have he' := Real.exp_le_exp.mpr he
  rw [Real.exp_add,Real.exp_add,Real.exp_add,Real.exp_nat_mul,Real.exp_log hp',
    show Real.exp L = 1+Real.log X from Real.exp_log h0] at he'
  rw [Real.rpow_def_of_pos h0]
  apply le_of_mul_le_mul_right _ (by positivity : 0 < (1+Real.log X)*(t^2)^k)
  calc
    _ = ((T.card:ℝ)*(1+Real.log X)*(t^2)^k)*Real.exp (L*(1-t)^2) := by unfold L; ring
    _ ≤ M*Real.exp (t^2*(6+L))*Real.exp (L*(1-t)^2) :=
      mul_le_mul_of_nonneg_right hm (Real.exp_pos _).le
    _ ≤ M*(Real.exp 6*(1+Real.log X)*(t^2)^k) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left he' (by unfold M; positivity)
    _ = _ := by unfold M; ring

open scoped Classical in
theorem jump_factors_tail {X k : ℕ} (hX : 1 ≤ X)
    {t : ℝ} (hp : 0 < t) (hu : t ≤ 1)
    (hk : (k:ℝ) ≤ t^2*Real.log (1+Real.log X)) :
    (((range X).filter fun n : ℕ =>
      2 ≤ n ∧ a n = a (n-1)+1 ∧ (a n).primeFactors.card ≤ k).card:ℝ)*
        (1+Real.log X)^((1-t)^2:ℝ) ≤ 6*(k+6:ℝ)*X*Real.exp 6 := by
  apply factors_tail hX _ (filter_subset _ _) _ hp hu hk
  intro n hn
  obtain ⟨_,hn,hj,hk⟩ := mem_filter.mp hn
  exact ⟨hn,by rw [hj]; simp,hk⟩

#print squarefree_product
#print axioms squarefree_product
#print shifted_prime_sum
#print axioms shifted_prime_sum
#print prime_product_bound
#print axioms prime_product_bound
#print factors_moment
#print axioms factors_moment
#print factors_count
#print axioms factors_count
#print factors_tail
#print axioms factors_tail
#print jump_factors_tail
#print axioms jump_factors_tail

end Products
end

section Cutoffs

/-- If k is coprime to the totient, no extra predecessor divisor appears. -/
theorem predecessor_divisor {p k d : ℕ} (hp : 2 ≤ p) (hk : 1 ≤ k)
    (hd : d ∣ p^k-1) (h : Nat.Coprime k d.totient) : d ∣ p-1 := by
  have hp1 : 1 ≤ p^k := Nat.one_le_pow _ _ (by omega)
  have hc : Nat.Coprime p d := by
    apply Nat.coprime_of_dvd'
    intro r _ hr hrd
    have hv := Nat.dvd_sub (dvd_trans hr (dvd_pow_self p (by omega : k ≠ 0)))
      (dvd_trans hrd hd)
    rwa [show p^k-(p^k-1) = 1 by omega] at hv
  have he : d ∣ p^d.totient-1 := (Nat.ModEq.pow_totient hc).symm.dvd'
  have hg := Nat.dvd_gcd hd he
  rw [Nat.pow_sub_one_gcd_pow_sub_one,h.gcd_eq_one,pow_one] at hg
  exact hg

/-- A run of covered residue classes forces a gap in primes congruent to one
modulo s. The inverse of the preceding unit chooses the progression for s. -/
theorem covered_progression {P u s M : ℕ} (hu : u*s ≡ 1 [MOD P])
    (hc : ∀ j : ℕ, 1 ≤ j → j ≤ M →
      ∃ l : ℕ, 1 < l ∧ l ≤ s ∧ l ∣ P ∧ l ∣ u+j) :
    ∀ j : ℕ, 1 ≤ j → j ≤ M → ¬ (s*j+1).Prime := by
  intro j hj hm
  obtain ⟨l,hl,hls,hp,hj'⟩ := hc j hj hm
  have h0 : l ∣ (u+j)*s := dvd_mul_of_dvd_left hj' _
  rw [add_mul, mul_comm j s, add_comm] at h0
  have he : s*j+u*s ≡ s*j+1 [MOD l] := (hu.of_dvd hp).add_left _
  exact Nat.not_prime_of_dvd_of_lt ((he.dvd_iff dvd_rfl).mp h0) hl
    (Nat.lt_succ_of_le (hls.trans (Nat.le_mul_of_pos_right s hj)))

/-- For a prime s with an initial gap in its one-class progression, divisors
of a predecessor with exponent a power of s give no new terms up to s*M. -/
theorem covered_predecessor {s M b d t : ℕ} (hs : s.Prime) (hm : M < s)
    (hg : ∀ j : ℕ, 1 ≤ j → j ≤ M → ¬ (s*j+1).Prime)
    (hb : 2 ≤ b) (hd : d ≤ s*M) (hp : d ∣ b^(s^t)-1) : d ∣ b-1 := by
  have hst : 1 ≤ s^t := Nat.one_le_pow _ _ hs.pos
  have hd0 : 0 < d := Nat.pos_of_dvd_of_pos hp
    (Nat.sub_pos_of_lt (one_lt_pow₀ (by omega) (by omega : s^t ≠ 0)))
  refine predecessor_divisor hb hst hp (Nat.Coprime.pow_left t (hs.coprime_iff_not_dvd.mpr ?_))
  rw [Nat.totient_eq_div_primeFactors_mul]
  intro h
  rcases hs.dvd_mul.mp h with h|h
  · let Q := ∏ p ∈ d.primeFactors, p
    have he : d / Q * Q = d := Nat.div_mul_cancel (Nat.prod_primeFactors_dvd d)
    have hsd : s ∣ d := he ▸ (dvd_mul_of_dvd_left h Q : s ∣ d / Q * Q)
    have hsQ : s ∣ Q := Finset.dvd_prod_of_mem (fun p : ℕ => p)
      (Nat.mem_primeFactors.mpr ⟨hs,hsd,hd0.ne'⟩)
    have hsq : s*s ∣ d := he ▸ Nat.mul_dvd_mul h hsQ
    exact (Nat.mul_lt_mul_of_pos_left hm hs.pos).not_ge ((Nat.le_of_dvd hd0 hsq).trans hd)
  · obtain ⟨l,hl,hl'⟩ := (hs.prime.dvd_finsetProd_iff (fun p : ℕ => p-1)).mp h
    obtain ⟨j,hj⟩ := hl'
    obtain ⟨hpl,hld,_⟩ := Nat.mem_primeFactors.mp hl
    have h2 := hpl.two_le
    have hj0 : 1 ≤ j := by
      by_contra! h0
      rw [show j = 0 by omega, mul_zero] at hj
      omega
    have hle := (Nat.le_of_dvd hd0 hld).trans hd
    have hjm : j ≤ M := Nat.le_of_mul_le_mul_left (by omega : s*j ≤ s*M) hs.pos
    exact hg j hj0 hjm (by rwa [show s*j+1 = l by omega])

/-- The cutoff can exceed every fixed multiple of the prime s, for
arbitrarily large s. The same s works for every base and power of s. -/
theorem proportional_cutoff (M N : ℕ) :
    ∃ s > N, s.Prime ∧ ∀ b d t : ℕ, 2 ≤ b → d ≤ s*M → d ∣ b^(s^t)-1 → d ∣ b-1 := by
  let P := (M+1).factorial
  have : NeZero P := ⟨(Nat.factorial_pos _).ne'⟩
  obtain ⟨s,hs,hprime,he⟩ := Nat.forall_exists_prime_gt_and_eq_mod
    (show IsUnit (1 : ZMod P) from isUnit_one) (max M N)
  obtain ⟨hms,hns⟩ := max_lt_iff.mp hs
  have hu : 1*s ≡ 1 [MOD P] := by
    rw [one_mul, ← ZMod.natCast_eq_natCast_iff, Nat.cast_one]
    exact he
  have hc : ∀ j : ℕ, 1 ≤ j → j ≤ M →
      ∃ l : ℕ, 1 < l ∧ l ≤ s ∧ l ∣ P ∧ l ∣ 1+j := by
    intro j hj hjm
    exact ⟨1+j,by omega,by omega,Nat.dvd_factorial (by omega) (by omega : 1+j ≤ M+1),dvd_rfl⟩
  exact ⟨s,hns,hprime,fun _ _ _ => covered_predecessor hprime hms (covered_progression hu hc)⟩

#print covered_progression
#print axioms covered_progression
#print covered_predecessor
#print axioms covered_predecessor
#print proportional_cutoff
#print axioms proportional_cutoff

/-- For prime s all divisors of the predecessor through s−1 divide p−1,
even though the predecessor is composite. -/
theorem square_exponent_barrier {p s : ℕ} (hp : 2 ≤ p) (hs : s.Prime) :
    2 ≤ p^(s^2)-1 ∧ ¬(p^(s^2)-1).Prime ∧
    ∀ d : ℕ, d < s → d ∣ p^(s^2)-1 → d ∣ p-1 := by
  have h2 := hs.two_le
  have hlt : s < s^2 := by nlinarith
  have hps : 4 ≤ p^s := by
    have := Nat.pow_le_pow_left hp 2
    exact le_trans this (Nat.pow_le_pow_right (by omega) h2)
  have hpow := Nat.pow_lt_pow_right (by omega : 1 < p) hlt
  refine ⟨by omega, Nat.not_prime_of_dvd_of_lt
    (Nat.pow_sub_one_dvd_pow_sub_one p (dvd_pow_self s (by decide : 2 ≠ 0))) (by omega) (by omega),?_⟩
  intro d hd hdv
  have hpos := Nat.pos_of_dvd_of_pos hdv (by omega)
  have htot := Nat.totient_pos.mpr hpos
  have hne : ¬s ∣ d.totient := fun h =>
    (lt_of_le_of_lt (Nat.totient_le d) hd).not_ge (Nat.le_of_dvd htot h)
  exact predecessor_divisor hp (by omega) hdv ((hs.coprime_iff_not_dvd.mpr hne).pow_left 2)

/-- Arbitrarily large square exponents defeat every fixed predecessor
cutoff in the binary family, even with no cutoff on divisors of 2^k. -/
theorem binary_cutoff (D N : ℕ) :
    ∃ k > N, 2 ≤ 2^k-1 ∧ ¬(2^k-1).Prime ∧ ∀ u d : ℕ,
      u ∣ 2^k → d ≤ D → d ∣ 2^k-1 → Nat.Coprime (a u) (a d) := by
  obtain ⟨s,hs,hprime⟩ := Nat.exists_infinite_primes (D+N+1)
  obtain ⟨h2,hc,hd⟩ := square_exponent_barrier (by decide : 2 ≤ 2) hprime
  refine ⟨s^2,by nlinarith,h2,hc,?_⟩
  intro u d _ hle hdv
  have h1 : d=1 := Nat.eq_one_of_dvd_one (hd d (by omega) hdv)
  rw [h1,show a 1=1 by rfl]
  simp

/-- Characterize bases for which a fixed collection of predecessor
divisors can supply a shared term factor for every large exponent with
composite predecessor. -/
theorem power_cutoff_iff {p : ℕ} (hp : 2 ≤ p) :
    (∃ D N : ℕ, ∀ k > N, 2 ≤ p^k-1 → ¬(p^k-1).Prime →
       ∃ u d : ℕ, u ∣ p^k ∧ d ≤ D ∧ d ∣ p^k-1 ∧ ¬Nat.Coprime (a u) (a d)) ↔
    ∃ j : ℕ, ¬Nat.Coprime (a (p^j)) (a (p-1)) := by
  constructor
  · rintro ⟨D,N,h⟩
    obtain ⟨s,hs,hprime⟩ := Nat.exists_infinite_primes (D+N+1)
    obtain ⟨h2,hc,hd⟩ := square_exponent_barrier hp hprime
    obtain ⟨u,d,hu,hle,hdv,hne⟩ := h (s^2) (by nlinarith) h2 hc
    exact ⟨s^2,fun hh => hne (Nat.Coprime.of_dvd (term_dvd hu)
      (term_dvd (hd d (by omega) hdv)) hh)⟩
  · rintro ⟨j,hj⟩
    refine ⟨p-1,j,fun k hk _ _ => ⟨p^j,p-1,pow_dvd_pow _ hk.le,le_rfl,?_,hj⟩⟩
    simpa only [one_pow] using Nat.sub_dvd_pow_sub_pow p 1 k

end Cutoffs

#print predecessor_divisor
#print axioms predecessor_divisor
#print square_exponent_barrier
#print axioms square_exponent_barrier
#print binary_cutoff
#print axioms binary_cutoff
#print power_cutoff_iff
#print axioms power_cutoff_iff


section Inverse

/-- A uniform bound on the recurrence moduli bounds the total increase
over any interval of indices beyond the initial entries. -/
theorem interval_moduli {b n M : ℕ} (hb : 2 ≤ b) (hn : b ≤ n)
    (hm : ∀ i, b < i → i ≤ n → i.properDivisors.lcm a ≤ M) :
    a n ≤ a b + (n - b) * M := by
  induction n, hn using Nat.le_induction with
  | base => simp
  | succ n hn ih =>
    have h := ih fun i hi hi' => hm i hi (by omega)
    have he : n + 1 - b = (n - b) + 1 := by omega
    have hl := hm (n+1) (by omega) le_rfl
    have hd := Nat.div_mul_le_self (a n) ((n+1).properDivisors.lcm a)
    rw [recurrence (n+1) (by omega), Nat.add_sub_cancel, add_mul, one_mul,
        he, add_mul, one_mul]
    omega

/-- If a jump occurs, an inverse representative from the two adjacent
moduli must occur in a short interval determined by earlier terms. -/
theorem inverse_interval {n b C D v M : ℕ}
    (hb : 2 ≤ b) (hn : b < n)
    (hm : ∀ i, b < i → i < n → i.properDivisors.lcm a ≤ M)
    (hc : C ∣ a n) (hd : D ∣ a (n-1))
    (hv : C*v ≡ 1 [MOD D]) (hlt : v < D)
    (hj : a n = a (n-1) + 1) :
    ∃ t : ℕ, a b < C * (v + D*t) ∧
      C * (v + D*t) ≤ a b + (n-1-b)*M + 1 := by
  obtain ⟨k,hk⟩ := hc
  have hck : C*k ≡ 1 [MOD D] := by
    rw [← hk, hj]
    simpa only [zero_add] using (Nat.modEq_zero_iff_dvd.mpr hd).add_right 1
  have hkv : k ≡ v [MOD D] := calc
    k = 1*k := by simp
    _ ≡ C*v*k [MOD D] := hv.symm.mul_right k
    _ = C*k*v := by ac_rfl
    _ ≡ 1*v [MOD D] := hck.mul_right v
    _ = v := by simp
  have hrep : v + D * (k / D) = k := by
    conv_lhs => lhs; rw [← Nat.mod_eq_of_modEq hkv hlt]
    exact Nat.mod_add_div k D
  have he := interval_moduli (n:=n-1) (M:=M) hb (by omega)
    (fun i hi h => hm i hi (by omega))
  refine ⟨k / D,?_⟩
  rw [hrep, ← hk]
  exact ⟨term_strictMono hn,by omega⟩


/-- The recurrence modulus uses only the maximal proper divisors. -/
theorem cofactor_modulus {n : ℕ} (hn : 0 < n) :
    n.properDivisors.lcm a = (n.primeFactors.image (n / ·)).lcm a := by
  apply Nat.dvd_antisymm
  · apply Finset.lcm_dvd
    intro d hd
    obtain ⟨⟨c,hc⟩,hlt⟩ := Nat.mem_properDivisors.mp hd
    have hc1 : c ≠ 1 := by rintro rfl; simp_all
    obtain ⟨p,hp,t,ht⟩ := Nat.exists_prime_and_dvd hc1
    have heq : n = d*t*p := by rw [hc,ht]; ac_rfl
    have hmem : p ∈ n.primeFactors :=
      Nat.mem_primeFactors.mpr ⟨hp, heq ▸ dvd_mul_left _ _, hn.ne'⟩
    have hdv : d ∣ n / p := by
      rw [heq,Nat.mul_div_cancel _ hp.pos]
      exact dvd_mul_right _ _
    exact dvd_trans (term_dvd hdv) (Finset.dvd_lcm (Finset.mem_image_of_mem _ hmem))
  · apply Finset.lcm_dvd
    intro d hd
    obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hd
    obtain ⟨hprime,hdiv,_⟩ := Nat.mem_primeFactors.mp hp
    exact Finset.dvd_lcm (Nat.mem_properDivisors.mpr
      ⟨Nat.div_dvd_of_dvd hdiv,Nat.div_lt_self hn hprime.one_lt⟩)

/-- Deduct the shared part forced by all earlier indices, even when
only upper bounds on the individual terms are available. -/
theorem shared_lcm (s : Finset ℕ) (j : ℕ) :
    s.lcm (fun i => a (j.gcd i)) * (insert j s).lcm a ∣ a j * s.lcm a := by
  have hs : s.lcm (fun i => a (j.gcd i)) ∣ (a j).gcd (s.lcm a) := by
    apply Finset.lcm_dvd
    intro i hi
    exact Nat.dvd_gcd (term_dvd (Nat.gcd_dvd_left _ _))
      (dvd_trans (term_dvd (Nat.gcd_dvd_right _ _)) (Finset.dvd_lcm hi))
  rw [Finset.lcm_insert,← Nat.gcd_mul_lcm (a j) (s.lcm a)]
  exact mul_dvd_mul hs dvd_rfl

private theorem bracket_aux {C D Y : ℕ} (h v k l : ℕ)
    (hv : 0 < v) (hdet : v*k = h*l+1) (hlo : h*C ≤ v*D)
    (hhi : l*D < k*C) (hl : l ≤ Y) :
    ∃ h v k l : ℕ, 0 < v ∧ v*k = h*l+1 ∧ h*C ≤ v*D ∧
      l*D < k*C ∧ l ≤ Y ∧ Y < l+v := by
  by_cases hstop : Y < l+v
  · exact ⟨h,v,k,l,hv,hdet,hlo,hhi,hl,hstop⟩
  by_cases hmid : (h+k)*C ≤ (v+l)*D
  · exact bracket_aux (Y:=Y) (h+k) (v+l) k l (by omega)
      (by nlinarith only [hdet]) hmid hhi hl
  · exact bracket_aux (Y:=Y) h v (h+k) (v+l) hv
      (by nlinarith only [hdet]) hlo (lt_of_not_ge hmid) (by omega)
termination_by (Y-l,v*D-h*C)
decreasing_by
  · right
    simp only [add_mul] at *
    omega
  · left
    omega

/-- Bracket D/C by neighbors, with equality assigned to the lower one.
The initial upper vector has zero denominator. -/
theorem neighbor_exists {C D : ℕ} (hc : 0 < C) (Y : ℕ) :
    ∃ h v k l : ℕ, 0 < v ∧ v*k = h*l+1 ∧ h*C ≤ v*D ∧
      l*D < k*C ∧ l ≤ Y ∧ Y < l+v := by
  exact bracket_aux 0 1 1 0 (by decide) (by decide) (by simp) (by simpa) (by omega)

/-- A certificate for the minimum positive difference C*x-D*y in the
given denominator range. The upper neighbor (k,l) attains the bound. -/
theorem neighbor_gap {C D h v k l x y : ℕ}
    (hc : 0 < C) (hv : 0 < v)
    (hdet : v*k = h*l+1) (hlo : h*C ≤ v*D) (hhi : l*D < k*C)
    (hsize : y < l+v) (hxy : D*y < C*x) :
    k*C - l*D ≤ C*x - D*y := by
  have ha : h*y+1 ≤ v*x := by
    apply Nat.succ_le_of_lt
    apply lt_of_mul_lt_mul_left _ hc.le
    nlinarith only [Nat.mul_le_mul_right y hlo, Nat.mul_lt_mul_of_pos_left hxy hv]
  have hb : k*y ≤ l*x := by
    by_contra! hlt
    nlinarith only [Nat.mul_le_mul_left l ha,
      Nat.mul_le_mul_left v (Nat.succ_le_of_lt hlt), congrArg (· * y) hdet, hsize]
  have h1 : (h*y+1)*(k*C-l*D) ≤ v*x*(k*C-l*D) :=
    Nat.mul_le_mul_right _ ha
  have h2 : k*y*(v*D-h*C) ≤ l*x*(v*D-h*C) := Nat.mul_le_mul_right _ hb
  simp only [Nat.mul_sub_left_distrib] at h1 h2
  have h3 := Nat.sub_add_cancel (Nat.mul_le_mul_left (h*y+1) hhi.le)
  have h4 := Nat.sub_add_cancel (Nat.mul_le_mul_left (v*x) hhi.le)
  have h5 := Nat.sub_add_cancel (Nat.mul_le_mul_left (k*y) hlo)
  have h6 := Nat.sub_add_cancel (Nat.mul_le_mul_left (l*x) hlo)
  have hf : k*C + D*y ≤ C*x + l*D := by
    nlinarith only [h1,h2,h3,h4,h5,h6,congrArg (· * (C*x)) hdet,
      congrArg (· * (D*y)) hdet]
  omega

/-- Use any pair of bounding fractions with determinant one to exclude
small increments. No coprimality of the term divisors C and D is assumed. -/
theorem certified_gap {n b C D h v k l M : ℕ}
    (hb : 2 ≤ b) (hn : b < n)
    (hm : ∀ i, b < i → i < n → i.properDivisors.lcm a ≤ M)
    (hc : C ∣ a n) (hd : D ∣ a (n-1)) (hv : 0 < v)
    (hdet : v*k = h*l+1) (hlo : h*C ≤ v*D) (hhi : l*D < k*C)
    (hsize : a b + (n-1-b)*M < D*(l+v)) :
    k*C - l*D ≤ a n - a (n-1) := by
  have hc' : 0 < C := Nat.pos_of_dvd_of_pos hc (term_pos n (by omega))
  obtain ⟨x,hx⟩ := hc
  obtain ⟨y,hy⟩ := hd
  have hxy := term_strictMono (show n-1<n by omega)
  have he := interval_moduli (n:=n-1) (M:=M) hb (by omega)
    (fun i hi h => hm i hi (by omega))
  rw [hy] at he
  rw [hy,hx] at hxy ⊢
  exact neighbor_gap hc' hv hdet hlo hhi
    (lt_of_mul_lt_mul_left (lt_of_le_of_lt he hsize) (Nat.zero_le D)) hxy

end Inverse

#print interval_moduli
#print axioms interval_moduli
#print inverse_interval
#print axioms inverse_interval
#print cofactor_modulus
#print axioms cofactor_modulus
#print shared_lcm
#print axioms shared_lcm
#print neighbor_exists
#print axioms neighbor_exists
#print neighbor_gap
#print axioms neighbor_gap
#print certified_gap
#print axioms certified_gap


section Progressions

/-- The finite prime-in-progressions input for one of the two step sizes. -/
def ProgressionGrid (p k m : ℕ) : Prop :=
  ∀ L : ℕ, 40*p*m ≤ L → L ≤ 47*p*m →
    ∃ t : ℕ, t.Prime ∧ 3 ≤ t ∧ k*(k-1) ∣ t-1 ∧
      L ≤ (k-1)*t ∧ (k-1)*t ≤ L+m

private lemma scaled_product {k t : ℕ} (ht : t.Prime) (h3 : 3 ≤ t)
    (hd : k ∣ t-1) : a k*a t ∣ a (k*t) :=
  (two_terms_coprime ht h3 hd).mul_dvd_of_dvd_of_dvd
    (term_dvd (dvd_mul_right _ _)) (term_dvd (dvd_mul_left _ _))

/-- A sufficiently small increase on an admissible step must copy the prime ratio. -/
theorem progression_step {k p t m : ℕ}
    (hp : 100 ≤ p) (hkp : p ≤ k) (hk : k.Prime)
    (ht : t.Prime) (h3 : 3 ≤ t) (hmt : m ≤ t)
    (hd : k*(k-1) ∣ t-1)
    (hglobal : a (k*t) < (p/10)*(a p*a m))
    (hstep : a (k*t) < a ((k-1)*t)+a p*a m) :
    a (k-1)*a (k*t) = a k*a ((k-1)*t) := by
  obtain ⟨u,hu⟩ := scaled_product (k:=k) ht h3 (dvd_trans (dvd_mul_right _ _) hd)
  obtain ⟨v,hv⟩ := scaled_product (k:=k-1) ht h3 (dvd_trans (dvd_mul_left _ _) hd)
  have hbase := Nat.mul_le_mul (term_strictMono.monotone hkp) (term_strictMono.monotone hmt)
  have hu' : u < p/10 := by
    apply lt_of_mul_lt_mul_left _ (Nat.zero_le (a k*a t))
    rw [← hu,Nat.mul_comm _ (p/10)]
    exact hglobal.trans_le (Nat.mul_le_mul_left _ hbase)
  have hid (n : ℕ) : n ≤ a n := by
    induction n with
    | zero => omega
    | succ n ih => have := term_step n; omega
  have hsmall : u ≤ a (k-1) := by have := hid (k-1); omega
  have hinc := prime_increment k (by omega) hk
  have he : u=v := by
    rcases lt_trichotomy u v with he|he|he
    · have hlt := term_strictMono (Nat.mul_lt_mul_of_pos_right
        (show k-1<k by omega) (show 0<t by omega))
      rw [hu,hv,hinc] at hlt
      have hle : (a (k-1)+1)*u ≤ a (k-1)*v := by
        nlinarith only [Nat.mul_le_mul_left (a (k-1)) (show u+1≤v by omega),hsmall]
      nlinarith only [hlt,Nat.mul_le_mul_right (a t) hle]
    · exact he
    · have h1 := Nat.mul_le_mul_right v
        (Nat.mul_le_mul_right (a t) (term_strictMono.monotone (Nat.sub_le k 1)))
      have h2 := Nat.mul_le_mul_left (a k*a t) (show v+1≤u by omega)
      rw [hu,hv] at hstep
      nlinarith only [h1,h2,hbase,hstep]
  rw [hu,hv,he]
  ring

private lemma grid_p {p m L : ℕ} (hp : 100 ≤ p) (hm : 0 < m)
    (hg : ProgressionGrid p p m)
    (hl : 40*p*m ≤ L) (hu : L + m ≤ 47*p*m) :
    ∃ t : ℕ, t.Prime ∧ 3 ≤ t ∧ p*(p-1) ∣ t-1 ∧
      L+m ≤ (p-1)*t ∧ (p-1)*t ≤ L+2*m ∧ m ≤ t ∧ t ≤ 48*m := by
  obtain ⟨t,ht,h3,hd,h1,h2⟩ := hg (L+m) (by omega) hu
  refine ⟨t,ht,h3,hd,h1,by omega,?_,?_⟩
  · by_contra! he
    have he' := Nat.mul_le_mul_right m (Nat.sub_le p 1)
    nlinarith only [h1,hl,he',Nat.mul_le_mul_left (p-1) he.le,hm]
  · apply le_of_mul_le_mul_left _ (show 0 < p-1 by omega)
    have h0 : 47*p+1 ≤ 48*(p-1) := by omega
    nlinarith only [Nat.mul_le_mul_right m h0,h2,hu]

private lemma grid_q {p q m L : ℕ}
    (hpq : 2*p < q) (hq : 10*q ≤ 21*p) (hg : ProgressionGrid p q m)
    (hl : 40*p*m ≤ L) (hu : L ≤ 47*p*m) :
    ∃ t : ℕ, t.Prime ∧ 3 ≤ t ∧ q*(q-1) ∣ t-1 ∧
      L ≤ (q-1)*t ∧ (q-1)*t ≤ L+m ∧ 19*m ≤ t ∧ t ≤ 25*m := by
  obtain ⟨t,ht,h3,hd,h1,h2⟩ := hg L hl hu
  refine ⟨t,ht,h3,hd,h1,h2,?_,?_⟩
  · apply le_of_mul_le_mul_left _ (show 0 < q-1 by omega)
    have h0 : 19*(q-1) ≤ 40*p := by omega
    nlinarith only [Nat.mul_le_mul_right m h0,h1,hl]
  · apply le_of_mul_le_mul_left _ (show 0 < q-1 by omega)
    have h0 : 47*p+1 ≤ 25*(q-1) := by omega
    nlinarith only [Nat.mul_le_mul_right m h0,h2,hu]

private lemma cover_conflict {A B x y r s t u v w : ℕ}
    (hB : 3*(A+1) ≤ B) (hx : 0 < x)
    (hr : r ≤ x) (ht : t ≤ s) (hv : v ≤ u) (hy : y ≤ w)
    (hs : B*s = (B+1)*r) (hu : B*u = (B+1)*t)
    (hw : B*w = (B+1)*v) (h : A*y = (A+1)*x) : False := by
  have hlt : A*(B+1)^3 < (A+1)*B^3 := by
    have hle := Nat.mul_le_mul_right (3*B^2+3*B+1) hB
    nlinarith
  apply (Nat.mul_lt_mul_of_pos_right hlt hx).not_ge
  calc
    _ = B^3*((A+1)*x) := by ring
    _ = B^3*(A*y) := by rw [h]
    _ ≤ B^3*(A*w) := Nat.mul_le_mul_left _ (Nat.mul_le_mul_left _ hy)
    _ = A*B^2*(B*w) := by ring
    _ = A*B^2*(B+1)*v := by rw [hw]; ring
    _ ≤ A*B^2*(B+1)*u := Nat.mul_le_mul_left _ hv
    _ = A*B*(B+1)*(B*u) := by ring
    _ = A*B*(B+1)^2*t := by rw [hu]; ring
    _ ≤ A*B*(B+1)^2*s := Nat.mul_le_mul_left _ ht
    _ = A*(B+1)^2*(B*s) := by ring
    _ = A*(B+1)^3*r := by rw [hs]; ring
    _ ≤ _ := Nat.mul_le_mul_left _ hr

private lemma progression_block {p q m L : ℕ}
    (hp : 100 ≤ p) (hm : 0 < m) (hpp : p.Prime) (hqq : q.Prime)
    (hpq : 2*p < q) (hq : 10*q ≤ 21*p)
    (gp : ProgressionGrid p p m) (gq : ProgressionGrid p q m)
    (hglobal : a (50*p*m) < (p/10)*(a p*a m))
    (hl : 40*p*m ≤ L) (hu : L+34*m ≤ 47*p*m) :
    a L + a p*a m ≤ a (L+64*m) := by
  by_contra! hstep
  obtain ⟨t,ht,ht3,dt,lt,ut,mt,T⟩ := grid_p hp hm gp hl (by omega)
  obtain ⟨r,hr,hr3,dr,lr,ur,mr,R⟩ := grid_q hpq hq gq hl (by omega)
  obtain ⟨s,hs,hs3,ds,ls,us,ms,S⟩ := grid_q (L:=L+17*m) hpq hq gq (by omega) (by omega)
  obtain ⟨z,hz,hz3,dz,lz,uz,mz,Z⟩ := grid_q hpq hq gq (by omega) hu
  have hend : L+64*m ≤ 50*p*m := by
    nlinarith only [hu,Nat.mul_le_mul_right m hp]
  have force (k i : ℕ) (hk : k.Prime) (hi : i.Prime) (h3 : 3 ≤ i) (hki : k*(k-1) ∣ i-1)
      (hpk : p ≤ k) (hmi : m ≤ i) (ha : L ≤ (k-1)*i) (hb : k*i ≤ L+64*m) :
      a (k-1)*a (k*i) = (a (k-1)+1)*a ((k-1)*i) := by
    rw [← prime_increment k (by omega) hk]
    exact progression_step hp hpk hk hi h3 hmi hki
      ((term_strictMono.monotone (hb.trans hend)).trans_lt hglobal)
      ((term_strictMono.monotone hb).trans_lt
        (hstep.trans_le (Nat.add_le_add_right (term_strictMono.monotone ha) _)))
  have eu (k i : ℕ) (h : 1 ≤ k) : k*i=(k-1)*i+i := by
    rw [← Nat.succ_mul,Nat.succ_eq_add_one,Nat.sub_add_cancel h]
  have ep := eu p t (by omega)
  have er := eu q r (by omega)
  have es := eu q s (by omega)
  have ez := eu q z (by omega)
  have hc : Nat.Coprime (a 2) (a p) := two_terms_coprime hpp (by omega)
    (by have := hpp.eq_two_or_odd; omega)
  have hd := Nat.le_of_dvd (term_pos (2*p) (by omega))
    (hc.mul_dvd_of_dvd_of_dvd (term_dvd (dvd_mul_right 2 p))
      (term_dvd (dvd_mul_left p 2)))
  rw [show a 2 = 3 by decide,prime_increment p (by omega) hpp] at hd
  exact cover_conflict
    (hd.trans (term_strictMono.monotone (show 2*p ≤ q-1 by omega)))
    (term_pos ((p-1)*t) (Nat.mul_pos (by omega) (by omega)))
    (term_strictMono.monotone (by omega)) (term_strictMono.monotone (by omega))
    (term_strictMono.monotone (by omega)) (term_strictMono.monotone (by omega))
    (force q r hqq hr hr3 dr (by omega) (by omega) lr (by omega))
    (force q s hqq hs hs3 ds (by omega) (by omega) (by omega) (by omega))
    (force q z hqq hz hz3 dz (by omega) (by omega) (by omega) (by omega))
    (force p t hpp ht ht3 dt le_rfl mt (by omega) (by omega))

/-- Uniform multiplicative growth on a prime progression grid. This uses
no asymptotic hypothesis on the sequence itself. -/
theorem growth_grid {p q m : ℕ} (hp : 100 ≤ p) (hm : 0 < m)
    (hpp : p.Prime) (hqq : q.Prime) (hpq : 2*p < q) (hq : 10*q ≤ 21*p)
    (gp : ProgressionGrid p p m) (gq : ProgressionGrid p q m) :
    (p/10)*(a p*a m) ≤ a (50*p*m) := by
  by_contra! h
  have steps (j : ℕ) (hj : j ≤ p/10) :
      j*(a p*a m) ≤ a (40*p*m+64*j*m) := by
    induction j with
    | zero => simp
    | succ j ih =>
      have hu : 40*p*m+64*j*m+34*m ≤ 47*p*m := by
        have h0 : 40*p+64*j+34 ≤ 47*p := by omega
        nlinarith only [Nat.mul_le_mul_right m h0]
      have hle := progression_block hp hm hpp hqq hpq hq gp gq h (by omega) hu
      rw [show 40*p*m+64*(j+1)*m=40*p*m+64*j*m+64*m by ring,Nat.succ_mul]
      exact (Nat.add_le_add_right (ih (by omega)) _).trans hle
  have h0 : 40*p+64*(p/10) ≤ 50*p := by omega
  exact h.not_ge ((steps _ le_rfl).trans (term_strictMono.monotone
    (by nlinarith only [Nat.mul_le_mul_right m h0])))

end Progressions

#print ProgressionGrid
#print progression_step
#print axioms progression_step
#print growth_grid
#print axioms growth_grid

section Transfer
open Finset
noncomputable section

section HarmonicTransfer

private def hitFree (s : Finset ℕ) (b n : ℕ) : ℝ :=
  ∏ p ∈ s, if n%p = b then (0:ℝ) else 1

private def passWeight (s : Finset ℕ) (n : ℕ) : ℝ :=
  hitFree s 0 n + hitFree s 1 n - hitFree s 0 n * hitFree s 1 n

private def periodLen (s : Finset ℕ) := ∏ p ∈ s, p

private def passCount (s : Finset ℕ) : ℝ :=
  2 * (∏ p ∈ s, ((p:ℝ)-1)) - ∏ p ∈ s, ((p:ℝ)-2)

private lemma hitFree_cases (s : Finset ℕ) (b n : ℕ) :
    hitFree s b n = 1 ∨ (hitFree s b n = 0 ∧ ∃ p ∈ s, n%p=b) := by
  by_cases h : ∃ p ∈ s, n%p=b
  · refine Or.inr ⟨?_,h⟩
    obtain ⟨p,hp,hpb⟩ := h
    exact prod_eq_zero hp (ite_eq_left hpb)
  · push Not at h
    exact Or.inl (prod_eq_one fun p hp => ite_eq_right (h p hp))

private lemma passWeight_nonneg (s : Finset ℕ) (n : ℕ) : 0 ≤ passWeight s n := by
  unfold passWeight
  rcases hitFree_cases s 0 n with h|⟨h,_⟩ <;>
    rcases hitFree_cases s 1 n with k|⟨k,_⟩ <;> rw [h,k] <;> norm_num

private lemma passWeight_mod (s : Finset ℕ) {n m : ℕ}
    (h : ∀ p ∈ s, n%p=m%p) : passWeight s n = passWeight s m := by
  have hh (b : ℕ) : hitFree s b n = hitFree s b m := by
    apply prod_congr rfl
    intro p hp
    rw [h p hp]
  rw [passWeight,passWeight,hh,hh]

private lemma passWeight_one (s : Finset ℕ) {r n : ℕ}
    (hs : ∀ p ∈ s, p.Prime ∧ (a p).minFac = r)
    (hc : Nat.Coprime (a n) (a (n-1))) : passWeight s n = 1 := by
  unfold passWeight
  rcases hitFree_cases s 0 n with h|⟨_,p,hp,hpn⟩
  · rw [h]; ring
  rcases hitFree_cases s 1 n with h|⟨_,q,hq,hqn⟩
  · rw [h]; ring
  have hd : r ∣ a n := by
    rw [← (hs p hp).2]
    exact (Nat.minFac_dvd _).trans (term_dvd (Nat.dvd_of_mod_eq_zero hpn))
  have he : r ∣ a (n-1) := by
    have hq1 := (hs q hq).1.one_lt
    have hm : 1 ≡ n [MOD q] := by rw [Nat.ModEq,Nat.mod_eq_of_lt hq1,hqn]
    rw [← (hs q hq).2]
    exact (Nat.minFac_dvd _).trans (term_dvd hm.dvd')
  have hi : 1 < a p := term_strictMono (hs p hp).1.one_lt
  have hr : r.Prime := (hs p hp).2 ▸ Nat.minFac_prime hi.ne'
  exact False.elim (Nat.Prime.not_coprime_iff_dvd.mpr ⟨r,hr,hd,he⟩ hc)

private lemma passWeight_sum (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime) :
    ∑ n ∈ range (periodLen s), passWeight s n = passCount s := by
  let f := fun (b p n : ℕ) => if n=b then (0:ℝ) else 1
  have hf (b : ℕ) (hb : b ≤ 1) :
      ∑ n ∈ range (periodLen s), hitFree s b n = ∏ p ∈ s, ((p:ℝ)-1) := by
    refine (sum_local_products s hs (f b)).trans (prod_congr rfl ?_)
    intro p hp
    have hbp := hb.trans_lt (hs p hp).one_lt
    have eq (n : ℕ) : f b p n = 1 - if n=b then (1:ℝ) else 0 := by
      unfold f
      split <;> norm_num
    simp [eq,sum_sub_distrib,hbp]
  have hg : ∑ n ∈ range (periodLen s), hitFree s 0 n * hitFree s 1 n =
      ∏ p ∈ s, ((p:ℝ)-2) := by
    simp only [hitFree,← prod_mul_distrib]
    refine (sum_local_products s hs (fun p n => f 0 p n * f 1 p n)).trans
      (prod_congr rfl ?_)
    intro p hp
    have he (n : ℕ) : f 0 p n * f 1 p n =
        1 - (if n=0 then (1:ℝ) else 0) - (if n=1 then (1:ℝ) else 0) := by
      unfold f
      by_cases h : n=0
      · simp [h]
      by_cases h' : n = 1 <;> simp [h,h']
    simp only [he,sum_sub_distrib]
    simp [(hs p hp).one_lt,(hs p hp).pos]
    ring
  simp only [passWeight,sum_sub_distrib,sum_add_distrib,hg,hf 0 (by decide),
    hf 1 le_rfl,passCount]
  ring


private def joinLen (C : Finset ℕ) (g : ℕ → Finset ℕ) :=
  ∏ r ∈ C, periodLen (g r)

private def score (C : Finset ℕ) (g : ℕ → Finset ℕ) (n : ℕ) : ℝ :=
  ∏ r ∈ C, passWeight (g r) n

private lemma period_pos {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) : 0 < periodLen s :=
  prod_pos fun p hp => (hs p hp).pos

private lemma score_mod (C : Finset ℕ) (g : ℕ → Finset ℕ) (i j : ℕ) :
    score C g (i + joinLen C g*j) = score C g i := by
  apply prod_congr rfl
  intro r hr
  apply passWeight_mod
  intro p hp
  have hd : p ∣ joinLen C g*j := dvd_mul_of_dvd_left
    ((dvd_prod_of_mem (fun x : ℕ => x) hp).trans
      (dvd_prod_of_mem (fun t => periodLen (g t)) hr)) _
  rw [Nat.add_mod,Nat.mod_eq_zero_of_dvd hd,add_zero,Nat.mod_mod]

private lemma score_sum (C : Finset ℕ) (g : ℕ → Finset ℕ)
    (hs : ∀ r ∈ C, ∀ p ∈ g r, p.Prime ∧ (a p).minFac = r) :
    ∑ n ∈ range (joinLen C g), score C g n = ∏ r ∈ C, passCount (g r) := by
  induction C using Finset.induction_on with
  | empty => simp [joinLen,score]
  | @insert r C hr ih =>
    have hC := fun t (ht : t ∈ C) => hs t (mem_insert_of_mem ht)
    have hg := hs r (mem_insert_self ..)
    have hp := fun p (h : p ∈ g r) => (hg p h).1
    have hd : (periodLen (g r)).Coprime (joinLen C g) := by
      refine Nat.coprime_prod_left_iff.mpr fun p h =>
        Nat.coprime_prod_right_iff.mpr fun t ht =>
        Nat.coprime_prod_right_iff.mpr fun q hq => ?_
      apply (Nat.coprime_primes (hp _ h) (hC t ht q hq).1).mpr
      rintro rfl
      exact hr (((hC t ht p hq).2.symm.trans (hg p h).2) ▸ ht)
    rw [show joinLen (insert r C) g = joinLen C g * periodLen (g r) by
          simp [joinLen,prod_insert hr,mul_comm], split_blocks,sum_comm,prod_insert hr,
          ← ih hC, mul_sum]
    apply sum_congr rfl
    intro i _
    rw [← passWeight_sum (g r) hp,← full_period (period_pos hp) hd (passWeight (g r)) i,sum_mul]
    apply sum_congr rfl
    intro j _
    rw [show score (insert r C) g (i+joinLen C g*j) =
          passWeight (g r) (i+joinLen C g*j)*score C g (i+joinLen C g*j)
          from prod_insert hr,score_mod]
    congr 1
    apply passWeight_mod
    intro p h
    exact (Nat.mod_mod_of_dvd _ (dvd_prod_of_mem (fun x : ℕ => x) h)).symm

private lemma score_bound {C : Finset ℕ} {g : ℕ → Finset ℕ}
    (hs : ∀ r ∈ C, ∀ p ∈ g r, p.Prime ∧ (a p).minFac = r)
    {X : ℕ} {T : Finset ℕ} (ht : T ⊆ range X)
    (hc : ∀ n ∈ T, Nat.Coprime (a n) (a (n-1))) :
    (T.card:ℝ) ≤ (↑(X / joinLen C g + 1) : ℝ) * ∏ r ∈ C, passCount (g r) := by
  let D := joinLen C g
  have hd : 0 < D := prod_pos fun r hr => period_pos fun p hp => (hs r hr p hp).1
  have hsub : T ⊆ range (D*(X/D+1)) := by
    apply ht.trans
    apply range_mono
    rw [Nat.mul_succ]
    have hx := Nat.div_add_mod X D
    have hh := Nat.mod_lt X hd
    omega
  calc
    _ = ∑ n ∈ T, score C g n := by
      have he (n : ℕ) (hn : n ∈ T) : score C g n = 1 :=
        prod_eq_one fun r hr => passWeight_one (g r) (hs r hr) (hc n hn)
      rw [sum_congr rfl he]
      simp
    _ ≤ ∑ n ∈ range (D*(X/D+1)), score C g n :=
      sum_le_sum_of_subset_of_nonneg hsub fun n _ _ => prod_nonneg fun r _ =>
        passWeight_nonneg (g r) n
    _ = _ := by
      rw [split_blocks]
      simp only [D,score_mod,score_sum C g hs,sum_const,card_range,nsmul_eq_mul]

private def eulerMass (s : Finset ℕ) : ℝ := ∏ p ∈ s, (1+1/((p:ℝ)-1))
private def singleMass (s : Finset ℕ) : ℝ := ∑ p ∈ s, 1/((p:ℝ)-1)
private def mixedMass (s : Finset ℕ) : ℝ := eulerMass s - 1 - singleMass s

private lemma mixed_insert {p : ℕ} {s : Finset ℕ} (h : p ∉ s) :
    mixedMass (insert p s) = mixedMass s + (eulerMass s-1)/((p:ℝ)-1) := by
  simp only [mixedMass,eulerMass,singleMass,sum_insert h,prod_insert h]
  ring

private lemma single_nonneg {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) : 0 ≤ singleMass s := by
  apply sum_nonneg
  intro p h
  have hp : (1:ℝ) < p := by exact_mod_cast (hs p h).one_lt
  exact div_nonneg zero_le_one (sub_nonneg.mpr hp.le)

private lemma mixed_nonneg {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) : 0 ≤ mixedMass s := by
  induction s using Finset.induction_on with
  | empty => simp [mixedMass,eulerMass,singleMass]
  | @insert p s h ih =>
    have ht := fun q (hq : q ∈ s) => hs q (mem_insert_of_mem hq)
    have hp : (1:ℝ) < p := by exact_mod_cast (hs p (mem_insert_self ..)).one_lt
    rw [mixed_insert h]
    exact add_nonneg (ih ht) (div_nonneg (le_trans (single_nonneg ht)
      (sub_nonneg.mp (ih ht))) (sub_nonneg.mpr hp.le))

private def phiProd (s : Finset ℕ) : ℝ := ∏ p ∈ s, ((p:ℝ)-1)

private lemma phi_nonneg {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) : 0 ≤ phiProd s := by
  apply prod_nonneg
  intro p hp
  exact sub_nonneg.mpr (by exact_mod_cast (hs p hp).one_lt.le)

private lemma lower_product {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) :
    phiProd s * (1 - singleMass s) ≤ ∏ p ∈ s, ((p:ℝ)-2) := by
  induction s using Finset.induction_on with
  | empty => simp [phiProd,singleMass]
  | @insert p s h ih =>
    have ht := fun q (hq : q ∈ s) => hs q (mem_insert_of_mem hq)
    have hp : (2:ℝ) ≤ p := by exact_mod_cast (hs p (mem_insert_self ..)).two_le
    have hn : (p:ℝ)-1 ≠ 0 := by linarith
    rw [prod_insert h,show phiProd (insert p s) = ((p:ℝ)-1)*phiProd s from prod_insert h,
        show singleMass (insert p s) = 1/((p:ℝ)-1)+singleMass s from sum_insert h]
    refine le_trans ?_ (mul_le_mul_of_nonneg_left (ih ht) (sub_nonneg.mpr hp))
    have he : ((p:ℝ)-1) * phiProd s * (1-(1/((p:ℝ)-1)+singleMass s)) =
        ((p:ℝ)-2)*(phiProd s*(1-singleMass s))-phiProd s*singleMass s := by
      field_simp
      ring
    rw [he]
    exact sub_le_self _ (mul_nonneg (phi_nonneg ht) (single_nonneg ht))

private lemma passCount_nonneg {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) :
    0 ≤ passCount s := by
  rw [← passWeight_sum s hs]
  exact sum_nonneg fun n _ => passWeight_nonneg s n

private lemma one_group {s : Finset ℕ} (hs : ∀ p ∈ s, p.Prime) :
    passCount s * (2+mixedMass s) ≤ 2*periodLen s := by
  have ht : phiProd s * eulerMass s = periodLen s := by
    rw [phiProd,eulerMass,← prod_mul_distrib,periodLen,Nat.cast_prod]
    refine prod_congr rfl ?_
    intro p hp
    have h : (1:ℝ) < p := by exact_mod_cast (hs p hp).one_lt
    have hn := (sub_pos.mpr h).ne'
    field_simp
    ring
  have hu : passCount s ≤ 2*phiProd s := by
    refine sub_le_self _ (prod_nonneg fun p hp => sub_nonneg.mpr ?_)
    exact_mod_cast (hs p hp).two_le
  have hv : phiProd s * mixedMass s ≤ periodLen s - passCount s := by
    rw [← ht,mixedMass,show passCount s =
      2 * phiProd s - ∏ p ∈ s, ((p:ℝ)-2) from rfl]
    linarith only [lower_product hs]
  linarith only [mul_le_mul_of_nonneg_right hu (mixed_nonneg hs),hv]

private lemma groups_bound (C : Finset ℕ) (g : ℕ → Finset ℕ)
    (hs : ∀ r ∈ C, ∀ p ∈ g r, p.Prime ∧ (a p).minFac = r) :
    (∏ r ∈ C, passCount (g r)) * (2 + ∑ r ∈ C, mixedMass (g r)) ≤
      2 * joinLen C g := by
  induction C using Finset.induction_on with
  | empty => simp [joinLen]
  | @insert r C hr ih =>
    have hC := fun t (ht : t ∈ C) => hs t (mem_insert_of_mem ht)
    have hp := fun p (h : p ∈ g r) => (hs r (mem_insert_self ..) p h).1
    have hm : 0 ≤ ∑ t ∈ C, mixedMass (g t) :=
      sum_nonneg fun t ht => mixed_nonneg fun p h => (hC t ht p h).1
    have hh : 0 ≤ ∏ t ∈ C, passCount (g t) :=
      prod_nonneg fun t ht => passCount_nonneg fun p h => (hC t ht p h).1
    rw [prod_insert hr,sum_insert hr,show joinLen (insert r C) g =
      periodLen (g r) * joinLen C g from prod_insert hr,Nat.cast_mul]
    have hn := passCount_nonneg hp
    have h := mul_le_mul (one_group hp) (ih hC)
      (mul_nonneg hh (by linarith)) (by positivity)
    linarith only [h,mul_nonneg (mul_nonneg hn hh) (mul_nonneg (mixed_nonneg hp) hm)]

private def supportedBy (s : Finset ℕ) (X k : ℕ) : Finset ℕ :=
  (Icc 1 X).filter fun n => n.primeFactors ⊆ s ∧ k ≤ n.primeFactors.card

private def hmass (t : Finset ℕ) : ℝ := ∑ n ∈ t, 1/(n:ℝ)

private lemma hmass_mono {s t : Finset ℕ} (h : s ⊆ t) : hmass s ≤ hmass t :=
  sum_le_sum_of_subset_of_nonneg h (fun n _ _ => by positivity)

private lemma hmass_union (s t : Finset ℕ) : hmass (s ∪ t) ≤ hmass s + hmass t := by
  have h : 0 ≤ hmass (s ∩ t) := sum_nonneg fun _ _ => by positivity
  have he : hmass (s ∪ t) + hmass (s ∩ t) = hmass s + hmass t :=
    sum_union_inter
  linarith

private lemma harmonic_step {p : ℕ} (hp : p.Prime) (s : Finset ℕ) (X k : ℕ) :
    hmass (supportedBy (insert p s) X k) ≤ hmass (supportedBy s X k) +
      hmass (supportedBy s X (k-1))/((p:ℝ)-1) := by
  let A := supportedBy (insert p s) X k
  let U := A.filter fun n => p ∣ n
  let V := supportedBy s X (k-1)
  have sub : A ⊆ supportedBy s X k ∪ U := by
    intro n hn
    by_cases h : p ∣ n
    · exact mem_union_right _ (mem_filter.mpr ⟨hn,h⟩)
    obtain ⟨ht,hs,hk⟩ := mem_filter.mp hn
    refine mem_union_left _ (mem_filter.mpr ⟨ht,?_,hk⟩)
    intro q hq
    exact (mem_insert.mp (hs hq)).resolve_left
      (fun he => h (he ▸ (Nat.mem_primeFactors.mp hq).2.1))
  have aux (n : ℕ) (hn : n ∈ U) : n/p ∈ V ∪ U := by
    obtain ⟨hn',hd⟩ := mem_filter.mp hn
    obtain ⟨ht,hs,hk⟩ := mem_filter.mp hn'
    obtain ⟨hn0,hnX⟩ := mem_Icc.mp ht
    have hm : 0 < n/p := Nat.div_pos (Nat.le_of_dvd hn0 hd) hp.pos
    have ht' : n/p ∈ Icc 1 X := mem_Icc.mpr ⟨hm,(Nat.div_le_self n p).trans hnX⟩
    have hs' : (n/p).primeFactors ⊆ insert p s :=
      (Nat.primeFactors_mono (Nat.div_dvd_of_dvd hd) (by omega)).trans hs
    have he : n.primeFactors = insert p (n/p).primeFactors := by
      calc
        _ = (p*(n/p)).primeFactors := by rw [Nat.mul_div_cancel' hd]
        _ = _ := by rw [Nat.primeFactors_mul hp.ne_zero hm.ne',hp.primeFactors]
                    simp
    rw [he] at hk
    by_cases h : p ∣ n/p
    · rw [insert_eq_of_mem (Nat.mem_primeFactors.mpr ⟨hp,h,hm.ne'⟩)] at hk
      exact mem_union_right _ (mem_filter.mpr ⟨mem_filter.mpr ⟨ht',hs',hk⟩,h⟩)
    refine mem_union_left _ (mem_filter.mpr ⟨ht',?_,?_⟩)
    · intro q hq
      exact (mem_insert.mp (hs' hq)).resolve_left
        (fun eq => h (eq ▸ (Nat.mem_primeFactors.mp hq).2.1))
    · have := card_insert_le p (n/p).primeFactors
      omega
  have hsum : (p:ℝ) * hmass U ≤ hmass (V ∪ U) := by
    rw [hmass,mul_sum]
    apply sum_le_sum_of_injOn (fun n : ℕ => n/p)
    · intro i hi j hj he
      exact (Nat.mul_div_cancel' (mem_filter.mp hi).2).symm.trans
        ((congrArg (p * ·) he).trans (Nat.mul_div_cancel' (mem_filter.mp hj).2))
    · exact image_subset_iff.mpr aux
    · intro n hn
      have he : (p:ℝ)*(↑(n/p):ℝ) = n := by
        exact_mod_cast Nat.mul_div_cancel' (mem_filter.mp hn).2
      have h : 0 < (p:ℝ) := by exact_mod_cast hp.pos
      change p*(1/(n:ℝ)) ≤ 1/(↑(n/p):ℝ)
      rw [← he,← mul_div_assoc,mul_div_mul_left _ _ h.ne']
    · intros
      positivity
  have hh : hmass U ≤ hmass V/((p:ℝ)-1) := by
    have ht : (1:ℝ) < p := by exact_mod_cast hp.one_lt
    rw [le_div_iff₀ (sub_pos.mpr ht)]
    linarith only [hsum,hmass_union V U]
  exact (hmass_mono sub).trans ((hmass_union _ U).trans
    (add_le_add (le_refl _) hh))

private lemma harmonic_bounds (s : Finset ℕ) (hs : ∀ p ∈ s, p.Prime) (X : ℕ) :
    hmass (supportedBy s X 0) ≤ eulerMass s ∧
    hmass (supportedBy s X 1) ≤ eulerMass s - 1 ∧
    hmass (supportedBy s X 2) ≤ mixedMass s := by
  induction s using Finset.induction_on with
  | empty =>
    have h1 (k n : ℕ) (h : n ∈ supportedBy ∅ X k) : n = 1 ∧ k = 0 := by
      obtain ⟨ht,hs,hk⟩ := mem_filter.mp h
      have hn := (mem_Icc.mp ht).1
      have he : n = 1 := by
        by_contra hu
        exact notMem_empty _ (hs (Nat.mem_primeFactors.mpr
          ⟨Nat.minFac_prime hu,Nat.minFac_dvd _,by omega⟩))
      simp [he] at hk
      exact ⟨he,hk⟩
    have h0 : supportedBy ∅ X 0 ⊆ {1} :=
      fun n hn => mem_singleton.mpr (h1 _ n hn).1
    have he (k : ℕ) (hk : 0 < k) : supportedBy ∅ X k = ∅ :=
      eq_empty_iff_forall_notMem.mpr fun n hn => hk.ne' (h1 _ n hn).2
    refine ⟨(hmass_mono h0).trans ?_,?_,?_⟩ <;>
      simp [hmass,eulerMass,mixedMass,singleMass,he 1 (by decide),he 2 (by decide)]
  | @insert p s h ih =>
    have hp := hs p (mem_insert_self ..)
    have ht : (1:ℝ) < p := by exact_mod_cast hp.one_lt
    have hn := sub_nonneg.mpr ht.le
    obtain ⟨ha,hb,hc⟩ := ih (fun q hq => hs q (mem_insert_of_mem hq))
    rw [mixed_insert h,show eulerMass (insert p s) =
      (1+1/((p:ℝ)-1))*eulerMass s from prod_insert h]
    refine ⟨(harmonic_step hp s X 0).trans ?_,(harmonic_step hp s X 1).trans ?_,
      (harmonic_step hp s X 2).trans ?_⟩
    · exact (add_le_add ha (div_le_div_of_nonneg_right ha hn)).trans_eq (by ring)
    · exact (add_le_add hb (div_le_div_of_nonneg_right ha hn)).trans_eq (by ring)
    · exact add_le_add hc (div_le_div_of_nonneg_right hb hn)

private lemma mass_union_bound (C : Finset ℕ) (g : ℕ → Finset ℕ) (Y : ℕ)
    (hs : ∀ r ∈ C, ∀ p ∈ g r, p.Prime ∧ (a p).minFac = r) :
    hmass (C.biUnion fun r => supportedBy (g r) Y 2) ≤ ∑ r ∈ C, mixedMass (g r) := by
  induction C using Finset.induction_on with
  | empty => simp [hmass]
  | @insert r C hr ih =>
    rw [biUnion_insert,sum_insert hr]
    apply (hmass_union _ _).trans
    exact add_le_add (harmonic_bounds (g r)
      (fun p hp => (hs r (mem_insert_self ..) p hp).1) Y).2.2
        (ih fun t ht => hs t (mem_insert_of_mem ht))

/-- Each mixed index with a prime-power value adds its full reciprocal
to the multiplier in a bound for all coprime adjacent terms. The same M
works at every counting endpoint X once the finite set V is fixed. -/
theorem harmonic_transfer (V : Finset ℕ)
    (hv : ∀ n ∈ V, 0 < n ∧ 2 ≤ n.primeFactors.card ∧ IsPrimePow (a n)) :
    ∃ M : ℕ, 0 < M ∧ ∀ (X : ℕ) (T : Finset ℕ), T ⊆ range X →
      (∀ n ∈ T, Nat.Coprime (a n) (a (n-1))) →
      (T.card:ℝ) * (2 + ∑ n ∈ V, 1/(n:ℝ)) ≤ 2*((X:ℝ)+M) := by
  let Y := V.sup id
  let C := V.image fun n => (a n).minFac
  let g := fun r : ℕ => (littlePrimes Y).filter fun p => (a p).minFac = r
  have hs : ∀ r ∈ C, ∀ p ∈ g r, p.Prime ∧ (a p).minFac = r :=
    fun _ _ _ h => ⟨(mem_filter.mp (mem_filter.mp h).1).2,(mem_filter.mp h).2⟩
  have hsub : V ⊆ C.biUnion fun r => supportedBy (g r) Y 2 := by
    intro n hn
    obtain ⟨hn0,hk,ha⟩ := hv n hn
    have hy : n ≤ Y := le_sup (f := id) hn
    refine mem_biUnion.mpr ⟨(a n).minFac,mem_image_of_mem _ hn,
      mem_filter.mpr ⟨mem_Icc.mpr ⟨hn0,hy⟩,?_,hk⟩⟩
    intro p hp
    obtain ⟨hpr,hd,_⟩ := Nat.mem_primeFactors.mp hp
    have hle := (Nat.le_of_dvd hn0 hd).trans hy
    refine mem_filter.mpr ⟨mem_filter.mpr ⟨mem_Icc.mpr ⟨hpr.pos,hle⟩,hpr⟩,?_⟩
    have hp1 : 1 < a p := term_strictMono hpr.one_lt
    have hn1 : 1 < a n := hp1.trans_le (term_strictMono.monotone (Nat.le_of_dvd hn0 hd))
    have hu : (a p).minFac ∈ (a n).primeFactors := Nat.mem_primeFactors.mpr
      ⟨Nat.minFac_prime hp1.ne',(Nat.minFac_dvd _).trans (term_dvd hd),by omega⟩
    have hw : (a n).minFac ∈ (a n).primeFactors := Nat.mem_primeFactors.mpr
      ⟨Nat.minFac_prime hn1.ne',Nat.minFac_dvd _,by omega⟩
    obtain ⟨r,hr⟩ := card_eq_one.mp (isPrimePow_iff_card_primeFactors_eq_one.mp ha)
    rw [hr,mem_singleton] at hu hw
    exact hu.trans hw.symm
  let D := joinLen C g
  have hd : 0 < D := prod_pos fun r hr => period_pos fun p hp => (hs r hr p hp).1
  refine ⟨D,hd,?_⟩
  intro X T ht hc
  have hu : (∑ n ∈ V, 1/(n:ℝ)) ≤ ∑ r ∈ C, mixedMass (g r) :=
    (hmass_mono hsub).trans (mass_union_bound C g Y hs)
  have hi : 0 ≤ ∑ n ∈ V, 1/(n:ℝ) := sum_nonneg fun _ _ => by positivity
  have hj : 0 ≤ ∏ r ∈ C, passCount (g r) :=
    prod_nonneg fun r hr => passCount_nonneg fun p hp => (hs r hr p hp).1
  have hh : (↑(X/D+1):ℝ)*D ≤ (X:ℝ)+D := by
    exact_mod_cast (show (X/D+1)*D ≤ X+D by
      rw [Nat.succ_mul]
      exact Nat.add_le_add_right (Nat.div_mul_le_self X D) _)
  calc
    _ ≤ (↑(X/D+1):ℝ) * (∏ r ∈ C, passCount (g r)) * (2 + ∑ r ∈ C, mixedMass (g r)) :=
      mul_le_mul (score_bound hs ht hc) (add_le_add (le_refl _) hu)
        (by positivity) (by positivity)
    _ ≤ (↑(X/D+1):ℝ) * (2*D) := by
      rw [mul_assoc]
      exact mul_le_mul_of_nonneg_left (groups_bound C g hs) (by positivity)
    _ ≤ _ := by linarith only [hh]

end HarmonicTransfer

#print harmonic_transfer
#print axioms harmonic_transfer

open scoped Topology
open Filter

/-- Divergence is a sufficient condition, not an assertion that such values occur. -/
theorem jumps_zero_of_divergent_mixed
    (h : ∀ B : ℝ, ∃ V : Finset ℕ,
      (∀ n ∈ V, 0 < n ∧ 2 ≤ n.primeFactors.card ∧ IsPrimePow (a n)) ∧
      B < ∑ n ∈ V, 1/(n:ℝ)) :
    Tendsto (fun X : ℕ =>
      (((Ico 1 (1+X)).filter fun n : ℕ => a n = a (n-1)+1).card : ℝ) / X)
      atTop (𝓝 0) := by
  rw [Metric.tendsto_nhds]
  intro ε hε
  obtain ⟨V,hv,hb⟩ := h (4/ε)
  obtain ⟨M,hm,hM⟩ := harmonic_transfer V hv
  filter_upwards [eventually_ge_atTop (M+1)] with X hx
  have hpos : 0 < (X:ℝ) := Nat.cast_pos.mpr (by omega)
  let T := (Ico 1 (1+X)).filter fun n : ℕ => a n = a (n-1)+1
  have ht : T ⊆ range (1+X) := fun _ hh =>
    mem_range.mpr (mem_Ico.mp (mem_filter.mp hh).1).2
  have hc (n : ℕ) (hn : n ∈ T) : Nat.Coprime (a n) (a (n-1)) := by
    rw [(mem_filter.mp hn).2]
    simp
  have hu := hM _ _ ht hc
  push_cast at hu
  have hh : (M:ℝ)+1 ≤ X := by exact_mod_cast hx
  have hb' := (div_lt_iff₀ hε).mp hb
  rw [Real.dist_eq,sub_zero,abs_of_nonneg (by positivity)]
  change (T.card:ℝ) / X < ε
  rw [div_lt_iff₀ hpos]
  by_contra! hn
  have hg : 0 < 2 + ∑ n ∈ V, 1/(n:ℝ) := by positivity
  linarith only [hu,hh,mul_le_mul_of_nonneg_right hn hg.le,
    mul_lt_mul_of_pos_right hb' hpos,mul_pos hε hpos]

#print jumps_zero_of_divergent_mixed
#print axioms jumps_zero_of_divergent_mixed

end
end Transfer

section ThreeModuli

/-- A positive combination of two increments and the middle value.
The linear identity forces that combination to be a multiple of C*D*F. -/
theorem three_moduli_gap {C D F u v w k h s l H U G : ℕ}
    (hc : C ∣ u) (hd : D ∣ v) (hf : F ∣ w) (hw : w ≤ v) (hu : v < u)
    (hk : 0 < k) (he : k*D*F = h*C*D+s+l*C*F)
    (hH : v-w ≤ H) (hU : v ≤ U)
    (hb : k*D*F*G + h*C*D*H + s*U < C*D*F) :
    G < u-v := by
  let E := k*D*F*(u-v) + h*C*D*(v-w) + s*v
  have eq : E + (l*C*F*v + h*C*D*w) = k*D*F*u := by
    unfold E
    have h1 := congrArg (fun x => k*D*F*x) (Nat.sub_add_cancel hu.le)
    have h2 := congrArg (fun x => h*C*D*x) (Nat.sub_add_cancel hw)
    have h3 := congrArg (fun x => x*v) he
    linarith only [h1,h2,h3]
  have hdv : C*D*F ∣ l*C*F*v := by
    obtain ⟨d,rfl⟩ := hd
    exact ⟨l*d,by ring⟩
  have hfw : C*D*F ∣ h*C*D*w := by
    obtain ⟨f,rfl⟩ := hf
    exact ⟨h*f,by ring⟩
  have hcu : C*D*F ∣ k*D*F*u := by
    obtain ⟨c,rfl⟩ := hc
    exact ⟨k*c,by ring⟩
  have hdE : C*D*F ∣ E := by
    rw [Nat.dvd_add_iff_left (dvd_add hdv hfw),eq]
    exact hcu
  have hd0 : 0 < D := Nat.pos_of_dvd_of_pos (dvd_mul_of_dvd_left
    (dvd_mul_left D C) F) (Nat.zero_le _ |>.trans_lt hb)
  have hf0 : 0 < F := Nat.pos_of_dvd_of_pos (dvd_mul_left F _)
    (Nat.zero_le _ |>.trans_lt hb)
  have hpos : 0 < E := by
    have h0 := Nat.sub_pos_of_lt hu
    unfold E
    positivity
  by_contra! hg
  exact hb.not_ge ((Nat.le_of_dvd hpos hdE).trans (Nat.add_le_add
    (Nat.add_le_add (Nat.mul_le_mul_left _ hg) (Nat.mul_le_mul_left _ hH))
    (Nat.mul_le_mul_left _ hU)))

/-- Only need a local increment bound after the earlier modulus F and a
global bound on the term just before the proposed jump. -/
theorem certified_triple {C D F b t n M L k h s l G : ℕ}
    (hb : 2 ≤ b) (hbn : b < n) (ht : 2 ≤ t) (htn : t < n)
    (hc : C ∣ a n) (hd : D ∣ a (n-1)) (hf : F ∣ a t)
    (hm : ∀ i, b < i → i < n → i.properDivisors.lcm a ≤ M)
    (hl : ∀ i, t < i → i < n → i.properDivisors.lcm a ≤ L)
    (hk : 0 < k) (he : k*D*F = h*C*D+s+l*C*F)
    (hu : k*D*F*G + h*C*D*((n-1-t)*L) + s*(a b+(n-1-b)*M) < C*D*F) :
    G < a n - a (n-1) := by
  have hU := interval_moduli (n:=n-1) hb (by omega)
    (fun i hi hi' => hm i hi (by omega))
  have hH := interval_moduli (n:=n-1) ht (by omega)
    (fun i hi hi' => hl i hi (by omega))
  exact three_moduli_gap hc hd hf (term_strictMono.monotone (by omega))
    (term_strictMono (by omega)) hk he (by omega) hU hu

end ThreeModuli

#print three_moduli_gap
#print axioms three_moduli_gap
#print certified_triple
#print axioms certified_triple

section PrimeProduct

/-- A jump at q, and a cofactor term coprime to its predecessor, force
a full product as a lower bound at the multiplied index. -/
theorem product_at_jump {m q : ℕ} (hm : 0 < m) (hq : 2 ≤ q)
    (hj : a q = a (q-1)+1) (hc : Nat.Coprime (a m) (a (q-1))) :
    a m * a q ≤ a (m*q) ∧
    (a (m*q) = a m * a q → a (m*(q-1)) = a m * a (q-1)) := by
  have h := hc.mul_dvd_of_dvd_of_dvd
    (term_dvd (dvd_mul_right m (q-1))) (term_dvd (dvd_mul_left (q-1) m))
  have hp := term_pos m hm
  have hh := Nat.le_of_dvd (term_pos _ (Nat.mul_pos hm (by omega : 0 < q-1))) h
  have hlt := term_strictMono (Nat.mul_lt_mul_of_pos_left (show q-1 < q by omega) hm)
  obtain ⟨k,hk⟩ := term_dvd (dvd_mul_right m q)
  obtain ⟨j,hj'⟩ := term_dvd (dvd_mul_right m (q-1))
  rw [hk,hj'] at hlt
  rw [hj'] at hh
  have h1 := Nat.lt_of_mul_lt_mul_left hlt
  have h2 := Nat.le_of_mul_le_mul_left hh hp
  rw [hj,hk,hj']
  refine ⟨Nat.mul_le_mul_left _ (by omega),fun he => ?_⟩
  have he' := Nat.eq_of_mul_eq_mul_left hp he
  rw [show j = a (q-1) by omega]

theorem power_product {m q : ℕ} (hm : 0 < m) (hpr : q.Prime) (hq : 3 ≤ q)
    (h : IsPrimePow (a (m*q))) : a m * a q ≤ a (m*q) := by
  obtain ⟨r,t,hr,_,he⟩ := (isPrimePow_nat_iff _).mp h
  have hd := term_dvd (dvd_mul_left q m)
  rw [← he] at hd
  obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow hr).mp hd
  have hj0 : j ≠ 0 := by
    intro hz
    have hgt := term_strictMono (show 2 < q by omega)
    rw [show a 2 = 3 by decide,hj,hz,pow_zero] at hgt
    omega
  have hu := prime_increment q hq hpr
  have hc : Nat.Coprime (a q) (a (q-1)) := by rw [hu]; simp
  have hc' : Nat.Coprime r (a (q-1)) :=
    hc.of_dvd_left (hj.symm ▸ dvd_pow_self r hj0)
  have hd' := term_dvd (dvd_mul_right m q)
  rw [← he] at hd'
  exact (product_at_jump hm (by omega) hu ((hc'.pow_left t).of_dvd_left hd')).1

private lemma even_six {n q : ℕ} (hq : 5 ≤ q) (h2 : 3*a q ≤ a (2*q))
    (hn : 2 ∣ n) (hl : 4*q ≤ n) (h : a n < 9*a q) : 6 ∣ a n := by
  have hd := term_dvd hn
  rw [show a 2 = 3 by decide] at hd
  obtain ⟨u,rfl⟩ := hn
  have he := term_strictMono (show u < 2*u by omega)
  have hu := term_strictMono.monotone (show 2*q ≤ u by omega)
  obtain ⟨b,hb⟩ := term_dvd (dvd_mul_left u 2)
  have h3 : b < 3 := by
    by_contra! hge
    have := Nat.mul_le_mul_left (a u) hge
    omega
  have hb' : 2 ≤ b := by
    by_contra! hle
    have := Nat.mul_le_mul_left (a u) (show b ≤ 1 by omega)
    omega
  rw [hb,show b = 2 by omega] at hd ⊢
  omega

/-- If 7 divides A(q) at a prime q >= 5, then multiplication of q by
five forces strictly more than the elementary product. -/
theorem five_growth {q : ℕ} (hpr : q.Prime) (hq : 5 ≤ q)
    (h7 : 7 ∣ a q) : 8*a q ≤ a (5*q) := by
  have hj := prime_increment q (by omega) hpr
  have hc : Nat.Coprime (a 5) (a (q-1)) := by
    rw [show a 5 = 7 by decide]
    exact (show Nat.Coprime (a q) (a (q-1)) by rw [hj]; simp).of_dvd_left h7
  have hg := product_at_jump (by decide : 0 < 5) (by omega) hj hc
  rw [show a 5 = 7 by decide] at hg
  have hodd := hpr.eq_two_or_odd.resolve_left (by omega)
  have hd := (two_terms_coprime (d:=2) hpr (by omega) (by omega)).mul_dvd_of_dvd_of_dvd
    (term_dvd (dvd_mul_right 2 q)) (term_dvd (dvd_mul_left q 2))
  rw [show a 2 = 3 by decide] at hd
  have h2 := Nat.le_of_dvd (term_pos _ (by omega)) hd
  obtain ⟨b,hb⟩ := term_dvd (dvd_mul_left q 5)
  have hb' : 8 ≤ b := by
    have hp := term_pos q (by omega)
    by_contra! hlt
    have hle := Nat.mul_le_mul_left (a q) (show b ≤ 7 by omega)
    have he : a (5*q) = 7*a q := by omega
    have hs := hg.2 he
    have hu := term_strictMono (show 5*(q-1) < 5*q-3 by omega)
    have hv := term_strictMono (show 5*q-3 < 5*q-1 by omega)
    have hw := term_strictMono (show 5*q-1 < 5*q by omega)
    have h6 : 6 ∣ a (5*q-3) := even_six hq h2 (by omega) (by omega) (by omega)
    have h6' : 6 ∣ a (5*q-1) := even_six hq h2 (by omega) (by omega) (by omega)
    omega
  rw [hb,mul_comm 8]
  exact Nat.mul_le_mul_left _ hb'

theorem five_exponent {q j t : ℕ} (hpr : q.Prime) (hq : 5 ≤ q)
    (hs : a q = 7^j) (he : a (5*q) = 7^t) : j+2 ≤ t := by
  have hj : 0 < j := by
    by_contra! h
    rw [show j = 0 by omega,pow_zero] at hs
    have hd := term_strictMono (show 2 < q by omega)
    rw [show a 2 = 3 by decide] at hd
    omega
  have h := five_growth hpr hq (hs.symm ▸ dvd_pow_self 7 (by omega : j ≠ 0))
  rw [hs,he] at h
  by_contra! ht
  have hle := Nat.pow_le_pow_right (by decide : 0 < 7) (show t ≤ j+1 by omega)
  rw [pow_succ] at hle
  have hp : 0 < 7^j := by positivity
  omega

theorem five_cofactor {q j t : ℕ} (hpr : q.Prime) (hq : 5 ≤ q)
    (hs : a q = 7^j) (he : a (5*q-1)+1 = 7^t) (ht : t ≤ j+1) :
    ∃ p : ℕ, p.Prime ∧ p ∣ 5*q ∧ ¬ a (5*q/p) ∣ a (5*q-1)+1 := by
  apply cofactor_failure (by omega)
  intro hu
  have := five_exponent hpr hq hs (hu.trans he)
  omega

end PrimeProduct

#print product_at_jump
#print axioms product_at_jump
#print five_growth
#print axioms five_growth
#print five_exponent
#print axioms five_exponent
#print power_product
#print axioms power_product
#print five_cofactor
#print axioms five_cofactor

section FourScale
open Filter

/-- Two doublings and a quadrupling force the same quotient to be
a multiple of both 9 and 6 on a short interval. -/
theorem four_scale {n x : ℕ} (hn : 2 ≤ n) (hx : n ≤ 6600*x) (ht : 32884*x ≤ 5*n)
    (hp : ∀ j : ℕ, 6600 ≤ j → j ≤ 8220 →
      ∀ d : ℕ, 1 ≤ d → d ≤ 2 →
      ∃ r, r.Prime ∧ d*(j*x) < r ∧ r ≤ d*((j+1)*x)) :
    18*a n ≤ a (5*n) := by
  by_contra! h
  have hu : a (4*((6600+1621)*x)) ≤ 18*a n :=
    (term_strictMono.monotone (by omega)).trans h.le
  obtain ⟨j,hj,he,hflat⟩ := small_mesh 4 6600 1621 18 (a n) x
    (term_pos _ (by omega)) (by decide) hu
  have hd : n ≤ j*x := hx.trans (Nat.mul_le_mul_right x hj)
  have get (k d : ℕ) (hk : 0 < k) (hd1 : 1 ≤ d) (hd2 : d ≤ 2) (hc : k*d ≤ 4) :
      ∃ u, 0 < u ∧ u*a k ≤ 18 ∧ a (k*d*(j*x)) = u*a k*a (d*(j*x)) := by
    have hlo : n ≤ d*(j*x) := hd.trans (Nat.le_mul_of_pos_left _ hd1)
    have hhi : a (k*d*(j*x+x)) ≤ 18*a n := by
      rw [← Nat.succ_mul]
      exact (term_strictMono.monotone (Nat.mul_le_mul hc
        (Nat.mul_le_mul_right x (by omega)))).trans hu
    have h1 := hflat d (by omega)
    have h2 := hflat (k*d) hc
    have h3 := hp j hj (by omega) d hd1 hd2
    rw [Nat.succ_mul j x] at h1 h2 h3
    exact scaled_ratio (by omega : 0 < n) hk hlo (by decide) h1 h2 hhi h3 hn
  obtain ⟨u,hu,_,eu⟩ := get 2 1 (by decide) (by decide) (by decide) (by decide)
  obtain ⟨v,hv,_,ev⟩ := get 2 2 (by decide) (by decide) (by decide) (by decide)
  obtain ⟨w,hw,_,ew⟩ := get 4 1 (by decide) (by decide) (by decide) (by decide)
  norm_num [show a 2 = 3 by decide,show a 4 = 6 by decide] at eu ev ew
  rw [eu,ew,← mul_assoc] at ev
  have hjx := term_pos (j*x) (by omega)
  have eq := Nat.eq_of_mul_eq_mul_right hjx ev
  rw [show v*3*(u*3) = 9*(v*u) by ring] at eq
  have h18 : 18 ≤ w*6 := by omega
  have hle : 18*a n ≤ a (4*(j*x)) := by rw [ew]; exact Nat.mul_le_mul h18 (term_strictMono.monotone hd)
  have he' := Nat.mul_le_mul_right x (show j ≤ 8221 by omega)
  exact h.not_ge (hle.trans (term_strictMono.monotone (by omega)))

theorem growth_eighteen :
    ∀ᶠ n : ℕ in atTop, 18*a n ≤ a (5*n) := by
  obtain ⟨N,hN⟩ := eventually_atTop.1 (mesh_primes 16440)
  filter_upwards [eventually_ge_atTop (6600*N+200000000)] with n hn
  let x := n / 6600 + 1
  have h1 : n ≤ 6600*x := by unfold x; omega
  have h2 : 32884*x ≤ 5*n := by unfold x; omega
  apply four_scale (by omega) h1 h2
  intro j hj he d hd hd'
  have hbound : d*j ≤ 16440 := (Nat.mul_le_mul hd' he)
  obtain ⟨r,hr,hlo,hhi⟩ := hN x (by unfold x; omega) (d*j) (by positivity) hbound
  refine ⟨r,hr,by rwa [← mul_assoc],?_⟩
  have hf : d*j+1 ≤ d*(j+1) := by rw [mul_add,mul_one]; omega
  rw [← mul_assoc]
  exact hhi.trans (Nat.mul_le_mul_right x hf)

theorem finite_eighteen {n : ℕ} (hn : 200000000 ≤ n)
    (hp : ∀ m : ℕ, n ≤ m → ∃ r, r.Prime ∧ m < r ∧ r ≤ m + m / 8220) :
    18*a n ≤ a (5*n) := by
  let x := n / 6600 + 1
  have h1 : n ≤ 6600*x := by unfold x; omega
  have h2 : 32884*x ≤ 5*n := by unfold x; omega
  apply four_scale (by omega) h1 h2
  intro j hj he d hd hd'
  have hlow := h1.trans (Nat.mul_le_mul_right x hj)
  obtain ⟨r,hr,hlo,hhi⟩ := hp (d*(j*x)) (hlow.trans (Nat.le_mul_of_pos_left _ hd))
  have hle := Nat.mul_le_mul_left d (Nat.mul_le_mul_right x he)
  rw [show d*(8220*x) = 8220*(d*x) by ring] at hle
  refine ⟨r,hr,hlo,hhi.trans ?_⟩
  rw [Nat.succ_mul j x,mul_add d]
  omega

end FourScale

#print four_scale
#print axioms four_scale
#print growth_eighteen
#print axioms growth_eighteen
#print finite_eighteen
#print axioms finite_eighteen

section ProgressionGrowth
open Finset
noncomputable section

private lemma double_record_step {n m d e : ℕ} (_hn : 2 ≤ n) (hm : n ≤ m)
    (hp : (m+1).Prime) (hd : d ∣ 2*m) (he : e ∣ 2*m+1)
    (h : a (2*(m+1)) < (Nat.gcd (a d) (a e)+1) * a n) :
    a (2*m) + a (m+1) ≤ a (2*(m+1)) := by
  have hs := term_strictMono (show 2*m < 2*m+1 by omega)
  have ht := term_strictMono (show 2*m+1 < 2*(m+1) by omega)
  have hgd := dvd_trans (Nat.gcd_dvd_left (a d) (a e)) (term_dvd hd)
  have hge := dvd_trans (Nat.gcd_dvd_right (a d) (a e)) (term_dvd he)
  have hdiff := Nat.le_of_dvd (Nat.sub_pos_of_lt hs) (Nat.dvd_sub hge hgd)
  have hgap : a (2*m) + (Nat.gcd (a d) (a e)+1) ≤ a (2*(m+1)) := by omega
  obtain ⟨u,hu⟩ := term_dvd (dvd_mul_left (m+1) 2)
  obtain ⟨v,hv⟩ := term_dvd (dvd_mul_left m 2)
  have hinc : a (m+1) = a m + 1 := by
    simpa using prime_increment (m+1) (by omega) hp
  rw [mul_comm _ u,hinc,mul_add u,mul_one u] at hu
  rw [mul_comm _ v] at hv
  have ham := term_strictMono.monotone hm
  have huk : u < (Nat.gcd (a d) (a e)+1) := by
    by_contra! ht'
    have := Nat.mul_le_mul ht' ham
    omega
  have hvu : v < u := by
    by_contra! hle
    have := Nat.mul_le_mul_right (a m) hle
    omega
  have hh := Nat.mul_le_mul_right (a m) (show v+1 ≤ u from hvu)
  rw [add_mul,one_mul] at hh
  omega

private lemma double_progression_step {n m d e : ℕ} (hn : 2 ≤ n) (hm : n ≤ m)
    (hp : (m+1).Prime) (hd : d ∣ 2*m) (he : e ∣ 2*m+1)
    (h : a (2*(m+1)) < (Nat.gcd (a d) (a e)+1) * a n) :
    a (2*m) + a n ≤ a (2*(m+1)) :=
  (Nat.add_le_add_left (term_strictMono.monotone (show n ≤ m+1 by omega)) _).trans
    (double_record_step hn hm hp hd he h)

def pairPrimes (d e n y : ℕ) : Finset ℕ :=
  (Ioc n y).filter (fun t => t.Prime ∧ d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1)

theorem coprime_pair_growth {d e n y : ℕ} (hn : 2 ≤ n) (hy : n ≤ y) :
    min (Nat.gcd (a d) (a e)+1) (pairPrimes d e n y).card * a n ≤ a (2*y) := by
  induction y, hy using Nat.le_induction with
  | base => simp [pairPrimes]
  | succ m hm ih =>
    have hc : pairPrimes d e n (m+1) =
        if (m+1).Prime ∧ d ∣ 2*((m+1)-1) ∧ e ∣ 2*((m+1)-1)+1 then insert (m+1) (pairPrimes d e n m)
        else pairPrimes d e n m := by
      split <;> rename_i h
      · ext t
        simp only [pairPrimes, mem_insert, mem_filter, mem_Ioc]
        by_cases eq : t = m+1
        · subst t; exact iff_of_true (by exact ⟨⟨by omega, le_rfl⟩,h⟩) (.inl rfl)
        · simp [eq,show t ≤ m+1 ↔ t ≤ m by omega]
      · ext t
        simp only [pairPrimes, mem_filter, mem_Ioc]
        by_cases eq : t = m+1
        · subst t; exact iff_of_false (fun z => h z.2) (fun z => by have := z.1.2; omega)
        · simp [show t ≤ m+1 ↔ t ≤ m by omega]
    rw [hc]
    split
    · rename_i h
      rw [card_insert_of_notMem (by simp [pairPrimes])]
      by_cases hh : (Nat.gcd (a d) (a e)+1) * a n ≤ a (2*(m+1))
      · exact (Nat.mul_le_mul_right _ (min_le_left _ _)).trans hh
      have ht := double_progression_step hn hm h.1 h.2.1 h.2.2 (lt_of_not_ge hh)
      refine le_trans (b := (min (Nat.gcd (a d) (a e)+1) (pairPrimes d e n m).card+1) * a n)
        (Nat.mul_le_mul_right _ (by omega)) ?_
      rw [add_mul,one_mul]
      omega
    · exact ih.trans (term_strictMono.monotone (by omega))


def goodPrimes (n y : ℕ) : Finset ℕ :=
  (Ioc n y).filter (fun t => t.Prime ∧ t % 3168 = 545)

theorem progression_growth {n y : ℕ} (hn : 2 ≤ n) (hy : n ≤ y) :
    min 2521 (goodPrimes n y).card * a n ≤ a (2*y) := by
  have hg : Nat.gcd (a 64) (a 99) = 2520 := by decide +kernel
  have hi : goodPrimes n y ⊆ pairPrimes 64 99 n y := by
    intro t ht
    obtain ⟨hb, hp, hr⟩ := mem_filter.mp ht
    exact mem_filter.mpr ⟨hb,hp,by omega,by omega⟩
  have h := coprime_pair_growth (d := 64) (e := 99) hn hy
  rw [hg] at h
  exact le_trans (Nat.mul_le_mul_right _ (min_le_min_left _ (card_le_card hi))) h

/-- The analytic and finite prime counts in ap-growth.md are external premises. -/
def progressionSupply (n : ℕ) : Prop :=
  ∀ x : ℕ, n ≤ x → 2521 ≤ (goodPrimes x (1117*x/1000)).card

theorem progression_five {n : ℕ} (hn : 2 ≤ n) (hp : progressionSupply n) :
    6355441*a n ≤ a (5*n) := by
  have step (x : ℕ) (hx : n ≤ x) : 2521*a x ≤ a (2*(1117*x/1000)) := by
    simpa only [min_eq_left (hp x hx)] using
      progression_growth (hn.trans hx) (show x ≤ 1117*x/1000 by omega)
  have h1 := step n le_rfl
  have h2 := step (2*(1117*n/1000)) (by omega)
  have h3 := h2.trans (term_strictMono.monotone (show 2*(1117*(2*(1117*n/1000))/1000) ≤ 5*n by omega))
  omega

theorem progression_exponent {n k r j t h : ℕ} (hn : 2 ≤ n) (hp : progressionSupply n)
    (hk : 5 ≤ k) (hr : 0 < r) (hh : r^h < 6355441)
    (hs : a n = r^j) (he : a (k*n) = r^t) : j+h < t := by
  have hd := (progression_five hn hp).trans (term_strictMono.monotone (Nat.mul_le_mul_right n hk))
  rw [hs,he] at hd
  by_contra! hle
  have hl := Nat.pow_le_pow_right hr hle
  rw [pow_add, mul_comm] at hl
  exact (Nat.mul_lt_mul_of_pos_right hh (pow_pos hr j)).not_ge (hd.trans hl)

end
end ProgressionGrowth
#print coprime_pair_growth
#print axioms coprime_pair_growth
#print progression_growth
#print axioms progression_growth
#print progression_five
#print axioms progression_five
#print progression_exponent
#print axioms progression_exponent

section BoundedCommonFactors

def commonBound (B : ℕ) : Prop :=
  ∀ d e : ℕ, d.Coprime e → Nat.gcd (a d) (a e) ≤ B

private lemma small_coprime_side {n d e B : ℕ} (hg : commonBound B)
    (hd : 1 < d) (he : 1 < e) (hdn : d ∣ n) (hen : e ∣ n)
    (hc : d.Coprime e) (ha : IsPrimePow (a n)) : d ≤ B ∨ e ≤ B := by
  have first {x y : ℕ} (hxy : x < y) (hx : 1 < x) (hxn : x ∣ n) (hyn : y ∣ n)
      (hcop : x.Coprime y) : x ≤ B := by
    obtain ⟨r,i,j,_,_,h,hi,hj⟩ := shared_base hx hxy hxn hyn ha
    have hdiv : a x ∣ a y := by rw [hi,hj]; exact Nat.pow_dvd_pow r h.le
    have hle := hg x y hcop
    rw [Nat.gcd_eq_left hdiv] at hle
    exact le_trans (show x ≤ a x from term_strictMono.id_le x) hle
  rcases lt_trichotomy d e with h|h|h
  · exact .inl (first h hd hdn hen hc)
  · subst e
    have := hc.gcd_eq_one
    rw [Nat.gcd_self] at this
    omega
  · exact .inr (first h he hen hdn hc.symm)

theorem bounded_mixed_family {n B : ℕ} (hg : commonBound B) (hB : 1 ≤ B)
    (hn : B.factorial < n) (hi : ¬ IsPrimePow n) (ha : IsPrimePow (a n)) :
    ∃ m p k : ℕ, 1 < m ∧ m ≤ B ∧ p.Prime ∧ 0 < k ∧ B < p^k ∧
      m.Coprime p ∧ n = m*p^k := by
  have hfac := Nat.factorial_pos B
  have hn0 : n ≠ 0 := by omega
  obtain ⟨p,hp,hg'⟩ : ∃ p : ℕ, p.Prime ∧ B < p^n.factorization p := by
    by_contra! ht
    have hdiv : n ∣ B.factorial := by
      apply (Nat.factorization_le_iff_dvd hn0 hfac.ne').mp
      intro p
      by_cases hp : p.Prime
      · exact (hp.pow_dvd_iff_le_factorization hfac.ne').mp
          (Nat.dvd_factorial (Nat.pow_pos hp.pos) (ht p hp))
      · rw [Nat.factorization_eq_zero_of_not_prime _ hp]
        exact Nat.zero_le _
    exact hn.not_ge (Nat.le_of_dvd hfac hdiv)
  let k := n.factorization p
  let m := n / p^k
  have hk : 0 < k := by
    by_contra! h
    rw [show n.factorization p = 0 from Nat.eq_zero_of_le_zero h,pow_zero] at hg'
    omega
  have hc : m.Coprime p := (Nat.coprime_ordCompl hp hn0).symm
  have he : n = m*p^k := by
    rw [mul_comm]
    exact (Nat.ordProj_mul_ordCompl_eq_self n p).symm
  have hm : 1 < m := by
    by_contra! h
    have hx : m = 1 := by
      rcases Nat.eq_zero_or_pos m with hm0|hm0
      · rw [hm0,zero_mul] at he
        contradiction
      · exact le_antisymm h hm0
    rw [hx,one_mul] at he
    exact hi ((isPrimePow_nat_iff n).mpr ⟨p,k,hp,hk,he.symm⟩)
  have hlt : B < p^k := hg'
  have := small_coprime_side hg hm (show 1 < p^k by omega)
    (show m ∣ n from ⟨_,he⟩) (show p^k ∣ n by rw [he]; exact dvd_mul_left _ _)
    (hc.pow_right k) ha
  exact ⟨m,p,k,hm,by omega,hp,hk,hlt,hc,he⟩

theorem bounded_base_unique {m p q j k B : ℕ} (hg : commonBound B)
    (hm : 1 < m) (hle : m ≤ B) (hp : p.Prime) (hq : q.Prime)
    (hj : B < p^j) (hk : B < q^k)
    (ha : IsPrimePow (a (m*p^j))) (hb : IsPrimePow (a (m*q^k))) : p = q := by
  obtain ⟨r,u,v,hr,hu,_,hmr,hpr⟩ := shared_base hm (hle.trans_lt hj)
    (dvd_mul_right m _) (dvd_mul_left _ m) ha
  obtain ⟨s,w,z,hs,_,_,hms,hqs⟩ := shared_base hm (hle.trans_lt hk)
    (dvd_mul_right m _) (dvd_mul_left _ m) hb
  have hrs : r ∣ s^w := by rw [← hms,hmr]; exact dvd_pow_self _ hu.ne'
  have he := (Nat.prime_dvd_prime_iff_eq hr hs).mp (hr.dvd_of_dvd_pow hrs)
  subst s
  by_contra hne
  have h := hg _ _ (Nat.coprime_pow_primes j k hp hq hne)
  rcases le_total v z with hle'|hle'
  · have hdiv : a (p^j) ∣ a (q^k) := by rw [hpr,hqs]; exact Nat.pow_dvd_pow r hle'
    rw [Nat.gcd_eq_left hdiv] at h
    exact hj.not_ge ((show p^j ≤ a (p^j) from term_strictMono.id_le _).trans h)
  · have hdiv : a (q^k) ∣ a (p^j) := by rw [hpr,hqs]; exact Nat.pow_dvd_pow r hle'
    rw [Nat.gcd_eq_right hdiv] at h
    exact hk.not_ge ((show q^k ≤ a (q^k) from term_strictMono.id_le _).trans h)

open Finset in
theorem bounded_mixed_count {B J : ℕ} (hg : commonBound B) (hB : 1 ≤ B)
    (T : Finset ℕ) (hT : ∀ n ∈ T, B.factorial < n ∧ n < 2^J ∧
      ¬ IsPrimePow n ∧ IsPrimePow (a n)) :
    T.card ≤ (B-1)*(J-1) := by
  have he : ∀ n ∈ T, ∃ m p k : ℕ, 1 < m ∧ m ≤ B ∧ p.Prime ∧ 0 < k ∧ B < p^k ∧
      m.Coprime p ∧ n = m*p^k := by
    intro n hn
    obtain ⟨hl,_,hi,ha⟩ := hT n hn
    exact bounded_mixed_family hg hB hl hi ha
  choose! m p k hf using he
  have hc : ((Ioc 1 B) ×ˢ (Ioo 0 J)).card = (B-1)*(J-1) := by
    rw [card_product, Nat.card_Ioc, Nat.card_Ioo]
    simp
  rw [← hc]
  apply card_le_card_of_injOn (fun n => (m n,k n))
  · intro n hn
    obtain ⟨hm,hb,hp,hk,_,_,heq⟩ := hf n hn
    apply mem_product.mpr
    refine ⟨mem_Ioc.mpr ⟨hm,hb⟩,mem_Ioo.mpr ⟨hk,?_⟩⟩
    by_contra! ht
    have hle : 2^J ≤ n := calc
      2^J ≤ 2^k n := Nat.pow_le_pow_right (by decide) ht
      _ ≤ p n ^ k n := Nat.pow_le_pow_left hp.two_le _
      _ ≤ m n * p n ^ k n := Nat.le_mul_of_pos_left _ (by omega)
      _ = n := heq.symm
    exact (hT n hn).2.1.not_ge hle
  · intro u hu v hv hev
    obtain ⟨hm,hb,hp,_,hj,_,hue⟩ := hf u hu
    obtain ⟨_,_,hq,_,hk,_,hve⟩ := hf v hv
    obtain ⟨em,ek⟩ : m u = m v ∧ k u = k v := Prod.mk.inj hev
    have h1 := (hT u hu).2.2.2
    have h2 := (hT v hv).2.2.2
    rw [hue] at h1
    rw [hve,← em] at h2
    have ep := bounded_base_unique hg hm hb hp hq hj hk h1 h2
    exact hue.trans (by rw [em,ek,ep]; exact hve.symm)

end BoundedCommonFactors

#print bounded_mixed_family
#print axioms bounded_mixed_family
#print bounded_base_unique
#print axioms bounded_base_unique
#print bounded_mixed_count
#print axioms bounded_mixed_count
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1
open Finset

section MultiplierCount

/-- Two prime-power terms at different multiples of the same index
greater than one must at least double. -/
theorem shared_double {m u v : ℕ} (hm : 1 < m) (hu : m ∣ u) (hv : m ∣ v)
    (huv : u < v) (ha : IsPrimePow (a u)) (hb : IsPrimePow (a v)) :
    2 * a u ≤ a v := by
  obtain ⟨r,i,hr,_,hi⟩ := (isPrimePow_nat_iff _).mp ha
  obtain ⟨s,j,hs,_,hj⟩ := (isPrimePow_nat_iff _).mp hb
  obtain ⟨p,hp,hd⟩ := Nat.exists_prime_and_dvd
    (ne_of_gt (hm.trans_le (term_strictMono.id_le m)))
  have hrp := dvd_trans hd (term_dvd hu)
  have hsp := dvd_trans hd (term_dvd hv)
  rw [← hi] at hrp
  rw [← hj] at hsp
  have eq := ((Nat.prime_dvd_prime_iff_eq hp hr).mp (hp.dvd_of_dvd_pow hrp)).symm.trans
    ((Nat.prime_dvd_prime_iff_eq hp hs).mp (hp.dvd_of_dvd_pow hsp))
  subst s
  have hi' := term_strictMono huv
  rw [← hi,← hj] at hi' ⊢
  have hij : i < j := by
    by_contra! h
    exact hi'.not_ge (Nat.pow_le_pow_right hr.pos h)
  calc
    _ ≤ r * r^i := Nat.mul_le_mul_right _ hr.two_le
    _ = r^(i+1) := (pow_succ' r i).symm
    _ ≤ _ := Nat.pow_le_pow_right hr.pos hij

private lemma scaled_log_lt {x y z : ℕ} (hz : 0 < z) (hx : z ≤ x) (hy : 2*x ≤ y) :
    Nat.log 2 (x/z) < Nat.log 2 (y/z) := by
  have hpos : 0 < x/z := (Nat.le_div_iff_mul_le hz).mpr (by simpa using hx)
  apply Nat.le_log_of_pow_le (by decide : 1 < 2)
  rw [pow_succ']
  apply (Nat.le_div_iff_mul_le hz).mpr
  rw [mul_assoc]
  exact (Nat.mul_le_mul_left _ ((Nat.mul_le_mul_right z
    (Nat.pow_log_le_self 2 hpos.ne')).trans (Nat.div_mul_le_self x z))).trans hy

/-- Count odd-prime factors q with a small multiplier at m*q.
M bounds the cofactor via its term. No jump is required. -/
theorem small_multiplier_count {M J h : ℕ} (hM : 2^h < a M)
    (T : Finset ℕ) (hT : ∀ n ∈ T, IsPrimePow (a n) ∧
      ∃ m q : ℕ, 1 < m ∧ q.Prime ∧ 3 ≤ q ∧ q < 2^J ∧ n = m*q ∧ a n ≤ 2^h*a q) :
    T.card ≤ (M-2)*(J*h) := by
  have hw := fun n hn => (hT n hn).2
  choose! m q hs using hw
  let b (n : ℕ) := Nat.log 2 (q n)
  let y (n : ℕ) := a (2^(b n+1))
  have facts : ∀ n ∈ T, m n ∈ Ioo 1 M ∧ b n < J ∧ 0 < y n ∧
      y n ≤ a n ∧ a n / y n < 2^h := by
    intro n hn
    obtain ⟨hm,hp,hq,hj,he,ha⟩ := hs n hn
    have hpos := term_pos (q n) (by omega)
    have ht := (hT n hn).1
    rw [he] at ht
    have hi := power_product (show 0 < m n by omega) hp hq ht
    rw [← he] at hi
    have hl := (Nat.le_of_mul_le_mul_right (hi.trans ha) hpos).trans_lt hM
    have hm' : m n < M := term_strictMono.lt_iff_lt.mp hl
    have hp2 : q n < 2^(b n+1) := Nat.lt_pow_succ_log_self (by decide) _
    have hy : a (q n) < y n := term_strictMono hp2
    have hy' : 0 < y n := hpos.trans hy
    have hl' : 2^(b n+1) ≤ n := by
      rw [pow_succ']
      exact (Nat.mul_le_mul hm (Nat.pow_log_le_self 2 (by omega : q n ≠ 0))).trans he.ge
    exact ⟨mem_Ioo.mpr ⟨hm,hm'⟩, Nat.log_lt_of_lt_pow (by omega : q n ≠ 0) hj,
      hy', term_strictMono.monotone hl', (Nat.div_lt_iff_lt_mul hy').mpr
        (ha.trans_lt (Nat.mul_lt_mul_of_pos_left hy (by positivity)))⟩
  have card : ((Ioo 1 M) ×ˢ (range J ×ˢ range h)).card = (M-2)*(J*h) := by
    rw [card_product,card_product,Nat.card_Ioo,card_range,card_range]
    simp
    omega
  rw [← card]
  apply card_le_card_of_injOn (fun n => (m n,b n,Nat.log 2 (a n / y n)))
  · intro n hn
    obtain ⟨hm,hb,hpos,hlo,hhi⟩ := facts n hn
    have hx : 1 ≤ a n / y n := (Nat.le_div_iff_mul_le hpos).mpr (by simpa using hlo)
    exact mem_product.mpr ⟨hm,mem_product.mpr ⟨mem_range.mpr hb,
      mem_range.mpr (Nat.log_lt_of_lt_pow (by omega : a n / y n ≠ 0) hhi)⟩⟩
  · intro u hu v hv hev
    obtain ⟨em,e⟩ := Prod.mk.inj hev
    obtain ⟨eb,el⟩ := Prod.mk.inj e
    have ey : y u = y v := by unfold y; rw [eb]
    obtain ⟨hm,_,_,_,eu,_⟩ := hs u hu
    obtain ⟨_,_,_,_,ev,_⟩ := hs v hv
    have du : m u ∣ u := ⟨_,eu⟩
    have dv : m u ∣ v := ⟨q v,by rw [em]; exact ev⟩
    obtain ⟨_,_,hy,hx,_⟩ := facts u hu
    have hx' : y u ≤ a v := ey ▸ (facts v hv).2.2.2.1
    rw [← ey] at el
    rcases lt_trichotomy u v with h|h|h
    · exact ((scaled_log_lt hy hx (shared_double hm du dv h (hT u hu).1 (hT v hv).1)).ne el).elim
    · exact h
    · exact ((scaled_log_lt hy hx' (shared_double hm dv du h (hT v hv).1 (hT u hu).1)).ne el.symm).elim

end MultiplierCount

#print shared_double
#print axioms shared_double
#print small_multiplier_count
#print axioms small_multiplier_count

end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- A large common term factor and enough primes in the relevant
progression rule out a small multiplier simultaneously for all m ≥ 3. -/
theorem earlier_pair_exclusion {d e x m H : ℕ} (hx : 2 ≤ x) (hm : 3 ≤ m)
    (hd : H < a d) (he : a d ∣ a e)
    (hc : H < (pairPrimes d e x (3*x/2)).card) :
    H*a x < a (m*x) := by
  have h := coprime_pair_growth (d := d) (e := e) hx (show x ≤ 3*x/2 by omega)
  rw [Nat.gcd_eq_left he] at h
  have hl : H < min (a d+1) (pairPrimes d e x (3*x/2)).card := by omega
  have hi := (show 2*(3*x/2) ≤ 3*x by omega).trans (Nat.mul_le_mul_right x hm)
  exact (Nat.mul_lt_mul_of_pos_right hl (term_pos _ (by omega : 1 ≤ x))).trans_le
    (h.trans (term_strictMono.monotone hi))

/-- Skip an interval with a uniform modulus bound. A pair of later
rounding computations with the actual moduli determines the true term
when their outputs agree. The auxiliary sequences only matter on [s,n]. -/
theorem interval_collapse {b s n M : ℕ} {L U : ℕ → ℕ}
    (hb : 2 ≤ b) (hs : b ≤ s) (hn : s ≤ n)
    (hm : ∀ i, b < i → i ≤ s → i.properDivisors.lcm a ≤ M)
    (hl : L s ≤ a b) (hu : a b + (s-b)*M ≤ U s)
    (hL : ∀ i, s < i → i ≤ n →
      L i = (L (i-1) / i.properDivisors.lcm a + 1) * i.properDivisors.lcm a)
    (hU : ∀ i, s < i → i ≤ n →
      U i = (U (i-1) / i.properDivisors.lcm a + 1) * i.properDivisors.lcm a)
    (he : L n = U n) : a n = L n := by
  have h : ∀ i, s ≤ i → i ≤ n → L i ≤ a i ∧ a i ≤ U i := by
    intro i hi
    induction i, hi using Nat.le_induction with
    | base =>
      exact fun _ => ⟨hl.trans (term_strictMono.monotone hs),
        (interval_moduli hb hs hm).trans hu⟩
    | succ j hj ih =>
      intro hle
      obtain ⟨ha,hb'⟩ := ih (by omega)
      rw [hL (j+1) (by omega) hle, hU (j+1) (by omega) hle, recurrence (j+1) (by omega), Nat.add_sub_cancel]
      exact ⟨Nat.mul_le_mul_right _ (Nat.add_le_add_right (Nat.div_le_div_right ha) 1),
        Nat.mul_le_mul_right _ (Nat.add_le_add_right (Nat.div_le_div_right hb') 1)⟩
  obtain ⟨lo,hi⟩ := h n hn le_rfl
  exact le_antisymm (hi.trans he.ge) lo

#print earlier_pair_exclusion
#print axioms earlier_pair_exclusion
#print interval_collapse
#print axioms interval_collapse

/-- The pair of divisors witnessing a large step can depend on the prime. -/
theorem progression_union {n y H : ℕ} (hn : 2 ≤ n) (hy : n ≤ y)
    (S : Finset ℕ) (hS : ∀ t ∈ S, n < t ∧ t ≤ y ∧ t.Prime ∧
      ∃ d e : ℕ, d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1 ∧ H ≤ Nat.gcd (a d) (a e)+1) :
    min H S.card * a n ≤ a (2*y) := by
  induction y, hy using Nat.le_induction generalizing S with
  | base =>
    have hs : S = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro t h
      exact (not_lt_of_ge (hS t h).2.1) (hS t h).1
    simp [hs]
  | succ m hm ih =>
    by_cases hh : H * a n ≤ a (2*(m+1))
    · exact (Nat.mul_le_mul_right _ (min_le_left _ _)).trans hh
    by_cases h : m+1 ∈ S
    · obtain ⟨_,_,hp,d,e,hd,he,hg⟩ := hS _ h
      have inc := double_progression_step hn hm hp hd he
        ((lt_of_not_ge hh).trans_le (Nat.mul_le_mul_right _ hg))
      have prev := ih (S.erase (m+1)) (by
        intro t ht
        obtain ⟨hne,mem⟩ := Finset.mem_erase.mp ht
        obtain ⟨hl,hu,rest⟩ := hS t mem
        exact ⟨hl,by omega,rest⟩)
      have card := Finset.card_erase_add_one h
      refine le_trans (b := (min H (S.erase (m+1)).card + 1) * a n)
        (Nat.mul_le_mul_right _ (by omega)) ?_
      rw [Nat.add_mul, Nat.one_mul]
      exact (Nat.add_le_add_right prev _).trans inc
    · refine (ih S ?_).trans (term_strictMono.monotone (by omega))
      intro t ht
      obtain ⟨hl,hu,rest⟩ := hS t ht
      have hne : t ≠ m+1 := fun eq => h (eq ▸ ht)
      exact ⟨hl,by omega,rest⟩

#print progression_union
#print axioms progression_union

section RecordBound
open Real

private lemma record_log_step {u w X Z B C k : ℝ}
    (hu : 0 < u) (hw : 0 ≤ w) (hgap : u ≤ w ∨ w + 3 ≤ u)
    (hx : 0 < X) (hz : X ≤ Z) (hb : 0 < B) (he : C = Z * u) (hi : B + Z ≤ C)
    (hf : k ≤ w * (1/3 + log Z - log X))
    (hg : k ≤ w * (1/3 + log B - log X - log w)) :
    k + 1 ≤ max w u * (1/3 + log Z - log X) ∧
    k + 1 ≤ max w u * (1/3 + log C - log X - log (max w u)) := by
  have hp := hx.trans_le hz
  have hc : 0 < C := by rw [he]; exact mul_pos hp hu
  have hl : log C = log Z + log u := by rw [he, log_mul hp.ne' hu.ne']
  rcases hgap with h|h
  · rw [max_eq_left h]
    have hlog := log_le_sub_one_of_pos (div_pos hb hc)
    rw [log_div hb.ne' hc.ne'] at hlog
    have hr : w * (B/C) ≤ w - 1 := by
      rw [← mul_div_assoc, div_le_iff₀ hc]
      have h₁ := mul_le_mul_of_nonneg_left hi hw
      have h₂ := mul_le_mul_of_nonneg_left h hp.le
      linarith
    have hstep : k+1 ≤ w * (1/3 + log C - log X - log w) := by
      linarith [mul_le_mul_of_nonneg_left hlog hw]
    refine ⟨?_,hstep⟩
    rw [hl] at hstep
    linarith [mul_le_mul_of_nonneg_left (log_le_log hu h) hw]
  · rw [max_eq_right (by linarith : w ≤ u)]
    have hs : k+1 ≤ u * (1/3 + log Z - log X) := by
      linarith [mul_nonneg (show 0 ≤ u-w-3 by linarith)
        (sub_nonneg.mpr (log_le_log hx hz)),log_le_log hx hz]
    exact ⟨hs, by rw [hl]; linarith⟩

private lemma record_count {n y H : ℕ} (hn : 2 ≤ n) (hy : n ≤ y)
    (S : Finset ℕ) (hS : ∀ t ∈ S, n < t ∧ t ≤ y ∧ t.Prime ∧
      ∃ d e : ℕ, d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1 ∧ H ≤ Nat.gcd (a d) (a e)+1)
    (hfail : a (2*y) < H*a n) :
    ∃ w : ℕ, 3 ∣ w ∧
      (S.card : ℝ) ≤ w * (1/3 + log (a y) - log (a n)) ∧
      (S.card : ℝ) ≤ w * (1/3 + log (a (2*y)) - log (a n) - log w) := by
  have pos : ∀ i : ℕ, 1 ≤ i → (0 : ℝ) < a i :=
    fun i hi => by exact_mod_cast term_pos i hi
  induction y, hy using Nat.le_induction generalizing S with
  | base =>
    have hs : S = ∅ := by
      apply Finset.eq_empty_iff_forall_notMem.mpr
      intro t h
      exact (not_lt_of_ge (hS t h).2.1) (hS t h).1
    exact ⟨0,dvd_zero _,by simp [hs]⟩
  | succ m hm ih =>
    have hprev : a (2*m) < H*a n :=
      lt_of_le_of_lt (term_strictMono.monotone (by omega)) hfail
    have hlog : log (a m) ≤ log (a (m+1)) :=
      log_le_log (pos _ (by omega)) (by exact_mod_cast term_strictMono.monotone (Nat.le_succ m))
    by_cases h : m+1 ∈ S
    · obtain ⟨_,_,hp,d,e,hd,he,hg⟩ := hS _ h
      have inc := double_record_step hn hm hp hd he
        (hfail.trans_le (Nat.mul_le_mul_right _ hg))
      obtain ⟨w,hw,hf,hb⟩ := ih (S.erase (m+1)) (by
        intro t ht
        obtain ⟨hne,mem⟩ := Finset.mem_erase.mp ht
        obtain ⟨hl,hu,rest⟩ := hS t mem
        exact ⟨hl,by omega,rest⟩) hprev
      obtain ⟨u,hu⟩ := term_dvd (dvd_mul_left (m+1) 2)
      have hup : 0 < u := by
        have hpos := term_pos (2*(m+1)) (by omega)
        by_contra! hf₀
        simp [hu,Nat.eq_zero_of_le_zero hf₀] at hpos
      have hc : Nat.Coprime (a 2) (a (m+1)) :=
        two_terms_coprime hp (by omega) (by have := hp.eq_two_or_odd; omega)
      have h3u : 3 ∣ u := by
        rw [show a 2 = 3 by decide] at hc
        apply hc.dvd_of_dvd_mul_left
        rw [← hu]
        exact three_dvd_of_even (dvd_mul_right 2 (m+1))
      have hgap : u ≤ w ∨ w+3 ≤ u := by omega
      have hr := record_log_step (u := u) (w := w) (X := a n) (Z := a (m+1))
        (B := a (2*m)) (C := a (2*(m+1))) (k := (S.erase (m+1)).card)
        (by exact_mod_cast hup) (by positivity) (by exact_mod_cast hgap) (pos _ (by omega))
        (by exact_mod_cast term_strictMono.monotone (show n ≤ m+1 by omega))
        (pos _ (by omega)) (by exact_mod_cast hu) (by exact_mod_cast inc)
        (hf.trans (mul_le_mul_of_nonneg_left (by linarith) (by positivity))) hb
      refine ⟨max w u,?_,?_⟩
      · rcases le_total w u with hl|hl
        · rwa [max_eq_right hl]
        · rwa [max_eq_left hl]
      rw [← Finset.card_erase_add_one h, Nat.cast_add, Nat.cast_one, Nat.cast_max]
      exact hr
    · obtain ⟨w,hw,hf,hb⟩ := ih S (by
        intro t ht
        obtain ⟨hl,hu,rest⟩ := hS t ht
        have hne : t ≠ m+1 := fun eq => h (eq ▸ ht)
        exact ⟨hl,by omega,rest⟩) hprev
      have hlog' : log (a (2*m)) ≤ log (a (2*(m+1))) :=
        log_le_log (pos _ (by omega)) (by
          exact_mod_cast term_strictMono.monotone (show 2*m ≤ 2*(m+1) by omega))
      exact ⟨w,hw,hf.trans (mul_le_mul_of_nonneg_left (by linarith) (by positivity)),
        hb.trans (mul_le_mul_of_nonneg_left (by linarith) (by positivity))⟩

/-- A new maximum of the integral multipliers costs at least three units.
All other selected steps increase the logarithm of the doubled term. -/
theorem progression_records {n y H : ℕ} (hn : 2 ≤ n) (hy : n ≤ y)
    (S : Finset ℕ) (hS : ∀ t ∈ S, n < t ∧ t ≤ y ∧ t.Prime ∧
      ∃ d e : ℕ, d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1 ∧ H ≤ Nat.gcd (a d) (a e)+1) :
    min (H : ℝ) (S.card * exp (2/3)) * a n ≤ a (2*y) := by
  by_cases h : H*a n ≤ a (2*y)
  · exact (mul_le_mul_of_nonneg_right (min_le_left _ _) (by positivity)).trans
      (by exact_mod_cast h)
  obtain ⟨w,_,_,hw⟩ := record_count hn hy S hS (lt_of_not_ge h)
  apply (mul_le_mul_of_nonneg_right (min_le_right _ _) (by positivity)).trans
  by_cases hz : w = 0
  · simp [hz] at hw
    simp [hw]
  have hw' : (0 : ℝ) < w := by exact_mod_cast Nat.pos_of_ne_zero hz
  have hx : (0 : ℝ) < a n := by exact_mod_cast term_pos n (by omega)
  have hy' : (0 : ℝ) < a (2*y) := by exact_mod_cast term_pos (2*y) (by omega)
  have ht := log_le_sub_one_of_pos (div_pos hy' (mul_pos (mul_pos hw' hx) (exp_pos (2/3))))
  rw [log_div hy'.ne' (by positivity), log_mul (by positivity) (by positivity),
    log_mul hw'.ne' hx.ne', log_exp] at ht
  have hl : (S.card : ℝ) ≤ w * (a (2*y) / (w * (a n : ℝ) * exp (2/3))) :=
    hw.trans (mul_le_mul_of_nonneg_left (by linarith) hw'.le)
  rw [← mul_div_assoc, le_div_iff₀ (by positivity)] at hl
  apply le_of_mul_le_mul_left _ hw'
  convert hl using 1
  ring

end RecordBound

#print progression_records
#print axioms progression_records

/-- The finite input is a residue of one large prime-index term. -/
theorem singleton_progression (h : 61 ∣ a 2494751459) {n : ℕ}
    (hu : 83 ∣ n) (hv : 2494751459 ∣ n-1) : a n ≠ a (n-1) + 1 := by
  apply crossed_divisors hu hv
  intro hc
  have h83 : 61 ∣ a 83 := by decide +kernel
  have hg := Nat.dvd_gcd h83 h
  rw [hc.gcd_eq_one] at hg
  exact (by decide : ¬ 61 ∣ 1) hg

theorem singleton_exclusion (h : 61 ∣ a 2494751459) :
    a 4989502919 ≠ a (4989502919 - 1) + 1 :=
  singleton_progression (n := 4989502919) h (by decide) (by decide)

#print singleton_progression
#print axioms singleton_progression
#print singleton_exclusion
#print axioms singleton_exclusion

/-- The sieve found 5 on opposite sides of a progression of exponents.
Only the two sequence residues enter as hypotheses. -/
theorem tail_progression (hd : 5 ∣ a 1144664411) (he : 5 ∣ a 1410894614) (j : ℕ) :
    a (1067 * 101^(70 + 352723653*j)) ≠ a (1067 * 101^(70 + 352723653*j) - 1) + 1 := by
  have hu : 1144664411 ∣ 1067 * 101^(70 + 352723653*j) := by
    rw [show 1144664411 = 11 * 101^4 by decide]
    exact Nat.mul_dvd_mul (by decide) (pow_dvd_pow 101 (by omega))
  have hper : 101^352723653 ≡ 1 [MOD 1410894614] := by
    rw [← ZMod.natCast_eq_natCast_iff]
    rw [Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  have hv : 1410894614 ∣ 1067 * 101^(70 + 352723653*j) - 1 := by
    rw [pow_add, pow_mul, ← mul_assoc]
    have h : 1067 * 101^70 ≡ 1 [MOD 1410894614] := by decide
    have h' := h.mul (hper.pow j)
    rw [one_pow, one_mul] at h'
    exact h'.symm.dvd'
  apply crossed_divisors hu hv
  intro hc
  have hg := Nat.dvd_gcd hd he
  rw [hc.gcd_eq_one] at hg
  exact (by decide : ¬ 5 ∣ 1) hg

#print tail_progression
#print axioms tail_progression

/-- Cancel an exact predecessor divisor in a candidate unit step. -/
theorem multiplier_residue {D L v r : ℕ} (hd : D ∣ v) (hc : L.Coprime D)
    (hr : L ∣ D*r + 1) : L ∣ v + 1 ↔ v / D ≡ r [MOD L] := by
  have hz := Nat.modEq_zero_iff_dvd.mpr hr
  constructor
  · intro h
    apply Nat.ModEq.cancel_left_of_coprime hc.gcd_eq_one
    apply Nat.ModEq.add_right_cancel' 1
    rw [Nat.mul_div_cancel' hd]
    exact (Nat.modEq_zero_iff_dvd.mpr h).trans hz.symm
  · intro h
    have hm := (h.mul_left D).add_right 1
    rw [Nat.mul_div_cancel' hd] at hm
    exact Nat.modEq_zero_iff_dvd.mp (hm.trans hz)

/-- The second isolated case. The hypotheses use only proper-divisor
terms, the conclusion tests the actual multiplier at the predecessor. -/
theorem singleton_residue {L D r : ℕ}
    (hl : L = Nat.lcm (a (5832799187 / 83)) (a (5832799187 / 101))) (hd : D = 3 * a 2916399593)
    (h3 : Nat.Coprime 3 (a 2916399593)) (hc : L.Coprime D) (hr : L ∣ D*r + 1) :
    a 5832799187 = a (5832799187 - 1) + 1 ↔ a (5832799187 - 1) / D ≡ r [MOD L] := by
  have hv : D ∣ a (5832799187 - 1) := by
    rw [hd]
    exact h3.mul_dvd_of_dvd_of_dvd (three_dvd_of_even (by decide)) (term_dvd (by decide))
  rw [← multiplier_residue hv hc hr, hl, Nat.lcm_dvd_iff]
  rw [unit_iff_prime_cofactors (by decide)]
  have hp : Nat.Prime 83 := by norm_num
  have hq : Nat.Prime 101 := by norm_num
  constructor
  · intro h
    exact ⟨h 83 hp (by decide), h 101 hq (by decide)⟩
  · rintro ⟨h,k⟩ p hpr hdiv
    rw [show 5832799187 = 83^3 * 101^2 by decide] at hdiv
    rcases hpr.dvd_mul.mp hdiv with h83 | h101
    · rw [(Nat.prime_dvd_prime_iff_eq hpr hp).mp (hpr.dvd_of_dvd_pow h83)]
      exact h
    · rw [(Nat.prime_dvd_prime_iff_eq hpr hq).mp (hpr.dvd_of_dvd_pow h101)]
      exact k

#print multiplier_residue
#print axioms multiplier_residue
#print singleton_residue
#print axioms singleton_residue

/-- A common factor on the two indicated terms excludes a residue class
of exponents. It suffices to test the initial exponent and the period. -/
theorem periodic_exclusion {p m k t d e g : ℕ}
    (hg : 1 < g) (hd : g ∣ a d) (he : g ∣ a e)
    (hu : d ∣ m * p^k) (hv : m * p^k ≡ 1 [MOD e])
    (hper : p^t ≡ 1 [MOD e]) (j : ℕ) :
    a (m * p^(k + t*j)) ≠ a (m * p^(k + t*j) - 1) + 1 := by
  have h1 : d ∣ m * p^(k + t*j) := by
    rw [pow_add, ← mul_assoc]
    exact dvd_mul_of_dvd_left hu _
  have h2 : e ∣ m * p^(k + t*j) - 1 := by
    rw [pow_add, pow_mul, ← mul_assoc]
    have h := hv.mul (hper.pow j)
    rw [one_pow, one_mul] at h
    exact h.symm.dvd'
  apply crossed_divisors h1 h2
  intro hc
  have h := Nat.dvd_gcd hd he
  rw [hc.gcd_eq_one] at h
  exact hg.not_ge (Nat.le_of_dvd (by decide) h)

/-- One large-term input suffices for the 1067 progression. -/
theorem eleven_progression (h : 11 ∣ a 1410894614) (j : ℕ) :
    a (1067 * 101^(70 + 352723653*j)) ≠ a (1067 * 101^(70 + 352723653*j) - 1) + 1 := by
  have hp : 101^352723653 ≡ 1 [MOD 1410894614] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 101) (m := 1067) (k := 70) (t := 352723653)
    (by decide) (by decide +kernel : 11 ∣ a 11) h
    (by decide) (by decide) hp j

/-- The term at the square of 101 already suffices on the index side. -/
theorem square_progression (hd : 41 ∣ a 10201) (he : 41 ∣ a 2138539682) (j : ℕ) :
    a (23 * 101^(54 + 1069269840*j)) ≠ a (23 * 101^(54 + 1069269840*j) - 1) + 1 := by
  have hp : 101^1069269840 ≡ 1 [MOD 2138539682] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 101) (m := 23) (k := 54) (t := 1069269840)
    (by decide) hd he (by decide) (by decide) hp j

#print periodic_exclusion
#print axioms periodic_exclusion
#print eleven_progression
#print axioms eleven_progression
#print square_progression
#print axioms square_progression

/-- Numerical specialization of the running-maximum estimate. -/
theorem records_123137 {n y : ℕ} (hn : 2 ≤ n) (hy : n ≤ y)
    (S : Finset ℕ) (hc : 63293 ≤ S.card)
    (hS : ∀ t ∈ S, n < t ∧ t ≤ y ∧ t.Prime ∧
      ∃ d e : ℕ, d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1 ∧ 123137 ≤ Nat.gcd (a d) (a e)+1) :
    123137 * a n ≤ a (2*y) := by
  have he : (1000 : ℝ) / 514 ≤ Real.exp (2/3) := by
    apply le_trans _ (Real.sum_le_exp_of_nonneg (by norm_num : (0:ℝ) ≤ 2/3) 6)
    norm_num [Finset.sum_range_succ, Nat.factorial]
  have hs : (63293 : ℝ) ≤ S.card := by exact_mod_cast hc
  have hle : (↑(123137 : ℕ) : ℝ) ≤ S.card * Real.exp (2/3) := by
    apply le_trans _ (mul_le_mul hs he (by norm_num) (by positivity))
    norm_num
  have h := progression_records hn hy S hS
  rw [min_eq_left hle] at h
  exact_mod_cast h

/-- Only the two indicated prime intervals are needed at an individual q. -/
theorem seven_records {q j t : ℕ} (hq : 2 ≤ q)
    (hp : ∀ x : ℕ, x = q ∨ x = 2*(1118*q/1000) →
      ∃ S : Finset ℕ, 63293 ≤ S.card ∧ ∀ s ∈ S, x < s ∧ s ≤ 1118*x/1000 ∧ s.Prime ∧
        ∃ d e : ℕ, d ∣ 2*(s-1) ∧ e ∣ 2*(s-1)+1 ∧ 123137 ≤ Nat.gcd (a d) (a e)+1)
    (hj : a q = 7^j) (ht : a (5*q) = 7^t) : j + 13 ≤ t := by
  have step (x : ℕ) (hx : x = q ∨ x = 2*(1118*q/1000)) :
      123137 * a x ≤ a (2*(1118*x/1000)) := by
    obtain ⟨S,hc,hS⟩ := hp x hx
    exact records_123137 (by omega) (by omega) S hc hS
  have h1 := step q (Or.inl rfl)
  have h2 := step (2*(1118*q/1000)) (Or.inr rfl)
  have h3 := h2.trans (term_strictMono.monotone
    (show 2*(1118*(2*(1118*q/1000))/1000) ≤ 5*q by omega))
  have h := (Nat.mul_le_mul_left 123137 h1).trans h3
  rw [hj, ht, ← mul_assoc] at h
  by_contra! hlt
  have hu := Nat.pow_le_pow_right (by decide : 0 < 7) (by omega : t ≤ j+12)
  rw [pow_add, mul_comm] at hu
  exact (Nat.mul_lt_mul_of_pos_right (by decide : 7^12 < 123137*123137)
    (by positivity : 0 < 7^j)).not_ge (h.trans hu)

#print records_123137
#print axioms records_123137
#print seven_records
#print axioms seven_records
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1
open Finset

private lemma forbid_pred_one {n s r : ℕ} (hn : 1 ≤ n) (hs : s.Prime)
    (hr : r.Prime) (hrn : r ∣ a n) (hrs : r ∣ a s) (hj : a n = a (n-1)+1) :
    n % s ≠ 1 := by
  intro h
  have he : 1 ≡ n [MOD s] := by
    rw [Nat.ModEq, Nat.mod_eq_of_lt hs.one_lt, h]
  have hd := (Nat.modEq_iff_dvd' hn).mp he
  have hc : Nat.Coprime (a n) (a (n-1)) := by rw [hj]; simp
  exact Nat.Prime.not_coprime_iff_dvd.mpr ⟨r, hr, hrn, hrs.trans (term_dvd hd)⟩ hc

/-- Fixed cofactor: the prime and the mixed jump exclude two different
nonzero classes at every selected prime, in addition to zero. -/
theorem cofactor_sieve {m r X Y : ℕ} (hm : 1 < m) (hr : r.Prime)
    (hd : r ∣ a m) (hY : 1 ≤ Y) (S T : Finset ℕ)
    (hs : ∀ s ∈ S, r ∣ a s ∧ ¬ s ∣ m ∧ ¬ s ∣ m-1)
    (ht : ∀ q ∈ T, q < X ∧ Y < q ∧ m < q ∧ q.Prime ∧
      a (m*q) = a (m*q-1)+1 ∧ IsPrimePow (a (m*q))) :
    ∃ b : ℕ → Finset ℕ, (∀ s : ℕ, s.Prime → b s ⊆ range s ∧
        (b s).card = if s ∈ S then 3 else 1) ∧
      (T.card:ℝ) * residueMass b Y ≤ X + (Y:ℝ)^4 := by
  classical
  have local_set (s : ℕ) : ∃ B : Finset ℕ, s.Prime →
      (B ⊆ range s ∧ B.card = if s ∈ S then 3 else 1) ∧
      (s ≤ Y → ∀ q ∈ T, q%s ∉ B) := by
    by_cases hp : s.Prime
    · have nz (hle : s ≤ Y) (q : ℕ) (hq : q ∈ T) : q%s ≠ 0 := by
        intro he
        obtain ⟨_,hy,_,hpr,_⟩ := ht q hq
        exact (hle.trans_lt hy).ne ((Nat.prime_dvd_prime_iff_eq hp hpr).mp
          (Nat.dvd_of_mod_eq_zero he))
      by_cases h : s ∈ S
      · obtain ⟨hrs,hm0,hm1⟩ := hs s h
        obtain ⟨v,hv,hv1⟩ := Nat.exists_mul_mod_eq_one_of_coprime
          (hp.coprime_iff_not_dvd.mpr hm0).symm hp.one_lt
        have hv0 : v ≠ 0 := by rintro rfl; simp at hv1
        have hvne : v ≠ 1 := by
          rintro rfl
          apply hm1
          apply (Nat.modEq_iff_dvd' hm.le).mp
          rw [Nat.ModEq,Nat.mod_eq_of_lt hp.one_lt,← mul_one m]
          exact hv1.symm
        refine ⟨{0,1,v}, fun _ => ⟨⟨?_,?_⟩,?_⟩⟩
        · intro i hi
          simp only [mem_insert,mem_singleton] at hi
          rcases hi with rfl | rfl | rfl
          · exact mem_range.mpr hp.pos
          · exact mem_range.mpr hp.one_lt
          · exact mem_range.mpr hv
        · simp [h, Ne.symm hv0, Ne.symm hvne]
        · intro hle q hq
          obtain ⟨_,_,hmq,hpr,hj,ha⟩ := ht q hq
          obtain ⟨p,i,j,_,_,hij,he,hf⟩ :=
            shared_base hm hmq (dvd_mul_right m q) (dvd_mul_left q m) ha
          have hq' : r ∣ a q := by
            rw [he] at hd
            rw [hf]
            exact hd.trans (pow_dvd_pow p hij.le)
          simp only [mem_insert,mem_singleton]
          rintro (h0 | h1 | h2)
          · exact nz hle q hq h0
          · exact forbid_pred_one (by omega) hp hr hq' hrs
              (prime_increment q (by omega) hpr) h1
          · apply forbid_pred_one (by exact Nat.mul_pos (by omega) (by omega)) hp hr
              (hq'.trans (term_dvd (dvd_mul_left q m))) hrs hj
            have hmod : m*q ≡ m*v [MOD s] :=
              Nat.ModEq.mul_left m (show q ≡ v [MOD s] by
                rw [Nat.ModEq,Nat.mod_eq_of_lt hv,h2])
            exact (show m*q%s = m*v%s from hmod).trans hv1
      · refine ⟨{0},fun _ => ⟨⟨singleton_subset_iff.mpr (mem_range.mpr hp.pos),by simp [h]⟩,?_⟩⟩
        intro hle q hq
        exact fun he => nz hle q hq (mem_singleton.mp he)
    · exact ⟨∅,fun h => (hp h).elim⟩
  choose b hb using local_set
  refine ⟨b,fun s hp => (hb s hp).1,?_⟩
  exact missing_sets hY T (fun q hq => mem_range.mpr (ht q hq).1) b
    (fun s hp => (hb s hp).1.1) (fun q hq s hp hle => (hb s hp).2 hle q hq)

#print cofactor_sieve
#print axioms cofactor_sieve

/-- Simultaneous cofactor restrictions. Coincident nonzero residues
contribute only once, and a zero multiplier adds no new restriction. -/
theorem simultaneous_sieve {r X Y : ℕ} (hr : r.Prime) (hY : 1 ≤ Y)
    (S T M : Finset ℕ) (hs : ∀ s ∈ S, r ∣ a s)
    (ht : ∀ q ∈ T, q < X ∧ Y < q ∧ q.Prime ∧ r ∣ a q ∧
        ∀ m ∈ M, a (m*q) = a (m*q-1)+1) :
    ∃ b : ℕ → Finset ℕ, (∀ s : ℕ, s.Prime → b s ⊆ range s ∧
        (b s).card = if s ∈ S then ((M.image (fun m => m%s)).erase 0).card + 1 else 1) ∧
      (T.card:ℝ) * residueMass b Y ≤ X + (Y:ℝ)^4 := by
  classical
  have local_set (s : ℕ) : ∃ B : Finset ℕ, s.Prime →
      (B ⊆ range s ∧
        B.card = if s ∈ S then ((M.image (fun m => m%s)).erase 0).card + 1 else 1) ∧
      (s ≤ Y → ∀ q ∈ T, q%s ∉ B) := by
    by_cases hp : s.Prime
    · have nz (hle : s ≤ Y) (q : ℕ) (hq : q ∈ T) : q%s ≠ 0 := by
        intro he
        obtain ⟨_,hy,hpr,_⟩ := ht q hq
        exact (hle.trans_lt hy).ne ((Nat.prime_dvd_prime_iff_eq hp hpr).mp
          (Nat.dvd_of_mod_eq_zero he))
      by_cases h : s ∈ S
      · let N := (M.image fun m => m%s).erase 0
        have small (u : ℕ) (hu : u ∈ N) : u < s := by
          obtain ⟨m,_,rfl⟩ := mem_image.mp (mem_erase.mp hu).2
          exact Nat.mod_lt m hp.pos
        have invs (u : ℕ) : ∃ v : ℕ, u ∈ N → v < s ∧ u*v%s = 1 := by
          by_cases hu : u ∈ N
          · have hn : ¬ s ∣ u := fun hd =>
              (small u hu).not_ge (Nat.le_of_dvd (Nat.pos_of_ne_zero (mem_erase.mp hu).1) hd)
            obtain ⟨v,hv,hv1⟩ := Nat.exists_mul_mod_eq_one_of_coprime
              (hp.coprime_iff_not_dvd.mpr hn).symm hp.one_lt
            exact ⟨v,fun _ => ⟨hv,hv1⟩⟩
          · exact ⟨0,fun hu' => (hu hu').elim⟩
        choose v hv using invs
        have vn (u : ℕ) (hu : u ∈ N) : v u ≠ 0 := by
          have he := (hv u hu).2
          intro hz
          simp [hz] at he
        have hi : Set.InjOn v ↑N := by
          intro i hi j hj he
          have hc := hp.coprime_iff_not_dvd.mpr (show ¬ s ∣ v i from
            fun hd => (hv i hi).1.not_ge (Nat.le_of_dvd (Nat.pos_of_ne_zero (vn i hi)) hd))
          have heq : v i * i ≡ v i * j [MOD s] := by
            rw [Nat.ModEq, Nat.mul_comm (v i) i, Nat.mul_comm (v i) j,
              (hv i hi).2, he, (hv j hj).2]
          exact (Nat.ModEq.cancel_left_of_coprime hc.gcd_eq_one heq).eq_of_lt_of_lt
            (small i hi) (small j hj)
        have h0 : 0 ∉ N.image v := by
          intro he
          obtain ⟨u,hu,he⟩ := mem_image.mp he
          exact vn u hu he
        refine ⟨insert 0 (N.image v),fun _ => ⟨⟨?_,?_⟩,?_⟩⟩
        · intro i hi
          rcases mem_insert.mp hi with rfl | hi
          · exact mem_range.mpr hp.pos
          obtain ⟨u,hu,rfl⟩ := mem_image.mp hi
          exact mem_range.mpr (hv u hu).1
        · rw [ite_eq_left h, card_insert_of_notMem h0, card_image_of_injOn hi]
        · intro hle q hq he
          obtain ⟨u,hu,he⟩ := mem_image.mp ((mem_insert.mp he).resolve_left (nz hle q hq))
          obtain ⟨m,hm,rfl⟩ := mem_image.mp (mem_erase.mp hu).2
          have hm0 : m ≠ 0 := by
            intro hz
            exact (mem_erase.mp hu).1 (by simp [hz])
          obtain ⟨_,_,hq',hd,hj⟩ := ht q hq
          apply forbid_pred_one (Nat.mul_pos (Nat.pos_of_ne_zero hm0) hq'.pos) hp hr
            (hd.trans (term_dvd (dvd_mul_left q m))) (hs s h) (hj m hm)
          rw [Nat.mul_mod, ← he]
          exact (hv _ hu).2
      · refine ⟨{0},fun _ => ⟨⟨singleton_subset_iff.mpr (mem_range.mpr hp.pos),by simp [h]⟩,?_⟩⟩
        intro hle q hq
        exact fun he => nz hle q hq (mem_singleton.mp he)
    · exact ⟨∅,fun h => (hp h).elim⟩
  choose b hb using local_set
  refine ⟨b,fun s hp => (hb s hp).1,?_⟩
  exact missing_sets hY T (fun q hq => mem_range.mpr (ht q hq).1) b
    (fun s hp => (hb s hp).1.1) (fun q hq s hp hle => (hb s hp).2 hle q hq)

#print simultaneous_sieve
#print axioms simultaneous_sieve

open OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- Removing the cofactor shared with one fixed prime divisor gives
a product of exact integer ratios divisible by the modulus, after
including the initial cofactor. -/
theorem anchor_product {m b : ℕ} (hb : b ∈ m.primeFactors) :
    m.properDivisors.lcm a ∣ a (m / b) *
      ∏ p ∈ m.primeFactors.erase b, a (m / p) / a (m / (b*p)) := by
  obtain ⟨hb',hbm,hm⟩ := Nat.mem_primeFactors.mp hb
  rw [cofactor_modulus (Nat.pos_of_ne_zero hm)]
  apply Finset.lcm_dvd
  intro d hd
  obtain ⟨p,hp,rfl⟩ := Finset.mem_image.mp hd
  by_cases h : p = b
  · subst p
    exact dvd_mul_right _ _
  obtain ⟨hp',hpm,_⟩ := Nat.mem_primeFactors.mp hp
  have hbp := ((Nat.coprime_primes hb' hp').mpr (Ne.symm h)).mul_dvd_of_dvd_of_dvd hbm hpm
  have both (x y : ℕ) (hx : 0 < x) (hy : 0 < y) (hxy : x*y ∣ m) :
      m / (x*y) ∣ m / y := by
    obtain ⟨t,ht⟩ := hxy
    rw [ht,Nat.mul_comm (x*y) t,Nat.mul_div_cancel _ (Nat.mul_pos hx hy),
        ← Nat.mul_assoc,Nat.mul_div_cancel _ hy]
    exact dvd_mul_right _ _
  have hsmall := term_dvd (both b p hb'.pos hp'.pos hbp)
  have hbig : a (m / (b*p)) ∣ a (m / b) := by
    rw [Nat.mul_comm b p]
    exact term_dvd (both p b hp'.pos hb'.pos (by rwa [Nat.mul_comm]))
  have hx := Finset.dvd_prod_of_mem (fun r => a (m / r) / a (m / (b*r)))
    (Finset.mem_erase.mpr ⟨h,hp⟩)
  have hy := mul_dvd_mul hbig hx
  rw [Nat.mul_div_cancel' hsmall] at hy
  exact hy

/-- The total increase up to n is controlled by a single earlier modulus.
Any prime factor of that index can serve as the anchor. -/
theorem growth_product {n : ℕ} (hn : 2 ≤ n) :
    ∃ m : ℕ, 2 ≤ m ∧ m ≤ n ∧ ∀ b ∈ m.primeFactors,
      a n ≤ (n+1) * (a (n/2) *
        ∏ p ∈ m.primeFactors.erase b, a (m / p) / a (m / (b*p))) := by
  let L := fun j : ℕ => j.properDivisors.lcm a
  obtain ⟨m,hm,hmax⟩ := Finset.exists_max_image (Icc 2 n) L ⟨2,mem_Icc.mpr ⟨le_rfl,hn⟩⟩
  obtain ⟨hm2,hmn⟩ := mem_Icc.mp hm
  refine ⟨m,hm2,hmn,?_⟩
  intro b hb
  have hl : 0 < L m := Nat.pos_of_ne_zero (Finset.lcm_ne_zero_iff.mpr fun d hd =>
    (term_pos d (Nat.pos_of_mem_properDivisors hd)).ne')
  have hle := interval_moduli (b:=2) le_rfl hn
    (M:=L m) (fun i hi hi' => hmax i (mem_Icc.mpr ⟨hi.le,hi'⟩))
  let f := fun p : ℕ => a (m / p) / a (m / (b*p))
  have hquot : 0 < ∏ p ∈ m.primeFactors.erase b, f p := by
    apply Finset.prod_pos
    intro p hp
    obtain ⟨hp',hpm,_⟩ := Nat.mem_primeFactors.mp (mem_erase.mp hp).2
    have hm0 : 0 < m := by omega
    obtain ⟨hb',hbm,_⟩ := Nat.mem_primeFactors.mp hb
    have hbp := ((Nat.coprime_primes hp' hb').mpr (mem_erase.mp hp).1).mul_dvd_of_dvd_of_dvd hpm hbm
    have hbp' : b*p ∣ m := by rwa [Nat.mul_comm]
    have hpos := Nat.div_pos (Nat.le_of_dvd hm0 hbp') (Nat.mul_pos hb'.pos hp'.pos)
    have hdiv : m / (b*p) ≤ m / p :=
      Nat.div_le_div_left (Nat.le_mul_of_pos_left p hb'.pos) hp'.pos
    exact Nat.div_pos (term_strictMono.monotone hdiv) (term_pos _ hpos)
  obtain ⟨hb',hbm,_⟩ := Nat.mem_primeFactors.mp hb
  have hb0 := Nat.div_pos (Nat.le_of_dvd (by omega : 0 < m) hbm) hb'.pos
  have hmod : L m ≤ a (m / b) * ∏ p ∈ m.primeFactors.erase b, f p :=
    Nat.le_of_dvd (Nat.mul_pos (term_pos _ hb0) hquot) (anchor_product hb)
  have hhalf : m / b ≤ n / 2 :=
    (Nat.div_le_div_left hb'.two_le (by decide : 0 < 2)).trans (Nat.div_le_div_right hmn)
  have h2 : a 2 = 3 := by decide
  calc
    a n ≤ a 2 + (n - 2)*L m := hle
    _ ≤ (n+1)*L m := by
      rw [h2,show n+1 = n-2+3 by omega, Nat.add_mul]
      omega
    _ ≤ _ := Nat.mul_le_mul_left _ (hmod.trans (Nat.mul_le_mul_right _
      (term_strictMono.monotone hhalf)))

#print anchor_product
#print axioms anchor_product
#print growth_product
#print axioms growth_product

/-- A single even predecessor term settles a progression in the 3 row. -/
theorem three_progression (he : 2 ∣ a 2510298074) (j : ℕ) :
    a (3 * 101^(48 + 627574518*j)) ≠ a (3 * 101^(48 + 627574518*j) - 1) + 1 := by
  have hp : 101^627574518 ≡ 1 [MOD 2510298074] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 101) (m := 3) (k := 48) (t := 627574518)
    (by decide) (by decide : 2 ∣ a 3) he (by decide) (by decide) hp j

#print three_progression
#print axioms three_progression

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- The factor 17 at index 59 suffices throughout this progression. -/
theorem seventeen_progression (he : 17 ∣ a 2124701602) (j : ℕ) :
    a (10201 * 59^(55 + 53117540*j)) ≠ a (10201 * 59^(55 + 53117540*j) - 1) + 1 := by
  have hp : 59^53117540 ≡ 1 [MOD 2124701602] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 59) (m := 10201) (k := 55) (t := 53117540)
    (by decide) (by decide +kernel : 17 ∣ a 59) he (by decide) (by decide) hp j

#print seventeen_progression
#print axioms seventeen_progression

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- A second occurrence of 17 gives a different progression. -/
theorem seventeen_prime_progression (he : 17 ∣ a 2322682889) (j : ℕ) :
    a (10201 * 59^(75 + 1161341444*j)) ≠ a (10201 * 59^(75 + 1161341444*j) - 1) + 1 := by
  have hp : 59^1161341444 ≡ 1 [MOD 2322682889] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 59) (m := 10201) (k := 75) (t := 1161341444)
    (by decide) (by decide +kernel : 17 ∣ a 59) he (by decide) (by decide) hp j

#print seventeen_prime_progression
#print axioms seventeen_prime_progression
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.R_oeis_a211384_R1_H1_R1_H2_R1
open Finset

/-- A single base and an arbitrary allowed list of exponents on a block.
The marked indices need not be primes or jumps. -/
theorem exponent_block_mass {r P : ℕ} (hP : 0 < P) (T E : Finset ℕ)
    (ht : ∀ d ∈ T, P ≤ d ∧ ∃ j ∈ E, a d = r^j) :
    T.card ≤ E.card ∧ (∑ d ∈ T, 1 / (d : ℝ)) ≤ (E.card : ℝ) / P := by
  have hc : T.card ≤ E.card := by
    have hsub : T.image a ⊆ E.image (fun j => r^j) := by
      intro x hx
      obtain ⟨d,hd,rfl⟩ := mem_image.mp hx
      obtain ⟨j,hj,he⟩ := (ht d hd).2
      exact mem_image.mpr ⟨j,hj,he.symm⟩
    have h := card_le_card hsub
    rw [card_image_of_injective _ term_strictMono.injective] at h
    exact h.trans card_image_le
  refine ⟨hc, ?_⟩
  calc
    _ ≤ ∑ _d ∈ T, 1 / (P : ℝ) := by
      apply sum_le_sum
      intro d hd
      exact one_div_le_one_div_of_le (by exact_mod_cast hP) (by exact_mod_cast (ht d hd).1)
    _ = (T.card : ℝ) / P := by rw [sum_const, nsmul_eq_mul, ← mul_div_assoc, mul_one]
    _ ≤ _ := div_le_div_of_nonneg_right (by exact_mod_cast hc) (by positivity)

#print exponent_block_mass
#print axioms exponent_block_mass
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- Even without a jump, a predecessor divisor carrying the same base
must be smaller than some proper divisor of the power index. -/
theorem pure_predecessor {n e r t j : ℕ} (hn : 3 ≤ n) (hr : r.Prime)
    (ha : a n = r^t) (he : 1 < e) (hd : e ∣ n-1) (hb : a e = r^j) :
    ∃ d ∈ n.properDivisors, e < d := by
  have hen := Nat.le_of_dvd (by omega : 0 < n-1) hd
  have hj : 0 < j := by
    by_contra! hz
    have h := above_one he
    rw [hb, show j = 0 by omega, pow_zero] at h
    omega
  have hjt : j < t := (Nat.pow_lt_pow_iff_right hr.one_lt).mp (by
    rw [← hb, ← ha]
    exact term_strictMono (by omega))
  have hdiv : a e ∣ a n := by rw [hb, ha]; exact pow_dvd_pow r hjt.le
  have hg := Nat.dvd_sub hdiv (term_dvd hd)
  have hinc := term_strictMono (show n-1 < n by omega)
  have hgap := Nat.le_of_dvd (Nat.sub_pos_of_lt hinc) hg
  by_contra! h
  have hmod : n.properDivisors.lcm a ∣ r^(j-1) := by
    apply Finset.lcm_dvd
    intro d hmem
    have hdn := (Nat.mem_properDivisors.mp hmem).1
    have hlt : d < e := by
      have hle := h d hmem
      have hne : d ≠ e := by
        intro heq
        subst d
        have hf := Nat.dvd_sub hdn hd
        rw [show n - (n-1) = 1 by omega] at hf
        exact (by omega : e ≠ 1) (Nat.eq_one_of_dvd_one hf)
      omega
    have hv := term_dvd hdn
    rw [ha] at hv
    obtain ⟨v,_,hv⟩ := (Nat.dvd_prime_pow hr).mp hv
    have hvj : v < j := (Nat.pow_lt_pow_iff_right hr.one_lt).mp (by
      rw [← hv, ← hb]
      exact term_strictMono hlt)
    rw [hv]
    exact pow_dvd_pow r (by omega)
  have hle := interval_moduli (b:=n-1) (n:=n) (M:=r^(j-1)) (by omega) (by omega)
    (fun i hi hi' => by
      rw [show i = n by omega]
      exact Nat.le_of_dvd (Nat.pow_pos hr.pos) hmod)
  rw [show n-(n-1) = 1 by omega, one_mul] at hle
  have hpow : r^(j-1) < r^j := (Nat.pow_lt_pow_iff_right hr.one_lt).mpr (by omega)
  rw [hb] at hgap
  omega

#print pure_predecessor
#print axioms pure_predecessor
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- Two divisors of an index with a prime-power term impose a small
factor on the larger divisor whenever it is one modulo the smaller. -/
theorem small_factor_predecessor {N e k : ℕ} (he : 1 < e) (hk : 0 < k)
    (heN : e ∣ N) (hdN : k*e + 1 ∣ N) (ha : IsPrimePow (a N)) :
    ∃ c : ℕ, 1 < c ∧ c < k ∧ c ∣ k*e + 1 := by
  obtain ⟨r,t,hr,_,ht⟩ := (isPrimePow_nat_iff _).mp ha
  have hdv := term_dvd hdN
  have hev := term_dvd heN
  rw [← ht] at hdv hev
  obtain ⟨u,_,hu⟩ := (Nat.dvd_prime_pow hr).mp hdv
  obtain ⟨v,_,hv⟩ := (Nat.dvd_prime_pow hr).mp hev
  have hl : e ≤ k*e := by simpa using Nat.mul_le_mul_right e (show 1 ≤ k by omega)
  obtain ⟨d,hd,hed⟩ := pure_predecessor (by omega : 3 ≤ k*e + 1) hr hu he
    (by simp) hv
  obtain ⟨⟨c,hc⟩,hdlt⟩ := Nat.mem_properDivisors.mp hd
  have hc1 : 1 < c := by
    by_contra! h
    have hu' := Nat.mul_le_mul_left d h
    rw [mul_one] at hu'
    omega
  refine ⟨c,hc1,?_,⟨d,hc.trans (mul_comm d c)⟩⟩
  by_contra! h
  have hmul := Nat.mul_le_mul_right e h
  have hsep : e*c + c ≤ d*c := by
    have h' := Nat.mul_le_mul_right c (show e+1 ≤ d by omega)
    rwa [add_mul, one_mul] at h'
  rw [mul_comm e c] at hsep
  omega

#print small_factor_predecessor
#print axioms small_factor_predecessor

theorem double_neighbor {N e : ℕ} (he : 1 < e) (heN : e ∣ N)
    (hdN : 2*e + 1 ∣ N) : ¬ IsPrimePow (a N) := by
  intro ha
  obtain ⟨c,hc,hc',_⟩ := small_factor_predecessor he (by decide : 0 < 2) heN hdN ha
  omega

#print double_neighbor
#print axioms double_neighbor
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- A step arriving at a power cannot more than double the value. -/
theorem pure_half {d r i : ℕ} (hd : 3 ≤ d) (hr : r.Prime)
    (ha : a d = r^i) : a d ≤ 2 * a (d-1) := by
  have hi : 0 < i := by
    by_contra! hz
    have h := above_one (show 1 < d by omega)
    rw [ha, show i = 0 by omega, pow_zero] at h
    omega
  have hdiv : d.properDivisors.lcm a ∣ r^(i-1) := by
    apply Finset.lcm_dvd
    intro j hj
    obtain ⟨hjd,hlt⟩ := Nat.mem_properDivisors.mp hj
    have hv := term_dvd hjd
    rw [ha] at hv
    obtain ⟨v,_,he⟩ := (Nat.dvd_prime_pow hr).mp hv
    have hvi := term_strictMono hlt
    rw [ha,he] at hvi
    have h := (Nat.pow_lt_pow_iff_right hr.one_lt).mp hvi
    rw [he]
    exact pow_dvd_pow r (by omega)
  have hb := interval_moduli (b:=d-1) (n:=d) (M:=r^(i-1)) (by omega) (by omega)
    (fun j hj hj' => by
      rw [show j = d by omega]
      exact Nat.le_of_dvd (Nat.pow_pos hr.pos) hdiv)
  rw [show d - (d-1) = 1 by omega, one_mul] at hb
  have hx : 2*r^(i-1) ≤ a d := by
    calc
      _ ≤ r*r^(i-1) := Nat.mul_le_mul_right _ hr.two_le
      _ = a d := by rw [← pow_succ', Nat.sub_add_cancel hi, ← ha]
  omega

#print pure_half
#print axioms pure_half

/-- The numerator after reducing the ratio at d divides the quotient
of terms at m*d and m. No jump is required at d. -/
theorem reduced_product {m d N : ℕ} (hm : 0 < m) (hd : 3 ≤ d)
    (hn : m*d ∣ N) (hp : IsPrimePow (a N)) :
    a m * a d ∣ a (m*d) * Nat.gcd (a d) (a (d-1)) := by
  obtain ⟨r,t,hr,_,ht⟩ := (isPrimePow_nat_iff _).mp hp
  have hab := term_dvd hn
  rw [← ht] at hab
  obtain ⟨s,_,hs⟩ := (Nat.dvd_prime_pow hr).mp hab
  have hma := term_dvd (dvd_mul_right m d)
  have hda := term_dvd (dvd_mul_left d m)
  rw [hs] at hma hda
  obtain ⟨i,_,hi⟩ := (Nat.dvd_prime_pow hr).mp hma
  obtain ⟨j,_,hj⟩ := (Nat.dvd_prime_pow hr).mp hda
  have hhalf := pure_half hd hr hj
  have hstep := term_strictMono (Nat.mul_lt_mul_of_pos_left
    (show d-1 < d by omega) hm)
  have hprev := term_strictMono (show d-1 < d by omega)
  have hg : Nat.gcd (a m) (a (d-1)) ∣ r^i :=
    dvd_trans (Nat.gcd_dvd_left _ _) (dvd_of_eq hi)
  obtain ⟨v,_,hv⟩ := (Nat.dvd_prime_pow hr).mp hg
  have hvj : v < j := by
    have he := Nat.le_of_dvd (term_pos (d-1) (by omega))
      (Nat.gcd_dvd_right (a m) (a (d-1)))
    rw [hv] at he
    rw [hj] at hprev
    exact (Nat.pow_lt_pow_iff_right hr.one_lt).mp (he.trans_lt hprev)
  have hsmall : a m * a d < 2 * (a (m*d) * Nat.gcd (a m) (a (d-1))) := by
    have hmul := Nat.lcm_dvd (term_dvd (dvd_mul_right m (d-1)))
      (term_dvd (dvd_mul_left (d-1) m))
    have hlt := (Nat.le_of_dvd (term_pos (m*(d-1)) (Nat.mul_pos hm (by omega))) hmul).trans_lt hstep
    have hgpos : 0 < Nat.gcd (a m) (a (d-1)) := by rw [hv]; exact Nat.pow_pos hr.pos
    calc
      _ ≤ a m * (2 * a (d-1)) := Nat.mul_le_mul_left _ hhalf
      _ = 2 * (Nat.lcm (a m) (a (d-1)) * Nat.gcd (a m) (a (d-1))) := by
        rw [mul_comm (Nat.lcm _ _), Nat.gcd_mul_lcm]
        ring
      _ < _ := Nat.mul_lt_mul_of_pos_left (Nat.mul_lt_mul_of_pos_right hlt hgpos) (by decide)
  rw [hv,hi,hj,hs,← pow_add,← pow_add] at hsmall
  have hij : i+j ≤ s+v := by
    by_contra! h
    have he := Nat.pow_le_pow_right hr.pos (show s+v+1 ≤ i+j by omega)
    rw [pow_succ'] at he
    exact (not_lt_of_ge ((Nat.mul_le_mul_right _ hr.two_le).trans he)) hsmall
  have hvd : r^v ∣ Nat.gcd (a d) (a (d-1)) := by
    apply Nat.dvd_gcd
    · rw [hj]
      exact pow_dvd_pow _ hvj.le
    · rw [← hv]
      exact Nat.gcd_dvd_right _ _
  rw [hj] at hvd
  rw [hi,hj,hs,← pow_add]
  exact dvd_trans (pow_dvd_pow r hij) (by rw [pow_add]; exact Nat.mul_dvd_mul dvd_rfl hvd)

#print reduced_product
#print axioms reduced_product

/-- Any list of factors may be removed, in any order. Each occurrence
contributes the numerator of the reduced ratio at that factor. -/
theorem reduced_list {N m : ℕ} (hp : IsPrimePow (a N)) (hm : 0 < m)
    (ds : List ℕ) (hd : ∀ d ∈ ds, 3 ≤ d) (hn : m*ds.prod ∣ N) :
    a m * (ds.map a).prod ∣
      a (m*ds.prod) * (ds.map (fun d => Nat.gcd (a d) (a (d-1)))).prod := by
  induction ds generalizing m with
  | nil => simp
  | cons d ds ih =>
    have hd' := hd d (by simp)
    rw [List.prod_cons, ← mul_assoc] at hn
    have h := reduced_product hm hd' (dvd_trans (dvd_mul_right (m*d) ds.prod) hn) hp
    have hs := ih (Nat.mul_pos hm (by omega : 0 < d))
      (fun e he => hd e (by simp [he])) hn
    simp only [List.map_cons, List.prod_cons]
    rw [← mul_assoc m d, ← mul_assoc (a m) (a d)]
    refine dvd_trans (Nat.mul_dvd_mul h (dvd_refl (ds.map a).prod)) ?_
    rw [mul_right_comm (a (m*d)), mul_left_comm (a (m*d*ds.prod)), mul_comm (Nat.gcd _ _)]
    exact Nat.mul_dvd_mul hs dvd_rfl

#print reduced_list
#print axioms reduced_list
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

set_option maxHeartbeats 4000000 in
set_option maxRecDepth 8192 in
/-- The twenty rows of witnesses14243.csv. The two large sequence
divisibilities are premises. The powers modulo e are checked here. -/
theorem twenty_progressions {m k t e : ℕ}
    (h : (m,k,t,e) ∈ [
      (667,192675,616960,616961),
      (667,257471,1162536,1162537),
      (24679,1002441,1162536,1162537),
      (667,175192,295849,1183397),
      (24679,203544,295849,1183397),
      (667,816181,832934,1665869),
      (667,483510,1475249,2950499),
      (667,372345,497912,2987473),
      (667,1199609,2082682,4165366),
      (667,115413,2582108,5164217),
      (667,429439,1184603,7107619),
      (24679,385283,2400254,7200763),
      (24679,1862429,8030878,8030879),
      (667,361479,3999743,15998974),
      (24679,776693,8711693,17423387),
      (667,4600625,9027126,18054254),
      (667,2885229,35530332,35530333),
      (667,637875,1414556,37485787),
      (24679,1924947,5678700,45594754),
      (24679,4963307,24974649,49949299)])
    (hd : 14243 ∣ a 3017751629) (he : 14243 ∣ a e) (j : ℕ) :
    a (m * 101^(k + t*j)) ≠ a (m * 101^(k + t*j) - 1) + 1 := by
  have hc : 29 ∣ m ∧ 4 ≤ k ∧ m * 101^k ≡ 1 [MOD e] ∧ 101^t ≡ 1 [MOD e] := by
    simp only [List.mem_cons, List.not_mem_nil, or_false, Prod.mk.injEq] at h
    rcases h with h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h | h
    all_goals
      rcases h with ⟨rfl,rfl,rfl,rfl⟩
      refine ⟨by decide, by decide, ?_, ?_⟩
      · rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_mul, Nat.cast_pow, Nat.cast_one,
            Nat.cast_ofNat, Nat.cast_ofNat]
        reduce_mod_char
      · rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
        reduce_mod_char
  obtain ⟨hm,hk,hv,hper⟩ := hc
  have hu : 3017751629 ∣ m * 101^k := by
    rw [show 3017751629 = 29*101^4 by decide]
    exact Nat.mul_dvd_mul hm (pow_dvd_pow _ hk)
  exact periodic_exclusion (by decide) hd he hu hv hper j

#print twenty_progressions
#print axioms twenty_progressions
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
/-- The computed factor 17 at the larger predecessor divisor excludes
all positive multiples of exponent 43 at base 59. -/
theorem period_forty_three (he : 17 ∣ a 2515865158) {k : ℕ}
    (hk : 1 ≤ k) (ht : 43 ∣ k) : a (59^k) ≠ a (59^k-1) + 1 := by
  apply power_family (d:=2515865158) hk ht (by decide)
  intro hc
  have hd : 17 ∣ a (59^1) := by
    rw [pow_one]
    exact (by decide +kernel : 17 ∣ a 59)
  have hv := Nat.dvd_gcd hd he
  rw [hc.gcd_eq_one] at hv
  exact (by decide : ¬ 17 ∣ 1) hv

#print period_forty_three
#print axioms period_forty_three

/-- The small index is 23 times 73. Both term divisibilities are
numerical inputs to the progression statement. -/
theorem twenty_three_progression (hd : 4 ∣ a 1679) (he : 4 ∣ a 3024268981)
    (j : ℕ) :
    a (23 * 73^(62 + 496521762*j)) ≠ a (23 * 73^(62 + 496521762*j) - 1) + 1 := by
  have hp : 73^496521762 ≡ 1 [MOD 3024268981] := by
    rw [← ZMod.natCast_eq_natCast_iff, Nat.cast_pow, Nat.cast_one, Nat.cast_ofNat]
    reduce_mod_char
  exact periodic_exclusion (p := 73) (m := 23) (k := 62) (t := 496521762)
    (by decide) hd he (by decide) (by decide) hp j

#print twenty_three_progression
#print axioms twenty_three_progression

/-- Accumulate growth at several intervals for one pair of divisors.
The sequence of endpoints can have gaps. -/
theorem pair_growth_chain {d e H k : ℕ} (hd : a d ∣ a e) (hh : H ≤ a d + 1)
    (x : ℕ → ℕ) (steps : ∀ i < k, ∃ y, 2 ≤ x i ∧ x i ≤ y ∧ 2*y ≤ x (i+1) ∧
      H ≤ (pairPrimes d e (x i) y).card) :
    H^k * a (x 0) ≤ a (x k) := by
  induction k with
  | zero => simp
  | succ k ih =>
    obtain ⟨y,hx,hy,hend,hcard⟩ := steps k (by omega)
    have ht := coprime_pair_growth (d := d) (e := e) hx hy
    rw [Nat.gcd_eq_left hd] at ht
    rw [pow_succ', mul_assoc]
    exact (Nat.mul_le_mul_left H (ih (fun i hi => steps i (by omega)))).trans
      ((Nat.mul_le_mul_right _ (le_min hh hcard)).trans
        (ht.trans (term_strictMono.monotone hend)))

#print pair_growth_chain
#print axioms pair_growth_chain

/-- The first pair supplies the term size needed for the second.
All prime counts are explicit hypotheses. -/
theorem two_pair_growth {d e f g k h H : ℕ} (hde : a d ∣ a e) (hfg : a f ∣ a g)
    (x z : ℕ → ℕ) (hf : x k ≤ f)
    (first : ∀ i < k, ∃ y, 2 ≤ x i ∧ x i ≤ y ∧ 2*y ≤ x (i+1) ∧
      d ≤ (pairPrimes d e (x i) y).card)
    (size : H ≤ d^k * a (x 0) + 1)
    (second : ∀ i < h, ∃ y, 2 ≤ z i ∧ z i ≤ y ∧ 2*y ≤ z (i+1) ∧
      H ≤ (pairPrimes f g (z i) y).card) :
    H^h * a (z 0) ≤ a (z h) := by
  have hd : d ≤ a d := term_strictMono.id_le d
  have hl := pair_growth_chain hde (hd.trans (Nat.le_succ _)) x first
  have ht := hl.trans (term_strictMono.monotone hf)
  exact pair_growth_chain hfg (size.trans (Nat.add_le_add_right ht 1)) z second

#print two_pair_growth
#print axioms two_pair_growth

private def residue73 : ℕ → ℕ → ℕ
  | 0, _ => 1
  | h+1, k => (residue73 h (k/2) ^ 2 * 73 ^ (k%2)) % 2661218842

private theorem residue73_spec (h k : ℕ) (hk : k < 2^h) :
    73^k ≡ residue73 h k [MOD 2661218842] := by
  induction h generalizing k with
  | zero =>
    rw [pow_zero] at hk
    have : k = 0 := by omega
    rw [this, pow_zero, residue73]
  | succ h ih =>
    rw [pow_succ] at hk
    have step := ((ih (k/2) (by omega)).pow 2).mul_right (73^(k%2))
    rw [← pow_mul, ← pow_add, show k/2*2+k%2 = k by omega] at step
    rw [residue73]
    unfold Nat.ModEq at *
    rw [Nat.mod_mod]
    exact step

/-- The numerical input is just the parity of one large term. -/
theorem eleven_73_progression (he : 2 ∣ a 2661218842) (j : ℕ) :
    a (11*73^(74+665304710*j)) ≠ a (11*73^(74+665304710*j)-1) + 1 := by
  have hr : residue73 30 665304710 = 1 := by decide +kernel
  have period := residue73_spec 30 665304710 (by decide)
  rw [hr] at period
  have base : 11*73^74 ≡ 1 [MOD 2661218842] := by decide +kernel
  have hm := base.mul (period.pow j)
  rw [← pow_mul, mul_assoc, ← pow_add, one_pow, one_mul] at hm
  have hv : 2661218842 ∣ 11*73^(74+665304710*j)-1 := hm.symm.dvd'
  have hu : 11 ∣ 11*73^(74+665304710*j) := dvd_mul_right _ _
  have left := dvd_trans (show 2 ∣ a 11 by decide +kernel) (term_dvd hu)
  have right := dvd_trans he (term_dvd hv)
  omega

#print eleven_73_progression
#print axioms eleven_73_progression
end Lowell

namespace Lowell
open OMA.S_oeis_a211384 OMA.A211384
open OMA.R_oeis_a211384_R1_H1_R1 OMA.R_oeis_a211384_R1_H1_R1_H2_R1

/-- A factor of three at any divisor excludes every odd multiple. -/
theorem odd_multiple_exclusion {n d : ℕ} (ho : ¬ 2 ∣ n)
    (hd : d ∣ n) (h : 3 ∣ a d) : a n ≠ a (n-1) + 1 := by
  have h₁ : 3 ∣ a n := dvd_trans h (term_dvd hd)
  have h₂ := three_dvd_of_even (show 2 ∣ n-1 by omega)
  omega

def quartetDivisors : List ℕ :=
  [543657379, 548185367, 553363367, 576134563,
   1441026331, 1506138481, 1728781979, 1733793713, 2049368341,
   2947295521, 3560299849]

def quartetProducts : List ℕ :=
  [59*503*797*907, 109*211*379*521, 127*239*359*401,
   131*379*401*641, 131*401*523*769, 131*401*599*769, 131*401*769*887,
   131*641*647*839, 137*379*401*797, 137*401*797*887, 197*449*479*839,
   197*479*547*599, 197*479*599*839, 197*479*797*863, 197*599*617*839,
   197*617*797*887, 197*691*797*887, 223*613*743*863, 223*727*743*863,
   227*613*797*863, 233*479*743*941, 233*479*751*883, 233*743*751*941,
   379*479*797*863, 401*691*797*887, 691*733*797*907]

/- Four copies of each base already suffice in the 26 cases.
    The eleven large term residues are numerical hypotheses. -/
set_option maxRecDepth 8192 in
set_option maxHeartbeats 4000000 in
theorem excluded_quartets {n b : ℕ} (ho : ¬ 2 ∣ n)
    (h : ∀ d ∈ quartetDivisors, 3 ∣ a d)
    (hb : b ∈ quartetProducts)
    (hd : b^4 ∣ n) : a n ≠ a (n-1) + 1 := by
  have cover : ∀ t ∈ quartetProducts,
      ∃ d ∈ quartetDivisors, d ∣ t^4 := by decide +kernel
  obtain ⟨d,hm,ht⟩ := cover b hb
  exact odd_multiple_exclusion ho (dvd_trans ht hd) (h d hm)

#print quartetDivisors
#print quartetProducts
#print odd_multiple_exclusion
#print axioms odd_multiple_exclusion
#print excluded_quartets
#print axioms excluded_quartets
end Lowell
