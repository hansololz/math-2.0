# oeis-a087597

Source https://oeis.org/A087597
Recorded 2026-12-21

## Exact statement

## Status and references

## Definitions and quantifiers

## Target on 2026-12-22

Root [oeis-a087597](https://lefttosolve.com/p/oeis-a087597). For every B in the naturals there is an m>B with both m and D(m) triangular. D is the decimal value of the list of absolute differences between consecutive digits, preserving internal zeros. A single digit gives D=0. The exact negation is a finite upper bound on all such m. For example D(171)=66=T(11), and 171=T(18). OEIS revision 21, 2024-08-27, https://oeis.org/A087597/internal records infinitude as conjectural. No solution located in search by ID, digit description, GitHub, arXiv or Zenodo. Status unknown. This is weaker than finding an example of every decimal length.

Exact public statement at 42d88159f3366df6d887346d762836f82c77be76

```lean
import Mathlib

/-!
# OEIS A087597: Triangular numbers m such that A040115(m) is also triangular.

Source: https://oeis.org/A087597
Credit: @unserus

OEIS: "Conjecture: Sequence is infinite."
A040115(n) concatenates the absolute differences of adjacent decimal digits of `n`
(`371 ↦ 46`; leading zeros omitted; a one-digit `n` gives `0`). With Mathlib's little-endian
`Nat.digits`, the adjacent differences come out least significant first, and `Nat.ofDigits`
reads them back as the decimal number (leading zeros vanish automatically).
Triangular numbers are `k (k + 1) / 2` for `k ≥ 0` (so `0` is one, as in the data `0, 1, 3, ...`).
OEIS example: `171` is a term since `A040115(171) = 66 = 11 * 12 / 2`.
-/

namespace OMA.S_oeis_a087597

/-- A040115: the absolute differences of adjacent decimal digits of `n`, read as a number. -/
def a040115 (n : ℕ) : ℕ :=
  let l := Nat.digits 10 n
  Nat.ofDigits 10 (List.zipWith (fun a b => Int.natAbs ((a : ℤ) - b)) l l.tail)

/-- `m` is a triangular number. -/
def IsTriangular (m : ℕ) : Prop := ∃ k : ℕ, m = k * (k + 1) / 2

/-- The terms of A087597: triangular `m` with `A040115(m)` triangular. -/
def a087597Set : Set ℕ := {m : ℕ | IsTriangular m ∧ IsTriangular (a040115 m)}

/-- A087597 is infinite. -/
theorem main : a087597Set.Infinite := by
  sorry

end OMA.S_oeis_a087597

```

[First reduction](https://lefttosolve.com/p/oeis-a087597.R1.H2) asks for an equal-width two-block insertion with triangular indices affine in a geometric sum. H1 is merged on main. H2 would complete this route, but it has stringent necessary conditions. H2 is sufficient only. Failure of one construction says nothing about infinitude.

### Bounded search result

The quintic test in `quintic.py` and `gpu.py` targets
A(X)=aX^5+cX^3+dX^2+eX+b with X=10^h. For the square profile 1+8D(m)=(y0+2U(X))^2 the coefficient tests in ascending order are V1/5=y0*U1, V2/5=U1^2+y0*U2, V6/5=U3^2+2U4*U2, V7/5=2U4*U3 and V8/5=U4^2, where V=10D(m). The leading sign of U4 is free. All remaining tests use integer coefficient identities in Python. The separate `sparse.py` test replaces A by aX^6+cX^2+fX+b with cf nonzero. Then V5=0, forcing U2=-U1*U4/U3. Given y0 positive, U1 is positive and U3 and U4 have matching signs. Thus U2 is negative. V3 being positive forces U3 and U4 positive. This avoids a sign search.

No witness was found in either bounded family. The terminal log specifies all bounds and the capped root coefficients. No finite upper bound on the OEIS sequence was proved. The result is inconclusive for the original conjecture.
