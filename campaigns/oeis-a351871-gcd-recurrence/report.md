# A351871 research report

## Update of 14 December 2026 UTC

**Neither half is settled.** The [continuation report](continuation.md) supersedes the research frontier below. The denominator 13 cases are complete. A hypothetical odd cycle requires M/gcd(y,M)>=15 at every maximum M with predecessor y. See the [updated scale proof](scale.md) and [general backward obstruction](backward.md).

For mixed seeds under an eventual gcd cap of three, the [mark analysis](cap.md) excludes the 20 component, leaving only 02 with its two return words. The [local criterion](words.md) and [213 construction](balanced.md) distinguish arbitrarily long finite repetitions from an infinite trajectory. The prefix count is now O(N^(17/14)). There is no new Lean certification. See [verification](verification.md), [queue](queue.md), [resume](resume.md) and [log](log.md).

## Previous report, preserved for reference

13 December 2026, Pacific time. The session started at 16:53:31 (00:53:31 UTC on 14 December). The four-hour deadline was 20:53:31 (04:53:31 UTC), with the last 20 minutes assigned to verification and documentation. See [log](log.md) for checkpoints and the closing time.

## 1. Executive assessment

**A351871 remains unresolved.** No counterexample was found to either half. The strongest verified structural results apply to all positive seeds or all mixed seeds. They constrain a hypothetical counterexample but leave real gaps. The main computational results restrict cycles by three different parameters, namely period, maximum term and the ratio of the maximum to the preceding gcd. They do not bound all three parameters simultaneously over all orbits.

My first recommendations for independent mathematical review are the fixed-period finiteness proof, the lower frequency of coprime pairs for odd inputs, and the proof candidate on the scarcity of trajectories with a uniform gcd bound. The precise first failure on the (1,1) orbit is a separate, reproducible computational result about this recurrence.

The secondary campaign A269304 was investigated earlier and remained unresolved. Its work was stopped and [recorded separately](../oeis-a269304-sequence-coalescence/resume.md) at the user's request. No backup worker was restarted for final verification. This report focuses on the primary.

### Main numerical conclusions

* No odd cycle of height at most 2000000. Above that range a maximum M and its predecessor y would require M/gcd(y,M)>=13. Equality leaves just two reduced ratios, 1/13 and 11/13.
* Exactly five mixed cycles stay within height 120000. The independent starting-grid calculation for mixed seeds through 4096 gives seven cycles and a maximum first-entry time of 44140.
* Across all heights the short-period search gives only four cycles of least period <=12. The fixed-period finiteness theorem holds at every positive period.
* Ten Lean declarations passed the axiom audit. The searches and analytic candidates have separate evidence. No claim of publication priority is made.

## 2. Target and prior evidence

For **every** ordered pair of positive integers let the next state be

    (x,y) -> (y,F(x,y)),     g=gcd(x,y),     F(x,y)=g+(x+y)/g.

If both seeds are odd, must the terms tend to infinity? If at least one seed is even, must the terms be eventually periodic? In this report "mixed" includes even-even. The state is the ordered pair, so cycles are identified up to rotation and not reversal.

