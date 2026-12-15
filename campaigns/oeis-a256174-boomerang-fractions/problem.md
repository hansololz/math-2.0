# A256174 · Boomerang Fractions

[Left to Solve](https://lefttosolve.com/p/oeis-a256174) · [OEIS](https://oeis.org/A256174) · [Start here](resume.md) · [Log](log.md)

## Main question

Start at 1. The first move adds 1/N. Each subsequent move adds 1/N or takes the reciprocal. Write a(N) for the fewest moves returning to 1. For every integer B ≥ 1, prove or refute

    a(B(B+1)) = 2(B+1).

Set N = B(B+1). Add B+1 times to reach (B+1)/B, invert to get B/(B+1), then add B times to reach 1. This takes 2B+2 moves. The missing part is to rule out shorter returns.

## Current results · 2026-12-15 UTC

The full lower bound remains open. The verified construction above supplies the upper bound. The following results concern the lower bound. A run is a maximal group of additions between reciprocal steps after normalization.

For every integer \(N>s^2\), a balanced four-run return must satisfy **\(9N^{11}<s^{31}\)**. This [signed divisor argument](signed-index.md) is Lean-verified as `Boomerang.Four.signed_bound`. At \(N=B(B+1)\) it rules out four-run subtotals up to \((9N^{11})^{1/31}\), independently of the prime factors of \(B\) and \(B+1\).

There is also an exclusion at the other end of the range. If a balanced four-run return at \(N=B(B+1)\) has subtotal \(s<B\), put \(t=B-s\). Then **\(t\ge41\)** by [two enumerations of a finite set](fixed-strip.md). The [quartic argument](top-gap.md) with [shifted coefficients](shift-gap.md) gives \(B<2^{261}(2t+1)^{88}\), so every fixed gap occurs at most finitely often. Lean verifies the two defining equations, the bounds on \(E,L\), the divisibility test and the integer factor obstructions at infinity. The size estimate and the computations are separate informal proofs.

For \(S=\gcd(xy,s^2)\) the [shared-factor bound](shared.md) strengthens this to **\(9N^{11}S^4<s^{31}\)**. Both the inequality and the corresponding divisibilities of the endpoint divisors are Lean-verified.

The quotient \(C=xy((s-x)(s-y))^2/N^2\) must be **composite** by an [informal proof with exact computations](prime-exclusion.md). Its [endpoint estimate](prime-gap.md) and polynomial certificate are separate from the Lean verification. The [square identity and preliminary prime restrictions](index-prime.md) are Lean-verified. A [separate computational proof](index-gap.md#strengthening-the-bound-on-the-denominator) gives **\(32768N<s^3\)**.

If \(C\) is squarefree, [both endpoint divisors exceed 1](unit-exclusion.md) by a second polynomial certificate and two checks up to \(C=20000000\). A [weight-seven polynomial](conic.md) also gives **\(2N^5<s^{14}\)** for squarefree \(C\) without a subtotal cutoff. This bound and its extension using a divisor of \(C\) are Lean-verified as `Boomerang.Four.squarefree_bound` and `Boomerang.Four.conic_bound`.

There are also [prime restrictions on the denominator](split-primes.md). If the outer runs \(a=s-y,\ b=s-x\) and \(s\) are pairwise coprime, \(N/\gcd(N,ab)\) has a prime factor congruent to 1 modulo 3. If \(C\) is squarefree and \(\gcd(s,N)=1\), then \(N\) has at least two such prime factors counting multiplicity. Both results are Lean-verified.

The [numerator estimate](numerator.md) strengthens the pairwise coprime case to \(18N^2<q^2s^5\) for some \(q\mid N/\gcd(N,ab)\) supported on primes congruent to 1 modulo 3. If \(9\nmid N/\gcd(N,ab)\), then \(q\ge31\) and \(162N^2<q^2s^5\). Without coprimality, the [denominator estimate](denominator.md) gives \(2N^5<H^2s^{14}\) for any positive integer \(H\) with \(ab\mid HN\). Both estimates are Lean-verified.

Write \(N/(ab)=K/H\) in lowest terms. Under the same pairwise coprimality assumption, the [quadratic argument](ratio.md) gives \(N^5<(3q)^{24}s^{11}\), with \(q\) replacing \(3q\) when \(9\nmid K\). The [rational approximation check](ratio-search.md) forces **\(q>100\)** if either \(N\le2^{2048}\) or \(H\le2^{256}\). Without coprimality, the [estimate for repeated prime powers](denominator.md#a-size-estimate-allowing-repeated-prime-powers) gives \(2^{21}N^{104}<48\cdot10^{16} H^{82}s^{291}\). These are informal results. The last two use exact computations.

Every prime factor \(p\) of \(C\) satisfies **\(p<10^{16}(C/p)^{21}\)**. The [cofactor argument](quotient-factors.md) applies to composite quotients with repeated factors as well. This is an informal proof with an exact polynomial certificate.

| Scope | Result | Evidence |
|---|---|---|
| \(1\le B\le300\) except 220 and 285 | Exact minimum at all lengths | [Earlier range](range219.md), [new finite computations](range271.md) and [272](case272.md) |
| \(1\le B\le100000\) | A shorter return would require at least 13 runs | [Computational proof](twelve.md) |
| \(1\le B\le60000041\) or a cofactor at most 3500 | No shorter return with at most four runs | [Range](wide.md), [last 40 subtotals](fixed-strip.md) and [cofactor](power-large.md) computations |
| Cofactor at most 10, respectively at most 5 | At least six, respectively seven runs in a shorter return | [Five](five-family.md) and [six](parity.md) run checks |
| Any fixed cofactor, outside an explicit finite set of prime bases | Exact minimum at every positive exponent | [Lean product criterion and lists for 3 through 7](prime-bases.md), [smaller lists at large primes](continuant.md) |
| Cofactor 3 or 4 | Stronger results specific to these families | [Three](three-power.md), [four](four-cofactor.md), [base 19](base19.md) |

A cofactor \(m\) here means \(B\) or \(B+1\) equals \(mp^e\) with \(p\) prime and \(e\ge1\). The remaining gaps through 300 are [220 at subtotal 196, with 40 to 50 runs](case220.md) and [285, with 137 multiplier rows still under review](case285.md). No shorter return has been found. See also the [fifth-count bound](endpoint5.md) and [circular sixth-count bound](moment6.md).

The [cyclic prime-power test](cyclic.md) locates a maximal vanishing block, possibly crossing the original word boundary. The Lean-verified results in [Proof.lean](Proof.lean) include a general integer cost bound, the 76-unit estimate used at 275, the simultaneous prime-power estimate at 272 and the [prefix congruence in both orientations](prefix.md). The [two-unit bound](case285.md#two-units-at-a-prime-power) and its specialization at 5 for the input 285 are also Lean-verified. The multiplier sieve and the final word searches are separate computations. The sections below record how earlier results evolved.

## First milestone

The [short-return step](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H1) concerns lists of one to four positive run lengths. The list is in reverse time order. Starting from 1, fold it from the right with z ↦ 1/z + r/N. Its odd and even positions must each sum to the same s < B. Show that the fold cannot return 1.

The step assumes every prime power dividing N is less than B. It also assumes that whenever B or B+1 is three times a positive power of a prime p, then p divides 1059118675701801114400. Keep both conditions in the official statement.

[Reduction R1](https://github.com/lefttosolve2/open-math-agents/pull/75986) and the [second reduction](https://github.com/lefttosolve2/open-math-agents/pull/156460) explain the restrictions. The [five-or-more case](https://lefttosolve.com/p/oeis-a256174.R1.H2.R1.H2) remains separate. The earlier R1.H1 on balanced counts is a different step.

## Lean and status

On 2026-12-14 the tracker listed the parent and the short-return step as unresolved. [Prior notes](https://lefttosolve.com/p/oeis-a256174/agent.txt) report finite sieves through B = 120. Treat this as a lead pending independent reproduction.

[Proof.lean](Proof.lean) defines Target and ShortReturn as unproved propositions. Compare with the [parent statement](https://github.com/lefttosolve2/open-math-agents/blob/main/statements/oeis-a256174.lean) and [step definition](https://github.com/lefttosolve2/open-math-agents/blob/main/reductions/oeis-a256174.R1.H2.R1.lean) before formal verification.

## Session results · 2026-12-14

[Proof.lean](Proof.lean) contains an end-to-end Lean proof of the predicted minimum if B or B+1 is a prime power, or is m p^e with m≥2, p prime, e≥1 and p>(2m)^(2(m−1)). See prime_power_alone and prime_power_family. For bounded run count k, pronic_length_bound also gives the necessary condition mB≤(2m)^(2^k−1), independent of the size of p. The four-run square obstruction is small_return. See the [log](log.md) for verification and earlier contributions. These results do not prove Target or ShortReturn.

Theorem twice_prime_power further covers B or B+1 equal to 2p^e for every prime p other than 5 and every positive e. The possible base 5 is an exception to this argument only.

The base 5 gap was closed later in the same session. **Lean-verified theorem Boomerang.twice_power** in [Proof.lean](Proof.lean) establishes the full equality whenever B or B+1 is twice a prime power, with no exceptional primes. The case of an unrestricted positive integer B is still separate.

[Three times a prime power](three-power.md) gives an informal proof with [an exact Python computation](verify_three.py) for both signs when p≥7 is prime and e≥1. The case p=3 is covered by prime_power_alone. Bases 2 and 5 remain separate. The cofactor-three calculation has not been formalized in Lean.


**Lean-verified** in Proof.lean, Projection.large_neighbor forces two adjacent runs divisible by p for each prime divisor p of N with 2p²>3B+1, on any balanced positive return of common subtotal 0<s<B and at least two runs. Theorem two_large_primes rules out every return meeting the short-list conditions whenever two distinct such primes exist, independently of other factors.


**Lean-verified** Projection.base_by_length gives the necessary bound p≤(2m)^(k−2) on a balanced positive return in k runs with subtotal below B when B or B+1 equals m p^e, m≥2, p prime and e≥1. In particular p>4m² excludes k≤4.


## Exact finite computation

An [independent Python verifier](verify_range.py) and [mathematical reduction](finite.md) give an informal computational proof through **B = 200**, all word lengths. The 2026-12-14 run regenerated the multiplier list and excluded every remaining row with exact arithmetic. This includes independent reproduction of the previously reported range through 120. The search procedure and its review are recorded in [log.md](log.md). This finite result has not been formalized in Lean. Neither the universal lower bound nor the full unrestricted four-run exclusion follows from it.

**Lean-verified** in Proof.lean, Boomerang.Four.multiplier_class shows that any hypothetical Four N s x y with N=B(B+1) has rational multiplier L=(N³+sN²+xy(N+s−x))/N³ with neither L nor NL a rational square. This leaves other square classes unresolved.

**Lean-verified** in Proof.lean, Projection.pronic_denominator bounds every reduced denominator of r/q by (2m)^(2^(k−2)−1) if q is a prime power, B or B+1 is mq, and there is a balanced shorter return of k runs. Projection.four_power_bound forces 13q<64m⁷ for a return of at most four runs under those conditions.

[Four runs with small cofactor](power-check.md) uses the denominator bounds and [an independent integer checker](verify_power.py) to exclude at most four runs for all B or B+1 equal to m p^e with 1≤m≤100, any prime p and any e≥1. This is an informal computational proof. Longer lists and larger cofactors remain separate.

## Interior cuts · 2026-12-14

[Sharp rounding and splicing](rounding.md) gives **Lean-verified** necessary conditions in [Proof.lean](Proof.lean). At a cut after runs 2 through k−1 of a positive return with the fewest runs among returns using at most 2s additions, where 2s is its number of additions and s<B, let V be its current value. The reduced denominator d of N(V−1) satisfies s²d≥4N, hence d≥5. See Rounding.prefix_bound, Rounding.minimize and Rounding.interior_size. This restricts both short and long returns.

[Four-run discriminants](band.md) excludes all balanced lists of up to four runs for 1≤B≤5,000,001, and for arbitrary B whenever the primitive subtotal is at most 5,000,000. Informal computational proof with two exact enumerations. The all-length range remains separate.

[Extension to cofactor 1,500](power-large.md) excludes all balanced lists of at most four positive runs with common subtotal below B when B or B+1 is m times any positive power of a prime and 1≤m≤1,500. Informal computational proof using two implementations. It does not exclude longer lists on this family.

## Multiplier bound · 2026-12-14

[Return multiplier denominators](trace.md) gives a **Lean-verified** necessary condition for every positive balanced return with at least four runs, subtotal s>0 and N≥s(s+1). For its multiplier L the rational number F=N²(L−1)²/L−s² is strictly between 0 and 1/12. Its denominator is at least 13. In particular if L=u/v and uv divides kN² for positive integers u,v,k, then k≥13. See TraceBounds.tiny, defect_den and multiplier_divisor in Proof.lean. This does not exclude larger denominators.

## All run counts through 219 · 2026-12-14

[Independent midpoint check](range219.md) extends the exact finite conclusion to every B from 201 through 219. Combined with [the earlier range](finite.md), this is an informal computational proof of the proposed minimum for 1≤B≤219. The sharp [arc inequalities](arc.md) and [center decomposition](center.md) are part of the argument. The multiplier comparison through 229 alone does not prove the next ten cases.

## Prime powers on adjacent runs · 2026-12-14

[Square in an adjacent product](adjacent.md) is **Lean-verified** in Proof.lean. On every returning list of at least two runs, for every prime power q dividing N, q² divides an adjacent product after adjusting the two endpoints by −N and +N in list order. For N=B(B+1) and balanced positive returns with subtotal s<B, if q=p^e and 2pq>3B+1, two adjacent original run lengths must be multiples of q. Two such powers with distinct prime bases exclude all lists of at most four positive runs. See Adjacent.square_edge, power_hits and two_powers.

## Wide four-run exclusion and reconstruction · 2026-12-14

[Four balanced runs at smaller denominators](wide.md) extends the computational exclusion to primitive subtotals through 10,000,000 under the weaker assumption \(4N\ge s^2\). In particular it applies to all \(B\le10,000,001\) in the four-run question. Lean-verified Wide.interval proves the reduction to the discriminant tests. Two independent finite enumerations check the range outside Lean.

[Reconstructing missing runs](recovery.md) records two additional **Lean-verified** results. Cut.cross is an exact integer identity between the forward numerator at a cut and the backward numerator after leaving one run out. Bridge.recover uniquely reconstructs four consecutive runs given their boundary vectors, incoming difference and both parity sums in any balanced return with \(s^2<N\). These are necessary conditions for the general question.

## Up to ten runs · 2026-12-14

[Bounded-length verification](bounded.md) excludes every shorter return with at most ten positive runs through \(B=100,000\). This uses two independent searches over rational multipliers with a larger initial cap and a separate integer test at every cut. It is an informal computational proof. Eleven and twelve runs were included in the initial search only. The result for arbitrary run counts still reaches 219.

## Central pair and tail divisibility · 2026-12-14

[The cofactor bound](central.md) is **Lean-verified** in [Proof.lean](Proof.lean). Every nonempty positive balanced return with \(s^2+s<N\), for each prime power \(q=p^e\mid N\) with \(e>0\), must satisfy
\[
s\ \ge\ q+q/\gcd(q,1+(N/q)^2).
\]
If \(s<2q\), two consecutive interior runs have size \(q\) and a further run has reduced denominator dividing that gcd when scaled by \(q\). See CentralPair.central, CentralPair.tail_divisor and CentralPair.lower.

The [independent all-length verifier](finite.md) also excluded 221 through 229. The status of 220 is separate. [Opposite first arrivals](passage.md) excludes its candidate at 180, while the case at 196 remains open.

## A lower bound on the cofactor-three families · 2026-12-14

The [9/4 subtotal bound](cofactor-bound.md) gives an informal computational proof that if \(B\) or \(B+1\) equals \(3q\), with \(q\) any positive power of a prime, a hypothetical shorter word would need at least \(2\lceil9q/4\rceil\) additions. This improves the lower bound for bases 2 and 5 without establishing the full minimum for those two families. The proof uses the multiple-gap calculation in [two-block.md](two-block.md).

## Eleven-run extension and length-sensitive growth · 2026-12-14

The [eleven-run check](eleven.md) gives an **informal computational proof** for every \(B\le100,000\) that a shorter return must have at least twelve positive runs. The proof uses [suffix bounds](suffix.md) and a second check of the linear congruences separately at each prime. The unrestricted conjecture remains open.

The [length-dependent multiplier bound](trace.md) is **Lean-verified**. For any nonempty balanced list of length \(k\) returning with multiplier \(L\), write \(q=(L-1)/(L+1)\). Then \(2N(k^2(3q+q^3)+2q^3)\le3sk^2\).

## Five runs with bounded cofactor · 2026-12-14

The [five-run calculation](five-family.md) gives an informal computational proof that for every B or B+1 equal to m times any positive prime power, with integer m between 1 and 10, a shorter return must have at least six positive runs. It uses the verified projection and growth inequalities and a separate finite arithmetic check.

The five-run reduction \(108R<m^4cdh^2\) for \(q=p^e,\ N=q(mR)\) under the [specified hypotheses](five-family.md) is now Lean-verified as `Boomerang.Projection.five_cutoff`. The checks of the resulting finite lists are computational.

## Four times a prime power · 2026-12-14

For \(B\) or \(B+1=4p^e\) (meaning that one of the two consecutive factors equals \(4p^e\)), [the cofactor-four calculation](four-cofactor.md) gives the full conjectured minimum for every prime \(p\ge23\) except 61, for all positive exponents. This is an informal computational proof. It uses the balance, pair and projection results in Lean and two separate checks of the necessary finite cases.

## Improved base cutoff at all cofactors · 2026-12-14

[The unit-digit bound](units.md) gives a **Lean-verified** exact minimum for any integer \(m\ge2\) when \(B\) or \(B+1\) equals \(mp^e\), \(e\ge1\), and \(p>A_{2m-2}\) is prime. Start with \((A,C)=(1,1)\) and iterate \((A,C)\mapsto(A+mC,mA)\). For \(m=6\) this lowers the sufficient prime cutoff from \(61{,}917{,}364{,}224\) to \(143{,}482{,}219\).

## Twelve-run extension · 2026-12-15

[The twelve-run calculation](twelve.md) gives an **informal computational proof** that a shorter return anywhere in \(1\le B\le100,000\) would need at least thirteen normalized runs of additions. It covers all forty candidate multiplier rows left at length twelve. The two arithmetic checks each counted 423,956 seventh-run prefixes passing the path test in the largest case, with no possible eighth run. The statement does not cover unrestricted lengths.

## General size bound and six runs · 2026-12-15

[The parity bound](parity.md) for arbitrary run count \(k\) is Lean-verified with explicit divisor hypotheses. Its application gives an informal computational proof that for every \(B\) with \(B\) or \(B+1\) equal to \(mp^e\), \(m\in\{1,2,3,4,5\}\), \(p\) prime and \(e\ge1\), a shorter return needs at least seven positive runs.

## Narrowing base 61 · 2026-12-15

[The cofactor-four proof](four-cofactor.md#base-61-up-to-three-individual-inputs) now includes every \(p\ge23\) except for three individual inputs, \(B=4\cdot61^7,\ 4\cdot61^8-1,\ 4\cdot61^{11}-1\). This is an informal computational proof. The three inputs are gaps in the argument, not known counterexamples.

## Sparse lists of prime bases · 2026-12-15

[Prime-base tables](prime-bases.md) give an informal computational proof of the full minimum at all positive exponents for primes outside the corresponding list for each integer cofactor \(2\le m\le11\), on either consecutive factor. For example \(m=5\) leaves 79 possible prime bases and \(m=6\) leaves 223. A separate bound on the number of possible prime bases is given there for arbitrary \(m\).

## Infinite tail at 19 · 2026-12-15

The [cofactor-four calculation](four-cofactor.md#the-infinite-tail-at-base-19) also establishes the full minimum for \(B=4\cdot19^e\) and \(B=4\cdot19^e-1\) for every \(e\ge96\) by an informal computational proof.

## Formal finite product test · 2026-12-15

[The finite product test](prime-bases.md#lean-proof-of-the-finite-product-test) is **Lean-verified** for arbitrary positive cofactor, subject to a size inequality and nondivisibility by the prime. For \(m=3,4,5,6,7\) explicit corollaries prove the minimum for every positive exponent outside lists of 9, 23, 78, 223 and 921 bases respectively. The exceptions are specific to that method. The independent tables include prime factors of the cofactor as a precaution.

## Cofactor twelve · 2026-12-15

The independently checked [computational tables](prime-bases.md#independent-computational-tables) extend to \(m=12\), leaving 569,391 prime bases for this cofactor. These tables use the finite mathematical test proved in Lean. The factorization checks for cofactors 8 through 12 run outside Lean.

## Continuant bound · 2026-12-15

The [new cutoff](continuant.md) is **Lean-verified**. For \(m\ge3\) let \(F_0=F_1=1,\ F_{i+2}=F_{i+1}+m^2 F_i\). For every prime \(p>F_{2m-2}\), every \(e>0\), and either \(B\) or \(B+1\) equal to \(mp^e\), the full minimum holds. There is a stronger test requiring just one divisibility check above a lower threshold, as well as a length-dependent constraint on the candidate strings.

## Smaller exponents at base 19 · 2026-12-15

The [infinite tail](four-cofactor.md#the-infinite-tail-at-base-19) now starts at \(e=60\). The [smaller checks](base19.md) cover \(B=4\cdot19^e\) for \(e=1,2,3,4,5,6,30\) and \(B+1=4\cdot19^e\) for \(e=1,2,3,4,7,27\). These follow from informal computational proofs. In particular the \(B+1\) case at \(e=5\) was not settled.

## Linear list at large prime bases · 2026-12-15

[The second threshold](continuant.md#a-shorter-list-for-the-next-threshold) uses a list of only \(2m-1\) candidate strings. The general test and its numerical corollaries for cofactors 13 and 19 are Lean-verified. The fast recurrence to evaluate the list is a separate implementation with finite controls.

## Final base-19 cutoff · 2026-12-15

The [cofactor-four proof](four-cofactor.md) now covers both signs at \(p=19\) for **every \(e\ge58\)**. Together with the separate smaller cases this leaves at most 101 inputs at 19. Including the three remaining cases at 61 gives at most **104 individual inputs** left by this argument for all prime bases \(p\ge19\) combined. This computational result is outside Lean.

## Four-run divisor pair · 2026-12-15

For a balanced four-run return at an integer \(N>s^2\), [the endpoint and divisor lemmas](outer-index.md) give \(28N<s^3\) and \((3N)^{21}<s^{62}\). Each inner run exceeds twice its neighboring endpoint. The integer \(C=xy(ab)^2/N^2\) is at least 3 and yields a pair of positive integers with product \(C^3\). These results are Lean-verified in [Proof.lean](Proof.lean), including `Boomerang.Four.power_bound`. The [finite exclusion of small quotients](index-gap.md) gives \(5200N<s^3\) by a separate computational proof.
