import Connect218
import Witness217

/- The avoiding colorings on the original one-based interval, using the
   finite-set progression predicate from Green14. The two private translation
   lemmas are copied from Connect218.lean so that both modules can be audited
   without changing the archived direct proof. See the attribution there. -/
open Set
open scoped Classical
namespace W217

abbrev Coloring := Icc (1 : ℕ) 217 → Fin 2

def Avoids (c : Coloring) : Prop :=
  ¬ ((∃ s : Finset (Icc 1 217), ({(x : ℕ) | x ∈ s}).IsAPOfLength (3 : ℕ) ∧ ∀ x ∈ s, c x = 0) ∨
     (∃ s : Finset (Icc 1 217), ({(x : ℕ) | x ∈ s}).IsAPOfLength (15 : ℕ) ∧ ∀ x ∈ s, c x = 1))

theorem matches_definition :
    (217 ∈ Green14.mixedMonoAPGuaranteeSet 3 15) ↔ ∀ c : Coloring, ¬ Avoids c := by
  change (∀ c : Coloring, _) ↔ _
  simp only [Avoids, not_not]

private lemma progression_at {N k a d : Nat} (hd : 0 < d)
    (c : Icc 1 N → Fin 2) (color : Fin 2)
    (bound : ∀ i : Fin k, a+i.val*d < N)
    (mono : ∀ (i : Fin k) (hi : a+i.val*d < N), c ⟨a+i.val*d+1, by constructor <;> omega⟩ = color) :
    ∃ s : Finset (Icc 1 N), ({(z : Nat) | z ∈ s}).IsAPOfLength k ∧
      ∀ z ∈ s, c z = color := by
  classical
  let value (i : Fin k) := a + i.val*d + 1
  have inj : Function.Injective value := by
    intro i j h
    apply Fin.ext
    exact Nat.eq_of_mul_eq_mul_right hd (by simpa [value] using h)
  let point : Fin k ↪ Icc 1 N := ⟨fun i => ⟨value i, by
    have := bound i
    dsimp [value]
    constructor <;> omega⟩, fun i j h => inj (congrArg Subtype.val h)⟩
  let s := Finset.univ.map point
  have eqs : ({(z : Nat) | z ∈ s} : Set Nat) = range value := by
    ext z
    constructor
    · rintro ⟨y,hy,rfl⟩
      obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp hy
      exact ⟨i,rfl⟩
    · rintro ⟨i,rfl⟩
      exact ⟨point i,Finset.mem_map.mpr ⟨i,Finset.mem_univ _,rfl⟩,rfl⟩
  refine ⟨s, ?_, ?_⟩
  · rw [eqs]
    refine ⟨a+1,d,?_,?_⟩
    · rw [ENat.card_coe_set_eq, ← Set.image_univ, inj.encard_image]
      simp
    · ext z
      constructor
      · rintro ⟨i,rfl⟩
        exact ⟨i.val,by exact_mod_cast i.isLt,by simp [value]; omega⟩
      · rintro ⟨i,hi,rfl⟩
        exact ⟨⟨i,by exact_mod_cast hi⟩,by simp [value]; omega⟩
  · intro z hz
    obtain ⟨i,_,rfl⟩ := Finset.mem_map.mp hz
    exact mono i (bound i)


