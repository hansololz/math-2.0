# oeis-a211384

Source https://lefttosolve.com/p/oeis-a211384
Recorded 2026-12-15

## Exact statement

For every composite integer n > 1, a(n) = a(n−1) + 1 if and only if n is 10 or 25. This is J. Lowell's 2020 conjecture for [OEIS A211384](https://oeis.org/A211384).

## Status and references

At the [2026-12-15 audit](log.md) the [root](https://lefttosolve.com/p/oeis-a211384) was listed as open. The [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/statements/oeis-a211384.lean) agrees with OEIS. The [suggested H3 step](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H2.R1.H3) is one of five remaining terminal goals. Its proof alone would leave other branches open.

## Research status on 2026-12-21 UTC

**The conjecture remains open in this campaign.** On 2026-12-21 at 07:42 UTC the
[root API](https://lefttosolve.com/api/problems/oeis-a211384) had no
solution, the [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384)
still listed five needed leaves, and the
[public statement](https://lefttosolve.com/p/oeis-a211384) agreed
with Lowell's conjecture. The five leaf APIs, including the
[H3 API](https://lefttosolve.com/api/problems/oeis-a211384.R1.H1.R1.H2.R1.H3),
had no solution. The local proof uses the earlier
[statement and reductions](https://github.com/lefttosolve2/open-math-agents/tree/af2c154ce8e62b00c678b16b974b7a634a443089)
as credited in [Proof.lean](Proof.lean). The earlier indexed [OEIS entry](https://oeis.org/A211384) listed
the conjecture, also visible in [revision 29](https://oeis.org/A211384/internal).
The December 20 direct OEIS refresh failed. Indexed copies may lag recent revisions.
This search cannot rule out private, recent or unindexed work.

The main open prime-power step has a shorter equivalent form.
**If a unit jump ends at a prime power, must the index also be a
prime power?** Here primes count as prime powers. The equivalence,
including every small case, is verified locally as `Lowell.h3_iff`.
See [the proof and exponent bounds](power-transfer.md).

| Result | Evidence and scope |
| --- | --- |
| For \(n=pq\), \(p<q\) primes with \(p\ge n^{1/(\log\log n)^K}\), a prime-power term forces \(\log(A(n)/A(q))\ge(1-o(1))\log p\log(pq^2)/(2\log2)\) outside \(O_K(\log^2(2J))\) of the first \(J\) unit intervals for \(\log\log n\). | [Informal proof uniform over bases](varying-bases.md) for every fixed \(K>0\), with a more general statement for large coprime divisors. |
| In the case \(A(q)=7^j,\ A(5q)=7^t\), a difference \(t-j\le (2-\epsilon)\log_7 q\) is possible in at most \(O_\epsilon(\log(2J))\) of the first \(J\) unit intervals for \(\log\log q\). | [Informal proof using five primes](sparse-scales.md), including a version with a shrinking \(\epsilon\). Here \(q\) is prime. This allows isolated examples. |
| If \(e>1\) and both \(e\) and \(2e+1\) divide \(N\), then \(A(N)\) cannot be a prime power. More generally, with \(ke+1\) in place of \(2e+1\), a prime-power term requires a factor of \(ke+1\) strictly between 1 and \(k\). | [Lean-verified restriction](predecessor-pairs.md) for \(k\ge1\) using the least-multiple rule. The examples and asymptotic comparison to the test on pairs of primes are separate. |
| For all bases together, mixed jumps to prime powers with \(A(d)=r^j,\ j\le d^{1-\delta}\) at any divisor \(d>1\) have reciprocal sum \(o(\log\log X)\) for fixed \(\delta>0\). | [Informal argument](small-exponents.md) including \(d=n\), with stronger exponent thresholds and a Lean-verified finite bound for any list of exponents. |
| If \(md\mid N\), \(m>0,\ d\ge3\) and \(A(N)\) is a prime power, the numerator of the reduced ratio \(A(d)/A(d-1)\) divides \(A(md)/A(m)\). | [Lean-verified product bound](reduced-product.md), including iteration over arbitrary lists with repetition. No unit jump is assumed. |
| For a fixed prime \(r\), put \(H=\log(2+\log\log X)\). Jumps to powers of \(r\) have reciprocal sum \(O_\epsilon(H(\log\log\log H)^{1+\epsilon})\) even for arbitrary cofactors. | [Recursive sieve](recursive-mass.md) and [lower example](recursive-example.md). Relaxing the least-multiple rule on a set of upper Banach density zero permits mixed jumps with sum \(\gg H\log\log\log H\) along a subsequence for any prescribed prime \(r\ge5\). The asymptotic proofs are informal. The [finite sieve on a progression](lean-audit.md#progression_missing_sets) is Lean-verified. |
| For each prime \(r\) and fixed \(h\), mixed jumps to powers of \(r\) with at most \(h\) distinct index factors have reciprocal sum at most \(0.100000014\log\log\log X+o_h(\log\log\log X)\). | [Ranking the cofactors](ranked-cofactors.md) includes all semiprimes for one fixed base. The coefficient uses the numerical prime and prime-square screens. The finite sieve with simultaneous cofactors is Lean-verified. |
| For fixed \(m>1\) the sum of \(1/q\) over odd primes \(q\le X\) giving a unit jump to a prime power at \(mq\) is at most \(\tfrac12\log\log\log X+O_m(1)\). | [Proof and matching example at five](fixed-cofactor.md). The finite sieve inequality is Lean-verified. The matching example allows changes to earlier composite steps on a set of upper Banach density zero. |
| Strict increase, index divisibility and prime steps by themselves allow mixed prime-power jumps of reciprocal mass \(\gg\log\log X\) after any true prefix. | [Construction with varying bases](mixed-example.md). The least-multiple rule is relaxed. |
| These same properties also permit \(\gg X\log\log X/\log X\) mixed prime-power jumps in \([X/4,X]\) for infinitely many \(X\). | [Separate construction](pointwise-example.md) matching the order of the pointwise bound. It uses larger multiples at earlier composite steps. |
| The index 4,989,502,919 has no unit jump. | [Divisor 61](singleton.md) and the [reconstructed prime-index term](singleton-1.json). The implication is Lean-verified with this numerical premise. |
| At 5,832,799,187 every test using a proper divisor on each side fails. | [The new term](singleton-2.json) gives a [single multiplier congruence](singleton.md) equivalent to a unit jump. The multiplier is unknown. |
| The sum of \(1/n\) over jumps to prime powers through \(X\) is \(O(\log\log X)\). With at most \(h\) distinct term factors, the bound is \(O_h((\log\log X)^h)\). | [Informal proof](jump-mass.md) with the finite sieve for arbitrary missing residue sets verified in Lean. |
| Through 2,147,500,000, the only composite unit jumps are at 10 and 25. | Two exact recurrence passes with [initial](verification.csv), [extended](wide.csv), [additional](wide-extra.csv), [stream](stream.csv), [paired](twin.csv) and [continuation](continuation.csv) records. They use shared operands. The separate shifted predecessor search ends at 268,500,000. |
| No composite unit jumps in five separate ranges covering 800 million indices above the continuous scan. | The [combined count of complete blocks](bridges.md#combined-count-of-complete-blocks) covers 763,284,191 composites. The last range ends at 3,666,900,000. Together the prefix and later ranges contain 2,805,685,835 distinct composite indices. The intervening gaps are open. |
| A mixed index through \(4\,611\,756\,250\,000\,000\,000\) with prime-power value must be \(pq\) with primes \(p<2\,147\,500\,000<q\). | [Lean-verified implication and numerical screens](power-transfer.md#updated-numerical-bounds). |
| For \(p=5,7,13,17,19\), the exponent of \(A(n)\) in such a prime-power identity must exceed that of \(A(q)\) by at least 13, 10, 22, 9, 15 respectively, even without the upper endpoint. | [Product argument](product.md) and [growth using the running maximum](ap-record.md). The finite implication is separate from the prime computations and analytic estimate. |
| The mixed indices with prime-power values lie in finitely many one-parameter families up to finitely many exceptions, or \(A(\lfloor\lambda x\rfloor)/A(x)\to\infty\) for every fixed \(\lambda>2\). | [Common-factor argument](common-bound.md). The finite counting and prime-step implications are checked in Lean. |
| A divergent reciprocal sum over mixed indices with prime-power values would imply zero density for all jumps. | [Lean-verified conditional result](harmonic.md). Divergence has not been established. |
| For each fixed bound on the number of distinct odd primes per divisor test, the survivors have either zero density or positive lower density according to a reciprocal cover criterion. Over 47.46 percent survive all tests using at most one odd prime. | [Informal proof and the two-prime graph](covers.md), including the [short calculation](check_covers.py). The two-prime case is undecided. |
| All odd indices \(3^i5^j7^k>7\) have a unit jump exactly at 25. | [Lean-verified locally](smooth.md). The extension to odd composites with no prime factor above 53 uses finite computations. |
| Among odd composites with prime factors at most 97, only 25 and five families remain possible. At most \(0.212737751\log X+O(1)\) indices through \(X\) can give jumps. | [Finite reduction](smooth97.md), [elimination of the \(59\cdot73^k\) family](bridges.md) and [periodic exclusions](smooth-count.md) with [7,362 extra mixed progressions](joint-periods.md#adding-the-cutoff-witnesses) and computational premises. |
| Of 70 remaining cases through exponent 100 across six families, 20 have a first successful divisor cutoff and 50 remain unresolved. | The [latest two comparisons](cutoff97.md#two-more-predecessor-terms) leave the earliest missing divisor at 3,863,418,497. The [parity test](cutoff97.md#the-exponent-74) excludes \(11\cdot73^{74+665304710j}\) for all \(j\ge0\), conditional on the computed parity at 2,661,218,842. See also [period 43](bridges.md#period-43-for-powers-of-59) for powers of 59 and the [progression starting at exponent 62](bridges.md#a-successful-predecessor-test-beyond-three-billion) for \(23\cdot73^k\). |
| The remaining exponent fractions for pure powers of 2 and 59 are at most 0.134567286 and 0.159194131. | [Additional period witnesses](period-bank.md) with exact recurrence and arithmetic checks. The least unresolved exponents are 41 and 13. |
| For \(n=mq,\ m>1,\ q\) an odd prime, if \(A(n)\) is a prime power, any fixed upper bound on \(A(n)/A(q)\) leaves only finitely many pairs. A polynomial bound in \(n\) leaves \(X^{o(1)}\) indices through \(X\). | [Multiplier estimates](multipliers.md) and [a restriction on scales](windows.md). Finite implications verified in Lean. The analytic arguments are informal. |
| For odd 101-smooth composites the count is at most \(0.001949168(\log X)^2+O(\log X)\). Outside \(59^i101^j\) with \(i,j\ge4\), the bound is \(0.569276674\log X+O(1)\). | [Two-exponent sieve](smooth101.md), [classification for multiples of 101](tail101-results.md), [joint count](joint-periods.md) and [four-exponent count](high-powers.md). |
| Excluded \(1067\cdot101^{70},\ 23\cdot101^{54},\ 3\cdot101^{48},\ 101^2\cdot59^{55},\ 101^2\cdot59^{75}\) and five corresponding exponent progressions. | [Exact cutoffs and extended sieve](tail101-results.md). In all 103 remaining cases no pair of divisors through 3,850,234,836 suffices. In 89 cases the obstruction persists through 4,474,597,242 and in 43 through 10,510,100,500. |
| For 3,741 prime bases, every exponent at least two is settled. The least unresolved binary exponent is 41. | [Initial](all-exponents.csv), [wide](wide-gcd.csv), [additional](wide-gcd-extra.csv), [stream](stream-gcd.csv), [paired](twin-gcd.csv) and [continuation](continuation-gcd.csv) gcd witnesses, the scan and the formal family theorem. The known exception is \(5^2\). See also [binary checks](smooth.md). |
| At \(83\cdot59^4\) the gap has 6557 bits. | The [three-modulus certificate](three-moduli.md) already forces a gap above \(2^{1581}\) from a shorter prefix. |
| For jumps with few term factors there is a uniform bound on intervals anywhere. The proportion losing at least \(h\) distinct prime factors over the two sides is \(O(2^{-h})\) in initial segments. | [Informal factor-count estimates](interval-sieve.md). |
| Terms with fewer than any fixed number of distinct prime factors have natural density zero. | [Lean-verified locally](factor-density.md). In particular this holds for jumps to prime powers. |
| \(A(n)\) eventually exceeds every fixed polynomial, and reciprocal moduli at composite indices are summable with every polynomial weight. | [Lean-verified growth argument](acceleration.md) and [consequences](growth.md). |
| Fixed cutoffs on the two predecessor divisor tests cannot settle the \(5q\) case of H3. | [Lean-verified obstruction](power-transfer.md#what-fixed-divisor-tests-can-miss). |
| Infinitely many semiprimes pass all crossed-divisor tests with predecessor divisors through \(n^{1/16}\), including examples \(2q\) with composite predecessor. | [Informal proof using the lower sieve](growing-cutoff.md). |
| At binary indices \(2^k\) with composite predecessor, a cutoff of order \(\sqrt{k}\log k\) can still miss every nontrivial predecessor divisor. | [Stronger estimate](power-gaps.md) using a covering theorem and Linnik's theorem, with the finite implications checked in Lean. |
| A fixed predecessor cutoff can supply common factors for all sufficiently large powers with composite predecessor exactly when a single \(p-1\) witness exists. | [Lean-verified equivalence](smooth.md#what-a-fixed-predecessor-cutoff-can-prove). Base 2 has no such witness. |
| The number of indices below \(X\) passing the H3 chain and coprimality tests in its mixed-index range is \(O(X\log\log X/\log X)\). | [Lean-verified finite inequalities](sieve.md), also covering all prime-power jumps. |
| Jumps to values with at most \(c\log(1+\log X)\) distinct prime factors have count \(o(X)\) for any fixed \(0<c<1\). | [Lean-verified uniform inequalities](jump-factors.md) and an elementary limit. |
| Two related counts apply to all terms with few prime factors and jumps losing many prime factors relative to their indices. | Informal proofs for [all terms](all-factors.md) and [the factor deficit](deficit.md). |
| The upper asymptotic density of all unit jumps is below 22.5735 percent. | [Congruence argument](density.md) plus two finite computations using 200 million terms. This is a bound over all indices, without a random-residue assumption. |
| For some constant \(c>0\), eventually \(A(n)\ge n^{c\log\log n}\). | [Informal proof](progressions.md) using Thorner and Zaman. The finite implication under the two prime assumptions is verified locally in Lean. |
| As \(n\to\infty\), \(\log A(n)\ll n^\sigma\exp(-(C_*+o(1))(\log n)^{2-\sigma}/\log\log n)\) with \(C_*>0\). | [Primorial bound](primorial-growth.md) and a matching example for the local increment inequalities. The example omits index divisibility. The asymptotic proof is informal. |
| For every \(n\ge1\), \(\log A(n)\le28 n^\sigma\) where the odd-prime sum \(\sum p^{-\sigma}=1\) and \(1.224<\sigma<1.225\). From 1.5 billion on the constant improves to \(10^{-6}\) using the checked prefix. | [Dyadic increments](upper-growth.md), [rational checks](upper_growth.py) and [prefix check](upper_prefix.py). The first bound is independent of the stored sequence. The finite product inequalities are Lean-verified. |
| The number of odd 643-smooth composite unit jumps through \(X\) is \(O((\log X)^3)\). Through prime 997 the bound is \(0.000077648(\log X)^4+O((\log X)^3)\). | [Four-exponent count](high-powers.md#removing-26-sets-of-four-primes) with 37 additional divisibility witnesses. |
| If coprime adjacent terms have positive upper Banach density, large losses of distinct prime factors among all terms have a tail faster than any exponential. | [Informal proof](loss-moments.md) including a factorial bound on the reciprocal mass of mixed prime-power terms and an unconditional tradeoff. |
| At 380273043 the gap is at least \(2^{1478}\) even though the adjacent recurrence moduli are coprime. | [Determinant certificate](gap.md), a Lean-verified implication with computational premises. |

The [151 audited statements](lean-audit.md) were checked locally with
Lean and Mathlib 4.36.0. The tracker's
upstream revision pins 4.33.1. See [reproduction instructions](reproduce.md),
[next questions](queue.md) and the [full research log](log.md).

## Definitions and quantifiers

Start with a(1) = 1 and a(2) = 3. For n > 2, take the least multiple of the LCM of a(d) for all positive proper divisors d of n that strictly exceeds a(n−1).

## Suggested starting step

[H3 in the audited reduction](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/reductions/oeis-a211384.R1.H1.R1.H2.R1.lean) concerns a composite prime power candidate a(n−1)+1 at an odd index n with at least two distinct prime factors. The other assumptions and the exact conclusion are below.

```lean
def H3 : Prop := ∀ n : ℕ, 26 ≤ n → ¬ 2 ∣ n → ¬ IsPrimePow n →
  ¬ (a (n - 1) + 1).Prime → IsPrimePow (a (n - 1) + 1) →
  ¬ 15 ∣ n → ¬ 33 ∣ n →
  (∀ d e : ℕ, d ∣ n → e ∣ n → a d ∣ a e ∨ a e ∣ a d) →
  (∀ d : ℕ, d < n → d ∣ n → Nat.Coprime (a d) (a (n - 1))) →
  ∃ p : ℕ, p.Prime ∧ p ∣ n ∧ ¬ a (n / p) ∣ a (n - 1) + 1
```
