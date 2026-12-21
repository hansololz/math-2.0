# Local Lean statement audit

Generated from the successful 2026-12-21 UTC run of `.\lab.cmd Verify oeis-a211384` with Lean 4.36.0. See [Proof.lean](Proof.lean) for proofs and source credits and [reproduce.md](reproduce.md) for the verification procedure.

LF source SHA-256 `0fc653fa32e06f13f48ced8fb2374547c6ea2e84481382c9e3be09e85f80f6eb`.

These are the types reported by Lean, with proof bodies omitted. Each heading uses the name in namespace `Lowell`. The symbol `a` denotes `OMA.S_oeis_a211384.a`. Definitions used to state the results appear below. In particular, the finite screens are hypotheses and H3 is a proposition. The theorem `h3_iff` proves an equivalence. The conjecture is still open.

## Axiom reports

* `value625` uses no axioms.
* `small_three_blocks` and `covered_progression` use only `propext`.
* The other 148 theorems use only `propext`, `Classical.choice` and `Quot.sound`.

## Definitions

The two lists used in the [four-prime exclusion](high-powers.md#removing-26-sets-of-four-primes) are printed below. The 11 divisibilities by 3 are hypotheses.

```lean
def Lowell.quartetDivisors : List ℕ :=
[543657379, 548185367, 553363367, 576134563, 1441026331, 1506138481, 1728781979, 1733793713, 2049368341, 2947295521,
  3560299849]
def Lowell.quartetProducts : List ℕ :=
[59 * 503 * 797 * 907, 109 * 211 * 379 * 521, 127 * 239 * 359 * 401, 131 * 379 * 401 * 641, 131 * 401 * 523 * 769,
  131 * 401 * 599 * 769, 131 * 401 * 769 * 887, 131 * 641 * 647 * 839, 137 * 379 * 401 * 797, 137 * 401 * 797 * 887,
  197 * 449 * 479 * 839, 197 * 479 * 547 * 599, 197 * 479 * 599 * 839, 197 * 479 * 797 * 863, 197 * 599 * 617 * 839,
  197 * 617 * 797 * 887, 197 * 691 * 797 * 887, 223 * 613 * 743 * 863, 223 * 727 * 743 * 863, 227 * 613 * 797 * 863,
  233 * 479 * 743 * 941, 233 * 479 * 751 * 883, 233 * 743 * 751 * 941, 379 * 479 * 797 * 863, 401 * 691 * 797 * 887,
  691 * 733 * 797 * 907]
```

```lean
def Lowell.residueMass : (ℕ → Finset ℕ) → ℕ → ℝ :=
fun b Y => ∑ d ∈ sqset Y, ∏ p ∈ d.primeFactors, ↑(#(b p)) / ↑p
```

`commonBound B` means
`∀ d e : ℕ, d.Coprime e → Nat.gcd (a d) (a e) ≤ B`.
`pairPrimes d e n y` filters `Finset.Ioc n y` by
`fun t => t.Prime ∧ d ∣ 2*(t-1) ∧ e ∣ 2*(t-1)+1`.
See [common factors](common-bound.md) for the conditional count and
the consequence when there is no such bound.

`goodPrimes n y` filters the integers in `Finset.Ioc n y` by
`fun t => t.Prime ∧ t % 3168 = 545`. The proposition
`progressionSupply n` means
`∀ x : ℕ, n ≤ x → 2521 ≤ (goodPrimes x (1117*x/1000)).card`.
The [evidence for this hypothesis](ap-growth.md) is external to Lean.

```lean
def Lowell.bad : ℕ → ℕ → ℕ → Finset ℕ :=
fun M k X => {n ∈ Finset.Ico 1 (1 + X) | (a (M.gcd n)).primeFactors.card < k}

def Lowell.recip : {m : ℕ} → ZMod m → ℕ → ℝ :=
fun {m} u n => if Nat.Prime n ∧ ↑n = u then (↑n)⁻¹ else 0

def Lowell.PrimeScreen : ℕ → Prop :=
fun B => ∀ (q : ℕ), Nat.Prime q → 19 < q → q ≤ B → ∀ (r j : ℕ), Nat.Prime r → 2 ≤ j → OMA.S_oeis_a211384.a q ≠ r ^ j

def Lowell.SquareScreen : ℕ → Prop :=
fun B => ∀ (p : ℕ), Nat.Prime p → p ^ 2 ≤ B → ∀ (r j : ℕ), Nat.Prime r → 2 ≤ j → OMA.S_oeis_a211384.a (p ^ 2) ≠ r ^ j

def Lowell.LeastScreen : ℕ → Finset ℕ → Prop :=
fun C S => ∀ (p : ℕ), Nat.Prime p → 3 < p → p ≤ C → p ≠ 11 → p ≤ 19 ∨ Nat.Prime (OMA.S_oeis_a211384.a p) → p ∈ S

def OMA.R_oeis_a211384_R1_H1_R1_H2_R1.H3 : Prop :=
∀ (n : ℕ),
  26 ≤ n →
    ¬2 ∣ n →
      ¬IsPrimePow n →
        ¬Nat.Prime (OMA.S_oeis_a211384.a (n - 1) + 1) →
          IsPrimePow (OMA.S_oeis_a211384.a (n - 1) + 1) →
            ¬15 ∣ n →
              ¬33 ∣ n →
                (∀ (d e : ℕ),
                    d ∣ n →
                      e ∣ n →
                        OMA.S_oeis_a211384.a d ∣ OMA.S_oeis_a211384.a e ∨
                          OMA.S_oeis_a211384.a e ∣ OMA.S_oeis_a211384.a d) →
                  (∀ d < n, d ∣ n → (OMA.S_oeis_a211384.a d).Coprime (OMA.S_oeis_a211384.a (n - 1))) →
                    ∃ p, Nat.Prime p ∧ p ∣ n ∧ ¬OMA.S_oeis_a211384.a (n / p) ∣ OMA.S_oeis_a211384.a (n - 1) + 1

def Lowell.sqset : ℕ → Finset ℕ :=
fun Y => filter Squarefree (Icc 1 Y)

def Lowell.sieveMass : ℕ → ℝ :=
fun Y => ∑ d ∈ sqset Y, 1 / ↑d

def Lowell.primeOverlap : ℕ → Prop :=
fun n =>
  2 ≤ n ∧
    ∀ (p : ℕ),
      Nat.Prime p →
        p ∣ n →
          (OMA.S_oeis_a211384.a p).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
            ∀ (q : ℕ), Nat.Prime q → q ∣ n → ¬(OMA.S_oeis_a211384.a p).Coprime (OMA.S_oeis_a211384.a q)

def Lowell.littlePrimes : ℕ → Finset ℕ :=
fun Y => filter Nat.Prime (Icc 1 Y)

def Lowell.primeMass : ℕ → ℝ :=
fun Y => ∑ p ∈ littlePrimes Y, 1 / ↑p

def Lowell.covers : ℕ → ℕ → Finset ℕ → Prop :=
fun Y n S =>
  (∀ p ∈ S, p ∣ n) ∧
    ∀ q ∈ littlePrimes Y, q ∉ S → q ∣ n → ∃ p ∈ S, ¬(OMA.S_oeis_a211384.a p).Coprime (OMA.S_oeis_a211384.a q)

def Lowell.separated : Finset ℕ → Prop :=
fun S => ∀ p ∈ S, ∀ q ∈ S, p ≠ q → (OMA.S_oeis_a211384.a p).Coprime (OMA.S_oeis_a211384.a q)

def Lowell.ProgressionGrid : ℕ → ℕ → ℕ → Prop :=
fun p k m =>
  ∀ (L : ℕ),
    40 * p * m ≤ L →
      L ≤ 47 * p * m → ∃ t, Nat.Prime t ∧ 3 ≤ t ∧ k * (k - 1) ∣ t - 1 ∧ L ≤ (k - 1) * t ∧ (k - 1) * t ≤ L + m
```

## Density and prime factors

### reciprocal_diverges

```lean
∀ {m : ℕ} [NeZero m] {u : ZMod m}, IsUnit u → ¬Summable (recip u)
```

### prime_block

```lean
∀ (m : ℕ) [NeZero m] {ε : ℝ},
  0 < ε → ∃ D, 0 < D ∧ ↑D.totient < ε * ↑D ∧ ∀ (q : ℕ), Nat.Prime q → q ∣ D → m ∣ q - 1
```

### growth_at_link

```lean
∀ {d q n : ℕ},
  0 < n → d ∣ n → q ∣ n → Nat.Prime q → 3 ≤ q → d ∣ q - 1 → (a d).primeFactors.card < (a n).primeFactors.card
```

### link_obstruction

```lean
∀ {d q n : ℕ},
  3 ≤ n →
    1 < d →
      d ∣ n →
        q ∣ n →
          Nat.Prime q →
            3 ≤ q → d ∣ q - 1 → IsPrimePow (a (n - 1) + 1) → ∃ p, Nat.Prime p ∧ p ∣ n ∧ ¬a (n / p) ∣ a (n - 1) + 1
```

### finite_sieve

```lean
∀ (k : ℕ) {ε : ℝ}, 0 < ε → ∃ M N, 0 < M ∧ ∀ (X : ℕ), N ≤ X → ↑(bad M k X).card ≤ ε * ↑X
```

### few_prime_factors

```lean
∀ (k : ℕ),
  Tendsto (fun X => ↑{n ∈ Finset.Ico 1 (1 + X) | (a n).primeFactors.card < k}.card / ↑X) atTop (𝓝 0)
```

### prime_power_density_zero

```lean
Tendsto (fun X => ↑{n ∈ Finset.Ico 1 (1 + X) | IsPrimePow (a n)}.card / ↑X)
  atTop (𝓝 0)
```

### prime_power_jumps_density_zero

```lean
Tendsto
  (fun X => ↑{n ∈ Finset.Ico 1 (1 + X) | a n = a (n - 1) + 1 ∧ IsPrimePow (a (n - 1) + 1)}.card / ↑X) atTop (𝓝 0)
```

## Prime powers at divisor indices

### shared_base

```lean
∀ {n d e : ℕ},
  1 < d → d < e → d ∣ n → e ∣ n → IsPrimePow (a n) → ∃ r i j, Nat.Prime r ∧ 0 < i ∧ i < j ∧ a d = r ^ i ∧ a e = r ^ j
```

### prime_residue

```lean
∀ {q : ℕ}, Nat.Prime q → 3 < q → 2 ∣ a q → q % 12 = 11
```

### three_constraints

```lean
∀ {n : ℕ},
  3 ≤ n →
    ¬2 ∣ n →
      3 ∣ n →
        a n = a (n - 1) + 1 →
          IsPrimePow (a n) →
            (∃ t, 0 < t ∧ a n = 4 ^ t) ∧ ¬9 ∣ n ∧ n % 4 = 3 ∧ ∀ (q : ℕ), Nat.Prime q → 3 < q → q ∣ n → q % 12 = 11
```

### three_times_prime

```lean
∀ {q : ℕ},
  Nat.Prime q →
    3 < q → IsPrimePow (a (3 * q - 1) + 1) → ∃ p, Nat.Prime p ∧ p ∣ 3 * q ∧ ¬a (3 * q / p) ∣ a (3 * q - 1) + 1
```

### large_factor

```lean
∀ {B n d q : ℕ},
  PrimeScreen B → 1 < d → d < q → Nat.Prime q → d ∣ n → q ∣ n → IsPrimePow (a n) → B < q
```

### large_square

```lean
∀ {B n p : ℕ}, SquareScreen B → Nat.Prime p → p ^ 2 ∣ n → IsPrimePow (a n) → B < p ^ 2
```

### small_divisor_prime

```lean
∀ {B n d : ℕ},
  PrimeScreen B → SquareScreen B → 1 < d → d ≤ B → d ∣ n → IsPrimePow (a n) → Nat.Prime d
```

### semiprime_below_square

```lean
∀ {B n : ℕ},
  PrimeScreen B →
    SquareScreen B →
      2 ≤ n →
        ¬IsPrimePow n → n ≤ B ^ 2 → IsPrimePow (a n) → ∃ p q, Nat.Prime p ∧ Nat.Prime q ∧ p < B ∧ B < q ∧ n = p * q
```

### three_below_square

```lean
∀ {B n : ℕ},
  PrimeScreen B →
    3 < n →
      ¬2 ∣ n →
        3 ∣ n → n ≤ 3 * B ^ 2 → IsPrimePow (a (n - 1) + 1) → ∃ p, Nat.Prime p ∧ p ∣ n ∧ ¬a (n / p) ∣ a (n - 1) + 1
```

### even_prime_factor

```lean
∀ {B n q : ℕ},
  PrimeScreen B → ¬2 ∣ n → ¬3 ∣ n → IsPrimePow (a n) → 2 ∣ a n → Nat.Prime q → q ∣ n → B < q ∧ q % 4 = 3
```

### even_below_cube

```lean
∀ {B n : ℕ},
  PrimeScreen B →
    3 < n →
      ¬Nat.Prime n →
        ¬2 ∣ n →
          ¬3 ∣ n →
            n ≤ B ^ 3 →
              IsPrimePow (a (n - 1) + 1) → 2 ∣ a (n - 1) + 1 → ∃ p, Nat.Prime p ∧ p ∣ n ∧ ¬a (n / p) ∣ a (n - 1) + 1
```

## Families and crossed divisors

### crossed_divisors

```lean
∀ {n u v : ℕ}, u ∣ n → v ∣ n - 1 → ¬(a u).Coprime (a v) → a n ≠ a (n - 1) + 1
```

### power_family

```lean
∀ {p j t d k : ℕ},
  j ≤ k → t ∣ k → p ^ t ≡ 1 [MOD d] → ¬(a (p ^ j)).Coprime (a d) → a (p ^ k) ≠ a (p ^ k - 1) + 1
```

### obstructed_cofactor

```lean
∀ {p j t d k : ℕ},
  Nat.Prime p →
    3 ≤ p ^ (k + 1) →
      j ≤ k + 1 → t ∣ k + 1 → p ^ t ≡ 1 [MOD d] → ¬(a (p ^ j)).Coprime (a d) → ¬a (p ^ k) ∣ a (p ^ (k + 1) - 1) + 1
```

### initial_families

```lean
∀ (k : ℕ),
  2 ≤ k →
    (2 ∣ k → OMA.S_oeis_a211384.a (2 ^ k) ≠ OMA.S_oeis_a211384.a (2 ^ k - 1) + 1) ∧
      a (3 ^ k) ≠ a (3 ^ k - 1) + 1 ∧
        (a (5 ^ k) = a (5 ^ k - 1) + 1 ↔ k = 2) ∧ a (7 ^ k) ≠ a (7 ^ k - 1) + 1 ∧ a (11 ^ k) ≠ a (11 ^ k - 1) + 1
```

### value625

```lean
a 625 = 5904632496
```

### small_three_blocks

```lean
3 ∣ a 21 ∧ 3 ∣ a 27 ∧ 3 ∣ a 245 ∧ 3 ∣ a 625
```

### odd_obstruction

```lean
∀ {n d : ℕ}, ¬2 ∣ n → d ∣ n → 3 ∣ a d → a n ≠ a (n - 1) + 1
```

### odd_seven_smooth

```lean
∀ {n : ℕ} (i j k : ℕ),
  n = 3 ^ i * 5 ^ j * 7 ^ k → 7 < n → (a n = a (n - 1) + 1 ↔ n = 25)
```

## Divisor estimates for the growth argument

### divisor_count_obstruction

```lean
∀ (X W s : ℕ),
  0 < W →
    (∀ (d : ℕ), 1 ≤ d → d ≤ X → OMA.S_oeis_a211384.a d ∣ W * d ^ s) →
      #(filter Nat.Prime (Icc 3 X)) ≤
        ∑ w ∈ W.divisors.erase 1, #(W * (w - 1) ^ s).divisors + ∑ j ∈ Icc 2 s, #(W * j ^ s).divisors
```

### divisor_power_bound

```lean
∀ (k n : ℕ), 0 < n → #n.divisors ^ k ≤ (k.factorial * 2 ^ k) ^ 2 ^ k * n
```

### no_polynomial_multiplier

```lean
∀ (B s : ℕ),
  ∃ N, ∀ X ≥ N, ∀ (W : ℕ), 0 < W → W ≤ X ^ B → ∃ d, 1 ≤ d ∧ d ≤ X ∧ ¬OMA.S_oeis_a211384.a d ∣ W * d ^ s
```

## Even and mixed indices

### even_not_prime_power

```lean
∀ {n : ℕ}, 2 < n → 2 ∣ n → ¬IsPrimePow (a n)
```

### mixed_candidates

```lean
∀ {B C n : ℕ} {S : Finset ℕ},
  PrimeScreen B →
    SquareScreen B →
      LeastScreen C S →
        C ≤ B →
          n ≤ C * B →
            3 < n →
              ¬2 ∣ n →
                ¬IsPrimePow n →
                  a n = a (n - 1) + 1 →
                    IsPrimePow (a n) →
                      ∃ p q r i j,
                        p ∈ S ∧
                          Nat.Prime p ∧
                            Nat.Prime q ∧
                              p ≤ C ∧
                                B < q ∧
                                  n = p * q ∧ ¬p ∣ q - 1 ∧ Nat.Prime r ∧ 0 < i ∧ i < j ∧ a p = r ^ i ∧ a q = r ^ j
```

## Growth and reciprocal moduli

### growth_thirteen

```lean
∀ (n : ℕ), 19 ≤ n → n ^ 13 ≤ a n ^ 12
```

### growth_primes

```lean
∀ {k n m : ℕ},
  2 ≤ k → k ≤ n → n ≤ m → min (a k) (m.primeCounting - n.primeCounting) * a n ≤ a (k * m)
```

### growth_scale

```lean
∀ {k : ℕ}, 2 ≤ k → ∀ᶠ (n : ℕ) in atTop, a k * a n ≤ a (k * (2 * n))
```

### growth_cubic

```lean
∀ (C : ℕ), ∀ᶠ (n : ℕ) in atTop, C * n ^ 3 ≤ a n
```

### modulus_lower

```lean
∀ (C : ℕ),
  ∀ᶠ (n : ℕ) in atTop, ¬Nat.Prime n → C ^ 2 * n ^ 3 ≤ n.properDivisors.lcm OMA.S_oeis_a211384.a ^ 2
```

### summable_moduli

```lean
Summable fun n => if 2 ≤ n ∧ ¬Nat.Prime n then 1 / ↑(n.properDivisors.lcm a) else 0
```

## Exponents, predecessor families and H3

### mixed_cofactor_small_exponent

```lean
∀ {B C h n r t : ℕ},
  PrimeScreen B →
    a C ^ h ≤ a B →
      3 ≤ n →
        ¬IsPrimePow n →
          n ≤ C * B →
            Nat.Prime r → a (n - 1) + 1 = r ^ t → t ≤ h + 1 → ∃ p, Nat.Prime p ∧ p ∣ n ∧ ¬a (n / p) ∣ a (n - 1) + 1
```

### divisor_injection

```lean
∀ {n : ℕ}, 0 < n → n.divisors.card ≤ (a n).divisors.card
```

### exponent_count

```lean
∀ {n r t : ℕ}, 0 < n → Nat.Prime r → a n = r ^ t → n.divisors.card ≤ t + 1
```

### exponent_composite

```lean
∀ {B C h n r t : ℕ},
  a C ^ h ≤ a B → 2 ≤ n → ¬Nat.Prime n → B < n → n ≤ C ^ 2 → Nat.Prime r → a n = r ^ t → h + 1 ≤ t
```

### exponent_mixed

```lean
∀ {B C h n r t : ℕ},
  PrimeScreen B → a C ^ h ≤ a B → 2 ≤ n → ¬IsPrimePow n → n ≤ C * B → Nat.Prime r → a n = r ^ t → h + 2 ≤ t
```

### after_odd_prime

```lean
∀ {p : ℕ}, Nat.Prime p → 3 ≤ p → a (p + 1) ≠ a p + 1
```

### after_power_two

```lean
∀ {k : ℕ}, 3 ≤ k → ¬4 ∣ k → a (2 ^ k + 1) ≠ a (2 ^ k) + 1
```

### h3_iff

```lean
H3 ↔
  ∀ (n : ℕ),
    2 ≤ n →
      OMA.S_oeis_a211384.a n = OMA.S_oeis_a211384.a (n - 1) + 1 → IsPrimePow (OMA.S_oeis_a211384.a n) → IsPrimePow n
```

## Fixed-cutoff obstruction and faster growth

### seven_fixed_cutoff

```lean
∀ (D N : ℕ),
  ∃ q > N,
    Nat.Prime q ∧
      5 < q ∧
        (∀ (d : ℕ), 0 < d → d ≤ D → d ∣ q - 1 → ∀ (j : ℕ), OMA.S_oeis_a211384.a d ∣ 7 ^ j - 1) ∧
          ∀ (e : ℕ), 0 < e → e ≤ D → e ∣ 5 * q - 1 → ∀ (t : ℕ), OMA.S_oeis_a211384.a e ∣ 7 ^ (2 * t) - 1
```

### growth_acceleration

```lean
∀ᶠ (p : ℕ) in atTop,
  Nat.Prime p →
    ∀ (R : ℕ),
      0 < R →
        100 * R ^ 2 ≤ p →
          ∀ᶠ (n : ℕ) in atTop,
            R * OMA.S_oeis_a211384.a p * OMA.S_oeis_a211384.a n ≤ OMA.S_oeis_a211384.a (12 * p * n)
```

### growth_fourth

```lean
∀ (k : ℕ), ∀ᶠ (n : ℕ) in atTop, n ^ k ≤ a n ^ 4
```

### growth_superpolynomial

```lean
∀ (k C : ℕ), ∀ᶠ (n : ℕ) in atTop, C * n ^ k ≤ a n
```

### modulus_superpolynomial

```lean
∀ (k C : ℕ),
  ∀ᶠ (n : ℕ) in atTop, ¬Nat.Prime n → C * n ^ k ≤ n.properDivisors.lcm OMA.S_oeis_a211384.a
```

### summable_weighted_moduli

```lean
∀ (k : ℕ),
  Summable fun n => if 2 ≤ n ∧ ¬Nat.Prime n then ↑n ^ k / ↑(n.properDivisors.lcm a) else 0
```

## A sieve for the prime-power step

### missing_residues

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ∀ T ⊆ range X,
      ∀ (b : ℕ → ℕ), (∀ n ∈ T, ∀ (p : ℕ), Nat.Prime p → p ≤ Y → n % p ≠ b p % p) → ↑(#T) * sieveMass Y ≤ ↑X + ↑Y ^ 4
```

### sieveMass_lower

```lean
∀ (Y : ℕ), Real.log ↑(Y + 1) ≤ 2 * sieveMass Y
```

### overlap_of_power_jump

```lean
∀ {n : ℕ}, 2 ≤ n → a n = a (n - 1) + 1 → IsPrimePow (a n) → primeOverlap n
```

### overlap_of_h3_conditions

```lean
∀ {n : ℕ},
  26 ≤ n →
    ¬IsPrimePow n →
      (∀ (d e : ℕ),
          d ∣ n →
            e ∣ n → OMA.S_oeis_a211384.a d ∣ OMA.S_oeis_a211384.a e ∨ OMA.S_oeis_a211384.a e ∣ OMA.S_oeis_a211384.a d) →
        (∀ d < n, d ∣ n → (OMA.S_oeis_a211384.a d).Coprime (OMA.S_oeis_a211384.a (n - 1))) → primeOverlap n
```

### overlap_missing

```lean
∀ {p q : ℕ},
  Nat.Prime p → Nat.Prime q → p ≠ q → ∃ b, ∀ (n : ℕ), primeOverlap n → p ∣ n → n / p % q ≠ b % q
```

### overlap_sieve

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ∀ T ⊆ range X,
      (∀ n ∈ T, primeOverlap n) →
        ↑(#T) * Real.log ↑(Y + 1) ≤ 2 * (↑X + ↑Y ^ 4 + 2 * (↑X * primeMass Y + ↑Y * (1 + ↑Y ^ 4)))
```

### jump_power_sieve

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ↑(#({n ∈ range X | 2 ≤ n ∧ a n = a (n - 1) + 1 ∧ IsPrimePow (a n)})) * Real.log ↑(Y + 1) ≤
      2 * (↑X + ↑Y ^ 4 + 2 * (↑X * primeMass Y + ↑Y * (1 + ↑Y ^ 4)))
```

### primeMass_bound

```lean
∀ {Y : ℕ}, 1 ≤ Y → primeMass Y ≤ 9 + 4 * Real.log (1 + Real.log ↑Y)
```

### overlap_count

```lean
∀ {X : ℕ},
  1 ≤ X →
    ∀ T ⊆ range X, (∀ n ∈ T, primeOverlap n) → ↑(#T) * Real.log ↑X ≤ ↑X * (240 + 80 * Real.log (1 + Real.log ↑X))
```

### jump_power_count

```lean
∀ (X : ℕ),
  1 ≤ X →
    ↑(#({n ∈ range X | 2 ≤ n ∧ a n = a (n - 1) + 1 ∧ IsPrimePow (a n)})) * Real.log ↑X ≤
      ↑X * (240 + 80 * Real.log (1 + Real.log ↑X))
```

### fixed_base_count

```lean
∀ (X r : ℕ),
  1 ≤ X → Nat.Prime r → ↑(#({n ∈ range X | 2 ≤ n ∧ a n = a (n - 1) + 1 ∧ ∃ t, a n = r ^ t})) * Real.log ↑X ≤ 20 * ↑X
```

## Prime representatives

### missing_except

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ∀ T ⊆ range X,
      ∀ S ⊆ littlePrimes Y,
        (∀ p ∈ littlePrimes Y, p ∉ S → ∃ b, ∀ m ∈ T, m % p ≠ b % p) →
          ↑(#T) * sieveMass Y ≤ (↑X + ↑Y ^ 4) * ∏ p ∈ S, ↑p / (↑p - 1)
```

### exists_cover

```lean
∀ (Y n : ℕ), ∃ S ⊆ littlePrimes Y, covers Y n S ∧ separated S
```

### separated_le_factors

```lean
∀ {n Y : ℕ} {S : Finset ℕ},
  2 ≤ n → S ⊆ littlePrimes Y → (∀ p ∈ S, p ∣ n) → separated S → #S ≤ #(a n).primeFactors
```

### separated_sieve

```lean
∀ {X Y k : ℕ},
  1 ≤ Y →
    Y ^ (k + 4) ≤ X →
      ∀ T ⊆ range X,
        (∀ n ∈ T,
            2 ≤ n ∧
              (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
                ∀ S ⊆ littlePrimes Y, (∀ p ∈ S, p ∣ n) → separated S → #S ≤ k) →
          ∀ {z : ℝ},
            0 ≤ z → z ≤ 1 → ↑(#T) * z ^ k * Real.log ↑(Y + 1) ≤ 6 * ↑X * ∏ p ∈ littlePrimes Y, (1 + z / (↑p - 1))
```

### few_factors_sieve

```lean
∀ {X Y k : ℕ},
  1 ≤ Y →
    Y ^ (k + 4) ≤ X →
      ∀ T ⊆ range X,
        (∀ n ∈ T,
            2 ≤ n ∧
              (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
                #(OMA.S_oeis_a211384.a n).primeFactors ≤ k) →
          ∀ {z : ℝ},
            0 ≤ z → z ≤ 1 → ↑(#T) * z ^ k * Real.log ↑(Y + 1) ≤ 6 * ↑X * ∏ p ∈ littlePrimes Y, (1 + z / (↑p - 1))
```

### jump_factors_sieve

```lean
∀ {X Y k : ℕ},
  1 ≤ Y →
    Y ^ (k + 4) ≤ X →
      ∀ {z : ℝ},
        0 ≤ z →
          z ≤ 1 →
            ↑(#({n ∈ range X | 2 ≤ n ∧ a n = a (n - 1) + 1 ∧ #(a n).primeFactors ≤ k})) * z ^ k * Real.log ↑(Y + 1) ≤
              6 * ↑X * ∏ p ∈ littlePrimes Y, (1 + z / (↑p - 1))
```

## Uniform bounds for the number of factors

### squarefree_product

```lean
∀ {Y : ℕ},
  2 ≤ Y → ∏ p ∈ littlePrimes Y, (1 + 1 / ↑p) ≤ 2 * (1 + 16 * Real.log ↑Y)
```

### shifted_prime_sum

```lean
∀ {Y : ℕ},
  2 ≤ Y → ∑ p ∈ littlePrimes Y, 1 / (↑p - 1) ≤ Real.log (2 * (1 + 16 * Real.log ↑Y)) + 2
```

### prime_product_bound

```lean
∀ {Y : ℕ},
  2 ≤ Y →
    ∀ {z : ℝ},
      0 ≤ z → ∏ p ∈ littlePrimes Y, (1 + z / (↑p - 1)) ≤ Real.exp (z * (Real.log (2 * (1 + 16 * Real.log ↑Y)) + 2))
```

### factors_moment

```lean
∀ {X k : ℕ},
  1 ≤ X →
    ∀ T ⊆ range X,
      (∀ n ∈ T,
          2 ≤ n ∧
            (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
              #(OMA.S_oeis_a211384.a n).primeFactors ≤ k) →
        ∀ {z : ℝ},
          0 ≤ z →
            z ≤ 1 →
              ↑(#T) * (1 + Real.log ↑X) * z ^ k ≤ 6 * (↑k + 6) * ↑X * Real.exp (z * (6 + Real.log (1 + Real.log ↑X)))
```

### factors_count

```lean
∀ {X k : ℕ},
  1 ≤ X →
    ∀ T ⊆ range X,
      (∀ n ∈ T,
          2 ≤ n ∧
            (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
              #(OMA.S_oeis_a211384.a n).primeFactors ≤ k) →
        ↑(#T) * (1 + Real.log ↑X) ≤ 6 * (↑k + 6) * ↑X * Real.exp 1 * (6 + Real.log (1 + Real.log ↑X)) ^ k
```

### factors_tail

```lean
∀ {X k : ℕ},
  1 ≤ X →
    ∀ T ⊆ range X,
      (∀ n ∈ T,
          2 ≤ n ∧
            (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1)) ∧
              #(OMA.S_oeis_a211384.a n).primeFactors ≤ k) →
        ∀ {t : ℝ},
          0 < t →
            t ≤ 1 →
              ↑k ≤ t ^ 2 * Real.log (1 + Real.log ↑X) →
                ↑(#T) * (1 + Real.log ↑X) ^ (1 - t) ^ 2 ≤ 6 * (↑k + 6) * ↑X * Real.exp 6
```

### jump_factors_tail

```lean
∀ {X k : ℕ},
  1 ≤ X →
    ∀ {t : ℝ},
      0 < t →
        t ≤ 1 →
          ↑k ≤ t ^ 2 * Real.log (1 + Real.log ↑X) →
            ↑(#({n ∈ range X | 2 ≤ n ∧ a n = a (n - 1) + 1 ∧ #(a n).primeFactors ≤ k})) *
                (1 + Real.log ↑X) ^ (1 - t) ^ 2 ≤
              6 * (↑k + 6) * ↑X * Real.exp 6
```

### covered_progression

```lean
∀ {P u s M : ℕ},
  u * s ≡ 1 [MOD P] →
    (∀ (j : ℕ), 1 ≤ j → j ≤ M → ∃ l, 1 < l ∧ l ≤ s ∧ l ∣ P ∧ l ∣ u + j) →
      ∀ (j : ℕ), 1 ≤ j → j ≤ M → ¬Nat.Prime (s * j + 1)
```

### covered_predecessor

```lean
∀ {s M b d t : ℕ},
  Nat.Prime s →
    M < s → (∀ (j : ℕ), 1 ≤ j → j ≤ M → ¬Nat.Prime (s * j + 1)) → 2 ≤ b → d ≤ s * M → d ∣ b ^ s ^ t - 1 → d ∣ b - 1
```

### proportional_cutoff

```lean
∀ (M N : ℕ),
  ∃ s > N, Nat.Prime s ∧ ∀ (b d t : ℕ), 2 ≤ b → d ≤ s * M → d ∣ b ^ s ^ t - 1 → d ∣ b - 1
```

## Fixed predecessor cutoffs for powers

### predecessor_divisor

```lean
∀ {p k d : ℕ}, 2 ≤ p → 1 ≤ k → d ∣ p ^ k - 1 → k.Coprime d.totient → d ∣ p - 1
```

### square_exponent_barrier

```lean
∀ {p s : ℕ},
  2 ≤ p → Nat.Prime s → 2 ≤ p ^ s ^ 2 - 1 ∧ ¬Nat.Prime (p ^ s ^ 2 - 1) ∧ ∀ d < s, d ∣ p ^ s ^ 2 - 1 → d ∣ p - 1
```

### binary_cutoff

```lean
∀ (D N : ℕ),
  ∃ k > N,
    2 ≤ 2 ^ k - 1 ∧
      ¬Nat.Prime (2 ^ k - 1) ∧
        ∀ (u d : ℕ), u ∣ 2 ^ k → d ≤ D → d ∣ 2 ^ k - 1 → (OMA.S_oeis_a211384.a u).Coprime (OMA.S_oeis_a211384.a d)
```

### power_cutoff_iff

```lean
∀ {p : ℕ},
  2 ≤ p →
    ((∃ D N,
        ∀ k > N,
          2 ≤ p ^ k - 1 →
            ¬Nat.Prime (p ^ k - 1) →
              ∃ u d, u ∣ p ^ k ∧ d ≤ D ∧ d ∣ p ^ k - 1 ∧ ¬(OMA.S_oeis_a211384.a u).Coprime (OMA.S_oeis_a211384.a d)) ↔
      ∃ j, ¬(a (p ^ j)).Coprime (a (p - 1)))
```

## Bounding individual increments

### interval_moduli

```lean
∀ {b n M : ℕ},
  2 ≤ b →
    b ≤ n → (∀ (i : ℕ), b < i → i ≤ n → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ M) → a n ≤ a b + (n - b) * M
```

### inverse_interval

```lean
∀ {n b C D v M : ℕ},
  2 ≤ b →
    b < n →
      (∀ (i : ℕ), b < i → i < n → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ M) →
        C ∣ a n →
          D ∣ a (n - 1) →
            C * v ≡ 1 [MOD D] →
              v < D → a n = a (n - 1) + 1 → ∃ t, a b < C * (v + D * t) ∧ C * (v + D * t) ≤ a b + (n - 1 - b) * M + 1
```

### cofactor_modulus

```lean
∀ {n : ℕ},
  0 < n → n.properDivisors.lcm a = (Finset.image (fun x => n / x) n.primeFactors).lcm a
```

### shared_lcm

```lean
∀ (s : Finset ℕ) (j : ℕ),
  (s.lcm fun i => a (j.gcd i)) * (insert j s).lcm a ∣ a j * s.lcm a
```

### neighbor_exists

```lean
∀ {C D : ℕ},
  0 < C → ∀ (Y : ℕ), ∃ h v k l, 0 < v ∧ v * k = h * l + 1 ∧ h * C ≤ v * D ∧ l * D < k * C ∧ l ≤ Y ∧ Y < l + v
```

### neighbor_gap

```lean
∀ {C D h v k l x y : ℕ},
  0 < C →
    0 < v →
      v * k = h * l + 1 → h * C ≤ v * D → l * D < k * C → y < l + v → D * y < C * x → k * C - l * D ≤ C * x - D * y
```

### certified_gap

```lean
∀ {n b C D h v k l M : ℕ},
  2 ≤ b →
    b < n →
      (∀ (i : ℕ), b < i → i < n → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ M) →
        C ∣ a n →
          D ∣ a (n - 1) →
            0 < v →
              v * k = h * l + 1 →
                h * C ≤ v * D → l * D < k * C → a b + (n - 1 - b) * M < D * (l + v) → k * C - l * D ≤ a n - a (n - 1)
```

## Multiplicative growth from primes in progressions

### progression_step

```lean
∀ {k p t m : ℕ},
  100 ≤ p →
    p ≤ k →
      Nat.Prime k →
        Nat.Prime t →
          3 ≤ t →
            m ≤ t →
              k * (k - 1) ∣ t - 1 →
                a (k * t) < p / 10 * (a p * a m) →
                  a (k * t) < a ((k - 1) * t) + a p * a m → a (k - 1) * a (k * t) = a k * a ((k - 1) * t)
```

### growth_grid

```lean
∀ {p q m : ℕ},
  100 ≤ p →
    0 < m →
      Nat.Prime p →
        Nat.Prime q →
          2 * p < q →
            10 * q ≤ 21 * p → ProgressionGrid p p m → ProgressionGrid p q m → p / 10 * (a p * a m) ≤ a (50 * p * m)
```

### harmonic_transfer

```lean
∀ (V : Finset ℕ),
  (∀ n ∈ V, 0 < n ∧ 2 ≤ #n.primeFactors ∧ IsPrimePow (OMA.S_oeis_a211384.a n)) →
    ∃ M,
      0 < M ∧
        ∀ (X : ℕ),
          ∀ T ⊆ range X,
            (∀ n ∈ T, (OMA.S_oeis_a211384.a n).Coprime (OMA.S_oeis_a211384.a (n - 1))) →
              ↑(#T) * (2 + ∑ n ∈ V, 1 / ↑n) ≤ 2 * (↑X + ↑M)
```

### jumps_zero_of_divergent_mixed

```lean
(∀ (B : ℝ),
    ∃ V, (∀ n ∈ V, 0 < n ∧ 2 ≤ #n.primeFactors ∧ IsPrimePow (OMA.S_oeis_a211384.a n)) ∧ B < ∑ n ∈ V, 1 / ↑n) →
  Tendsto (fun X => ↑(#({n ∈ Ico 1 (1 + X) | a n = a (n - 1) + 1})) / ↑X) atTop (𝓝 0)
```

### three_moduli_gap

```lean
∀ {C D F u v w k h s l H U G : ℕ},
  C ∣ u →
    D ∣ v →
      F ∣ w →
        w ≤ v →
          v < u →
            0 < k →
              k * D * F = h * C * D + s + l * C * F →
                v - w ≤ H → v ≤ U → k * D * F * G + h * C * D * H + s * U < C * D * F → G < u - v
```

### certified_triple

```lean
∀ {C D F b t n M L k h s l G : ℕ},
  2 ≤ b →
    b < n →
      2 ≤ t →
        t < n →
          C ∣ a n →
            D ∣ a (n - 1) →
              F ∣ a t →
                (∀ (i : ℕ), b < i → i < n → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ M) →
                  (∀ (i : ℕ), t < i → i < n → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ L) →
                    0 < k →
                      k * D * F = h * C * D + s + l * C * F →
                        k * D * F * G + h * C * D * ((n - 1 - t) * L) + s * (a b + (n - 1 - b) * M) < C * D * F →
                          G < a n - a (n - 1)
```

### product_at_jump

```lean
∀ {m q : ℕ},
  0 < m →
    2 ≤ q →
      a q = a (q - 1) + 1 →
        (a m).Coprime (a (q - 1)) →
          a m * a q ≤ a (m * q) ∧
            (a (m * q) = a m * a q →
              OMA.S_oeis_a211384.a (m * (q - 1)) = OMA.S_oeis_a211384.a m * OMA.S_oeis_a211384.a (q - 1))
```

### five_growth

```lean
∀ {q : ℕ}, Nat.Prime q → 5 ≤ q → 7 ∣ a q → 8 * a q ≤ a (5 * q)
```

### five_exponent

```lean
∀ {q j t : ℕ}, Nat.Prime q → 5 ≤ q → a q = 7 ^ j → a (5 * q) = 7 ^ t → j + 2 ≤ t
```

### power_product

```lean
∀ {m q : ℕ},
  0 < m → Nat.Prime q → 3 ≤ q → IsPrimePow (a (m * q)) → a m * a q ≤ a (m * q)
```

### five_cofactor

```lean
∀ {q j t : ℕ},
  Nat.Prime q →
    5 ≤ q →
      a q = 7 ^ j →
        a (5 * q - 1) + 1 = 7 ^ t → t ≤ j + 1 → ∃ p, Nat.Prime p ∧ p ∣ 5 * q ∧ ¬a (5 * q / p) ∣ a (5 * q - 1) + 1
```

### four_scale

```lean
∀ {n x : ℕ},
  2 ≤ n →
    n ≤ 6600 * x →
      32884 * x ≤ 5 * n →
        (∀ (j : ℕ),
            6600 ≤ j →
              j ≤ 8220 → ∀ (d : ℕ), 1 ≤ d → d ≤ 2 → ∃ r, Nat.Prime r ∧ d * (j * x) < r ∧ r ≤ d * ((j + 1) * x)) →
          18 * a n ≤ a (5 * n)
```

### growth_eighteen

```lean
∀ᶠ (n : ℕ) in Filter.atTop, 18 * a n ≤ a (5 * n)
```

### finite_eighteen

```lean
∀ {n : ℕ},
  200000000 ≤ n → (∀ (m : ℕ), n ≤ m → ∃ r, Nat.Prime r ∧ m < r ∧ r ≤ m + m / 8220) → 18 * a n ≤ a (5 * n)
```

### progression_growth

```lean
∀ {n y : ℕ}, 2 ≤ n → n ≤ y → min 2521 (goodPrimes n y).card * a n ≤ a (2 * y)
```

### progression_five

```lean
∀ {n : ℕ}, 2 ≤ n → progressionSupply n → 6355441 * a n ≤ a (5 * n)
```

### progression_exponent

```lean
∀ {n k r j t h : ℕ},
  2 ≤ n → progressionSupply n → 5 ≤ k → 0 < r → r ^ h < 6355441 → a n = r ^ j → a (k * n) = r ^ t → j + h < t
```

### coprime_pair_growth

```lean
∀ {d e n y : ℕ},
  2 ≤ n → n ≤ y → min ((a d).gcd (a e) + 1) (pairPrimes d e n y).card * a n ≤ a (2 * y)
```

### bounded_mixed_family

```lean
∀ {n B : ℕ},
  commonBound B →
    1 ≤ B →
      B.factorial < n →
        ¬IsPrimePow n →
          IsPrimePow (a n) → ∃ m p k, 1 < m ∧ m ≤ B ∧ Nat.Prime p ∧ 0 < k ∧ B < p ^ k ∧ m.Coprime p ∧ n = m * p ^ k
```

### bounded_base_unique

```lean
∀ {m p q j k B : ℕ},
  commonBound B →
    1 < m →
      m ≤ B →
        Nat.Prime p →
          Nat.Prime q → B < p ^ j → B < q ^ k → IsPrimePow (a (m * p ^ j)) → IsPrimePow (a (m * q ^ k)) → p = q
```

### bounded_mixed_count

```lean
∀ {B J : ℕ},
  commonBound B →
    1 ≤ B →
      ∀ (T : Finset ℕ),
        (∀ n ∈ T, B.factorial < n ∧ n < 2 ^ J ∧ ¬IsPrimePow n ∧ IsPrimePow (OMA.S_oeis_a211384.a n)) →
          T.card ≤ (B - 1) * (J - 1)
```

### shared_double

```lean
∀ {m u v : ℕ},
  1 < m → m ∣ u → m ∣ v → u < v → IsPrimePow (a u) → IsPrimePow (a v) → 2 * a u ≤ a v
```

### small_multiplier_count

```lean
∀ {M J h : ℕ},
  2 ^ h < a M →
    ∀ (T : Finset ℕ),
      (∀ n ∈ T,
          IsPrimePow (OMA.S_oeis_a211384.a n) ∧
            ∃ m q,
              1 < m ∧
                Nat.Prime q ∧ 3 ≤ q ∧ q < 2 ^ J ∧ n = m * q ∧ OMA.S_oeis_a211384.a n ≤ 2 ^ h * OMA.S_oeis_a211384.a q) →
        #T ≤ (M - 2) * (J * h)
```

### earlier_pair_exclusion

```lean
∀ {d e x m H : ℕ},
  2 ≤ x → 3 ≤ m → H < a d → a d ∣ a e → H < (pairPrimes d e x (3 * x / 2)).card → H * a x < a (m * x)
```

### interval_collapse

```lean
∀ {b s n M : ℕ} {L U : ℕ → ℕ},
  2 ≤ b →
    b ≤ s →
      s ≤ n →
        (∀ (i : ℕ), b < i → i ≤ s → i.properDivisors.lcm OMA.S_oeis_a211384.a ≤ M) →
          L s ≤ a b →
            a b + (s - b) * M ≤ U s →
              (∀ (i : ℕ),
                  s < i →
                    i ≤ n →
                      L i =
                        (L (i - 1) / i.properDivisors.lcm OMA.S_oeis_a211384.a + 1) *
                          i.properDivisors.lcm OMA.S_oeis_a211384.a) →
                (∀ (i : ℕ),
                    s < i →
                      i ≤ n →
                        U i =
                          (U (i - 1) / i.properDivisors.lcm OMA.S_oeis_a211384.a + 1) *
                            i.properDivisors.lcm OMA.S_oeis_a211384.a) →
                  L n = U n → a n = L n
```

### progression_union

```lean
∀ {n y H : ℕ},
  2 ≤ n →
    n ≤ y →
      ∀ (S : Finset ℕ),
        (∀ t ∈ S,
            n < t ∧
              t ≤ y ∧
                Nat.Prime t ∧
                  ∃ d e,
                    d ∣ 2 * (t - 1) ∧
                      e ∣ 2 * (t - 1) + 1 ∧ H ≤ (OMA.S_oeis_a211384.a d).gcd (OMA.S_oeis_a211384.a e) + 1) →
          min H S.card * a n ≤ a (2 * y)
```

### missing_sets

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ∀ T ⊆ range X,
      ∀ (b : ℕ → Finset ℕ),
        (∀ (p : ℕ), Nat.Prime p → b p ⊆ range p) →
          (∀ n ∈ T, ∀ (p : ℕ), Nat.Prime p → p ≤ Y → n % p ∉ b p) → ↑(#T) * residueMass b Y ≤ ↑X + ↑Y ^ 4
```

### singleton_progression

```lean
61 ∣ a 2494751459 →
  ∀ {n : ℕ}, 83 ∣ n → 2494751459 ∣ n - 1 → a n ≠ a (n - 1) + 1
```

### singleton_exclusion

```lean
61 ∣ a 2494751459 → a 4989502919 ≠ a (4989502919 - 1) + 1
```

### progression_records

```lean
∀ {n y H : ℕ},
  2 ≤ n →
    n ≤ y →
      ∀ (S : Finset ℕ),
        (∀ t ∈ S,
            n < t ∧
              t ≤ y ∧
                Nat.Prime t ∧
                  ∃ d e,
                    d ∣ 2 * (t - 1) ∧
                      e ∣ 2 * (t - 1) + 1 ∧ H ≤ (OMA.S_oeis_a211384.a d).gcd (OMA.S_oeis_a211384.a e) + 1) →
          min (↑H) (↑S.card * Real.exp (2 / 3)) * ↑(a n) ≤ ↑(a (2 * y))
```

### tail_progression

```lean
5 ∣ a 1144664411 →
  5 ∣ a 1410894614 → ∀ (j : ℕ), a (1067 * 101 ^ (70 + 352723653 * j)) ≠ a (1067 * 101 ^ (70 + 352723653 * j) - 1) + 1
```

### multiplier_residue

```lean
∀ {D L v r : ℕ},
  D ∣ v → L.Coprime D → L ∣ D * r + 1 → (L ∣ v + 1 ↔ v / D ≡ r [MOD L])
```

### singleton_residue

```lean
∀ {L D r : ℕ},
  L = (a (5832799187 / 83)).lcm (a (5832799187 / 101)) →
    D = 3 * a 2916399593 →
      Nat.Coprime 3 (a 2916399593) →
        L.Coprime D → L ∣ D * r + 1 → (a 5832799187 = a (5832799187 - 1) + 1 ↔ a (5832799187 - 1) / D ≡ r [MOD L])
```

### periodic_exclusion

```lean
∀ {p m k t d e g : ℕ},
  1 < g →
    g ∣ a d →
      g ∣ a e →
        d ∣ m * p ^ k →
          m * p ^ k ≡ 1 [MOD e] →
            p ^ t ≡ 1 [MOD e] → ∀ (j : ℕ), a (m * p ^ (k + t * j)) ≠ a (m * p ^ (k + t * j) - 1) + 1
```

### eleven_progression

```lean
11 ∣ a 1410894614 →
  ∀ (j : ℕ), a (1067 * 101 ^ (70 + 352723653 * j)) ≠ a (1067 * 101 ^ (70 + 352723653 * j) - 1) + 1
```

### square_progression

```lean
41 ∣ a 10201 →
  41 ∣ a 2138539682 → ∀ (j : ℕ), a (23 * 101 ^ (54 + 1069269840 * j)) ≠ a (23 * 101 ^ (54 + 1069269840 * j) - 1) + 1
```

### records_123137

```lean
∀ {n y : ℕ},
  2 ≤ n →
    n ≤ y →
      ∀ (S : Finset ℕ),
        63293 ≤ S.card →
          (∀ t ∈ S,
              n < t ∧
                t ≤ y ∧
                  Nat.Prime t ∧
                    ∃ d e,
                      d ∣ 2 * (t - 1) ∧
                        e ∣ 2 * (t - 1) + 1 ∧ 123137 ≤ (OMA.S_oeis_a211384.a d).gcd (OMA.S_oeis_a211384.a e) + 1) →
            123137 * a n ≤ a (2 * y)
```

### seven_records

```lean
∀ {q j t : ℕ},
  2 ≤ q →
    (∀ (x : ℕ),
        x = q ∨ x = 2 * (1118 * q / 1000) →
          ∃ S,
            63293 ≤ S.card ∧
              ∀ s ∈ S,
                x < s ∧
                  s ≤ 1118 * x / 1000 ∧
                    Nat.Prime s ∧
                      ∃ d e,
                        d ∣ 2 * (s - 1) ∧
                          e ∣ 2 * (s - 1) + 1 ∧ 123137 ≤ (OMA.S_oeis_a211384.a d).gcd (OMA.S_oeis_a211384.a e) + 1) →
      a q = 7 ^ j → a (5 * q) = 7 ^ t → j + 13 ≤ t
```

### cofactor_sieve

```lean
∀ {m r X Y : ℕ},
  1 < m →
    Nat.Prime r →
      r ∣ a m →
        1 ≤ Y →
          ∀ (S T : Finset ℕ),
            (∀ s ∈ S, r ∣ OMA.S_oeis_a211384.a s ∧ ¬s ∣ m ∧ ¬s ∣ m - 1) →
              (∀ q ∈ T,
                  q < X ∧
                    Y < q ∧
                      m < q ∧
                        Nat.Prime q ∧
                          OMA.S_oeis_a211384.a (m * q) = OMA.S_oeis_a211384.a (m * q - 1) + 1 ∧
                            IsPrimePow (OMA.S_oeis_a211384.a (m * q))) →
                ∃ b,
                  (∀ (s : ℕ), Nat.Prime s → b s ⊆ range s ∧ #(b s) = if s ∈ S then 3 else 1) ∧
                    ↑(#T) * residueMass b Y ≤ ↑X + ↑Y ^ 4
```

### anchor_product

```lean
∀ {m b : ℕ},
  b ∈ m.primeFactors → m.properDivisors.lcm a ∣ a (m / b) * ∏ p ∈ m.primeFactors.erase b, a (m / p) / a (m / (b * p))
```

### growth_product

```lean
∀ {n : ℕ},
  2 ≤ n →
    ∃ m,
      2 ≤ m ∧
        m ≤ n ∧
          ∀ b ∈ m.primeFactors,
            OMA.S_oeis_a211384.a n ≤
              (n + 1) *
                (OMA.S_oeis_a211384.a (n / 2) *
                  ∏ p ∈ m.primeFactors.erase b, OMA.S_oeis_a211384.a (m / p) / OMA.S_oeis_a211384.a (m / (b * p)))
```

### simultaneous_sieve

```lean
∀ {r X Y : ℕ},
  Nat.Prime r →
    1 ≤ Y →
      ∀ (S T M : Finset ℕ),
        (∀ s ∈ S, r ∣ OMA.S_oeis_a211384.a s) →
          (∀ q ∈ T,
              q < X ∧
                Y < q ∧
                  Nat.Prime q ∧
                    r ∣ OMA.S_oeis_a211384.a q ∧
                      ∀ m ∈ M, OMA.S_oeis_a211384.a (m * q) = OMA.S_oeis_a211384.a (m * q - 1) + 1) →
            ∃ b,
              (∀ (s : ℕ),
                  Nat.Prime s →
                    b s ⊆ range s ∧ #(b s) = if s ∈ S then #((image (fun m => m % s) M).erase 0) + 1 else 1) ∧
                ↑(#T) * residueMass b Y ≤ ↑X + ↑Y ^ 4
```

### three_progression

```lean
2 ∣ a 2510298074 →
  ∀ (j : ℕ), a (3 * 101 ^ (48 + 627574518 * j)) ≠ a (3 * 101 ^ (48 + 627574518 * j) - 1) + 1
```

### seventeen_progression

```lean
17 ∣ a 2124701602 →
  ∀ (j : ℕ), a (10201 * 59 ^ (55 + 53117540 * j)) ≠ a (10201 * 59 ^ (55 + 53117540 * j) - 1) + 1
```

### seventeen_prime_progression

```lean
17 ∣ a 2322682889 →
  ∀ (j : ℕ), a (10201 * 59 ^ (75 + 1161341444 * j)) ≠ a (10201 * 59 ^ (75 + 1161341444 * j) - 1) + 1
```

### exponent_block_mass

```lean
∀ {r P : ℕ},
  0 < P →
    ∀ (T E : Finset ℕ),
      (∀ d ∈ T, P ≤ d ∧ ∃ j ∈ E, OMA.S_oeis_a211384.a d = r ^ j) → #T ≤ #E ∧ ∑ d ∈ T, 1 / ↑d ≤ ↑(#E) / ↑P
```

### pure_predecessor

```lean
∀ {n e r t j : ℕ},
  3 ≤ n → Nat.Prime r → a n = r ^ t → 1 < e → e ∣ n - 1 → a e = r ^ j → ∃ d ∈ n.properDivisors, e < d
```

### small_factor_predecessor

```lean
∀ {N e k : ℕ},
  1 < e → 0 < k → e ∣ N → k * e + 1 ∣ N → IsPrimePow (a N) → ∃ c, 1 < c ∧ c < k ∧ c ∣ k * e + 1
```

### double_neighbor

```lean
∀ {N e : ℕ}, 1 < e → e ∣ N → 2 * e + 1 ∣ N → ¬IsPrimePow (a N)
```

### pure_half

```lean
∀ {d r i : ℕ}, 3 ≤ d → Nat.Prime r → a d = r ^ i → a d ≤ 2 * a (d - 1)
```

### reduced_product

```lean
∀ {m d N : ℕ},
  0 < m → 3 ≤ d → m * d ∣ N → IsPrimePow (a N) → a m * a d ∣ a (m * d) * (a d).gcd (a (d - 1))
```

### reduced_list

```lean
∀ {N m : ℕ},
  IsPrimePow (a N) →
    0 < m →
      ∀ (ds : List ℕ),
        (∀ d ∈ ds, 3 ≤ d) →
          m * ds.prod ∣ N →
            a m * (List.map a ds).prod ∣ a (m * ds.prod) * (List.map (fun d => (a d).gcd (a (d - 1))) ds).prod
```

### twenty_progressions

```lean
∀ {m k t e : ℕ},
  (m, k, t, e) ∈
      [(667, 192675, 616960, 616961), (667, 257471, 1162536, 1162537), (24679, 1002441, 1162536, 1162537),
        (667, 175192, 295849, 1183397), (24679, 203544, 295849, 1183397), (667, 816181, 832934, 1665869),
        (667, 483510, 1475249, 2950499), (667, 372345, 497912, 2987473), (667, 1199609, 2082682, 4165366),
        (667, 115413, 2582108, 5164217), (667, 429439, 1184603, 7107619), (24679, 385283, 2400254, 7200763),
        (24679, 1862429, 8030878, 8030879), (667, 361479, 3999743, 15998974), (24679, 776693, 8711693, 17423387),
        (667, 4600625, 9027126, 18054254), (667, 2885229, 35530332, 35530333), (667, 637875, 1414556, 37485787),
        (24679, 1924947, 5678700, 45594754), (24679, 4963307, 24974649, 49949299)] →
    14243 ∣ a 3017751629 → 14243 ∣ a e → ∀ (j : ℕ), a (m * 101 ^ (k + t * j)) ≠ a (m * 101 ^ (k + t * j) - 1) + 1
```

### period_forty_three

```lean
17 ∣ a 2515865158 → ∀ {k : ℕ}, 1 ≤ k → 43 ∣ k → a (59 ^ k) ≠ a (59 ^ k - 1) + 1
```

### twenty_three_progression

```lean
4 ∣ a 1679 →
  4 ∣ a 3024268981 → ∀ (j : ℕ), a (23 * 73 ^ (62 + 496521762 * j)) ≠ a (23 * 73 ^ (62 + 496521762 * j) - 1) + 1
```

### progression_missing_sets

```lean
∀ {X Y : ℕ},
  1 ≤ Y →
    ∀ (a D : ℕ),
      ∀ T ⊆ range X,
        ∀ (b : ℕ → Finset ℕ),
          (∀ (p : ℕ), Nat.Prime p → b p ⊆ range p) →
            (∀ (p : ℕ), Nat.Prime p → ¬p.Coprime D → b p = ∅) →
              (∀ j ∈ T, ∀ (p : ℕ), Nat.Prime p → p ≤ Y → (a + D * j) % p ∉ b p) →
                ↑(#T) * residueMass b Y ≤ ↑X + ↑Y ^ 4
```

### pair_growth_chain

```lean
∀ {d e H k : ℕ},
  a d ∣ a e →
    H ≤ a d + 1 →
      ∀ (x : ℕ → ℕ),
        (∀ i < k, ∃ y, 2 ≤ x i ∧ x i ≤ y ∧ 2 * y ≤ x (i + 1) ∧ H ≤ (pairPrimes d e (x i) y).card) →
          H ^ k * a (x 0) ≤ a (x k)
```

### two_pair_growth

```lean
∀ {d e f g k h H : ℕ},
  a d ∣ a e →
    a f ∣ a g →
      ∀ (x z : ℕ → ℕ),
        x k ≤ f →
          (∀ i < k, ∃ y, 2 ≤ x i ∧ x i ≤ y ∧ 2 * y ≤ x (i + 1) ∧ d ≤ (pairPrimes d e (x i) y).card) →
            H ≤ d ^ k * a (x 0) + 1 →
              (∀ i < h, ∃ y, 2 ≤ z i ∧ z i ≤ y ∧ 2 * y ≤ z (i + 1) ∧ H ≤ (pairPrimes f g (z i) y).card) →
                H ^ h * a (z 0) ≤ a (z h)
```

### eleven_73_progression

```lean
2 ∣ a 2661218842 →
  ∀ (j : ℕ), a (11 * 73 ^ (74 + 665304710 * j)) ≠ a (11 * 73 ^ (74 + 665304710 * j) - 1) + 1
```

### odd_multiple_exclusion

```lean
∀ {n d : ℕ}, ¬2 ∣ n → d ∣ n → 3 ∣ a d → a n ≠ a (n - 1) + 1
```

### excluded_quartets

```lean
∀ {n b : ℕ},
  ¬2 ∣ n →
    (∀ d ∈ quartetDivisors, 3 ∣ OMA.S_oeis_a211384.a d) → b ∈ quartetProducts → b ^ 4 ∣ n → a n ≠ a (n - 1) + 1
```