private lemma extract_progression {N k : ℕ} (hk : 2 ≤ k) (q : ℕ → Fin 2) (col : Fin 2)
    (h : ∃ s : Finset (Icc 1 N), ({(x : ℕ) | x ∈ s}).IsAPOfLength k ∧
      ∀ x ∈ s, q (x.val-1) = col) :
    ∃ a d : Fin N, 0 < d.val ∧ a.val + (k-1)*d.val < N ∧
      ∀ i : Fin k, q (a.val + i.val*d.val) = col := by
  obtain ⟨s,⟨a,d,hcard,hset⟩,hc⟩ := h
  have term (i : ℕ) (hi : i < k) :
      ∃ x ∈ s, (x : ℕ) = a + i*d := by
    change a + i*d ∈ ({(x : ℕ) | x ∈ s} : Set ℕ)
    rw [hset]
    exact ⟨i, by exact_mod_cast hi, by simp⟩
  obtain ⟨x₀, -, hx₀⟩ := term 0 (by omega)
  simp only [Nat.zero_mul, Nat.add_zero] at hx₀
  obtain ⟨x₁, -, hx₁⟩ := term (k-1) (by omega)
  have ha : 1 ≤ a := hx₀ ▸ x₀.property.1
  have hb : a + (k-1)*d ≤ N := hx₁ ▸ x₁.property.2
  have hpos : 0 < d := by
    by_contra! hz
    have hd : d = 0 := by omega
    have heq : ({(x : ℕ) | x ∈ s} : Set ℕ) = {a} := by
      rw [hset]
      ext z
      simp only [hd, nsmul_zero, add_zero, Set.mem_ofPred_eq, Set.mem_singleton_iff]
      constructor
      · rintro ⟨i,hi,rfl⟩
        rfl
      · rintro rfl
        exact ⟨0, by exact_mod_cast (show 0 < k by omega), rfl⟩
    have hone : (k : ℕ∞) = 1 := by rw [← hcard, heq]; simp
    have : k = 1 := by exact_mod_cast hone
    omega
  have hd' : d ≤ (k-1)*d := by
    simpa using Nat.mul_le_mul_right d (show 1 ≤ k-1 by omega)
  refine ⟨⟨a-1,by omega⟩,⟨d,by omega⟩,hpos,by change a-1+(k-1)*d < N; omega,?_⟩
  intro i
  obtain ⟨x,hx,hval⟩ := term i.val i.isLt
  have he := hc x hx
  change q (a - 1 + i.val*d) = col
  convert he using 2
  omega

def project (f : ℕ → Bool) : Coloring :=
  fun x => if f (x.val-1) then 0 else 1

theorem project_valid {f : ℕ → Bool} (hr : NoRedTriples f) (hb : NoBlueRuns f) :
    Avoids (project f) := by
  let q (i : ℕ) : Fin 2 := if f i then 0 else 1
  rintro (red | blue)
  · obtain ⟨a,d,hd,hbound,hc⟩ := extract_progression (N := 217) (by decide : 2 ≤ 3) q 0 red
    have hit (i : Fin 3) : f (a.val + i.val*d.val) = true := by
      have ht := hc i
      simpa [q] using ht
    apply hr a.val d.val hd hbound
    exact ⟨by simpa using hit 0, by simpa using hit 1, by simpa using hit 2⟩
  · obtain ⟨a,d,hd,hbound,hc⟩ := extract_progression (N := 217) (by decide : 2 ≤ 15) q 1 blue
    obtain ⟨t,ht⟩ := hb a.val d.val hd hbound
    have h := hc t
    simp [q,ht] at h

