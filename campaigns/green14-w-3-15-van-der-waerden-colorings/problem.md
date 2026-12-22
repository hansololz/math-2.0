# Green14.W_3_15

## Full theorem verified locally

**Two local Lean proofs now give W(3,15) = 218.** The [length-217 proof](complete/Guide217.md) also establishes [exactly two avoiding colorings](complete/Finite217.report.txt) on positions 1 through 217. They are reversals of each other. The [review and downloads](complete/README.md) include both proofs. Checked on Lean 4.36.0 on 22 December 2026. Site credit remains unconfirmed.

[Left to Solve](https://lefttosolve.com/p/Green14.W_3_15) asks for W(3,15) = 218. This is a known result, see [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433) and [the pinned definition](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/GreensOpenProblems/14.lean). The least N forcing a red triple or blue progression of length 15 in every coloring of [1,N] is 218. R1 handles the lower bound and asks for both endpoint colors.

## Selected [one-point step](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1.H3)

[Parent reduction](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1.lean). Exact H3 from the API, 2026-12-21.

~~~lean
∀ r : Fin 217 → Bool, r 108 = true → r (Fin.ofNat 217 112) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 112 → r i = false) →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 113) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 119) = false →
    r (Fin.ofNat 217 95) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

Negation gives a coloring of 0 through 216 with red positions 108,112 and blue positions 95,101,107,109,110,111,113,119 satisfying the avoidance hypotheses but with no blue progression of 14 ending at 217-d for any d in 1 through 15. Equivalently extend by blue at 217. No red triple is introduced. Every new blue 15-term progression would end there and supply exactly that witness. Conversely an avoiding extension gives the counterexample. No assumption about positions outside this interval is used.

## Current case [first red at 114 after 108](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1.H3)

The same endpoint equivalence applies with the following fixed colors. [Parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1.lean), one point if released.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = true →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 115) = false →
    r (Fin.ofNat 217 106) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

### Sibling [H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1.H1) and [H2](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1.H2)

Same pinned four-way split as H3. H1 fixes 97 red, H2 fixes 97 blue and 115 red. All three statements independently include the same endpoint conclusion. The fourth [proof file](https://github.com/lefttosolve2/open-math-agents/pull/308300/files) is pending from another contributor.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = true →
    r (Fin.ofNat 217 97) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false

∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = true →
    r (Fin.ofNat 217 97) = false →
    r (Fin.ofNat 217 115) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

### [Case 22](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1.H1)

[Parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1.lean). The same equivalence applies after appending blue at 217.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 106) = true →
    r (Fin.ofNat 217 132) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

### [Case 23](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1.H2)

[Parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1.lean). The same equivalence applies after appending blue at 217.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 106) = true →
    r (Fin.ofNat 217 132) = false →
    r (Fin.ofNat 217 120) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

### [Case 30](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H4.R1.H3)

[Parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H4.R1.lean). The same equivalence applies after appending blue at 217.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 116) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 116 → r i = false) →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Case 4 [Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H1)

[Published parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.lean). The endpoint extension is blue.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = true →
    r (Fin.ofNat 217 96) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Case 11 [Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.H1)

[Published parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.lean). The endpoint extension is blue.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = true →
    r (Fin.ofNat 217 101) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Case 2 [Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H1)

[Published parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.lean). The endpoint extension is blue.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = true →
    r (Fin.ofNat 217 102) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Case 29 [Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H3.R1.H3](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H3.R1.H3)

[Published parent](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H3.R1.lean). The endpoint extension is blue.

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 116) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 116 → r i = false) →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 107) = true →
    r (Fin.ofNat 217 133) = false →
    r (Fin.ofNat 217 121) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local case 41 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2.H4.R1.H2](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2.H4.R1.H2) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/180585#reductions/Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2.H4.R1.lean). [Local check report](checks/41.txt).

~~~lean
∀ c : ℕ → Bool, c 108 = true → c 121 = true → c 217 = false →
    (∀ p : ℕ, 108 < p → p < 121 → c p = false) →
    ((c 91 = false ∧ c 93 = false ∧ c 97 = false ∧ c 99 = false ∧ c 101 = true)) →
    ∃ (b : Bool) (a d : ℕ), 0 < d ∧ a + (if b then 2 else 14) * d < 218 ∧
      ∀ t : Fin 15, t.val ≤ (if b then 2 else 14) → c (a + t.val * d) = b
~~~

