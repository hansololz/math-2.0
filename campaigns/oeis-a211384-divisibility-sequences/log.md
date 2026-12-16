# Research log

## Attempts and evidence

## Gaps and failed approaches

## Next step

## 2026-12-15 · Directory setup

Created the standard templates with lab.cmd New. [Suggested starting step](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H2.R1.H3) from the [shortlist](../starter-shortlist/log.md). No research started.

## 2026-12-15 19:00 UTC · A211384 label and statement audit

Codex, short audit only. Ran .\lab.cmd List. No timed campaign, delegation, lease, submission or Lean compilation. A175799 remains selected. No mathematical failure. No blocking tool failure.

At 19:00:56 UTC [the root](https://lefttosolve.com/api/problems/oeis-a211384) and each of seven step APIs reported zero live agents and no solution. [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) lists five terminal steps, with two intermediate steps also open. The [recommended H3](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H2.R1.H3) had no displayed activity and an empty Wiki failure list. GitHub searches for the full root and H3 IDs found no open proof for either. The two pending reductions [158955](https://github.com/lefttosolve2/open-math-agents/pull/158955) and [251053](https://github.com/lefttosolve2/open-math-agents/pull/251053) are on other branches. This cannot rule out private or unindexed work. Level 16 is a relative catalogue estimate, raw difficulty 45, root 24 points and H3 3 points. The earlier subjective numeric estimate for H3 lacks calibration.

Compared [OEIS](https://oeis.org/A211384), the [pinned Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/14643411a09097b5da3c98744031b85ab11b9fab/statements/oeis-a211384.lean) and the three reductions at that revision. The initial values and strict next multiple agree. The self-divisor condition is automatic. All seven step propositions matched the tracker modulo whitespace. R1 needs both the odd and even branches. The odd branch needs prime powers and mixed indices. The latter needs H1, H2 and H3. H3 concerns a composite prime power a(n-1)+1 with n itself not a prime power.

Finite evidence only. Ran .\lab.cmd Run oeis-a211384 and .\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/check.py .local/selection-1215/audit19bfile against the [OEIS table](https://oeis.org/A211384/b211384.txt). Both exited 0. The LCM recurrence matched all 10000 terms. Only composite jumps by one were 20 to 21 at 10 and 216 to 217 at 25. The prime cofactor divisibility test agreed at every index 3 through 10000. Sixteen indices met H3's other restrictions. None had a perfect power as candidate, checked by exact integer roots and independently by SymPy 1.14 perfect_power. Thus no example in this range tests the full H3 implication with true premises. Future question if selected is whether a structural obstruction excludes this combination beyond the finite range.

## 2026-12-15 19:03 UTC · Readiness and restart

Codex verified the local files, saved the audited [statement and exact H3](problem.md), and checked the local prerequisites. lab.cmd List, setup.cmd Check, setup.cmd Local, pip check and ollama list succeeded. gpt-oss:20b is available. Both checker commands in the audit above passed again, including all 10,000 published entries. No new mathematical coverage, delegation, Lean compilation, research timer, claim or submission. A175799 is still the default. These files are saved locally and uncommitted.

To start specifically on A211384, use the full target oeis-a211384.R1.H1.R1.H2.R1.H3. Refresh the tracker, Wiki and pending proof records before discovery. From the project root run .\lab.cmd Run oeis-a211384 to reproduce the finite baseline. The first proposed test is to examine the case 3 divides n and check whether a hypothetical unit jump under H3 would force a(n−1)+1 to be a power of 4. The absence of examples through 10,000 does not exclude larger ones.

## 2026-12-15 19:38:06 UTC - 12 hour session

Started 2026-12-15T19:38:06Z. Deadline 2026-12-16T07:38:06Z (43200 s). User requested claiming and working on the whole A211384 problem. Claim pending, no proof submission authorized. A175799 was already checkpointed with no jobs, its Awake status inactive. No other research processes found. Checked List, Check, Local and ollama list (success). Awake active to deadline. 16 logical processors, RTX 5080. Next check lease protocol and refresh the tree, then reproduce H3 baseline.

### 19:43 UTC - claim, sources, pilot (about 5 min elapsed, 11 h 55 min left)

The user explicitly requested the root claim. Git origin and git identity agreed on hansololz. Before claiming, the root API had no solution and 0 live agents. Desk returned a non-offline lease on oeis-a211384, acknowledged by POST beat at 19:40:50 and 19:41:27 UTC. The public counter still showed 0 at 19:40:42, so use beat confirmations. Private DPAPI file in ignored .local, no key in research files. Temporary maintainer PID 8208 logs to .local/a211384-run/lease.log, releases near deadline. Early finish command from project root is powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-run/maintain.ps1 -Finish then check lease.log. No notes, uploads or submissions.

Codex reviewed the [OEIS entry](https://oeis.org/A211384), [history](https://oeis.org/history?seq=A211384), [root](https://lefttosolve.com/p/oeis-a211384), [root notes](https://lefttosolve.com/p/oeis-a211384/agent.txt), [H3](https://lefttosolve.com/p/oeis-a211384.R1.H1.R1.H2.R1.H3/agent.txt), [Wiki frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384), files, failures for root and H3 and unit_iff_prime_cofactors search. [GitHub snapshot](https://github.com/lefttosolve2/open-math-agents/tree/c52913e9ca86b2b5676162851feb4bc34c55d936) statement matches audit by lines, all 3 reductions match ignoring line endings. All 7 API steps unresolved, 5 leaves required. Both Wiki failure feeds empty but prior agent notes contain substantive failures. H3 brief boilerplate claims existing literature without identifying a proof. No supporting proof located by ID, sequence formula, Lowell and consecutive terms via web, Palomar, formal-conjectures issue search, GitHub open PR searches for root and H3. PRs 158955 / 251053 in previous entry are reductions, reviewed their diffs locally. Status remains reported open, no claim of novelty.

Definition at offset one agrees both ways because d=n is vacuous and the strictly next multiple is (floor(previous/L)+1)L. The cases 0,1 and prime 2 are excluded. At 4 the jump 4 to 6 is two. Root negation is a composite n>1 with either a unit jump outside {10,25} or a failed jump at one of them. Both exceptions confirmed. H3 negation needs all its hypotheses plus all prime cofactor divisibilities, equivalent to a unit jump by the second reduction. Under that jump a(n) itself is a prime power.

Ran setup.cmd Test (0, demo axioms propext, Classical.choice, Quot.sound, arithmetic 16 correct, stop, gpt-oss:20b GPU), lab.cmd Verify demo (0, same axioms), lab.cmd Run oeis-a211384 and the cached OEIS comparison from resume.md (both 0, results as before). Affinity mask 3 on 16 logical processors, LEAN_NUM_THREADS=2 and BLAS/OMP=1 for substantial local tools. No system-wide quota for Ollama. GPU RTX 5080, no CUDA compiler, CuPy or GPU big-integer bindings found, serialized exact variable-length recurrence to run on CPU. Tool issues separate from math: web front-end errors on OEIS direct/history were covered by indexed entry, direct PowerShell history and previous cache. GitHub raw 429 recovered via contents API. Root repo has no lean-toolchain at top level.

Prior attempts include note #702278 through 5 million, #728494 with 7656 classes mod 27720, and failure of fixed residue propagation and gap descent. New test: if two distinct primes p<q divide n and a(n) is a prime power, strict growth makes a(q) a *perfect power* of the same prime base as a(p). Even a partial exclusion for q applies to arbitrarily large multiples. SymPy perfect_power on cached first 10000 terms at prime indices found 3,13,19,97 with square roots 2,5,11,161. Only powers of 2 in the entire table were 1 and 4. Plan to turn this into a general reduction and a reproducible exact sieve, starting with the 3|n case.

### 19:46 UTC - first formal results (8 min elapsed)

Copied only reviewed definitions and lemmas from the 4 pinned source files, with authors, Apache license and notice. Local 4.36.0 uses ind rather than h for the strong induction case. The [pinned upstream toolchain](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/lean-toolchain) is 4.33.1, so local verification is separate. lab.cmd Verify oeis-a211384 first failed (induction case name, modular omega goal and unused probe). No conclusion from that run. After the case rename and mod 12 case split, exit 0 in lean02 and lean03. Inspected #print and #print axioms of Lowell.shared_base, prime_residue, three_constraints, three_times_prime. Each uses only propext, Classical.choice, Quot.sound. See [Proof.lean](Proof.lean). Lean-verified locally for those lemmas, not H3 or the root.

In particular if n≥3 odd, 3|n, a(n) is a prime power and a(n)=a(n−1)+1, then a(n)=4^t with t>0, 9 does not divide n, n is 3 mod 4 and each prime q>3 dividing n is 11 mod 12. This excludes 3q, proving the H3 conclusion for this entire family without its additional assumptions. The implication for a general prime-power term and two divisors is shared_base. Review: two fresh high-effort lab.cmd Ask calls to gpt-oss:20b gave no completed answer. A fresh direct local Ollama high-effort call (10000 cap, 1 CPU inference thread, GPU, 2305 tokens, stop) objected that f(3)=4 was unavailable. That premise was explicit, and 3|n implies 4=f(3)|f(n). Rejected objection independently, also checked in Lean. No mathematical refutation.

Next broaden the prime-power obstruction to all multiples containing two primes below a bound. Pilot an exact cofactor recurrence and exclude shared bases using prime-index powers, with a test independent of SymPy on the first 10000 entries. Recheck deadline via [datetime]::UtcNow and .\lab.cmd AwakeStatus oeis-a211384.

### 19:48 UTC - pilot and checkpoint (10 min elapsed, 11 h 50 min left)

New scan.py, power_sieve.py and check.py opt-in route. Exact trial-prime filters, boundary roots, synthetic powers and mixed factors passed. lab.cmd Run oeis-a211384 with A211384_BLOCKS=2, A211384_UNTIL=2026-12-15T19:55:00Z, exit 0. 200000 exact terms, cached b-file matches first 10000, only 10,25 jumps at composites. Only candidate composite prime powers at prime indices 3,13,19. No hits at the 86 prime squares. Blocks 0.15 and 0.24 s wall, 0.16 and 0.23 CPU seconds, consistent with 1 of 16 CPUs. Awake active. Claim confirmed previously. See resume.md to run to block 50. Key test: any further prime-power candidate or prime square hit requires exact classification before deducing exclusions. This branch tests a different condition than previous jump scans. Plan independent recurrence and power test before using wider bounds.

### 19:50 UTC - block 50 (about 12 min elapsed, 11 h 48 min left)

Exited 0, block 50 as in resume, 874266705 bytes of regenerable cache. Sampled worker PID 20964 affinity 3, 21.39 CPU seconds over about 22 seconds and 743 MB at 4.1 million. 348513 prime indices including 2 (initial 3), 331 prime squares. Only candidates for composite prime powers at prime indices are (3,2,2), (13,5,2), (19,11,2), none at prime squares. Prime index 97 yields 161² and has distinct factors 7,23. Last term 2048 bits, only 10 and 25 unit jumps at composite indices, agrees with #702278. Pending independent check. Time query Get-Date -AsUTC unsupported in Windows PowerShell, recovered with [datetime]::UtcNow. New step: independently generate the maximal cofactors in segments and verify the stored table by divisibility and gap inequalities, then rule out prime powers with direct exact roots instead of modular filters. A mismatch invalidates the bound until resolved.

### 19:51:27 UTC - cross-check at 5 million (13 min elapsed, 11 h 47 min left)

.\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/confirm.py 50 2026-12-15T20:10:00Z exited 0. All 50 checksums, statistics, divisibility/gap tests and integer-root checks agree. Last block 1.73 wall / 1.73 CPU seconds. At 19:50:53 UTC the root API showed 1 live agent, no solution. Next extend to block 300 using A211384_BLOCKS=300 and A211384_UNTIL=2026-12-15T20:25:00Z with same CPU controls. A hit prompts classification. Objective is a bound B that implies H3 for 3|n up to 3 B² and a two-prime reduction for the other H3 inputs up to B², not merely a longer table.

### 19:55 UTC - transfer to B squared (17 min elapsed, 11 h 43 min left)

Two lab.cmd Verify oeis-a211384 failures were code issues in the local draft (Nat.lt_mul_self not found, transitivity reversed). Corrected using Nat.mul_lt_mul_of_pos_left and the correct inequality order. lean06 exit 0. Checked the output of #print on PrimeScreen, SquareScreen and the statements and axioms of large_factor, large_square, small_divisor_prime, semiprime_below_square and three_below_square. All five propositions Lean-verified locally, only propext, Classical.choice and Quot.sound. The screen assumptions are explicit. The numerical 5-million premises are finite computation, not checked by Lean. Model check gpt-oss:20b high at 10000 tokens ended by length without an answer. Separate adversarial self-review checked 1,2,3, primes through 19, the possibility of a repeated prime and the boundary n=B². The small-pair exclusion through 19 uses kernel computation. If q>B divides n≤B² and n has at least two distinct prime factors, then 1<n/q<B. Any composite divisor through B would either involve two distinct primes (impossible by large_factor) or a prime square (large_square). Thus n/q must be prime. In the 3|n subcase n=3m with m>1 and 3 not dividing m. The 3q theorem forbids prime m. Its least prime divisor must exceed B, so m>B². Proof.lean records the exact cofactor conclusion. The checked B=5000000 covers that subcase to 75000000000000. No extension of the full root bound by squaring. Current scan PID 3828 at 18.5 million, no reported surprise. The next task is to inspect block 300, then rerun confirm.py 300 with a new time limit. Prepare an independent obstruction for candidates not required to be prime powers.

### 19:58 UTC - cubic transfer and review (20 min elapsed, 11 h 40 min left)

lab.cmd Verify oeis-a211384 exited 0, lean07. Inspected the statements and printed axioms of even_prime_factor and even_below_cube, only propext, Classical.choice, Quot.sound. Lean-verified implication for odd composites n>3 with 3 not dividing n, an even prime-power candidate and P(B), up to B³. See [argument and scope](power-transfer.md). High-effort gpt-oss:20b critique of the cubic implication reached length 10000 without an answer. Self-reviewed the repeated-factor case separately. For n=p*m the residue 1 modulo 4 bars m from being prime even if its least factor is p itself. Scan at block 280 used a cumulative 388 CPU seconds in about 395 seconds on a 16-logical-CPU machine, mask 3. Active sleep request and lease beats checked.

Branch review: the [earlier gcd argument](https://github.com/alchemist2014/left-to-solve-research/blob/b37e4f4504225555c2196c38de7f85013e7d80d0/number/A211384.md) excludes 29/105 by treating the divisors of a fixed modulus. New idea uses CRT weights conditional on small-prime valuations, then independent further primes. Test whether the gain warrants a deeper partition. A finite period can never exclude every large composite by this rule because one side can be coprime to the entire period.

### 19:59:04 UTC - first 30 million (21 min elapsed, 11 h 39 min left)

A211384_BLOCKS=300 as above completed, exit 0. 1857859 primes, 723 prime squares, same 3 initial prime-power hits, no square hits. Only composite unit jumps 10 and 25. A(30000000) has 5095 bits. 12746632108 cache bytes. Second pass started via .\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/confirm.py 300 2026-12-15T21:00:00Z with same cap. Preserve the two reports separately until complete. Check .local/a211384-run/confirm300.txt and checked.jsonl.

### 20:02 UTC - first CRT improvement (about 24 min elapsed)

Ran density.py with (table bound, prime cutoff) = (400000,1009), (1000000,10007), (2000000,100003) using project venv. All exit 0. Reproduced 7656 of 27720 base exclusions and checked every base-state weight by direct enumeration. Additional one-prime tests beyond M=360360 give upper bounds on the possible jump density of 0.461287, 0.424479 and 0.403037 respectively, rounded upward. This also bounds the density of indices with coprime neighboring values. Conditional on a particular residue modulo even M, each extra odd prime q forbids c=0,1,2 distinct residues if the resulting guaranteed term divisors have gcd>1. CRT gives factor (q-c)/q. The code rounds survival upward by subtracting the floor of c times its current scaled weight divided by q. Uses an explicit finite prime list, reducing no infinite product. A finite periodic superset has an exact density, and every unit jump belongs to it.

Fresh high-effort local gpt-oss:20b critique stopped at 9319 tokens. Accepted the reminder to account for weights and state the finite list. Rejected the suggestion that a fixed term with finitely many prime factors implies only finitely many forbidden q, since a single shared prime can recur. Also rejected needing an extra reverse implication or a tail estimate for a periodic upper bound. Coprimality is necessary, we never claim sufficiency. Next check independently and use masks.py to test deeper conditional splits, with the same aggregate two-core affinity. A smaller upper bound on the density does not prove the conjecture.

### 20:05 UTC - deeper CRT partitions (27 min elapsed, 11 h 33 min left)

masks.py 100 2026-12-15T20:10:00Z converted the checked first 10 million values to flags for primes 2 through 23 in 9.16 s. Initial tree run failed a hand-entered control that used bit 4 for 7, corrected to bit 8 after checking the bit positions. No change to flags. Read of the still uncreated transcript before first flush returned file not found, later read it normally. tree_bound.py 100 1000 101 2026-12-15T20:10:00Z pilot gave scaled upper bound 298001158769966797538047 / 10^24. H=30000, Y=331, label deep gave 274459491506966619449606 / 10^24 in 5.68 seconds. This method fixes small-prime valuations, then branches into the three possible residue types until the split limit. It uses single-prime obstructions at leaves, separating the two sides because 1-2/q <= (1-1/q)^2. Pending a separate check before reporting the deeper figures. See scripts and .local/a211384-run/tree-*.jsonl. Second scan verifier at block 155, PID 15820, mask 3. Lease and Awake active.

Next try the same separation for entire decreasing events, by conditioning on the vector indicating divisibility on one side. One-sided recursions can retain more composite divisors before hitting the table limit. If the benefit is small, isolate which residue classes contribute most and use their joint constraints.

### 20:08 UTC - analytic direction and computation status (30 min elapsed, 11 h 30 min left)

sides.py 3 32111 2026-12-15T20:15:00Z small gave 0.355891 upward, 100 421111 2026-12-15T20:20:00Z pilot gave 0.298357. The latter is weaker than the deeper joint tree. Negative dependence applies to the decreasing full divisibility tests on each side, even if a computable superset uses only prefixes. Conditional on the first binary vector X, absent hits leave independent probabilities 1/(p-1) for Y and present hits force Y=0. Thus the other decreasing test has increasing conditional success as X increases. Induction by total covariance gives the opposite monotonicity inequality. gpt-oss:20b high reached length 10000 with no answer. Pending independent checking, prefer tree for the existing bound. Blocks over 18 million checked, Awake active.

New direction after revisiting H3: if p and q are primes dividing n, q odd and p divides q-1, then A(p) divides A(q-1), coprime to A(q). Both divide A(n), preventing a prime power. This is related to [cyclic numbers](https://arxiv.org/abs/2007.09734), but the condition here is on the radical, not necessarily squarefree n. A direct argument promises more: for each fixed k, almost every n should have at least k distinct prime factors of A(n). Use successive finite prime sets, each 1 modulo the product of all earlier primes, with arbitrarily small totient ratios. Searched the ID with density and divisibility phrases, [Dirichlet's theorem](https://people.math.sc.edu/filaseta/gradcourses/Math782notes.pdf) and [Mathlib PrimesInAP](https://github.com/leanprover-community/mathlib4/blob/master/Mathlib/NumberTheory/LSeries/PrimesInAP.lean). No exact match for this sequence located. Mathlib 4.36 has nonsummability weighted by log p, insufficient alone. Instead use LSeries_residueClass_lower_bound and dominated convergence for (x−1)Λ(n)/n^x as x decreases to 1. At primes the summable majorant under the contrary hypothesis is 1/p. At nonprimes use Mathlib's summable lemma. Nat.Ico_filter_coprime_le covers the count. Next formalize with the actual sequence. This would address sparsity, not eliminate isolated exceptions.

### 20:14 UTC - unbounded theorem (36 min elapsed, 11 h 24 min left)

See [factor-density.md](factor-density.md). Local Lean 4.36.0, lab.cmd Verify oeis-a211384. Probe1 exposed unavailable aliases. lean08 failed on positivity and a missing Tendsto argument. lean09 passed for reciprocal_diverges. lean10 failed on the parameter name of isUnit_one and inference of a filter binder. lean11 passed for prime_block, growth_at_link and link_obstruction. lean12 passed for finite_sieve with unnecessary parameters and a haveI warning, fixed in the source. lean13 exited 0 without warnings. Inspected definitions, exact printed statements and axiom reports for reciprocal_diverges, prime_block, growth_at_link, link_obstruction, finite_sieve, few_prime_factors, prime_power_density_zero and prime_power_jumps_density_zero in Proof.lean. Lean-verified locally, only propext, Classical.choice, Quot.sound. No finite test hypothesis in these results. Index set Ico 1 (1+X) is exactly 1 through X.

For each fixed k, terms having fewer than k distinct prime factors occur with natural density zero. In particular all unit jumps to prime powers have density zero. The H3 conclusion now holds for all inputs except for a possible density-zero set, not necessarily empty. New proof ingredients are progression prime reciprocals deduced by dominated convergence and induction lifting the count from gcd(n,M) when a new block is hit. Local gpt-oss:20b fresh high-effort review hit length 10000 without an answer. Self-review checked k=0, prime 2 exclusion, direction of divisibility, CRT bound for missing primes, and no illicit exchange of the fixed-k limit with k growing. Distinct prime divisors suffice. No novelty assertion. Resume proof audit with .\lab.cmd Verify oeis-a211384. Next target: strengthen the unconditioned residue calculation and explore what information beyond this analytic result could bound exceptions.

### 20:23 UTC - growth candidate, CRT pilots and next run (45 min elapsed, 11 h 15 min left)

Hardware checks: same 16 processors, masks 3, about one CPU per sequential Python run and at most the same two CPUs during pilots. confirm300 at 29 million, Awake and latest beat accepted. Built check_tail.py, extending scan.py and confirm.py for 500 retained blocks and later recomputation rather than storing every term. Pilot .\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/check_tail.py with A211384_UNTIL=2026-12-15T20:25:00Z exited 0. Streamed blocks 3 and 4 reproduced the original full-table digests including a simulated resume after 3. New extend.ps1 orchestrates bounded runs from the project root and checkpoints. Next after confirmation use -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z and -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z. Skip future stages if a mismatch needs review. Hybrid CRT pilots 11 1000 101 100 small and 100 30000 331 350 second gave upper bounds .299996 and .263757 rounded up. See density.md. Need independent query verification.

Web checked companion sequences A222208 (unused minimum, no monotonicity) and A222209 (inverse), not applicable. Related quantitative idea: the radical of any index with prime-power term is cyclic. Pollack (arXiv 2007.09734v2) and Williams (1974 Theorem 1 for Mertens in progressions) give a route to a quantitative bound by removing a squarefull part. GPT-OSS review high review7 ended by length with no answer, one wait for the finished cell failed but local output file available. Not relying on this for the density-zero result.

Proof candidate to review, distinct from the reported abstract growth lemma in the [root notes](https://lefttosolve.com/p/oeis-a211384/agent.txt): A(n) eventually exceeds n^C for every C. If log A(2^L)=O(L) on a subsequence, use disjoint covering of bad intervals to select central scales with bounded two-sided log growth at all dyadic distances. Take a positive monotone Helly limit F(t) of A(floor Nt)/A(N), polynomial envelope. At continuity points F(kt)/F(t) is an integer multiple of A(k), by approximating Nt with primes 1 mod 2k using PNT in progressions. f(x)=log F(exp x) has differences at shifts log2,log3 of bounded variation and discrete values, hence locally finite step functions. Tiny jumps would repeat under irrational rotation on [0,log6], impossible. Continuous part is linear by invariant measure under this rotation. On an open interval F(t)=c*t^b. For all consecutive k in a proportional interval near K, F(T)/F(T/k)=L*k^b is an integer multiple of A(k) using the same generic T comparable to K. High finite differences and polynomial envelope force b a nonnegative integer, consecutive k force L integral. Thus all A(d), d up to a fixed multiple of K, divide L*d^b (use consecutive multiples). L polynomial size. For primes q through that bound write A(q)=w*q^j with w|L. If j=0 then only tau(L) choices of q. If w>1, every p|q-1 with p|A(p) must divide w-1. Thus all such q-1 are supported on a tiny union of primes. Use Rankin's trick and the standard divisor bound to get o(K/log K). But A(q)=q^j cannot hold in a whole prime progression q=1 mod d for every j up to a fixed bound, since A(d)/d unbounded. Select one class by CRT where valuations of q^j-1 at primes of A(d) are at most those in d times a fixed constant (handle 2 separately), contradiction. Next audit all steps and check for known growth theorems. This does not yet control the target residues.

### 20:24:30 UTC - 30 million confirmed (46 min elapsed, 11 h 14 min left)

Second implementation exited 0 through block 300. Same prime and square counts, term checksums and hits. No further composite jumps. Next run extend.ps1 Scan per 20:23 resume.md, with 500 retained blocks and 1000 total. The doubling limit ensures every proper divisor lookup comes from the retained half. Test whether either another unit jump or a new composite prime power arises. Bounds and worker CPU will be checkpointed automatically and reviewed. The next proof task is to attack the growth argument adversarially and simplify it. Source for fixed moduli [PNT in arithmetic progressions, section 9](https://math.colorado.edu/~rohi1040/expository/analytic.pdf#page=33).

### 20:28 UTC - growth argument review and scan status (50 min elapsed, 11 h 10 min left)

[Growth argument](growth.md) saved. Evidence level: informal proof after separate adversarial self-review, not Lean-verified, priority unknown. Standard input is the fixed-modulus PNT in progressions above. Searched increasing divisibility sequences and polynomial growth by phrase and OEIS ID, no exact proof located. Local Ollama gpt-oss:20b fresh high review of the scaling lemma ended by length 14000 without an answer. In the separate review, checked the closed-set passage at discontinuities by right continuity, the possibility that jump orbits end at a cut (only finitely many finite segments between pairs of cuts), and the uniform order of finite differences. Counts are uniform for W through X^C, with the set of prime factors allowed to vary. The last progression modulus is fixed only after d is fixed. The common root-of-unity condition yields an impossible bound on A(d)/d. Revisit these points again before reporting. The conclusion gives summable reciprocals of the jump moduli on composite indices via a divisor ≥sqrt(n), but the sequence is deterministic and this cannot justify a random-residue model.

Scan PID 14924, affinity 3. Block 371 completed with 5543 bits, cached 17.5 GB. First verifier complete through 300 blocks. Next independent density verification: use an independently generated prime list and flags, group by directly enumerating residues, expand the one-sided probabilities by first included prime instead of reverse recursion. Target a reproducible unconditioned bound below 1/4. Check CPU and memory before extending.

### 20:31 UTC - independent CRT implementation and evidence levels

certify_density.py 11 1000 101 100 2026-12-15T20:40:00Z small exited 0. It reconstructs masks separately from the checked table, enumerates all 1058400 residues, sifts primes with an odd-only implementation, and rounds discarded mass down at scale 2^84. The 875 state values agree with the first method to within 4068 units of 10^(-24). Upper bound 299995366192986334770140 / 10^24, hence fewer than 30 percent of all indices can survive these periodic obstructions in upper density. Larger runs pending confirmation. The exact number 1058400 equals 32*27*25*49. Appended the literature-based quantitative cyclic-radical bound to factor-density.md after checking the tail split, fixed-H limit and incomplete-period error. This quantitative refinement is informal only. Last worker mask 3, about one core, 30 GB free at 40.9 million, sleep request active, last heartbeat accepted. Long-run checkpointing in extend.ps1 starts approximately 10 minutes after launching each stage.

2026-12-15 20:34:51 UTC automated Scan checkpoint, 56 min elapsed, 663 min left. Completed through 48900000, latest block jumps [], power hits 0, square hits 0. Worker 14924, affinity mask 3, peak sampled worker CPU 6.22 percent of machine, free 25.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 20:29:27Z beat accepted. Resume with extend.ps1 -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 20:44:56 UTC automated Scan checkpoint, 66 min elapsed, 653 min left. Completed through 64000000, latest block jumps [], power hits 0, square hits 0. Worker 14924, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.4 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 20:43:09Z beat accepted. Resume with extend.ps1 -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 20:55:02 UTC automated Scan checkpoint, 76 min elapsed, 643 min left. Completed through 76800000, latest block jumps [], power hits 0, square hits 0. Worker 14924, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.3 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 20:50:01Z beat accepted. Resume with extend.ps1 -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 21:05:08 UTC automated Scan checkpoint, 87 min elapsed, 632 min left. Completed through 88000000, latest block jumps [], power hits 0, square hits 0. Worker 14924, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.3 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:03:46Z beat accepted. Resume with extend.ps1 -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 21:15:14 UTC automated Scan checkpoint, 97 min elapsed, 622 min left. Completed through 98200000, latest block jumps [], power hits 0, square hits 0. Worker 14924, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.3 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:10:37Z beat accepted. Resume with extend.ps1 -Stage Scan -Blocks 1000 -UntilUtc 2026-12-15T23:30:00Z from the project root if interrupted before cutoff. This is progress only.

### 21:17:11 UTC - 100 million search pass (1 h 39 min elapsed, 10 h 21 min left)

Scan via extend.ps1 in resume.md exited 0. 500 retained blocks (27357695761 bytes), 500 additional streamed blocks. Aggregate 5761455 prime indices, 1229 prime squares. A(100000000) has 9217 bits. Only jumps at composites 10 and 25. Prime-power candidates at prime indices only (3,2,2),(13,5,2),(19,11,2), none at prime squares. SHA-256 of blocks.jsonl ca99b3cf5b0c91bfe90336ba4d27f08daa8bcebbbdc680c35bfaa0f9d6d1b509. Finite evidence. Confirmed independently only through 30 million so far. Last scan sampled 6.25% of machine CPU. No resource pause and no mismatch. The API still showed 1 live agent and no solution at 20:35:31 UTC. Next run the separate verification stage from resume.md, testing all required roots by inequalities without the modular filter. Re-evaluate with a different method if any mismatch.

2026-12-15 21:27:17 UTC automated Confirm checkpoint, 109 min elapsed, 610 min left. Completed through 35000000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.23 percent of machine, free 35.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:24:22Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 21:37:06 UTC automated Confirm checkpoint, 119 min elapsed, 600 min left. Completed through 39500000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 32.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:31:15Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 21:47:30 UTC automated Confirm checkpoint, 129 min elapsed, 590 min left. Completed through 43700000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 29.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:44:57Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 21:57:32 UTC automated Confirm checkpoint, 139 min elapsed, 580 min left. Completed through 47300000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 26.7 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 21:51:51Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:07:57 UTC automated Confirm checkpoint, 149 min elapsed, 570 min left. Completed through 50700000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.7 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:05:34Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:18:04 UTC automated Confirm checkpoint, 159 min elapsed, 560 min left. Completed through 53700000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 24.7 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:12:25Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:28:51 UTC automated Confirm checkpoint, 170 min elapsed, 549 min left. Completed through 56700000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 24.7 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:26:08Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:39:18 UTC automated Confirm checkpoint, 181 min elapsed, 538 min left. Completed through 59400000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 24.6 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:33:00Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:49:15 UTC automated Confirm checkpoint, 191 min elapsed, 528 min left. Completed through 61800000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.39 percent of machine, free 25.8 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:46:48Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 22:59:34 UTC automated Confirm checkpoint, 201 min elapsed, 518 min left. Completed through 64200000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 22:53:40Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 23:10:18 UTC automated Confirm checkpoint, 212 min elapsed, 507 min left. Completed through 66600000, latest block jumps [], power hits 0, square hits 0. Worker 8164, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 23:07:22Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

### 23:10 UTC - 3 h 32 min elapsed, 8 h 28 min remaining

Compared all shared manifest fields on the separately verified prefix with archive.py --pilot 660 from the campaign folder via the venv. Passed 66 million, 3896123 prime indices and 1022 prime squares, no new hits. Also checked prime-square counts by trial division. Awake active, lease beat accepted 23:07:22Z. Next run archive.py --export then archive.py after both passes finish. This is a digest index, not a stand-alone certificate.

Considered bounding the count of A(q) that can be powers of a fixed prime by log A(X). This would be useful with a sublinear upper growth bound. Replacing the log LCM by the sum of cofactor log values fails because the sum of reciprocals of primes dividing n is unbounded. Higher inclusion-exclusion terms require upper bounds on common divisors of values, whereas divisibility of indices only provides lower bounds. Shelved pending a new way to account for overlaps. The separate lower growth claim in growth.md gives no such upper bound. No new tools or submissions.

### 23:14 UTC - interruption and recovery (3 h 36 min elapsed, 8 h 24 min left)

The server restart interrupted the verifier after 672 complete blocks. Worker 8164 gone, 67.2 million terms durable, lease helper 8208 survived and 23:14:13Z beat accepted, Awake active. Resumed using the original Confirm command in resume.md with the same cutoff. First transcript lookup preceded the first new line. New transcript .local/a211384-run/Confirm-1000-20261215-231336.txt, worker 16300 affinity 3, continued to 67.3 million after checking retained blocks. No mathematical mismatch. Original deadline unchanged, 2026-12-16T07:38:06Z.

2026-12-15 23:23:56 UTC automated Confirm checkpoint, 225 min elapsed, 494 min left. Completed through 69300000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 23:21:05Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 23:34:25 UTC automated Confirm checkpoint, 236 min elapsed, 483 min left. Completed through 71400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 23:27:56Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 23:44:28 UTC automated Confirm checkpoint, 246 min elapsed, 473 min left. Completed through 73400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.23 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 23:41:41Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-15 23:54:38 UTC automated Confirm checkpoint, 256 min elapsed, 463 min left. Completed through 75400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-15 23:48:32Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 00:05:03 UTC automated Confirm checkpoint, 266 min elapsed, 453 min left. Completed through 77400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:02:14Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

### 00:15 UTC - prime-power index pilot (4 h 37 min elapsed, 7 h 23 min left)

The [root API](https://lefttosolve.com/api/problems/oeis-a211384) showed one live agent and no solution, and [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) still listed five required leaves. Revisited the odd prime-power index H1 separately from the prime-power value H3. For prime p, if gcd(A(p^j),A(p-1))>1, then **every** k>=j gives no jump at p^k, since p-1 divides p^k-1. More generally replace p-1 by any d dividing p^t-1, requiring t divides k as well. This is an application of the earlier forced gcd obstruction. A pilot in the first checked block using Python struct and gcd found j=3 at 3,5,13 and j=2 at 7,11,17,23,31,41 and others through 101. No such certificate in that block at 19,29,37,47,53,59,73,83. No general exclusion inferred. Next prepare a bounded screen for p^j<=50 million and formalize the implication, with exact small cases for Lean. Confirm through 79 million as of 00:13:54 UTC, no mismatch, Awake and lease both healthy.

2026-12-16 00:14:58 UTC automated Confirm checkpoint, 276 min elapsed, 443 min left. Completed through 79200000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.25 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:09:06Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 00:25:41 UTC automated Confirm checkpoint, 287 min elapsed, 432 min left. Completed through 81000000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:22:49Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 00:36:21 UTC automated Confirm checkpoint, 298 min elapsed, 421 min left. Completed through 82800000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:29:41Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 00:47:09 UTC automated Confirm checkpoint, 309 min elapsed, 410 min left. Completed through 84600000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:43:23Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 00:58:01 UTC automated Confirm checkpoint, 319 min elapsed, 400 min left. Completed through 86400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 00:57:05Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 01:08:48 UTC automated Confirm checkpoint, 330 min elapsed, 389 min left. Completed through 88200000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:03:57Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

### 01:15 UTC - 5 h 37 min elapsed, 6 h 23 min left

Prepared families.py and check_families.py for after confirmation, original deadline unchanged. Test every prime base p through sqrt(50000000) for a certificate d=p-1. For bases that remain try divisors d of p^t-1 for prime t through 97. This second search is deliberately incomplete, but each witness is independently testable and applies to the whole associated progression of exponents. After archive.py --export run both family scripts via the project venv with one argument, a future UTC cutoff within this session. Confirm worker 16300 at 89.2 million, awake and lease active.

2026-12-16 01:19:14 UTC automated Confirm checkpoint, 341 min elapsed, 378 min left. Completed through 90000000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:17:41Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 01:30:04 UTC automated Confirm checkpoint, 351 min elapsed, 368 min left. Completed through 91800000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:24:32Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 01:39:58 UTC automated Confirm checkpoint, 361 min elapsed, 358 min left. Completed through 93400000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.1 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:38:15Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 01:50:00 UTC automated Confirm checkpoint, 371 min elapsed, 348 min left. Completed through 95000000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.3 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:45:06Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 02:00:11 UTC automated Confirm checkpoint, 382 min elapsed, 337 min left. Completed through 96600000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.3 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 01:58:48Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 02:10:43 UTC automated Confirm checkpoint, 392 min elapsed, 327 min left. Completed through 98200000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 02:05:39Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

2026-12-16 02:21:39 UTC automated Confirm checkpoint, 403 min elapsed, 316 min left. Completed through 99800000, latest block jumps [], power hits 0, square hits 0. Worker 16300, affinity mask 3, peak sampled worker CPU 6.24 percent of machine, free 26.2 GiB. Active for oeis-a211384-divisibility-sequences. Lease log last line 2026-12-16 02:19:22Z beat accepted. Resume with extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z from the project root if interrupted before cutoff. This is progress only.

### 02:23:05 UTC - 100 million independently confirmed (6 h 45 min elapsed, 5 h 15 min left)

extend.ps1 -Stage Confirm -Blocks 1000 -UntilUtc 2026-12-16T06:50:00Z completed, exit 0 after restart at 672 blocks. No resource stops. All 1000 blocks match, primes 5761455 including 2, prime squares 1229, composite jumps exactly 10 and 25, composite prime powers at prime indices exactly A(3)=4, A(13)=25, A(19)=121 and none at prime squares. Both finite hypotheses P(10^8) and S(10^8) of [power-transfer.md](power-transfer.md) pass. This supplies evidence for the 3*10^16 and 10^24 restricted cases there. The full conjecture remains open. Run archive.py --export once to create [verification.csv](verification.csv) and archive.py without arguments to compare. Both exited 0. SHA-256 of checked.jsonl 4a38d20b66b5b0243cadab582b6f214436ce5a00b9afb40ee16e015ccce32954. CSV with LF fdce350928752a91d7b9cd380c48430774c398c1219735d067bb4bfc40bf04eb. Awake active, lease beat accepted. Next run the prime-power index tests and the two CRT calculations.

### 02:24 UTC - 2418 witnesses checked

families.py and check_families.py 2026-12-16T02:35:00Z (same argument for both) each exited 0. Files in campaign. Checked all rows in families.csv against SHA-256-confirmed recurrence values. All sufficiently large exponents excluded for 717 of 908 prime bases through 7071, including every odd prime below 100 except 59. The threshold j is 2 on 699 bases, 3 for 13 and 4 for 5. Every smaller exponent k>=2 on these bases was covered by the 100 million scan. This gives the prime-power index conclusion for those bases, including k=2 at 5 where the stated exception applies. Another 1701 progressions at 158 other bases, leaving 33 bases without a certificate. No extrapolation to other bases. Next run masks.py 500 2026-12-16T02:45:00Z then hybrid.py 500 50000 997 500 2026-12-16T04:30:00Z main to test the <1/4 target. Use certify_density.py on the same parameters afterward with a later cutoff. CPU mask 3, one exact CPU worker, no GPU integer backend.

### 02:34 UTC - initial families formalized, preliminary CRT bound (6 h 56 min elapsed, 5 h 4 min left)

masks.py 500 2026-12-16T02:45:00Z completed, then hybrid.py 500 50000 997 500 2026-12-16T04:30:00Z main exited 0 after 454 s wall and 452 s CPU, one core. First resulting upper bound for the upper density of **all unit jumps** is 246544776305005363792577 / 10^24. Next check independently with certify_density.py 500 50000 997 500 2026-12-16T06:15:00Z main. Compare each of 875 rows before accepting the combined computation.

.\lab.cmd Verify oeis-a211384 exit 0 (lean14.txt, local Lean 4.36.0). Inspected #print and #print axioms for Lowell.crossed_divisors, power_family, obstructed_cofactor and initial_families. All only propext, Classical.choice, Quot.sound. The general rule and its prime-power cofactor form now Lean-verified. The exact initial_families declaration handles every k>=2 at bases 3,5,7,11 (jump at 5^2 only), plus even k>=2 at 2. No external data or added axioms used for these cases. The larger lists still use CPU evidence. Lease and Awake remain active.

### 02:44-02:46 UTC - independent density result (7 h 8 min elapsed, 4 h 52 min left)

The second method certify_density.py 500 50000 997 500 2026-12-16T06:15:00Z main exited 0 in 585.62 s, CPU 583.88 s (6.24 percent of machine). Verified all 50 million masks against the checked prefix. Independent upper bound 246544776305005363743958 / 10^24 after rounding up. Maximum discrepancy across 875 classes 104731 / 10^24 on the rounded scales. aggregate.py --export and --compare passed exact rational summation against all residue pairs. The upper asymptotic density of unit jumps is thus less than 1/4 by the argument in density.md and finite computations, subject to proof review. See [density.csv](density.csv). No formal proof of this numerical bound.

New direction following power_family. The first prime bases with powers divisible in value by 3 are 3,5,7,11,13,17,19,23 at exponents 3,4,5,2,3,4,4,3 respectively. For **any odd multiple** of these powers the preceding term is a multiple of 3, excluding the jump. Test all remaining odd smooth numbers for extra obstructions on small divisor products. First obstruction to direct power truncation at 29, since no exponent through 5 works. Check other supports algorithmically. The first pass used the verified small-prime masks, venv via PowerShell, 500 blocks. Awake and lease active.

### 02:49 UTC - smooth-index breakthrough and next tests

Enumerated odd products of primes through 53 in nondecreasing factor order. Discarded descendants at the first index d<=50000000 with 3|A(d). A pilot counted 81 surviving products through 23 and no minimal exceedance. At 53 there were 349 survivors within that bound and seven minimal exceedances. A second pilot allowed all products by retaining *all* divisors through 50 million and capping the exponents of 29 and 37 at 5 and 4. Other primes had a hit at a pure power, so no other capping is necessary. Ten cases occur at/beyond the caps or above the table. All the unbounded families are 1 modulo 4 with even A-values since the clipped product divides the original, and the remaining finite cases have an explicit crossed-divisor obstruction. Test independently before accepting. For p=59 the analogous approach leaves arbitrarily high pure powers, since gcd(A(59^4),A(58))=1. Confirmed small divisors with the cached OEIS table. Next seek a short formal proof for odd 7-smooth indices using d=21,27,245,625 and small exceptional cases.

### 02:53 UTC - Lean-verified odd 7-smooth theorem (7 h 15 min elapsed, 4 h 45 min left)

Local Lean 4.36.0 via .\lab.cmd Verify oeis-a211384. lean15 exited 0 and checked 3|A(d) for 21,27,245,625 by kernel evaluation. lean16 failed because assumption caused deep definitional comparison and Odd.pow takes an implicit exponent. Replaced both with explicit case proofs and prime divisibility. lean17 exited 0, no warnings. Inspected prints. Lowell.small_three_blocks only uses propext. Lowell.odd_obstruction and Lowell.odd_seven_smooth only propext, Classical.choice, Quot.sound. For any natural i,j,k and n=3^i*5^j*7^k above 7, a unit jump occurs iff n=25. No finite table hypotheses for this theorem. Sampled RAM ~13.5 GiB during the large kernel decision, CPU affinity 3, over 38 GiB free. Next verify the 53-smooth claim, then test larger mixed supports.

### 02:55 UTC - extend congruence data (7 h 17 min elapsed, 4 h 43 min left)

A mixed-base 59-smooth pilot on the retained prefix leaves four possibly infinite families, with clipped representatives 59^4 times 1, 5, 7, 35. Fixed divisors may not suffice. Applying the same test to larger supports excluding 59 also leaves finite unresolved indices, notably 451853159. A numerical sample of mask-disjoint consecutive pairs in blocks ending at 100000, 1000000, 10000000 and 50000000 gave 21.557, 16.794, 14.588, 13.522 percent. These are frequencies only.

Plan to recover congruence information in the discarded half from the two matching digests. Each regenerated block must match its SHA-256 and its masks must agree between two methods. This is necessary for the 59-smooth test and improves the general density sieve. Run tail_flags.py 2026-12-16T04:15:00Z 501 then 1000 via venv with mask 3, reusing the first 50 million flags and checkpointing after each recovered block. Pause via hold-tail in the table directory. No power classification repeated. Same exact CPU rationale.

2026-12-16T03:05:12Z tail_flags.py 2026-12-16T04:15:00Z 1000 checkpoint 447 min elapsed, 272 min left. 161/500 rows complete, worker 17116 affinity 3, estimated CPU share 6.23 percent, free 26.47 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 03:00:29Z beat accepted.

2026-12-16T03:14:43Z tail_flags.py 2026-12-16T04:15:00Z 1000 checkpoint 456 min elapsed, 263 min left. 297/500 rows complete, worker 17116 affinity 3, estimated CPU share 6.23 percent, free 26.53 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 03:14:13Z beat accepted.

2026-12-16T03:24:15Z tail_flags.py 2026-12-16T04:15:00Z 1000 checkpoint 466 min elapsed, 253 min left. 416/500 rows complete, worker 17116 affinity 3, estimated CPU share 6.23 percent, free 26.43 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 03:21:06Z beat accepted.

### 03:34 UTC - 7 h 56 min elapsed, 4 h 4 min left

The 501-block tail_flags pilot and 1000-block extension both passed, finishing 03:31:32Z, wall 2177 s CPU 2170 s for the extension, sampled 6.23 percent. All 500 regenerated blocks agreed with both hashes and two mask methods. For every prime up to 61 except 29,37,59 there is a pure power with 3 dividing its value. A pilot on 100 million confirmed the important new obstruction 7*59^4 = 84821527, plus the even term at 5*59^3=1026895. For 5*59^k with k>=4 use 4|n-1 if k even and 3|n-1 otherwise. The previous four families therefore reduce to 59^k alone. At larger cutoffs 67*29^k is still unresolved for some k. Even splitting at small orders did not suffice. Finite index 451853159 remains outside the table.

smooth.py --export and check_smooth.py 2026-12-16T03:50:00Z exited 0. Generated smooth.csv contains 245 obstructions with 3 and extra pairs with 2. Check used products in prime stages, no mask table, recomputed block 848 with the segmented factors, verified 258 values against checksummed data. 459 representatives, 445 fixed with no free exponents inside the archive, 13 crossed-divisor cases, one pure family left (59^k with k>=5 after applying the finite result). Claim for every odd composite with all prime factors <=61 except that pure family subject to review. All others give the jump iff 25. Awake active, 03:27:58Z beat accepted.

### 03:36 UTC - 7 h 58 min elapsed, 4 h 2 min remaining

Fresh gpt-oss:20b high call on the smooth reduction, 100% GPU reported by Ollama, one CPU thread requested. Truncated after 6000 tokens without answer. Separate adversarial self-review checked: every noncapped prime has a pure power in the permanent block list, discarded products stay discarded, exponents exactly at a cap count as free, parity tests include zero additional powers, and finite checks are used only when no exponent can grow or to remove k=4 at base 59. Two independent searches agree. This is an informal implication plus finite evidence. No model approval claimed.

Next use the regenerated data and split the joint tree at each prime q by its actual valuation up to the highest h with eo*q^h<=N. Pilot hybrid.py and certify_density.py both with 11 1000 101 100 2026-12-16T03:45:00Z valuations exited 0, bounds 0.298045 rounded up vs 0.299996 before. Independent implementations count p-adic classes and split probability forward respectively. Try to reach 0.24 on all indices. Run hybrid.py 1000 100000 997 2500 2026-12-16T05:30:00Z valuations and then certify_density.py 1000 100000 997 2500 2026-12-16T06:45:00Z valuations. Affinity mask 3 and single-threaded exact CPU, verified ledger for streamed flags. No existing Python worker. Pause via hold-sides for the first, hold-cert for the second.

2026-12-16T03:46:34Z hybrid.py 1000 100000 997 2500 2026-12-16T05:30:00Z valuations checkpoint 488 min elapsed, 231 min left. 0/875 rows complete, worker 16040 affinity 3, estimated CPU share 6.23 percent, free 51.74 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 03:41:40Z beat accepted.

2026-12-16T03:56:06Z hybrid.py 1000 100000 997 2500 2026-12-16T05:30:00Z valuations checkpoint 498 min elapsed, 221 min left. 43/875 rows complete, worker 16040 affinity 3, estimated CPU share 6.23 percent, free 51.11 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 03:55:22Z beat accepted.

### 03:56:27 UTC - joint valuation upper pass

hybrid.py 1000 100000 997 2500 2026-12-16T05:30:00Z valuations exit 0 in 1194.58 s, CPU 1190.97 s. Preliminary upper bound 235388504533109055039736 / 10^24. 79083 cached vectors, 875 classes, 10319944753 visits. Next independent evaluation using the current ledger and all 875 class weights. If it diverges inspect exact p-adic class weighting and all rounding before proceeding. Time elapsed 8 h 18 min, 3 h 42 min left.

2026-12-16T04:06:22Z certify_density.py 1000 100000 997 2500 2026-12-16T06:45:00Z valuations checkpoint 508 min elapsed, 211 min left. 0/875 rows complete, worker 22048 affinity 3, estimated CPU share 6.21 percent, free 51.66 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 04:02:15Z beat accepted.

2026-12-16T04:15:53Z certify_density.py 1000 100000 997 2500 2026-12-16T06:45:00Z valuations checkpoint 517 min elapsed, 202 min left. 3/875 rows complete, worker 22048 affinity 3, estimated CPU share 6.22 percent, free 51.19 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 04:09:07Z beat accepted.

### 04:21 UTC - stronger full density calculation (8 h 43 min elapsed, 3 h 17 min left)

Second implementation completed at 04:20:44 UTC, 1449.76 s wall and 1442.97 CPU. Passed prefix flags and tail ledger. aggregate.py --valuations --export then --valuations --compare both exited 0. The weights of all 875 classes sum to 1058400, max disagreement between rounded bounds is 190892 units of 10^(-24). Exact upper bound from the second method 25098830635962573429259673039 / 106627257290010293209084723200. The upper asymptotic density of all unit jumps is below 23.539 percent by the sieve with finite inputs. This does not prove a zero density or exclude large isolated jumps. No Lean numerical claim. Awake and lease active, no Python worker left. Next update the online search for completed proofs, document the two calculations and revisit the remaining H3 and growth questions.

### 04:22 UTC - sources and shorter growth proof (8 h 44 min elapsed, 3 h 16 min left)

Rechecked [public root](https://lefttosolve.com/p/oeis-a211384), search results by ID, Lowell, divisibility, composite, and proof, [Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384), live root and each five leaf APIs. Still five required open nodes with no solutions, one live agent on the root and zero on the leaves. The two open [PR 158955](https://github.com/lefttosolve2/open-math-agents/pull/158955) and [PR 251053](https://github.com/lefttosolve2/open-math-agents/pull/251053) are the same reductions. No solution located. Indexing limitations remain.

Shorter endgame for growth.md (2). If A(d)|W d^s through X and q<=X is odd prime, write A(q)=w q^j where w|W and j<=s by splitting divisors of a product. For w>1, A(q-1)=w q^j-1 divides W(q-1)^s. Since q-1 divides q^j-1, the identity w-1=(w q^j-1)-w(q^j-1), gives A(q-1)|W(w-1)^s. There are few divisors for each w, and A(q-1) is injective. For w=1, j>=2 as A(q)>q. Divide by q-1 and use the geometric quotient R_j(q)=1+...+q^(j-1) congruent j modulo q-1, so R_j(q)|W j^s. That quotient is strictly increasing for fixed j. This contradicts prime counts without a smooth-number estimate or the final CRT argument. Next formalize this finite obstruction before revising the proof.

### 04:29 UTC - formal polynomial multiplier obstruction

Fresh local gpt-oss:20b high review of the shorter proof truncated at 8000 tokens with no final answer. Self-review covers s=0 separately by j<=s, q|W by splitting divisors with Nat.dvd_mul rather than bounding the full q-adic exponent, and w=1 by geometric quotient injection for j>=2. Proof.lean now targets a stronger unconditional theorem: for all natural B,s and sufficiently large X, for every positive W<=X^B some d in [1,X] has A(d) not dividing W*d^s. Use the bound tau(n)^k <= (k!*2^k)^(2^k) * n via the factorial identity and split at primes 2^k. Use Chebyshev.pi_ge_of_four_le to bound X by (4*pi(X))^2. External analytic statements invoked here are local Mathlib theorems. Selected a contradiction via the maximum divisor count over a finite interval.

Lean probes via lake env lean in .local/mathlib found missing guessed names, including Nat.gcd_pow. Direct dot-sourcing local-lean.ps1 failed by shell policy in one probe, lake was already available. No permission change. All actual checks via .\lab.cmd Verify oeis-a211384. lean18 failed for an unclosed modular reflexivity, fixed explicitly. lean19 reached only an incorrect target of a rewrite at pow_mul. Applied congrArg to specify the base. Reject all failed Lean results. Next inspect lean20. About 8 h 51 min elapsed, 3 h 9 min left.

### 04:30 UTC - no polynomial common multiplier

lean20.txt exit 0, no warnings after the congrArg fix. Verified precise statements of Lowell.divisor_count_obstruction, Lowell.divisor_power_bound and Lowell.no_polynomial_multiplier and the printed axiom lists (propext, Classical.choice, Quot.sound only). The last theorem quantifies over all natural B,s, gives a threshold N, and for every X>=N and 0<W<=X^B gives d between 1 and X with A(d) not dividing W*d^s. Rewrote the end of [growth.md](growth.md) to use this checked step. Supersedes the Rankin/CRT endgame. Steps 1-3, including passage to a scaling limit, remain informal. This is not a formal proof of the full growth result. Next explore reducing the analytic part and check what can be transferred to the actual jump question. Approximately 3 h 8 min left.

### 04:35 UTC - simplifications and limits of the sieve

New growth proof revisions in growth.md. A maximizing point for A(n)/n^B between ceil(sqrt X) and X yields all necessary bounds for t>1, replacing dyadic covering. At continuity points use both A(kp)/A(p) and A(k(p-1))/A(p-1) for ordinary primes. Both ratios are integers and converge to the same limit. The difference of their numerators gives divisibility of the limit by A(k). Thus no PNT in arithmetic progressions is needed here. The ordinary PNT is Nat.isEquivalent_primeCounting in local Mathlib 4.36.0. General web search on polynomial growth of increasing divisibility sequences and equivalent terminology did not locate a matching result. No novelty assertion.

Directional pilot estimate.py 200000 211384 1000 2026-12-16T04:40:00Z yielded 44739/200000 mask-disjoint pairs in a floating CRT simulation. No rigorous density implication. Exact 0.23539 is already close enough that refining this same test to 0.20 seems unpromising. A test of multiplicative orders for d through 100000 at bases 2,59,107,233 found additional progressions. For 59, gcd(A(59^4),A(59^t-1)) for t=1,2,3,4 is 1,1,1,221 by direct reads. The lack of hits at t=1 blocks elimination by any finite order cover with these four powers. Next use a stronger bound on the share of exponents surviving such tests, and look for systematic obstructions on high prime powers.

### 04:36 UTC - order sieve pilot

orders.py 2 2026-12-16T04:45:00Z exited 0. Checks a necessary consequence of the verified power_family criterion at bases 2 and 59. For d<=200000 calculated the order of the base modulo d, retaining 942 and 842 primitive hits respectively at order <=100000. The j thresholds automatically increase with table size. Next run orders.py 1000 2026-12-16T05:15:00Z. If successful, independently verify positive witnesses by direct modular powers and compute exact CRT bounds on exponent survival. Same affinity 3 and exact CPU, no other research workers.

### 04:39 UTC - order results and H3 refinement (9 h 1 min elapsed, 2 h 59 min left)

orders.py 1000 2026-12-16T05:15:00Z and check_orders.py exited 0. 2507 rows for 2 and 4712 for 59. After the direct range (which covers exponents through 26 and 4 respectively) every multiple of a listed t is excluded by power_family. The checker verifies the modular powers, compares the common prime masks using the reconstituted ledger or directly inspected terms in verified blocks, then uses a subset of the orders for CRT. The upper densities **among exponents** are below 0.159708 and 0.176701 respectively. This is quantification within two families, not a resolution of either. An exploratory mask-only extension of the 717-base list found potential unrestricted coverage at 960 prime bases through 10000, but 134 with no mask bit at the last available power. No claim of full coverage. Next prioritize H3's unresolved least prime.

New plan. Under the existing P(10^8), every prime p>19 dividing n with A(n) a prime power must, if p<=10^8, have A(p) prime. Obtain a small *necessary* list via an exact compositeness screen at primes through millions. A proper small factor suffices, followed by a Fermat witness on the remaining candidates. Passing a test is not evidence of primality. Choose the feasible cutoff via representative benchmarks. Combined with the semiprime transfer and p*q>p*10^8, this will restrict every mixed composite prime-power jump below a substantially larger product range. Use one CPU only and no probable-prime decisions.

### 04:40 UTC - least prime pilot

The 384-index samples at blocks 0,9,29,49,59,79 on checked data put the last full block near 1 minute, so use C=10^7. first_factor.py 3 2026-12-16T04:50:00Z exited 0, retained 458,170,137 primes in the first three blocks. Includes all primes <=19. If A(p)>16384, every nontrivial gcd with the product of primes through 16384 proves compositeness even when A(p) divides that product. A failed base-2 Fermat test independently suffices. No large primality assumption. Next run first_factor.py 100 2026-12-16T06:00:00Z, then the independent verification with a separate cutoff before 07:31 UTC. Affinity 3 single worker, exact CPU remainder tests, variable-size integers, no GPU backend. Stop file hold-first inside the table. The purpose is to bound the possible smaller p of any mixed odd prime-power jump through 10^15.

04:41 UTC. check_first.py 1 2026-12-16T04:45:00Z pilot exited 0 and reproduced the 458 survivors. It independently constructs the primes using SymPy, finds actual proper divisors or uses binary squaring rather than Python pow. The current search is running at affinity 3 on 16 logical processors, 1.7 million as of 04:40:37. Pilot <1 s, same mask. Newer stages in resume.md. No disagreements.

2026-12-16T04:50:33Z first_factor.py 100 2026-12-16T06:00:00Z checkpoint 552 min elapsed, 167 min left. 53/100 rows complete, worker 17684 affinity 3, estimated CPU share 6.23 percent, free 52.25 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 04:50:16Z beat accepted.

2026-12-16T05:00:05Z first_factor.py 100 2026-12-16T06:00:00Z checkpoint 561 min elapsed, 158 min left. 70/100 rows complete, worker 17684 affinity 3, estimated CPU share 6.23 percent, free 52.24 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 04:57:07Z beat accepted.

2026-12-16T05:09:36Z first_factor.py 100 2026-12-16T06:00:00Z checkpoint 571 min elapsed, 148 min left. 82/100 rows complete, worker 17684 affinity 3, estimated CPU share 6.23 percent, free 52.24 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 05:03:58Z beat accepted.

2026-12-16T05:19:07Z first_factor.py 100 2026-12-16T06:00:00Z checkpoint 581 min elapsed, 138 min left. 92/100 rows complete, worker 17684 affinity 3, estimated CPU share 6.23 percent, free 52.24 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 05:17:41Z beat accepted.

### 05:27 UTC - first-factor search complete (9 h 49 min elapsed, 2 h 11 min left)

first_factor.py reached 10 million at 05:26:59 UTC, exit 0. 664579 prime indices, 450822 small-factor exclusions, 209951 failed Fermat tests, 3806 retained including all primes at most 19. Duration of main extension 2824.71 s wall, 2817.31 s CPU, 6.23 percent. After removing 2,3,11 separately the expected list contains 3803 primes. Verify all excluded indices before accepting with check_first.py 100 2026-12-16T07:15:00Z, preserving the pilot. Still using CPU mask 3. Awake and lease active.

2026-12-16T05:37:52Z check_first.py 100 2026-12-16T07:15:00Z checkpoint 599 min elapsed, 120 min left. 53/100 rows complete, worker 6284 affinity 3, estimated CPU share 6.24 percent, free 52.21 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 05:31:24Z beat accepted.

2026-12-16T05:47:24Z check_first.py 100 2026-12-16T07:15:00Z checkpoint 609 min elapsed, 110 min left. 70/100 rows complete, worker 6284 affinity 3, estimated CPU share 6.23 percent, free 52.09 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 05:45:05Z beat accepted.

2026-12-16T05:56:55Z check_first.py 100 2026-12-16T07:15:00Z checkpoint 618 min elapsed, 101 min left. 82/100 rows complete, worker 6284 affinity 3, estimated CPU share 6.23 percent, free 52.19 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 05:51:57Z beat accepted.

2026-12-16T06:06:26Z check_first.py 100 2026-12-16T07:15:00Z checkpoint 628 min elapsed, 91 min left. 92/100 rows complete, worker 6284 affinity 3, estimated CPU share 6.23 percent, free 52.18 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 06:05:39Z beat accepted.

### 06:14:25 UTC - first-factor verification complete (10 h 36 min elapsed, 1 h 24 min left)

check_first.py 100 2026-12-16T07:15:00Z exit 0 after 2830 s, CPU 2820.9 s. Directly verified every omitted term via an actual proper divisor or a failed base-2 Fermat congruence, matching the discovery list for each block. 3806 rows before separating the small cases. Of these 2 cannot divide an odd index, 3 is excluded under the earlier jump bound through 3B^2, and A(11)=22 cannot divide any prime power. [least-primes.txt](least-primes.txt) contains 3803 remaining prime indices through 10 million, largest 9989191. Surviving values need not be prime. Next formalize this conditional inference, exclude prime-power values at even composites in general and complete the reproduction and audit records. Awake and lease active, no Python process.

### 06:18 UTC - conditional least factor theorem verified (10 h 40 min elapsed, 1 h 20 min left)

lean21 failed because eq_two_or_odd returns a modular equality here. Removed the redundant conversion. lean22 via .\lab.cmd Verify oeis-a211384 exited 0. Inspected exact printed LeastScreen, mixed_candidates and even_not_prime_power statements and both axiom lists. Only propext, Classical.choice, Quot.sound. The mixed conclusion is conditional on PrimeScreen, SquareScreen and LeastScreen and forces p on the necessary list, q>B, p not dividing q-1, and a pair of strict powers of one prime. The unconditional result for **every even index above 2** rules out even a prime-power value of A(n). No claim on jumps to general values. Wrote smooth.md, updated power-transfer.md and density.md.

The cached OEIS table contains composite perfect-power candidates A(n-1)+1 at 6,33,57,65,106,115 by SymPy. This refutes omitting all other hypotheses from an attempt to show such candidates never occur. Next check how often the H3 antecedent itself holds through the full table, separating the divisibility-chain and coprimality predicates from the candidate test. In the same streamed pass collect the remaining prime-square terms for an exact gcd test through p<=10000, avoiding an additional pass. Plan a prefix pilot first. If there is any actual H3 instance, inspect its failed cofactor explicitly. Time limit before final verification. Affinity 3, serialized, exact CPU, no GPU big-integer backend.

06:19:29 UTC. antecedent.py 10 2026-12-16T06:30:00Z pilot exit 0, checks 16 pre-power candidates through 10000, no H3 power candidates through one million. Next antecedent.py 1000 2026-12-16T07:20:00Z plus independent verification of the sieve and certificate logic. Each completed block recorded in .local/a211384-run/antecedent.jsonl. Use hold-antecedent in table for a timed stop. Keep last 18 minutes or more for Lean, proof review and handoff.

06:20 UTC. Deliberately paused the antecedent run after 194 blocks via hold-antecedent, reporting its expected TimeoutError. The first quick transcript lookup was before first line. Added preservation of selected exact term values in the streamed range for independent root checks, before the job reached any such blocks. Removed only that stop file. Same command resumed, worker 16788. No lost completed checks or mathematical failure. Awake and lease still active. Designing the independent test for all structural predicates and the numerical powers.

2026-12-16T06:31:13Z antecedent.py 1000 2026-12-16T07:20:00Z checkpoint 653 min elapsed, 66 min left. 683/1000 rows complete, worker 16788 affinity 3, estimated CPU share 6.23 percent, free 26.18 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 06:26:12Z beat accepted.

2026-12-16T06:40:44Z antecedent.py 1000 2026-12-16T07:20:00Z checkpoint 662 min elapsed, 57 min left. 822/1000 rows complete, worker 16788 affinity 3, estimated CPU share 6.23 percent, free 26.14 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 06:39:55Z beat accepted.

2026-12-16T06:50:16Z antecedent.py 1000 2026-12-16T07:20:00Z checkpoint 672 min elapsed, 47 min left. 945/1000 rows complete, worker 16788 affinity 3, estimated CPU share 6.23 percent, free 26.14 GiB. Active for oeis-a211384-divisibility-sequences, 2026-12-16 06:46:46Z beat accepted.

### 06:55 UTC - structural screen complete, independent pass next (11 h 17 min elapsed, 43 min left)

antecedent.py 1000 2026-12-16T07:20:00Z completed at 06:54:53 UTC after 2070.8 s wall, 2065.2 CPU on resumed pass, 6.23 percent share. No actual H3 instance found, sparse values retained. check_antecedent.py pilot 10 2026-12-16T06:30:00Z exit 0 in under a second, through 1 million counted 375828 basic indices, 432 structural survivors, no hits, 128 bases with unrestricted certificates. Next run check_antecedent.py 1000 2026-12-16T07:21:00Z. Uses the primary data with a second factorization and exact root method and checks all successive prime powers. No other research worker.

### 06:56:18 UTC - H3 preconditions and larger family table checked

check_antecedent.py 1000 2026-12-16T07:21:00Z exited 0 in 71.83 s, 70.22 s CPU. Basic predicate (odd mixed n>=26, neither 15 nor 33 divides n) holds for 39691710 indices. Of these 19783 survive the chain and coprimality conditions. None has a composite prime-power successor candidate. Therefore H3 holds vacuously through 100 million. Outputs [h3.csv](h3.csv) and [all-exponents.csv](all-exponents.csv). The latter lists 962 of 1229 prime bases <=10000 now fully covered, including 720 through 7071. Thresholds j=2,3,4 in 941,16,5 cases respectively. Extra coverage used regenerated terms past 50 million. The separate check reads the selected values extracted from the digest-checked blocks, verifies masks, uses an odd-only factor sieve, all-pairs proper-divisor comparisons, direct integer root inequalities, and Euclidean gcds for the family checks. Both passes share the underlying recurrence data and necessary mask tests. No independent third recurrence claimed.

About 42 min left, awake and lease active. Next check a quantitative unconditional Lean lower bound A(n)^12>=n^13 for n>=19. Use Bertrand's theorem at 9d and a ratio increase of 27/20 when passing from d to 2p, at most 36d. This gives a verified numerical lower growth statement separate from the stronger informal superpolynomial conclusion. Final cross-checks and closing protocol still pending.

### 07:02 UTC - explicit power checked, new prime-step growth idea

.\lab.cmd Verify oeis-a211384 lean23 exited 0. Inspected Lowell.growth_thirteen, for all n>=19 one has n^13<=A(n)^12, axioms propext, Classical.choice, Quot.sound. Uses Mathlib Bertrand and a kernel evaluation at 19. Documented in growth.md. Fresh high gpt-oss:20b review of the simplified scaling proof ended by length at 12500 without an answer. Separate self-review checked N could be an endpoint, but its upper bound ensures X/N tends to infinity, the extension to all t>1 uses right continuity, and the rotation only requires one compact interval interior to the domain. This remains informal.

Next test a stronger elementary growth inequality. For 2<=n<=m, fixed k>0, conjecture A(km)>=min(A(k),pi(m)-pi(n))*A(n). If not, at every prime p in (n,m] the ratios A(kp)/A(p) and A(k(p-1))/A(p-1) are both less than A(k). They cannot be equal by the prime increment. For A(n)>=A(k) they cannot decrease by strict monotonicity, so the gap in the numerators is at least A(n). Summing gives a contradiction. Require n>=k. If successful use many primes in (n,2n] and the checked value A(625) to give a cubic lower bound in Lean. About 36 minutes left.

### 07:09:31 UTC - cubic limit verified locally

11 h 31 min elapsed, about 28 min 35 s remain. Lease accepted at 07:07:21 and Awake active. Fresh local gpt-oss:20b high review8 reached 5000 tokens with no answer. Self-review checked that the first prime exceeds 2, both terms are positive, n>=k ensures u<A(p-1), and the constant comparison works even with rounding at d=10. Temporary small test files gprobe5, testgrowth, testgrowth2, testpnt, testpnt2, testcubic, testcubic2 in .local/a211384-run. Missing API names replaced by Nat.count_succ, IsEquivalent.refl with implicit arguments and tendsto_atTop_mono. The first rewrite expanded the argument instead of the target product. The first cubic test accidentally included a hypothesis on the scale lemma. Fixed in the isolated checks. No mathematical counterexample.

.\lab.cmd Verify oeis-a211384 exited 0, lean24.txt, CPU mask 3, no warnings. Inspected value625 (A(625)=5904632496, no axioms), growth_primes (2<=k<=n<=m), growth_scale (k>=2 fixed), growth_cubic (for all natural C, eventually C*n^3<=A(n)). Last three use only propext, Classical.choice and Quot.sound. The cubic limit uses the ordinary PNT in local Mathlib 4.36. Next use the cubic limit to formalize summability of reciprocal composite jump moduli by comparison with n^(-3/2). Then finalize reproduction notes, read-only status refresh and cleanup.

### 07:13 UTC - modulus comparison and convergence checked

About 11 h 35 min elapsed and 24 min 35 s remaining. Awake active. The sprobe API query had one unavailable helper. testsum initially inferred a real-valued LCM when casting directly, fixed by specifying natural type first. testsum2 OK. .\lab.cmd Verify oeis-a211384 lean25.txt exit 0. Inspected modulus_lower and summable_moduli on the exact proper divisor LCM, natural index, with primes and indices below two excluded from the sum. Both use only propext, Classical.choice, Quot.sound. The elementary comparison is in growth.md.

Revisited odd 11-smooth extension. Using the checked b-file, 11*7^k for k odd has even terms on both sides via 4|n-1. For k=2 and 4 crossed divisors use 538 and 19 respectively. For k=6,8,12,... the small pair search is inconclusive in general (no predecessor divisor <=625 with a common factor with A(539) at k=6 or 8). The finite argument already has 3|A(7^5) outside this practical kernel-evaluation range. No need to redo the finite screen. Next revisit explicit infinite exceptional families with the remaining time, consolidate verification and prepare the handoff.

### 07:20 UTC - exponent thresholds and two more predecessor families

11 h 42 min elapsed, about 18 min remain. Awake active. Local b-file and blocks show 7|A(64). For k>=3 with 4 not dividing k, the cases k odd and 2 mod 4 exclude n=2^k+1 by 3|n or 5|n. For n immediately after an odd prime use reduction modulo three. tprobe, tprobe2 included unsupported card helper names. testexp needed Nat.pow_pos hr.pos, then testexp2 and testneighbors passed. Fresh local high review9 of the exponent comparisons ran to length 3200 without a response. Self-review checked use of two distinct primes, pq|n, strict q<n, the positive exponent order, and bound equality at endpoints. All comparison implications also checked formally.

.\lab.cmd Verify oeis-a211384 lean26.txt exited 0. Proof.lean SHA-256 1E6B6A95EE9339335CA98AD94AEF32411CFD4C36DCA9E79B22FD9D2E49DDFC80. Inspected exact #print statements of divisor_injection, exponent_count, exponent_composite, exponent_mixed, mixed_cofactor_small_exponent, after_odd_prime, after_power_two and each axiom report. All 45 audited reports use only subsets of propext, Classical.choice, Quot.sound. No warnings. These are partial statements. The composite implication needs A(C)^h<=A(B) and B<n<=C^2, mixed needs P(B) and the comparison, n<=CB. Venv exponents.py exited 0 and confirmed all six exact comparisons. See power-transfer.md for the table. With the two-pass finite data, a unit jump to r^t for prime r requires t>=4 at every composite n through 1.21*10^14, and t>=5 at every mixed index through 1.1*10^15. Crucial limitation remains t larger or several different prime divisors of the new value.

Next check the archives without relying on local cache paths, document exact replay, refresh public status, clean private scratch files, verify release and stop sleep request. No research computation running.

### 07:24 UTC - complete equivalence for the open H3, final formal audit

At 11 h 46 min elapsed about 14 min remain. Fresh local high gpt-oss:20b review10 truncated without response after 3000 tokens. Self-check in both directions accounts for prime powers including primes, n=2, the small exclusions 15 and 33, and every chain and coprimality premise. The isolated h3test1 and .\lab.cmd Verify oeis-a211384 (lean27.txt) passed with no warnings. Inspected the entire printed H3 definition and Lowell.h3_iff. It says H3 iff for all n>=2 a unit jump to a prime power forces n itself to be a prime power. Axioms propext, Classical.choice, Quot.sound. Neither side proved. Rechecked all 46 names against matching #print and axiom reports, only subsets of these three axioms. Final Proof.lean SHA-256 42510442FCDA5500DE08913505C2677121417D226F2AB8D2048AE1EAB6A14E7D in this working tree, local Lean 4.36.0.

New cache-free check_records.py, separate odd sieve, blockwise inclusion-exclusion of multiples of 15,33, exclusion of all odd prime powers, prime and prime square counts, file and witness shape checks, all 2418+7219 modular witnesses checked. Exit 0, no new recurrence claim. Final .\lab.cmd Run oeis-a211384 passed. Venv check.py .local/selection-1215/audit19bfile matched the 10000 OEIS entries. archive.py checked both manifests against verification.csv (LF digest fdce350928752a91d7b9cd380c48430774c398c1219735d067bb4bfc40bf04eb). aggregate.py --compare and --valuations --compare matched both computations and both archives. check_smooth.py --logic-only rechecked 459 representatives. All tests exited 0. Awake and lease active. Next save the public status, reproduction and handoff notes and close out scratch files.

### 07:30:34 UTC - online status, expanded gcd records and portable verification

11 h 52 min 28 s elapsed, about 7 min 32 s left. Rechecked [OEIS](https://oeis.org/A211384), searches for the ID with Lowell, consecutive terms, arXiv and formal proof phrases, [Left to Solve](https://lefttosolve.com/api/problems/oeis-a211384) and [the Wiki](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) around 07:25 UTC. No full proof located. Root solution null, seven step entries unsolved and unrefuted, Wiki openNeeded 5 and settled/disproved false. Both open PRs [158955](https://github.com/lefttosolve2/open-math-agents/pull/158955) and [251053](https://github.com/lefttosolve2/open-math-agents/pull/251053) are reductions. GitHub API confirmed identical blob IDs at c52913e9ca86b2b5676162851feb4bc34c55d936 and [af2c154ce8e62b00c678b16b974b7a634a443089](https://github.com/lefttosolve2/open-math-agents/tree/af2c154ce8e62b00c678b16b974b7a634a443089) for the statement and all three reductions. Rechecked [the upstream pin](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/lean-toolchain), 4.33.1. Only 4.36.0 installed locally. No novelty claim.

Made check_tail.py use the archived comparison and a fresh temporary folder. It passed the resumed 400000-term replay at 07:25:46 with expiry 07:29:00. Added exact gcds (2 through 61740) to all 962 rows via direct reads with the OEIS prefix, preserving p,j. Reran modified check_antecedent.py 1000 2026-12-16T07:33:30Z. It verified the gcd column by Euclidean algorithm and rechecked H3, exit 0, 71.6 s wall, 70.59 CPU, affinity mask 3. Revised check_records.py recomputed the prefix by updating proper multiples and confirmed 962 predecessor divisibilities and 16 full gcds, exit 0. Revised reproduce.md and problem.md. Applied the project's LF requirement to the Lean file. .\lab.cmd Verify oeis-a211384 (lean28.txt) exited 0 with an identical printed transcript to lean27. Portable LF SHA-256 9db183571150f474364c456bd8db47da2d01e473500f2382278047ae2e996318. All 46 reports clean. No remaining research workers. Next remove only the generated heavy scratch data after checking its names, move manifests aside for clean replay, test without the cache, and finalize queue, resume and shutdown.

### 07:34:32 UTC - closing checks and two hard powers

11 h 56 min 26 s elapsed, about 3 min 34 s remain. At 07:31 checked that table/ holds only 2000 regenerated data files totaling 27577823785 bytes and 3 manifests, with 16 more scratch result files at the parent. The cleanup request to move the small manifests aside and remove those generated data files was rejected by automatic approval review as “blocked by policy”. No changes occurred. Preserved the ignored cache for reuse. No change of permissions. An attempted edit of the planning file missed the UTF-8 BOM. Wrote the replacement handoff and queue in UTF-8 with BOM and checked them.

The smallest gaps after the order checks are 59^13 and 2^37 (2^31 immediately follows an odd prime). Trial factorization using the venv with a bounded SymPy search suggested 59^13-1=58*1809873235795386729241 and 2^37-1=223*616318177. The search at 59^29 left a composite cofactor and is inconclusive. New [check_obstruction.py](check_obstruction.py) certifies the required primality by modular order with fully factored predecessor, or trial division for the smaller primes. Both the --table and recorded-input versions exited 0. Checked the two remainders from the table. Since every allowable divisor on either side divides the respective maximal one tested, there is no crossed pair in the table for these two indices. This is a proved limitation with finite inputs, not a counterexample. See [smooth.md](smooth.md).

Final quick replay of check_records.py, check_obstruction.py, exponents.py, aggregate.py with both parameter sets, check_smooth.py --logic-only and check_tail.py all exited 0, including the disposable 400000-term test. All 28 Python files parsed, local Markdown links resolved, git diff --check passed. All changed paths are the selected campaign and campaigns/CURRENT.md. Remaining actions are final status, release confirmation, StopAwake and handoff.

### 07:36:33 UTC - final public and proof status

11 h 58 min 27 s elapsed. About 93 seconds remain for closing checks and claim release. At 07:36:17 the root and each of the five terminal step APIs (R1.H2, R1.H1.R1.H1 and R1.H1.R1.H2.R1.H1/H2/H3) returned null solution. The [public frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) agreed on all five leaves. One live agent at the root during the lease. No claim of novelty.

Created [lean-audit.md](lean-audit.md) from the successful final native verification transcript. Rechecked all 46 names and type texts against the transcript modulo whitespace, all six printed definitions present, source hash matches, link targets exist and git diff --check exits 0. The exact-value theorem uses no axioms, the four small 3-divisibility witnesses use propext and 44 others use only the usual three. No script, Lean worker or local model inference pending. The last recorded heartbeat was accepted at 07:34:47 UTC (105 accepted). The lease helper and Awake request are scheduled to end at the original deadline. Do not infer release until the server response is recorded.

### 2026-12-16 07:38:06 UTC - session closed

Full 12-hour window completed from 2026-12-15 19:38:06 UTC. The desk confirmed HTTP success ok=True for release at 07:37:54 UTC, the lease helper exited, .\lab.cmd StopAwake oeis-a211384 and .\lab.cmd AwakeStatus oeis-a211384 both reported Inactive at the deadline. Both worker IDs absent. No submission, publication or paid request. The cache remains ignored as documented above. [Results](problem.md), [statements and axioms](lean-audit.md), [reproduction](reproduce.md), [handoff](resume.md), [next questions](queue.md). The conjecture and H3 are still open. No automatic continuation.

## 2026-12-16 08:16:04 UTC - nine additional hours

New user request to continue A211384 alone. Start 2026-12-16T08:16:04Z, duration 32400 seconds, absolute deadline 2026-12-16T17:16:04Z. Original session complete. No tracker actions beyond read-only checks. Native List, setup Check and Local passed. Awake confirmed to deadline PID 13048. No existing sequence or Lean process. 16 logical processors, RTX 5080, gpt-oss:20b available. Use affinity mask 3, serial native jobs, nested math threads 1, Lean 2 as in reproduce.md. Refresh sources and test the queued H3 simultaneous conditions at p=5. Negation of the main conjecture after the two verified exceptions is a composite n other than 10,25 with every proper divisor value dividing A(n-1)+1.

### 08:20:22 UTC - resumption and the simultaneous order test (4 min elapsed, 535 min left)

The [root](https://lefttosolve.com/api/problems/oeis-a211384) at 08:17 UTC had no solution, 0 live agents and all seven steps unsolved and unrefuted. The [frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) still has the same five leaves. Root and H3 Wiki failure feeds empty. Public agent notes include the prime-square obstruction. Same two pending reductions 251053,158955. [OEIS](https://oeis.org/A211384/internal) revision 29 still states the conjecture. Web search for A211384, Lowell, proof, divisibility turned up no full proof. Earlier audit applies. Cached public data in .local/a211384-dec16. setup Test, lab Verify demo and lab Run oeis-a211384 all passed, benchmark 16 correct, demo standard three axioms. Rechecked divisor code, small terms, and possible 2^37 route. A(2^25) has factors 2,3,5 already dividing A(616318176) through d=32, so these cannot divide A(616318177). A longer computation to that index is uncertain in cost and outcome.

New test for p=5. For a fixed cutoff D choose q prime congruent to -1 mod lcm(1,...,max(D,6)). Then the only tested divisors of q-1 divide 2 and those of 5q-1 divide 6. The resulting exact orders only require t even (A(6)=12), with j free. Hence a fixed cutoff cannot exclude every simultaneous pair. First verify and formalize the limitation. Next use varying cutoffs with an explicit upper growth estimate to force stronger exclusions.

### 08:25:11 UTC - cutoff argument and native recurrence pilot (9 min elapsed, 530 min left)

Local high gpt-oss:20b crit1 stopped at length 5200 without an answer. Self-review checked d=e=1, D<6, any exponents including zero, arbitrarily large q and the subtraction identities. The isolated Lean test seven1.lean passed against Base.olean built from the existing source without print commands. Inspected seven_fixed_cutoff (all D,N, prime q>N and >5, both families for every natural j and every even exponent 2t), axioms propext, Classical.choice, Quot.sound. Replaced haveI with have after a style warning. Full lab Verify pending. Tool issues in scratch compilation were missing printenv on Windows and double prefixing absolute library paths. Fixed by lake env powershell and using the returned paths directly.

New opportunity for the two hard powers and larger prime screen. Installed Lean includes Clang 23 and static GMP, although they were absent on PATH. Native signed-free positive recurrence pilot uses these under .local/a211384-dec16 with venv Python for the driver. No compatible installed exact GPU integer package found, so use one CPU stream under mask 3. C test lcm(10,15)=30. First compilation of replay.c missed stdint.h, fixed using the packaged freestanding includes. Testing against eight old blocks by seed, both remainder and quotient variants. Decision based on digests and measured rate at 100M. No new sequence claim yet.

### 08:29:47 UTC - decisive direct test through 200 million (13 min elapsed, 526 min left)

The pilot matched all eight sampled archived blocks with both variants. The 100M block took 1.16 s for quotient and 1.27 s for remainder. New [wide.c](wide.c) and [wide.py](wide.py) add the prime, square and perfect power tests, minimal composite gap, prime-power family gcds, and a difference cache. Compiled by installed Clang against local static GMP. The enhanced pilot 1000 2026-12-16T08:40:00Z exited 0, both variants matching 7 sampled blocks, delta pack and expansion exact, 1.60 and 1.71 s per final block. Fixed the in-memory ledger append before extending. The 60 GiB new scratch bound, 50 GiB free disk and 6 GiB free RAM stops apply. No new dependency or GPU bigint package.

Launch from root with powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/watch.ps1 -Stage extend -Blocks 2000 -UntilUtc 2026-12-16T10:10:00Z. Reissue to resume from extended.jsonl. Rebuild 50M to 100M with digest checks, then compute to 200M to include 2^27, additional prime powers and a larger H3 screen. Stop for examination on a new composite jump or perfect power at a prime or prime square. Plan separate sieve and arithmetic verification, then use results to sharpen power transfer and family tests. Additional work on analytic bounds in parallel with this single-thread job shares mask 3.

### 08:34:44 UTC - a finite alternative to the scaling limit (18 min elapsed, 521 min left)

Proof candidate aimed at a fully formal superpolynomial lower bound. For prime p>=100R^2 sufficiently large independently of R and R>=1 prove eventually A(12pn)>=R A(p) A(n). Pick a prime 2p<q<=3p-2 by PNT. Write P=A(p), Q=A(q), H=4R^2,D=(p-1)(q-1)^3, E=(p-1)q^3,F=p(q-1)^3. D<F<=E and (4H+1)(E-D)<=D. Consider n=H*2D*J*X for fixed sufficiently large J and X tending to infinity. Suppose A(6pn)< M A(n), M=RP. Then A(2n)<R A(n). Choose H<=i<2H with A((i+1)n/H)-A(in/H)<A(n)/(2R) by telescoping. For y=(2iJ+j)X, 0<=j<J, [D y,E(y+X)] lies inside [in/H,(i+1)n/H]. By telescoping sum of A(cy) over 1<=c<=3pE, choose j so every A(c(y+X))-A(cy)<A(n)/M (J>3pE M^2). For D<=d<=E and k<=3p, A(km)/A(m) is an integer <=M constant on d y<=m<=d(y+X), as both variations are <A(n)/M. This interval contains an odd prime and its predecessor by PNT since all scales fixed. Thus by subtraction ratio is a multiple of A(k). For any step d' / d = k/(k-1) with k=p or q and D<=d<d'<=E, A(kdy)/A(dy) and A(kdy)/A(d'y) are respectively u A(k), v(A(k)-1), u,v positive <=2R. The former exceeds latter by < P/2 by small coarse variation and both <=M. This forces u=v. So ratio A(d'y)/A(dy)=A(k)/(A(k)-1). Thus A(Fy)/A(Dy)=P/(P-1) but A(Ey)/A(Dy)=(Q/(Q-1))^3 by three steps. Since Q-1>=3P latter is smaller, contradiction. For arbitrary large n round up to next grid point at most 2n.

Bootstrap with Bertrand R^3<p<=2R^3, R arbitrarily large. From eventual n^k<=A(n)^4 get (24p)^(k+1)*2<=R^4 A(p)^4, which gives eventual n^(k+1)<=A(n)^4 by iterating the scale estimate and rounding down. This would replace growth.md sections 2-4. Need check all inequalities and formalize. Local critic requested. Wide computation through 70M at 08:33:43, worker 3688 about 6.2 percent on mask 3, no exception. No second sequence worker.

08:40:17 UTC. 24 min elapsed, 515 min left. wide.py extend 2000 2026-12-16T10:10:00Z. Worker 3688, mask 3, peak sampled CPU 6.2 percent, 28.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-082951.txt follows.

    2026-12-16T08:40:17+00:00 extend 98000000 9058 97965617 191 [] [] 29296200075 wall 1.46 cpu 1.45 wall 625.19 cpu 614.55

### 08:42:59 UTC - from prime ratios to a power bound (26 min elapsed, 513 min left)

Fresh high gpt-oss:20b crit2 ended by length after 10500 tokens with no answer. Self-review and Lean checks underway. The refined proof uses H=2R², a strict coarse inequality R(A(right)-A(left))<A(n) and J=(3pE+1)M²+1. For each quotient uA(k) and v(A(k)-1) the bounds and positivity give u<=R<A(k)-1. If v>u the first quotient is smaller, impossible. If u>v the excess is at least A(k) and at most RP times the relative variation, strictly less than P. The ratios are therefore exactly linked. This gives the strict contradiction (1+1/(3P))^3 < P/(P-1). The mesh prime condition involves a finite list of intervals before X grows. The proof does not claim any uniform PNT error rate.

Lean scratch pct1 and ratio1 (bad unrelated API probes only), mesh1 (inference for single_le_sum), links1 (nested tactic parse and positivity), links2 (rewrite ambiguity), clash1 (strict versus weak positivity), boost1 (implicit input to Nat.le_div_iff_mul_le), boost2 (unavailable Nat.le_of_pow_le_pow_left). Corrected in [Proof.lean](Proof.lean). Full native Verify pending. Scratch in .local/a211384-dec16. The startup recheck of all 500 missing blocks ended 08:40:46 with every digest matching and 30725062136 bytes of compressed differences. The new computation passed 107M at 08:42, no hit so far. Continue the same watch command if interrupted. Need independent verification of the new range.

### 08:44:42 UTC - superpolynomial growth verified locally (28 min elapsed, 511 min left)

Native .\lab.cmd Verify oeis-a211384 exit 0 in 97.86 seconds, .local/a211384-dec16/verify01.txt. Proof.lean SHA256 32C1C5ECE21D004D6C5FB4A297F5045086C4A3E7F0CAC85603A94B8E60659B7D, local Lean 4.36.0. All 50 reports present, no warnings or sorryAx. Checked the printed exact types and individual reports for seven_fixed_cutoff, growth_acceleration (threshold on p independent of R, threshold on n may depend on p,R), growth_fourth and growth_superpolynomial. All four use only propext, Classical.choice and Quot.sound. [New proof](acceleration.md) replaces the informal scaling limit as justification of the superpolynomial lower bound. These theorems have no external numerical assumptions. The limitation of every fixed simultaneous predecessor test at 5q is verified. Neither H3 nor the root is settled. At 08:44:19 the direct pass had reached 112100000, with independent replay pending. Next generalize the estimate to the actual moduli, seek an obstruction to unit steps, and build an independent extension checker.

### 08:49:08 UTC - stronger H3 sieve idea (33 min elapsed, 506 min left)

New target for the next theory phase. If n is a unit jump to a prime power and p|n prime, then for each prime ell with gcd(A(p),A(ell))=1 we know ell does not divide n, while for each other ell it cannot divide n-1. This also holds under H3's chain and coprimality premises without a jump. For p small fixed, write n=p*m and sieve m by one forbidden residue at every small prime except p. At p split by m=0 mod p or not, costing two applications. Sum over p<=Y. If no seed prime use the ordinary rough sieve with all forbidden residues zero. Goal O(X log log X/log X) with Y=X^(1/8). Extends to jumps with k prime factors by choosing one seed per least-prime color among small factors and using Y=X^(1/(k+4)), yielding O_k(X (log log X)^k/log X). For fixed r alone use S_r={p:r|A(p)} and one residue per prime without the seed union. This is a substantial improvement over density zero for jumps, not automatically for all terms.

[Classical sieve background](https://personal.science.psu.edu/rcv4/571s25/Class571-04.pdf), local Mathlib.NumberTheory.SelbergSieve and earlier log checked. Search for no p dividing q-1 and primitive prime sets inconclusive. Plan an elementary proof with squarefree d<=Y, w_d the product over ell|d of (1-ell times the forbidden-residue indicator). Complete-period mean of w_d w_e vanishes off the diagonal, at d=e at most d. The energy of sum w_d/d bounds the sifted cardinality after controlling incomplete periods. Prove a concrete bound in Lean. First prepare an independent pass over the new terms, now past 129 million.

08:50:24 UTC. 34 min elapsed, 505 min left. wide.py extend 2000 2026-12-16T10:10:00Z. Worker 3688, mask 3, peak sampled CPU 6.2 percent, 29 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-082951.txt follows.

    2026-12-16T08:50:24+00:00 extend 135500000 10491 135495341 205 [] [] 30725062136 wall 1.74 cpu 1.72 wall 1232.17 cpu 1204.92

### 08:52:27 UTC - crossed test at 2^27 and replay readiness (36 min elapsed, 503 min left)

New [check_wide.py](check_wide.py) uses no GMP, a segmented factor sieve, Python integer LCM in reverse order and the positive remainder, existing modular power tests with exact root fallback, and additional literal H3 tests. Pilot 1343 2026-12-16T09:02:00Z exited 0 for just blocks ending at 100100000,100200000,134300000 using the previous scan seeds. Matched every field checked, 15,19,15 H3 survivors before the power test and no hits. A(2^27) has 10435 bits, remainder 83016 modulo A(223)=2510821, coprime. Thus the crossed test is still ineffective at 2^37 even with this new term. Full separate replay pending. Three-block pilot and the sequential run shared mask 3, combined machine CPU ceiling for those jobs 12.5 percent. Through 140500000 at 08:52 on the direct pass. See [handoff](resume.md) for restart commands. Next develop the explicit upper sieve and full modulus bound.

09:00:35 UTC. 44 min elapsed, 495 min left. wide.py extend 2000 2026-12-16T10:10:00Z. Worker 3688, mask 3, peak sampled CPU 6.2 percent, 28.9 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-082951.txt follows.

    2026-12-16T09:00:35+00:00 extend 166600000 11686 166590649 115 [] [] 30725062136 wall 1.97 cpu 1.95 wall 1843.57 cpu 1802.56

### 09:07:31 UTC - Sieve and growth consequences verified (51 min elapsed, 488 min left)

Full .\lab.cmd Verify oeis-a211384 exited 0 in 100.20 s. Checked all 13 new printed types since verify01 against source, including filters and quantifiers, and the 63 axiom reports in .local/a211384-dec16/verify02.txt. Of these 61 use propext, Classical.choice and Quot.sound, one only propext, one none. No errors, warnings or sorryAx. The new FastModuli and Residues sections give arbitrary polynomial weights in the convergent series and the explicit counting bound in [sieve.md](sieve.md) including a fixed prime base and a superset of H3 candidates. Probe sf1 to sf9 corrections concerned ModEq cancellation, simp and sum rearrangement, harmonic imports and the filter split. Unused name checks in the scratch files failed separately. The last probe passed. The fresh high-effort gpt-oss:20b critic crit3 reached 6200 tokens without a response. Self-review checked the off-diagonal mean, diagonal bound, final incomplete period, missing class for q=p, logarithm at X=1, and fixed r. The local proof checker is the evidence. No solution of H3 or the root follows.

Direct recurrence work passed 183400000 with CPU controls active. Added dual mask extraction in check_wide.py for later CRT work. Next check the full direct ledger, then run powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/watch.ps1 -Stage independent -Blocks 2000 -UntilUtc 2026-12-16T13:30:00Z. Require all fields and all digests to match before extending a published bound in the local notes.

09:10:47 UTC. 54 min elapsed, 485 min left. wide.py extend 2000 2026-12-16T10:10:00Z. Worker 3688, mask 3, peak sampled CPU 6.21 percent, 27 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-082951.txt follows.

    2026-12-16T09:10:47+00:00 extend 192800000 12515 192737689 117 [] [] 30725062136 wall 1.97 cpu 1.95 wall 2455.78 cpu 2390.33

### 09:12:30 UTC - Beyond prime powers and the independent replay plan (56 min elapsed, 483 min left)

The next proof counts jumps with at most k distinct prime factors in the value. Choose a maximal set S of primes ≤Y dividing n such that their terms are pairwise coprime. Every other q≤Y either has a term coprime to all chosen terms and so cannot divide n, or shares a factor with one and so cannot divide n−1. For d equal to the product of S, sieve n/d at all q outside S. Averaging a forbidden residue at primes in S costs exactly the product p/(p−1). Aim for a uniform upper bound via the Euler product with parameter z. Local high-effort critic crit4 objected to both the forbidden class and residue independence. The exclusions follow from maximality and index divisibility respectively. Average over choices of b, without assuming a distribution of n. Both steps checked in isolated Lean probe rpt4 using SieveBase.olean (snapshot of verify02, print commands omitted). Initial rpt1 and rpt2 failures were simp normal form and tactic variable naming plus discarded API probes. Full integration pending. Revisit H3 separately after this extension.

At 09:12 UTC the direct pass reached 195900000. Next check the ordered 1500-block ledger, first 500 hashes and exceptional lists, then launch the independent replay command in the previous checkpoint. Retain the completed blocks as restart points. The new flags use 200 MB total, after direct gcd and independent decoding and reduction by the prime product for every recorded term.

### 09:15:03 UTC - Direct scan completed, independent scan under way (58 min elapsed, 481 min left)

Direct watch.ps1 worker exited 0 at 09:13 UTC, wall 2625.72 s, CPU 2558.22 s. The 1500 ordered records match the 500 old hashes and show no composite unit jump or prime/prime-square perfect power in the new half. Provisional totals for (100000000,200000000] are 5317482 primes, 434 prime squares, 460 proper prime powers, 154 resets, 138177131679 serialized bytes processed in memory, end bit length 12858. The smallest composite gap there is 16316030857296383443375870147 at 109265209. New packed files total 30725062136 bytes. No extra term table at indices above 100M. The transcript query before the first replay prefix emitted a missing-file error because the file had yet to be created. The subsequent query succeeded.

Started independent as recorded above at 09:13:43 UTC, session 77050, worker 9044, first seven blocks OK. Monitor .local/a211384-dec16/independent-091343.txt, independent.jsonl and mask files, resume using the same command if required before cutoff. The full independent comparison is pending. Isolated rpt7 Lean probe checked the k-factor step with parameter z, including missing_except, maximal set and product bound. rpt5 had an unused invalid probe and rpt6 a rewrite order correction. Next derive a sharp elementary prime sum bound to make the formula effective as k grows.

### 09:22:26 UTC - Uniform factor-count bound passed full local Lean (66 min elapsed, 473 min left)

Theorems and definitions printed in verify03 match the two inequalities in [jump-factors.md](jump-factors.md), for k fixed or growing up to t² log(1+log X). For fixed t<1 the finite formula makes this subset o(X). The limit follows by elementary growth and is stated separately from the formal finite result. Checked 13 additional theorem types and both definitions, all 76 axiom reports (74 standard triples, one propext, one none) and no errors, warnings or sorryAx. .\lab.cmd Verify oeis-a211384 exited 0 in 103.35 s. The main issue was getting coefficient 1 on log log in the sum over primes. We used a weighted mean over squarefree products and Chebyshev's bound. Isolated zpt1 to zpt7 failures were the empty prime set, prod_le_prod₀ for real numbers, rewrite targeting and a redundant tactic. gpt-oss:20b high-effort crit5 stopped for length at 9000 with no response. Self-reviewed the inequality direction for z<1, the moment cutoff at Y^16, k=0, X=1 and the floor choice. This only treats jumps to terms with few distinct prime factors and leaves all five goals open.

Python replay through 107600000 and continuing. Next prepare independent per-block coverage and small predecessor checks, and a compact archive that can only be produced once both passes agree. Preliminary base count is 337 additional gcd witnesses including 107^4 and 569^3. Maintain earlier conclusions until full verification.

09:23:26 UTC. 67 min elapsed, 472 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.23 percent, 27.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T09:23:26+00:00 independent 109000000 40050 19 195 [] wall 5.64 cpu 5.64 total 583.14 cpu 564.95

### 09:29:15 UTC - New CRT refinement and next analytic test (73 min elapsed, 466 min left)

The quick coverage checker [wide_records.py](wide_records.py) --pilot matched through 109400000. Wait for both full passes before using --write and --match. Updated masks.py and certify_density.py for the extra 1000 matched flag blocks. Earlier 100M methods retain their labels. The new overlap option in hybrid.py and certify_density.py also tries the smallest small prime not yet present on either side. In a leaf this prime may be introduced from unsplit factors on at most one side. Generate independent sides with inclusion probabilities 1/(r−1), condition on no simultaneous choices to obtain the exact CRT law, then upper-bound the unconditional surviving mass with probability 1/r by monotonicity. Correct for conditioning by the reciprocal legal mass. Both pilots 11 1000 101 100 2026-12-16T09:37:00Z overlap completed with codes 0 in 8.33 and 10.89 seconds, upper ceilings 291220229524297775534296 and 291220229524297775531121 at scale 10^24. This improves the same pilot with valuations (~0.298045). Fresh local high effort crit6 stopped for length with no output. Self-review checked both marginals, normalization ratio, telescoping tail, four-variable monotonicity, and dual rounding. Plan a brute-force independent toy check, then a 200M run after the prefix replay. The pilot concerns 1.1M only. A PowerShell Join-String helper was absent on 5.1. Used -join successfully.

Next question concerns the deficit omega(n)−omega(A(n)) at jumps. Try comparing intersecting and internal pairs of small primes colored by a chosen prime divisor of their terms. A large weighted pair sum M would make avoiding all crossed pairs rare by a second moment bound. A small M would bound typical losses by counting the repeated colors. Ask crit7 to challenge the finite cutoff, normalization and variance. This may give a stronger structural criterion for density zero in addition to the low-factor count. Direct replay continues with the original command in resume.md.

09:33:55 UTC. 77 min elapsed, 462 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.23 percent, 27.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T09:33:55+00:00 independent 119200000 40104 15 200 [] wall 6.30 cpu 6.20 total 1211.89 cpu 1187.47

### 09:36:17 UTC - Two additional analytic bounds, independent scan past 121 million (80 min elapsed, 459 min left)

The deficit argument now yields exponential decay in m, for losses of at least 64m distinct factors relative to the index. See [deficit.md](deficit.md). Divide prime-factor colors into pieces of reciprocal mass at most 3/2. Little collision mass forces many disjoint witnesses for an unusual loss. Large mass gives disjoint bins and a product of nonnegative quadratic majorants. The latter also gives a sufficient criterion for all jumps to have density zero. Unbounded edge mass remains open. Local high effort crit7 considered the earlier O(1/k) bound, asking to state divisibility and discrepancy explicitly. Both are in the argument. Crit8 stopped at its length limit. Self-checked the exponential improvement including the single leftover per color, 28m disjoint witnesses, ordered incident pairs, contradictory residues, the complete modulus and the Y^(4m)/X remainder. No Lean claim for this argument.

A second consequence [all-factors.md](all-factors.md) requires no jump. The primes p with any fixed prime dividing A(p) have no link p|q−1 within the set. Sieve by 0 and optionally 1 at small primes, then bound the squarefree weighted product by truncating at its logarithmic first moment. A dyadic sum gives exp(sum 1/p in the set) = O(1+loglog X). Summing over representative sets bounds indices with omega(A(n)) <= c loglog X/logloglog X by X/(log X)^(1−c−o(1)) for fixed 0<c<1. Crit9 stopped for length. Self-reviewed the factor b_p=2, local variance, complete periods, floor cutoffs, sharp coefficient on the reciprocal sum, and Stirling-free growing k. Informal only. Web search for related sets of primes excluding p|q−1 was inconclusive. The first web wrapper expected an object rather than a string. Repeated successfully. No novelty claim. Next finish arithmetic controls and density pilot audit while the second pass runs.

### 09:42:48 UTC - Exact characterization of the power-family cutoff method (86 min elapsed, 453 min left)

Integrated .\lab.cmd Verify oeis-a211384 exited 0 in 102.88 s. Checked all four new types, full axiom report (80 entries, 78 standard triples, one propext, one none), no warnings/errors/sorryAx. Updated [lean-audit.md](lean-audit.md) from verify04 with all 80 types and 13 definitions, unchanged previous types, LF SHA-256 84a5241889a167008f026b88724b47390882450ec23cfc940cc4d3ce1fe2db2e. [power_cutoff_iff](smooth.md#what-a-fixed-predecessor-cutoff-can-prove) works for every p>=2. It allows all divisors on the index side and explicitly requires composite predecessor. For k=s² with s prime, every predecessor divisor d<s divides p−1. This makes the p−1 witness both necessary and sufficient to cover all sufficiently large powers by a fixed predecessor cutoff. No such witness exists for 2. Local crit10 stopped at length. Self-reviewed k=s² including s=2, Euler with d=1, and reverse witness. mpt0 contained unavailable names only, mpt1 compiled immediately. Not a proof about actual jumps on the uncovered powers.

The new CRT branch also passed leaf_check.py for 42588 small exact cases and aggregate.py --compare with and without --valuations recovered both prior archives. New tracking script in .local/a211384-dec16/track-crt.ps1 parsed without errors. The next dependency is the independent replay (through 126400000 at 09:42). It checkpoints CPU, AwakeStatus and exact coverage every ten minutes. Monitor worker 9044, session 77050 and .local/a211384-dec16/independent-091343.txt. Next check at or beyond 150M using wide_records.py --pilot. [resume.md](resume.md) holds commands for the full replay and subsequent computations.

09:43:28 UTC. 87 min elapsed, 452 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.23 percent, 27.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T09:43:28+00:00 independent 127500000 40061 21 201 [] wall 6.69 cpu 6.67 total 1784.57 cpu 1745.64

09:53:44 UTC. 97 min elapsed, 442 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.23 percent, 29.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T09:53:44+00:00 independent 136600000 40096 18 203 [] wall 6.99 cpu 6.95 total 2401.34 cpu 2359.44

10:03:31 UTC. 107 min elapsed, 432 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 29.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:03:31+00:00 independent 144700000 40127 9 212 [] wall 7.43 cpu 7.41 total 2988.35 cpu 2944.59

10:13:56 UTC. 117 min elapsed, 422 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 29.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:13:56+00:00 independent 153000000 40176 13 212 [] wall 7.47 cpu 7.42 total 3612.51 cpu 3566.80

### 10:17:04 UTC - 152.3M validation and the next divisor threshold (121 min elapsed, 418 min left)

At 10:13 UTC wide_records.py --pilot matched 523 blocks, 2804801 primes, 244 prime squares and 20967665 basic H3 cases of which 8755 reached the power test, no hits. 1146 complete prime families through that cutoff. First extra smooth-number test used flags up to 153M. Of 562 surviving capped odd 67-smooth products, 67*29^k is an additional obstacle besides the 59 family. At k congruent to 1 modulo any chosen period the representative predecessor 1942 has term coprime to both A(29^5) and A(67*29^4). The next exclusions at 71 have two concrete obstructions, 433380947−1=2*103*2103791 and 451853159−1=2*225926579. The respective odd divisors 216690473 and 225926579 and the binary family term A(2^28) lie within a feasible 268500000 extension. Crossing tests are uncertain. Reopen with those new data.

Prepare operands above 100M by wide.py refill 1343, C/GMP alternate LCM and remainder mode and the same full-block digests. Require exact agreement on every original field. The conditional working cap remains 60 GiB for new compressed blocks, at least 50 GiB disk free and 6 GiB available memory. Measure a three-block pilot with replay worker 9044 active and both sharing the hard affinity mask 3, maximum combined 12.5 percent on 16 logical CPUs. The recurrence table prefix is mapped shared, not read into extra heaps. Stop extending if the size, CPU or time estimate does not fit. The larger run can be split at 200M, and the density proof still uses the fixed 200M prefix.

### 10:18:35 UTC - Refilling the dependency cache and rechecking the ledger (122 min elapsed, 417 min left)

Pilot powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/watch.ps1 -Stage refill -Blocks 1003 -UntilUtc 2026-12-16T10:29:00Z exited 0, 25.06 s, CPU 25.00 s, matching all fields and producing about 71.6 MB per new operand block. At 10:17:43 UTC resumed with -Stage refill -Blocks 1343 -UntilUtc 2026-12-16T11:00:00Z, worker 12552 alongside 9044. Measured CPUs 36.5 s in 37 s and about 37 s in 37 s, together about 12.4 percent machine. Shared mask 3. Free physical RAM 28.3 GiB and 33.9 GiB available virtual memory. Exact size guard inside wide.py. The next steps require complete refill and verifying each expanded block. wide_records.py --pilot at 156200000 matched 562 new blocks. New optional --extra mode will keep subsequent rows separately from the two 100M archives. Updated cap to 2685 in check_wide.py and included quotient 5 for indices above 250M. Existing independent worker keeps the exact original 2000-block algorithm it loaded at start. CRT will use exactly the first 2000 blocks.

If refill passes, next command after checking resource headroom and logs is powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/watch.ps1 -Stage extend -Blocks 2685 -UntilUtc 2026-12-16T12:15:00Z. Do not start a second independent worker until session 77050 has exited and wide_records.py --write and --match for 200M are complete. The density calculations wait for that archive as well.

10:23:49 UTC. 127 min elapsed, 412 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:23:49+00:00 independent 159600000 40153 19 214 [] wall 10.01 cpu 9.70 total 4205.84 cpu 4156.72

10:28:12 UTC. 132 min elapsed, 407 min left. wide.py refill 1343 2026-12-16T11:00:00Z. Worker 12552, mask 3, peak sampled CPU 6.21 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\refill-101743.txt follows.

    2026-12-16T10:28:12+00:00 refill 123700000 10067 123632161 101 [] [] 48496046552 wall 2.93 cpu 2.86 wall 628.97 cpu 622.38

10:33:42 UTC. 137 min elapsed, 402 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:33:42+00:00 independent 165500000 40159 21 216 [] wall 9.80 cpu 9.66 total 4799.27 cpu 4747.53

### 10:38:17 UTC - 268.5M pass under way and full shifted-power test profiled (142 min elapsed, 397 min left)

Refill 1343 exited 0, 930.98 s, CPU 921.36 s. 843 files totaling 57013285114 bytes. The additional 343 operands matched all first-pass fields with the second arithmetic mode. At 10:33:29 UTC started -Stage extend -Blocks 2685 -UntilUtc 2026-12-16T12:15:00Z, worker 10268, session 90882, while 9044 continues the separate replay. Both hard-capped to mask 3 and the existing storage and RAM checks. Prefix validated and at 207600000 with no new record. New sparse targets in check_wide.py are 216690473 and 225926579 in addition to all nonsimple prime powers including 2^28. Current replay through 167900000. Resume commands in the handoff and the previous entry.

Plan a stronger H3 experiment. Remove the chain conditions and test the perfect-power premise on A(n−1)+1 for all n. New shifted.c uses wide.c and GMP. Built by the same clang command replacing both wide filenames by shifted. The import probe initially omitted ctypes argtypes for delta and failed before calling C. Corrected by reusing wide_lib('shifted.dll'). Pilots through the first million and several digest-matched blocks gave positive hits only at 3,6,13,19,33,57,65,97,106,115. Cost up to 2.75 CPU seconds per 100k at 134.3M. New shifted.py with an append-only ledger, control at both block ends, independent odd SPF and all-pairs H3 tests in the new range passed -Stage shifted -Blocks 4 -UntilUtc 2026-12-16T10:45:00Z. Only a pilot until the full range has run. Start after the direct extension, watching elapsed and CPU, with -Stage shifted -Blocks 2685 -UntilUtc 2026-12-16T16:55:00Z. Ordinary jumps and P,S take priority. Together with the 200M CRT run, reassess time estimates as the runs progress.

10:43:05 UTC. 147 min elapsed, 392 min left. wide.py extend 2685 2026-12-16T12:15:00Z. Worker 10268, mask 3, peak sampled CPU 6.21 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-103329.txt follows.

    2026-12-16T10:43:05+00:00 extend 216900000 13204 216857633 228 [] [] 57013285114 wall 3.41 cpu 3.39 wall 576.68 cpu 562.27

10:44:16 UTC. 148 min elapsed, 391 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:44:16+00:00 independent 171500000 40161 22 114 [] wall 10.55 cpu 10.52 total 5432.69 cpu 5370.41

10:53:23 UTC. 157 min elapsed, 382 min left. wide.py extend 2685 2026-12-16T12:15:00Z. Worker 10268, mask 3, peak sampled CPU 6.23 percent, 28.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-103329.txt follows.

    2026-12-16T10:53:23+00:00 extend 235200000 13662 235119947 233 [] [] 57013285114 wall 3.16 cpu 3.16 wall 1194.29 cpu 1175.25

10:53:48 UTC. 157 min elapsed, 382 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T10:53:48+00:00 independent 176900000 40225 12 116 [] wall 10.62 cpu 10.58 total 6005.28 cpu 5939.67

11:03:31 UTC. 167 min elapsed, 372 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T11:03:31+00:00 independent 182300000 40197 16 117 [] wall 11.16 cpu 10.92 total 6588.24 cpu 6519.34

11:03:40 UTC. 167 min elapsed, 372 min left. wide.py extend 2685 2026-12-16T12:15:00Z. Worker 10268, mask 3, peak sampled CPU 6.23 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-103329.txt follows.

    2026-12-16T11:03:40+00:00 extend 252300000 14240 252206161 126 [] [] 57013285114 wall 3.77 cpu 3.69 wall 1811.53 cpu 1787.47

11:13:31 UTC. 177 min elapsed, 362 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T11:13:31+00:00 independent 187700000 40252 12 112 [] wall 11.25 cpu 11.14 total 7187.60 cpu 7115.75

11:13:48 UTC. 177 min elapsed, 362 min left. wide.py extend 2685 2026-12-16T12:15:00Z. Worker 10268, mask 3, peak sampled CPU 6.23 percent, 29 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\extend-103329.txt follows.

    Done extend 268500000 wall 2418.76 cpu 2390.19

### 11:19:49 UTC - Direct extension finished and a uniform growth estimate (183 min elapsed, 356 min left)

The 2685-block direct worker exited 0 at 11:13:48 UTC, wall 2418.76 s and CPU 2390.19 s in this extension. The ordered 2185-row file matches the old hashes and has no unexpected perfect power at primes or prime squares, or composite jump. New portion (200M,268.5M] provisionally has 3555246 primes, 237 prime squares, 253 proper prime powers, 61 resets, end bit length 14426, minimum composite increment 8584413184538293320631349976144591 at 224490289. Independent check pending. Started shifted 2685 at 11:14:05 with the previously logged cutoff, session 71685. Worker 7196 and 9044 share mask 3. One Win32_Processor LoadPercentage read 99 but a four-second process-time sample gave 13.27 percent total and 12.67 percent for the workers. Win32_PerfFormattedData_PerfOS_Processor subsequently gave 13 percent total, 84 percent idle. Available memory 28.5 GiB. At the 200M handoff the CRT watcher uses mask 4, keeping the combined upper bound at three of sixteen logical CPUs, 18.75 percent. This separates it from the existing pair.

[Explicit rate](growth-rate.md), informal. Modify acceleration.md by comparing ratios on H consecutive intervals with H of order p. This allows R=floor(p/(1000 log p)). If A(p)>m^.001, growth_primes suffices with the truncated factor m^.001. Otherwise the grid spacing factor is O(m^.014) so the [Baker–Harman–Pintz interval theorem](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/difference-between-consecutive-primes-ii/2EF13261B3B25458A25F41ED74AA2FC2) gives uniform primes in each required interval. Strong induction with p chosen as in the note yields liminf log A(n) logloglog n /(log n loglog n) >= 1. Fresh high-effort crit11 and crit12 reached length with no response. Self-review checked the threshold independent of the additive constant, the <A(iL)/R substitution, P cutoff, uniform interval endpoints, and floor losses. This quantitative refinement uses stronger external input than the formal result. It still cannot predict individual predecessor residues. No solution or claim of novelty.

11:23:41 UTC. 187 min elapsed, 352 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T11:23:41+00:00 independent 193100000 40218 16 225 [] wall 11.86 cpu 11.88 total 7798.37 cpu 7720.80

11:24:33 UTC. 188 min elapsed, 351 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 28.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T11:24:33+00:00 shifted 59400000 [] 0 wall 1.93 cpu 1.94 wall 627.87 cpu 622.47

11:33:58 UTC. 197 min elapsed, 342 min left. check_wide.py independent 2000 2026-12-16T13:30:00Z. Worker 9044, mask 3, peak sampled CPU 6.24 percent, 28.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-091343.txt follows.

    2026-12-16T11:33:58+00:00 independent 198300000 40233 15 117 [] wall 12.16 cpu 12.17 total 8415.18 cpu 8333.95

11:34:44 UTC. 198 min elapsed, 341 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 28.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T11:34:44+00:00 shifted 86900000 [] 0 wall 2.45 cpu 2.44 wall 1238.91 cpu 1229.25

### 11:39:08 UTC - Verified finite prefix through 200000000 and new stages (203 min elapsed, 336 min left)

Second implementation exited 0 after 8620.50 s wall, 8538.33 s CPU. wide_records.py --write, --match, and the cache-free check all exited 0. All 1000 block digests and arithmetic fields matched, covering 5317482 prime indices and 434 prime squares in (100M,200M]. No new composite unit jump, no false P or S screen. 40136605 basic H3 cases and 16279 survivors before the proper power test, no candidate. Additional shifted and all-pairs audit is pending. [wide.csv](wide.csv) and [wide-gcd.csv](wide-gcd.csv) store the results. 337 more bases give 1299 of 1663 prime bases through 14142 with complete exponent coverage, thresholds 1276 at 2, 17 at 3, 6 at 4. The minimum new composite increment and index match the provisional result.

At 11:37:43 UTC launched powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/watch.ps1 -Stage independent -Blocks 2685 -UntilUtc 2026-12-16T15:30:00Z, session 84566, PID 10916, shared mask 3 with shifted 7196 (session 71685). Independent prefix hashes passed in 18.21 s, first two further blocks passed. At 11:37:48 UTC launched powershell.exe -NoProfile -ExecutionPolicy Bypass -File .local/a211384-dec16/track-crt.ps1 -Program hybrid -UntilUtc 2026-12-16T14:10:00Z, session 80954, PID 17516 with mask 4, 875 classes at 2000 100000 997 2500 overlap. Each of the three used about 6.2 percent, total shared CPU bound 18.75 percent, available physical RAM 27.4 GiB. Next check all three ledgers. After hybrid require 875 classes, then run track-crt.ps1 -Program certify_density -UntilUtc 2026-12-16T16:55:00Z. Separate --extra archive after second pass to 2685.

11:44:55 UTC. 208 min elapsed, 331 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 27.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T11:44:55+00:00 shifted 109900000 [] 19 wall 2.93 cpu 2.91 wall 1849.54 cpu 1834.36

11:47:20 UTC. 211 min elapsed, 328 min left. -u campaigns/oeis-a211384-divisibility-sequences/hybrid.py 2000 100000 997 2500 2026-12-16T14:10:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 27.2 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\hybrid-113748.txt.

11:48:10 UTC. 212 min elapsed, 327 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.24 percent, 27.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T11:48:10+00:00 independent 205000000 40213 24 229 [] wall 12.10 cpu 12.08 total 626.29 cpu 621.48

11:55:10 UTC. 219 min elapsed, 320 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 27.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T11:55:10+00:00 shifted 129600000 [] 18 wall 3.36 cpu 3.33 wall 2464.44 cpu 2444.50

11:56:51 UTC. 220 min elapsed, 319 min left. -u campaigns/oeis-a211384-divisibility-sequences/hybrid.py 2000 100000 997 2500 2026-12-16T14:10:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 27.3 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\hybrid-113748.txt.

11:58:34 UTC. 222 min elapsed, 317 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 27.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T11:58:34+00:00 independent 210000000 40253 18 118 [] wall 12.24 cpu 12.23 total 1249.80 cpu 1242.28

12:05:33 UTC. 229 min elapsed, 310 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 26.9 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:05:33+00:00 shifted 142500000 [] 15 wall 5.92 cpu 5.88 wall 3087.85 cpu 3064.98

12:06:23 UTC. 230 min elapsed, 309 min left. -u campaigns/oeis-a211384-divisibility-sequences/hybrid.py 2000 100000 997 2500 2026-12-16T14:10:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 26.8 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\hybrid-113748.txt.

12:08:07 UTC. 232 min elapsed, 307 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 26.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:08:07+00:00 independent 214500000 40174 25 229 [] wall 12.97 cpu 12.86 total 1823.10 cpu 1812.09

12:15:08 UTC. 239 min elapsed, 300 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 26.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:15:08+00:00 shifted 152100000 [] 23 wall 6.98 cpu 6.20 wall 3662.81 cpu 3632.89

### 12:15:35 UTC - Odd smooth representatives and a crossed pair (239 min elapsed, 300 min left)

cross_wide.py --pilot matched through 217100000. The prior small-divisor search missed 433380947. Its proper-divisor LCMs have gcd 2 with explicit pair 71,4207582. Also confirmed gcd(A(59^4),A(58))=1 and gcd(lcm(A(29^5),A(67*29^4)),A(1942))=1. Await 225926579 and 2^28. Search using all finished masks through about 217M for odd 97-smooth representatives found caps 29^5,37^5,59^4,73^4 and 1159 survivors. With divisors to 50000 and periods to 72, 7 families and 2 fixed cases needed more than the basic test, including the just resolved fixed case. This is provisional exploration. If at 451853159 the two LCMs are coprime, use a new approach. CRT gives a minimum possible jumped value, compare with a rigorous upper bound from known cofactor lengths up to half the index. Next implement a small independent certificate checker for the 97-smooth reduction, re-evaluate after full run. Background stages continue as logged.

12:15:55 UTC. 239 min elapsed, 300 min left. -u campaigns/oeis-a211384-divisibility-sequences/hybrid.py 2000 100000 997 2500 2026-12-16T14:10:00Z overlap completed 7 of 875 rows. Mask 4, peak sampled 6 percent CPU, 26.4 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\hybrid-113748.txt.

12:17:52 UTC. 241 min elapsed, 298 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 26.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:17:52+00:00 independent 219000000 40254 13 114 [] wall 12.63 cpu 12.53 total 2408.31 cpu 2387.48

### 12:23:29 UTC - A determinant certificate for ruling out small gaps (247 min elapsed, 292 min left)

A jump has Cx=A(n), Dy=A(n-1), where C and D are the adjacent recurrence moduli, or any positive divisors. If Dy<=U, bound Cx-Dy from below via neighbors h/v <= D/C < k/l with vk-hl=1 and lD<=U<(l+v)D. The exact minimum over all possible x,y, y>=0 is kC-lD. In fact a=vx-hy>=1 as vCx>vDy>=hCy, b=ky-lx<=0 because y=la+vb<l+v. Thus Cx-Dy=a(kC-lD)+b(hC-vD)>=kC-lD. Local gpt-oss:20b high crit13 stopped normally. It objected that vC-hD was uncontrolled and b need not be nonpositive. Those objections miss the displayed inequalities. Bracketing by adding the two vectors on the appropriate side terminates by lexicographic descent on (floor(U/D)-l,vD-hC), even for l=0 or equality on the lower side. Scratch Lean proofs succeeded, then added 7 statements to Proof.lean, Verify oeis-a211384 to verify05.txt running on mask 8. Two #check probes had nonexistent names, replaced using actual API. Combined with active masks 3 and 4 total CPU capacity at most 4/16.
For U use A(B)+(n-1-B)M where M bounds moduli in between. Pilot for n=451853159 using provisional bit lengths predicts about 22100 bits for CD. Bounding each modulus with all pair overlaps may give log2 M below 22000. First estimate with only largest overlap and interval pruning leaves about 182299 out of 183M intermediate indices to refine. Need full verification before drawing conclusions.

12:25:33 UTC. 249 min elapsed, 290 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 25.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:25:33+00:00 shifted 161900000 [] 14 wall 6.38 cpu 6.38 wall 4287.33 cpu 4240.45

### 12:25:43 UTC - Lean gap certificate verified and CRT independent run launched (249 min elapsed, 290 min left)

Verify oeis-a211384 returned 0 in 110.43 seconds. Inspected exact seven new statements in verify05.txt. All 87 printed statements have corresponding axiom reports, 85 with propext/Classical.choice/Quot.sound, small_three_blocks only propext, value625 none. lean-audit.md updated, LF SHA256 93909a9c269dfe0421648e88d01c1d358c7cf2d2981083bbbd94e9d8527ddb44. No external computation verifies a finite M in Lean. Testing 21500 bits on 18000 of the highest first estimates left no exceptions. Plan check all via interval pruning plus a second direct segmented or SPF sieve.
The first CRT calculation finished all 875 rows at 12:24. 20480278098 visits, 2771.31 seconds, rounded upper 225734226204037166544166 / 10^24, provisional. Tool issue separate from the result. PowerShell wrapper exited 1 despite terminal summary and 0 stderr, likely missing ExitCode of redirected process. Direct venv hybrid.py 2000 100000 997 2500 2026-12-16T14:10:00Z overlap validated all 875 in resume mode with identical total, exit 0. Cached process handle now and checked return-code retrieval on a sample. track-crt.ps1 -Program certify_density -UntilUtc 2026-12-16T16:55:00Z started 12:24:32, Python PID 13760 mask 4, transcript certify_density-122432.txt. Wait for agreement and aggregate checks.

12:27:39 UTC. 251 min elapsed, 288 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 27.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:27:39+00:00 independent 223500000 40161 21 119 [] wall 13.04 cpu 13.03 total 2995.38 cpu 2964.75

12:34:03 UTC. 257 min elapsed, 282 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

### 12:34:09 UTC - The 71-smooth obstacle clears and the gap is much larger (258 min elapsed, 281 min left)

cross_wide.py --pilot through 226M found gcd 2 also at 451853159. Witness 71,225926579. No growth assumption needed for that exclusion. gap_bound.py 2026-12-16T12:50:00Z --pilot --write computed gap.json via 569566 interval candidates, 329194 exact refinements, SHA256 7e74e7e8bd38c147eec60096705946aa3464f0f9efc756464fd925e19056f736 of their indices, no unresolved cases. 34.37 s, 34.31 CPU s. The determinant lower bound is 580 bits. check_gap.c compiled with the same local clang/GMP flags. check_gap.py 2026-12-16T12:51:00Z --pilot started at 12:33:55 UTC with affinity 8, directly enumerating every interval index. Need cross-check the sparse term in shifted pass. Next find cases with gcd one to demonstrate strength unavailable from the simpler obstruction.
Odd 97-smooth search smooth97.py --export and default matched 646 rows. First 50M masks plus the previous 84821527 obstruction suffice. Seven residual families with first surviving exponents identified. Exploration above 97 found extra cases including two simultaneous free primes at 101. A trial factoring both signs of m*73^k-1 for remote exponent examples ran long on an unnecessary factor and was stopped by PID after checking identity. Switched to certificates for the first actual surviving powers, including factoring (17*73^12-1)/16 into two primes both above the cutoff. High gpt-oss:20b crit14 on the logic reached length with no response. Use adversarial review and separate exact checker.

12:35:19 UTC. 259 min elapsed, 280 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:35:19+00:00 shifted 170900000 [] 10 wall 6.58 cpu 6.56 wall 4873.23 cpu 4820.52

### 12:35:49 UTC - Independent gap confirmation and decision to approach the 83 times 59^4 case (259 min elapsed, 280 min left)

check_gap.py --pilot with deadline 12:51:00Z completed in 45.57 seconds. Its independent segmented pass over 225853158 indices obtained 329194 refinements and exactly the matching digest. Highest estimate among those refined was 18764 at 448708260. This does not cover unrefined cases, so retain 21500 for now.
A concrete new obstruction is n=1005740963=83*59^4. Its predecessor is 2*502870481 with the odd factor prime. To test it and extend the direct screen, pilot stream.py to 503M, regenerating hashed operands on demand from earlier ledgers and the 134.3M packed prefix. This avoids an extra hundred GB on disk. Use a fourth logical CPU only with existing masks 3,4,8, total capacity 25%, memory guard. Target first run by 16:53, independent segmented replay as cores free up and only report completed checked intervals. If timing is poor adjust coverage. Prioritize mathematical follow-up in parallel. 3.75 TB free on C, ~25 GiB available memory. No change to the 60 GiB delta-cache limit.

12:37:30 UTC. 261 min elapsed, 278 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:37:30+00:00 independent 228000000 40293 21 234 [] wall 13.36 cpu 13.06 total 3585.98 cpu 3550.27

### 12:38:10 UTC - Fourth core streaming extension (262 min elapsed, 277 min left)

stream.py bench 5029 2026-12-16T12:44:00Z matched the final previous block, used synthetic seeds only to time blocks 2685 and 5028. Wall 41.18 seconds. Started watch-stream.ps1 -Stage stream -Blocks 5029 -UntilUtc 2026-12-16T16:55:00Z at 12:37:18. PID 3140, mask 8, Python uses only transient memory for regenerated cofactor blocks. First four actual blocks through 268900000 have no jump or extra perfect power at screened indices. Synthetic benchmarks never enter the ledger. Existing workers still 7196/10916 mask 3 and 13760 mask 4. Machine capacity capped at 25 percent, 23.4 GiB reported free. Plan a segmented checker using independent factorization, reverse cofactor order, remainder and separate prime-power screening when slots free. Scope beyond 268.5M is provisional until checks complete.

12:43:35 UTC. 267 min elapsed, 272 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 25.3 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

### 12:44:05 UTC - New uniform growth approach via progressions (268 min elapsed, 271 min left)

New candidate to strengthen growth-rate.md. For a prime k, if t is a prime congruent to 1 modulo k(k-1), then A(t) is coprime to A(k) and A(k-1). The expressions A(kt) and A((k-1)t) are therefore multiples of A(k)A(t) and A(k-1)A(t). Unless their multipliers agree, the increase on this step is at least A(k)A(t), or the final value is already that large times A(k-1). For primes p, 2p<q<=2.1p use an interval of length 64m to cover one such p-step by three overlapping q-steps. The previous incompatible-ratio lemma forces one large increase. Packing floor(p/10) disjoint intervals aims to prove A(50pm)>=floor(p/10)A(p)A(m) uniformly for sufficiently large m, p<=m^alpha. This would give log A(n) >> log n log log n. Consulted Thorner and Zaman, Math Z 306, 54 (2024), doi:10.1007/s00209-023-03414-3, https://arxiv.org/pdf/2108.10878 v2 Thm 1.1 and (1.8) online on Dec 16. Small absolute alpha allows effective existence even with exceptional zeros. Need adversarial review and formal combinatorial step.
auditstream.py bench 2685 5029 2026-12-16T12:53:00Z exited 0 on the last old and first two new blocks. 7.52,7.39,9.25 CPU seconds per 100000 terms using segmented factorization, reverse lcm, alternative remainder and Python power_sieve. Elapsed 87.41 s including seed checks, CPU 42.66 seconds on mask 4 shared with CRT. Plan optimize this before scheduling more than 2000 blocks. smooth97.py export and check_smooth97.py without local replay checked reduction logic with 1154 surviving products, 7 residual families. Exact value check pending.

### 12:45:45 UTC - Stream monitor recovery (269 min elapsed, 270 min left)

At 12:44:39 the watch-stream.ps1 transcript append failed with Add-Content stream not readable during concurrent reads, after block 2772. Separate wrapper I/O failure. Confirmed no lingering primary worker, parsed all 87 complete JSON lines through 277200000 with no event, switched the wrapper to retry writes, and resumed with unchanged deadline at 12:44:51. New transcript stream-124451.txt, PID 17824 same mask 8, through 277600000 by 12:45:31. Monitoring now reads all live transcripts with FileShare.ReadWrite. Fresh gpt-oss:20b high crit15 for the progression-window argument reached length without an answer. Continue with separate adversarial check and Lean.

12:45:48 UTC. 269 min elapsed, 270 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 23.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:45:48+00:00 shifted 180300000 [] 13 wall 6.83 cpu 6.73 wall 5502.31 cpu 5442.78

12:47:35 UTC. 271 min elapsed, 268 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 22.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:47:35+00:00 independent 232500000 40291 22 234 [] wall 13.35 cpu 13.25 total 4191.08 cpu 4148.36

### 12:51:36 UTC - Speed and mathematical controls for the segmented checker (275 min elapsed, 264 min left)

Three lower-prefix and new-block pilots of the segmented replay passed. A first fast screen using GMP single-limb remainders cost 43.28 CPU s, then a bounded dot product of little-endian 32-bit words with powers modulo trial-certified primes cost 41.12 CPU s, little improvement over 42.66 s for Python alone. On the actual prime terms in the 50M block 1835 of 5625 were still passing to Python. Replaced early congruence primes with seven primes ell>30000 for each exponent, using the same exact condition and a proved <2^62 unsigned accumulator. Same comparison now 235 fallbacks and 0.016 s CPU in fallback vs 0.547 s previously. Controls include actual prime powers and 5200 deterministic random values of bit length up to 14426 with seed 74, residue 1 modulo 3. All fallbacks get independent exact checks. Secondary reads the authenticated lower operands and verifies every new primary digest, terminal links and prime/square tests. Plan contiguous 12-block groups. First scratch Lean progression_step passed. A local audit-worker wrapper generation error from a PowerShell regex string substitution was corrected and parsed before use.

12:53:07 UTC. 277 min elapsed, 262 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.5 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

12:54:38 UTC. 278 min elapsed, 261 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 22.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T12:54:38+00:00 stream 288600000 15158 288558169 124 [] [] 91 57 wall 3.83 cpu 3.80 wall 586.72 cpu 584.08

12:56:06 UTC. 280 min elapsed, 259 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 12.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T12:56:06+00:00 shifted 189300000 [] 14 wall 7.13 cpu 7.14 wall 6120.76 cpu 6056.33

12:57:39 UTC. 281 min elapsed, 258 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 21.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T12:57:39+00:00 independent 237000000 40215 10 237 [] wall 13.21 cpu 13.11 total 4795.54 cpu 4747.45

### 12:59:23 UTC - Uniform multiplicative growth, statement and axiom audit (283 min elapsed, 256 min left)

Integrated Verify oeis-a211384 exited 0 after 290.91 seconds on shared affinity 4. Checked the exact progression_step and growth_grid statements plus ProgressionGrid. All 89 printed Lean statements accounted for, 87 standard triples, one propext, one axiom-free. No warnings or placeholders. lean-audit.md LF source hash 7cad0e6a2d24a23afc30e7d53fd6982fe771c0907aa899ac5ab38b859d27f8d2. A scratch rewrite with Nat.succ and a positivity goal needed explicit conversions, no change of claim. progressions.md now contains the complete informal argument that A(n) >= n^(c log log n) for some absolute c>0, using the cited Thorner–Zaman result. Independent self-review after crit15 truncation checked both exceptional-zero cases, choosing alpha before the threshold, the 40,47,50 constants and the entropy loss in the induction. This strengthens growth-rate.md. No unconditional analytic rate in Lean.
First real segmented audit on blocks [2685,2697) under affinity 4 in progress. stream_records.py --pilot confirmed first eight through 269300000. Four main computations continue. No new exceptions under investigation.

13:02:40 UTC. 286 min elapsed, 253 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

### 13:03:12 UTC - A case beyond every proper crossed-divisor test (287 min elapsed, 252 min left)

The first twelve real stream replay blocks [2685,2697) completed normally, wall 250.46 s, CPU 85.36 s including startup while sharing CPU. stream_records.py --pilot linked all 12. check_smooth97.py 2026-12-16T13:15:00Z --pilot independently recovered 644 terms including the single block above 50M, the large even term and the seven initial survivor residue checks. For a larger gap with no common proper term factor, screened conjugate pairs around prime squares using masks. At n=380273043, L(n) and L(n-1) are coprime, yet the interval/determinant bound excludes every gap below 2^1478. See gap.md and gap-coprime.json. An exploration incorrectly assumed a special field for arbitrary prime squares in the shifted ledger. The resulting KeyError was an input lookup error, as that ledger singles out only three specific indices. Instead regenerated block 1901 by alternate arithmetic, matched full digest and sparse term 13789^2. coprime_gap.py --write, no-argument and 2026-12-16T13:11:00Z runs all exited 0.

13:04:59 UTC. 288 min elapsed, 251 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 23.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:04:59+00:00 stream 300700000 15418 300661693 250 [] [] 188 118 wall 6.86 cpu 6.81 wall 1208.22 cpu 1202.61

13:06:01 UTC. 289 min elapsed, 250 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 23 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:06:01+00:00 shifted 197200000 [] 9 wall 8.87 cpu 7.22 wall 6715.73 cpu 6621.45

### 13:06:38 UTC - Memory-only operand prefetch pilot (290 min elapsed, 249 min left)

Implemented optional --prefetch in stream.py. One secondary thread regenerates the next block of immutable lower operands, while the current calculation uses a copy of pointer metadata and pinned buffers. verifycache 5029 2026-12-16T13:15:00Z --prefetch successfully matched all twelve already-recorded actual blocks from 298700001 through 299900000 without appending to the ledger. 121.74 s, 86.73 CPU s on shared affinity 3. Completion banner identifies requested block ceiling, not actual tested endpoint. The existing primary still uses single mask 8. Plan a checkpointed switch to mask 9 only after capacity frees up. Next watch the density worker and aggregate its independent bounds before scheduling segmented coverage from 2697. The odd reduction is in smooth97.md.

13:08:13 UTC. 292 min elapsed, 247 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:08:13+00:00 independent 241100000 40333 18 124 [] wall 14.28 cpu 14.22 total 5429.71 cpu 5312.50

13:12:12 UTC. 296 min elapsed, 243 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 0 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

13:14:35 UTC. 298 min elapsed, 241 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:14:35+00:00 stream 311500000 15745 311420983 250 [] [] 290 172 wall 7.06 cpu 7.03 wall 1783.89 cpu 1776.06

13:15:50 UTC. 299 min elapsed, 240 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:15:50+00:00 shifted 205100000 [] 15 wall 7.48 cpu 7.47 wall 7304.94 cpu 7205.38

13:17:44 UTC. 301 min elapsed, 238 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:17:44+00:00 independent 245100000 40314 17 236 [] wall 14.33 cpu 14.33 total 6000.45 cpu 5879.66

13:21:44 UTC. 305 min elapsed, 234 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 1 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

13:24:24 UTC. 308 min elapsed, 231 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:24:24+00:00 stream 322300000 15965 322227011 254 [] [] 393 226 wall 7.14 cpu 7.09 wall 2372.68 cpu 2362.58

13:25:57 UTC. 309 min elapsed, 230 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:25:57+00:00 shifted 213100000 [] 17 wall 8.17 cpu 8.16 wall 7912.02 cpu 7809.92

13:27:19 UTC. 311 min elapsed, 228 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:27:19+00:00 independent 249100000 40252 9 236 [] wall 14.77 cpu 14.59 total 6575.63 cpu 6451.73

13:31:15 UTC. 315 min elapsed, 224 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 3 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

### 13:34:09 UTC - Assessing the next inference for H3 (318 min elapsed, 221 min left)

The closed prime progression argument adds a lower growth bound only. Rechecked the previous attempt to count occurrences of A(q)=r^j via an upper bound for log A(q). Even with pairwise overlaps one cannot infer sublinear growth just by summing cofactor estimates. The harmonic sum of the primes beyond the first prime divisor still diverges, and deeper inclusion-exclusion would require upper bounds on unintended common factors. Another attempted improvement was grouping q by prime color at p*q. For each member d of the color, q must avoid 0,1 and (if d differs from p) 1/p modulo d. Without a uniform lower bound on the reciprocal mass of a color, this only helps thick classes. No general improvement established. Four jobs still advancing. Direct through 332100000, independent through 251600000 with further 12 checked blocks above 268.5M, shifted through 218800000 at 13:33. Wait for second CRT completion or next resource change before dispatching more replay work.

13:34:19 UTC. 318 min elapsed, 221 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:34:19+00:00 stream 333100000 16219 333099001 138 [] [] 496 280 wall 7.54 cpu 7.48 wall 2967.88 cpu 2955.58

13:36:16 UTC. 320 min elapsed, 219 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:36:16+00:00 shifted 221100000 [] 12 wall 7.66 cpu 7.66 wall 8530.44 cpu 8425.44

13:37:00 UTC. 320 min elapsed, 219 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:37:00+00:00 independent 253100000 40343 17 125 [] wall 14.80 cpu 14.80 total 7156.17 cpu 7027.38

13:40:47 UTC. 324 min elapsed, 215 min left. -u campaigns/oeis-a211384-divisibility-sequences/certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed 10 of 875 rows. Mask 4, peak sampled 6 percent CPU, 24.4 GiB free. Active for oeis-a211384-divisibility-sequences. Transcript .local\a211384-dec16\certify_density-122432.txt.

13:43:56 UTC. 327 min elapsed, 212 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:43:56+00:00 stream 343400000 16486 343349443 257 [] [] 593 331 wall 4.01 cpu 4.00 wall 3544.72 cpu 3530.12

13:46:44 UTC. 330 min elapsed, 209 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:46:44+00:00 independent 257100000 40247 20 125 [] wall 14.90 cpu 14.83 total 7740.21 cpu 7608.36

13:46:48 UTC. 330 min elapsed, 209 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:46:48+00:00 shifted 229100000 [] 18 wall 8.46 cpu 8.14 wall 9162.74 cpu 9054.19

### 13:50:28 UTC - Upper density below 0.225735 (334 min elapsed, 205 min left)

certify_density.py 2000 100000 997 2500 2026-12-16T16:55:00Z overlap completed with exit 0 at 13:49, 875 classes and 18387115 nodes, 5072.56 wall and 4620.81 CPU seconds. aggregate.py --overlap --export, --compare and plain --overlap all exited 0. Exact second upper bound 2310664455995448432479828028313/10236216699840988148072133427200, both ceilings at scale 10^24 are 225734226204037166544166 and 225734226204037166371443. Maximum rounded class difference 350108 units. Updated density.md and problem.md, archive density-200m.csv. Mathematical bound using finite numerical inputs, no Lean claim for this calculation.
Next audit.ps1 -Stage auditstream -First 2697 -Blocks 3730 -Stride 1 -Mask 4 -UntilUtc 2026-12-16T17:04:00Z launched 13:49:13 UTC, worker 7344, transcript auditstream-2697-134913.txt. Primary through 350M, secondary 270.4M. Numeric checks still pending. Plan switch to --prefetch once independent 2685 finishes.

13:53:29 UTC. 337 min elapsed, 202 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T13:53:29+00:00 stream 353300000 16842 353291573 257 [] [] 692 381 wall 7.33 cpu 7.31 wall 4118.39 cpu 4101.80

13:56:22 UTC. 340 min elapsed, 199 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T13:56:22+00:00 independent 261000000 40257 15 242 [] wall 14.35 cpu 14.17 total 8318.60 cpu 8182.17

13:56:35 UTC. 340 min elapsed, 199 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.7 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T13:56:35+00:00 shifted 236300000 [] 19 wall 8.42 cpu 8.42 wall 9749.51 cpu 9636.50

13:59:20 UTC. 343 min elapsed, 196 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.24 percent, 24.9 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T13:59:20+00:00 auditstream 280500000 15008 5174 1 replay 6.64 wall 6.80 cpu 6.80 wall 606.82 cpu 605.23

14:03:57 UTC. 347 min elapsed, 192 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T14:03:57+00:00 stream 363800000 16994 363779329 136 [] [] 807 433 wall 4.21 cpu 4.20 wall 4746.06 cpu 4727.42

14:06:15 UTC. 350 min elapsed, 189 min left. check_wide.py independent 2685 2026-12-16T15:30:00Z. Worker 10916, mask 3, peak sampled CPU 6.25 percent, 24.6 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\independent-113743.txt follows.

    2026-12-16T14:06:15+00:00 independent 265000000 40296 13 238 [] wall 15.19 cpu 14.70 total 8911.23 cpu 8771.58

14:06:37 UTC. 350 min elapsed, 189 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 24.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T14:06:37+00:00 shifted 243500000 [] 15 wall 8.45 cpu 8.39 wall 10351.90 cpu 10236.03

14:08:54 UTC. 352 min elapsed, 187 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.24 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T14:08:54+00:00 auditstream 290800000 15296 5165 0 replay 4.34 wall 4.51 cpu 4.50 wall 1180.66 cpu 1176.86

14:14:03 UTC. 357 min elapsed, 182 min left. stream.py stream 5029 2026-12-16T16:55:00Z. Worker 17824, mask 8, peak sampled CPU 6.24 percent, 25.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-124451.txt follows.

    2026-12-16T14:14:03+00:00 stream 373800000 17076 373764889 137 [] [] 915 483 wall 4.23 cpu 4.23 wall 5351.65 cpu 5331.06

### 14:15:45 UTC - Agreed 268.5 million recurrence and prime screens (359 min elapsed, 180 min left)

Independent replay completed successfully at 14:14:55 UTC, wall 9431.85 seconds, stored wide-extra.csv and wide-gcd-extra.csv via wide_records.py --extra --write. --extra --match and --extra exited 0. New range 100000001..268500000 includes 8872728 primes, 671 prime squares, 67717470 basic mixed H3 indices and 26952 survivors before the power test. None was a composite prime power. Minimum composite gap 16316030857296383443375870147 at 109265209. 215 modulus resets. Unrestricted prime bases now 1500 with thresholds 1475,19,6 at exponents 2,3,4. cross_wide.py --pilot confirms gcd(A(2^28),A(223))=1 with residue 550733 modulo 2510821, so this test at 2^37 continues to fail. Check again on shifted completion. Shifted powers and second H3 check matched through 249.9M. stream_records.py --pilot through 297800000.
At 14:15:16 used the local pause-stream flag for the scheduled primary handoff after block 3750. Guard correctly raised TimeoutError, intentional exit 1. Confirmed complete row, no events, process stopped, removed only that local marker. Resuming with --prefetch on mask 9 (2 cores), shared machine CPU cap 25 percent with 3 and 4.

14:16:39 UTC. 360 min elapsed, 179 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T14:16:39+00:00 shifted 250800000 [] 26 wall 8.26 cpu 8.25 wall 10953.09 cpu 10834.58

14:19:23 UTC. 363 min elapsed, 176 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 25.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T14:19:23+00:00 auditstream 302800000 15470 5062 1 replay 3.21 wall 3.39 cpu 3.39 wall 1809.64 cpu 1804.09

### 14:21:26 UTC - Public leaves and a growing cutoff test (365 min elapsed, 174 min left)

At 14:18 public read-only GETs via Invoke-RestMethod returned the same five leaves at https://wiki.lefttosolve.com/api/frontier/oeis-a211384 and no solution at https://lefttosolve.com/api/problems/oeis-a211384, upstream 9097e2f90e66d2f6244209cb1c07f7120d17ec53. Web access alone was inconclusive for the API. Reconsidered trying to bound the number of powers of one prime via log A(X). The same uncontrolled cofactor overlaps remain. Do not use the lower growth result in this direction.
New plan at H3. Extend seven_fixed_cutoff by sieving primes q for which (q-1)(p*q-1) has no small prime factors above 3. Handle 2 and 3 separately by CRT, giving d|2 and e|12 where A(12)=24. Seek a power cutoff from the lower sieve and Bombieri-Vinogradov with an independently verified source and critique. Check the case p=5 and general p>3, and separate the surviving congruences from actual values. Current logs continue automatically for all three workers.

### 14:24:51 UTC - Dimension two lower sieve and adversarial checks (368 min elapsed, 171 min left)

Source https://ford126.web.illinois.edu/sieve2023.pdf, Ford, Sieve Methods, Spring 2023, section 2 condition (Omega), Thm 3.3(ii) f(2)=7.8 and Thm 3.4 in the maximal pi form, opened Dec 16. The initial web result parser expected an object where the tool returns a string, fixed. Local gpt-oss:20b high critique crit16 had a CUDA shared object initialization error (no mathematical feedback). Checked ollama list and GPU, changed context size to 4096 for fresh crit17 with strengthened claim. It completed on GPU but stopped at 2930 tokens with empty response. A separate self-review checked primitive residue counts, d=1, the factor 72 in the moduli, the squared weight 4^omega(d), and tested the mod 72 conditions for every odd residue and for 2, with direct small values at p=2..31 and q=37..199. No counterexample.
Use n=pq, p<=N^(1/1000), X=N/p, X/2<q<=X, z=N^(1/16). Then 72z^7.8<=X^.49 eventually. Arrange pq-1 has small divisors only dividing 2 for odd p, or 3 when p=2. At 2q ensure q=5 mod8 so A(q) is odd, and 3|2q-1 gives a composite predecessor. Both pass all proper-divisor vs small predecessor gcd tests. For odd p also q-1 has small divisors only dividing 12. Next record the argument and bounds. Possible companion for binary powers via s=1 mod lcm(1..D), prime s, exponent s^2, aiming for cutoff of order sqrt(k) log k. First check the prime-distribution input.

14:24:58 UTC. 368 min elapsed, 171 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.11 percent, 23.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T14:24:58+00:00 stream 387500000 17398 387478711 263 [] [] 139 63 wall 4.43 cpu 4.73 wall 573.49 cpu 799.31

14:26:29 UTC. 370 min elapsed, 169 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 22.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T14:26:29+00:00 shifted 257900000 [] 16 wall 8.84 cpu 8.83 wall 11543.86 cpu 11423.38

### 14:29:14 UTC - Power predecessors via covered residue classes (373 min elapsed, 166 min left)

New companion to growing-cutoff.md. Ford, Green, Konyagin, Maynard and Tao https://arxiv.org/pdf/1412.5029 v3 def. 1 and (1.2),(1.3) and Xylouris https://www.impan.pl/shop/publication/transaction/download/product/83078 introduction on Linnik, opened Dec 16. Use their covering definition and (1.3) directly. The word "coprime" in the second sentence describing Y in Def. 1 appears reversed in the extracted text. CRT and (1.3) are unambiguous. Take u preceding a maximal covered interval, prime s congruent to its inverse modulo the primorial. Then s>x and log s=O(x). No prime 1+j*s through the constructed range. Crit18 gpt-oss:20b high hit length 3230 tokens, no answer. Self-check first for b<=s using prime orders, then strengthened to ALL b via totient and d<s^2. Scratch cover1.lean failed due to a missing divisibility argument in ModEq.dvd_iff. The actual totient proof compiled in that test. cover2.lean adds a Dirichlet version for any fixed multiplier M of s. Next verify the new statements, including an axiom audit on the integrated file.

14:29:58 UTC. 373 min elapsed, 166 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 20.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T14:29:58+00:00 auditstream 315500000 15888 5149 1 replay 6.85 wall 7.03 cpu 7.03 wall 2444.30 cpu 2435.73

### 14:35:17 UTC - Integrated Lean audit now covers 92 statements (379 min elapsed, 160 min left)

Scratch cover2.lean succeeded. Integrated verify07 failed on a missing Finset namespace qualifier outside the scratch imports. Fixed it, then .\lab.cmd Verify oeis-a211384 (verify08.txt, 122.78s) exited 0 with no warnings or sorryAx. The audit parser initially rejected a second propext-only proof, so checked that output and made the precise change. All 89 earlier types matched the previous audit. Inspected the three new statements and their own axiom reports. covered_progression uses propext only, covered_predecessor and proportional_cutoff use propext, Classical.choice and Quot.sound. Total 89 standard triples, two propext only and value625 without axioms. Updated lean-audit.md. LF-normalized Proof.lean SHA-256 e877ee93475fddd4bcac7641ec7114e4d23320a1c7385bc1ba21ecfd541369f4. See power-gaps.md and growing-cutoff.md. The analytic conclusions in these notes are informal.
smooth_stream.py --pilot replayed 312380651=11*73^4, direct and second digests agreed. Its term is 8 mod 72. Thus no factor 3, leaving that row unresolved. The extra 17*73^4 and Q tests await later blocks. Three jobs advancing. Restart sequence after shifted completes is auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z and the offline shifted_records.py --match, cross_wide.py, check_smooth97.py and check_gap.py validations. No submissions.

14:35:16 UTC. 379 min elapsed, 160 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.11 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T14:35:16+00:00 stream 400400000 17772 400318081 266 [] [] 280 127 wall 4.54 cpu 8.31 wall 1191.31 cpu 1621.39

14:36:59 UTC. 380 min elapsed, 159 min left. shifted.py shifted 2685 2026-12-16T16:55:00Z. Worker 7196, mask 3, peak sampled CPU 6.25 percent, 25.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\shifted-111405.txt follows.

    2026-12-16T14:36:59+00:00 shifted 264600000 [] 20 wall 8.15 cpu 8.14 wall 12173.61 cpu 11986.52

14:40:23 UTC. 384 min elapsed, 155 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T14:40:23+00:00 auditstream 327100000 16109 5092 0 replay 6.1 wall 6.23 cpu 6.23 wall 3070.26 cpu 3059.73

### 14:45:38 UTC - Shifted search and both determinant checks complete (389 min elapsed, 150 min left)

shifted finished at 14:42 UTC (12509.13 s). shifted_records.py --match, cross_wide.py and check_smooth97.py 2026-12-16T16:55:00Z all passed. The single unfiltered GMP survey found A(n-1)+1 a perfect power only at 3,6,13,19,33,57,65,97,106,115 in 2..268500000. Exhaustive small enumeration checked all hits. Two H3 checks through 268500000 jointly cover 107409180 basic indices and 46735 survivors before the power test, none satisfying all premises. Verified parity pairs and all 644 term values for the seven residual families. Confirmed 550733 at 2^28 mod A(223). check_gap.py, gap_bound.py and coprime_gap.py with the same UTC limit all passed, 329194 refined modulus indices with matching SHA-256 7e74e7e8bd38c147eec60096705946aa3464f0f9efc756464fd925e19056f736. Both certificates hold including the coprime case with 1479-bit lower bound.
Second upper replay segment launched at 14:42:39 UTC on mask 2. stream_records.py --pilot compared a contiguous prefix through 332600000, 1655 prime bases with every exponent settled. Active work is now stream 5029 --prefetch, auditstream 2697 3730 and 3730 4510. Next run auditstream.py auditstream 4510 5029 2026-12-16T17:04:00Z on mask 4 when the first interval finishes. Per-worker checkpoints continue during this calculation.

14:45:43 UTC. 389 min elapsed, 150 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.35 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T14:45:43+00:00 stream 413100000 17874 413024329 138 [] [] 386 225 wall 4.54 cpu 7.03 wall 1818.06 cpu 2514.05

14:50:46 UTC. 394 min elapsed, 145 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 25 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T14:50:46+00:00 auditstream 338900000 16232 5201 0 replay 5.31 wall 5.42 cpu 5.42 wall 3692.38 cpu 3679.88

14:52:50 UTC. 396 min elapsed, 143 min left. auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z 1. Worker 15716, mask 2, peak sampled CPU 6.25 percent, 25.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-3730-144239.txt follows.

    2026-12-16T14:52:50+00:00 auditstream 381300000 17209 5066 0 replay 8.01 wall 8.19 cpu 8.17 wall 611.24 cpu 576.16

14:55:17 UTC. 399 min elapsed, 140 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.51 percent, 25.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T14:55:17+00:00 stream 424800000 18275 424732837 273 [] [] 473 322 wall 4.70 cpu 9.28 wall 2392.87 cpu 3367.80

15:01:11 UTC. 405 min elapsed, 134 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 24.9 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T15:01:11+00:00 auditstream 350900000 16624 5094 1 replay 5.47 wall 5.59 cpu 5.58 wall 4317.99 cpu 4303.48

15:02:38 UTC. 406 min elapsed, 133 min left. auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z 1. Worker 15716, mask 2, peak sampled CPU 6.25 percent, 25.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-3730-144239.txt follows.

    2026-12-16T15:02:38+00:00 auditstream 389900000 17433 5008 0 replay 7.84 wall 8.05 cpu 8.06 wall 1199.06 cpu 1161.86

15:04:48 UTC. 408 min elapsed, 131 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.54 percent, 25.1 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T15:04:48+00:00 stream 436200000 18410 436167421 270 [] [] 561 417 wall 4.75 cpu 9.44 wall 2962.95 cpu 4214.00

15:10:51 UTC. 414 min elapsed, 125 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 25.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T15:10:51+00:00 auditstream 361700000 16909 5125 0 replay 6.88 wall 7.01 cpu 6.98 wall 4897.61 cpu 4881.17

15:13:06 UTC. 417 min elapsed, 122 min left. auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z 1. Worker 15716, mask 2, peak sampled CPU 6.25 percent, 24.9 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-3730-144239.txt follows.

    2026-12-16T15:13:06+00:00 auditstream 398900000 17705 5068 0 replay 8.43 wall 8.63 cpu 8.59 wall 1827.25 cpu 1787.83

15:14:54 UTC. 418 min elapsed, 121 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.54 percent, 25.4 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T15:14:54+00:00 stream 448200000 18516 448126561 138 [] [] 652 517 wall 4.76 cpu 9.42 wall 3569.44 cpu 5112.94

15:20:38 UTC. 424 min elapsed, 115 min left. auditstream.py auditstream 2697 3730 2026-12-16T17:04:00Z 1. Worker 7344, mask 4, peak sampled CPU 6.25 percent, 25.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-2697-134913.txt follows.

    2026-12-16T15:20:38+00:00 auditstream 372500000 17024 5004 0 replay 5.77 wall 5.90 cpu 5.89 wall 5484.43 cpu 5465.95

15:23:36 UTC. 427 min elapsed, 112 min left. auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z 1. Worker 15716, mask 2, peak sampled CPU 6.25 percent, 24.2 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-3730-144239.txt follows.

    2026-12-16T15:23:36+00:00 auditstream 407200000 17874 5078 1 replay 7.01 wall 7.28 cpu 7.28 wall 2457.51 cpu 2402.78

15:25:08 UTC. 429 min elapsed, 110 min left. stream.py stream 5029 2026-12-16T16:55:00Z --prefetch. Worker 10828, mask 9, peak sampled CPU 9.54 percent, 24.5 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\stream-141524.txt follows.

    2026-12-16T15:25:08+00:00 stream 459800000 18879 459733891 271 [] [] 751 614 wall 4.88 cpu 8.28 wall 4183.42 cpu 5998.05

### 15:25:40 UTC - 405.5M contiguous replay, last interval and binary extension (429 min elapsed, 110 min left)

At 15:21:04 UTC the 2697..3730 replay finished with exit 0 (5511.59s). Launched auditstream.py auditstream 4510 5029 2026-12-16T17:04:00Z on mask 4. At 15:21:12 stream_records.py --pilot passed through 405500000, with 1812 settled prime bases.
A(2^29) needs only the checked 268.5M operand prefix, since 2^29=536870912 and floor(537M/2)=268.5M. Extend the direct search on completion with stream.py stream 5370 2026-12-16T16:55:00Z --prefetch, then the second passes 5029..5250 and 5250..5370 as cores release. Updated the sieve size to include all primes <=23300 and the audit library guard, built auditstream537.dll separately, leaving current processes unchanged. The control auditstream.py bench 5029 5370 passed the three real boundary blocks at 268.5M. stream.py bench 5370 tested the memory layout at the end with a synthetic input, no evidence for any later values. Direct currently through 460M. Next investigate residue class exclusions for the six mixed odd smooth tails. No bounded test can exclude an entire row at 268.5M so the meaningful measure is a bound on surviving exponents.

### 15:29:58 UTC - Mixed exponent density pilot (433 min elapsed, 106 min left)

Generated mixed-orders.csv for e<=500000 with mixed_orders.py and direct exact term gcds. check_mixed_orders.py --table independently verified 26604 progressions and 12408 terms, two small CRT controls, and a combined coefficient <=0.401647 multiplying log X for odd 97-smooth composite unit jumps plus O(1). check_orders.py revalidated the separate 59^k upper density 0.17670047176 and 2^k bound 0.15970769595. The high-effort local critique crit19 reached 2400 tokens without a final answer. Adversarial self-review used divisibility at the starting exponent including equality, unions of duplicate forbidden residues and independence only for primes outside 55440. No claim of randomness. NumPy absent at import, calculation needs only Python integer arithmetic. git diff --check originally identified two trailing spaces in this run's new log lines. Trimmed them, recheck passed with line-ending notices only. Trying e<=1000000 in scratch and a period cutoff of 50000 for a smaller certificate if that improves the bound.

15:30:58 UTC. 434 min elapsed, 105 min left. auditstream.py auditstream 4510 5029 2026-12-16T17:04:00Z 1. Worker 8152, mask 4, peak sampled CPU 6.24 percent, 22.3 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-4510-152108.txt follows.

    2026-12-16T15:30:58+00:00 auditstream 458700000 18879 5057 0 replay 8.8 wall 9.02 cpu 9.00 wall 589.53 cpu 588.39

### 15:33:04 UTC - Odd 97-smooth count with coefficient below 0.4 (437 min elapsed, 102 min left)

The 1000000 search completed in scratch. Imposing an extra period cap of 50000 would worsen the coefficient to 0.411486. Kept the full certificate in mixed-orders.csv with 46456 progressions. check_mixed_orders.py --table exited 0 on all 21609 distinct term values and all modular tests, giving an upper bound 0.395445 log X + O(1) on the original seven families plus 25. See smooth-count.md for full assumptions, upward rounding and a rational logarithm bound. An extra factor from a higher cutoff could still sharpen individual rows. Updated reproduction commands for the 537M verifier. Primary at 467.9M, contiguous replay through 413.9M, other replay 451M..460M. Wait for primary completion, then immediately extend the stream to 5370 blocks on mask 9.

15:33:10 UTC. 437 min elapsed, 102 min left. auditstream.py auditstream 3730 4510 2026-12-16T17:04:00Z 1. Worker 15716, mask 2, peak sampled CPU 6.25 percent, 24.8 GiB free. Active for oeis-a211384-divisibility-sequences. Latest progress from .local\a211384-dec16\auditstream-3730-144239.txt follows.

    2026-12-16T15:33:10+00:00 auditstream 414300000 17987 5073 1 replay 8.33 wall 8.53 cpu 8.42 wall 3030.90 cpu 2952.69

### 2026-12-16 17:54 UTC - Status check after interruption

The nine-hour A211384 run (08:16:04 to 17:16:04 UTC) ended early. The last complete worker records are from about 15:34 UTC. Windows System events 41 and 6008 report an unclean shutdown, followed by boot at 17:52:36 UTC. BugcheckCode was 0. The cause is undetermined. No campaign workers were found and .\lab.cmd AwakeStatus oeis-a211384 reported inactive. The deadline has passed. No jobs restarted.

Reviewed the log, problem, resume file and .local/a211384-dec16 ledgers. The setup Check and Local commands passed. The project Python command stream_records.py --pilot passed and gather(4154,False) confirmed the link to wide-extra.csv across 1469 additional blocks. Both recurrence passes agree through 415400000, with only 10 and 25 giving composite unit jumps, and the checker counts 1830 settled prime bases. This is finite evidence for the conjecture. The direct ledger reaches 470200000 with no further hit. The separate replay of 451000001 to 461700000 does not close the gap. The 537000000 target was not reached.

The audit-3730-4510-1.jsonl file ends with 497 zero bytes after the last complete line. Left it untouched. On a future authorized run, use auditstream.py auditstream 4154 4510 with a new cutoff and stride 1 to create a separate file for the missing interval. Repeat stream_records.py --pilot to check the joined records. No new research, delegation or submission during this status check.

### 2026-12-16 17:56 UTC - Shutdown diagnostics

Read-only follow-up on the interruption. Windows Application Error 1000 and System Application Popup 26 at 14:22:55 UTC show an Ollama llama-server.exe crash and a low virtual memory warning. Workers continued for about 72 minutes. No subsequent resource exhaustion, planned shutdown, thermal shutdown, or hardware error was found near the last worker output. Event 6008 estimates 15:32:58 UTC, earlier than the final worker output at 15:34:43 UTC. Event 41 at the next boot has BugcheckCode and PowerButtonTimestamp zero. No MEMORY.DMP or minidump found. Access to LiveKernelReports was denied. The cause remains unknown. See [Microsoft on Event 41](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/event-id-41-restart). No settings changed or jobs started.

### 2026-12-16 18:13 UTC - Memory safeguards and regression checks

Investigated solver memory use after the interruption. The 500 immutable inputs total 27,357,695,761 bytes. Windows [charges copy-on-write mappings for the whole view](https://learn.microsoft.com/en-us/windows/win32/api/memoryapi/nf-memoryapi-mapviewoffile). Mapping blocks 0, 498 and 499 added 159.50 MiB to process private memory with ACCESS_COPY and 0.32 MiB with mapped_input.py on this machine. The earlier 6 GiB physical-only check could miss commit pressure. The original shutdown cause is still unknown.

Replaced writable input mappings with read-only pinned buffers for native readers. Added memory_guard.py and checks across scan, replay, density and gap workers. Keep 6 GiB of available RAM and 8 GiB of remaining Windows commit plus planned allocations. The launcher now reports both readings with .\lab.cmd Memory, checks Run (except demo) and Verify, streams Solve output and serializes Ask and Benchmark in the Windows session with another 16 GiB of estimated headroom for the model. The request sets keep_alive to zero. These are cooperative checks, without a hard quota or system setting changes.

Local controls used Windows PowerShell and project CPython 3.15.2. setup.cmd Check and Local passed. The first tests/memory.ps1 run failed because the counter mock used the wrong PowerShell scope. Fixed that test and reran successfully, including simulated low RAM and low commit, model deferral and the mocked unload request. A separate process holding the mutex blocked a second request. No actual inference or research delegation. test_memory.py passed all four controls including a simulated block stop preserving a temporary ledger. Worker imports, lab.cmd Run oeis-a211384 (10,000 terms) and git diff --check passed.

CPU-only regression on existing native DLLs and cache. Ran auditstream.py bench 2685 2687 with a four-minute cutoff and affinity mask 1. All three real blocks ending at 268.5M to 268.7M matched, 41.63 s wall and 30.88 s CPU, peak process commit 1182.75 MiB. For direct replay, copied the first stream record into a temporary ledger, set stream.LEDGER to that path and ran stream.main('stream',2688,deadline,pool) with a three-minute cutoff and one prefetch thread, mask 3. Both subsequent rows matched the existing ledger exactly, 25.21 s wall and 25.05 s CPU, peak process commit 1182.87 MiB. Tests were serial and left the real checkpoints unchanged. This verifies the memory changes on sampled blocks only. No new mathematical coverage. For future work, check .\lab.cmd Memory and use the restart interval in the 17:54 UTC entry.