The [OEIS entry](https://oeis.org/A351871) attributes the conjecture to Robert Gerbicz in September 2022. The search index and [internal entry](https://oeis.org/A351871/internal) supplied the text. Direct access to the live OEIS page failed. The recurrence in the title, examples and [Left to Solve](https://lefttosolve.com/p/oeis-a351871) resolves a typo in prose. The latter tracker still listed the problem as open at the final search. Its [odd no-repeat step](https://lefttosolve.com/p/oeis-a351871.R1.H1) credits a reduction by Hiphex with a proved quantitative odd coprime-return substep. The no-repeat hypothesis at a coprime state remains open there. The tracker also has [affine drift](https://lefttosolve.com/p/oeis-a351871.R1.H2.R1.H2) and [proportional return](https://lefttosolve.com/p/oeis-a351871.R1.H2.R3.H2) branches. These ideas and the existence of previously exhibited cycles should not be credited to this session.

**Basic reduction.** Odd inputs stay odd since both quotients are odd. If exactly one term is even then g is odd and the next term even. From even-even the retained coordinate is even. Thus the two classes are invariant. If an output z occurs, the previous sum is g(z-g) <= z^2/4. Infinitely many outputs below a fixed bound force repetition of an ordered pair by finiteness. Determinism then gives eventual periodicity. Conversely any eventually periodic positive orbit is bounded. Consequently the only possibilities are eventual periodicity and divergence to infinity. It suffices to exclude odd cycles and to preclude escape for mixed seeds.

## 3. What Lean establishes

[Source](Proof.lean) and [axiom report](lean-report.txt). The project launcher completed successfully with Lean 4.36.0. The ten reported declarations were checked against their statements. Each listed exactly propext, Classical.choice and Quot.sound. The source defines the natural-number update as above. Positivity is explicitly assumed where required. These checks do not formalize the entire target or validate any Python or C# search.

| Declaration | Verified scope |
|---|---|
| Orbit.sorted | Positive sorted a<=b<=c with F(a,b)=c, F(a,c)=b, F(b,c)=a forces (27,32,60). Symmetry and direct substitution give both directed cycles. |
| Escape.tends | The first coordinate of the specific orbit starting (5,17) tends to infinity. |
| Return.noPeak | Excludes a local pattern B,A,u,v,M with positive inputs, B,A<=M, distinct u,v<M, the three recurrence updates and all four consecutive gcds nonunit. |
| Return.returns | Every positive trajectory has a coprime state at or after each prescribed index. |
| PeriodBound.finiteHeight | For every p>0 there exists C such that every term of every positive p-periodic trajectory is <=C. The period need not be least. |
| Drift.alternative | If the gcd sequence is p-periodic from index zero, p>0, with a nonunit value, the terms are 2p-periodic or the signed differences a(i+p)-a(i) are p-periodic. |
| Mixed.frequent | Every mixed orbit has gcd >=3 arbitrarily late. |
| Mixed.geometric | With all gcds <=3 from N on, some i>=N satisfies 7W(i+3j)<6W(i+3j+3) for every j>=0, W(k)=a(k)+2a(k+1). Mixed seeds only. |
| Mixed.periodic_large | A positive periodic mixed trajectory has gcd >=4 arbitrarily late. |
| Peak.twoPrimes | If 0<y<M, z=F(y,M)<=M and F(M,z)<=M, then M has two distinct prime factors. |

The statements with periodicity from the start can be applied to a periodic tail by shifting indices. This uses preservation of the parity class. A large gcd with no assumption of periodicity is guaranteed at threshold three. Threshold four for arbitrary mixed trajectories is still open here.

## 4. Proofs and their implications

### Fixed period

For fixed p take the largest gcd M on a cycle and rotate it to position zero. The following summarizes the [full proof and explicit bound](finiteness.md). If heights were unbounded, take a sequence with heights tending to infinity. Dickson's lemma supplies an infinite subsequence on which all p gcds are nondecreasing. Fix the first orbit b and a later orbit a. At an index i+2 maximizing the ratio R=a(i+2)/b(i+2), put g,h for their respective gcds at i. Since g>=h,

    R b(i+2) <= g+R (b(i+2)-h),   so R<=g/h<=M.

Thus a(0)/M and a(1)/M are positive integers bounded by the maximum of b. For any such fixed pair X,Y the next pair is (YM,M+X+Y). Following any fixed finite branch, both entries have form (AM+U)/Q, (BM+V)/Q with positive slopes and nonnegative constants. If AV-BU is nonzero the gcd divides the nonzero integer A y-B x, so there are only finitely many possibilities. If it is zero the positive pair is proportional to a fixed primitive pair, and its gcd is the common scale. Either way the next pair is affine with a positive constant in its new coordinate. Closure of the second coordinate to YM gives at most one M per branch, a contradiction. The separate explicit bound in the note is far too large for direct search.

### Mixed parity and descent

At an even-even pair (X,Y), a supposed eventual cap of two forces gcd 2. Give residues (2,0), (2,2), (0,2) modulo four ranks 0,1,2. The next even-even pair occurs one or three steps later with nonincreasing rank. At rank one, staying there halves the nonzero integer |3(Y-X)-4|. In either other fixed rank the shifted pair (x,y)=(X+3,Y+3) advances to ((x+3y)/2,x+2y). The form 2x^2+3xy-3y^2 changes by a factor -1/2. It cannot vanish on positive integers, since reduction modulo three and then division by three force both coordinates divisible by three, giving infinite descent. Eventual constant rank is therefore impossible. This proves arbitrarily late gcds >=3.

At cap three one can additionally track both coordinates modulo three and restrict the three-step blocks. The [full argument](mixed.md) explains the weighted growth theorem, a stronger informal rate, a logarithmic gap estimate and a counting bound. A mixed orbit eventually confined to this cap would be an exponential counterexample. No such orbit was established. The periodic threshold four is sharp by the two cycles on 27,32,60.

### Coprime frequency

The [all-positive argument](coprime.md) gives at least a constant times sqrt(n) visits among the first n pairs for each fixed orbit, asymptotically. For odd inputs the [stronger computer-assisted estimate](uniform.md) is

    liminf C(n)/n >= log(1.301)/log(1301/597) > 27/80,

where C counts coprime states. Multiply the maximum by 597/1000 on unit updates and 1301/1000 otherwise, accumulating these weights. A closed family of upper rectangles for high sums bounds growth relative to the initial maximum by four. Every low pair starts a block of length <=150 reducing the weighted ratio to at most 1/8. Concatenate high prefixes with such low blocks. An incomplete terminal block costs at most 4^151 in total. Positivity then gives the displayed inequality after taking logs. The strict comparison uses 597^27 times 1301^53 greater than 1000^80.

The [certificate](envelope.json) passed [independent rational checking](envelope_check.py) of 1152 states, 2307 rectangles and 199614 inclusions. Both low-state checks covered 12497500 pairs of odd positive inputs with sum below 10000, maximum first success 150 and total 374391057. This yields a necessary proportion on an odd cycle. It gives no contradiction for a cycle satisfying that proportion.

## 5. Cycle searches and explicit bounds

These are computer-assisted results. No floating-point comparison controls the mathematical decisions. A step cap without a completion check gives no exclusion. All heights refer to maximum terms, not maximum gcds.

| Search | Covered range | Result |
|---|---|---|
| [Period](short.md) | Every height, least period <=12 | Four cycles up to rotation, with periods 3,3,9,12. All mixed. |
| [Odd maximum](peaks.md) | Any period, height <=2000000 | None. Independent divisor traversal through 1000000. |
| [Mixed maximum](peaks.md) | Any period, height <=120000 | Exactly five. Independent traversal via even-even pairs agrees. |
| [Odd reduced denominator](scale.md) | Any period and height | Every putative maximum M with predecessor y must satisfy M/gcd(y,M)>=13. For M>=10^39 the lower bound is 29, for M>=10^75 it is 43 and for M>=10^87 it is 45. |
| [Mixed seeds](grid_audit.txt) | Both initial entries <=4096 | All 12582912 hit seven known cycles within 44141 steps to a designated representative. |

### Period versus height

The [fixed-period algorithm](short.md) rotates to a maximal gcd, bounds normalized starting coordinates by matrix inequalities, splits partially known gcd words and replays candidate solutions of the closing equations. Prime certificates justify divisor generation in the final audits. The period-12 runs covered 8555979 mixed and 48792088 odd boxes. A box represents a family of possibilities, not one integer orbit. The two period-12 audits share partition logic, a potential common source of error.

Every cycle must have a strict ascent into a maximum M, since equality there would force an overshoot. A coprime update involving M also overshoots. For odd cycles write (y,M)=(gu,gm) with g>=3, m>=3 and gcd(u,m)=1. The next term z=g+u+m must be <=M and gcd(M,z)>1. The [first search](peaks.txt) tested 116846640131 raw triples, leaving 29131259094 filtered pairs. All overshot the candidate peak, requiring 221282043207 post-filter updates in total. The largest local count was 255 from the state after (407309,1231349). [Replays](last_checks.txt) verified all segment witnesses and raw counts. The [divisor audit](auditodd.txt) matched each of the first five segments. This implies all 10^12 odd starts in the square pass 2000000 at least once within the conservative bound 258000258 updates. The argument in [peaks.md](peaks.md) restarts at successive new records. This does not show that they pass every larger threshold.

The mixed graph was checked first by [strict ascents](boundedcycles.txt), then independently by [even-even pairs](auditmarks.txt). The former covers 5399970000 ascents, the latter 3600000000 marks. One orbit can have many of each. The following [direct replays](last_checks.txt) verify least periods and show how the height classification relates to the two [grid computations](grid.txt). Counts refer only to mixed starts in the 4096 square.

| Canonical pair | Period | Cycle maximum | Grid basin count |
|---|---:|---:|---:|
| (27,32) | 3 | 60 | 62038 |
| (27,60) | 3 | 60 | 58041 |
| (50,57) | 9 | 420 | 4941 |
| (268,924) | 12 | 924 | 396 |
| (613,2954) | 29 | 36168 | 47 |
| (21,54) | 155 | 513582 | 1233776 |
| (17,42) | 2901 | 2269429312765395470820 | 11223673 |

A [full grid check of first entry times](grid_transient.txt) gives a maximum transient of 44140. Seed (3933,3712) needs 44141 steps to its designated representative (17,42). A Brent replay gives this seed a least transient of 44140. Its consecutive states at times 44139, 44140 and 44141 are (36,24), (24,17) and (17,42), so it enters the cycle one update before hitting its representative. Outside the grid, (542,6017) itself has least period 802. The grid is not a global cycle classification.

### Why the scale exclusion extends beyond a box

At an odd maximum the update producing M must be coprime. Indeed equal inputs would give M=y+2 coprime to y. For distinct inputs of gcd h>=3 and maximum L, the output is at most h+2L/h-2<L because L>=3h. Thus the pair preceding (y,M) is ((m-u)g-1,ug). From a state (x,y), any predecessor w has w=h(y-h)-x, h dividing x, and gcd(x/h,y-h)=1. Under the peak condition the product h(y-h) is at most 2M. Along affine branches in g this forces one factor small beyond an explicit threshold. The [full derivation](scale.md) includes the proportional branch, zero slopes and congruence exclusions.

For all 14 coprime choices of odd u<m with 3<=m<=11, the backward recursion closed above a finite set of windows, using the independent height exclusion through one million. These windows contained 13787278916 positions counting overlaps. Forward affine comparisons resolved 9084395824, leaving 4702883092. Two implementations traversed the residue, including [a signed descending replay](replayresidual.txt) with 20168653182 updates. A [second partition implementation](rebuild_windows.py) reproduced 155 backward windows and all 3346748 residual rows, including hash checks. The scripts share the mathematical argument. For larger reduced denominators only the high-threshold part was used. A [second traversal](audit_tight.py) matched all 199 exceptional counts and maxima through m=43. The [cumulative threshold checks](proof_checks.txt) sharpen the original result through m=27. Incomplete cases starting at m=45 do not support a stronger uniform conclusion.

## 6. Other mathematical results and candidates

These notes are informal unless a specific Lean statement is identified above. They need independent review before use as publication claims.

* **Counting cycles.** [Proof](counting.md). There are O(N^2/log N) cycles of height <=N. The number of states on such cycles with period <=k is O(N^(3/2)+N^2 exp(-9 log N/(20k))). The key is that each label word gives at most one periodic starting state and the product of its gcds exceeds the golden ratio raised to its length. Split words at product N^(9/20) and bound the larger products by summing log gcd over the box. This counts cyclic states, not their basins.
* **Uniformly bounded gcds.** [Base argument](bounded.md) and [stronger candidate](power.md). For fixed B>=2, at most O_B(N^(2-epsilon_B)) seeds in the square always have gcd <=B and have infinitely many nonunit gcds, for some epsilon_B>0. The latter condition holds automatically in the mixed class. The growing threshold version puts L=log N and B=floor(log(log L)/4). For every fixed eta in (0,1), apart from at most N^2 exp(-L^(1-eta)) mixed seeds, some gcd exceeds B within the first floor(L) pairs for large N. The proof uses a finite chain of uniform residue lifts, affine actions of closed walks, and a reduction to the least common multiple of labels actually used in a closed class. The last reduction forces a nonunit loop and rules out a common rational fixed point. No inference about arbitrary initial transients follows. The exceptional-prime argument is the part most in need of outside review.
* **Cap three.** The [mark analysis](mixed.md) gives an informal O(N^(4/3)) upper bound on mixed seeds whose first 3 ceil(log_2 N)+5 gcds are all <=3. This uses weighted counts of finite words and inverse affine lattices. It cannot exclude one exceptional orbit.
* **Long coprime stretches.** [Two-sided sieve candidate](many.md). At least a constant times N^2/(log N)^(3/2) starts have coprime gcds for the first floor(N^(1/10)) states, even with pairwise disjoint such stretches. Shift both inputs up by one. Under unit updates the shifted pair follows the Fibonacci matrix. Excluding its inverse orbit of (1,1) at each small prime gives a dimension bound for a combinatorial sieve. There is no claim that these stretches extend forever. A [finite norm test](escape.md) handles individual odd seeds.
* **Repeating gcds and rays.** [Neutral words](neutral.md) exclude escape for periodic gcd tails with a nonunit of period <=10, extended to <=13 for mixed seeds. [Slope calculations](slopes.md) exclude the two indicated mixed escape mechanisms under a primitive slope bound of 600, and proportional returns through period 15 without that bound. See [parity](rays.md) and the [stride argument](stride.md) for the precise hypotheses. The latter candidate forces the scale increment in any such mixed arithmetic progression to be even and divisible by two distinct odd primes, hence >=30. These results only constrain particular escape mechanisms.

## 7. Counterchecks and related orbit

No counterexample to A351871 was found. Several narrower claims could be tested decisively.

1. The [Math Stack Exchange discussion](https://math.stackexchange.com/questions/4387881/a-singular-variant-of-the-oeis-sequence-a349576) contains period claims of 53 for (70,207) and 84 for (38,200). [Independent Brent detection](period_audit.py) gives transients 1370 and 333 respectively and the same least period 2901 in each case. This corrects examples and leaves the conjecture intact.
2. A descent on primitive reset slopes fails. Put T=74170469706765250130. From (155T,91T) the gcd word T,2,1,1,2,1,1,2,1,17,2,1,5,2,1,1 leads to (287(T+6),473(T+6)). Both the sum and product of primitive coordinates rise. This [witness](ray_exact.txt) also passed an independent integer replay. A single rise does not create a recurrent escape path.
3. For the primary recurrence started at (1,1), [A355898](https://oeis.org/A355898), the [OEIS Open paper, Appendix A](https://arxiv.org/pdf/2608.11941#page=16) and [prior Lean disproof](https://github.com/lefttosolve2/open-math-agents/pull/27882) already identify a modular obstruction. The additional computation in [tail.md](tail.md) excludes every earlier failure in the specified stretch. With one-based indexing, all three proposed formulas hold from n=3775 up to and including 249580077007 and **first fail at n=249580077008**. The input gcd at that update is exactly 195318521017. The third formula overestimates every actual term from then onward.

For the third item, the norm of the shifted pair alternates sign until a nonunit hit. In the quadratic ring with t^2=t+1 this confines possible common divisors to two fixed moduli. Two exact packed polynomial product calculations, one using norms and the other a centered scalar projection, bounded all possible earlier hits. Their block sizes differ and both use Python Decimal for exact integer multiplication. A separate order check isolates the first hit. The two methods share arithmetic infrastructure and are not formal certificates. The [continuation](after_audit.txt) checks 15000 pairs starting at index 249580077006, of which 4104 have gcd above one. This says nothing conclusive about divergence of the full orbit.


## 8. Adversarial review, failed routes and tools

### Mathematical failures

* Long additive prefixes give no proof of a permanent unit tail. The (1,1) orbit is a concrete warning. Nor can an isolated large value disprove eventual periodicity.
* A proposed upper bound on a run of gcd 3 confused divisibility of u with divisibility of u/3. It was discarded. The naive difference for gcd 2 also fails at zero. The shifted difference 3 delta-4 gives the correct halving identity.
* The early period-three argument missed an orientation in the control and needed a separate equality case. The current statement is sorted, and direct replay handles both orientations.
* Exclusion by fixed period, by height, by slope and by gcd cap are distinct. None supplies the missing uniform bound. The two candidate descents on slopes fail simultaneously in the explicit example above.
* Some longer searches exhausted time or branching budgets. The saved status distinguishes completed subranges. A failed envelope with different weights was replaced by the checked rational certificate. No result here uses an unfinished search as negative evidence.
* Positive-density and zero-density statements control families of seeds. They cannot decide the prescribed behavior of every individual orbit. A countable union over unknown transients also need not preserve zero density.

### Local model and tool limitations

Only local Ollama gpt-oss:20b was used for delegated model work. Tasks included inverse steps, difference invariants, gap objections and proof criticism. The inverse formula was useful after imposing positivity and exact gcd conditions. Its proposed test alone misses the nonpositive predecessor for y=z=g=1. The difference and gcd-three suggestions needed correction. Multiple fresh high-effort reviews returned no completed response, including reviews of the longer analytic arguments. Further repetitions were curtailed. The informal work received an adversarial self-review. There is no independent reviewer endorsement. No mathematical statement rests on a model verdict.

The project readiness check encountered a Lake.olean file access error under sandboxing. The approved native verification launcher succeeded outside that restriction. The first C# compiler-parameter choice and a PowerShell version-dependent listing command needed correction. The live OEIS fetch failed, as noted above. These are tool issues. The [running log](log.md) records failed and inconclusive attempts separately. No packages or models were installed and no results were submitted externally.

In final verification, [additional checks](proof_checks.py) used Z3 over the reals on six local inequalities and SymPy on the mark identities. Enumeration modulo 216 reproduced all twelve residue transitions of the three-step table. This modulus is divisible by 12 times 2 times 3 times 3, covering the rank and residue checks after the indicated divisions. These finite and symbolic checks validate the listed steps only. The same file checks the reset counterexample and exact rational inequalities in the counting, frequency and sieve arguments.

## 9. Remaining obstacles and publication assessment

For odd seeds, the most direct unresolved goal is to rule out a repeated **coprime** state. A proof that the backward peak argument terminates with no survivors uniformly in m would do so. The first untreated denominator for the all-scale analysis is 13. Try to isolate repeated slope configurations and use their intercept congruences to exclude indefinite recurrence before increasing the enumeration range. Neither a long gap nor a positive frequency of coprime visits addresses repetition alone.

For mixed seeds, the essential goal is to rule out escape. A tightly specified next test is to eliminate, or realize by an actual positive trajectory, the cap-three paths of the mod-three mark graph. Any such infinite eventual trajectory would refute the mixed conjecture by Mixed.geometric. The graph overapproximates integer trajectories. A path must satisfy simultaneous divisibilities at every length for one fixed initial pair.

The [queue](queue.md) prioritizes these questions. The fixed-period result has the cleanest formal evidence. A compact paper could pair that proof with independently checked short-cycle classification and the peak search. The frequency estimate and the rare-bounded-gcd argument merit a separate review. The exact first-failure computation may be suitable for a computational note if its incremental contribution over prior work is confirmed. The tracker, OEIS, related discussions and article do not establish priority for these findings. No result is described as definitively new, and the global conjecture remains open in this work.

## 10. Reproduction and handoff

See the [artifact index](inventory.md), [problem record](problem.md), [chronology](log.md), [restart commands](resume.md), [queue](queue.md) and [verification guide](verification.md). The index includes experimental and superseded files for provenance. Follow the guide and the relevant proof note before running a generator. The generated intermediate todo.txt is excluded from Git and reproducible as described in [scale.md](scale.md). Do not rely on automatic resumption.



### Closing verification of the next case
The [restart check](restart_check.txt) further restricted the denominator 13 case to numerators 1 and 11. The [derivation](scale.md) records which windows were tested directly. Neither remaining branch is settled.

Closing checkpoint recorded at 2026-12-13 20:53:22 PST after 03:59:51 elapsed. The final handoff follows in the session reply.