theorem represent {c : Coloring} (bad : Avoids c) :
    ∃ f, NoRedTriples f ∧ NoBlueRuns f ∧ c = project f := by
  let color (n : ℕ) := c ⟨n % 217 + 1, by have := Nat.mod_lt n (by decide : 0 < 217); constructor <;> omega⟩
  let red (n : ℕ) := decide (color n = 0)
  have liftAP {k a d : ℕ} (v : Fin 2) (hd : 0 < d) (he : a + (k-1)*d < 217)
      (h : ∀ t : Fin k, color (a+t.val*d) = v) :
      ∃ s : Finset (Icc 1 217), ({(z : ℕ) | z ∈ s} : Set ℕ).IsAPOfLength k ∧
        ∀ z ∈ s, c z = v := by
    apply progression_at (a := a) hd c v
    · intro i
      have := Nat.mul_le_mul_right d (show i.val ≤ k - 1 by omega)
      omega
    · intro i hi
      simpa only [color, Nat.mod_eq_of_lt hi] using h i
  have noRed (a d : ℕ) (hd : 0 < d) (he : a + 2*d < 217) :
      ¬ ∀ t : Fin 3, red (a+t.val*d) = true := by
    intro h
    exact bad (Or.inl (liftAP (k := 3) 0 hd he (fun t => of_decide_eq_true (h t))))
  have noBlue (a d : ℕ) (hd : 0 < d) (he : a + 14*d < 217) :
      ¬ ∀ t : Fin 15, red (a+t.val*d) = false := by
    intro h
    apply bad
    right
    apply liftAP (k := 15) 1 hd he
    intro t
    have hn : color (a+t.val*d) ≠ 0 := of_decide_eq_false (h t)
    exact (show ∀ v : Fin 2, v ≠ 0 → v = 1 by decide) _ hn
  refine ⟨red, ?_, ?_, ?_⟩
  · intro a d hd he h
    apply noRed a d hd he
    intro t
    fin_cases t
    · simpa using h.1
    · simpa using h.2.1
    · simpa using h.2.2
  · intro a d hd he
    by_contra miss
    apply noBlue a d hd he
    intro t
    exact Bool.eq_false_iff.mpr (fun hw => miss ⟨t, hw⟩)
  · funext x
    have hx := x.property
    change 1 ≤ x.val ∧ x.val ≤ 217 at hx
    have eq : color (x.val-1) = c x := by
      unfold color
      congr 1
      apply Subtype.ext
      change (x.val - 1) % 217 + 1 = x.val
      rw [Nat.mod_eq_of_lt (by omega)]
      omega
    change c x = if decide (color (x.val-1) = 0) then 0 else 1
    rw [eq]
    exact (show ∀ v : Fin 2, v = if decide (v = 0) then 0 else 1 by decide) _

theorem project_eq {f g : ℕ → Bool} (h : SamePrefix f g) : project f = project g := by
  funext x
  have hx := x.property.2
  change x.val ≤ 217 at hx
  simp only [project,h (x.val-1) (by omega)]

abbrev Good := {c : Coloring // Avoids c}

def examples : Bool → Good
  | false => ⟨project representative, project_valid example_valid.1 example_valid.2⟩
  | true => ⟨project (flip representative),
               project_valid (flipRed example_valid.1) (flipBlue example_valid.2)⟩

theorem examples_differ : examples false ≠ examples true := by
  intro he
  have eq := congrArg (fun c : Good => c.val ⟨10, by constructor <;> decide⟩) he
  exact (by decide +kernel : (examples false).val ⟨10, by constructor <;> decide⟩ ≠
      (examples true).val ⟨10, by constructor <;> decide⟩) eq

theorem count_from_classification
    (cover : ∀ f, (NoRedTriples f ∧ NoBlueRuns f) ↔
        SamePrefix f representative ∨ SamePrefix f (flip representative)) :
    Nat.card {c : Coloring // Avoids c} = 2 := by
  have inj : Function.Injective examples := by
    intro a b h
    cases a <;> cases b
    · rfl
    · exact (examples_differ h).elim
    · exact (examples_differ h.symm).elim
    · rfl
  have sur : Function.Surjective examples := by
    rintro ⟨c,hc⟩
    obtain ⟨f,hr,hb,rfl⟩ := represent hc
    rcases (cover f).mp ⟨hr,hb⟩ with h | h
    · exact ⟨false, Subtype.ext (project_eq h).symm⟩
    · exact ⟨true, Subtype.ext (project_eq h).symm⟩
  rw [← Nat.card_congr (Equiv.ofBijective examples ⟨inj,sur⟩)]
  simp

#print Avoids
#print matches_definition
#print axioms matches_definition
#print project_valid
#print axioms project_valid
#print represent
#print axioms represent
#print examples_differ
#print axioms examples_differ
#print count_from_classification
#print axioms count_from_classification
end W217
