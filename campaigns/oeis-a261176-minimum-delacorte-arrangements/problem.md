# A261176 · Minimum Delacorte arrangements

[OEIS internal](https://oeis.org/A261176/internal), [tracker](https://lefttosolve.com/p/oeis-a261176), [archived contest report](https://web.archive.org/web/20240227065655/http://azspcs.com/Contest/DelacorteNumbers/FinalReport). Read Dec 22, 2026 UTC. Credited to Hugo Pfoertner, from Al Zimmermann's contest. Formal statement by @max-otc.

For 1 ≤ n ≤ 23 the conjecture says the minimum over bijections from n × n cells to labels 1..n² equals the table entry. Each unordered pair contributes the gcd of labels times squared Euclidean distance of the two cells. The half ordered sum in Lean agrees because the diagonal vanishes and terms are symmetric. The sole 1×1 arrangement costs zero. The upper bounds beyond order 23 are outside the target. OEIS states entries beyond n=5 are conjectured. It reports at least five independent verifications through 17.

[Upstream statement](https://github.com/lefttosolve2/open-math-agents/blob/ed979c3eea5f2b4be639d68a6102511d31a03df4/statements/oeis-a261176.lean) uses 429647 at order 11. OEIS revision 18 still says 429467. See [closed issue 186846](https://github.com/lefttosolve2/open-math-agents/issues/186846) and the corrected upstream grid. We use only orders 18..23 with identical values, objective, ranges and quantifiers in both versions. A strict improvement at any one of those orders refutes both tables, independent of order 11.

The six targets are 9053512, 12622814, 17359779, 23503546, 31347788, 41161317. We use the original final report layouts and check against the packed R2 source by @perturbedmuffin. Orders 20 and 23 include the post-contest records of Hanhong Xue and Mammel / Meyrignac.

## Pinned Lean declaration and definitions

```lean
namespace OMA.S_oeis_a261176

/-- Half the sum over ordered pairs of cells of gcd of entries times squared distance. -/
def cost (n : ℕ) (f : Fin n × Fin n → ℕ) : ℕ :=
  (∑ p : Fin n × Fin n, ∑ q : Fin n × Fin n,
    Nat.gcd (f p) (f q) *
      ((Int.natAbs (((p.1 : ℕ) : ℤ) - ((q.1 : ℕ) : ℤ))) ^ 2 +
       (Int.natAbs (((p.2 : ℕ) : ℤ) - ((q.2 : ℕ) : ℤ))) ^ 2)) / 2

/-- Minimum cost over arrangements (injective maps into 1..n^2, hence bijections). -/
noncomputable def a (n : ℕ) : ℕ :=
  sInf {c | ∃ f : Fin n × Fin n → ℕ, Function.Injective f ∧
    (∀ p, 1 ≤ f p ∧ f p ≤ n ^ 2) ∧ c = cost n f}

/-- The listed data terms a(1)..a(23). -/
def data : List ℕ :=
  [0, 9, 126, 802, 3158, 10040, 25464, 58837, 123422, 238203, 429647, 733923,
   1200319, 1912928, 2945116, 4369570, 6338678, 9053512, 12622814, 17359779,
   23503546, 31347788, 41161317]

theorem main : ∀ n : ℕ, 1 ≤ n → n ≤ 23 → a n = data.getD (n - 1) 0 := by
  sorry

end OMA.S_oeis_a261176

```