## Local case 65 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H2.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H2.R1.H4) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H2.R1.lean). [Local check report](checks/65.txt).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 116) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 116 → r i = false) →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 103) = true →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 123) = false →
    r (Fin.ofNat 217 120) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local case 60 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H2.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H2.R1.H4) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H2.R1.lean). [Local check report](checks/60.txt).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = true →
    r (Fin.ofNat 217 120) = false →
    r (Fin.ofNat 217 117) = false →
    r (Fin.ofNat 217 105) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local case 62 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H2](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H2) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.lean). [Local check report](checks/62.txt).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 105) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local case 51 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H3](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H3) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.lean). [Local check report](checks/51.txt).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 98) = false →
    r (Fin.ofNat 217 96) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local case 48 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H3.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H3.R1.H4) from the [merged reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H3.R1.lean). [Local check report](checks/48.txt).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = true →
    r (Fin.ofNat 217 130) = false →
    r (Fin.ofNat 217 118) = false →
    r (Fin.ofNat 217 124) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 54 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1.lean). The [local reduction](groups/54/reductions/) covers this exact parent with 3 [child statements](groups/54/targets.json). [Local checks](groups/54/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = true →
    r (Fin.ofNat 217 115) = false →
    r (Fin.ofNat 217 121) = false →
    r (Fin.ofNat 217 97) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 64 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H1.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H1.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H1.R1.lean). The [local reduction](groups/64/reductions/) covers this exact parent with 2 [child statements](groups/64/targets.json). [Local checks](groups/64/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 116) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 116 → r i = false) →
    r (Fin.ofNat 217 105) = true →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 118) = false →
    r (Fin.ofNat 217 106) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 61 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H1) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.lean). The [local reduction](groups/61/reductions/) covers this exact parent with 3 [child statements](groups/61/targets.json). [Local checks](groups/61/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 100) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 56 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H2](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H2) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191328#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.lean). The [local reduction](groups/56/reductions/) covers this exact parent with 3 [child statements](groups/56/targets.json). [Local checks](groups/56/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 99) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 50 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H2](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H2) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.lean). The [local reduction](groups/50/reductions/) covers this exact parent with 3 [child statements](groups/50/targets.json). [Local checks](groups/50/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 98) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 63 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.lean). The [local reduction](groups/63/reductions/) covers this exact parent with 3 [child statements](groups/63/targets.json). [Local checks](groups/63/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 107) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 59 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H1.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H1.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H1.R1.lean). The [local reduction](groups/59/reductions/) covers this exact parent with 3 [child statements](groups/59/targets.json). [Local checks](groups/59/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 115) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 115 → r i = false) →
    r (Fin.ofNat 217 102) = true →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 116) = false →
    r (Fin.ofNat 217 122) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 46 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.lean). The [local reduction](groups/46/reductions/) covers this exact parent with 4 [child statements](groups/46/targets.json). [Local checks](groups/46/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = true →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 114) = false →
    r (Fin.ofNat 217 120) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 47 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.lean). The [local reduction](groups/47/reductions/) covers this exact parent with 3 [child statements](groups/47/targets.json). [Local checks](groups/47/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = true →
    r (Fin.ofNat 217 96) = false →
    r (Fin.ofNat 217 84) = false →
    r (Fin.ofNat 217 104) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 49 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H1) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.lean). The [local reduction](groups/49/reductions/) covers this exact parent with 4 [child statements](groups/49/targets.json). [Local checks](groups/49/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 102) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 52 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.lean). The [local reduction](groups/52/reductions/) covers this exact parent with 4 [child statements](groups/52/targets.json). [Local checks](groups/52/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 113) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 113 → r i = false) →
    r (Fin.ofNat 217 100) = false →
    r (Fin.ofNat 217 106) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 102) = false →
    r (Fin.ofNat 217 98) = false →
    r (Fin.ofNat 217 96) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 53 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191242#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1.lean). The [local reduction](groups/53/reductions/) covers this exact parent with 4 [child statements](groups/53/targets.json). [Local checks](groups/53/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = true →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 104) = false →
    r (Fin.ofNat 217 116) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 55 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H1](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H1) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191328#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.lean). The [local reduction](groups/55/reductions/) covers this exact parent with 3 [child statements](groups/55/targets.json). [Local checks](groups/55/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 105) = true →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~

## Local group 58 on 2026-12-21

[Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H4](https://lefttosolve.com/p/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H4) from the [published reduction](https://github.com/lefttosolve2/open-math-agents/pull/191328#reductions/Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.lean). The [local reduction](groups/58/reductions/) covers this exact parent with 3 [child statements](groups/58/targets.json). [Local checks](groups/58/checks/).

~~~lean
∀ r : Fin 217 → Bool, r 108 = false → r (Fin.ofNat 217 114) = true →
    (∀ i : Fin 217, 108 < i.val → i.val < 114 → r i = false) →
    r (Fin.ofNat 217 103) = false →
    r (Fin.ofNat 217 101) = false →
    r (Fin.ofNat 217 107) = false →
    r (Fin.ofNat 217 105) = false →
    r (Fin.ofNat 217 99) = false →
    r (Fin.ofNat 217 104) = false →
    (∀ a d : Fin 217, 0 < d.val → a.val + 2 * d.val < 217 →
      ¬ ∀ t : Fin 3, r (Fin.ofNat 217 (a.val + t.val * d.val)) = true) →
    (∀ a d : Fin 217, 0 < d.val → a.val + 14 * d.val < 217 →
      ¬ ∀ t : Fin 15, r (Fin.ofNat 217 (a.val + t.val * d.val)) = false) →
    ∃ d : Fin 16, 0 < d.val ∧ ∀ t : Fin 14,
      r (Fin.ofNat 217 (217 - (14 - t.val) * d.val)) = false
~~~
