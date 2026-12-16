# Local Lean statement audit

Generated from the successful 2026-12-16 UTC run of `.\lab.cmd Verify oeis-a211384` with Lean 4.36.0. See [Proof.lean](Proof.lean) for proofs and source credits and [reproduce.md](reproduce.md) for the verification procedure.

LF source SHA-256 `9db183571150f474364c456bd8db47da2d01e473500f2382278047ae2e996318`.

These are the types reported by Lean, with proof bodies omitted. Each heading uses the name in namespace `Lowell`. The symbol `a` denotes `OMA.S_oeis_a211384.a`. Definitions used to state the results appear below. In particular, the finite screens are hypotheses and H3 is a proposition. The last theorem proves an equivalence. The conjecture is still open.

## Axiom reports

* `value625` uses no axioms.
* `small_three_blocks` uses only `propext`.
* The other 44 theorems use only `propext`, `Classical.choice` and `Quot.sound`.

## Definitions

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
