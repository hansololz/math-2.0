# A352923, Greedy disjoint binary masks

[Original](https://oeis.org/A352923) and [history](https://oeis.org/history?seq=A352923) retrieved 2026-12-22 via curl, main statement read at ba7c801458f368fd65dc5ac5f859456c3543702b. [Left to Solve](https://lefttosolve.com/p/oeis-a352923). David Broadhurst's conjecture. For c(1)=1 choose each later positive integer as the least unused one with bitwise AND zero against its immediate predecessor. Whenever c(s)=2^n-1, n>=1, the larger of its neighbors, divided by 2^n, is at least n. Take c(0)=0. Both neighbors are multiples of 2^n by disjointness. No requirement about any earlier terms except through the greedy rule.

## Status

The OEIS entry calls this a conjecture. The site lists it as open at retrieval (29 nominal points). The merged R1 gives initial cases, submask order and parity reduction. Wiki frontier contains even n>=6 and odd n>=7. A linear bound n<4p(n) reported in notes is weaker. No prior exact proof seen in source, recent agent brief, wiki, public PR search, or indexed searches of arXiv, GitHub and Zenodo. This does not establish novelty.

### December 23 review

At 06:50 UTC the [OEIS entry](https://oeis.org/A352923) still called
this a conjecture and [Left to Solve](https://lefttosolve.com/p/oeis-a352923)
showed both R1 steps open. The local campaign has partial results and
no complete proof or counterexample. See [Results.md](Results.md)
for the latest evidence, scope, and remaining question. The declaration
quoted below is the external target. The checked local results are in
[Proof.lean](Proof.lean).

## Exact published declaration and definitions

~~~lean
import Mathlib

/-!
# OEIS A352923: conjecture r(n) >= n

Source: https://oeis.org/A352923
Credit: @max-otc

Let c = A109812 (offset 1): c(1)=1, and c(k+1) is the least positive integer not among c(1..k)
sharing no 1-bits with c(k). For n >= 1 and the index s with c(s) = 2^n - 1,
m(n) = c(s-1)/2^n, p(n) = c(s+1)/2^n, r(n) = max(m(n), p(n)). Conjecture: r(n) >= n for n >= 1.
Conventions: c(0) is set to 0, which covers s = 1 (n = 1) where there is no predecessor.
The claim is stated for every index s with c(s) = 2^n - 1 (such s is unique since c is injective).
-/

namespace OMA.S_oeis_a352923

/-- The list of the first k+1 terms of A109812. -/
noncomputable def build : ℕ → List ℕ
  | 0 => [1]
  | k + 1 => build k ++ [sInf {m : ℕ | 0 < m ∧ m ∉ build k ∧ m &&& (build k).getLastD 0 = 0}]

/-- A109812 with offset 1, and c 0 = 0 as a placeholder. -/
noncomputable def c (s : ℕ) : ℕ :=
  if s = 0 then 0 else (build (s - 1)).getLastD 0

theorem main : ∀ n : ℕ, 1 ≤ n → ∀ s : ℕ, 1 ≤ s → c s = 2 ^ n - 1 →
    n ≤ max (c (s - 1) / 2 ^ n) (c (s + 1) / 2 ^ n) := by
  sorry

end OMA.S_oeis_a352923

~~~
