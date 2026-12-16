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
end Lowell
