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

### 2026-12-16 18:18 UTC - Rough remaining effort estimate

Codex, estimate only. Read the earlier runs, [local audit](lean-audit.md), [power transfer](power-transfer.md), [power examples](smooth.md) and latest worker records. Ran .\lab.cmd List, .\setup.cmd Check and .\setup.cmd Local successfully. [OEIS](https://oeis.org/A211384) still states Lowell's conjecture. The [root API](https://lefttosolve.com/api/problems/oeis-a211384) had no solution and the [frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) showed five required cases. GitHub open PR search for the ID found [158955](https://github.com/lefttosolve2/open-math-agents/pull/158955) and [251053](https://github.com/lefttosolve2/open-math-agents/pull/251053). Both matching files are further reductions. No complete proof found in this limited check.

The two main runs used about 19 h 19 min of wall time through the last worker output. Use the 17:54 checkpoint for coverage (415.4M contiguous two-pass, 470.2M direct). To reach 537M takes 668 more direct blocks and 356 + 753 replay blocks, crediting the separate 451M to 461.7M replay. Recent transcript samples in .local/a211384-dec16 (stream-141524, auditstream-3730-144239, auditstream-4510-152108) averaged 5.55 s per direct block and 7.4 to 8.1 s per replay block. Allow roughly 2 to 4 more wall hours with the prior parallelism, cache, memory headroom and no further interruption. This only extends finite evidence.

For the full conjecture, 100+ additional agent-hours is a speculative planning allowance, with no reliable completion time. Even density zero permits infinitely many exceptions. Recommend reassessing after 12 to 24 hours focused on a uniform exclusion, for example whether a gap estimate can rule out jumps at all sufficiently large powers of two without a bounded common-factor witness. No timed session, restart, model delegation, new proof, Lean run or submission. No new mathematical or environment failure. The first web output extraction returned no text, corrected by reading the result directly.

## 2026-12-16 18:40:07 UTC - Thirteen further hours on A211384 (1 min elapsed, 778 min left)

New session started 2026-12-16T18:39:02Z. Duration 13 hours (46800 s), deadline 2026-12-17T07:39:02Z. Codex, local work only with read-only public checks. Awake active PID 6100. Native List, setup Check, Local, ollama list (gpt-oss:20b available), lab Run oeis-a211384 and stream_records.py --pilot passed. Direct 470.2M, contiguous two-pass 415.4M, separate replay through 461.7M starting after 451M. Leave the torn audit ledger untouched. No prior workers or pause markers. 16 logical processors, system sampled at 3%, RAM/commit free 54/61 GiB. RTX 5080 available but no nvcc, CuPy or other Python CUDA stack for sequential GMP recurrence. Use four logical CPUs by inherited affinity (union 15, 25%), single nested threads, read-only mappings and worker memory checks, monitor usage. No shared job quota configured.

Next from project root with project Python under the controls in reproduce.md run stream.py stream 5370 2026-12-16T22:45:00Z --prefetch and auditstream.py auditstream 4154 4510 2026-12-16T22:45:00Z 1 then 4617 5370. First aim for the divisor of 83*59^4-1 and 2^29. Reassess an extension toward 616318177 for the 2^37 case. Also target the uniform obstruction, starting with what controls gaps between consecutive multiples. Negation after confirming 10,25 is a composite n outside those two with every proper divisor term dividing A(n-1)+1.

### 2026-12-16 18:43:32 UTC - Checkpoint recovery and next decisive range (4 min elapsed, 775 min left)

Direct loading of the temporary PowerShell wrapper failed under the default policy before any work. Restarted via powershell.exe -NoProfile -ExecutionPolicy Bypass -Command with .local/a211384-dec16/dec17.ps1, no global settings changed. Direct and independent workers on masks 3 and 4 validated operands. Through 472.8M direct and 417.3M replay by 18:43, commit remaining 57 GiB and RAM 24.9. CPU sample over 85s below 17% combined.

Read-only source refresh 18:41 UTC. [OEIS](https://oeis.org/A211384/internal) revision 29 via search still gives Lowell's conjecture. Direct web open of OEIS and Wiki endpoints failed, but the [root](https://lefttosolve.com/api/problems/oeis-a211384) and [frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) GETs via PowerShell had no solution, seven steps unsolved and the five prior leaves. Root and five leaf failure feeds empty. Same open GitHub PRs 251053 and 158955, last statement commit fe287b8c0acfb46a4d5ae8af5e28d5ca994b1fe3. No change to known status. Considered counting same-color semiprimes via a sieve at the least prime. The extra factor exp(-sum 1/q) over smaller same-color primes need not help sparsely represented colors. No improvement proved.
Next aim for 715M to test 29^6, 616318177, 23*73^4 and especially 59^5=714924299. If gcd(A(59^5),3756)>1, all remaining powers of 59 are excluded by power_family. If 3 divides A(59^5), all odd multiples are excluded. To get there without writing a large new table, design a double calculation sharing only authenticated lower operands in memory. If speed permits extend toward 83*59^4 and 2^30. Pilot by reconstructing already checked blocks. The current two processes continue separately.

### 2026-12-16 18:50:08 UTC - Paired calculation pilot and a candidate inequality for the open cases (11 min elapsed, 768 min left)

Built wide1074.dll with -DDIRECT_LIMBS and auditstream1074.dll with standard byte conversion via local Lean 4.36.0 clang -O3 -ffreestanding. Both use the local GMP archive. The pilot python twin.py pilot 4155 4161 2026-12-16T18:56:00Z passed against the direct ledger and the independent segmented calculation, including two squares (94.82 wall, 92.48 CPU seconds, mask 8). The four processes for these tests used masks 3,4,8 with aggregate CPU sampled at 393/1600. Ram and commit remained above 23/54 GiB. Prior direct at 481.6M, replay 423.1M, new upper replay auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1 now on mask 8. The next uncovered segment is 5120 5370, use mask 4 once 4510 is complete. Recheck with stream_records.py --pilot and eventually --write, --match. New twin_records.py imports succeeded. No prospective coverage claimed.

New proof candidate extending deficit.md. Write D(X) for the number of coprime adjacent pairs up to X divided by X. For each k>=1, aim for D(X) times the sum of 1/n over n<=X with Omega(n)>k and omega(A(n))<=k bounded by C_k (1+log log X)^(k-1), where Omega counts with multiplicity. At k=1 this concerns every composite prime-power term, hence every possible H3 violation. Assign one prime factor to each prime-index term. For colors with mass sum(1/p)>=2, union over the 2 choices of side avoided, then use the elementary sieve on the union of their primes. Light-color same-side collisions are bounded by a second moment on crossed pairs as in deficit.md. The heavy and light estimates can be applied separately according to whether a heavy color appears among the at most k used ones. Review before accepting. Also seek a constant-sharp asymptotic version by CRT.

2026-12-16 18:50:29 UTC. 11 min elapsed, 768 min left. auditstream.py auditstream 4154 4510 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.34 percent, available RAM and commit GiB / readiness 23.67/55.13/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-replay-184051.txt

    2026-12-16T18:50:29+00:00 auditstream 423700000 18269 4991 0 replay 11.49 wall 11.69 cpu 11.67 wall 578.39 cpu 576.75

2026-12-16 18:50:57 UTC. 11 min elapsed, 768 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 23.9/54.8/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T18:50:57+00:00 stream 483200000 19353 483121097 277 [] [] 118 109 wall 4.89 cpu 8.98 wall 619.25 cpu 953.72

2026-12-16 18:56:41 UTC. 17 min elapsed, 762 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 23.14/54.76/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T18:56:41+00:00 auditstream 468400000 19011 5064 0 replay 8.31 wall 8.50 cpu 8.47 wall 589.02 cpu 587.36

2026-12-16 19:00:06 UTC. 21 min elapsed, 758 min left. auditstream.py auditstream 4154 4510 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.34 percent, available RAM and commit GiB / readiness 13.2/41.24/True/False. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-replay-184051.txt

    2026-12-16T19:00:06+00:00 auditstream 430900000 18337 5066 0 replay 11.54 wall 11.76 cpu 11.73 wall 1154.88 cpu 1151.11

2026-12-16 19:01:10 UTC. 22 min elapsed, 757 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 21/49.04/True/False. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T19:01:10+00:00 stream 494600000 19782 494528563 280 [] [] 218 204 wall 10.80 cpu 8.61 wall 1231.95 cpu 1813.94

### 2026-12-16 19:01:58 UTC - Two formal implications and their scope (22 min elapsed, 757 min left)

The native demo verification exited 0 with the ordinary three axioms. Scratch inputs under .local/a211384-dec16. transfer01 failed on the case n=1 of a local indicator and exploratory names. transfer02 rewrote the wrong sum in the CRT argument. transfer03 passed after specifying the function. transfer04 needed implicit sum_union_inter and Prime.primeFactors. transfer05 and 06 passed. Integrated into Proof.lean. The command .\lab.cmd Verify oeis-a211384 exited 0 after 127.53 seconds on mask 3, Lean 4.36.0. verify09.txt has 94 matching #print declarations and axiom reports, the prior 92 identical to verify08 and no new warnings, axioms or placeholders. Inspected both exact new statements over the real sequence. Lowell.harmonic_transfer and Lowell.jumps_zero_of_divergent_mixed use only propext, Classical.choice and Quot.sound. Updated lean-audit.md. Local formal verification covers (2) in harmonic.md and the density limit from unbounded finite reciprocal sums over mixed indices with prime-power values. It does not establish the premise. The argument with varying orderings and the finite X refinement still need adversarial review. Defer local model until the recurrence workload permits a serialized request. RAM low sample during compile 13.2 GiB, commit headroom 41.24, no guard trip.

Next validate the counts with small CRT controls, then use stream_records.py --pilot when the gap closes. Current replay 431.9M, separate replay 471.7M, primary 494.7M at 19:01 UTC. After gap replay worker exits start auditstream.py auditstream 5120 5370 2026-12-16T22:45:00Z 1 on mask 4. Check prior jobs before resumption.

2026-12-16 19:07:19 UTC. 28 min elapsed, 751 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 22.88/54.36/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:07:19+00:00 auditstream 475900000 19011 5056 0 replay 11.84 wall 12.05 cpu 12.00 wall 1226.51 cpu 1222.38

### 2026-12-16 19:07:26 UTC - Short interval estimate and independent controls (28 min elapsed, 751 min left)

check_harmonic.py passed with all 203 partitions of the first six primes, each counted through a complete period 30030. Also rechecked jumps to 10000, 720 actual term-factor orderings (mass 1/40), 24 artificial orderings (941/1280) and, after adding the sign test, all 64 subsets for the exact combined weight. stream_records.py --pilot interrupted by Select-Object -First returned -1. Capturing the entire output before selecting returned 0 through 435.5M, 1859 settled prime bases. At 19:07 the primary was at 501.8M, gap replay 436.2M and upper replay 475.8M. No resource issues detected.

The finite-X plan now uses a single upper sieve for the initial sign pattern, stopped when the product crosses X^(1/8). See [interval-sieve.md](interval-sieve.md). It also treats weights increasing by a bounded factor per coordinate in initial intervals. The CRT model mean of the factor-loss weight for both sides together is exactly one because b>0 fair signs in each class agree with probability 2^(1-b). Proposed bounds include O(2^(-h)) for combined loss h, a uniform factorial bound for few factors in any interval, and the finite-X reciprocal bound. Related literature [Henriot, Theorem 1](https://arxiv.org/pdf/1102.1643) on Nair and Tenenbaum's results, checked 19:04 UTC, has a fixed-prime-divisor restriction for direct use with n(n-1). No appeal to it in the proof. Still pending adversarial review. Next inspect A(502870481) on completion of block 5029, then await independent coverage.

2026-12-16 19:09:46 UTC. 30 min elapsed, 749 min left. auditstream.py auditstream 4154 4510 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.34 percent, available RAM and commit GiB / readiness 24.11/54.99/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-replay-184051.txt

    2026-12-16T19:09:46+00:00 auditstream 438100000 18422 5028 1 replay 12.01 wall 12.21 cpu 12.14 wall 1735.06 cpu 1729.22

### 2026-12-16 19:10:24 UTC - First divisor test at 83 times 59^4, three congruences instead of two (31 min elapsed, 748 min left)

Provisional direct A(Q), Q=502870481, 19800 bits. Using the hash-checked A(59^4), A(83*59^3) values gives C=L(n) of 6558 bits at n=83*59^4=1005740963. D=L(n-1)=3A(Q) has 19801 bits. gcd(C,D)=1, already the first possible CRT jump has 26359 bits. A common factor is impossible even with all proper divisors if these values stand. The replay must still reach Q. Checked bit-length upper bounds near n with SymPy factorint for offsets 1..100049, exploratory only.

New test using F=L(n-3), n-3=2^5*5*7*897983. Let u,v,w be terms at n,n-1,n-3 and seek v<=U and v-w<=H via interval_moduli. Find positive integers a,h,s with aDF-hCD congruent to s modulo CF. Then aDF(u-v)+hCD(v-w)+sv is a positive multiple of CDF. If aDF G+hCD H+sU < CDF, the gap exceeds G. Plan to generate h by continued fractions for CD/F and reduce a modulo C via a second approximation. Test with H=2^19805 then refine the global exponent U. If successful this certificate needs only terms through 502.9M. Current masks 3,4,8 cover 505.6M direct, 438.4M replay and separate replay to 477.9M.

2026-12-16 19:11:16 UTC. 32 min elapsed, 747 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 22.35/53.22/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T19:11:16+00:00 stream 506900000 19800 506822509 282 [] [] 332 307 wall 4.83 cpu 4.81 wall 1838.26 cpu 2736.16

### 2026-12-16 19:17:55 UTC - A 1582-bit lower-bound candidate at 1005740963 (38 min elapsed, 741 min left)

triple.py --pilot with a UTC cutoff used a digest reconstruction of A(201148192) and A(143677280), the earlier short terms, and A(Q)-1 for the remaining large cofactor at n-3. F is 25110 bits. Local modulus bound at n-2 has exponent 19803. At U=2^32000 and above the first approximation failed. Exponents 31500,31000,30500,30000 produced lower bounds of 80,329,581,830 bits. The cached pilot at U=2^28500 and H=2^19805 gave a 1582-bit bound. This needs every modulus on (502900000,1005740962] bounded by 2^28470. First test with triple_sieve.py on the last 35 blocks using 30970 refined 42707 indices and passed. New DLL check_gap1006.dll built from extended check_gap.c. Full provisional segmented test triple_sieve.py 2026-12-16T20:20:00Z 28470 --provisional now through 860100000 (1064786 refinements). Independent method triple_support.py ready. No numerical proof yet.

Local scratch Lean trilemma1 failed on unnecessary dsimp and the direction of the divisibility equivalence, trilemma2 still used the equivalence backwards. trilemma3 passed both base and derived implications with the three usual axioms. Added to Proof.lean pending integrated verification. Next launch replay 5120..5370 on mask 4 when 4154..4510 releases (443.8M now), and triple_support.py 2026-12-16T21:15:00Z 28470 --provisional on mask 3 after the C pass. With archived stream, repeat both global checks without --provisional and export via triple.py <UTC> --write, audit via check_triple.py <UTC>. See resume.md and the monitor entries. Resources within limits.

2026-12-16 19:17:55 UTC. 38 min elapsed, 741 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 23.89/54.7/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:17:55+00:00 auditstream 483300000 19353 4992 0 replay 9.43 wall 9.68 cpu 9.66 wall 1863.41 cpu 1857.39

2026-12-16 19:19:30 UTC. 40 min elapsed, 739 min left. auditstream.py auditstream 4154 4510 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.34 percent, available RAM and commit GiB / readiness 23.31/54.19/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-replay-184051.txt

    2026-12-16T19:19:30+00:00 auditstream 445300000 18482 4958 1 replay 12.06 wall 12.28 cpu 12.27 wall 2319.48 cpu 2311.77

2026-12-16 19:21:33 UTC. 42 min elapsed, 737 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 23.59/54.22/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T19:21:33+00:00 stream 516100000 20012 516062089 153 [] [] 423 384 wall 5.27 cpu 5.25 wall 2454.86 cpu 3489.11

2026-12-16 19:23:32 UTC. 44 min elapsed, 735 min left. triple_sieve.py 2026-12-16T20:20:00Z 28470 --provisional. Mask 3, peak sampled CPU 6.39 percent, available RAM and commit GiB / readiness 24.09/54.68/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-allmod-191316.txt

    2026-12-16T19:23:32+00:00 990100000 4652786 27460 wall 615.51 cpu 459.56

### 2026-12-16 19:28:01 UTC - Interrupted interval closed, first global bound complete (48 min elapsed, 731 min left)

The full provisional segmented calculation finished at 19:24:36, 679.57 s wall, 508.62 CPU, 5029 blocks covering 502840962 moduli. Rechecked 5431786 cases exactly for cofactor intersections, peak 27536, none reaching 28470. Digest 769d0a6d6ebf9ce71f9e40ba336ece0f622e5898d0003f9018fdec8cc381dbab. The second calculation (triple_support.py 2026-12-16T21:15:00Z 28470 --provisional) is running on mask 3, through 766.9M. Compared both ledgers through block 7643, matched 252991 refined indices via per-block counts and hashes. [Derivation](three-moduli.md). The full bound still depends on the provisional bit lengths and the independent checks.

At 19:27:15 the 4154..4510 replay exited 0 (2783.96 s wall, 2774.53 CPU). The new ledger closes the torn-file gap. stream_records.py --pilot matched all contiguous data through 489800000 with 1952 settled prime bases. The last replay auditstream.py auditstream 5120 5370 2026-12-16T22:45:00Z 1 has started on mask 4 and confirmed its input prefix after 18.95s. Remaining active jobs are direct, upper replay, final replay and triple_support. All share the same four logical processors. Next after the direct job finishes, run lab Verify oeis-a211384 on those cores, audit the new statements and check the 2^29 residue. Archive when the replay reaches 537M.

2026-12-16 19:28:20 UTC. 49 min elapsed, 730 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 24.02/54.71/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:28:20+00:00 auditstream 490500000 19615 4982 1 replay 9.6 wall 9.81 cpu 9.80 wall 2487.53 cpu 2479.69

2026-12-16 19:31:50 UTC. 52 min elapsed, 727 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 23.11/53.8/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T19:31:50+00:00 stream 525000000 20141 524968573 285 [] [] 506 457 wall 9.02 cpu 13.05 wall 3072.06 cpu 4241.16

2026-12-16 19:34:35 UTC. 55 min elapsed, 724 min left. triple_support.py 2026-12-16T21:15:00Z 28470 --provisional. Mask 3, peak sampled CPU 6.28 percent, available RAM and commit GiB / readiness 23.18/53.89/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-support-192451.txt

    2026-12-16T19:34:35+00:00 914900000 125660 2158657 28469 wall 583.39 cpu 448.20

2026-12-16 19:37:13 UTC. 58 min elapsed, 721 min left. auditstream.py auditstream 5120 5370 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.38 percent, available RAM and commit GiB / readiness 23.5/54.22/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-final537-192725.txt

    2026-12-16T19:37:13+00:00 auditstream 518200000 20077 4970 0 replay 8.56 wall 8.84 cpu 8.84 wall 587.59 cpu 586.55

2026-12-16 19:38:44 UTC. 59 min elapsed, 720 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 22.63/53.34/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:38:44+00:00 auditstream 497500000 19800 4983 1 replay 12.32 wall 12.55 cpu 12.52 wall 3111.69 cpu 3101.92

2026-12-16 19:42:09 UTC. 63 min elapsed, 716 min left. stream.py stream 5370 2026-12-16T22:45:00Z --prefetch. Mask 3, peak sampled CPU 10.02 percent, available RAM and commit GiB / readiness 23.28/54/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-direct-184038.txt

    2026-12-16T19:42:09+00:00 stream 533800000 20185 533748923 282 [] [] 593 531 wall 8.57 cpu 9.22 wall 3690.93 cpu 4997.36

2026-12-16 19:44:26 UTC. 65 min elapsed, 714 min left. triple_support.py 2026-12-16T21:15:00Z 28470 --provisional. Mask 3, peak sampled CPU 6.28 percent, available RAM and commit GiB / readiness 23.3/54.04/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-support-192451.txt

    Done 5029 blocks, refined 5431786 peak 28469 blocks exceeding target 0

2026-12-16 19:46:52 UTC. 67 min elapsed, 712 min left. auditstream.py auditstream 5120 5370 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.38 percent, available RAM and commit GiB / readiness 24.05/51.69/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-final537-192725.txt

    2026-12-16T19:46:52+00:00 auditstream 524500000 20141 5117 1 replay 13.15 wall 13.38 cpu 13.34 wall 1166.84 cpu 1163.89

### 2026-12-16 19:48:35 UTC - Independent interval agreement and three-modulus theorem (69 min elapsed, 710 min left)

The second global calculation finished with 5029 blocks, peak 28469 after early stops, 5431786 refinements, zero failures at target 28470 and the same 769d0a6d... digest. Explicitly matched i, bits, goal, count and sha256 through block 10057. The direct pass reached 537000000 after 3904 wall seconds and 5253.56 CPU. stream_records.py --pilot matched both passes through 502900000 including Q, smallest increment in this extension at 274664329. The primary gives A(2^29) mod A(223) = 420837, coprime to 2510821. Replay for that index pending.

Native .\lab.cmd Verify oeis-a211384 exited 0 in 118.89s with Lean 4.36.0, affinity 3. Compared verify10.txt to verify09.txt, same 94 earlier theorem types and axiom reports, 96 total, no errors, warnings or placeholders. Inspected exact types and axiom reports of Lowell.three_moduli_gap and Lowell.certified_triple (only propext, Classical.choice and Quot.sound) and updated [lean-audit.md](lean-audit.md). Lean-verified implications. Numerical data outside Lean. Current replays at 503.9M and 525.4M, masks 8 and 4. Next check the smooth pilots, then archive via stream_records.py --write, --match and no arguments when both replays finish. Verify triple.py against those data. Added three predecessor readouts at the new smooth example to twin.py and twin_records.py before running the extended paired calculation.

2026-12-16 19:49:10 UTC. 70 min elapsed, 709 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 24.49/55.65/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:49:10+00:00 auditstream 504500000 19800 4951 0 replay 9.8 wall 10.04 cpu 10.03 wall 3737.50 cpu 3726.05

### 2026-12-16 19:53:35 UTC - Smooth pilot and an exponent obstruction at 5q (74 min elapsed, 705 min left)

smooth_stream.py 2026-12-16T20:10:00Z --pilot exited 0. Both methods cover the three extra terms. A(11*73^4) mod 72 = 8, coprime with A(2). A(17*73^4) mod 72 = 65, coprime with A(16). Gcd at Q with both divisors, also with the combined test using 3A(Q), is 1. The six tails besides 83*59^4 thus still have initial obstructions at 537M. The scratch transcript filter for *twin*.txt found no separate file since the earlier pilot printed to the shell. No mathematical failure.

New exponent argument. At a jump q with A(q)=r^j and a cofactor m with A(m)=r^i, A(m(q-1)) is divisible by r^i(r^j-1). This forces A(mq)>=r^(i+j), with equality forcing the exact earlier multiple. Tested A(kq) over prime q in the first 150000 terms. For k=2 equality A(2q)=3A(q) only at 3,5,7. For k=3,5,7,11,13,17,19,23 with k<q no A(kq)<=A(k)A(q) there. A general lower bound beyond the product remains uncertain. For k=5, q prime >=5 and s=A(q), the value 7s is impossible. Under equality A(5q-5)>=7(s-1) using coprimality of 7 with s-1 when 7 divides s. At even indices 5q-5,5q-3,5q-1 the half-index is at least 2q, so its term is at least 3s. Each even term under 7s must equal twice the half-index term and hence is divisible by 6. Three such terms cannot fit. Need the 7-divisibility hypothesis in this argument. Next formalize that precise claim and general product bound. For k=7 a ratio of three is possible and this reasoning alone stalls. No conclusion on higher exponents. Continue replay then check and archive as above.

2026-12-16 19:56:30 UTC. 77 min elapsed, 702 min left. auditstream.py auditstream 5120 5370 2026-12-16T22:45:00Z 1. Mask 4, peak sampled CPU 6.38 percent, available RAM and commit GiB / readiness 22.27/50.2/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-final537-192725.txt

    2026-12-16T19:56:30+00:00 auditstream 530800000 20185 4954 1 replay 8.61 wall 8.84 cpu 8.83 wall 1744.57 cpu 1740.05

### 2026-12-16 19:58:46 UTC - Five exponent and a larger family of scales (79 min elapsed, 700 min left)

Scratch five01 used a pair pattern on a remainder equation, giving a Lean error, corrected by removing that step. five02 and five03 passed. Native .\lab.cmd Verify oeis-a211384 exited 0 after 83.80 seconds with Lean 4.36.0 on mask 3. In verify11.txt the 96 earlier types and axiom prints match verify10.txt, no warnings or placeholders. Inspected Lowell.product_at_jump, power_product, five_growth, five_exponent, five_cofactor. These five are Lean-verified, only propext, Classical.choice and Quot.sound. See [101 declarations](lean-audit.md). The argument actually needs just the last two interior even terms, after pinning the lower endpoint. In particular if A(q)=7^j and A(5q)=7^t for prime q>=5 then t>=j+2 without a jump premise. This excludes one exponent, not the full 5q branch.

Proposed next bound A(5n)>=18A(n) for every sufficiently large n. Reuse small_mesh and scaled_ratio from [acceleration.md](acceleration.md). Compare a factor of 4 directly, forcing a multiple of 6, and by two doublings, forcing a multiple of 9. For numerical n>=200000000 apply [Dusart, Proposition 6.8](https://arxiv.org/pdf/1002.0442#page=8), checked 19:57 UTC, to u>=n, prime between u and u+u/8220. (Only x>3.8 million needed from the proof.) This will also handle exponent increase 1 at 7q. Current replays 510.8M and 532.1M. Next archive and check on completion. No interruption or model work in this interval.

2026-12-16 19:59:39 UTC. 80 min elapsed, 699 min left. auditstream.py auditstream 4617 5120 2026-12-16T22:45:00Z 1. Mask 8, peak sampled CPU 6.27 percent, available RAM and commit GiB / readiness 25.21/53.66/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-upper-184652.txt

    2026-12-16T19:59:39+00:00 auditstream 511500000 19883 4970 0 replay 9.34 wall 9.56 cpu 9.56 wall 4366.99 cpu 4353.42

### 2026-12-16 20:03:22 UTC - Eighteen-fold growth from the two routes to a quadruple index (84 min elapsed, 695 min left)

Scale01 scratch mistakenly rewrote the outer coefficient 18 via succ_mul. Scale02 had an insufficiently specific product rewrite in the eventual version. Scale03 passed. Native .\lab.cmd Verify oeis-a211384 exited 0 after 83.40 seconds, mask 3, Lean 4.36.0. verify12.txt matched the earlier 101 types and axiom prints, 104 total, no warnings or placeholders. Confirmed the exact types of Lowell.four_scale, growth_eighteen and finite_eighteen with only propext, Classical.choice and Quot.sound. See [product.md](product.md), [audit](lean-audit.md). The unconditional eventual inequality A(5n)>=18A(n) is Lean-verified. The explicit n>=200000000 form needs a prime gap hypothesis, discharged informally via Dusart. The 7q exponent application also uses the earlier finite prime screen. This does not settle either tail of higher exponents.

The replay up to block 5120 finished after 4411.67 s wall and 4397.39 CPU. stream_records.py --pilot confirmed the combined prefix through 533.4M. Final replay at 535.7M at 20:03. Next archive per the preceding entry, run the three-modulus checks and fresh, serialized high-effort gpt-oss:20b criticisms after other heavy jobs finish. ollama list confirms the model. The local runner is separate from the launcher's affinity mask, so monitor consumption with no other research workers.

### 2026-12-16 20:05:51 UTC - Two exact passes through 537 million (86 min elapsed, 693 min left)

The final replay exited 0 at 20:04:23 after 2215.50 s wall and 2209.36 CPU. Project Python stream_records.py --write, --match and no arguments all exited 0. [stream.csv](stream.csv) has 2685 new paired blocks and [stream-gcd.csv](stream-gcd.csv) has 720 prime powers. In 268500001..537000000 checked 13564937 primes, 686 prime squares, 222 modulus resets, 593741600766 bytes of recurrence data hashed per pass. No new composite unit jump or perfect power at a screened position. The extension's least composite increment 405638556981473402808101658161322106 first occurred at 274664329. A(537000000) has 20185 bits. The settled bases now total 2027, with first gcd witnesses at exponents 2,3,4 for 1996,25,6 respective bases. This is finite evidence combined with the earlier all-exponent implication, not a Lean evaluation to this bound.

The full triple_sieve.py 2026-12-16T21:00:00Z 28470 --check and triple_support.py 2026-12-16T21:00:00Z 28470 agreed including archived bit lengths and digest. First triple.py export stopped on a missing sha256 import after calculating coefficients. Fixed the import and repeated export successfully. check_triple.py and smooth_stream.py are now running sequentially with the same cutoff, followed by serialized local critiques. After that use python twin.py extend 5370 10740 2026-12-17T07:23:00Z with mask 15, cutoff and checkpoint controls.

### 2026-12-16 20:09:33 UTC - Certificate checked and paired extension ready (90 min elapsed, 689 min left)

The archival run finished cleanly. check_triple.py 2026-12-16T21:00:00Z independently reconstructed the moduli, rechecked both signatures, and obtained exponent 19803. The separate no-argument run checked [triple.json](triple.json). Numerical certificate for gap greater than 2^1581 at 1005740963 using only terms through 502900000. smooth_stream.py with that cutoff confirmed all three earlier results. No new common factor at 11*73^4, 17*73^4 or Q against their respective tests.

Reviewer limitation. Fresh local .\lab.cmd Ask -Effort high -Prompt requests with gpt-oss:20b on the triple argument, weighted reciprocal bound, interval comparison and the 5q counting step each returned No completed response, no reason or usable text. No inference from this. The queries were serialized with no other research jobs, memory above 54/60 GiB between requests, RTX 5080 utilization up to 94 percent. The external Ollama processes were outside the mask, sampled process-name CPU deltas up to 0.26 percent of the machine over 3s windows do not establish a hard quota. Model unloaded. No more calls on those claims. Use an independent adversarial self-review in addition to the formal proofs and arithmetic checks.

Next experiment tests additional prime-power witnesses, especially 59^5, plus the 2^37 obstruction and consecutive terms around the three-modulus example. No other math workers. From the root use powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "& '.local/a211384-dec16/dec17.ps1' 15 twin.py twin @('extend','5370','10740','2026-12-17T07:23:00Z')". This calls project Python on twin.py with the four-logical-processor mask 15 (25 percent) shared by all subsequent commands. Results resume from complete matched lines. Use twin_records.py --pilot, then --write N, --match N for an archived endpoint N in 100000-term blocks. If interrupted, check for a partial last record before resuming and leave original data untouched. See [resume.md](resume.md).

### 2026-12-16 20:11:45 UTC - Independent review and first paired blocks (92 min elapsed, 687 min left)

The twin command in the previous entry started at 20:09:38. Prefix ready in 21.08s. The first nine paired blocks passed twin_records.py --pilot, 537900000 terms in total and one additional settled prime base. Both Python processes inherit mask 15. No other research workers. Edited [reproduce.md](reproduce.md) with library builds and checkpoint methods.

Adversarial self-review after failed local reviewer. For the triple calculation the global sum includes n-1-b increments, the earlier term costs one more upper bound, and the short interval has exactly two increments. Every product on the signed right is divisible by CDF without pairwise coprimality. At the left the positive k term handles possible zeros in other coefficients. The complete C enumeration is sufficient even if the alternate support pruning is loose. Checked the 5q boundary q=5, strictness of both endpoints, the necessity of the gcd hypothesis, and that the extra prime assumption for finite_eighteen is right-inclusive and follows for log m>19. In the harmonic argument the period can be fixed for every ordering before averaging, and the left side is multiplied by the reciprocal weight before passing to expectations, so averaging a reciprocal is not needed. For [interval-sieve.md](interval-sieve.md) the impossible blank at 2 is handled separately, the odd local factors have positive blank mass, errors in the centered square are bounded by the number of pairs times a full period, and conditioning removes each inserted factor without altering F. The grouped stops are disjoint prefix events, the later-blanks subevent supplies a lower bound for model mass, and z reaches every crossing in its group. For (3) the mass of prime-power repeats is <=1, large colors cost at most a fixed polynomial in their number times 2^(-number), and for small colors only one distinguished repeat needs to be paid. No gap found in that review. Keep the asymptotic claims and extensions informal. Next milestone 29^6 at 594823321 for the persistent 67*29^k family. Evaluate new residues via twin_records.py --pilot then check the cofactor in 2^37-1 as it becomes available.

2026-12-16 20:20:13 UTC. 101 min elapsed, 678 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 14.72 percent, available RAM and commit GiB / readiness 24.84/56.23/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T20:20:13+00:00 extend 548900000 20364 284 [] [] wall 635.19 cpu 1433.83

2026-12-16 20:30:30 UTC. 111 min elapsed, 668 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.02 percent, available RAM and commit GiB / readiness 24.79/56.16/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T20:30:30+00:00 extend 560700000 20837 150 [[23677, 2, 8]] [] wall 1251.49 cpu 2861.03

2026-12-16 20:40:41 UTC. 121 min elapsed, 658 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.02 percent, available RAM and commit GiB / readiness 24.71/56.11/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T20:40:41+00:00 extend 572300000 20922 284 [] [] wall 1862.38 cpu 4283.81

2026-12-16 20:50:40 UTC. 131 min elapsed, 648 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.02 percent, available RAM and commit GiB / readiness 24.91/56.3/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T20:50:40+00:00 extend 583500000 21278 286 [] [] wall 2461.49 cpu 5673.73

2026-12-16 21:00:39 UTC. 141 min elapsed, 638 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.02 percent, available RAM and commit GiB / readiness 24.95/56.35/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T21:00:39+00:00 extend 594500000 21395 292 [] [] wall 3061.18 cpu 7064.91

### 2026-12-16 21:04:25 UTC - One infinite odd smooth family eliminated (145 min elapsed, 634 min left)

twin_records.py --pilot passed to 595900000, 2120 settled prime bases. The new pair at 29^6=594823321 is decisive. Block ending 594900000 has digest 7ff6bd4dc8bba7b9eec5438ee2344fde86a289fdc0ab440e0a9e0216a6a37b9d. The 21395-bit term has little-endian integer digest 76e9a2e2c51f925a534144c5dedc6130aaa3bcf1b2f89dca059bd2a14bfe80fc, residue 48 modulo A(28)=312, gcd 24. It is zero modulo 72 and 3756. Thus 3 divides the term, so no odd multiple of 29^6 can jump by crossed_divisors. In particular the entire 67*29^k row for k>=11 in smooth97.md is gone. Preliminary rational upper coefficient from check_mixed_orders.bound excluding this row is 0.314029. For the 83*59^k row the records at k=5,6,7 use d=17046457 with e=3,215678,3, so after the three-modulus bound the first exponent needing attention is 8. Factorization pilot at 8 gives 2*3359*1814070604519 for the predecessor, pending proof if used. Exploring higher prime cutoffs with the 50M and 200M masks still leaves the pair (59,101) with unrestricted exponents. Revisit after 59^5. No extension in the smoothness limit asserted. Next prepare a checker for the later special terms, particularly gcd at 2^37 once the replay passes 616318177. Logs continue in new-twin-200938.txt.

2026-12-16 21:10:52 UTC. 151 min elapsed, 628 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.02 percent, available RAM and commit GiB / readiness 25.2/56.6/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-200938.txt

    2026-12-16T21:10:52+00:00 extend 605500000 21521 289 [] [] wall 3673.84 cpu 8489.11

### 2026-12-16 21:12:40 UTC - Higher powers of primes up to 997 and sparse reuse (153 min elapsed, 626 min left)

special_records.py --pilot combined six remaining 97-smooth families and rational coefficient 0.314029 at 599400000. Exploratory 200M mask DFS found just one possible two-variable tail with primes through 151 after the obvious fixed predecessor divisor test, 59^a*101^b. A simultaneous period 5040 on both exponents and all predecessor divisors <=200000 with both orders dividing 5040 leaves 3725568 residue pairs, including (1,2). It cannot settle that tail. No assertion about infinite survival. In a different approach [high_powers.py](high_powers.py) and [check_high_powers.py](check_high_powers.py) --pilot provisionally agree on 1873 forbidden products using only 3, a largest threshold 6, and at most nine primes at or above threshold for any odd 997-smooth jump, at most two for 229-smooth. The table check and stronger counts are pending.

A direct way to improve these bounds is to collect residues as terms are in memory. [sparse_three.py](sparse_three.py) selects 11883 positions across 4800 blocks, from products of potential unrestricted primes, before removing any high prime powers. Each must be hash-linked to the checked block before use. A pilot showed about 4000 useful products just among compatible pairs and triples, so avoid individually regenerating them. The existing replay already regenerates almost the full lower range using operands at n/2 and n/3. Pause via the requested pause-twin mechanism after reaching 157^4, then resume the same command with the new collector, same cutoff. Check the first completed lines of both ledgers and monitor for 616318177. Full command remains in resume.md.

### 2026-12-16 21:14:21 UTC - Paired restart at 607600000 (155 min elapsed, 624 min left)

At 21:12:47 the calculation reached 157^4 (gcd 8, so no factor 3) and committed block 6076. Requested the planned cooperative pause. The marker produced TimeoutError inside guard and wrapper exit 1 as expected. No partially written paired block. twin_records.py --pilot verified 706 rows and 2135 settled bases, then removed only the empty pause marker and resumed at 21:13:06 with the original command and deadline on mask 15. New transcript new-twin-211306.txt. Confirmed the restart at 6076 and fresh paired data through 608000000. sparse-three.jsonl now records residues with matching byte-sum and integer reductions for the relevant positions. check_high_powers.py --pilot agreed with high_powers.py after adding the first two sparse exclusions. The count at size 6 fell from 2547 to 2508. For final results use only sparse blocks also regenerated in a fresh run that goes from 5370 to the same end. After exporting twin records, run high_powers.py --write and check_high_powers.py --table and no arguments. Also special_records.py --write, --match, and no arguments. Need to review any surviving families. Next test gcd at 2^37 after 616.4M. git diff --check produced line-ending notices, no whitespace errors.

2026-12-16 21:23:35 UTC. 164 min elapsed, 615 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.17 percent, available RAM and commit GiB / readiness 23.98/55.33/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T21:23:35+00:00 extend 618500000 21634 296 [] [] wall 629.53 cpu 1444.62

### 2026-12-16 21:23:50 UTC - Settled the binary exponent 37 (164 min elapsed, 615 min left)

At 21:22:36 the paired window reached 617400000. twin_records.py --pilot and special_records.py --pilot passed, with 2149 settled prime bases. R=616318177, 2^37-1=223R. Both passes give gcd(A(2^29),A(R))=79. Also checked 79 divides A(2^23) via the first retained table and does not divide any earlier A(2^j), 1<=j<23. Thus the formal power_family with d=R,j=29,t=37 excludes every 2^k for positive k divisible by 37, in particular the main outstanding binary example. This is a finite-input implication. The old cutoff obstruction in smooth.md stands at its original bound. No jump exception in the extended interval.

Next binary exponents missed by orders.csv and families.csv besides Mersenne primes start 41,53,67,73,101,103. SymPy factorization pilot. Checked small predecessor divisors through the first 50M table for these first four, all gcds 1 against A(2^29). Unavailable entries at 164511353,441650591,193707721 and 1008839999, respectively. Reconstructing the first three from the matched block hashes via a separate affinity 3 helper within the joint mask 15. Timeout 21:45 UTC. The last one needs a larger prefix. After this check preserve direct witness and factorization logic, then inspect 23*73^4.

### 2026-12-16 21:25:29 UTC - Exponent 53 excluded by a product of two small primes (166 min elapsed, 613 min left)

The side calculation exited 0, checking selected terms against complete replay block digests using the GMP LCM and remainder method. A(164511353) has 11686 bits and is coprime to A(2^29). A(193707721) has 12566 bits and is also coprime. But 441650591=6361*69431 divides 2^53-1 and its 18482-bit term has gcd 150 with A(2^29), in particular 3 divides the term. Thus d=441650591,j=1,t=53 in power_family works for every positive multiple of 53. The prime factors 6361 and 69431 considered alone both miss the obstruction. Pilot of [binary_witness.py](binary_witness.py) checked the full factorizations by deterministic division and every available divisor gcd at 37,41,53,67 and 73. The first unresolved exponent is now 41. Every tested pair through 620M misses it. Check again if 2^30 becomes available. For 73 the additional predecessor divisor 1008839999 lies above the current prefix. After exporting special.json, run binary_witness.py <UTC cutoff> --write to recheck these values from the linked ledgers and then run without arguments. Next 23*73^4 at 653159543.

2026-12-16 21:33:48 UTC. 174 min elapsed, 605 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.27 percent, available RAM and commit GiB / readiness 24.94/56.34/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T21:33:48+00:00 extend 629400000 21932 152 [[25087, 2, 13]] [] wall 1241.94 cpu 2878.80

2026-12-16 21:44:11 UTC. 185 min elapsed, 594 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.27 percent, available RAM and commit GiB / readiness 24.85/56.26/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T21:44:11+00:00 extend 640300000 22161 152 [[25303, 2, 1]] [] wall 1865.35 cpu 4335.77

2026-12-16 21:54:31 UTC. 195 min elapsed, 584 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.27 percent, available RAM and commit GiB / readiness 24.49/55.88/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T21:54:31+00:00 extend 651100000 22204 294 [] [] wall 2484.89 cpu 5791.45

### 2026-12-16 22:01:41 UTC - The 23 times 73 powers remain, with a new exclusion class (202 min elapsed, 577 min left)

Paired prefix 655600000, with 2203 settled bases and no new exceptions. special_records.py --pilot gave A(23*73^4)=56 mod 72, coprime to A(2), so the tail at k=5 persists under that test. But 13 divides this term and A(7)=13. Since 23*73^4=1 modulo 7 and 73^6=1 modulo 7, all k=4 modulo 6 in the tail are excluded. Checking this one new progression by check_mixed_orders.bound reduced the fraction left from 0.23528934 to 0.21140782. Verified additional prime factors through 10000 versus both maximal cofactors. For 23 there are 13 and 577, for 17 there are 43 and 71, none for 11 at that factor cutoff. Recovered the two previous matched terms via smooth_stream.py 2026-12-16T22:21:00Z --write in [smooth-upper.json](smooth-upper.json), exit 0. The earlier read at Q again gave both gcds 1. No inference about other primality or coprimality.

Sparse replay through 655.8M gave 1991 product exclusions, including 156 additional mixed terms, and reduced the maximum count of high exponents in an odd 997-smooth jump from nine to seven in the provisional enumeration. Next try additional exponent progressions for the new maximal terms and check 59^5 at 714924299. No change of deadline. Active transcript new-twin-211306.txt.

### 2026-12-16 22:03:26 UTC - Additional verification of the mixed exponent sieve (204 min elapsed, 575 min left)

The 22:02 pilot with additional_orders.py 2026-12-16T22:30:00Z --pilot searched e through 1000000, periods up to 20000 with the outside prime at most 251. It reduced 22 new candidates to 20 sufficient progression witnesses. check_additional.py --pilot independently reconstructed all 20 small terms from digest-checked data and verified the new tests. The surviving fraction bound now gives J(X)<=0.307448 log X+O(1) for odd 97-smooth composites in the provisional list, including the elimination of the 67*29^k family. This constant will be updated after the 59^5 test. No new numerical failure. The original bounds still apply. See updated resume.md for exports and pending checks. At 22:03 the paired replay reached 659900000, active process in new-twin-211306.txt, next high-value test A(714924299).

2026-12-16 22:04:34 UTC. 205 min elapsed, 574 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.47 percent, available RAM and commit GiB / readiness 24.48/55.87/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:04:34+00:00 extend 661400000 22464 153 [[25717, 2, 1]] [] wall 3088.46 cpu 7215.25

2026-12-16 22:14:40 UTC. 215 min elapsed, 564 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.47 percent, available RAM and commit GiB / readiness 24.38/55.78/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:14:40+00:00 extend 671800000 22464 152 [[25919, 2, 3]] [] wall 3694.32 cpu 8640.73

2026-12-16 22:24:37 UTC. 225 min elapsed, 554 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.68/56.21/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:24:37+00:00 extend 681900000 22464 153 [[26113, 2, 1]] [] wall 4290.70 cpu 10084.97

2026-12-16 22:34:38 UTC. 235 min elapsed, 544 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.02/55.4/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:34:38+00:00 extend 691900000 22897 296 [] [] wall 4892.07 cpu 11529.42

2026-12-16 22:44:52 UTC. 245 min elapsed, 534 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 24.69/55.15/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:44:52+00:00 extend 701900000 23123 301 [] [] wall 5507.46 cpu 13003.61

2026-12-16 22:55:12 UTC. 256 min elapsed, 523 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.18/55.69/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T22:55:12+00:00 extend 711900000 23152 153 [[26681, 2, 3]] [] wall 6127.35 cpu 14488.67

### 2026-12-16 23:01:01 UTC - Surviving 59 powers and new cutoffs (261 min elapsed, 518 min left)

Two passes at 715200000, 2292 settled bases. A(59^5) is 23152 bits with residue 113 modulo A(58)=3756, hence gcd 1. The 59^13 obstruction therefore extends through 42180533640, one below 59^6. Search for new prime factors of A(59^5) up to 500000 beyond those of A(59^4) found none. No exclusion of that family. The current 997-smooth count has fallen to six high exponents with nine permitted six-element supports in the provisional list.

Found two further exclusions in the 83*59^k tail. At k=8 use A(83),A(6718) even. At k=18 use 13 dividing A(59) and A(227399). Checked term blocks and separately recomputed all terms through 227399 by literal divisor multiples in special_records.py. The earlier progressions cover every other k=5..21. The first remaining exponent in this row is 22. Small-factor exploratory SymPy limit 500000 on n-1 returned a composite residual, unrestricted factorization gave 2*24724838780069*1526366706096306623937885169. The checker proves primality via complete orders and trial division. check_additional.py --pilot confirmed new upper coefficient 0.307448 and failure of all small crossed-divisor tests on the six remaining leading indices up to cutoffs 42180533640 (pure 59), 2073071592 (11,17,23 times 73 powers), 1675496218 (59 times 73 powers) and currently 1005740962 (83 times 59 powers). The last row could be removed entirely if 3 divides A(1005740963). The coefficient is conditional on the paired tables and earlier checks. Next explore stronger consequences of the product lemma while extending this prefix.

2026-12-16 23:05:38 UTC. 266 min elapsed, 513 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.2/55.61/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:05:38+00:00 extend 721900000 23293 303 [] [] wall 6753.64 cpu 15994.59

### 2026-12-16 23:06:33 UTC - Progression for a larger growth estimate (267 min elapsed, 512 min left)

Small rational monotonicity grids with integral multiples still admit the attempted caps (K=5, M=49 through denominator 72 and K=7, M=169 through 120). No contradiction. A scan of coprime even d and odd e with de/2 at most 100000 found d=64,e=99. Direct recurrence gives A(64)=5040,A(99)=27720. For primes t=545 mod 3168, successive multiples of 2520 at indices 2t-2 and 2t-1 force an increase of at least 2521 to index 2t. If A(2t)/A(t)<2521, the quotient must then strictly exceed the preceding quotient at t-1, giving a gain of at least A(t). Plan to count 2521 such primes in (x,1.117x] using a finite sieve and [Bennett et al., Theorem 1.2](https://arxiv.org/pdf/1802.00085#page=5), with equations (1.10) and (1.11) checked. Candidate application is to H3 product gaps. Twin reached 722300000 with no new hits at the last check.

### 2026-12-16 23:12:45 UTC - Finite progression supply and Lean integration (273 min elapsed, 506 min left)

ap_growth.py passed. The event sweep of 398502 primes found a minimum of 3008 at x=501168641. Independent lower bound by trial division of the small primes, primorial gcd verification of each candidate and 556 closed intervals found at least 2880 common primes on each interval. Rational checks gave the analytic lower bound above 3288. Scratch ap01.lean and ap02.lean compiled with types and standard axiom reports, one unused name in ap01. The first integrated verify13-failed.txt exposed a name collision with progression_step and missing Finset scope. A second run started with the Finset correction just before noticing the name conflict. New private lemma now named double_progression_step. Full compilation and axiom review still pending. No effect on twin replay.

2026-12-16 23:15:53 UTC. 276 min elapsed, 503 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.22/55.67/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:15:53+00:00 extend 730900000 23567 300 [] [] wall 7368.24 cpu 17463.09

### 2026-12-16 23:16:14 UTC - Effective factor of 6355441 for fivefold indices (277 min elapsed, 502 min left)

The intermediate Finset-only retry failed on the existing name as expected (verify13-rename.txt). After renaming, .\lab.cmd Verify oeis-a211384 returned 0 in 111.66s without warnings. Checked all 104 prior declarations and axiom reports unchanged, and inspected the new exact types. progression_growth bounds A(2y) by min(2521, actual count) times A(n) from below when 2<=n<=y. progression_five and progression_exponent use progressionSupply n. Each has only propext, Classical.choice and Quot.sound. No placeholders. [Audit](lean-audit.md) now 107 declarations, LF SHA-256 5b5ab6bf69e9506367445a8495fe20ad5979d74a2dff637ebbdc60b3e487903a. [Proof](ap-growth.md) records external finite and analytic inputs and H3 applications. With the prime screen, minimum exponent increases for p=5,7,13,17,19 are 9,7,15,6,10. Checked rounding, strict endpoint conventions, prime small cases, cube and powers. The p=3 semiprime congruence already appears in power-transfer.md. Local critic unavailable earlier, fresh review queued after paired worker. Last observed 730900000, no new hit. Next investigate removing the fixed common divisor bottleneck and archive methods.

### 2026-12-16 23:20:47 UTC - Prime powers in the period count (281 min elapsed, 498 min left)

The proposed generalization of the AP bound to arbitrary factors would follow from unbounded gcd(A(d),A(e)) on coprime even and odd pairs. No proof of this input. Consecutive prime steps under a bounded ratio only give congruences for the unknown quotient. Left it open. Larger direct density calculations on all indices would need new mask tables, so returned to the unresolved odd 97-smooth rows. For each period t let g=gcd(t,332640). Allow t/g to be a prime power of the same prime as one already in g. On a compatible core class this fixes the next digits above v_p(332640). Count the union of forbidden digits in each prime before multiplying available fractions. Through e=1000000 lift_orders.py with t<=50000 and t/g<=251 produced 498 new sufficient classes. check_lift.py --pilot checked all new gcds, the period congruences and four exhaustive controls. Combined pilot coefficient 0.285170 assuming the earlier inputs. Next extend e through 50M in a serial Python process (affinity mask 3 subset of the existing mask 15, at most four logical processors total, 1 GiB margin within reserve). The arithmetic uses exact modular powers, gcds and conditional table reads, unsuitable for the available GPU. Run 3 lift_orders.py lift @('50000000','2026-12-17T00:05:00Z','--pilot'). No claim of exhaustive exclusions. Paired recurrence through 735M.

2026-12-16 23:26:10 UTC. 287 min elapsed, 492 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.69 percent, available RAM and commit GiB / readiness 25.12/55.54/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:26:10+00:00 extend 740000000 23641 302 [] [] wall 7985.80 cpu 18936.06

2026-12-16 23:30:43 UTC. 291 min elapsed, 488 min left. lift_orders.py 50000000 2026-12-17T00:05:00Z --pilot. Mask 3, peak sampled CPU 6.03 percent, available RAM and commit GiB / readiness 24.76/55.17/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-lift-232051.txt

    Through 35100000 found 713 seconds 591.79

### 2026-12-16 23:36:41 UTC - 558 further periodic exclusions (297 min elapsed, 482 min left)

lift_orders.py 50000000 completed through e=50 million in 853.24s. Mask 3 within the combined mask 15. Observed individual peaks 6.03 and 15.69 percent. check_lift.py --pilot checked 558 witnesses and reproduced their gcds from verified blocks and paired terms. Copied the checked table to [lift-orders.csv](lift-orders.csv), SHA-256 d8a83c837014a48d43de7d1f4d18a8da9dd53f5659bf344dc33b607eb35f8fa6. Upper fractions per million 276381,200710,191821,201435,156730 on the five mixed rows. Combined with pure 59, current coefficient 0.284629. Repeat check_lift.py --table and no arguments after special.json and additional-orders.csv are written. Cases involving m=83 use k>=22. Pilot through 748300000 passed both recurrence and family checks with 2334 settled prime bases. Two six-prime supports and 98 five-prime supports survived in the current high-exponent bound. Both six-element supports have many further testable divisors coming up in the regeneration of lower blocks. No extra passes needed yet.

2026-12-16 23:36:44 UTC. 297 min elapsed, 482 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.74 percent, available RAM and commit GiB / readiness 25.34/55.83/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:36:44+00:00 extend 749100000 23728 302 [] [] wall 8619.46 cpu 20468.11

2026-12-16 23:47:11 UTC. 308 min elapsed, 471 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.74 percent, available RAM and commit GiB / readiness 25.05/55.23/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:47:11+00:00 extend 758900000 24029 309 [] [] wall 9246.44 cpu 21992.17

2026-12-16 23:57:06 UTC. 318 min elapsed, 461 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.74 percent, available RAM and commit GiB / readiness 25.61/55.87/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-16T23:57:06+00:00 extend 768000000 24055 308 [] [] wall 9841.33 cpu 23408.66

2026-12-17 00:07:14 UTC. 328 min elapsed, 451 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.74 percent, available RAM and commit GiB / readiness 25.43/55.74/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:07:14+00:00 extend 777300000 24109 310 [] [] wall 10449.39 cpu 24871.86

2026-12-17 00:17:18 UTC. 338 min elapsed, 441 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.99 percent, available RAM and commit GiB / readiness 25.54/55.87/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:17:18+00:00 extend 786500000 24239 309 [] [] wall 11053.48 cpu 26335.84

2026-12-17 00:27:30 UTC. 348 min elapsed, 431 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.99 percent, available RAM and commit GiB / readiness 25/55.36/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:27:30+00:00 extend 795800000 24394 311 [] [] wall 11664.97 cpu 27823.78

2026-12-17 00:37:37 UTC. 358 min elapsed, 421 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 15.99 percent, available RAM and commit GiB / readiness 24.91/55.29/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:37:37+00:00 extend 804800000 24617 312 [] [] wall 12272.33 cpu 29281.69

2026-12-17 00:47:44 UTC. 368 min elapsed, 411 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 25.25/55.69/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:47:44+00:00 extend 813800000 24617 306 [] [] wall 12879.42 cpu 30778.19

2026-12-17 00:58:04 UTC. 379 min elapsed, 400 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.84/55.42/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T00:58:04+00:00 extend 822800000 24751 312 [] [] wall 13498.95 cpu 32288.64

2026-12-17 01:08:18 UTC. 389 min elapsed, 390 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.71/55.34/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T01:08:18+00:00 extend 831800000 24818 314 [] [] wall 14113.33 cpu 33809.75

2026-12-17 01:18:44 UTC. 399 min elapsed, 380 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.81/55.46/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T01:18:44+00:00 extend 840800000 25139 311 [] [] wall 14739.22 cpu 35351.03

2026-12-17 01:29:12 UTC. 410 min elapsed, 369 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.98/55.66/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T01:29:12+00:00 extend 849800000 25180 313 [] [] wall 15367.31 cpu 36902.45

2026-12-17 01:39:48 UTC. 420 min elapsed, 359 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.54/55.24/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T01:39:48+00:00 extend 858800000 25224 314 [] [] wall 16003.48 cpu 38467.61

### 2026-12-17 01:41:57 UTC - Dimension five and the two-exponent case at 101 (422 min elapsed, 357 min left)

At 856400000 both recurrence checks agree and 2476 prime bases are settled. Current high_powers.py and independent reverse enumeration give six allowed supports of size five and none larger. Four size-four supports among surviving candidates have no further untested divisors through 1074000000, so this method alone cannot force degree three at 997 without additional data. Found a simpler 101-smooth reduction. A trial with caps floor(log_p(200000000)) left 255 representatives divisible by 101, only one with two attained caps (59,101). Elementary parity-period and divisor tests still left 14 single tails or slices and two isolated indices above the scan, 4989502919 and 5832799187. Instead 49 witnesses d<=47458321 with 3|A(d) give O(log X) outside pure 59^i*101^j for i,j>=4. Tests against ten divisors e of the predecessor leave 931392 of 2520^2 exponent pairs in that family. A display attempt used too few mask blocks and raised IndexError, corrected by loading 210. Next use CRT with lines through the origin for auxiliary primes, and verify the numerical premises and exact constants.

### 2026-12-17 01:45:43 UTC - A two-variable sieve for odd 101-smooth jumps (426 min elapsed, 353 min left)

The 49 support rows through 50 million suffice for the pair reduction. The 10 core tests leave 931392 pairs modulo 2520, in 22320 groups modulo 360. Added 2233 tests at 654 auxiliary prime moduli. Their forbidden lines at each prime intersect only at zero. [smooth101.md](smooth101.md) gives J_101(X)<=0.002357659*(log X)^2+O(log X). Generated pairs101.csv, matched regeneration, check_pairs101.py --table checked 2299 residues across 44 blocks, default mode agreed, and audit_pairs101.py --pilot independently reconstructed lines and the full rational mass, denominator 6694 bits. The pair (1,6) gives a cutoff obstruction by 59*101^6-1=2*31314844442729 (prime factor verified by trial division). Verified the 16 divisor terms and CRT extension for d<=1223853460 and e below that prime. Tests for small i,j>=4 with i+j<=24 found no such prime half predecessor. The positive fraction of missed pairs does not imply jumps. Repeat audit_pairs101.py --table after special.json is archived. Twin through 863500000. Next monitor the remaining high exponent supports.

2026-12-17 01:50:24 UTC. 431 min elapsed, 348 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.32 percent, available RAM and commit GiB / readiness 24.31/55.02/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T01:50:24+00:00 extend 867800000 25224 317 [] [] wall 16639.45 cpu 40038.28

2026-12-17 02:00:04 UTC. 441 min elapsed, 338 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.98/54.74/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:00:04+00:00 extend 875900000 25703 316 [] [] wall 17218.90 cpu 41478.05

2026-12-17 02:09:39 UTC. 450 min elapsed, 329 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.97/54.74/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:09:39+00:00 extend 883900000 26001 317 [] [] wall 17794.51 cpu 42907.20

2026-12-17 02:19:27 UTC. 460 min elapsed, 319 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.32/55.1/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:19:27+00:00 extend 891900000 26001 317 [] [] wall 18382.23 cpu 44345.81

2026-12-17 02:29:47 UTC. 470 min elapsed, 309 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.43/55.31/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:29:47+00:00 extend 900500000 26001 312 [] [] wall 19002.26 cpu 45895.33

2026-12-17 02:40:03 UTC. 481 min elapsed, 298 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.95/54.8/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:40:03+00:00 extend 908900000 26001 317 [] [] wall 19618.24 cpu 47411.00

2026-12-17 02:50:13 UTC. 491 min elapsed, 288 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.78/55.61/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T02:50:13+00:00 extend 917200000 26429 313 [] [] wall 20228.16 cpu 48916.66

2026-12-17 03:00:19 UTC. 501 min elapsed, 278 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.12/54.97/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:00:19+00:00 extend 925300000 26429 318 [] [] wall 20834.44 cpu 50412.53

2026-12-17 03:10:24 UTC. 511 min elapsed, 268 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.28/55.17/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:10:24+00:00 extend 933400000 26429 319 [] [] wall 21439.39 cpu 51903.72

2026-12-17 03:20:28 UTC. 521 min elapsed, 258 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.06/54.93/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:20:28+00:00 extend 941400000 26429 318 [] [] wall 22043.51 cpu 53397.81

2026-12-17 03:30:32 UTC. 531 min elapsed, 248 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.1/55/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:30:32+00:00 extend 949400000 26429 325 [] [] wall 22647.48 cpu 54912.72

2026-12-17 03:40:40 UTC. 541 min elapsed, 238 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.26/54.17/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:40:40+00:00 extend 957400000 26429 163 [[30941, 2, 80]] [] wall 23254.89 cpu 56424.19

2026-12-17 03:50:48 UTC. 551 min elapsed, 228 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.26/55.19/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T03:50:48+00:00 extend 965400000 26528 326 [] [] wall 23863.15 cpu 57958.84

2026-12-17 04:01:03 UTC. 562 min elapsed, 217 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.7/54.64/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:01:03+00:00 extend 973400000 26781 321 [] [] wall 24478.13 cpu 59501.53

2026-12-17 04:11:20 UTC. 572 min elapsed, 207 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.95/54.92/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:11:20+00:00 extend 981400000 26843 164 [[31327, 2, 1]] [] wall 25095.54 cpu 61049.69

2026-12-17 04:21:47 UTC. 582 min elapsed, 197 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24/54.98/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:21:47+00:00 extend 989400000 27202 325 [] [] wall 25722.30 cpu 62620.58

### 2026-12-17 04:29:38 UTC - Fourth-power logarithmic bound and a structural alternative (590 min elapsed, 189 min left)

Pilot at 992600000 agreed with 2654 settled prime bases. High-power witnesses now leave at most four large exponents for odd indices with primes below 1000. Earliest possible prime bounds for one through four large exponents are 37,101,331,401 at this stage. Updated reproduction commands. Next investigate a dichotomy for mixed prime-power values. If H bounds gcd(A(d),A(e)) at all coprime d,e, each mixed index with prime-power value beyond H! has form m*p^k with m<=H<p^k. For a given m the prime p is unique across all such indices. Otherwise large coprime gcds and the prime progression method force arbitrarily large ratios A(floor(lambda*x))/A(x) eventually for every lambda>2. Lean API trial bounded00 found ordProj and some aliases unavailable, but ordProj_mul_ordCompl_eq_self, coprime_ordCompl and factorization_le_iff_dvd are available. No claim yet for the new proofs.

2026-12-17 04:32:20 UTC. 593 min elapsed, 186 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.62/54.64/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:32:20+00:00 extend 997400000 27253 322 [] [] wall 26355.80 cpu 64216.12

### 2026-12-17 04:34:53 UTC - Finite counting theorem for the common-factor alternative (595 min elapsed, 184 min left)

Scratch bounded01 failed on the zero case of m=n/p^k. Splitting on Nat.eq_zero_or_pos fixed the proof in bounded02. bounded03 generalized the previous progression argument and bounded04 completed the counting injection into (m,k). Full .\lab.cmd Verify oeis-a211384 exit 0, verify14.txt in 115.49s. Verified all 107 prior statements and axiom reports unchanged. Inspected coprime_pair_growth with the actual pairPrimes count, bounded_mixed_family with B!<n and commonBound B, bounded_base_unique with a fixed m and both large prime powers, and bounded_mixed_count with strict bounds B!<n<2^J and upper count (B-1)(J-1). Only propext, Classical.choice and Quot.sound on all four. No warnings or placeholders. 111 audited results, LF SHA-256 44d01c23e62e6196021c43ac4e53ba3f371e16779f2c15677c2c9d789f116126. Available RAM sampled 9.74 GiB during compilation and 24.27 afterwards. [common-bound.md](common-bound.md) includes the informal CRT and prime interval argument for every lambda>2, and an additional conditional factor-loss bound. No unconditional O(log X) claim. Last replay 998700000.

2026-12-17 04:42:50 UTC. 603 min elapsed, 176 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.82/54.8/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:42:51+00:00 extend 1005200000 27256 326 [] [] wall 26985.87 cpu 65791.28

### 2026-12-17 04:46:08 UTC - Direct check at 1,005,740,963 (607 min elapsed, 172 min left)

Matched prefix beyond one billion. twin_records.py --pilot at 1006800000 reports 2673 settled prime bases. special_records.py --pilot at 1006900000 compared all four nearby terms. The gap has 6557 bits and gcd(A(N),A(N-1))=1. The preceding two increments together have 19800 bits. N=83*59^4, A(N)=16 mod 72, so 3 does not settle the tail. The obstruction at k=22 now uses both divisor bounds 42180533640. Prime scan through 500000 for factors of A(N)/gcd(A(N),lcm(A(59^5),A(83*59^3))) found only 2 (already in old lcm) and 467 (new). check_lift.py --pilot reconfirmed 0.284629. Next check whether the new prime supplies additional periodic exclusions. No claim for later exponents.

### 2026-12-17 04:52:47 UTC - 467 witness and four-exponent count (613 min elapsed, 166 min left)

The scan of e through 2000000 found one extra period at 14002. orders467.py searched to 50000000, finding 1138813 eligible terms divisible by 467 before order restrictions and one retained progression. The mask-3 child ran concurrently with the mask-15 replay for about 95s. check_lift.py --pilot checked all 559 additional gcds, including 467 dividing A(14002) and A(83*59^4), excluding k=5114 mod 7000. Copied the checked CSV. Combined 97-smooth coefficient now 0.284619. Updated smooth-count.md and smooth97.md.

A trial with 59 four-prime supports used extra witnesses reducing all other exponents to 248 (support, multiplier) pairs. Quartic.py --pilot and check_quartic.py --pilot gave a preliminary 0.000850524*(log X)^4 leading term for odd 997-smooth jumps by a subgroup count modulo 360360, retaining 246 pairs with positive weight. Recheck on final archive. Reproduction and resume instructions updated. Last paired result 1012300000. Still need the exact binary check at 2^30 and final archiving.

2026-12-17 04:53:24 UTC. 614 min elapsed, 165 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.6/54.74/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T04:53:24+00:00 extend 1013000000 27314 322 [] [] wall 27619.62 cpu 67387.89

2026-12-17 05:03:58 UTC. 624 min elapsed, 155 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.76/54.48/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:03:58+00:00 extend 1021000000 27448 327 [] [] wall 28252.87 cpu 68976.58

2026-12-17 05:14:36 UTC. 635 min elapsed, 144 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.64/55.15/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:14:36+00:00 extend 1029000000 27448 168 [[32077, 2, 21]] [] wall 28891.17 cpu 70584.02

2026-12-17 05:24:15 UTC. 645 min elapsed, 134 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.39/54.91/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:24:15+00:00 extend 1036200000 27651 166 [[32189, 2, 3]] [] wall 29470.20 cpu 72042.05

2026-12-17 05:33:55 UTC. 654 min elapsed, 125 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.13/54.67/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:33:55+00:00 extend 1043300000 27750 167 [[32299, 2, 3]] [] wall 30050.39 cpu 73493.92

2026-12-17 05:44:32 UTC. 665 min elapsed, 114 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 23.58/54.14/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:44:32+00:00 extend 1051100000 27750 332 [] [] wall 30686.94 cpu 75090.22

2026-12-17 05:54:51 UTC. 675 min elapsed, 104 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.65 percent, available RAM and commit GiB / readiness 24.32/54.92/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T05:54:51+00:00 extend 1058600000 27969 330 [] [] wall 31306.39 cpu 76627.06

2026-12-17 06:05:20 UTC. 686 min elapsed, 93 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.82 percent, available RAM and commit GiB / readiness 24.08/54.75/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T06:05:20+00:00 extend 1066200000 28254 332 [] [] wall 31935.06 cpu 78204.83

2026-12-17 06:15:45 UTC. 696 min elapsed, 83 min left. twin.py extend 5370 10740 2026-12-17T07:23:00Z. Mask 15, peak sampled CPU 16.82 percent, available RAM and commit GiB / readiness 24.03/54.73/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-twin-211306.txt

    2026-12-17T06:15:45+00:00 extend 1073700000 28255 334 [] [] wall 32560.33 cpu 79773.05

### 2026-12-17 06:20:25 UTC - Completed 1,074,000,000-index archive (701 min elapsed, 78 min left)

twin.py finished with exit 0 at 06:16:07 UTC. The resumed stage took 32582.18 wall and 79806.53 CPU seconds, peak sampled 16.82 percent on a four-processor affinity mask. twin_records.py --pilot, --write 10740, --match 10740, and default all passed. Archived 5370 paired blocks and 971 prime-power residues. From 268500001 to 1074000000 there were 39778152 prime indices and 1613 prime squares tested. No new composite unit jump or new prime or prime-square power hit. The last term has 28255 bits. All-exponent witnesses now cover 2750 prime bases by threshold 2,3,4 in counts 2711,33,6. The separate shifted predecessor test remains at 268500000.

special_records.py --write, --match and default passed. binary_witness.py 2026-12-17T06:30:00Z --write rebuilt nine operand blocks, then default rechecked the archive. A(2^30) shares 5 with A(1008839999) giving a third new binary progression at 73, checked with an additional assertion. At k=41 the gcds are 1 with both A(13367) and A(164511353), excluding this method through 2147483647. high_powers.py --write and check_high_powers.py --table and plain agreed on 1806 witnesses and 48 largest (four-prime) supports. quartic.py --write and check_quartic.py --table and plain checked 2194 further divisors, 174 families reduced to 172 with a positive weight, leading coefficient 0.000609738. Next finish 97-smooth exports and independently review the leading coefficient.

Tool limitation. Fresh ollama list before each high-effort review showed gpt-oss:20b. The separate progression and line-count critiques via .\lab.cmd Ask both ended in No completed response with no completion reason exposed, despite GPU activity. No conclusion from these failures. Serialized model requests sampled under 0.2 percent CPU on the separate daemon, outside the client affinity. Self-review follows, without substituting a model.

### 2026-12-17 06:22:11 UTC - Final smoother-row checks and plan for additional prime periods (703 min elapsed, 76 min left)

additional_orders.py with a UTC cutoff and --write regenerated 20 tests. check_additional.py --table --write and default, check_lift.py --table and default, audit_pairs101.py --table and default all passed. 97-smooth coefficient 0.284619, 101-smooth coefficient 0.002357659 on the squared log scale. Post-run self-review of the common-bound alternative checked the necessity of m>1, exact powers dividing B!, repeated prime bases, CRT for odd e, and finite progression summation for lambda strictly above 2. The vector sieve uses h|360, q>7 prime and ell=hq+1 prime. Hence h and q are coprime, each nontrivial exponent map has order q and the union of c>0 distinct lines has 1+c(q-1) points. Repeated lines are deduplicated. The exact audit confirms the mass. Quartic reduction uses only support primes to exponents >=20 for the leading term, valid since 3^20 exceeds every listed d. Remaining exponents are bounded outside S by construction. Checked conditional weights, subgroup closure, lower-order terms and the two types of masks. No issue found. This is self-review after the critic failures.

A pilot of check_orders.bound including periods 37,53,73 lowered the surviving binary exponent fraction to 0.152250. Many of the first remaining periods for 2 and 59 are prime. Search for divisors e dividing p^t-1 for prime t and test gcd(A(e),A(p^j)) with the new j=30 or 5. If no new hits, keep the current bounds. Exact residue arithmetic and the variable-length authenticated GMP reads are CPU work. Leave time for a second independent check and documentation.

### 2026-12-17 06:25:31 UTC - Prime-period candidates and recovery at block 500 (706 min elapsed, 73 min left)

prime_periods.py list 10000 through divisor 1074000000 produced 2603 candidates in 1002 blocks. First test 10000 worker verified all candidate blocks below 500 but then failed at the first unmapped block. This was a seed lookup in z.old[499] which is None, not a disagreement. Corrected 500..1342 to use z.produce on hashed difference data, preserving the successful records. No change to the earlier recurrence archive. Restarted with mask 3 via 3 prime_periods.py periods @('test','10000','2026-12-17T07:10:00Z'), new-periods-062419.txt, and verified progress past 1362. check_prime_periods.py --pilot checked 76 new binary and 8 new base-59 periods at block 1261. Full --write and --table replay still pending. This optional search is for sufficient certificates only. Transcript reads before the first block was finished twice returned file-not-found. No run was restarted on that basis.

### 2026-12-17 06:29:16 UTC - Independent check of the leading coefficient (710 min elapsed, 69 min left)

audit_quartic.py returned 48 supports, 174 pairs, 172 positive weights and 609738 per billion. It processes supports in the opposite order, builds groups by breadth-first search, uses the first ten raw blocks and a longer rational log expansion. extended_bounds.py passed all integer comparisons. In particular B=1074000000, B^2=1153476000000000000. Under the checked screens all mixed prime-power terms through B^2 occur only at semiprimes with larger factor above B. For p=5, j>=10065 and t>=10074. Updated power-transfer.md, smooth.md, problem.md, queue.md, reproduction and handoff. Git whitespace check reported only line-ending notices. Prime-period process has passed block 2199 with 103 provisional hits. Next monitor the heavy replays and check the extracted witnesses via separate segmented arithmetic.

2026-12-17 06:34:12 UTC. 715 min elapsed, 64 min left. prime_periods.py test 10000 2026-12-17T07:10:00Z. Mask 3, peak sampled CPU 6.53 percent, available RAM and commit GiB / readiness 26.37/57.61/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-periods-062419.txt

    block 3579 limit 10000 total hits 117 time 572.56

2026-12-17 06:44:13 UTC. 725 min elapsed, 54 min left. prime_periods.py test 10000 2026-12-17T07:10:00Z. Mask 3, peak sampled CPU 8.67 percent, available RAM and commit GiB / readiness 25.83/56.89/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-periods-062419.txt

    block 5617 limit 10000 total hits 133 time 1173.5

2026-12-17 06:53:49 UTC. 734 min elapsed, 45 min left. prime_periods.py test 10000 2026-12-17T07:10:00Z. Mask 3, peak sampled CPU 8.67 percent, available RAM and commit GiB / readiness 25.5/56.86/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-periods-062419.txt

    block 7344 limit 10000 total hits 140 time 1749.82

### 2026-12-17 07:01:56 UTC - Exact CRT for the pure-power periods (742 min elapsed, 37 min left)

The prime-period worker passed block 8594, with 143 hits as of 07:01 UTC. It may reach its UTC cutoff with a few targets still pending. Candidate arithmetic check has 96 binary plus 47 pure-59 periods. Examining discarded order conditions revealed only two outside primes, both to the first power, after removing multiples of earlier tests. period_crt.py handles these by a weighted independent-set count on a graph, retaining the prime-power valuation restrictions at each vertex. Full-period enumeration on three small instances passed. Pilot exact masses upper-rounded per billion 145170025 and 172331189. These still require final witness replay. Plan if time permits to restart the remaining few targets with the existing ledger. Reserve time for segmented verification, document the count and review the final files.

2026-12-17 07:03:44 UTC. 744 min elapsed, 35 min left. prime_periods.py test 10000 2026-12-17T07:10:00Z. Mask 3, peak sampled CPU 8.98 percent, available RAM and commit GiB / readiness 26.18/56.73/True/True. Active for oeis-a211384-divisibility-sequences. .local\a211384-dec16\new-periods-062419.txt

    block 8976 limit 10000 total hits 143 time 2344.59

### 2026-12-17 07:10:30 UTC - Tracker refresh and prime-period final batch (751 min elapsed, 28 min left)

At 07:03 UTC the [public statement](https://lefttosolve.com/p/oeis-a211384) still agreed with the target and read-only GETs to the [root API](https://lefttosolve.com/api/problems/oeis-a211384) and [frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) reported null solution and openNeeded=5. The OEIS page was unavailable via direct web open but indexed results still listed the conjecture. No claim of novelty. No submission.

The first timed prime-period stage stopped through its intended TimeoutError at 07:10 with block 10342 and 145 hits committed. Only five candidate divisors were outstanding, one of them 1045692514 for base 59 period 401. Resumed under mask 3 using 3 prime_periods.py periods @('test','10000','2026-12-17T07:16:00Z') with fresh time and memory checks. The full recurrence scan has already completed. Next check the witnesses with check_prime_periods.py --table, then period_crt.py --combined.

### 2026-12-17 07:16:20 UTC - Completed period search and exact density checks (757 min elapsed, 22 min left)

The resumed prime_periods.py worker finished the last five candidates at 07:11:53 UTC with no new hits. This completes the 2603 candidates grouped in 1002 possible blocks with redundant periods skipped. check_prime_periods.py --write, --match and plain passed for prime-periods.json, with 97 witnesses for base 2 and 48 for base 59. Its separate --table replay of the actual operands is in progress. The three earlier binary exclusions 37, 53 and 73 are counted separately. See prime-periods.md. The first undecided exponents remain 41 and 13 respectively.

period_crt.py --combined combined the new witnesses with the earlier periods (2607 and 4760 total). The new independent audit_periods.py valuation recursion returned exactly the same rational masses at 07:14 UTC, including denominators of 24286 and 48527 bits. Survivor ceilings are 0.144332886 and 0.172105834 respectively. The updated 97-smooth odd bound has coefficient 0.283492. The standalone older lift computation is still valid with its original parameters. Updated the result and reproduction notes. No claim about survivors being actual jumps.

### 2026-12-17 07:21:18 UTC - Witness replay and archive counts (762 min elapsed, 17 min left)

check_prime_periods.py --table returned 0 and matched 145 saved values in 106 blocks with the independent segmented recurrence or retained lower blocks and their digests. The new archive_summary.py passed across all 10740 rows, including the stream/twin seed join. Counting primes via distinct floor quotients independently gives 54412335 primes and 3513 prime squares. This leaves 1019587664 composites. Cross-file prime-power coverage and saved gcd residues pass, with first stored exclusions at exponents 2, 3, 4 on 2711, 33, 6 bases. Ordered digest and reproduction command in reproduce.md. These checks do not reconstruct the full table. audit_special.py 2026-12-17T07:29:00Z now checks all distinct values in three other sparse files. It can be restarted with a later UTC cutoff if needed.

With the main H3 obstruction unchanged, consider which families of periodic tests can force density zero. Proposed exact criterion for tests on at most h distinct odd primes in total uses reciprocal covers of squarefree violating pairs. Need check orientation, square powers, overlap and limiting arguments. A naive sum over all violating pairs would overcount stars about one prime. Request a separate critic and test the finite claims.

### 2026-12-17 07:30:50 UTC - Sparse replay and new criterion for fixed numbers of odd primes (771 min elapsed, 8 min left)

audit_special.py exited 0 and matched all 25 distinct values in 18 blocks from binary.json, special.json and smooth-upper.json, including A(2^30), A(59^5) and all four adjacent terms at 83*59^4. Commands in reproduce.md. The 2-adic flat-multiplier investigation did not force unbounded common factors. A bounded common factor still permits the intermediate value to lie in the available short interval.

New argument in covers.md. At fixed h distinct odd primes total on two sides, positive limiting CRT survival iff a family of odd squarefree divisors of finite reciprocal cost covers all squarefree forbidden pairs. Greedy capacities, averaging orientations and independent thinning control overlaps. For h=1 there are no squarefree violations and a short calculation suggests more than 47 percent survive. For h=2 there is an explicit prime graph. A naive lift of the cover to actual lower density fails when d divides s(s+1) but d exceeds the count range. Fixed by requiring both integers smooth, using [Teräväinen Theorem 1.4 and (4.2)](https://doi.org/10.1017/fms.2018.10), checked in the Cambridge paper 2026-12-17 UTC. His theorem needs one uniform function. Placing real quadratic nonresidue restrictions exclusively on s+1 achieves this and eliminates small factors on both sides. The older and more recent general Dickman distribution results found in the search were not used. No dependence on a conjectural extension to progressions.

Tool limitation. After separate ollama list checks, two fresh high-effort critiques via .\lab.cmd Ask on the cover proof and the smooth-pair lift returned No completed response. External Ollama sampled at most 0.23 percent of machine CPU, serialized, affinity limited for client only. Eight failed critic calls this session. No replacement model. Next self-review the two arguments, exact small-case arithmetic and first-level count with check_covers.py. The proof does not yet show divergence at h=2 for this sequence.

### 2026-12-17 07:35:48 UTC - Final proof challenge and numerical controls (776 min elapsed, 3 min left)

check_covers.py passed. 28 first powers through 100000 give a one-prime survivor density above 0.474607147 already with v2(E)=1. All 100000 literal terms matched the first archived block. Independent SymPy primerange and outward decimal arithmetic gave lower bound 0.4746071479336. The exact finite tests on seven odd primes gave 0, 12, 45 violating supports at h=1,2,3. The chosen orientations passed direct product enumeration of conditional probabilities, including a complete graph control. cover_blocks.py 2026-12-17T07:36:45Z finished and checked the six bands through 7071, using digests before accessing values and checking saved divisibility bits. A separate reverse-order sum with the product of primes in each band as exact denominator matched all table entries. The last band has 84574 edges among 203841 pairs, including 67714 products with term divisible by 3. These finite bands do not prove divergence.

Adversarial self-review after the unavailable critic. Empty supports cannot violate because A(1)=1. Repeated prime powers can be removed for the positive-density direction by requiring the consecutive pair squarefree, with an exact factor 1/2 at 2 in CRT. Different prescriptions of the same support are harmless when keeping just one for the upper bound. After preferred-side selection, the retained events are increasing functions of independent bits, even conditional on parity. Conditioning on absence of disjoint earlier events can only reduce joint intersections with overlapping events. Greedy capacity on the entire support ensures retention probabilities below one, including at h=1. Each test has finitely many covering divisors, justifying the diagonal limit.

For the lift to actual integers, a nonresidue avoids both 0 and 1 and the modulus-4 restriction forces v2(s)=1. A linear combination of real characters is used only on the second factor and expanded before applying the correlation theorem. The uniformity assumption on the first follows from formula (4.2). For each fixed K the modulus is constant, tail moduli are coprime to it and at most x^(2/3), so all errors are small relative to the main factor even for slowly growing w. The small periodic density b cancels before choosing K. The piecewise w obeys the theorem's quantifiers. No conversion from a single logarithmic average to lower density is assumed. Proof in covers.md is informal. It gives no actual jump lower bound.

Rechecked prior input tables with check_orders.py (2507 and 4712) and check_mixed_orders.py --table (46456 tests, 21609 terms). Both exited 0. Reconciliation of verify14.txt with lean-audit.md initially flagged 18 differently abbreviated names because the comparison shortened the namespace on just one side. Normalizing exactly the declared a abbreviation on both sides gave all 111 types equal. Source LF digest and all axiom groups matched with no placeholders, 19 more entries than the original 92. No new Lean edit required. File link and Python source checks passed. Only campaign files changed in visible Git status.

### 2026-12-17 07:38:11 UTC - Handoff and final evidence boundaries (779 min elapsed, 0 min left)

Updated resume.md, queue.md, the result index, the pure-59 row in smooth-count.md, and reproduction instructions. audit_early.py 2026-12-17T07:38:22Z exited 0. Direct digest-checked terms confirmed 717 gcds of the first group of 962, and 245 matched the family entries of the extension ledger with the same block digests. The last 245 checks rely on that ledger. Separate enumeration using all period files shows 31 and 41 as the first uncovered exponents from 31 at base 2, with trial division independently confirming primality of the predecessor at 31. For base 59 the first open exponent beyond the scan is 13. Recomputed the three binary congruences and gcds 79, 150, 5 and the gap length of 6557 bits at 1005740963 from the archived terms.

All substantive searches have finished. A future session can use the short checks at the top of resume.md, then try the open semiprime identities at 5q or the two-prime divergence test from covers.md. Full numerical reproduction is a separate multi-hour calculation. Review the large ledger with prior interrupted runs left intact. The formal and finite evidence remain separate. There is no proof of H3 or the full conjecture and no counterexample.

### 2026-12-17 07:39:03 UTC - Thirteen-hour session closed (780 min elapsed, 0 min left)

The requested 13-hour session ran from 2026-12-16T18:39:02Z to the deadline 2026-12-17T07:39:02Z. Final archive checks, cross-references and handoff are complete. All 410 local links and anchors, 83 Python syntax checks and git diff --check passed. Native StopAwake oeis-a211384 and AwakeStatus oeis-a211384 both exited 0 and reported inactive. No campaign worker remained. No commit, paid request, tracker claim or submission. See [current results](problem.md), [formal audit](lean-audit.md), [next questions](queue.md) and [handoff](resume.md). The reported numerical range ends at 1074000000. The full conjecture is open in this campaign.

### 2026-12-17 08:43:23 UTC - Quick feasibility and time estimate

Status review only, current OpenAI session, no delegation. Used .\lab.cmd List, reviewed problem.md, resume.md, queue.md and the closing log of the 13-hour run. [OEIS](https://oeis.org/A211384) still calls this a conjecture. Public GETs via Invoke-RestMethod showed [no root solution](https://lefttosolve.com/api/problems/oeis-a211384) and [five remaining leaves](https://wiki.lefttosolve.com/api/frontier/oeis-a211384). GitHub open PR search and changed files for [251053](https://github.com/lefttosolve2/open-math-agents/pull/251053) and [158955](https://github.com/lefttosolve2/open-math-agents/pull/158955) showed conditional reductions only. Quick public search found no full resolution. No tool failures affecting the review.

The prior finite check through 1,074,000,000 supports the conjecture. Fixed divisor cutoffs fail even for the 5q strategy in power-transfer.md. Recommend a 4-8 hour checkpoint to seek a relation between the multipliers at q-1 and 5q-1 for prime q. A full proof could take weeks or longer with no reliable completion estimate. No new computation, proof audit or timed run.

### 2026-12-17 08:44:20 UTC - Eight more hours on A211384

Start 2026-12-17T08:44:20Z, duration 28800 s, deadline 2026-12-17T16:44:20Z. Current OpenAI session, no delegation. A211384 alone. Awake active until deadline, PID 15756. Begin at the simultaneous identities for 5q per queue.md. Preserve the prior checks and 08:43 review.

### 2026-12-17 08:49:31 UTC - H3 predecessors and sparse binary test (5 min elapsed, 474 min left)

Native Check, Local, Memory, GPU and Test passed (including demo axioms propext, Classical.choice, Quot.sound). 54.43 GiB RAM available, 56.41 commit, RTX 5080 14.15 GiB free, NVRTC present, no nvcc. No other research jobs. AwakeStatus active. Web [OEIS](https://oeis.org/A211384) still gives the conjecture. First web response wrapper incorrectly read .content, retried as text. Read-only GETs on root and H3 including briefs and failures found no solution or reported failure. [Frontier](https://wiki.lefttosolve.com/api/frontier/oeis-a211384) lists same five leaves as at 08:43. Prior PR audit and local statement still apply.
At 5q set X=7^j, D=7^(t-j). A(5q-5)=V(X-1) with 7|V and V(X-1)<DX-1. Thus when D<=X we have either V=D or V<=D-7. Equality forces the sum of the next four increments to be D-1, but gives no contradiction for arbitrary D. The common divisor of the full predecessors is 7^gcd(j,t)-1. An upper bound for log A via a cofactor sum still loses the unbounded reciprocal sum, per log line 165. A double exclusion for primes in one class is worth pursuing later, using all-factors.md.
New test for queue item 2. A(13367) has prime factors 23 and 79259 below one million, A(164511353) none in the same test. Need A(2^31), unknown whether a common factor will be found. Test sparse exact interval propagation. Use shared cofactor bounds of gap.md on indices up to 2^31-1, keeping only possible large moduli. A modulus exceeding all prior terms resets the recurrence, after which rounding may fix the final quotient. Measure high candidate counts before pursuing this branch. Use CPU for arbitrary precision GMP with a pilot of the filter. Keep intermediate ledgers in .local/a211384-dec16.

### 2026-12-17 08:51:56 UTC - Candidate filter pilot (7 min elapsed, 472 min left)

Compiled binary_filter.c with the local Lean Clang, -DDIRECT_LIMBS and libgmp as for wide1074.dll. binary_filter.py pilot 39000 21440 21475 2026-12-17T09:01:00Z elapsed 61.75 s, CPU 54.14 s on affinity 7. 298229 first estimates required refinement, only four surviving upper bounds in the last 3483647 indices, largest exponent 39091. Every survivor and every 1009th index per block checked separately in Python. The upper bounds have unknown slack. Next compute exact moduli for these four using both existing seeds and full block hashes, retaining operand data for a wider search. No claim about any actual term yet.

### 2026-12-17 08:53:49 UTC - Pilot reconstruction running (9 min elapsed, 470 min left)

& $py -u "$d/binary_terms.py" pilot 2026-12-17T09:05:00Z started UTC 08:52:22 on mask 7. 34 terms in 31 distinct blocks, descending from block 10731. Source checks local .jsonl rows against public block digests before replaying. Prefix checked, block 10731 finished at 08:53. RAM 23.53 GiB free, commit headroom 51.01, GPU 14.09 free. Next compare an independent CUDA implementation for the coarse bound to CPU and use it if faster. CUDA libraries only via reviewed band_cuda.py without any model or network call. AwakeStatus active. Continue from complete records in .local/a211384-dec16/binary-terms.jsonl.

### 2026-12-17 08:55:49 UTC - Upper bound sweep and exact pilot results (11 min elapsed, 468 min left)

binary_terms.py pilot exited 0 after 152.57 s, CPU 176.89. Exact LCM bit lengths 38720,38735,38772,38868, maximum at 2146223310. Decisive test. For all i from 1074000001 through 2147483647 combine a bound 2^38830 on discarded moduli with the exact LCMs of surviving indices. Propagate upper values to test whether some L(i) exceeds the prior term. If that pins a term, refine on shorter intervals as needed to evaluate the final quotient. A large uncertainty at any step may necessitate more reconstructions.
Tool notes. A PowerShell -c quoting probe for NumPy raised NameError, corrected probe found it absent. Used the compiled max instead. binary_bounds.py 2026-12-17T09:02:00Z compiled reviewed binary_bounds.cu via installed NVRTC and the reviewed Device wrapper from the GPU example. RTX 5080, affinity mask 7, startup 1.16 s, 8 complete block controls with independent CPU segmentation 0.01992 s vs GPU with copy 0.00116. Sweep including copies 0.342 s, overall 3.442 s. All 10735 blocks have maxima and digests in .local/a211384-dec16/binary-coarse.json. Largest initial bound 58682. Earliest block 10740 can exceed 39000 on this estimate, so need the whole interval. GPU coarse pass alone does not replace the exact subsequent GMP work. Planned 39 GiB host, 53.52 free and 55.57 commit. No GPU allocations retained. Restart & $py -u "$d/binary_filter.py" sieve 38830 10740 21475 2026-12-17T13:30:00Z with mask 7, descending. Stop with pause-binary under scratch.

### 2026-12-17 08:59:15 UTC - High modulus pass (14 min elapsed, 465 min left)

Filter through block 21300 at 08:58:54, 255 survivors, 26 at upper exponent >=39000. Previous high 38868 only needs these first if any actual modulus above 39031 occurs. Next & $py -u "$d/binary_terms.py" binary-filter-38830-21475.jsonl:39000:2130000001 2026-12-17T10:15:00Z on CPU affinity 8, shared pool with filter affinity 7 (25 percent together). Extra host estimate 14 GiB beyond shared read-only first 500 blocks. Memory 26.82 and 53.41, GPU 14.08 free. Both workers honor pause-binary, one writer per ledger. After comparison use the exact rightmost peaks in the sparse reconstruction and refine thresholds when necessary. No submission.

### 2026-12-17 09:04:44 UTC - Small multipliers at prime-power values (20 min elapsed, 459 min left)

New proof route for queue 1. Let n=mq, m>1, q an odd prime. For A(n) a prime power and A(n)<=2^h A(q), power_product gives A(m)<=2^h. Thus m<M whenever 2^h<A(M). In one dyadic block 2^b<=q<2^(b+1), the values A(mq) lie between Y=A(2^(b+1)) and 2^h Y strictly at the top. For fixed m every value is a power of the same prime divisor of A(m), hence successive values at least double. At most h choices. This should yield at most (M-2)Jh for q<2^J, and X^o(1) exceptions for every fixed polynomial multiplier up to X by growth_superpolynomial. No upper growth bound on A needed. Next formalize. Another approach via common-bound.md gives eventual exclusion for a fixed multiplier. Two prior prime indices of the same base with large terms force far later growth by CRT. Read Thorner-Zaman arxiv.org/pdf/2108.10878 Theorem 1.1 and pp 1-3 on effective uniformity. Plan a weighted version with 1/log q summed over unbounded q. The one-prime class sieve in all-factors.md alone only gives logloglog bounds.
In the special equality A(pq)=P*S, P=A(p), S=A(q)=P^v, product_at_jump puts A(p(q-1))=P(S-1). A multiple of p-1 occurs among the next p-1 indices. Its value must equal PS-1 since A(p-1)=P-1 for p an odd prime. Thus q=1 mod (p-1) and the jump is automatic. This still leaves an allowed class. The 5 case was already excluded by five_growth. Consider a general statement later.
Workers progressing. Filter through block 20950 and 255 candidates. Expensive term replay through block 10690 at 09:03:58. Concurrent demo under affinity 1 diagnosing Lean. Free RAM 20.92, commit 42.22. Awake active.

09:05:59 UTC. 21 min elapsed, 458 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.05 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 22.56 48.8 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.7 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:05:59+00:00 2080000001 5563152 255 39196 wall 588.34 cpu 646.75

09:09:04 UTC. 24 min elapsed, 455 min left. binary_terms.py binary-filter-38830-21475.jsonl:39000:2130000001 2026-12-17T10:15:00Z. Worker 16064, mask 8, peak sampled CPU 6.25 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 23.11 49.3 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.62 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_terms.py-085916.txt follows.

    2026-12-17T09:09:04+00:00 40 of 122 through block 4286 wall 588.09 cpu 587.03

### 2026-12-17 09:10:35 UTC - Sparse interval plan and finite proof (26 min elapsed, 453 min left)

Native Verify demo returned 0 with the usual three axioms. Scratch mqfirst.lean imported the local Base plus product lemmas. First attempt incorrectly rewrote n inside the dyadic index and left the truncated natural subtraction goal unresolved. mqsecond.lean passed with both types and three standard axioms. Integration and final audit pending. [multipliers.md](multipliers.md) now includes an informal proof of the X^o(1) bound, a further summability result for all multipliers weighted by 1/log q and the fixed multiplier finiteness claim using Thorner-Zaman v2 Theorem 1.1, (1.2),(1.7),(1.8). Pending independent rederivation in this session.
Revisited queue 2. No further candidates through 2050000001. Earliest seen 2131962690. If the remaining prefix has all moduli <2^38829, then A(2131900000) lies between A(1074000000) and 2^38861. This follows by interval_moduli and fewer than 2^30 skipped increments. Each later rounding map uses cofactors already available in the checked prefix. Run two simulations from those bounding seeds using separate algorithms and compare. On equality, all later terms are exact. This avoids finding the exact LCM at every early candidate before advancing. Pilot using known final blocks from twin.csv first. Data collection at >=39000 now through 50/122, independently useful as checks. No claim that the bounding simulations will meet. Awake active, RAM 23.06, commit 49.30.

### 2026-12-17 09:11:56 UTC - Bridge pilot preparation (27 min elapsed, 452 min left)

binary_bridge.py uses paired GMP quotient (direct limbs, full smallest-factor sieve) and floor remainder (ordinary import/export, segmented factorization) with reversed LCM order. Increased upper guard in wide.c and auditstream.c to 21475 blocks, unsigned 32-bit indices fit and all sieve increments fit. Rebuilt wide2148.dll and auditstream2148.dll. The pilot recalculates blocks 10738 and 10739 from known seed and requires agreement with archived digests. Measured new cache requirement 2.26 GiB pilot and at most about 5.06 GiB on sampled full bridge blocks, plus 2 or 4 GiB SPF, two 0.494 GiB output buffers and overhead. Read-only prefix already mapped with 23.64 GiB free. Pilot additional allocation estimate 11 GiB. Native GPU checked, unsuitable for the coupled long integer recurrence. Restart & $py -u "$d/binary_bridge.py" pilot 2026-12-17T09:25:00Z under affinity 3. Existing jobs use masks 7 and 8.

### 2026-12-17 09:13:14 UTC - High moduli found and simulation launch (28 min elapsed, 451 min left)

The term worker completed 122 blocks, 183 additional operands, 26 high estimates, elapsed 752.88 CPU 750.67. Exact largest among these has 38940 bits at 2137415280, and one of 38868 bits is already present at 2134952820. One early transcript read preceded creation of the file. The subsequent complete transcript and return code give successful bridge pilot on both 10738 and 10739, elapsed 54.90 CPU 77.72, paired end digests equal original. Host check for 16 GiB additional passed, free 26.27, commit 52.65, GPU free 13.79. Filter through 2030000001, no earlier high candidates so far. Next restart & $py -u "$d/binary_bridge.py" bridge 2026-12-17T13:55:00Z, mask 15 sharing four logical processors with filter. Both endpoints 2131900000 seeded as recorded, conditional until all earlier bounds are checked. If they meet, test A(2^31) on both exponent-41 factors. Keep shared inputs, checkpoint ledger bridge.jsonl and transcript.

09:15:34 UTC. 31 min elapsed, 448 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.19 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.52 42.41 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.73 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:15:34+00:00 2000000001 10525035 255 39196 wall 1163.45 cpu 1283.12

### 2026-12-17 09:15:47 UTC - Rounding lemma compiled in isolation (31 min elapsed, 448 min left)

Scratch bridgelean1.lean failed on s<=j versus s<j+1. bridgelean2.lean passed after supplying the strict inequality explicitly. Inspected earlier_pair_exclusion and interval_collapse types and usual axiom triples. Added those and shared_double, small_multiplier_count to Proof.lean. The new types are not yet counted in lean-audit.md. Run .\lab.cmd Verify oeis-a211384 after memory headroom permits the full kernel decisions. Source archive unaffected by the extended unsigned guards at old indices. First three simulated endpoints through 2132200000 still differ, as permitted before a large reset. Session 86481 and filter session 2430 active, both monitored. Earliest candidate in current ledger 2131962690, far earlier bound verification pending. Restart with prior bridge and filter commands. CPU pool mask 15, free 16.47 GiB RAM, 42.34 commit. No retained CUDA buffers. Awake active.

09:23:14 UTC. 38 min elapsed, 441 min left. binary_bridge.py bridge 2026-12-17T13:55:00Z. Worker 1660, mask 15, peak sampled CPU 10.98 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.87 43.66 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.68 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-091315.txt follows.

    2026-12-17T09:23:14+00:00 bridge 2134500000 38675 38862 meeting 0 resets 0 wall 599.41 cpu 976.97

09:24:53 UTC. 40 min elapsed, 439 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.19 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 27.42 53.18 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:24:53+00:00 1910000001 14679495 255 39196 wall 1722.41 cpu 1868.17

### 2026-12-17 09:26:34 UTC - Meeting block tooling fix (42 min elapsed, 437 min left)

Both simulations first agreed at an endpoint in block 21349. The prefix interval bound is still pending. A tool failure prevented saving that block. Whole data view cast to uint32 failed when the byte count was not a multiple of four. Read only the four offset bytes with unpack_from instead. An undersized synthetic control failed at its missing offsets, then a complete odd-size block passed at first agreement positions 1,2,52820,99999,100000. Resume verified the two chains through 2134900000, no partial record, seeds 4835 and 4858 bytes. Filter through 1895000001, 255 candidates, no earlier. Available 27.81, commit 53.49, GPU 13.85, Awake active. Repeating bridge command from the first uncommitted block.

### 2026-12-17 09:29:19 UTC - First meeting and next experiment (44 min elapsed, 435 min left)

Restart returned first equality at 2134952820, one upper reset. Both simulated terms at the end of block 21349 have 38868 bits. All subsequent full hashes match through 2135300000. The filter has reached 1860000001 without any earlier candidate above 38829. Meeting and powers remain conditional until the bounding ledger is complete and reviewed. Next use the same interval technique to attempt A(73^5)=A(2073071593), which may restrict the four families listed in smooth-count.md. Plan a second full bound with forward LCM refinements and GPU coarse digest comparison covering the original skip as well. If A(73^5) is divisible by 3 all four disappear. Otherwise use gcd with predecessor terms at the first outstanding exponents and seek additional congruences. CPU jobs only active, both running, available RAM 17.36, commit 43 and GPU 13.85. Awake active through original deadline.

### 2026-12-17 09:31:31 UTC - Second bound pilot (47 min elapsed, 432 min left)

Compiled cascade.c. It reads the support data of binary_filter.c, hashes each coarse array for comparison to the independent CUDA implementation, then uses a forward product divided by gcd at each additional cofactor. Same authenticated operand inputs and same deduction formula as the reverse-order filter. cascade.py pilot 20712 2026-12-17T09:40:00Z covered 19 blocks from 2071200001 at goal 37200. Passed, 2748 upper candidates, maximum 37812, elapsed 53.47 CPU 51.22 mask 1. Each retained value plus every 997th step was checked via Python. For a margin against unknown overestimation adjusted LOW to 36900. Full run checks exponent 38830 or higher in the entire first skipped interval and supports an adaptive threshold at 73^5. Next & $py -u "$d/cascade.py" check 10740 2026-12-17T14:40:00Z mask 1. Commit headroom 44.79 and RAM 19.12, planned 8 additional beyond the read-only maps. GPU free 13.85. This is a distinct comparison with the earlier GPU coarse pass. 25 percent aggregate affinity ceiling, all monitored. No other campaigns.

09:34:52 UTC. 50 min elapsed, 429 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.19 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.32 41.99 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:34:52+00:00 1775000001 19064786 255 39196 wall 2321.35 cpu 2482.70

09:36:28 UTC. 52 min elapsed, 427 min left. binary_bridge.py bridge 2026-12-17T13:55:00Z. Worker 7940, mask 15, peak sampled CPU 11.25 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.4 42.08 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-092634.txt follows.

    2026-12-17T09:36:28+00:00 bridge 2137300000 38886 38886 meeting 2137200001 resets 0 wall 593.92 cpu 980.94

09:41:30 UTC. 57 min elapsed, 422 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.22 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.51 41.18 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T09:41:30+00:00 20775 candidates 0 peak 0 wall 598.56 cpu 580.05

09:44:30 UTC. 60 min elapsed, 419 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.19 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.58 41.28 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:44:30+00:00 1625000001 21666754 255 39196 wall 2899.98 cpu 3069.91

09:45:49 UTC. 61 min elapsed, 418 min left. binary_bridge.py bridge 2026-12-17T13:55:00Z. Worker 7940, mask 15, peak sampled CPU 11.25 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.59 41.29 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-092634.txt follows.

    2026-12-17T09:45:49+00:00 bridge 2139700000 38940 38940 meeting 2139600001 resets 0 wall 1154.98 cpu 1925.91

09:50:55 UTC. 66 min elapsed, 413 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.22 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.59 41.32 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T09:50:55+00:00 20275 candidates 209141 peak 38321 wall 1163.48 cpu 1126.11

09:53:59 UTC. 69 min elapsed, 410 min left. binary_filter.py sieve 38830 10740 21475 2026-12-17T13:30:00Z. Worker 3016, mask 7, peak sampled CPU 7.19 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.12 41.74 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-085610.txt follows.

    2026-12-17T09:53:59+00:00 1435000001 22927329 255 39196 wall 3468.43 cpu 3647.19

### 2026-12-17 09:54:20 UTC - Candidate for the 73^5 computation (70 min elapsed, 409 min left)

The descending cascade found a peak estimate of 38321 at 2043061020. In the completed blocks 20117 through 20409 the upper exponent never exceeded 37789. Plan to use goal 37810 with a 37841-bit exponent upper seed at 2041000000. If all earlier bounds also pass, then any restored agreement by 2073071593 determines the new cofactor term. Generalized binary_bridge.py with Plan and a separate fifth.jsonl. Does not alter the running process. Wait until the first bridge releases its cache before starting & $py -u "$d/binary_bridge.py" fifth 2026-12-17T15:35:00Z with mask 15. Keep both earlier bound workers. Original bridge through 2141800000 equal, earlier filter through 1435000001. RAM 15.73 and commit 41.29. Next check for first bridge completion and bounds.

09:55:10 UTC. 70 min elapsed, 409 min left. binary_bridge.py bridge 2026-12-17T13:55:00Z. Worker 7940, mask 15, peak sampled CPU 11.25 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.81 41.42 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-092634.txt follows.

    2026-12-17T09:55:10+00:00 bridge 2142100000 38940 38940 meeting 2142000001 resets 0 wall 1715.69 cpu 2878.91

10:00:35 UTC. 76 min elapsed, 403 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.22 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18 43.72 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:00:35+00:00 19700 candidates 277966 peak 38321 wall 1743.64 cpu 1669.80

### 2026-12-17 10:03:13 UTC - First skip bound complete (78 min elapsed, 401 min left)

Filter finished at 09:59:47 UTC in 3816.13 seconds, 4010.59 CPU seconds. 10735 complete blocks, 23180461 refinements in total. All 255 survivors at goal 38830 are at or after 2131962690. bridge_records.coarse_check verified 10579 skipped blocks through 2131900000, 21800685 refinements, no survivor, maximum recorded partial upper exponent 38829. Hash of the normalized skipped ledger 0c2ee7bbad6893ccfdf04cbe147c5a63bf5008bd9c279ae3b9892fb691b5ea8c. A reset therefore fixes the term at 2134952820 subject to these numerical premises. Cascade cross-check still pending. Direct block comparison through 2144200000. Pre-calculated prime counts 105098355 and 104516319 at 2147500000 and 2135000000. The earlier special.json lacks the exact A(73^4), so added a read-only checked retrieval from block 283 to the exporter. Residue 13 mod 72. Next wait for completion then run bridge_records.py bridge --write and --match, also without switches. Check memory before fifth mode. No new contiguous prefix.

10:05:17 UTC. 80 min elapsed, 399 min left. binary_bridge.py bridge 2026-12-17T13:55:00Z. Worker 7940, mask 15, peak sampled CPU 11.25 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.29 45.01 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-092634.txt follows.

    2026-12-17T10:05:17+00:00 bridge 2145000000 38940 38940 meeting 2144900001 resets 0 wall 2322.74 cpu 3898.11

10:10:25 UTC. 86 min elapsed, 393 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.23 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.47 44.18 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:10:25+00:00 18950 candidates 278782 peak 38321 wall 2332.94 cpu 2253.19

### 2026-12-17 10:14:44 UTC - Recovered A(2^31), negative gcd test (90 min elapsed, 389 min left)

binary_bridge.py bridge completed at 10:13:43 after 2828.32 s on resumption, CPU 4752.02. First run 30 complete blocks and first meeting on resumption. bridge_records.py bridge with --write, --match and no flags all exited 0. Recovered A(2^31) has 38940 bits. A(2^31-1)=A(2^31-2)+1 and the multiple of A(2^30) were independently checked, giving a 28254-bit increment. The 11917964 composite indices in 2135000001..2147500000 all have increments at least 2^200. Full block hashes after agreement match. A(2^31) has gcd 1 with both A(13367) and A(164511353). Exponent 41 remains open and the crossed-divisor obstruction extends to 4294967295. Testing primes through 250000 found new divisors 73,2713,4423 absent at exponent 30, so seek further period exclusions. No other composite jumps inferred in the skipped interval. Additional bound comparison for both runs awaits cascade (through 18575 so far).
Next launch & $py -u "$d/binary_bridge.py" fifth 2026-12-17T15:35:00Z using CPU mask 15, remaining 389 min. RAM 27.55, commit headroom 53.28, GPU 13.85. Planned 16 additional GiB as before. Awake active. Data comparison against the skipped upper bound required even upon meeting.

### 2026-12-17 10:18:59 UTC - Modular order sweep and gap limitation (94 min elapsed, 385 min left)

A different restriction at 2^41 would use A(n)-A(n-2), a positive multiple of their gcd bounded above by 1+L(n-1) under a unit jump. At n=2^41, trial of the 246 divisors of n-2 through 50 million gave a combined gcd lower bound of only 172 bits with A(2^31), while L(n-1) has at least 11686 bits. No exclusion. Different route. order_scan.py 2026-12-17T10:24:00Z used the installed NVRTC with reviewed order_scan.cu, masks and prior CUDA wrapper. CPU mask 4, 2 GiB planned device and host. 131072 exact orders by trial-factor controls in 1.4004 s versus GPU 0.00848 s with copies, setup 0.5552. GPU tests through d=200000000 for periods t<=5000000 took 0.5097/0.6025 s after preparation, entire job 10.05 s. Only small prime flags, tags 255 and 96. Outputs orders-2.bin and orders-59.bin in scratch. Potential additional minimal periods 46918 / 79497. All require separate CPU validation before use. Seek smaller periods using full gcds instead of just flags, then calculate a rigorous CRT fraction for a selected subset. No density assertion from candidate counts.

10:20:02 UTC. 95 min elapsed, 384 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.23 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.69 44.41 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:20:02+00:00 17975 candidates 278782 peak 38321 wall 2910.79 cpu 2822.67

### 2026-12-17 10:20:43 UTC - Order candidates for exact gcd verification (96 min elapsed, 383 min left)

order_scan.py 2026-12-17T10:27:00Z --extra exited 0 in 22.59 s. After controls, searched all d through 200 million again without an input mask, retaining outstanding periods through 200000. 9291 pairs t,d for 2 and 31123 for 59. Supplement to 46918 and 79497 flagged proposals. Need direct gcds. New bridge_periods.py uses pow for every row and gcd against actual terms read from the prefix or reconstructed from authenticated compressed inputs. No new prime count from the GPU alone. Command & $py -u "$d/bridge_periods.py" 2026-12-17T12:45:00Z under affinity 2, sharing mask 15 across jobs. RAM 17.68, commit 43.36, planned 5 extra, GPU 13.85 free. Next reduce redundant periods and compute fractions by two methods. Second simulation through 2042500000 has not met yet.

10:24:15 UTC. 99 min elapsed, 380 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.2 44.82 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T10:24:15+00:00 fifth 2043600000 38019 38019 meeting 2043500001 resets 0 wall 570.76 cpu 954.83

### 2026-12-17 10:24:51 UTC - Second trajectory agreement (100 min elapsed, 379 min left)

At 10:22:33 both computations for the 73^5 target first met at 2043061020, in a block where the upper trajectory reset once. The block end has 38019 bits. Both agree through 2043600000 and the bound is checked down to 1750000001 so far. Full prefix and terminal term still pending. Order verification covers 1280 blocks with 112005 common-factor triples. Next trim redundant periods and use a full central CRT with isolated outside primes grouped before the graph count. Plan to verify separately using valuation recursion. RAM 19.09, commit 44.72 and GPU 13.85 free, Awake active. Both trajectories now have a concrete meeting. No additional prefix claim.

10:29:36 UTC. 105 min elapsed, 374 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.23 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.11 42.78 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:29:36+00:00 16850 candidates 278782 peak 38321 wall 3484.15 cpu 3388.81

10:30:14 UTC. 105 min elapsed, 374 min left. bridge_periods.py  2026-12-17T12:45:00Z. Worker 16920, mask 2, peak sampled CPU 6.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.09 43.77 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\bridge_periods.py-102043.txt follows.

    2026-12-17T10:30:14+00:00 1480 116877 wall 569.92 cpu 559.41

10:33:40 UTC. 109 min elapsed, 370 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.07 42.74 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T10:33:40+00:00 fifth 2046100000 38019 38019 meeting 2046000001 resets 0 wall 1135.66 cpu 1906.28

10:39:04 UTC. 114 min elapsed, 365 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.23 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.39 44.08 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:39:04+00:00 15425 candidates 278782 peak 38321 wall 4052.48 cpu 3949.95

10:39:45 UTC. 115 min elapsed, 364 min left. bridge_periods.py  2026-12-17T12:45:00Z. Worker 16920, mask 2, peak sampled CPU 6.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.07 43.75 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\bridge_periods.py-102043.txt follows.

    2026-12-17T10:39:45+00:00 1710 121833 wall 1141.49 cpu 1128.31

10:43:23 UTC. 119 min elapsed, 360 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.79 44.48 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T10:43:23+00:00 fifth 2048800000 38019 38019 meeting 2048700001 resets 0 wall 1718.39 cpu 2901.70

10:48:52 UTC. 124 min elapsed, 355 min left. cascade.py check 10740 2026-12-17T14:40:00Z. Worker 16344, mask 1, peak sampled CPU 6.23 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.12 42.81 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-093131.txt follows.

    2026-12-17T10:48:52+00:00 13525 candidates 278782 peak 38321 wall 4640.59 cpu 4526.56

10:49:40 UTC. 125 min elapsed, 354 min left. bridge_periods.py  2026-12-17T12:45:00Z. Worker 16920, mask 2, peak sampled CPU 6.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.14 42.82 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\bridge_periods.py-102043.txt follows.

    2026-12-17T10:49:40+00:00 1930 126009 wall 1736.46 cpu 1718.86

### 2026-12-17 10:51:52 UTC - Forward bound pass complete, starting reverse check for 73^5 (127 min elapsed, 352 min left)

cascade.py check 10740 exited 0 in 4806 s. All 10579 skipped blocks agree with the first bound pass at 38830 by bridge_records.compare_sieves. Every coarse exponent matched the GPU hash before forward refinement. bridge_records.coarse_check(FIFTH,archive()[1]) found 32991175 refinements and a largest retained exponent of 37789 strictly below 37810 on the second skipped interval. First trajectory agreement at 2043061020, suffix still running. Research command from root using $d='campaigns/oeis-a211384-divisibility-sequences' and project venv $py, mask 1, shared read-only prefix, 8 GiB planned against 19.28 available, 44.98 commit. Run & $py -u "$d/binary_filter.py" sieve 37810 10740 20410 2026-12-17T14:45:00Z to recheck this smaller threshold by reversing the intersection order with GMP lcm. Next publish proposed periods and independently replay the witnesses with check_period_bank.py. No solution inferred.

### 2026-12-17 10:53:12 UTC - 126573 proposed exclusions for powers (128 min elapsed, 351 min left)

bridge_periods.py finished 2000 blocks, 127271 rows before removing redundancies. Both period_bank.py --write and --match pass. bridge-orders.csv holds 47067 new binary and 79506 new base-59 periods. Smallest new periods 247, 362. Neither first open exponent is removed. Next & $py -u "$d/check_period_bank.py" 2026-12-17T14:30:00Z mask 2, 6 GiB extra against 19.45 available, 45.15 commit. It validates each congruence by square and multiply and uses segmented recurrence replay on blocks 500..1999 with authenticated operands and block digests. First transcript check on binary_filter.py was before file creation (a shell path warning only). Prefix and first blocks now confirmed. Check density_bank.py with integer rounding and bound tests while replay runs.

10:53:25 UTC. 129 min elapsed, 350 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.79 43.43 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T10:53:25+00:00 fifth 2051500000 38019 38019 meeting 2051400001 resets 0 wall 2320.87 cpu 3914.67

### 2026-12-17 10:57:01 UTC - Independent counts agree (132 min elapsed, 347 min left)

density_bank.py 4 with scale 10^20 and check_density_bank.py with scale 10^25 both return upper fractions 134567286 and 161492299 per billion for 2 and 59 respectively. Conditioning is on capped valuations, then four vertices, then an upper Bonferroni estimate for survival. Rounding the vertex weights down before evaluating is justified by monotonicity of the no-edge event, not by assuming the polynomial itself is monotone. See period-bank.md. Existing mixed rows give 0.280889 log X + O(1) for odd 97-smooth jumps with the new pure term. Numerical conclusions remain conditional on replay of bridge-orders.csv. The search for a contradiction from constancy of the doubling multiplier on a long interval did not settle H3. A large divisor of 2t-1 need not divide A(2t-2), and forcing both values to share a large factor is precisely the unresolved common-factor issue. Next finish witness and bridge checks and revisit the odd 73 tails.

### 2026-12-17 10:58:07 UTC - Trajectory proof and checking independent inputs (133 min elapsed, 346 min left)

Added bridges.md showing how to obtain the power of two upper seed using the shared cofactor bounds, with the binary result and exact limitation through 4294967295. check_period_bank.py at 660 blocks, binary_filter.py through 2010000001 descending and binary_bridge.py fifth through 2052700000 ascending. No candidates above 37809 in the former so far. Watch the three workers to completion with automatic elapsed, progress and hardware checkpoints. Continue with fifth-records.json after filter plus suffix and inspect remaining 97-smooth tails. Memory 17.58 GiB, commit 43.26, Awake active.

11:02:00 UTC. 137 min elapsed, 342 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.63 43.33 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:02:00+00:00 1985000001 4720693 0 37809 wall 607.61 cpu 598.34

11:03:03 UTC. 138 min elapsed, 341 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.88 43.59 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:03:03+00:00 840 97932 wall 591.58 cpu 578.47

11:03:27 UTC. 139 min elapsed, 340 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.63 43.33 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.85 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:03:27+00:00 fifth 2054200000 38019 38019 meeting 2054100001 resets 0 wall 2922.49 cpu 4924.77

11:12:19 UTC. 147 min elapsed, 332 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.65 42.28 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:12:19+00:00 1915000001 9567708 0 37809 wall 1227.21 cpu 1211.39

11:13:15 UTC. 148 min elapsed, 331 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.64 42.27 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:13:15+00:00 1140 107617 wall 1203.04 cpu 1187.88

11:13:21 UTC. 149 min elapsed, 330 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.65 42.27 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:13:21+00:00 fifth 2056900000 38019 38019 meeting 2056800001 resets 0 wall 3516.19 cpu 5945.73

11:22:15 UTC. 157 min elapsed, 322 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.81 42.45 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:22:15+00:00 1825000001 14166086 0 37809 wall 1822.39 cpu 1799.56

11:23:15 UTC. 158 min elapsed, 321 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.19 43.84 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:23:15+00:00 fifth 2059600000 38019 38019 meeting 2059500001 resets 0 wall 4111.01 cpu 6943.56

11:23:17 UTC. 158 min elapsed, 321 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.8 43.43 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:23:17+00:00 1390 114116 wall 1804.89 cpu 1786.81

### 2026-12-17 11:30:21 UTC - Preparing a contiguous H3 extension (166 min elapsed, 313 min left)

New continuation.py invokes the paired screen beyond block 10740, using the enlarged dependency set in binary_bridge.Prefix. twin_records.gather now allows a chosen ledger, first block and special indices, preserving its defaults. Syntax check passes. No launch yet. At 11:30 UTC Memory -PlannedGiB 12 reported False (16.77 RAM, 42.38 commit), so leave the three existing jobs alone. Their processor masks remain 1, 2, 15 and the maximum combined ceiling is 25 percent. When memory permits, pilot the last three paired blocks against the complete original results. Root command & $py -u "$d/continuation.py" pilot 10740 2026-12-17T13:00:00Z. Plan extension to a whole block determined by runtime, avoiding the final verification reserve. The other possible target 59*73^4 is relevant only if the fifth power alone does not clear that row.

11:32:02 UTC. 167 min elapsed, 312 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.76 43.41 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:32:02+00:00 1710000001 18480814 0 37809 wall 2410.05 cpu 2378.97

11:33:09 UTC. 168 min elapsed, 311 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.88 42.51 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:33:09+00:00 fifth 2062300000 38019 38019 meeting 2062200001 resets 0 wall 4704.89 cpu 7958.62

11:33:12 UTC. 168 min elapsed, 311 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.88 42.52 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:33:12+00:00 1610 119131 wall 2400.14 cpu 2379.42

11:42:01 UTC. 177 min elapsed, 302 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.93 42.57 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:42:01+00:00 1560000001 21497691 0 37809 wall 3008.54 cpu 2969.47

11:43:01 UTC. 178 min elapsed, 301 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.8 44.42 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:43:01+00:00 fifth 2065000000 38019 38019 meeting 2064900001 resets 0 wall 5296.50 cpu 8956.16

11:43:01 UTC. 178 min elapsed, 301 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.12 43.75 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:43:01+00:00 1810 123101 wall 2988.94 cpu 2966.12

11:51:28 UTC. 187 min elapsed, 292 min left. binary_filter.py sieve 37810 10740 20410 2026-12-17T14:45:00Z. Worker 12224, mask 1, peak sampled CPU 6.43 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 18.28 43.93 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-105152.txt follows.

    2026-12-17T11:51:28+00:00 1375000001 22922401 0 37809 wall 3575.63 cpu 3529.66

11:52:26 UTC. 188 min elapsed, 291 min left. check_period_bank.py  2026-12-17T14:30:00Z. Worker 14488, mask 2, peak sampled CPU 6.26 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.04 42.67 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\check_period_bank.py-105312.txt follows.

    2026-12-17T11:52:26+00:00 1990 126416 wall 3554.49 cpu 3529.22

11:53:06 UTC. 188 min elapsed, 291 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 17.99 43.65 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T11:53:06+00:00 fifth 2067700000 38019 38019 meeting 2067600001 resets 0 wall 5901.92 cpu 9971.84

### 2026-12-17 11:55:43 UTC - All period witnesses checked, second bound comparison passed (191 min elapsed, 288 min left)

check_period_bank.py completed in 3588 s, matching all 2000 block digests, all 126573 exact gcds and congruences, exit 0. Ledger signature 544c4b95a3c2d5727ec9e6c69ba4644280ff0dc35a3cf0cd8990b8cc143c2836. Reverse binary_filter.py at 37810 finished with no survivors in all 9670 blocks, exit 0. bridge_records.compare_fifth matched the cascaded forward results, with 23225514 reverse refinements. The independent counting checks in period-bank.md now have the needed data replay. Fifth trajectory at 2068400000. Pilot now fits with 12 GiB planned on 19.20 free and 44.88 commit, 13.81 GiB GPU, Awake active. Proceed with the three-block historical pilot above on mask 3.

### 2026-12-17 11:56:47 UTC - Pilot metadata failure (192 min elapsed, 287 min left)

The history pilot reached the special term assertion after matching recurrence hashes. The direct side kept twin.POINTS, including 2^30 in the first pilot block, while my review side had an empty tuple. Updated review to pass the identical POINTS for both pilot and extension. This is a harness error, not a sequence failure. The transcript path also briefly did not exist before the first line. Repeat the pilot with the correction, now 20.15 GiB free and 45.84 commit.

### 2026-12-17 11:58:14 UTC - Historical pilot succeeded, extending paired H3 screens (193 min elapsed, 286 min left)

continuation.py pilot 10740 exited 0 in 70.23 s (21.25 s setup) on mask 3. Matched all three pairs of records including special 2^30 and gcd 12 at 32771^2. Run & $py -u "$d/continuation.py" extend 12200 2026-12-17T16:22:00Z on mask 15, planned 12 GiB additional with shared inputs, 20.17 GiB free and 45.85 commit. Large GMP quotient, lcm, remainder and recurrence steps are sequential CPU work, GPU not used. Accommodate a timed stop at an earlier whole block, then check & $py "$d/continuation.py" progress $completed. The paired suffix has just 39 blocks left. Plan full Verify after memory permits. The continuous extension directly improves PrimeScreen and SquareScreen premises for semiprime_below_square while retaining all earlier historical files.

### 2026-12-17 12:00:04 UTC - Live extension and fifth term decision (195 min elapsed, 284 min left)

First new square 32779^2 has common factor 18 with the term at 32778 in the paired ledger (preliminary pending full checks). Memory -PlannedGiB 16 False with both live scans, 12.58 free and 38.21 commit. Defer full Lean verification to after fifth. At 73^5 first check divisibility by 3 against all four 73 rows and by 2 against the 17 row where 4 divides every predecessor. Then use TAIL in check_smooth97 and the term at 6658 for more progressions. Next check calls & $py "$d/bridge_records.py" fifth --write, then --match and the short check after binary_bridge.py completes.

12:03:26 UTC. 199 min elapsed, 280 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.95 39.65 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T12:03:26+00:00 fifth 2070500000 38019 38019 meeting 2070400001 resets 0 wall 6521.92 cpu 10957.78

12:07:31 UTC. 203 min elapsed, 276 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 11584, mask 15, peak sampled CPU 14.99 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.01 38.7 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-115814.txt follows.

    2026-12-17T12:07:31+00:00 extend 1078800000 28255 331 [] wall 556.55 cpu 1209.31

12:13:24 UTC. 209 min elapsed, 270 min left. binary_bridge.py fifth 2026-12-17T15:35:00Z. Worker 5748, mask 15, peak sampled CPU 11.34 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 14.42 40.11 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-101444.txt follows.

    2026-12-17T12:13:24+00:00 fifth 2072800000 38019 38019 meeting 2072700001 resets 0 wall 7119.52 cpu 11848.58

### 2026-12-17 12:16:10 UTC - Fifth term and complete suffix confirmed, launching formal verification (211 min elapsed, 268 min left)

binary_bridge.py fifth exit 0 with 321 blocks. bridge_records.py fifth --write, --match and short check all passed. Fifth term at 2073071593 has 38019 bits, step 4946 bits, residue 1 modulo 72. Gcd 1 with the four initial TAIL predecessor operands at 2,16,2,6658. Thus none of these first cases is removed by this new operand. The 300 whole blocks after the first meeting at 2043061020 show no unit jump on any of 28601509 composite indices from 2043100001 through 2073100000, minimum gap 193 bits. Next build additional periodic tests for factors of A(73^5). .\lab.cmd Memory -PlannedGiB 16 True, 23.69 available and 49.40 commit. Native .\lab.cmd Verify oeis-a211384 -PlannedGiB 16 under processor mask 1 with LEAN_NUM_THREADS=1, output in .local/a211384-dec16/verify15.txt, run alongside the bounded paired screen. Check actual statements and axioms before updating audit.

12:17:19 UTC. 212 min elapsed, 267 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 11584, mask 15, peak sampled CPU 15.71 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.3 43.26 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-115814.txt follows.

    2026-12-17T12:17:19+00:00 extend 1084600000 28255 169 [[32933, 2, 15]] wall 1144.74 cpu 2563.08

### 2026-12-17 12:18:22 UTC - Additional progression search for odd smooth cases (214 min elapsed, 265 min left)

The new term at 73^5 is divisible by 383 and 1621 which do not divide A(73^4). Look for new exclusions by first computing candidate periods of 73,59 at predecessor divisors through 50M using progression_search.cu with order_scan.cu. Limit periods to 500000 and require a single prime power outside 332640 for the counting method in check_lift.py. Use 131072 CPU controls and compare projected runtime. Then exact CPU checks of the congruences, full term gcds, and prior progression pruning. Commands & $py -u "$d/progression_search.py" screen 2026-12-17T12:45:00Z then test with a later cutoff. 11.22/33.62 host, 13.81 GPU, 2 GiB planned for the pilot. Earlier discovery used a wrong module filename lift.py, corrected to lift_orders.py. No results were inferred from the missing file.

### 2026-12-17 12:19:32 UTC - Memory stop and recovery at block 10852 (215 min elapsed, 264 min left)

During Verify the continuation guard stopped with 9.00 GiB available and 31.13 commit (extra 3 GiB required), before committing another block. No arithmetic failure. continuation.py progress 10852 passes after redirecting the full output to progress10852.txt. Earlier piping to Select-Object -First 4 cut off stdout with status 1. 112 extra complete blocks, 538721 prime indices, 18 squares, 2764 bases. Lean exit 0 in 180.32 s, statement audit pending. GPU progression pilot matched 131072 controls in 0.00141 s device plus copies versus CPU 1.319 s, setup 0.493 s, exit 0. 7.40M plus 6.43M possible orders are too many for a simple all-at-once Python ledger. Stream those later. No Lean worker left, 54.36 RAM and 54.75 commit, 39 GiB additional plan including the mapped prefix. Resume & $py -u "$d/continuation.py" extend 12200 2026-12-17T16:22:00Z with mask 15.

### 2026-12-17 12:21:29 UTC - All 115 declarations audited and progression stream scheduled (217 min elapsed, 262 min left)

After successful native verification, LF source digest 80bb532dcc5b5ef0f1054d522369a87e9671ab762f5c410479df480e7dbbbd6e. Compared all 111 earlier printed types with verify14.txt. They agree exactly. First Markdown equality assertion found 5 earlier entries using the abbreviation a. Checked this was the only difference, normalized those five to the printed types, then compared all 115 verbatim. Inspected shared_double, small_multiplier_count, earlier_pair_exclusion and interval_collapse. All four have the expected hypotheses, use only propext, Classical.choice and Quot.sound. New total 112 with that triple, 2 with propext only, 1 with none. No errors or admissions. Updated lean-audit.md. Next & $py -u "$d/progression_search.py" test 2026-12-17T13:40:00Z mask 1, 3 GiB planned against 23.08 free. Read proposal arrays incrementally, skip multiples of previous predecessor divisors and seek a shared prime up to 5000. No completeness assumption. Need check_progressions.py and data validation. Continuous extension recovered to 1086000000.

### 2026-12-17 12:22:40 UTC - Testing the remaining 59 times 73^4 operand (218 min elapsed, 261 min left)

The new candidate search passed 5M. A separate check_progressions.py now checks progression arithmetic and will independently verify the retained term divisibilities. The initial cutoff test was invalid on the 59 row because its cutoff is below 73^5. Corrected using 73^4 on that row. First three obstruction cutoffs now 22803787522, 16121061316 and 23840323318, fourth remains 1675496218. Try a small modulus-bound pilot near 1675496219 to see whether that next operand can be recovered by the same two-trajectory method in the remaining time. Avoid regenerating full trajectories if these estimates are too loose. & $py -u "$d/binary_filter.py" pilot 33500 16749 16755 2026-12-17T12:45:00Z mask 2, 9 GiB planned with shared mapped operands, 22.0 free 47.82 commit. All work limited to four logical processors.

### 2026-12-17 12:26:37 UTC - Actual large modulus near 59 times 73^4 (222 min elapsed, 257 min left)

The six-block pilot retained 11121 upper bounds at 33500, max 34918. binary_terms.py pilot59 2026-12-17T13:00:00Z recovered 32 terms in 20 blocks and exact LCM lengths of 34546,34595,34602,34638 at four selected peaks. The 34638-bit modulus at 1674923250 suggests a useful threshold T=34590 with a seed of 2^34621. A meeting still needs observation and full coverage of the omitted range. Start & $py -u "$d/binary_filter.py" sieve 34590 10740 16755 2026-12-17T15:45:00Z mask 2, plan 8 GiB additional on 22.03 free, 47.99 commit. Use first survivor block to choose a start for binary_bridge.py. Paired extension reached 1089000000 and mixed candidates 40M. Awake active.

12:28:56 UTC. 224 min elapsed, 255 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.21 47.02 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 1 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T12:28:56+00:00 extend 1090500000 28395 331 [] wall 563.70 cpu 1304.19

### 2026-12-17 12:29:34 UTC - 21595 checked mixed progression witnesses, independent bounds for mixed59 (225 min elapsed, 254 min left)

progression_search.py test exit 0 in 341 s, candidates reduced to 21595. check_progressions.py write authenticated term divisibilities and congruences, exit 0. further-orders.csv gives mixed per-billion bounds 269393250,191260443,186013635,196862474,153251019. With the earlier pure 59 bound the coefficient is at most 0.273795497 pending a decision on 59*73^4. Reverse filter below block 16600 with 125 survivors, all seen to date at i>=16707. Plan S=1670000000 with 55 replay blocks. Start & $py -u "$d/cascade.py" mixed59 10740 2026-12-17T15:55:00Z mask 1, covering every block including the 55 simulated ones, checking the GPU digests and the forward refinements. Free 20.78 GiB host, 46.55 commit, sufficient for the 8 GiB extra. Avoid a further memory overlap until one pass finishes.

### 2026-12-17 12:31:24 UTC - Three workers in progress (227 min elapsed, 252 min left)

Proof audit and new replay instructions added to reproduce.md. Resume updated. Both new filter passes retained 125 indices over 1670000001..1675500000. Require agreement on all 6015 blocks before accepting the result. Latest paired index 1091800000. CPU affinity union 15 of 16 processors as a bit mask, four logical processors total. RAM 19.57 GiB free, 45.27 commit, GPU 13.81, Awake active. Monitor for the next complete bound pass or a new survivor before launching mixed59.

12:36:22 UTC. 232 min elapsed, 247 min left. binary_filter.py sieve 34590 10740 16755 2026-12-17T15:45:00Z. Worker 16924, mask 2, peak sampled CPU 5.61 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.32 46.09 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-122637.txt follows.

    2026-12-17T12:36:22+00:00 1610000001 5153404 125 35078 wall 584.43 cpu 466.03

12:38:46 UTC. 234 min elapsed, 245 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.38 45.12 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T12:38:46+00:00 extend 1096100000 28395 170 [[33107, 2, 1]] wall 1153.49 cpu 2680.27

12:39:33 UTC. 235 min elapsed, 244 min left. cascade.py mixed59 10740 2026-12-17T15:55:00Z. Worker 6316, mask 1, peak sampled CPU 5.18 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.25 46.02 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-122934.txt follows.

    2026-12-17T12:39:33+00:00 16025 candidates 125 peak 35078 wall 595.26 cpu 457.81

12:46:31 UTC. 242 min elapsed, 237 min left. binary_filter.py sieve 34590 10740 16755 2026-12-17T15:45:00Z. Worker 16924, mask 2, peak sampled CPU 5.61 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.39 46.14 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-122637.txt follows.

    2026-12-17T12:46:31+00:00 1530000001 10120225 125 35078 wall 1193.00 cpu 944.44

12:48:30 UTC. 244 min elapsed, 235 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.06 45.83 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T12:48:30+00:00 extend 1101600000 28395 333 [] wall 1737.66 cpu 4029.52

12:49:01 UTC. 244 min elapsed, 235 min left. cascade.py mixed59 10740 2026-12-17T15:55:00Z. Worker 6316, mask 1, peak sampled CPU 5.18 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.69 45.45 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-122934.txt follows.

    2026-12-17T12:49:00+00:00 15175 candidates 125 peak 35078 wall 1163.04 cpu 894.36

12:56:29 UTC. 252 min elapsed, 227 min left. binary_filter.py sieve 34590 10740 16755 2026-12-17T15:45:00Z. Worker 16924, mask 2, peak sampled CPU 5.61 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.37 46.13 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-122637.txt follows.

    2026-12-17T12:56:29+00:00 1425000001 14240997 125 35078 wall 1791.65 cpu 1415.97

12:58:20 UTC. 254 min elapsed, 225 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.88 45.65 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T12:58:20+00:00 extend 1107100000 28402 334 [] wall 2327.75 cpu 5389.70

12:58:23 UTC. 254 min elapsed, 225 min left. cascade.py mixed59 10740 2026-12-17T15:55:00Z. Worker 6316, mask 1, peak sampled CPU 5.18 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 19.9 45.65 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\cascade.py-122934.txt follows.

    2026-12-17T12:58:23+00:00 14075 candidates 125 peak 35078 wall 1725.81 cpu 1332.62

13:06:22 UTC. 262 min elapsed, 217 min left. binary_filter.py sieve 34590 10740 16755 2026-12-17T15:45:00Z. Worker 16924, mask 2, peak sampled CPU 5.61 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 20.45 46.23 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_filter.py-122637.txt follows.

    2026-12-17T13:06:22+00:00 1155000001 18118869 125 35078 wall 2384.45 cpu 1886.70

### 2026-12-17 13:07:29 UTC - All mixed59 bounds reconciled (263 min elapsed, 216 min left)

Both 6015-block sweeps completed with status 0. bridge_records.compare_mixed() verified 18344771 coarse survivors for refinement, 125 retained, same pairs. coarse_check(MIXED,archive()[1]) gives 17854514 refinements in the omitted 5960 blocks, none retained. Bound commitment 0861e2e9ef2649d008669c92bf24e73f005c539e4eb1ffeb5d20ee8e1201e0b6. Start & $py -u "$d/binary_bridge.py" mixed59 2026-12-17T14:30:00Z mask 15 for 55 blocks starting at 1670000000. Plan 14 GiB on top of shared inputs with 22.85 available, 48.64 commit. Existing paired worker at 1112100000. Awake active.

13:08:12 UTC. 263 min elapsed, 216 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 16.34 42.12 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:08:12+00:00 extend 1112700000 28439 331 [] wall 2919.90 cpu 6766.28

### 2026-12-17 13:12:16 UTC - Two-sided CRT check and an H3 scale obstruction (267 min elapsed, 212 min left)

mixed_crt.py exit 0 by a second calculation using k=a+h*x for h the period within one outside prime, solving each forbidden congruence in x, counting their unions as explicit sets and tracking the sum of floor errors. All five per-billion bounds match, coefficient 273795497 before testing 59*73^4. Added windows.md, informal proof for each fixed prime r and fixed lambda>2^h. For alpha<h, the primes with A(q) a power of r and A(floor(lambda q))/A(q)<=q^alpha occupy O(J/log J) out of the first J intervals [exp(exp i), exp(exp(i+1))). Self-review. Two earlier bases in the comparison must be equal, enforced by fixing r. Choose gamma>alpha/h but <1 and delta small so prime count exceeds x^gamma. Reopened Thorner and Zaman https://arxiv.org/pdf/2108.10878 Thm 1.1, (1.2),(1.7),(1.8) for the exceptional factor and checked fixed positive relative lengths and the inequality for theta. The same quantifiers justify the prime input in multipliers.md. No extension to alpha=h or a union of arbitrarily many bases. Next monitor for a first equality or failed bracketing near the target and validate the current extension.

13:17:08 UTC. 272 min elapsed, 207 min left. binary_bridge.py mixed59 2026-12-17T14:30:00Z. Worker 3136, mask 15, peak sampled CPU 9.55 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.71 41.52 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-130730.txt follows.

    2026-12-17T13:17:08+00:00 mixed59 1672300000 34402 34622 meeting 0 resets 0 wall 577.37 cpu 820.12

13:17:42 UTC. 273 min elapsed, 206 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 14.15 39.94 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:17:42+00:00 extend 1117700000 28499 329 [] wall 3489.85 cpu 8003.89

13:26:56 UTC. 282 min elapsed, 197 min left. binary_bridge.py mixed59 2026-12-17T14:30:00Z. Worker 3136, mask 15, peak sampled CPU 9.55 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.44 41.24 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-130730.txt follows.

    2026-12-17T13:26:56+00:00 mixed59 1674900000 34815 34815 meeting 1674800001 resets 0 wall 1165.17 cpu 1677.98

13:27:46 UTC. 283 min elapsed, 196 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.66 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.74 41.54 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:27:46+00:00 extend 1123200000 28565 335 [] wall 4093.27 cpu 9357.58

### 2026-12-17 13:31:36 UTC - 59 times 73^4 confirmed, one infinite family eliminated (287 min elapsed, 192 min left)

binary_bridge.py mixed59 completed with exit 0, wall 1302.54 s CPU 1882.25. bridge_records.py mixed59 --write, --match and short checks all passed. Agreement from 1674551340, no composite unit gap on 1674600001 through 1675500000 (857649 composites, minimum 192 bits). A(1675496219) has 34815 bits, step 8791 bits, residue 24 modulo 72. Thus by Lowell.odd_obstruction, every odd multiple of 59*73^4, including the entire 59*73^k tail k>=8, is excluded. First smooth total now needs only five rows. Seek another verification from a direct reset at R=1674710730. Use & $py -u "$d/binary_terms.py" reset59 2026-12-17T14:40:00Z mask 1. Fetch the six moduli bounding all indices at or before R with upper exponent >=34784. Plan 10 GiB above shared inputs with 22.51 GiB available and 48.32 commit. Verify all other bounds from both filter ledgers, calculate exact L(R), then independently rederive the final segment by Python integers from R. Earlier raw tables remain a shared assumption.

### 2026-12-17 13:35:35 UTC - Forced reset verified, Python suffix replay next (291 min elapsed, 188 min left)

binary_terms.py reset59 and reset59.py write, match all passed. The five earlier high exceptions have maximum LCM length 34697. The bound for A(1674710729) has 34813 bits and the next modulus 34815, forcing exact equality A(1674710730)=L(1674710730). Next & $py -u "$d/reset59.py" replay 2026-12-17T14:35:00Z mask 1 with 14 GiB planned, 21.81 available, 47.59 commit. This uses native Python big integers, another per-block prime factorization, the shared authenticated operands, and compares the full block hashes starting after the reset block. Updated check_progressions.py table says 227911722 per billion with only five rows. Fresh direction from smooth101.md. Test 59^3*101^2=2095071179 by extending the fifth interval directly 220 blocks from its checked last term. Also aim to reach 59^4*101=1223853461 in the ongoing extension (restart from 12200 to at least 12239 when time permits). A factor of 3 at either would reduce the 101-smooth upper count to O(log X). No such factor established yet.

### 2026-12-17 13:37:18 UTC - Mixed family count verified by both methods (292 min elapsed, 187 min left)

check_progressions.py table and mixed_crt.py exited 0, the latter confirming the separate progression contribution and new upper 227911722 per billion. Updated smooth-count.md, smooth97.md, smooth.md, bridges.md and reproduction commands. The independent integer replay is past R and computing. Keep paired workers within the low four processors. At 13:37 the continuous scan is at 1128900000, over 15 GiB free, no extra mapped worker until the reset verification finishes. Next & $py -u "$d/binary_bridge.py" pair101 2026-12-17T16:10:00Z after validating the shared seed at 2073100000.

13:37:49 UTC. 293 min elapsed, 186 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 15.91 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 14.99 40.76 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:37:49+00:00 extend 1129400000 28565 334 [] wall 4696.24 cpu 10815.42

13:45:08 UTC. 300 min elapsed, 179 min left. reset59.py replay 2026-12-17T14:35:00Z. Worker 18760, mask 1, peak sampled CPU 5.99 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15.21 41 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\reset59.py-133536.txt follows.

    Through 1675279999 wall 567.88 cpu 506.20

13:47:26 UTC. 303 min elapsed, 176 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 15 40.8 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:47:26+00:00 extend 1135400000 28605 330 [] wall 5273.29 cpu 12252.53

### 2026-12-17 13:48:17 UTC - Second reconstruction confirms 24 mod 72, extending to the 101 pair (303 min elapsed, 176 min left)

reset59.py replay exit 0 in 738.17 s, CPU 660.72 s. The direct reset and Python integer recurrence match all selected terms, the 8 endpoints and the 7 whole block digests. Thus the numerical input to odd_obstruction has been checked from both a forced reset and agreement of trajectories. Verified the seed for pair101 equals the authenticated endpoint at 2073100000 with digest b787c51b7a6f80bc94d74d467778c746b9ba2de9c055c407c4cdcc26f25498b4. Run & $py -u "$d/binary_bridge.py" pair101 2026-12-17T16:10:00Z, processor mask 15, 14 GiB planned on 22.60 free 48.42 commit, GPU 13.81, Awake active. Both trajectories use the true seed throughout the additional 220 blocks. Paired extension has reached 1135800000 and should be monitored for timing to 1223853461.

### 2026-12-17 13:50:45 UTC - Contiguous audit at 1136000000, preparation for 101 targets (306 min elapsed, 173 min left)

archive_summary.py default still matches the old 10740-block digest. continuation.py progress 11360 verifies the earlier ledgers and 620 new pairs with 2977307 primes and 96 squares. No new undesired hits. Total 2826 prime bases (2786,34,6 by first exponent). New main worker still targeting 12200 by 16:22 UTC. On its exit, rerun & $py -u "$d/continuation.py" extend 12240 2026-12-17T16:36:00Z after a memory check. The updated command captures four terms around 59^4*101 and will validate the 101-pair modulus against two table terms. Use continuation.py write, match, check and archive_summary.py, extended_bounds.py with actual completed block count. No mutation of historical records. pair101 continues from the checked suffix with matching endpoint 2073400000. Planned memory and GPU checks passed. Problem and queue now include new power results. Monitor progress and adjust for remaining time.

13:56:47 UTC. 312 min elapsed, 167 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.35 39.18 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T13:56:47+00:00 extend 1140500000 28698 335 [] wall 5834.99 cpu 13520.58

13:58:17 UTC. 313 min elapsed, 166 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.03 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.89 39.72 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T13:58:17+00:00 pair101 2075200000 38019 38019 meeting 2075100001 resets 0 wall 598.69 cpu 882.42

14:06:13 UTC. 321 min elapsed, 158 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.05 38.87 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:06:13+00:00 extend 1145500000 29042 335 [] wall 6400.35 cpu 14781.16

14:07:32 UTC. 323 min elapsed, 156 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.06 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 12.86 38.68 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:07:32+00:00 pair101 2077300000 38019 38019 meeting 2077200001 resets 0 wall 1154.05 cpu 1704.05

14:15:46 UTC. 331 min elapsed, 148 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.58 39.41 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:15:46+00:00 extend 1150500000 29042 337 [] wall 6973.95 cpu 16054.36

14:17:24 UTC. 333 min elapsed, 146 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 14.07 39.9 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:17:24+00:00 pair101 2079600000 38019 38019 meeting 2079500001 resets 0 wall 1746.50 cpu 2575.36

14:25:15 UTC. 340 min elapsed, 139 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.28 39.11 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:25:15+00:00 extend 1155500000 29060 333 [] wall 7542.45 cpu 17320.91

14:27:10 UTC. 342 min elapsed, 137 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 14.26 40.08 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:27:10+00:00 pair101 2081800000 38019 38019 meeting 2081700001 resets 0 wall 2332.06 cpu 3441.61

14:34:40 UTC. 350 min elapsed, 129 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.77 39.6 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:34:40+00:00 extend 1160500000 29060 338 [] wall 8107.66 cpu 18581.97

### 2026-12-17 14:34:46 UTC - 101-smooth reduction pilot (350 min elapsed, 129 min left)

At 14:30 both scans were healthy, no hits. From the support argument in smooth101.md isolated indices divisible by 101. Exploratory masks to 50M left 313 representatives, 24 one-prime tails after parity tests and two fixed cases. At 200M the analogous counts were 255,14,2 and one pair with both exponents large. Both fixed cases have predecessor twice a prime beyond 2.4 billion. tails101.py write exported 136 extra positive triples to tails101.csv, including some initial exponent checks. These are unconfirmed pending verification. Plan check_tails101.py by enumerating in increasing order, and a separate replay at nine blocks beyond 50M for these witnesses plus nine possible divisors in (200M,1.13B] for the remaining tails. Wait until pair101 releases memory before further large work. Current headroom around 12 GiB exceeds the reserve but is insufficient to add another large cache. The new tests might shrink the list even if the quadratic family remains.

### 2026-12-17 14:36:05 UTC - 101 checker ready, plan for final two hours (351 min elapsed, 128 min left)

check_tails101.py logic confirms 255 representatives from independent increasing-prime enumeration, 21 treated by parity, 23 fixed above 1074M by crossed divisors, 56 initial exponents treated, 2 fixed survivors and 14 one-exponent rows plus 59^i*101^j with i,j>=4. Need 18 selected terms in extra101.py (9 required and 9 additional). Mask 15 in both live paired workers, hardware 12.12 free, 37.92 commit, GPU 13.81, Awake active. At 2083700000 in pair101 and 1161100000 in continuation. When pair101 finishes first, check bridge_records.py pair101 --write, --match, then & $py -u "$d/extra101.py" collect 2026-12-17T16:03:00Z mask 1 after Memory -PlannedGiB 12. extra101.py write then match and check_tails101.py table. When continuation exits (target 12200 or timed limit 16:22), extend to 12240 using continuation.py on disk, cutoff 16:36. Preserve at least 8 minutes for checks, updating final docs and recording handoff before StopAwake at deadline.

14:36:27 UTC. 352 min elapsed, 127 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 12.73 38.55 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:36:27+00:00 pair101 2083900000 38019 38019 meeting 2083800001 resets 0 wall 2889.47 cpu 4263.17

14:44:11 UTC. 359 min elapsed, 120 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 12.41 38.23 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:44:11+00:00 extend 1165500000 29153 340 [] wall 8678.37 cpu 19855.53

14:46:29 UTC. 362 min elapsed, 117 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.99 39.82 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:46:29+00:00 pair101 2086200000 38019 38019 meeting 2086100001 resets 0 wall 3491.24 cpu 5153.34

14:53:44 UTC. 369 min elapsed, 110 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.28 39.11 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T14:53:44+00:00 extend 1170500000 29267 334 [] wall 9251.23 cpu 21140.73

14:56:13 UTC. 371 min elapsed, 108 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.61 39.44 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T14:56:13+00:00 pair101 2088400000 38034 38034 meeting 2088300001 resets 1 wall 4075.09 cpu 6014.22

15:03:18 UTC. 378 min elapsed, 101 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.31 39.14 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:03:18+00:00 extend 1175500000 29367 338 [] wall 9825.84 cpu 22425.50

15:05:33 UTC. 381 min elapsed, 98 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.48 39.31 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T15:05:33+00:00 pair101 2090500000 38212 38212 meeting 2090400001 resets 0 wall 4634.95 cpu 6844.98

15:12:46 UTC. 388 min elapsed, 91 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 12.7 38.53 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:12:46+00:00 extend 1180500000 29470 340 [] wall 10393.64 cpu 23712.36

15:15:04 UTC. 390 min elapsed, 89 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.61 39.45 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T15:15:04+00:00 pair101 2092600000 38269 38269 meeting 2092500001 resets 0 wall 5205.96 cpu 7668.08

15:22:27 UTC. 398 min elapsed, 81 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.07 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 12.64 38.45 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:22:27+00:00 extend 1185500000 29470 339 [] wall 10974.17 cpu 25009.33

15:25:08 UTC. 400 min elapsed, 79 min left. binary_bridge.py pair101 2026-12-17T16:10:00Z. Worker 9576, mask 15, peak sampled CPU 10.1 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 13.08 38.91 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\binary_bridge.py-134817.txt follows.

    2026-12-17T15:25:08+00:00 pair101 2094900000 38269 38269 meeting 2094800001 resets 0 wall 5810.26 cpu 8564.19

### 2026-12-17 15:26:24 UTC - First 101 pair confirmed, no factor of 3 (402 min elapsed, 77 min left)

binary_bridge.py pair101 finished at block 20951 with status 0, 5865.59 wall and 8643.02 CPU seconds. bridge_records.py pair101 --write, --match and short check all passed. 20974353 composite gaps on 2073100001 through 2095100000, minimum bit length 193. The term at 2095071179=59^3*101^2 has 38269 bits, step 9116 bits, residue 44 mod 72. Does not force the desired exclusion. Second target remains 1223853461, continuous worker at 1187400000. Start & $py -u "$d/extra101.py" collect 2026-12-17T16:03:00Z mask 1 with 12 GiB extra on 22.33 available and 48.15 commit, using the shared mapped operands. Check 18 blocks, then all tails101.csv witnesses and review early or progression exclusions.

### 2026-12-17 15:30:09 UTC - Further density tests on the joint 59,101 powers (405 min elapsed, 74 min left)

The lack of a factor of 3 at the first pair target left a usable 38269-bit term. more101.py proposed witnesses via stored small-divisor flags. check_more101.py write checked every witness against that term, primality, and 475 authenticated blocks, then exported more101.csv. 14589 witnesses at 12366 new primes q>5000 through 400000. Weighting one line of exclusions per active q per class mod 60 reduces the survival factor uniformly to at most 0.948044555. audit_more101.py and the modified check_more101.py check both give 0.083753304 as combined fraction upper, giving J101(X) <= 0.002225313 (log X)^2 + O(log X) whether or not the next divisor removes this term entirely. The first audit used the old exact count with a different residue generator at scale 10^30. The second used line_counts and scale 10^24. All passed. CPU work for the small sieve (24M) took seconds. No need for device transfers. Headroom 19.43 available, 45.21 commit and 13.81 GPU. Current block 11896, 344 left to reach 12240, and additional term at 545029229 divisible by 3 pending check_tails101.py.

### 2026-12-17 15:32:16 UTC - Extra operands confirmed, reducing one-variable rows (407 min elapsed, 72 min left)

extra101.py collect exit 0 in 239.54 s CPU 214.58. Both write and match passed for 18 operands. check_tails101.py table and check passed, including all 116 small terms in 36 blocks. A(545029229) divisible by 3 removes 1587*101^k, leaving 13 one-exponent families among multiples of 101 plus one possible two-exponent family and two individual indices. Check the 13 one-variable rows with positive witnesses for e<=100000, then verify the small values with the literal recurrence instead of the cached first block. Run & $py -u "$d/tails101_orders.py" 2026-12-17T15:52:00Z mask 1. A pilot sieve and order checks on this small range take under 1 GiB, CPU sequential. Reuse the verified logic and counting checks in check_lift.py and mixed_crt.py. No assumption of a complete witness search.

15:32:33 UTC. 408 min elapsed, 71 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.13 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 22.23 48.08 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:32:33+00:00 extend 1191400000 29470 341 [] wall 11580.22 cpu 26449.88

### 2026-12-17 15:37:08 UTC - One-parameter check and growth question (412 min elapsed, 67 min left)

tails101_orders.py completed. check_tails101_orders.py write and second (shared mask 1) both exited 0, no difference between outputs by Compare-Object. Checked 15157 progressions on 13 families. The sum of the upper fractions divided by lower estimates for the corresponding natural logs is at most 0.428800647. Combined with 97-smooth the linear coefficient outside the joint family is at most 0.656712369. No proof of existence from a surviving class. The continuous worker has passed 1194200000, mask 15, RAM 22.47 GiB, commit 48.3, GPU 13.81, Awake active.
Considered whether bounded A(5x)/A(x) could be impossible using locally constant A(2t)/A(t), A(3t)/A(t). A single prime step does give a short interval at its double. Forcing a divisor of 2t-1 and a divisor of t-1 makes the two divisors coprime, so still needs unbounded common factors for this line. The irrational rotation proof in growth.md uses arbitrarily large scales beyond the bounded-ratio interval. No unconditional improvement from this attempt. Next record the 101 enumeration and look for a bound using prime-power terms at shorter spacings.

15:42:28 UTC. 418 min elapsed, 61 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 22.82 48.68 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:42:28+00:00 extend 1198000000 29685 342 [] wall 12175.86 cpu 27959.78

### 2026-12-17 15:43:18 UTC - Stronger progressions for the exponent difference (418 min elapsed, 61 min left)

Found d=128, e=135 with gcd(A(d),A(e))=10080 at t congruent 3713 modulo 8640. A sieve pilot in (x,1.322x] from x=1.2e9 to 13e9 gave minimum 7976 at 1200194753, above sqrt(13^7). Also d=64 e=135 gives 5040 at t congruent 3713 modulo 4320. Use d=190,e=99 (27720) in a union for shorter intervals. The pilot uses ap_growth.py sieve with replaced parameters, affinity 7 within mask 15.
Read Bennett, Martin, O'Bryant and Rechnitzer again [Theorem 1.2 and Appendix A.3](https://arxiv.org/pdf/1802.00085). The direct web tool could not open the auxiliary data. The www endpoint had a TLS name mismatch for Invoke-WebRequest. The valid https://nt.math.ubc.ca/BeMaObRe/ server worked, unlike a harmless extraction error for anchors without href on the author page. Read text tables only using Invoke-WebRequest -UseBasicParsing. c-psi-theta-pi/c_all_rounded.txt SHA-256 ce5d67887f3e95a4b76b5cfcf9037187c0399357d6848a2f24e65cadf03f443c lists c_theta .0010718 and .0010733 at 4320 and 8640. The global b_theta<=1.817557 through 10^12 suffices for the finite intermediate range, so no need for specific b constants. Test 4320 and 8640 separately where possible, with a sieve check by trial-product gcd and a second interval subdivision. An analytic gap for improving the 5q case remains around 10^12 to 10^15. No accepted new exponent gap before the checks.

### 2026-12-17 15:47:34 UTC - Prime certificates and finite gap strategy (423 min elapsed, 56 min left)

continuation.py progress 12000 passed at 15:45 UTC with 1260 additional blocks, 6042370 primes, 186 prime squares, 2889 settled bases and no new composite jump. Thus the prime screen now gives q>1.2e9, the input for the new estimates.
ap_union.py short and ap_union.py (affinity 1) exit 0, 628571+365785+208777 prime witnesses verified via gcd to the trial product in 76.91 s, sieve event counts and a separate common-prime subdivision both passed. For x>=1.2e9 the iteration gives t-j>=8,17,7,13 when p=7,13,17,19 respectively. Uses the published theta estimates and c_theta data including .0008833 at 9405. For p=5, t-j>=10 except possibly 1e12<q<4e14. Try checking Q primes in short subintervals of that gap. For L<=x<=U=floor(1.1 L), primes strictly above U and at most 1.131 L work throughout. Sieve 200000 terms per interval, then check all possible small divisors in a different order. Memory 21.77, commit 47.59, GPU 13.81, Awake active. Use single CPU on mask 1 for the ordered sieve and exact arithmetic controls.

### 2026-12-17 15:50:11 UTC - Gap closed for the tenth power, next stronger target (425 min elapsed, 54 min left)

ap_middle.py 2026-12-17T15:56:00Z passed in 30.61 s, 63 intervals, minimum 22316 primes. Digest be482d75779008c0dae62f73809596eee26a36278bc273ae61dde1ce2505bafe. Thus 10 is a lower bound for t-j in the 5q case at every q above the prime screen. Both the progression sieve and the alternative divisor loop agreed.
Try 27721 times growth on scale 2.236 instead, which would imply 11. The progression R, t=5891 mod 9405, provides gcd 27720. With c_theta<=.000884, x>=10^32 should be enough analytically. Try a union of classes below 10^13. Between 10^13 and 10^32, for each short interval find t=1+95*r*v where r is prime, 95r>sqrt(t) and t=50 mod 99. Prove primality directly from ord_p(2) for every p dividing t by testing a Fermat equality and three gcds. CPU for sequential certificate checking and nonstandard 107-bit modular powers. Check cost and range in a pilot before adoption.

### 2026-12-17 15:51:10 UTC - Large-prime pilot (426 min elapsed, 53 min left)

ap_large.py pilot 2026-12-17T15:54:20Z passed six representative intervals including both endpoints. For each, 27721 distinct t have 2^(t-1)=1 mod t. For each f in {5,19,r} the gcd of 2^((t-1)/f)-1 with t is 1. Verify r by trial division even though nextprime supplied it. Under 7 seconds per sample, 508 intervals total. Run ap_large.py resume 2026-12-17T16:20:00Z (mask 1, within mask 15 of the paired job). Produce ap-large.csv under scratch, then check independently before use. 22.28 GiB free, 48.11 commit, GPU 13.81, Awake active.

15:52:30 UTC. 428 min elapsed, 51 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.9 47.7 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T15:52:30+00:00 extend 1204400000 29779 342 [] wall 12777.45 cpu 29464.73

### 2026-12-17 15:53:45 UTC - Two small-range checks agree (429 min elapsed, 50 min left)

ap_small.py gpu and write 2026-12-17T16:01:00Z passed with mask 2. RTX 5080 marked multiples of every possible divisor, CPU controls on the first and every 40th interval agreed, and separate CPU prime sieve matched every full union digest and count. 167 bands through 10^13, times 7.85 and 18.32 s. ap_large.py through band 166, paired scan through 1204900000. RAM 21.8, commit 47.6, GPU 13.81 free. Additional target 36001 at scale 2.6 via d=104,e=315, c_theta(16380)=.0023719. This could improve 7q and 19q. Use the same checks and verify both large ledgers independently with GMP order tests.

### 2026-12-17 15:58:54 UTC - Second pilot, direct GMP checks, union lemma (434 min elapsed, 45 min left)

ap_small.py gpu and write --wide passed 65 intervals in 4.3 and 10.77 s, smallest union 36077. The narrow run minimum was 27731. ap_large.py pilot --wide stopped on the bound for trial primes near 10^32 because 12 million no longer suffices for D=52. Raised it to 16 million only in this branch. All six pilot intervals then passed. Compiled ap_orders.c via the local Lean clang with libgmp. check_ap_large.py pilot on the first 279 available rows tested bands 1,140,279, matching the Python search via direct powers, a different CRT formula and a segmented r sieve. Await first full search before a full independent check and the second search.
For the union argument tested a scratch lemma taking the earlier step as an argument, in .local/a211384-dec16/APTest.lean. Direct dot-sourcing of local-lean.ps1 was blocked by policy in the pilot and was redundant since the toolchain bin was already in PATH. The minimal imports lacked unqualified add_mul. After qualifying Nat.add_mul and Nat.one_mul, the scratch implication compiled via lake env lean. This is a pilot only. Check the actual new statement with .\lab.cmd Verify oeis-a211384 after the large recurrence process finishes. Awake active, memory 21.67, commit 47.48, GPU 13.81.

### 2026-12-17 16:01:17 UTC - Threshold and reproduction checks (436 min elapsed, 43 min left)

ap_bounds.py .local/a211384-dec16/c_all_rounded.txt matched the source digest and both c_theta values. The published bound for x>=10^32 gives more than 10^24 primes per interval for each pair, using rational estimates. With the finite ranges still being verified the planned gaps for p=5,7,13,17,19 are 11,9,20,8,14. The first search is past band 416 of 508 with distinctness and three divisors checked for each t. Run check_ap_large.py write after completion, then ap_large.py resume with --wide and check_ap_large.py write with --wide. Existing extended_bounds.py without parameters still prints the earlier results. The new --wide flag follows the UTC cutoff. Recurrence at 1209400000. Next milestone 1223853461. Sleep request active, 22.42 GiB free, commit 48.25, GPU 13.81.

16:01:16 UTC. 436 min elapsed, 43 min left. ap_large.py resume 2026-12-17T16:20:00Z. Worker 12756, mask 1, peak sampled CPU 5.89 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21 46.83 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\ap_large.py-155110.txt follows.

    Through 421 57089420287727232358048365004 605.44

16:01:46 UTC. 437 min elapsed, 42 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.36 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.76 47.61 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T16:01:46+00:00 extend 1209800000 29779 178 [[34781, 2, 34]] wall 13333.47 cpu 30829.77

### 2026-12-17 16:06:06 UTC - First large ledger complete (441 min elapsed, 38 min left)

ap_large.py resume exit 0 in 875.54 seconds, all 508 bands. Last prime record ends at 10^32 for the covered x variable. Check the full ledger with check_ap_large.py write 2026-12-17T16:21:00Z on mask 1, then proceed to --wide. Available RAM 22.21, commit 48.08, GPU 13.81, Awake active. The recurrence has reached 1212200000.

### 2026-12-17 16:09:49 UTC - 14,082,268 prime certificates replayed (445 min elapsed, 34 min left)

check_ap_large.py write passed all 508 bands in 209.66 seconds, stored ap-large.csv. Together with both small checks and the published estimate this gives 27721 times growth at 2 floor(1.118x), x>=1.2e9, hence exponent increases >=11,20,8 for p=5,13,17. Now ap_large.py resume 2026-12-17T16:28:00Z --wide. Processor mask 1. Available 22.35, commit 48.21, GPU 13.81, Awake active. Recurrence at 1214500000. The alternative scale is relevant to p=7 and 19.

16:11:18 UTC. 446 min elapsed, 33 min left. continuation.py extend 12200 2026-12-17T16:22:00Z. Worker 15612, mask 15, peak sampled CPU 16.69 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.82 47.65 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-121932.txt follows.

    2026-12-17T16:11:18+00:00 extend 1215500000 29779 343 [] wall 13905.25 cpu 32270.61

### 2026-12-17 16:16:16 UTC - Second large search done (451 min elapsed, 28 min left)

The 204 bands for 36001 are complete in 369.82 s, mask 1. Run check_ap_large.py write 2026-12-17T16:27:00Z --wide, then ap_bounds.py and check statements against the exact constants. Small CSV comparisons now accept LF or CRLF on Windows. The scratch handoff points to the latest work. Recurrence progress 1218300000, 17 blocks before its first planned stop. Next restart continuation.py extend 12300 2026-12-17T16:34:30Z on mask 15. Export only through the last completed pair, leaving almost ten minutes for verification and reporting. Awake active, 22.07 GiB free, commit 47.94, GPU 13.81.

### 2026-12-17 16:18:03 UTC - Second direct replay and growth calculation (453 min elapsed, 26 min left)

check_ap_large.py write 2026-12-17T16:27:00Z --wide exited 0 after 92.51 s. 7344204 certificates checked for 204 intervals. In total 21426472 certificates over the two large ranges. ap_bounds.py confirmed continuity, the small ledger counts and exact arithmetic for both analytic intervals and five applications. Wrote ap-union.md with the proof and scope, including Theorem 1.2, supplement and primality proof. This remains a computational proof with an informal analytic component, no independent-agent review. The full Lean run for the finite implication still awaits memory.

### 2026-12-17 16:18:59 UTC - Continuous pair completed through 1,220,000,000 (454 min elapsed, 25 min left)

continuation.py extend 12200 finished successfully in 14348.05 s elapsed, CPU 33359.91 s, peak sampled CPU 16.36 percent for this worker. Memory -PlannedGiB 39 passed with 54.34 free, 54.75 commit, GPU 13.81, Awake active. Run continuation.py extend 12300 2026-12-17T16:34:30Z with mask 15, stopping at the previous complete pair at cutoff. Include special tracked terms near 59^4*101. If complete through block 12239, check the modulus against the two authenticated operands. Then run write, match, check, archive_summary and extended_bounds against the actual stop. Start full Lean verification after worker exit.

### 2026-12-17 16:19:54 UTC - Closing status refresh (455 min elapsed, 24 min left)

Read-only refresh of https://lefttosolve.com/p/oeis-a211384 and the root and H3 APIs. Root solution null. H3 solved false, solution null. https://wiki.lefttosolve.com/api/frontier/oeis-a211384 reports openNeeded=5, settled=false and disproved=false. Direct web open of OEIS failed at this refresh. The earlier check in this run and the public problem page agree. No tracker or repository submissions. Recurrence restart from 12200 initialized successfully. RAM 22.17, commit 48.0, GPU 13.81, Awake active.

### 2026-12-17 16:27:23 UTC - The next 101-smooth term (463 min elapsed, 16 min left)

continuation.py progress 12240 passed. A(59^4*101) has 29929 bits, residue 16 modulo 72 and a 6989-bit gap. The simple factor of three fails. The two-exponent family survives. Together with the other new term the finite obstruction now reaches d=3586477780. Among primes up to 100000 the only prime dividing this new term and missing from A(59^3*101^2) is 431. Of 253 divisibility-minimal e<=100000 with 431 dividing A(e), 10 admit 2520 as a period for both generators. The small prime class search produced three additional choices but they share q with prior rows. Test unused primes q>5000 with 2q+1 prime through the retained blocks and either e=2q+1 or twice that prime, using the small shared primes and 431. One line per q suffices. 21.84 GiB host free, commit 47.7, GPU 13.81 and Awake active. Sequential CPU, mask 1 for table reads and exact arithmetic.

16:28:38 UTC. 464 min elapsed, 15 min left. continuation.py extend 12300 2026-12-17T16:34:30Z. Worker 11180, mask 15, peak sampled CPU 16.5 percent. Active for oeis-a211384-divisibility-sequences. AvailableRamGiB CommitHeadroomGiB WorkerReady --------------- ----------------- ----------- 21.92 47.77 True. Index : 0 Device : NVIDIA GeForce RTX 5080 FreeGiB : 13.81 LoadPercent : 0 MemoryReady : True. Latest progress from .local\a211384-dec16\continuation.py-161859.txt follows.

    2026-12-17T16:28:38+00:00 extend 1225800000 29929 344 [] wall 578.73 cpu 1411.55

### 2026-12-17 16:30:05 UTC - Additional congruences checked three ways (465 min elapsed, 14 min left)

safe101.py first stopped with a sieve slice-length error before any search. Corrected the length formula. The write run then screened 500 blocks and checked divisibilities in 492 blocks for 50329 distinct q above 400000, including 223 uses of 431. An independent primality check with SymPy on all q and 2q+1 plus a 32-way product tree gave numerator and denominator lengths 1156084. Integrated this product check and reran safe101.py table 2026-12-17T16:33:30Z successfully. The exact product and both rounded computations agree on upper fraction 0.082869748 and quadratic coefficient 0.002201837. Updated smooth101.md, queue.md and problem.md. The d=59^2*101^3 candidate is beyond the existing operand range. No linear bound obtained for the full 101-smooth class.

### 2026-12-17 16:34:54 UTC - Cutoff at 12,296 blocks, final checks (470 min elapsed, 9 min left)

continuation.py extend 12300 2026-12-17T16:34:30Z planned pause through 1229600000, exit 0. Actual completed record count confirmed separately, 1556 new blocks. Last checkpoint at 930.33 wall seconds, 2305.34 CPU. Do not credit the remaining four planned blocks. Memory -PlannedGiB 18 passed at 54.33 available and 54.73 commit. GPU 13.81, Awake active. Check the full union lemma via .\lab.cmd Verify oeis-a211384 -PlannedGiB 16 to verify16.txt, and run continuation.py write/match/check 12296 with archive_summary.py 12296, extended_bounds.py 12296, check_tails101.py check, both using subsets of mask 7.

### 2026-12-17 16:36:42 UTC - Archive confirmed (472 min elapsed, 7 min left)

continuation.py write, match and check 12296 all exited 0 with 1556 new block rows and 234 new power residues. The extension added 7456932 prime indices and 224 prime squares. New minimum composite gap 2156800334259981611408116901386985588205100263202 at 1142237209. archive_summary.py 12296 confirmed ordered SHA-256 adec88f6215bef16e19825590a97c11b61bcbc1efa182df6fa0a41da50edcef0 with 61869267 prime indices, 1167730732 composites and 3737 prime squares. No new composite jump. 2916 complete prime bases, breakdown 2875/35/6 by first exclusion at exponent 2/3/4. extended_bounds.py 12296 now gives j>=10661, t>=10672 if p=5. check_tails101.py check passed. A documentation helper found two audit_pairs101.py lines where it expected one, so inserted the commands at the first one only. Reproduction notes, queue, summary and tables updated. Wrote replay101.py to check a full block using a third arithmetic implementation after Lean. Memory -PlannedGiB 39 was briefly false while Lean ran. No heavy replay launched in parallel.

### 2026-12-17 16:36:56 UTC - Full Lean compile and third recurrence check (472 min elapsed, 7 min left)

.\lab.cmd Verify oeis-a211384 -PlannedGiB 16 exited 0 in 99.63 seconds. All 115 earlier Lean types unchanged, 116 axiom reports matched expectations exactly. Inspected progression_union in verify16.txt, including t prime, n<t<=y, both divisibilities, H<=gcd+1, and conclusion min H S.card * a n <= a(2*y). Its axioms are propext, Classical.choice and Quot.sound. LF source SHA-256 3275eb67fcac05d40d470c6df89c6f7b843b8e8c0e15f1a939056e331699e4a9. Check the audit display for differences due to qualified names. Available RAM 54.28, commit 54.69, GPU 13.81, Awake active. Start replay101.py 2026-12-17T16:42:45Z on mask 7 with 39 GiB planned. Compare Python integer lcm, residue increment, minimum gap, block digest, prime count and four terms against the paired block, sharing seed and authenticated inputs.

### 2026-12-17 16:37:42 UTC - Lean statement and axiom audit (473 min elapsed, 6 min left)

All 115 previous verbatim statement blocks matched the Lean output. A one-sided name abbreviation in the display comparison had flagged 26 for inspection. Comparing the unmodified strings removed those spurious flags. After adding the new type, the dictionary of all 116 exact statements in lean-audit.md equals the dictionary from verify16.txt. 113 use propext, Classical.choice and Quot.sound, two use propext alone and one uses no axioms. The new theorem is Lean-verified locally under the recorded hypotheses. No numerical inputs or full conjecture verification implied. git diff --check returned 0 with newline conversion advisories only.

### 2026-12-17 16:38:42 UTC - Python replay matched the full block (474 min elapsed, 5 min left)

replay101.py 2026-12-17T16:42:45Z succeeded in 77.71 seconds, CPU 84.28. Checked 4833 primes, exact block and endpoint hashes, minimum composite step and all four terms near 1223853461. The four prior bridge_records.py short checks and safe101.py check against the newly exported data also passed. Generalized replay101.py to support --pair for the other input at 2095071179. Run replay101.py 2026-12-17T16:43:15Z --pair with same 39 GiB plan, memory 54.27 free, commit 54.68, GPU 13.81, Awake active. This is an independent arithmetic replay with shared operands and prior seed.

### 2026-12-17 16:41:00 UTC - Second 101-smooth replay and uniform growth (476 min elapsed, 3 min left)

replay101.py --pair passed in 113.18 wall seconds, CPU 131.95. It recovered 4698 prime indices, minimum gap, all four terms and both hashes. Both Python replays rely on the same earlier seeds and inputs as the paired scans. ap_bounds.py also passed the added exact integer comparison for A(y)/A(x) > (y/x)^12.71/27721 whenever y>=x>=1200000000. Checked all new jump and power fields, the 1556 seed links, and composite counts from the four bridge ledgers independently. Resume notes updated. Remaining checks are regression of the common prime-generation code against sample hashes in both modes after parameterizing it, formatting, links and final worker status. Memory 54.19, commit 54.6, GPU 13.81, Awake active.

### 2026-12-17 16:43:27 UTC - Regression and handoff checks (479 min elapsed, 0 min left)

All twelve sample bands regenerated by the shared ap_large.py code matched the two stored digest files. ap_small.py cpu repeated all 167 and 65 interval checks after parameterization, exit 0. check_more101.py check, audit_more101.py, safe101.py check and mixed_crt.py agreed on the 0.002201837 and 0.227911722 bounds. extra101.py match, check_tails101.py table and check_tails101_orders.witnesses confirmed the 18 larger operands, 116 smaller terms, and 15157 progressions in 13 groups. All 373 local file links checked, 39 changed Python files parsed, git diff --check passed. No campaign scientific worker remained at this checkpoint. Run a last separate segmented sieve for prime counts in each added block. RAM 54.2, commit 54.62, GPU 13.81, single CPU, no large buffer.

### 2026-12-17 16:43:50 UTC - Results and limitations at close (479 min elapsed, 0 min left)

Independent segmented sieving in batches of 50 blocks matched both the prime and prime-square counts in each of the 1556 new records through 1229600000. Verified the Proof.lean SHA-256 again, no change. No active Python, Lean, Lake or Clang workers for this campaign. Host 54.2 GiB available, 54.61 commit, GPU 13.81. No submissions or paid requests.
Mathematical status. The conjecture and H3 are open. Only 10 and 25 in the continuous range, no additional composite unit jumps in the three disjoint higher ranges. Five new Lean-verified statements, separate numerical evidence, analytic arguments self-reviewed. Gaps between covered ranges remain open. The new growth restrictions leave higher exponents possible. The exact term at 59*73^4 excludes its odd multiples. The tests at 59^4*101 and 59^3*101^2 leave the two-variable family open. Next proof target is the simultaneous prime powers at q and 5q with the predecessor constraint, per queue.md. For future finite checks resume.md records the exact endpoint and restart command.
Tool status. The memory guard stopped an early run at 10852 blocks and it resumed after memory recovered. The earlier pilot and checker errors were corrected and the successful reruns documented separately. Direct OEIS access failed during the late status refresh. The tracker and Wiki checks succeeded. No unresolved tool failure affected the claimed bounds.

### 2026-12-17 17:50:29 UTC - Closed

The last timed checks at 16:44:01 UTC showed StopAwake and AwakeStatus inactive, zero campaign research workers and git diff --check exit 0. Elapsed to that checkpoint from 08:44:20 was 7 h 59 min 41 s. During the final handoff edit the next clock reading jumped to 17:50:18 UTC. The Windows clock confirmed the jump and AwakeStatus remained inactive. No research was performed during that unaccounted interval, which is excluded from the work time. The requested deadline was 16:44:20 UTC. No background work remains.

## 2026-12-17 17:57:02 UTC - Thirteen-hour continuation

Start 2026-12-17T17:57:02Z, 46,800 seconds, deadline 2026-12-18T06:57:02Z. OpenAI in this session, self-review. Awake active PID 7156. No other research workers seen. Resume H3 at the simultaneous powers question and the effective growth gap. The paired prefix ends at 12296 blocks. See queue.md for related targets. No submissions or paid requests authorized.

### 2026-12-17 17:59:42 UTC - Readiness, tracker and next finite test (2 min elapsed, 777 full min left)

.\setup.cmd Check, Local and Test each returned 0. Lean demo printed only propext, Classical.choice and Quot.sound. https://oeis.org/A211384/internal revision 29 in search results still states Lowell's conjecture (direct OEIS page open failed). https://lefttosolve.com/p/oeis-a211384 and https://wiki.lefttosolve.com/api/frontier/oeis-a211384 checked. At 17:58 UTC https://lefttosolve.com/api/problems/ returned no solution for the root and each of five Wiki leaves, including oeis-a211384.R1.H1.R1.H2.R1.H3. No failure items surfaced for root or H3. No full proof found in ID searches. Local H3 equivalence and the simultaneous powers remain the priority. A text encoding issue in the resume header edit was corrected and the diff checked.
Pilot continuation.py extend 12500 2026-12-17T19:05:00Z, same immutable inputs and continuation.jsonl, preserving the prior CSV snapshot. Test for composite unit gaps, prime-power hits and new all-exponent witnesses. Stop if an event occurs. Prior algorithms reviewed. Sequential exact GMP with shared inputs, mask 7 of 16, no CPU quota beyond affinity. CPU 5% before launch, Memory -PlannedGiB 40 passed 52.47/54.22, RTX 5080 14.11 GiB free 1%, NVRTC 13 available, nvcc absent. Save GPU work for independent suitable filters. Awake active.

### 2026-12-17 18:03:50 UTC - Two precursor restrictions and a moment argument (6 min elapsed, 773 full min left)

Paired worker at 1231300000 (30007 bits), wall 219.33 CPU 449, mask 7. Memory 20.65 / 47.21, GPU 14.11 free 1%, Awake active. Restart continuation.py extend 12500 2026-12-17T19:05:00Z before cutoff. The bounded local ratio rotation approach to effective H3 stalled. A log interval of length log 5 is shorter than the rotation interval log 6 of growth.md. Even over log 6, discrete jumps in the limiting ratios do not force an unbounded multiplier. Single doubled prime increments with 2t-1 restricted still require unbounded common factors, as in the earlier log. No claim those ratios stay bounded.
New proof candidate inspired by all-factors.md, harmonic.md and interval-sieve.md. Count reciprocal mass of prime-power jumps up to X, L=1+log log X. Split by largest prime q in [Y,2Y). In a single color class S all factors of m=n/q are supported on S through 2Y. For every prime s in S the residues q=1 and mq=1 mod s are forbidden. Bound the k-th moment of the harmonic mass of allowed m at q by sieving q for k different m's, k about log L. Greedily keep tuples with small total reciprocal mass of collision primes s>W=L^12. Estimate pair collisions using a largest prime factor >s^2 or a smooth number bound. The cost at small primes can be kept bounded outside few exceptional classes, which carry little total q-mass. Try for O(L), improving O(L^2) from summing the pointwise sieve and including higher multiplicities. Self-review needed before acceptance.

### 2026-12-17 18:07:28 UTC - Moment draft and scan slowdown (10 min elapsed, 769 full min left)

Draft jump-mass.md gives O_h((2+log log X)^h) harmonic mass for coprime pairs with at most h term factors. Separate the class of the largest prime from the h-1 other representatives. A first attempt charged the cutoff losses to the largest-prime class alone. That would ignore the shared classes in all moment estimates. Keep the factor P_0 for those classes and sum it with weights 1/b instead. Tiny classes require restricting tuple weights to m with a factor from that class or dropping the whole class from the tests. Repeated m's below W are removed first. Pending review including the single-base refinement.
At 18:06:55 block 12325 had 2446/4783 prime-index fallbacks after the 30000-bit threshold, no event. Time per block roughly doubled. No mathematical failure. Memory 21.33/47.86, GPU 14.11 free 1%, Awake active, CPU 820.36/432.52 under mask 7. Next test a larger exponent table for the second filter, keeping exact positive controls. Continue same extension until the cutoff or 12500.

### 2026-12-17 18:09:52 UTC - 40960-bit filter and resume at 12332 (12 min elapsed, 767 full min left)

Cooperative pause through 1233200000, exit 0, 36 new blocks. Removed the marker after the worker exited. Built auditstream40960.dll with -DSEGMENTED -DLONG_SCREEN and the documented Clang/GMP invocation. The 1280-digit screen has 172 small primes and a final exponent of 4099. prime_screen.py used mask 8 within pool 15. On RTX 5080, NVRTC SM120, CPU and CUDA flags identical on 4928 deterministic rows, including all 63 prime-power controls, 1646 fallbacks. CPU 0.07483 s vs GPU 0.01381 including transfers, startup 0.41226 s. First 128 compared with Python. Max sum <2^63. RAM/commit 53.02/54.11, Memory -PlannedGiB 43 passed, GPU -PlannedGiB 1 passed 14.11 free 0%, Awake active.
Next run from project root, (Get-Process -Id $PID).ProcessorAffinity=7 then & .\.local\venv\Scripts\python.exe campaigns/oeis-a211384-divisibility-sequences/continuation.py extend 16500 2026-12-18T06:22:00Z --gpu. Output .local/a211384-dec16/dec17-long.txt. First and every 50th CUDA block rechecked by CPU, busy-device CPU fallback, Python verifies all survivors, separate exact GMP direct path as before. Stop at any hit or disagreement. Check actual count in continuation.jsonl before using progress/append/match/check, no credit for planned endpoint. Long worker checkpoint every 100k.

### 2026-12-17 18:11:33 UTC - Paired scan (14 min elapsed, 765 full min left)

Paired scan through 1233700000 (30042 bits). No flagged hits through this checkpoint. Wall 95.29 s, CPU 166.55 s, mask 7. RAM/commit headroom 19.98/46.22 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 18:13:22 UTC - Review of the reciprocal sum proof (16 min elapsed, 763 full min left)

Self-review of jump-mass.md, informal proof. For fixed h≥1 the reciprocal sum through X over n with coprime consecutive terms and omega(A(n))≤h is O_h((2+log log X)^h), saving one factor of log log X over integration of interval-sieve.md. For jumps to powers of one fixed prime the stronger bound is O((1+log log L) log L), L=2+log log X. Check of the short final prime range used the additive difference estimate in all-factors.md. Proof review covered q=2, b=1, powers of q in m, repeated prime factors, S absent from m, the diagonal excluded in (4), Z<W and the case of classes contributing few primes. In (4) the smooth tail includes the larger member only, prior to summing 1/a. For (5) the complete-period normalized weights have absolute value ≤1 and the logarithmic error is O((k+k²)/W). The complementary sifted set of m depends on q, but the proof only uses (4) for unrestricted m and a lower bound on the retained mass. For the final sum the k cutoff is charged to S alone, the other classes to P_0 via (9). This result is consistent with primes alone having harmonic mass of order L in the enlarged one-color count. The theorem does not resolve isolated H3 examples. No novelty claim. .\lab.cmd Run oeis-a211384 -PlannedGiB 1 passed the 10000-term check on mask 8. First 4752 live sieve flags matched, GPU 0.0151 versus CPU 0.2304 seconds, no discrepancy.

### 2026-12-17 18:20:42 UTC - Paired scan (23 min elapsed, 756 full min left)

Paired scan through 1239500000 (30189 bits). No flagged hits through this checkpoint. Wall 640.75 s, CPU 1472.30 s, mask 7. RAM/commit headroom 20.61/46.82 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 18:29:43 UTC - Paired scan (32 min elapsed, 747 full min left)

Paired scan through 1245200000 (30189 bits). No flagged hits through this checkpoint. Wall 1182.27 s, CPU 2748.39 s, mask 7. RAM/commit headroom 20.54/46.43 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 18:38:49 UTC - Paired scan (41 min elapsed, 738 full min left)

Paired scan through 1251000000 (30189 bits). No flagged hits through this checkpoint. Wall 1729.50 s, CPU 4053.45 s, mask 7. RAM/commit headroom 20.39/46.28 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 18:47:51 UTC - Paired scan (50 min elapsed, 729 full min left)

Paired scan through 1256800000 (30189 bits). No flagged hits through this checkpoint. Wall 2275.53 s, CPU 5359.28 s, mask 7. RAM/commit headroom 20.68/46.58 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 18:48:24 UTC - First archive expansion (51 min elapsed, 728 full min left)

On mask 8 continuation.py append/match/check 12568, archive_summary.py 12568 and extended_bounds.py 12568 returned 0. The 12296-block prefix matched before appending. Through 1256800000, 63168312 primes, 1193631687 composites, 3776 prime squares, 2950 all-exponent bases (2909,35,6 at exponents 2,3,4). Ordered SHA-256 a8d00464b62df40b81b1c53ac9e2dad26bf44a060970ada3f03c565a6484eb5f. New j≥10754 for base 7. First five live GPU controls matched, including transfers GPU 15–30ms and CPU 227–377ms. No new event. Keep extending the same paired ledger. RAM/commit 20.49/46.37, GPU 13.82 free, Awake active.

### 2026-12-17 18:52:20 UTC - Starting the 101-smooth singleton test (55 min elapsed, 724 full min left)

Newly covered 1,247,400,000 contains all proper-divisor terms through the block containing q=2494751459. The predecessor of 4989502919 is 2q, and q-1 is twice 1247375729. The other isolated case is not yet in reach. No general upper bound for log A(x) followed from the single largest forced intersection subtraction. For a putative linear profile the residual coefficient can still diverge as the sum of prime reciprocals. Repetition of a prime-sized interval through an integer dilation and a smaller dilation loses an endpoint when passing down. No contradiction to bounded multipliers.
Compiled binary_filter3000.dll and cascade3000.dll with the Clang flags in reproduce.md. singleton_bounds.py gpu 1 2026-12-17T19:00:00Z checked the initial exponents on 3473 blocks (21475 to 24947 inclusive), using a GPU odd sieve through 2494800000. CPU and GPU matched on 11 complete blocks, CPU 0.02921 vs GPU 0.00104 with transfers, startup 0.614 s and total wall 1.35 s. Maximum 63032. Try singleton_bounds.py refine 1 40900 24924 2026-12-17T19:10:00Z. Aim to find a recent large modulus to reconstruct q, or quantify the missing suffix. Independent ascending and descending shared deductions from bridges.md, matching the GPU digest first. Uses mask 8, shares the existing mapped files with the main worker on 7. RAM/commit 20.65/46.56, Memory -PlannedGiB 9 passed. GPU 13.82 free load 0% before the sweep.

### 2026-12-17 18:53:50 UTC - Singleton pilot and full upper bound pass (56 min elapsed, 723 full min left)

singleton_bounds.py refine 1 40900 24924 2026-12-17T19:10:00Z exited 0 in 65.81 s, CPU 65.14. Last 24 blocks through 2494800000 give 1978 retained upper exponents, peak 41553 at 2494583910, 167549 before q. Only 10 before q reach 41400 in that sample. These are upper bounds on log moduli, not verified reset locations. Memory 20.36/46.23, GPU 13.82 free 1%, Awake active. Extend singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8. Recheck all coarse GPU block digests and both refinement orders through the gap after the binary bridge. The main paired worker continues on mask 7.

### 2026-12-17 18:57:35 UTC - Paired scan (60 min elapsed, 719 full min left)

Paired scan through 1262400000 (30397 bits). No flagged hits through this checkpoint. Wall 2850.39 s, CPU 6738.70 s, mask 7. RAM/commit headroom 18.16/43.98 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:03:38 UTC - Isolated predecessor checkpoint (66 min elapsed, 713 full min left)

2026-12-17T19:03:33+00:00 24600 kept 41970 (41894, 2477505030) wall 582.03 cpu 580.95 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 17.88/43.69, GPU free 13.82 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 19:06:36 UTC - Paired scan (69 min elapsed, 710 full min left)

Paired scan through 1267400000 (30397 bits). No flagged hits through this checkpoint. Wall 3396.50 s, CPU 8054.62 s, mask 7. RAM/commit headroom 17.56/43.36 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:12:40 UTC - Isolated predecessor checkpoint (75 min elapsed, 704 full min left)

2026-12-17T19:11:47+00:00 24300 kept 42257 (41894, 2477505030) wall 1076.24 cpu 1073.75 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 19.06/44.87, GPU free 13.82 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 19:15:42 UTC - Paired scan (78 min elapsed, 701 full min left)

Paired scan through 1272300000 (30397 bits). No flagged hits through this checkpoint. Wall 3934.00 s, CPU 9356.86 s, mask 7. RAM/commit headroom 17.75/43.53 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:21:41 UTC - Isolated predecessor checkpoint (84 min elapsed, 695 full min left)

2026-12-17T19:21:08+00:00 23950 kept 42366 (41894, 2477505030) wall 1637.09 cpu 1633.45 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 18.25/44.03, GPU free 13.82 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 19:24:43 UTC - Paired scan (87 min elapsed, 692 full min left)

Paired scan through 1277300000 (30397 bits). No flagged hits through this checkpoint. Wall 4481.44 s, CPU 10686.89 s, mask 7. RAM/commit headroom 17.72/43.49 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:30:43 UTC - Isolated predecessor checkpoint (93 min elapsed, 686 full min left)

2026-12-17T19:29:55+00:00 23600 kept 42366 (41894, 2477505030) wall 2164.04 cpu 2159.23 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 18.07/43.87, GPU free 13.82 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 19:33:45 UTC - Paired scan (96 min elapsed, 683 full min left)

Paired scan through 1282300000 (30435 bits). No flagged hits through this checkpoint. Wall 5031.07 s, CPU 12016.12 s, mask 7. RAM/commit headroom 18.41/44.17 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:42:03 UTC - Isolated predecessor checkpoint (105 min elapsed, 674 full min left)

2026-12-17T19:41:54+00:00 23100 kept 42366 (41894, 2477505030) wall 2883.39 cpu 2876.92 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 17.61/43.38, GPU free 13.82 load 1%, Awake active. Suffix remains unverified.

### 2026-12-17 19:42:46 UTC - Paired scan (105 min elapsed, 674 full min left)

Paired scan through 1287200000 (30472 bits). No flagged hits through this checkpoint. Wall 5567.71 s, CPU 13331.02 s, mask 7. RAM/commit headroom 18.04/43.83 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 19:51:09 UTC - Isolated predecessor checkpoint (114 min elapsed, 665 full min left)

2026-12-17T19:50:55+00:00 22700 kept 42366 (41894, 2477505030) wall 3424.70 cpu 3416.94 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 18.16/43.93, GPU free 13.82 load 1%, Awake active. Suffix remains unverified.

### 2026-12-17 19:51:47 UTC - Paired scan (114 min elapsed, 665 full min left)

Paired scan through 1292000000 (30590 bits). No flagged hits through this checkpoint. Wall 6109.26 s, CPU 14615.44 s, mask 7. RAM/commit headroom 18.03/43.79 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 20:00:10 UTC - Isolated predecessor checkpoint (123 min elapsed, 656 full min left)

2026-12-17T19:59:47+00:00 22250 kept 42366 (41894, 2477505030) wall 3956.18 cpu 3947.28 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 18.3/44.07, GPU free 13.82 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 20:00:48 UTC - Paired scan (123 min elapsed, 656 full min left)

Paired scan through 1296900000 (30590 bits). No flagged hits through this checkpoint. Wall 6653.56 s, CPU 15934.78 s, mask 7. RAM/commit headroom 18.17/43.93 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 20:09:16 UTC - Isolated predecessor checkpoint (132 min elapsed, 647 full min left)

2026-12-17T20:08:18+00:00 21800 kept 42366 (41894, 2477505030) wall 4467.32 cpu 4457.08 in first. Resume singleton_bounds.py refine 1 40900 21475 2026-12-17T21:20:00Z on mask 8 if interrupted. RAM/commit 17.88/43.65, GPU free 13.82 load 1%, Awake active. Suffix remains unverified.

### 2026-12-17 20:09:50 UTC - Paired scan (132 min elapsed, 647 full min left)

Paired scan through 1301700000 (30590 bits). No flagged hits through this checkpoint. Wall 7187.16 s, CPU 17212.81 s, mask 7. RAM/commit headroom 18.4/44.17 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 18:09 UTC command if interrupted. CSV export pending.

### 2026-12-17 20:14:23 UTC - Completed upper bounds for q=2494751459 (137 min elapsed, 642 full min left)

Both refinement orders and coarse hash comparison passed all 3473 blocks. Full ledger .local/a211384-dec16/singleton-refine-24948-40900.jsonl has 42366 retained pairs, top 41894 at 2477505030. Wall 4811.40 CPU 4800.38 on mask 8. Built wide3000.dll and auditstream3000.dll with the previously documented flags for wide and auditstream and increased index guards (uint32 indices, ≤3 billion). singleton_bridge.py bounds 1 40900 24775 gives upper seed with 41795 bits, 19505 retained pairs before block 24775, 23218584 initial refinements. Main scan at 1304100000. Mask 8, Memory -PlannedGiB 12 passed at 20.70/46.51, GPU 13.82 load 0%, Awake active. Run singleton_bridge.py collect 1 2026-12-17T20:40:00Z 2477505030. Determine exact modulus, the two factors at q-1 and n's maximal proper divisor terms. No claim for q yet.

### 2026-12-17 20:17:04 UTC - Decision to reconstruct from block 24698 (140 min elapsed, 639 full min left)

singleton_bridge.py collect 1 2026-12-17T20:40:00Z 2477505030 matched the archived input blocks. CPU 133.41 wall 134.91, exit 0. Actual modulus 41638 bits at 2477505030 and 30190 at q-1. Thus starting the upper simulation with 41795 bits at block 24775 could fail to meet. Earlier high exponents are not necessarily actual large steps. Choose block 24698 (upper 41561 bits, 3183 retained among 22406034 refinements). Test for equality by the last block, no assertion of a forced reset yet. Temporarily pause the paired prefix via its cooperative marker. Host free 21.24, commit 47.03, GPU 13.82, Awake active.

### 2026-12-17 20:17:26 UTC - Prefix paused at 13057, singleton recovery (140 min elapsed, 639 full min left)

Paired prefix exited 0 at 1305700000. Wall 7626.17 CPU 18273.91. All 15 GPU comparisons matched. Removed only this run's pause marker. Memory -PlannedGiB 45 passed 53.77/54.37. GPU 14.11, Awake active. Start singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7. Use 250 blocks. The predictions are provisional until the two trajectories agree and the hashes have been checked. Separate export of the 13057-block continuous ledger on mask 8.

### 2026-12-17 20:19:06 UTC - Reverse pass guard fixed, archive checked (142 min elapsed, 637 full min left)

Tool failure, not a counterexample. singleton_bridge.py recover failed at block 24698, status 2 before the first block could be accepted. Reverse.run passed the old table length for the new prime list through 55000. Replaced len(PS) by len(self.ps) and added the square check. The prior collect targets at most 1247400000 so even the original length sufficed and the authenticated hashes agreed. Memory 53.79/54.39, GPU 14.11, Awake active. Retry the same flagged run after fixing the code.
Independent scratch checks: bridge_records.py --match for all four earlier bridges passed after factoring out trajectory and audit_suffix. continuation.py append/match/check 13057 and archive_summary.py 13057 passed. 65500083 primes, 1240199916 composites and 3837 prime squares, 3000 prime bases (2959/35/6), ordered SHA-256 6a21f311f5ab3bc32b3267b3f92024358f26bf07b46015ec4eb056d5be890a81. extended_bounds.py 13057 gives j≥10897 at p=5.

### 2026-12-17 20:28:48 UTC - Reconstruction checkpoint (151 min elapsed, 628 full min left)

2026-12-17T20:28:27+00:00 24722 41500 41561 meet 0 wall 560.83 cpu 896.62 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 17.9/43.79, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 20:37:50 UTC - Reconstruction checkpoint (160 min elapsed, 619 full min left)

2026-12-17T20:37:28+00:00 24749 41500 41561 meet 0 wall 1102.04 cpu 1780.64 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 16.22/42.25, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 20:46:56 UTC - Reconstruction checkpoint (169 min elapsed, 610 full min left)

2026-12-17T20:46:25+00:00 24775 41638 41638 meet 2477500001 wall 1639.31 cpu 2654.91 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 17.63/43.68, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 20:48:16 UTC - Equality in the first bridge and second range setup (171 min elapsed, 608 full min left)

Trajectories agreed at 2476948110 during block 24769. Both have 41638 bits by the end of block 24775. Continue to 24948 before checking the isolated case. For the second singleton, use the first bridge endpoint as an initial bound after verification. Stage further upper estimates as the operands become available. singleton_bounds.py gpu 26114 2026-12-17T21:00:00Z matched the CPU arrays for 8 controls, wall 0.903s, CPU 18.46ms vs GPU with transfers 0.64ms on controls. 1166 blocks covered, peak coarse 64071. A transient Win32_Processor load reading 100 was rechecked via the formatted performance counters, 23 and 16 percent total with the research worker around 191/1600. Memory -PlannedGiB 8 passed 17.32/43.36, GPU 14.11 load 0%, Awake active. On mask 8 run singleton_bounds.py refine 26114 43500 24948 2026-12-17T22:10:00Z, using the common read-only cache.

### 2026-12-17 20:57:54 UTC - Reconstruction checkpoint (180 min elapsed, 599 full min left)

2026-12-17T20:57:36+00:00 24803 41638 41638 meet 2480300001 wall 2310.28 cpu 3770.02 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 14.74/40.74, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 20:57:57 UTC - Isolated predecessor checkpoint (180 min elapsed, 599 full min left)

2026-12-17T20:57:28+00:00 25650 kept 0 None wall 550.63 cpu 549.58 in band1. Resume singleton_bounds.py refine 26114 43500 24948 2026-12-17T22:10:00Z on mask 8 if interrupted. RAM/commit 14.75/40.74, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:07:00 UTC - Isolated predecessor checkpoint (189 min elapsed, 590 full min left)

2026-12-17T21:06:45+00:00 25150 kept 0 None wall 1108.43 cpu 1106.30 in band1. Resume singleton_bounds.py refine 26114 43500 24948 2026-12-17T22:10:00Z on mask 8 if interrupted. RAM/commit 13.63/39.53, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:07:00 UTC - Reconstruction checkpoint (189 min elapsed, 590 full min left)

2026-12-17T21:06:44+00:00 24825 41638 41638 meet 2482500001 wall 2858.03 cpu 4695.19 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 13.63/39.53, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:11:33 UTC - First segment toward q=2916399593 (194 min elapsed, 585 full min left)

singleton_bounds.py refine 26114 43500 24948 passed all 1166 blocks, 6195600 initial refinements, no survivors, CPU 1320.55 wall 1323.20. Signature 2f6e4a4485e832e3db8e5256daa24b769855fcf7b3b4cedd314b1e399b0dff82. Rechecked bounds 1 40900 24698 after modularizing read_bounds, same 41561 bits. Later stages use endpoints 27400,28400,29164 once the prefix is sufficiently long. First reconstruction continues. Plan to verify the multi-residue sieve from jump-mass.md with Lean when host memory is available. Prior single-residue proof uses private local kernels so can generalize the proof and retain the single-residue statement as a corollary.

### 2026-12-17 21:16:01 UTC - Reconstruction checkpoint (198 min elapsed, 581 full min left)

2026-12-17T21:15:52+00:00 24850 41638 41638 meet 2485000001 wall 3406.15 cpu 5597.47 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 16.21/42.24, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:25:07 UTC - Reconstruction checkpoint (208 min elapsed, 571 full min left)

2026-12-17T21:25:01+00:00 24877 41638 41638 meet 2487700001 wall 3954.52 cpu 6486.77 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 17.35/43.38, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:34:09 UTC - Reconstruction checkpoint (217 min elapsed, 562 full min left)

2026-12-17T21:33:50+00:00 24903 41638 41638 meet 2490300001 wall 4483.41 cpu 7350.05 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 16.22/42.24, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:43:15 UTC - Reconstruction checkpoint (226 min elapsed, 553 full min left)

2026-12-17T21:42:43+00:00 24929 41638 41638 meet 2492900001 wall 5016.75 cpu 8213.22 in recover1. Resume singleton_bridge.py recover 1 40900 24698 2026-12-17T22:35:00Z on mask 7 if interrupted. RAM/commit 16.2/42.21, GPU free 14.11 load 0%, Awake active. Suffix remains unverified.

### 2026-12-17 21:49:36 UTC - 61 excludes 4989502919 (232 min elapsed, 547 full min left)

singleton_bridge.py recover 1 40900 24698 completed at 21:48:50 UTC, 5383.57 wall and 8808.38 CPU on mask 7. singleton_records.py write/match/check 1 40900 24698 all passed. First agreement at 2476948110. Complete suffix 2477000001 through 2494800000, 16977350 composites, 202-bit minimum gap. A(2494751459) has 41638 bits, residue 61 mod 72, and gcd 61 with all three maximal proper divisor terms for 4989502919. Independent literal recurrence through 83 gives A(83)=18544 and a separate byte-by-byte residue on the hex value in singleton-1.json gives 0 mod 61. Since 83 divides n and q=2494751459 divides n-1, both adjacent terms are divisible by 61. Finite evidence with an exact divisibility argument. This resolves the first of the previously identified isolated cases. The two reconstructions share earlier operands. Memory -PlannedGiB 20 passed at 53.81/54.39, GPU 14.11 free 0%, Awake active. Run .\lab.cmd Verify demo before generalizing the Lean sieve.

### 2026-12-17 21:52:11 UTC - Multi-residue proof check (235 min elapsed, 544 full min left)

.\lab.cmd Verify demo passed, consecutive_even with propext, Classical.choice, Quot.sound. Memory -PlannedGiB 16 passed 50.29/45.12, GPU 14.11, Awake active. Generalized the single-residue sieve to a centered indicator for arbitrary finite sets, preserving missing_residues as a corollary. Added conditional singleton_progression and singleton_exclusion with the actual large residue as sole computational assumption. .\lab.cmd Verify oeis-a211384 -PlannedGiB 16 to verify-residue1.txt, full source.

### 2026-12-17 21:54:59 UTC - First Lean run did not compile (237 min elapsed, 542 full min left)

verify-residue1.txt exit 1. The nonnegative product lemma was misapplied, simplification missed the cast of the prime product, and the kernel tried to compare large recurrence applications at 4989502918 and 4989502919-1 by reduction. Used prod_le_prod₀, an explicit cast rewrite, and the literal predecessor expression respectively. Removed an unused variable warning and deprecated multiplication lemma. No claims based on the failed output. Rerun .\lab.cmd Verify oeis-a211384 -PlannedGiB 16 to verify-residue2.txt. Memory 53.43/54.21, GPU 14.11, Awake active.

### 2026-12-17 21:56:33 UTC - Three additional Lean checks passed, starting toward 14582 (239 min elapsed, 540 full min left)

.\lab.cmd Verify oeis-a211384 -PlannedGiB 16 exited 0 at 21:56:15 UTC. Checked verify-residue2.txt for the exact types, no warnings, axioms propext, Classical.choice, Quot.sound for missing_sets, singleton_progression and singleton_exclusion. Checked residueMass b Y is the squarefree sum of products of the class count divided by the prime. The first lemma assumes T in range X and arbitrary b p subsets of range p, with avoidance at primes through Y, concluding card T * residueMass b Y ≤ X + Y^4. The other two have the computational assumption 61 ∣ a 2494751459. Lean-verified locally only for the displayed implications. audit_types.py --preview matched all 116 earlier types, 119 expected axiom reports. LF source hash dd69f0abfb3b0e27227b7ea07f947f2b550c5a500141c33dcb8d8bef4635f543.
Now continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7, scratch dec17-second.txt, to enable the term at 2916399593. The continuous archive ends at 13057. Memory -PlannedGiB 43 passed 53.41/54.18, GPU 14.11 free 0%, Awake active. Stage additional upper filters when 13700 and 14200 become available.

### 2026-12-17 22:02:47 UTC - Records among even-index multipliers (245 min elapsed, 534 full min left)

audit_types.py passed again against the updated lean-audit.md. Follow-up modular tests on A(2494751459) gave 83 as the only prime through 101 sharing a factor with it. A(2^29) and A(2^30) also share 59. The multiplicative order of 2 modulo 2494751459 is already even, so no new obstruction to the odd exponent families from that test. No additional family removed.
New route for the H3 multiplier bound. In the progression lemma, each u=A(2t)/A(t) is divisible by 3. The running maximum w allows at most w/3 records, and each nonrecord costs a relative factor at least w/(w-1) in A(2t) divided by the running maximum. Goal N < H exp(-2/3) under failure. Initial self-review and computational choices pending. Search on improved progression estimates located the same Bennett et al. paper, https://arxiv.org/abs/1802.00085. Local table comparison on mask 8 for the 180 classes with G ≥44467 up to d,e ≤2000 and de ≤200000 gives d=128,e=315,Q=20160 as the best direct analytic threshold by this method (10^95 or higher). The 27720 class used previously does not by itself suffice. Try verified finite prime counts and Proth certificates. Memory -PlannedGiB 3 at 21.20/47.15, GPU free 13.82 at 0%, Awake active. Main paired worker continues on mask 7.

### 2026-12-17 22:04:35 UTC - Sufficient small intervals at 90721 (247 min elapsed, 532 full min left)

Arithmetic check A(128)=90720, A(315)=29484000. Increasing the product cap to 600000 in ap_small.py --record gives a large enough union. ap_small.py gpu 2026-12-17T22:14:00Z --record on mask 8 completed 193 intervals from 1200000000 to 10^13, 977 classes with G at least 90720, in 9.74 seconds including CPU controls. This is a candidate ledger. Need 46631 distinct primes per interval. Memory -PlannedGiB 2 passed 20.28/46.23, GPU -PlannedGiB 1 passed 13.82 GiB free 0%, Awake active. Run ap_small.py write 2026-12-17T22:20:00Z --record to reconstruct independently on the CPU and publish locally only on agreement.

### 2026-12-17 22:05:40 UTC - Short intervals match (248 min elapsed, 531 full min left)

ap_small.py write 2026-12-17T22:20:00Z --record completed in 36.08 s. CPU prime sieve agreed with the GPU ledger for all 193 intervals (minimum 46632 distinct primes). Result ap-small-record.csv. Next check the large finite gap using independent order tests. ap_proth.cu implements a Montgomery base-3 test for t=1 mod 2^32. ap_proth.c uses direct GMP, optionally testing an extra prime r dividing t-1. Pilot with fresh controls. Memory 20.50/46.44, GPU 13.82 free load 0%, Awake active.

### 2026-12-17 22:06:47 UTC - Large interval order-test controls (249 min elapsed, 530 full min left)

Built ap_proth.dll with same native Lean-GMP setup as ap_orders.c. ap_record.py pilot 2026-12-17T22:25:00Z, mask 8, 2.62 s, first and last low bands plus five GPU bands. On 59505 candidates at 319 bits the GPU took 0.158 s including NVRTC and transfers for that width, CPU GMP 0.782 s, identical flags. On 74 bits steady GPU 0.00027 s vs CPU 0.05977. Python checked 300 accepted orders on each of seven bands. Launch ap_record.py resume 2026-12-17T23:15:00Z on mask 8, scratch ap-proth.txt and ap-record/*.bin. Use independent verification before accepting the count. Memory -PlannedGiB 2 passed 20.61/46.54, GPU -PlannedGiB 1 passed 13.82 free 0%, Awake active.

### 2026-12-17 22:06:51 UTC - Paired scan (249 min elapsed, 530 full min left)

Paired scan through 1311400000 (30897 bits). No flagged hits through this checkpoint. Wall 607.01 s, CPU 1396.92 s, mask 7. RAM/commit headroom 20.39/46.26 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 22:10:04 UTC - Record lemma review and analytic tail (253 min elapsed, 526 full min left)

Adversarial check: let w be final maximum u and w_i the running maximum. A record preserves monotonicity of A(2t_i)/w_i since the new normalized value is A(t_i) and the previous one is at most A(t_{i-1}). On a nonrecord, the gap is at least A(t_i) ≥ A(2t_i)/w, with unchanged w_i. Thus the nonrecord factors multiply regardless of interleaving. The positive multiples of 3 up to w bound the record count by w/3, including the first. N < w(1/3 + log(H/w)) ≤ H exp(-2/3) by 1+z ≤ exp z. This covers equality at an old maximum as a nonrecord.
Rechecked BMOR Theorem 1.2 and (1.11), https://arxiv.org/pdf/1802.00085#page=5. The web tool could not open the table, but a fresh in-memory HTTPS download with Windows WebClient from https://nt.math.ubc.ca/BeMaObRe/c-psi-theta-pi/c_all_rounded.txt matched local SHA-256 ce5d67887f3e95a4b76b5cfcf9037187c0399357d6848a2f24e65cadf03f443c. check_record.py constants .local/a211384-dec16/c_all_rounded.txt passed, c_theta=0.002639, x ≥10^96, prime lower bound >10^86. Candidate generation on mask 8 past band 1390, no inference yet. Last RAM/commit 19.81/45.82, GPU free 13.60 load 5%, Awake active. Continue with check_record.py write after completion. The side idea of extending grid growth by changing the larger comparison prime alone still loses the extra growth to a larger index scale. No stronger asymptotic bound obtained there.

### 2026-12-17 22:11:24 UTC - Prime witnesses through 10^96 ready to check (254 min elapsed, 525 full min left)

ap_record.py resume completed mask 8 exit 0 in 270.365 s, 1795 intervals, first 214 via GMP extra order test, remaining 1581 via CUDA. At 319 bits a warm GPU control took 0.00277 s with transfers vs 1.46542 s CPU for 59505 inputs. Candidate lists in .local/a211384-dec16/ap-record. Proof draft ap-record.md. Memory 19.54/45.44, GPU 13.60 free 11%, Awake active. Starting check_record.py write 2026-12-17T23:22:00Z, scratch ap-check.txt, mask 8. Recheck every candidate by direct Python integer orders in the first range and direct GMP in the second, including ordering, congruences, order factors, counts and coverage.

### 2026-12-17 22:15:03 UTC - Direct order verification in progress (258 min elapsed, 521 full min left)

check_record.py write passed through 740 of 1795 intervals. Scratch ap-check.txt, mask 8. The paired scan reached 1315700000 on mask 7. Last RAM/commit 20.53/46.40, GPU free 13.82 at 0%, Awake active. Drafted a more direct logarithmic invariant for Lean in session memory. Track both card ≤ w (1/3 + log(A(y)/A(x))) and card ≤ w (1/3 + log(A(2y)/(w A(x)))) at each prefix, using w=0 when empty. Records use a rise of at least 3, nonrecords use log z ≤ z−1. No compilation yet. Test when memory permits after the main scan.

### 2026-12-17 22:16:52 UTC - Paired scan (259 min elapsed, 520 full min left)

Paired scan through 1316800000 (30946 bits). No flagged hits through this checkpoint. Wall 1204.60 s, CPU 2849.38 s, mask 7. RAM/commit headroom 20.33/46.18 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 22:19:49 UTC - Progression verification (262 min elapsed, 517 full min left)

Verified 1400 through 1591513180465608... wall 482.17 in check. Resume check_record.py write 2026-12-17T23:22:00Z on mask 8 if interrupted. RAM/commit 20.55/46.41, GPU free 13.82 load 0%, Awake active. Ledger pending.

### 2026-12-17 22:25:04 UTC - Verified 83,702,645 orders and the 90721 multiplier (268 min elapsed, 511 full min left)

check_record.py write completed, exit 0, 807.63 s (mask 8). 1795 consecutive intervals, each with 46631 distinct primes. Every small auxiliary r checked by trial division and every t through 10^21 checked with Python orders. Higher t rechecked by CPU GMP on all GPU witnesses. Ordered witness digests in ap-record.csv, SHA-256 80ec7e2649ac7d4fe96102783e557c83f09ef17adce87e463e3970c0974406cc. Short ledger ap-small-record.csv SHA-256 c7db20fb120750406facb0030d752bef2049ad0fc1b75feabac0a4901cf203d5. Full result in ap-record.md, informal proof with computed premises and external analytic input. Minimum differences 12,9,22,8,15 for p=5,7,13,17,19. Exponent 14.18 with explicit constant. Does not settle H3. Self-review only. Last memory 19.85/45.70, GPU 13.82 free load 0%, Awake active. Update current references and check alternative routes for the open prime-power step.

### 2026-12-17 22:26:34 UTC - Attempt to improve the five exponent bounds together (269 min elapsed, 510 full min left)

A(4096)=1190027353278187670400 has gcd 453600 with A(315), so every Proth witness already checked above 10^21 also works for a larger threshold. Try H=123137 and 63293 primes with s=1.118. For the analytic part A(324)=36940800, A(185)=861952 have gcd 123136. Use t=14338 mod 14985, odd t=29323 mod 29970. A first scan of representatives stepping by 162 within the odd modulus found none because the reduced representative is even. Check the 81-step condition together with oddness. This raises the differences for p=5,7,17 to 13,10,9. CPU/GPU pilots before scheduling with the paired scan. Memory 19.71/45.54, GPU 13.82 free 0%, Awake active. Run ap_small.py gpu 2026-12-17T22:45:00Z --higher with cap 1000000.

### 2026-12-17 22:26:54 UTC - Paired scan (269 min elapsed, 510 full min left)

Paired scan through 1322300000 (30955 bits). No flagged hits through this checkpoint. Wall 1814.48 s, CPU 4315.25 s, mask 7. RAM/commit headroom 19.47/45.31 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 22:26:54 UTC - Higher short-range candidate (269 min elapsed, 510 full min left)

ap_small.py gpu --higher succeeded over 193 intervals and 1753 classes in 14.98 s. Run ap_small.py write 2026-12-17T22:50:00Z --higher on mask 8 to compare a full CPU reconstruction.

### 2026-12-17 22:28:16 UTC - Higher union agrees, next long pilot (271 min elapsed, 508 full min left)

ap_small.py write --higher agreed in 65.63 s, minimum 63293, exactly the goal. At paired endpoint 1323000000 the printed [[36373,2,36]] is the normal prime-power gcd record for 36373 squared, not a unit jump. For the lower order bands, use d=512,e=495,gcd=181440 to avoid a very large auxiliary prime range with d=4096. Above 10^21 switch to d=4096 and e=315. Reuse the earlier prime lists and recheck them all with the larger gcd requirement. Memory 21.30/46.85, GPU 13.82 free load 0%, Awake active.

### 2026-12-17 22:28:33 UTC - Higher order tests passed the pilot (271 min elapsed, 508 full min left)

ap_record.py pilot 2026-12-17T22:45:00Z --higher. Seven interval pilots passed in 8.93 s. For 59488 inputs at 549 bits the CUDA control matched GMP (0.66005 s with startup against 4.0747 s). Seven Python spot checks of 300 successes each. Launch ap_record.py resume 2026-12-17T23:28:00Z --higher, mask 8, scratch ap-high.txt, lists ap-higher/*.bin. Pause at a complete batch for the 13700 operand extension if needed. Last RAM 21.30 free, GPU 13.82, Awake active.

### 2026-12-17 22:30:29 UTC - Higher analytic constants and prior ledger (273 min elapsed, 506 full min left)

check_record.py constants .local/a211384-dec16/c_all_rounded.txt --higher passed. For 14985 the table gives c_theta=0.0027033, phi=7776. Integer comparisons verify log(10^165)>379, log(1.118*10^165)<381 and the count lower bound >10^155. Checked odd representative 29323. check_record.py ledger still matches both 90721 hashes after parameterization. Updated current references to the proven 90721 result, with the larger computation still pending. Use check_record.py stage UTC 1800 --higher after generation, then advance the verified prefix to 3243 in bounded stages. At each restart the saved certificate lists are hashed again. Last RAM 19.61/46.19, GPU free 13.59 at 1%, Awake active.

### 2026-12-17 22:36:59 UTC - Paired scan (279 min elapsed, 500 full min left)

Paired scan through 1327700000 (30994 bits). No flagged hits through this checkpoint. Wall 2421.49 s, CPU 5771.06 s, mask 7. RAM/commit headroom 19.87/45.69 GiB, GPU free 13.59 GiB load 15%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 22:37:47 UTC - Prime witness generation (280 min elapsed, 499 full min left)

Band 2680 through 1700107632051889... tested 1070824 GPU 0.092 wall 0.545 total 551.45 in high. Resume ap_record.py resume 2026-12-17T23:28:00Z --higher on mask 8 if interrupted. RAM/commit 20.39/46.19, GPU free 13.59 load 21%, Awake active. Ledger pending.

### 2026-12-17 22:43:37 UTC - All 3243 larger witness lists generated (286 min elapsed, 493 full min left)

ap_record.py resume 2026-12-17T23:28:00Z --higher finished in 889.927 s on mask 8. At 549 bits the warm check on 59488 values matched CPU, GPU including transfers 0.01009 s vs 4.98688 s. Paired scan now at 1331100000. Memory -PlannedGiB 2 passed 20.76/46.69, GPU 13.82 free load 0%, Awake active. Starting with an empty certificate-check ledger, run check_record.py stage 2026-12-17T23:46:00Z 1800 --higher on mask 8 to check the first 1800 intervals with Python and GMP directly. Scratch ap-stage1800.txt and checked-higher.csv.

### 2026-12-17 22:47:01 UTC - Paired scan (289 min elapsed, 490 full min left)

Paired scan through 1333000000 (30994 bits). No flagged hits through this checkpoint. Wall 3020.23 s, CPU 7197.83 s, mask 7. RAM/commit headroom 20/45.8 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 22:52:54 UTC - Progression verification (295 min elapsed, 484 full min left)

Verified 1240 through 3763042327875874... wall 541.73 in stage1800. Resume check_record.py stage 2026-12-17T23:46:00Z 1800 --higher on mask 8 if interrupted. RAM/commit 20.24/46.06, GPU free 13.82 load 0%, Awake active. Ledger pending.

### 2026-12-17 22:57:07 UTC - Paired scan (300 min elapsed, 479 full min left)

Paired scan through 1338400000 (30994 bits). No flagged hits through this checkpoint. Wall 3620.75 s, CPU 8672.22 s, mask 7. RAM/commit headroom 20.26/46.07 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:01:56 UTC - Progression verification (304 min elapsed, 475 full min left)

Verified 1780 through 2061598968602753... wall 1095.53 in stage1800. Resume check_record.py stage 2026-12-17T23:46:00Z 1800 --higher on mask 8 if interrupted. RAM/commit 20.81/46.64, GPU free 13.82 load 0%, Awake active. Ledger pending.

### 2026-12-17 23:02:35 UTC - Verified first 1800 intervals at 123137 (305 min elapsed, 474 full min left)

check_record.py stage 2026-12-17T23:46:00Z 1800 --higher completed successfully in 1120.31 s, SHA-256 of checked-higher.csv c30997a59189274fe1664b7e65aa0abaef8e180ee51192ce1876b40f532cd48b. Paired scan 1341300000. Memory -PlannedGiB 2 at 21.03/46.88, GPU 13.82 free 0%, Awake active. Continue on mask 8 with check_record.py stage 2026-12-18T00:12:00Z 2950 --higher, scratch ap-stage2950.txt. This will rehash the first 1800 witness files and check the next 1150 intervals from scratch.

### 2026-12-17 23:07:08 UTC - Paired scan (310 min elapsed, 469 full min left)

Paired scan through 1343900000 (30994 bits). No flagged hits through this checkpoint. Wall 4230.25 s, CPU 10167.52 s, mask 7. RAM/commit headroom 19.72/45.53 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:11:55 UTC - Progression verification (314 min elapsed, 465 full min left)

Verified 2120 through 3096444109939904... wall 528.29 in stage2950. Resume check_record.py stage 2026-12-18T00:12:00Z 2950 --higher on mask 8 if interrupted. RAM/commit 20.66/46.49, GPU free 13.82 load 0%, Awake active. Ledger pending.

### 2026-12-17 23:17:14 UTC - Paired scan (320 min elapsed, 459 full min left)

Paired scan through 1349200000 (30994 bits). No flagged hits through this checkpoint. Wall 4829.02 s, CPU 11627.30 s, mask 7. RAM/commit headroom 20.07/45.85 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:20:56 UTC - Progression verification (323 min elapsed, 456 full min left)

Verified 2380 through 7648105003909258... wall 1085.31 in stage2950. Resume check_record.py stage 2026-12-18T00:12:00Z 2950 --higher on mask 8 if interrupted. RAM/commit 20.74/46.56, GPU free 13.82 load 0%, Awake active. Ledger pending.

### 2026-12-17 23:27:15 UTC - Paired scan (330 min elapsed, 449 full min left)

Paired scan through 1354500000 (31120 bits). No flagged hits through this checkpoint. Wall 5436.28 s, CPU 13107.95 s, mask 7. RAM/commit headroom 20.37/46.19 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:29:57 UTC - Progression verification (332 min elapsed, 447 full min left)

Verified 2600 through 2342484113656392... wall 1605.75 in stage2950. Resume check_record.py stage 2026-12-18T00:12:00Z 2950 --higher on mask 8 if interrupted. RAM/commit 19.76/45.59, GPU free 13.82 load 1%, Awake active. Ledger pending.

### 2026-12-17 23:37:21 UTC - Paired scan (340 min elapsed, 439 full min left)

Paired scan through 1359700000 (31120 bits). No flagged hits through this checkpoint. Wall 6036.27 s, CPU 14551.69 s, mask 7. RAM/commit headroom 20.05/45.84 GiB, GPU free 13.82 GiB load 1%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:38:59 UTC - Progression verification (341 min elapsed, 438 full min left)

Verified 2780 through 8896756054220904... wall 2127.59 in stage2950. Resume check_record.py stage 2026-12-18T00:12:00Z 2950 --higher on mask 8 if interrupted. RAM/commit 19.76/45.56, GPU free 13.82 load 1%, Awake active. Ledger pending.

### 2026-12-17 23:47:03 UTC - 2950 verified intervals (350 min elapsed, 429 full min left)

check_record.py stage 2026-12-18T00:12:00Z 2950 --higher exited successfully after 2653.21 s. checked-higher.csv SHA-256 344e38090a5f1a6e0ce68376e9e7a7712da2626bee0a291edb16538da1e6855e. Paired scan now at 1364700000. Memory -PlannedGiB 2 at 20.36/46.21, GPU free 13.82 load 0%, Awake active. Finish on mask 8 with check_record.py stage 2026-12-18T00:34:00Z 3243 --higher, scratch ap-stage3243.txt. Then export paired prefix through 13700 and refine the 26114 to 27400 band for the second isolated case.

### 2026-12-17 23:47:22 UTC - Paired scan (350 min elapsed, 429 full min left)

Paired scan through 1365000000 (31157 bits). No flagged hits through this checkpoint. Wall 6647.12 s, CPU 16027.03 s, mask 7. RAM/commit headroom 20.57/46.4 GiB, GPU free 13.82 GiB load 0%, Awake active. Continue from the last paired line with the 21:56 UTC command if interrupted. CSV export pending.

### 2026-12-17 23:51:54 UTC - Server restart interrupted both workers (354 min elapsed, 425 full min left)

At 23:51:35 UTC neither Python worker remained. The last printed paired block was 1367100000 and checked-higher.csv has 3025 complete entries by line count. No mathematical failure. Awake active, original end still 06:57:02 UTC. Memory -PlannedGiB 45 passed 53.59/54.31, GPU 14.1 free load 0%. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu (mask 7, scratch dec17-restart.txt) with full chain validation, and check_record.py stage 2026-12-18T00:34:00Z 3243 --higher (mask 8, scratch higher-restart.txt) rehashing earlier checked rows.

### 2026-12-18 00:01:39 UTC - higher-restart checkpoint (364 min elapsed, 415 full min left)

Verified 3160 through 115245939087517784... wall 524.49. Resume check_record.py stage 2026-12-18T00:34:00Z 3243 --higher on mask 8 if interrupted. RAM/commit 20.25/46.01, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:01:39 UTC - dec17-restart checkpoint (364 min elapsed, 415 full min left)

2026-12-18T00:01:25+00:00 extend 1371600000 31157 350 [] wall 570.79 cpu 1333.62. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 20.25/46.01, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:06:42 UTC - All 205,259,199 prime certificates passed (369 min elapsed, 410 full min left)

check_record.py stage 2026-12-18T00:34:00Z 3243 --higher exit 0, 863.84 s this restart. Scratch verified through 3025 before restart, all earlier files rehashed. ap-small-higher.csv SHA-256 263721ec22fccfac5380c965b0f6043f0882f1ba5d615131701b5c6c6b28a595, ap-higher.csv d94667098fff51f404a9b7d09a698aa6903fe2f8ba7a2f975baaf4be5c3f60e4. With the published estimate and the running maximum lemma the bound is 123137, giving gaps 13,10,22,9,15. Informal mathematical proof with finite calculations. Paired worker now at 1374200000. RAM/commit 20.42/46.28 with planned 3, GPU 13.81 free load 0%, Awake active. Run continuation.py append, match, check, archive_summary.py and extended_bounds.py at 13700 on mask 8.

### 2026-12-18 00:07:02 UTC - Paired prefix audited through 1370000000 (370 min elapsed, 409 full min left)

CSV append, match, check and aggregate passed. Ordered block digest 587dd7dcaa65be51c45a3f8b5fd392910c7de7c57edef44d1e4fec48b3116b1c. 1301439462 composites, 68560537 primes, 3925 prime squares, 3071 prime bases. No additional composite unit steps. RAM/commit 20.25/46.11 planned 8, GPU 13.81 free 0% planned 7, Awake active. Next singleton_bounds.py gpu 27400 2026-12-18T00:30:00Z.

### 2026-12-18 00:07:09 UTC - Second band preliminary bounds (370 min elapsed, 409 full min left)

singleton_bounds.py gpu 27400 completed, 1286 blocks, 8 controls CPU 0.02143 s vs GPU with transfer 0.00071, total 0.953. Same capacity and affinity. Continue singleton_bounds.py refine 27400 43500 26114 2026-12-18T01:15:00Z on mask 8, scratch band2.txt, matching both CPU orders against the GPU digests.

### 2026-12-18 00:08:36 UTC - Higher bound self-review and reproduction (371 min elapsed, 408 full min left)

Updated ap-record.md, problem.md, product.md, queue.md, power-transfer.md, extended_bounds.py and reproduce.md. Audited the three divisor pairs separately. At t below the pivot d=512, e=495 require 256r | t-1 and the extra order condition for the prime r. Above it, a power of two larger than sqrt(t) is sufficient, with d=4096, e=315 and t odd. The analytic pair uses odd representatives of 14338 mod 14985 and gcd(A(324),A(185))=123136. The orders are sufficient for all prime divisors of t and t is necessarily prime. Strict ordering checks remove duplicates. Caching accepted prime lists does not waive the stronger verification. The finite and analytic inputs imply the informal bound A(2 floor(1.118x)) ≥ 123137 A(x) at x≥1200000000. Current monitor jobs are the paired scan and second refinement band.

### 2026-12-18 00:10:40 UTC - dec17-restart checkpoint (373 min elapsed, 406 full min left)

2026-12-18T00:10:29+00:00 extend 1376300000 31157 351 [] wall 1114.40 cpu 2646.11. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 17.6/43.41, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:16:25 UTC - band2 checkpoint (379 min elapsed, 400 full min left)

2026-12-18T00:16:12+00:00 27100 kept 0 None wall 542.71 cpu 541.61. Resume singleton_bounds.py refine 27400 43500 26114 2026-12-18T01:15:00Z on mask 8 if interrupted. RAM/commit 18.51/44.35, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:19:45 UTC - dec17-restart checkpoint (382 min elapsed, 397 full min left)

2026-12-18T00:19:35+00:00 extend 1381000000 31492 349 [] wall 1660.65 cpu 3966.92. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 17.62/43.44, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:25:26 UTC - band2 checkpoint (388 min elapsed, 391 full min left)

2026-12-18T00:24:33+00:00 26800 kept 0 None wall 1043.33 cpu 1040.98. Resume singleton_bounds.py refine 27400 43500 26114 2026-12-18T01:15:00Z on mask 8 if interrupted. RAM/commit 17.29/43.11, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:28:47 UTC - dec17-restart checkpoint (391 min elapsed, 388 full min left)

2026-12-18T00:28:37+00:00 extend 1385600000 31566 192 [[37223, 2, 90]] wall 2202.06 cpu 5281.30. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 17.73/43.54, GPU free 13.81 load 0%, Awake active. Validation pending.

### 2026-12-18 00:34:28 UTC - band2 checkpoint (397 min elapsed, 382 full min left)

2026-12-18T00:33:57+00:00 26450 kept 0 None wall 1607.26 cpu 1603.69. Resume singleton_bounds.py refine 27400 43500 26114 2026-12-18T01:15:00Z on mask 8 if interrupted. RAM/commit 17.56/43.43, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 00:37:52 UTC - dec17-restart checkpoint (400 min elapsed, 379 full min left)

2026-12-18T00:37:41+00:00 extend 1390200000 31566 355 [] wall 2746.59 cpu 6596.56. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 17.76/43.6, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 00:42:40 UTC - No retained exponent through 2740000000 (405 min elapsed, 374 full min left)

Second band passed both orders and GPU for 1286 blocks. 10,186,516 refined candidates, none reaches 43500. Table signature 7c55c5964ee2c2ac1b2c8f4a196d5ba4e0c745c12b5af992065c5f7e6bd39e8e, ordered refinement digest 96df9086d39e1bb1dc59a079247298dd7ba42af9c10be35fb7b9c7c8559fcdb2, wall/CPU 2112.19/2107.41. Paired scan at 1392600000, RAM/commit 20.93/46.38 with planned 12, GPU 13.76 free 0%, Awake active. Run .\lab.cmd Verify demo on spare mask 8 before testing the finite progression lemma.

### 2026-12-18 00:46:06 UTC - Formalizing the running maximum argument (409 min elapsed, 370 full min left)

.\lab.cmd Verify demo -PlannedGiB 12 succeeded on mask 8 after a slow Mathlib import. RAM/commit now 20.90/46.41 with planned 13 for the campaign's smaller imports on a single thread, GPU 13.76 free load 0%, Awake active. .\lab.cmd Verify oeis-a211384 -PlannedGiB 13 to verify-record1.txt. Strengthened the private double-step lemma, kept the old bound as a corollary, added a real log inequality, induction on y and progression_records. No claim pending audit.

### 2026-12-18 00:48:06 UTC - Memory guard stopped the scan and first record proof failed (411 min elapsed, 368 full min left)

verify-record1.txt exit 1. Lean 4 rejected a broken line after exact_mod_cast on the no-event branch at 5957. sorryAx in the output invalidates the new proof. Corrected the layout. The Lean memory estimate of 13 GiB was too low. The scan guard exited at 6.83 GiB available, 29.04 GiB commit, just after paired block 13951. No mathematical failure there. RAM/commit recovered to 53.66/54.02, GPU 14.04 free 0%, Awake active. Serialize all further Lean work. Run .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 alone to verify-record2.txt before resuming the paired ledger.

### 2026-12-18 00:49:50 UTC - Finite record lemma compiled and audited (412 min elapsed, 367 full min left)

.\lab.cmd Verify oeis-a211384 -PlannedGiB 22 exited 0, 00:49:36 UTC. verify-record2.txt has no errors or warnings. audit_types.py --preview compared 119 previous exact types and all 120 axiom reports. Reviewed the newly printed progression_records with natural n≥2, y≥n, H, a finite set of primes n<t≤y and witnesses d|2(t−1), e|2(t−1)+1 with gcd(A(d),A(e))+1≥H. Its conclusion is min(H, card S * exp(2/3)) A(n) ≤ A(2y) over the reals. Only propext, Classical.choice and Quot.sound. LF SHA-256 20ccdbd78e69d81de95e46bec786695c84bace2563a98af727e33b31c3449750. This finite inequality is Lean-verified locally. The external prime supply is separate. Memory now 53.67/54.02 planned 43, GPU 14.04 free 0% planned 1, Awake active. Restart continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 after 13951, scratch dec17-third.txt.

### 2026-12-18 00:52:12 UTC - New common divisor of four 101 families (415 min elapsed, 364 full min left)

audit_types.py passed final comparison of 120 types plus axiom reports against lean-audit.md. Enumerated all divisors of the 13 initial 101 cases below the enlarged prefix. D=11*101^4=1144664411 exceeds the earlier extra101 cutoff 1130000000. It divides every term index in the rows m=11,407,1067,103499 at and above their starting exponents. A factor of 3 would remove all four rows. Test eleven101.py write 2026-12-18T01:20:00Z on mask 8. The 25.48 GiB read-only mapped files already reside in the same host under the main worker. 21 additional dependent blocks total 2.51 GiB, sieve 2.14 GiB and buffers, planned 11 passed at 20.05/45.54, GPU 13.76 free load 2%, Awake active. Sequential recurrence and exact validation on CPU.

### 2026-12-18 00:54:05 UTC - Common divisor does not eliminate four rows (417 min elapsed, 362 full min left)

eleven101.py write 2026-12-18T01:20:00Z passed both recurrence orders including block digest and target recurrence. A(1144664411) has 28990 bits and residue 40 mod 72, not divisible by 3. New operand eleven101.json. Cross-check of the 15157 older progressions, first surviving exponents in each of four rows against e≤100000 with this divisor found nothing more. RAM/commit 20.01/45.52 planned 3, GPU free 13.76 load 0% planned 1, Awake active. Try tail_front.py early and deep 2026-12-18T01:10:00Z on mask 8 using a CUDA congruence scan for possible precursor divisors.

### 2026-12-18 00:55:08 UTC - Searching predecessor divisors at the first exponents (418 min elapsed, 361 full min left)

tail_front.py early and deep completed on mask 8. 191 passing exponents through k=100 gave 526 candidate divisors through 50 million, 13 first candidates gave 33 divisors through 1370000000. Both GPU searches matched direct integer controls at both ends. At low e GPU with transfers 0.00072 s vs CPU 0.27726 early and 0.00037 vs 0.00872 deep. Total 0.94/0.44 s. This is discovery only. Use front_terms.py terms 2026-12-18T01:25:00Z to reconstitute 5 missing values with digest checks, then front_terms.py search. RAM/commit 19.98/45.49 planned 11 with same shared base as eleven101.py, GPU 13.76 free load 0%, Awake active.

### 2026-12-18 00:56:40 UTC - 71 further individual exponent exclusions found (419 min elapsed, 360 full min left)

front_terms.py terms matched the 5 target blocks in 59.28 seconds, front_terms.py search found 71 sufficient exclusions among 191 previously passing exponents through 100. All hits used e≤50 million. In particular (m,p)=(43,101) advanced from 11 to 17, (24679,101) from 13 to 15. Needs independent audit. Additional first tests for 43 with e=586707241 and 1173414482 did not contribute. Memory 20.93/46.46, GPU 13.76 free 0%, Awake active. Try tail_front.py rest 2026-12-18T01:16:00Z for the 120 remaining exponents to e≤1370000000.

### 2026-12-18 00:57:11 UTC - Twenty further divisor terms to reconstruct (420 min elapsed, 359 full min left)

tail_front.py rest found 33 divisors, CPU/GPU controls at both ends passed (low GPU including transfer 0.00084 s vs CPU 0.17219 s), total 2.54 s. Keep only the maximal divisors under divisibility for each k. RAM/commit 19.73/45.28 planned 11 plus shared read-only base, GPU 13.76 free 0%, Awake active. Run front_terms.py more 2026-12-18T01:35:00Z on mask 8, scratch frontmore.txt. Probe the 20 maximal divisors with the earlier authenticated blocks.

### 2026-12-18 00:59:07 UTC - dec17-third checkpoint (422 min elapsed, 357 full min left)

2026-12-18T00:58:58+00:00 extend 1399700000 31805 353 [] wall 548.18 cpu 1282.55. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 14.98/40.47, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:02:10 UTC - Further 20 blocks authenticated (425 min elapsed, 354 full min left)

front_terms.py more matched all 20 in 278.52 seconds on mask 8. First combined run failed sorting tuples with lists. Period diagnostics then had no input file. Corrected the collection type and retrying front_terms.py combined. RAM/commit 20.09/45.62, GPU free 13.76 load 0%, Awake active.

### 2026-12-18 01:02:54 UTC - Combined 83 candidate progressions (425 min elapsed, 354 full min left)

Combined search produced 83 exclusions, including 12 from larger e. Checked 29 periods have at most one compatible prime-power component outside the earlier modulus. Full modular witness check with authenticated small inputs, followed by both original CRT algorithms in check_front.py write. RAM/commit 20.21/45.74 planned 3, GPU 13.76 free load 0%, Awake active.

### 2026-12-18 01:04:41 UTC - 83 exponents excluded independently (427 min elapsed, 352 full min left)

check_front.py write verified 83 progressions and all 15157 earlier ones. Both CRT counts agree with 29 newly used periods. New upper coefficients 0.428214784 for the 13 rows and 0.656126506 including the 97-smooth families outside the joint family. 108 exponents through 100 left open by the lists. The first k in the 43 and 24679 rows is now 17 and 15, respectively. New objective: certify both-divisor cutoff failures for all 108 using an independent sieve of residual factors. Initial scratch extraction found 57 e values, product of residuals 38627 bits. Use tail_front.py tip 2026-12-18T01:20:00Z for the last possible e up to 1458200000. Last headroom 19.90/45.43 planned 9 and GPU 13.76 free 0%, Awake active.

### 2026-12-18 01:05:38 UTC - CPU test for missed small primes (428 min elapsed, 351 full min left)

tail_front.py tip found one further operand 1410894614=2*705447307 at (1067,101,70), controls matched in both ranges. This needs the 14200 export. front_limit.py write creates candidate factors and the values needed up to 50 million. It then checks maximal divisor pairs other than the tip, provisionally. Follow with an independent CPU segmented sieve of all small prime factors of the residual product, including the tip candidate. RAM/commit 20.23/45.75 planned 3, GPU 13.76 free 0%, Awake active.

### 2026-12-18 01:05:46 UTC - Provisional 286 maximal pairs (428 min elapsed, 351 full min left)

front_limit.py write produced a 38627-bit residual product from 108 cases. All checked gcds equal 1 with pairs involving e=1410894614 still pending. Launch front_limit.py sieve 2026-12-18T01:34:00Z mask 8, output frontsieve.txt. Product-gcd check for all remaining possible small prime factors.

### 2026-12-18 01:08:08 UTC - dec17-third checkpoint (431 min elapsed, 348 full min left)

2026-12-18T01:08:05+00:00 extend 1404500000 31832 351 [] wall 1094.75 cpu 2599.30. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 20.26/45.76, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:09:25 UTC - Independent small-prime completeness check passed (432 min elapsed, 347 full min left)

front_limit.py sieve 2026-12-18T01:34:00Z matched 72746024 primes through 1458200000 in 129.60 s. None divided the residual product after removing the proposed prime factors. Regular CPU segmented sieve and gcd against batch products, separate from GPU discovery. The only remaining operand in this test is A(1410894614), which needs prefix block 14109. All 83 new periods are at least 276, so no other repeat through 100 was lost when selecting exponents for this test. Updated tail101-results.md. Next append, match, check and aggregate at 14110 when available, then front_terms.py tip and front_limit.py full. Prefix now through 1405100000 on mask 7, RAM/commit 19.86/45.33, GPU free 13.76 load 0%, Awake active.

### 2026-12-18 01:17:14 UTC - dec17-third checkpoint (440 min elapsed, 339 full min left)

2026-12-18T01:17:02+00:00 extend 1409700000 31890 352 [] wall 1631.38 cpu 3881.69. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 21.3/45.63, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:19:58 UTC - New operand available (442 min elapsed, 337 full min left)

The continuous scan passed 1411200000 on mask 7. RAM/commit 22.34/46.49 planned 3, GPU 13.76 free load 2%, Awake active. Run continuation.py append/match/check 14110 and both aggregate checkers before reconstituting A(1410894614).

### 2026-12-18 01:20:21 UTC - 14110 export passed (443 min elapsed, 336 full min left)

14110 append/match/check passed, ordered hash a81a2ea4762d926a29b6ebcb6900804f6201df3469e67e9965e7abb8e21d1d74. 1,340,492,768 composites, 70,507,231 primes, 3,977 prime squares and 3,108 prime bases. Memory 21.61/45.75 planned 12 with shared mapped inputs, GPU 13.76 free 0%, Awake active. Run front_terms.py tip 2026-12-18T01:33:00Z then front_limit.py check on mask 8.

### 2026-12-18 01:25:12 UTC - A sharp divisor cutoff for 1067 times 101^70 (448 min elapsed, 331 full min left)

front_terms.py tip matched the block for e=1410894614 in 64.86 seconds. front_limit.py check returned two positive gcds, both for (1067,101,70). They are 156228655 at d=1099331167 and 5387195 at d=1144664411. Both have factor 5. Independently checked 101^352723653 ≡ 1 mod e, 1067*101^70 ≡ 1 mod e, A(e) has 31890 bits, is 45 mod 72 and 0 mod 5. A patch invocation stalled and was terminated before any edits. Confirmed file state and applied the checks by exact text replacement. Test exact cutoff with explicit checks of 2 and 705447307, and run full checker after strengthening exception assertions. RAM/commit 22.35/46.50 planned 3, GPU 13.76 free 2%, Awake active.

### 2026-12-18 01:26:15 UTC - dec17-third checkpoint (449 min elapsed, 330 full min left)

2026-12-18T01:26:10+00:00 extend 1414800000 31910 357 [] wall 2180.02 cpu 5185.19. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 21.73/45.85, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:27:56 UTC - Exact cutoff and 107 misses confirmed (450 min elapsed, 329 full min left)

front_limit.py full 2026-12-18T01:35:00Z exited 0, 135.81 s sieve, 72746024 primes through 1458200000. 286 maximal pairs across 108 cases, exactly the two positive gcds at e=1410894614. For 1067*101^70 also checked both proper nontrivial divisors of e against each d. The sharp cutoff is e. All 107 other cases fail the test through 1458200000, including the 13 first exponents. Documented in tail101-results.md. Only finite evidence. Paired worker now past 1415400000, RAM/commit 21.76/45.90, GPU 13.76 free 2%, Awake active. Next 14200 export and 28400 refinement.

### 2026-12-18 01:35:20 UTC - dec17-third checkpoint (458 min elapsed, 321 full min left)

2026-12-18T01:35:10+00:00 extend 1419900000 32016 355 [] wall 2719.33 cpu 6483.83. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 21.85/46.03, GPU free 13.76 load 2%, Awake active. Validation pending.

### 2026-12-18 01:37:18 UTC - Paired export at 14200 (460 min elapsed, 319 full min left)

Paired worker passed 1421000000. Memory planned 3 at 21.19/45.38, GPU 13.76 free load 0%, Awake active. Run continuation.py append/match/check 14200, archive_summary.py and extended_bounds.py on mask 8.

### 2026-12-18 01:37:35 UTC - Continuous result at 1420000000 (460 min elapsed, 319 full min left)

Checks passed, 1349065373 composites, 70934626 primes, 3990 prime squares, 3115 bases. Ordered block digest 09bc3f6d5c41737cba078265acc5f3f641b396f23bdfbfbc033bcba65017e3c7. No further composite unit jumps. Memory planned 8 at 21.68/45.87, GPU 13.76 free load 0% planned 7, Awake active. Run singleton_bounds.py gpu 28400 2026-12-18T01:55:00Z on mask 8.

### 2026-12-18 01:37:44 UTC - Third band candidates (460 min elapsed, 319 full min left)

GPU 28400 completed 1000 blocks in 0.912 s, controls 0.02146 CPU vs 0.00068 GPU. Continue singleton_bounds.py refine 28400 43500 27400 2026-12-18T02:39:00Z with same headroom on mask 8. Scratch band3.txt.

### 2026-12-18 01:44:22 UTC - dec17-third checkpoint (467 min elapsed, 312 full min left)

2026-12-18T01:44:14+00:00 extend 1424700000 32016 354 [] wall 3263.64 cpu 7810.41. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 18.9/43.06, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:46:59 UTC - band3 checkpoint (469 min elapsed, 310 full min left)

2026-12-18T01:46:35+00:00 28150 kept 11917 (44232, 2833841010) wall 530.94 cpu 530.02. Resume singleton_bounds.py refine 28400 43500 27400 2026-12-18T02:39:00Z on mask 8 if interrupted. RAM/commit 18.73/42.9, GPU free 13.76 load 0%, Awake active. Validation pending.

### 2026-12-18 01:53:31 UTC - dec17-third checkpoint (476 min elapsed, 303 full min left)

2026-12-18T01:53:14+00:00 extend 1429200000 32057 357 [] wall 3803.80 cpu 9107.09. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 18.46/42.67, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 01:56:00 UTC - band3 checkpoint (478 min elapsed, 301 full min left)

2026-12-18T01:54:36+00:00 27900 kept 15015 (44232, 2833841010) wall 1011.47 cpu 1009.47. Resume singleton_bounds.py refine 28400 43500 27400 2026-12-18T02:39:00Z on mask 8 if interrupted. RAM/commit 18.81/43.04, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:02:32 UTC - dec17-third checkpoint (485 min elapsed, 294 full min left)

2026-12-18T02:02:30+00:00 extend 1433900000 32057 354 [] wall 4359.89 cpu 10450.61. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 18.58/42.85, GPU free 13.78 load 2%, Awake active. Validation pending.

### 2026-12-18 02:05:01 UTC - band3 checkpoint (487 min elapsed, 292 full min left)

2026-12-18T02:04:09+00:00 27600 kept 16067 (44232, 2833841010) wall 1584.50 cpu 1581.23. Resume singleton_bounds.py refine 28400 43500 27400 2026-12-18T02:39:00Z on mask 8 if interrupted. RAM/commit 17.92/42.17, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:10:43 UTC - Third band matched, splitting remaining bounds (493 min elapsed, 286 full min left)

singleton_bounds.py refine 28400 43500 27400 passed 1000 blocks, 9366216 candidates, 16069 retained, peak 44232 at 2833841010. Table 2acd88f6f6d827e3206c6197b8b17da94142fa7c547ea5e113cdb6cd14842631 and digest ccc7c285ae85e907d812e7b21be9c88cb74faddb69c9ad281eefb68a2f5f1d04. Wall/CPU 1946.98/1942.70. To free time for the two exact trajectories split 28400 to 29164 once more at 28800. This processes 400 blocks before the prefix ends. No changes to the mathematical filters. Paired worker through 1438000000, RAM/commit 21.46/45.77, GPU free 13.78 load 2%, Awake active. Next 14400 append and 28800 GPU pilot.

### 2026-12-18 02:11:33 UTC - dec17-third checkpoint (494 min elapsed, 285 full min left)

2026-12-18T02:11:25+00:00 extend 1438500000 32057 354 [] wall 4894.41 cpu 11751.23. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 22.5/46.8, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:14:50 UTC - 14400 export and fourth band pilot (497 min elapsed, 282 full min left)

Paired endpoint 1440300000. RAM/commit 21.41/45.79 planned 8, GPU free 13.78 load 0% planned 7, Awake active. Run continuation.py append/match/check 14400, archive_summary.py and extended_bounds.py then singleton_bounds.py gpu 28800 2026-12-18T02:35:00Z on mask 8.

### 2026-12-18 02:15:10 UTC - 14400 passed, start band 4 (498 min elapsed, 281 full min left)

Prefix through 1440000000 with 1368116997 composites, 71883002 primes, 4009 squares, 3130 bases. Ordered digest 02a34a43ec70efe60df59b4881f891454051f9389b814549ceed89f7983cca14. GPU pilot 6 controls in 0.00054 s with copy vs 0.01612 CPU, 400 blocks passed preliminary check in 0.789 s. Continue singleton_bounds.py refine 28800 43500 28400 2026-12-18T02:49:00Z on mask 8 with same resource limits.

### 2026-12-18 02:20:34 UTC - dec17-third checkpoint (503 min elapsed, 276 full min left)

2026-12-18T02:20:29+00:00 extend 1443300000 32057 356 [] wall 5438.33 cpu 13057.75. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 19.13/42.89, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:24:26 UTC - band4 checkpoint (507 min elapsed, 272 full min left)

2026-12-18T02:24:14+00:00 28550 kept 45000 (44597, 2862219360) wall 543.68 cpu 542.75. Resume singleton_bounds.py refine 28800 43500 28400 2026-12-18T02:49:00Z on mask 8 if interrupted. RAM/commit 18.72/42.49, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:29:35 UTC - dec17-third checkpoint (512 min elapsed, 267 full min left)

2026-12-18T02:29:29+00:00 extend 1447800000 32057 353 [] wall 5978.86 cpu 14356.88. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 21.95/45.75, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:30:22 UTC - Fourth band matched, study the largest bounds (513 min elapsed, 266 full min left)

28800 refinement passed 400 blocks and 4146515 refinements, 59988 entries retained. Peak 44597 at 2862219360, next 44589 at 2864982120. Table 2e006b1d08cdaeed795ca04be2f54064f8d69c03ad0631db795b479cad32d74f and digest f5f8a98648b851ab86d1ee88b30964d987b1e801a79a48efcbeb434834f2ced7. Wall 855.34 CPU 853.77. To tighten earlier bounds if needed, collect all factors for the nine entries at or above 44490 in this band and n/p for the second case. Shared read-only base, RAM/commit 22.34/46.16 with planned 12, GPU 13.78 free load 2%, Awake active. singleton_bridge.py probe 2 2026-12-18T02:48:00Z 2862219360 2864982120 2860147290 2853991140 2858886030 2861678820 2873961090 2859644970 2861408550 mask 8.

### 2026-12-18 02:38:37 UTC - dec17-third checkpoint (521 min elapsed, 258 full min left)

2026-12-18T02:38:29+00:00 extend 1452300000 32109 357 [] wall 6518.40 cpu 15661.47. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 18.05/41.63, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:38:39 UTC - probe checkpoint (521 min elapsed, 258 full min left)

Collected 9529 1 wall 492.85 cpu 492.23. Resume singleton_bridge.py probe 2 2026-12-18T02:48:00Z 2862219360 2864982120 2860147290 2853991140 2858886030 2861678820 2873961090 2859644970 2861408550 on mask 8 if interrupted. RAM/commit 18.16/41.73, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:43:14 UTC - Nine exact moduli in the fourth band (526 min elapsed, 253 full min left)

singleton_bridge.py probe on mask 8 recovered 73 blocks, including both n/p for the second isolated case. 753.98 s wall, 752.89 CPU. The largest exact modulus of these nine is 44355 bits at 2862219360 vs its 44597 upper exponent. Others range 44148–44266. Coarse values alone can overstate a step by hundreds of bits. RAM/commit now 22.33/45.97, GPU 13.78 free load 0%, Awake active. Paired scan at 1454600000. Finish the 14582 scan before the last 364 upper blocks. Then choose a bracketing start based on the new peak or sharpen the earlier upper estimates.

### 2026-12-18 02:47:43 UTC - dec17-third checkpoint (530 min elapsed, 249 full min left)

2026-12-18T02:47:35+00:00 extend 1457200000 32232 355 [] wall 7064.34 cpu 16974.48. Resume continuation.py extend 14582 2026-12-18T03:50:00Z --gpu on mask 7 if interrupted. RAM/commit 22.2/45.85, GPU free 13.78 load 0%, Awake active. Validation pending.

### 2026-12-18 02:49:35 UTC - Paired main run finished (532 min elapsed, 247 full min left)

continuation.py extend 14582 2026-12-18T03:50:00Z --gpu finished 02:49:20 UTC exit 0. Last segment from 13951 took 7169.41 wall and 17207.75 CPU mask 7. RAM/commit 54.33/54.20 planned 43, GPU 14.07 free at 0% planned 7, Awake active. Final append/match/check, archive_summary, extended_bounds and singleton_bounds.py gpu 29164 2026-12-18T03:10:00Z.

### 2026-12-18 02:49:53 UTC - 14582 export verified, final modulus band (532 min elapsed, 247 full min left)

append, match, check, archive_summary and extended_bounds passed. Ordered block digest 8c6912d4f3ef4b0afbe81637a7daf3b42a33c03b6e34564d22891f5821a8d6ed. 1,385,453,975 composites, 72,746,024 primes (also counted by the independent front_limit sieve), 4030 prime squares and 3148 prime bases. Composite unit jumps still only 10,25. A(1458200000) has 32233 bits. GPU 29164 passed 5 controls 0.00041 vs 0.01148 s CPU, 0.753 total. Run singleton_bounds.py refine 29164 43500 28800 2026-12-18T03:22:00Z mask 7 now free, scratch band5.txt. Same resource limits.

### 2026-12-18 02:51:42 UTC - Plan a one-term tightening for the second prime (534 min elapsed, 245 full min left)

With start 28585, only 2853991140 has a pre-start upper exponent over 44343. Its exact LCM has 44178 bits. The 44355-bit modulus at 2862219360 could force agreement with this tighter start. Last upper band in progress. RAM/commit 25.67/51 planned 14 with shared mappings, GPU 14.07 free 2%, Awake active. Collect the two required operands for q−1 and check both earlier exact moduli again using singleton_bridge.py collect 2 2026-12-18T03:15:00Z 2862219360 2853991140 on mask 8.

### 2026-12-18 02:53:10 UTC - Second operands ready and start options (536 min elapsed, 243 full min left)

singleton_bridge.py collect 2 2026-12-18T03:15:00Z 2862219360 2853991140 completed 56.69 s, replayed 14581 and block 0. L(2916399592) has 32234 bits, L(2862219360) has 44355 bits. Start 28539 excludes the overestimated step at 2853991140, with estimated upper seed length only 44344 bits even without individual corrections. This should suffice to meet. Enabled prefetch of one block in singleton_bridge.py recover using the paired scan's snapshot approach. Mutable pointers are copied and raw input buffers pinned. Peak union of adjacent caches 11.03 GiB, raw base, sieve, two outputs and cache total 43.10 GiB before packed temporaries/overhead. Plan 46 GiB. Final band still running.

### 2026-12-18 02:58:08 UTC - band5 checkpoint (541 min elapsed, 238 full min left)

2026-12-18T02:57:24+00:00 28900 kept 8347 (44319, 2913330420) wall 450.72 cpu 490.02. Resume singleton_bounds.py refine 29164 43500 28800 2026-12-18T03:22:00Z on mask 7 if interrupted. RAM/commit 25.79/51.14, GPU free 14.07 load 0%, Awake active. Validation pending.

### 2026-12-18 03:00:25 UTC - Recover the second prime, 625 blocks (543 min elapsed, 236 full min left)

Last band passed 364 blocks, 3737697 candidates and 13520 retained, peak 44437 at 2880297420. Table 8da0af441141448d479fdaa5157539b4f6233bb7131b056d6dc941575cd0ed50 and digest bede9fc958b61b1464d2e0518391cf2e3f2775d6763d3563e873f4c3953dbdcc, wall/CPU 604.82/658.28. singleton_bridge.py bounds 2 43500 28539 reported 44344 bits with 29440 retained out of 27196427 candidates in the skipped interval. Use the unmodified sum of bounds. Memory planned 46 passed 54.30/54.21, GPU 14.07 free 0%, Awake active. Launch singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z mask 15, scratch recover2.txt, with two recurrences and at most two preparation threads. Check speed and first meeting before long monitoring.

### 2026-12-18 03:07:03 UTC - Two trajectories (550 min elapsed, 229 full min left)

28557 44178 44344 meet 0 wall 391.14 cpu 917.41. 19 of 625 blocks. RAM/commit 14.86/40.19 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:15:17 UTC - Two trajectories (558 min elapsed, 221 full min left)

28585 44178 44344 meet 0 wall 876.34 cpu 2151.53. 47 of 625 blocks. RAM/commit 14.32/39.66 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:23:23 UTC - Two trajectories (566 min elapsed, 213 full min left)

28614 44287 44344 meet 0 wall 1371.09 cpu 3419.19. 76 of 625 blocks. RAM/commit 13.76/39.1 GiB, GPU free 14.07 load 1%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:31:24 UTC - Two trajectories (574 min elapsed, 205 full min left)

28642 44355 44355 meet 2864200001 wall 1845.22 cpu 4638.19. 104 of 625 blocks. RAM/commit 13.17/38.51 GiB, GPU free 14.07 load 2%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:31:50 UTC - First agreement at 2862219360 (574 min elapsed, 205 full min left)

The two trajectories met in block 28622 at 2862219360 (03:25:37 UTC) with 44355 bits. This is the predicted large modulus. Every subsequent completed block so far agrees throughout. Block 28643 at 03:31:29, wall 1863.38 CPU 4701.50, mask 15. RAM/commit 14.47/39.80, GPU 14.07 free load 2%, Awake active. Continue to q=2916399593, verify with singleton_records.py write/match/check 2 43500 28539. No inference yet at q.

### 2026-12-18 03:37:31 UTC - Review of the mixed-index count and replication steps (580 min elapsed, 199 full min left)

Updated smooth.md, smooth101.md, problem.md, queue.md and reproduce.md with the extended continuous endpoint, the two sets of refinement commands and the local type checker. On rederiving (4)–(9) in jump-mass.md, the collision tail needs the conditioning mass at least 1, the distinction between U and U_S is essential and disjointness S from T0 holds by using only the other colors in b. No error found. Seeking o(log log X) for mixed indices: at present the prime-class proof alone also counts the primes themselves. A bound on log A(x) by x to a power below 1 would help via counting distinct exponents in one class, but an LCM bound by the sum loses a diverging prime harmonic sum, and knowledge of just pairwise intersections remains insufficient. No improvement claimed yet. Second recovery active, block 28662, with agreeing full blocks. Await the ongoing paired run.

### 2026-12-18 03:41:06 UTC - Two trajectories (584 min elapsed, 195 full min left)

28676 44355 44355 meet 2867600001 wall 2430.38 cpu 6142.27. 138 of 625 blocks. RAM/commit 14.2/39.53 GiB, GPU free 14.07 load 2%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:50:07 UTC - Two trajectories (593 min elapsed, 186 full min left)

28707 44355 44355 meet 2870700001 wall 2968.32 cpu 7497.34. 169 of 625 blocks. RAM/commit 14.7/40.06 GiB, GPU free 14.07 load 2%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 03:59:13 UTC - Two trajectories (602 min elapsed, 177 full min left)

28739 44355 44355 meet 2873900001 wall 3513.37 cpu 8903.81. 201 of 625 blocks. RAM/commit 14.76/40.09 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:08:14 UTC - Two trajectories (611 min elapsed, 168 full min left)

28771 44355 44355 meet 2877100001 wall 4064.20 cpu 10305.45. 233 of 625 blocks. RAM/commit 14.23/39.56 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:17:20 UTC - Two trajectories (620 min elapsed, 159 full min left)

28803 44355 44355 meet 2880300001 wall 4607.00 cpu 11714.58. 265 of 625 blocks. RAM/commit 14.26/39.59 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:26:22 UTC - Two trajectories (629 min elapsed, 150 full min left)

28835 44355 44355 meet 2883500001 wall 5148.52 cpu 13125.47. 297 of 625 blocks. RAM/commit 14.83/40.17 GiB, GPU free 14.07 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:35:27 UTC - Two trajectories (638 min elapsed, 141 full min left)

28867 44355 44355 meet 2886700001 wall 5696.67 cpu 14519.67. 329 of 625 blocks. RAM/commit 14.26/39.91 GiB, GPU free 14.17 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:44:29 UTC - Two trajectories (647 min elapsed, 132 full min left)

28898 44355 44355 meet 2889800001 wall 6228.25 cpu 15869.16. 360 of 625 blocks. RAM/commit 12.91/38.51 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 04:53:35 UTC - Two trajectories (656 min elapsed, 123 full min left)

28930 44355 44355 meet 2893000001 wall 6773.59 cpu 17258.61. 392 of 625 blocks. RAM/commit 16.44/38.77 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:02:36 UTC - Two trajectories (665 min elapsed, 114 full min left)

28962 44355 44355 meet 2896200001 wall 7327.45 cpu 18672.33. 424 of 625 blocks. RAM/commit 17.26/39.48 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:11:42 UTC - Two trajectories (674 min elapsed, 105 full min left)

28993 44355 44355 meet 2899300001 wall 7860.89 cpu 20033.88. 455 of 625 blocks. RAM/commit 17.14/39.39 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:15:25 UTC - Plan for the remaining verification (678 min elapsed, 101 full min left)

The 1067 times 101^k exclusion admits a small Lean proof of the entire k=70+352723653*j progression. Use ZMod.natCast_eq_natCast_iff and Mathlib.Tactic.ReduceModChar to certify the large exponent via modular squaring, then crossed_divisors with the two residues modulo 5 as numerical hypotheses. No change to Proof.lean before the worker completes and Verify demo passes. At 29006 of 29163 (zero-based) the two trajectories still agree. Check the second case before deciding which additional implication to formalize. Keep mask 15 for the current run.

### 2026-12-18 05:20:43 UTC - Two trajectories (683 min elapsed, 96 full min left)

29025 44355 44355 meet 2902500001 wall 8409.35 cpu 21454.73. 487 of 625 blocks. RAM/commit 17.73/40.02 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:29:49 UTC - Two trajectories (692 min elapsed, 87 full min left)

29056 44355 44355 meet 2905600001 wall 8941.84 cpu 22812.02. 518 of 625 blocks. RAM/commit 17.7/40.01 GiB, GPU free 14.06 load 2%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:38:50 UTC - Two trajectories (701 min elapsed, 78 full min left)

29088 44355 44355 meet 2908800001 wall 9498.13 cpu 24223.92. 550 of 625 blocks. RAM/commit 17.04/39.21 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:47:56 UTC - Two trajectories (710 min elapsed, 69 full min left)

29119 44355 44355 meet 2911900001 wall 10018.83 cpu 25595.92. 581 of 625 blocks. RAM/commit 17.36/39.59 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 05:56:57 UTC - Two trajectories (719 min elapsed, 60 full min left)

29152 44355 44355 meet 2915200001 wall 10590.53 cpu 27052.09. 614 of 625 blocks. RAM/commit 17.34/39.66 GiB, GPU free 14.06 load 0%, Awake active. Restart singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z on mask 15 if interrupted, validate final ledger before drawing conclusions.

### 2026-12-18 06:00:18 UTC - Second recovery complete (723 min elapsed, 56 full min left)

singleton_bridge.py recover 2 43500 28539 2026-12-18T06:48:00Z finished all 625 blocks 06:00:06, exit 0, wall 10780.76 CPU 27524.03, 44355 endpoint bits, RAM/commit after exit 54.17/54.19 GiB, GPU free 14.06 load 0%, Awake active. Export and independently check the prime-index term.

### 2026-12-18 06:01:03 UTC - Both terms coprime to the second prime value (724 min elapsed, 55 full min left)

singleton_records.py write, match, check 2 43500 28539 exit 0. Complete suffix 2862300001..2916400000 has 51616881 composites with minimum gap bit length 215. Total across five separated ranges 130945706 composites in 137300000 steps. Second prime term 44355 bits and 37 mod 72. Both maximal proper divisors 70274689 and 57750487 give gcd 1. Independent literal prefix, trial division, byte remainders and lcm check gave A(83)=18544, A(101)=31249, L has 13985 bits and is coprime to 3A(q). This refutes the proper-divisor method here, with no conclusion about the jump. For m=A(2q)/(3A(q)), the residue (-3A(q))^(-1) mod L is 13981 bits. Develop and verify an exact criterion. RAM/commit 54.16/54.18 planned 22 passed, GPU free 14.06 load 0%, Awake active, no Python or Lean workers seen (process query exit 1 for absent names). Start Verify demo on mask 8.

### 2026-12-18 06:03:25 UTC - Lean checks for the new 101 tests (726 min elapsed, 53 full min left)

Verify demo exit 0, expected propext/Classical.choice/Quot.sound only for consecutive_even. RAM/commit 53.83/53.88 before -PlannedGiB 22, GPU 14.06 load 0%, Awake active. Verify oeis-a211384 -PlannedGiB 22 on mask 8, output verify-record3.txt. Candidate tail_progression, multiplier_residue, singleton_residue. No formal claim until exact statement and axiom check.

### 2026-12-18 06:05:28 UTC - Lean attempt 3 failed during kernel reduction (728 min elapsed, 51 full min left)

The launcher exited 1. Warning for exponents during push_cast and kernel deep recursion at singleton_residue, so no new claims from this file. Retain the divisions and subtraction literally in all occurrences of a in the statement, avoid any conversion that may unfold the sequence, and rewrite the casts directly. Retry verify-record4.txt on mask 8. RAM/commit 53.81/53.86 GiB, GPU 14.06 free 0%, Awake active. Separate exploratory test with front_limit.inputs up to 2^32-1 using the existing list found 7 larger index divisors and 3 predecessor divisors before searching for extra primes. Next check if a new interval would yield a stronger finite obstruction.

### 2026-12-18 06:05:59 UTC - Extend the crossed-divisor boundary (728 min elapsed, 51 full min left)

Look for a predecessor divisor within one of the five reconstructed intervals, or give the first unavailable operand for each early exponent. Test the 108 cases on the remaining uint32 range [1458200001,4294967295]. The CUDA products use uint64, the last block is truncated, and all exponents are at most 100. GPU controls and a later CPU prime-product test planned. Memory 49.07/45.74 GiB -PlannedGiB 2, GPU -PlannedGiB 1 at 14.06 load 0%, mask 3 within aggregate with Lean mask 8.

### 2026-12-18 06:07:30 UTC - Through the uint32 boundary (730 min elapsed, 49 full min left)

CUDA outer 108 cases, 7 additional divisors, wall 4.64 s after checks. Controls 145 and 0 hits, 0.00129 and 0.00021 s GPU vs 0.09026 and 0.13718 CPU. Trial factorization gives four additional primes 2322682889,2956198547,3574057633,4107063943 and three doubles of known primes. CPU verify complete product over primes through 4294967295 via front_limit.sieve with the enlarged candidate list. Memory -PlannedGiB 44 passed at 53.63/53.68 GiB (need only 1), GPU 14.06 free load 0%, mask 8. Verify-record4 exited 0, no warnings, preview matched 120 and reviewed the 3 new types and axiom triples. Update the audit and check it again.

### 2026-12-18 06:08:40 UTC - Verified types and new predecessor replay (731 min elapsed, 48 full min left)

audit_types.py verify-record4.txt matched all 123 types and 123 reports, LF SHA d31fbeb93ee6427f21ddf174cb4625b779885fe5aa38975902e36d9017b6c99c. Verified the 3 extra theorems with no warnings and only propext, Classical.choice and Quot.sound. Among the 7 new predecessor divisors only 2138539682 is in an authenticated range. replay101.py 2026-12-18T06:18:00Z --outer will reconstruct its full block from a committed seed with Python integers, check SHA-256 of the whole block then keep four terms. Mask 7 alongside CPU sieve 8. RAM/commit 53.66/53.69 -PlannedGiB 43 passed. GPU 14.06 free load 0%, Awake active.

### 2026-12-18 06:11:44 UTC - Further exclusion and a test of a whole family (734 min elapsed, 45 full min left)

replay101.py --outer reproduced the full 21385 block, SHA-256 and summary on Python integers in wall 122.46 CPU 148.86 with the previous seed and existing operands. For n=23*101^54 the divisor at e=2138539682 gives gcd 1640 on both d=23696923 and 104060401, yielding a new periodic exclusion. outer_limit.py check computes 276 maximal known pairs and no other new hits. check_singletons.py passed. Tool note: a PowerShell Get-ChildItem array filter was invalid, Test-Path succeeded. Try bounding increments up to d=1526916283, the first new index divisor for nine cases. Since d=149683*101^2 a factor of 3 in A(d) would eliminate that entire tail. Reuse the existing binary-coarse GPU hashes for comparison if proceeding further. First estimate the leading modulus and whether reaching d is feasible. Memory -PlannedGiB 38 passed at 53.67/53.68 GiB. GPU 14.06 free load 0%, Awake active. Mask 7 with CPU sieve 8. binary_filter.py sieve 32500 14582 15270 2026-12-18T06:34:00Z

### 2026-12-18 06:12:59 UTC - Prime completeness and second refinement (735 min elapsed, 44 full min left)

Complete 203280221 primes through 2^32-1, elapsed 319.01 s, exact segmented CPU product against the 38501-bit residual, no omissions in the enlarged list. For 62 cases all possible pairs now ruled out through that limit. For k=54 the order computed was 1069269840. Start cascade.py outer 14582 2026-12-18T06:35:00Z on mask 8 with first filter on 7. Shared 25.48 GiB immutable cache mapped read only. Incremental Memory -PlannedGiB 11 passed at 26.96/52.47 GiB, GPU 14.06 load 0%, Awake active. First upper at 1526581980 has exponent 33665, a mere 334303 steps before the target, but its exact size and earlier competition remain unknown.

### 2026-12-18 06:13:35 UTC - Probe for a short recovery (736 min elapsed, 43 full min left)

Preliminary list five upper exponents at least 33540 since 1520000000. Reconstruct authenticated operands for large moduli from the old prefix. binary_terms.py binary-filter-32500-15270.jsonl:33540:1520000000 2026-12-18T06:29:00Z on mask 3 inside the aggregate 15, additional host budget 14 GiB allowing for shared read-only files. RAM/commit 25.62/51.08, GPU 14.06 load 0%, Awake active. If the largest earlier estimate exceeds all later true moduli, start before it or use the exact modulus in its place. No inference from upper bounds alone.

### 2026-12-18 06:16:57 UTC - Seed planning at d=1526916283 (739 min elapsed, 40 full min left)

binary_terms.py probe exited 0, 30 regenerated or loaded blocks, 39 terms, wall 138.51 CPU 154.00. Exact bit lengths 33159,33331,33328,33402,33278 in ascending index order from 1522280760. Use first=15213 to start before 1521319800 with all earlier skipped bounds seen so far giving a 33240-bit sum. Estimated 57 blocks to recover. Need both full ledgers to compare, then outer_bridge.py bounds 15213 and recover 15213 after resource checks. Existing refined ledgers above 21475 and the earlier binary scan have no retained estimates through 2393389223, 2510298074 or 2124701602 at their respective high thresholds. This does not decide whether a new coalescence is possible. RAM/commit 25.79/51.25 GPU 14.06 free load 0%, Awake active. Existing two passes remain on 7 and 8.

### 2026-12-18 06:17:37 UTC - Cross-check of the saved boundary program (740 min elapsed, 39 full min left)

Run outer_limit.py full 2026-12-18T06:32:00Z on mask 4, inside 15. Earlier interactive sieve completed with the expected total. This replay checks the saved generalized divisor routine with all divisors, the two thresholds, 276 pairs, 62 full exclusions at this cutoff and seven extra predecessor divisors. The saved program checks the final count explicitly. RAM/commit 25.76/51.20 -PlannedGiB 2, GPU 14.06 free 0%, Awake active. No new claim of jumps.

### 2026-12-18 06:19:47 UTC - Bound passes agree on the 149683 family (742 min elapsed, 37 full min left)

Both 688-block passes exit 0. Reverse 421.99 wall 426.70 CPU, forward 390.25 wall 387.47 CPU, 74701 equal retained pairs. outer_bridge.py bounds 15213 verifies 6067846 refinements and 27391 retained pairs in the skipped 63100000 steps. Upper seed 2^33327 after including earlier blocks. This is smaller than the known 33402-bit modulus near the target. Test outer_bridge.py recover 15213 2026-12-18T06:49:00Z on mask 11 with independent sieve on 4. RAM/commit 53.67/53.69 planned 44, GPU 14.06 free 0%, Awake active. Upon completion run outer_bridge.py write/match/check 15213.

### 2026-12-18 06:21:05 UTC - Public status recheck (744 min elapsed, 35 full min left)

At 06:20 UTC Left to Solve root API https://lefttosolve.com/api/problems/oeis-a211384 solution null, statement exactly as in problem.md. H3 API /api/problems/oeis-a211384.R1.H1.R1.H2.R1.H3 solved false, refuted false, solution null and same statement. https://wiki.lefttosolve.com/api/frontier/oeis-a211384 openNeeded=5, ready=0, leaves R1.H1.R1.H1, R1.H1.R1.H2.R1.H1 through H3, R1.H2. Public toolchain at google-deepmind/formal-conjectures 9097e2f90e66d2f6244209cb1c07f7120d17ec53 still Lean 4.33.1. Web tool first extractor failed on a plain string result, direct opens for OEIS and Wiki failed, but indexed OEIS and A211384/internal still give Lowell's conjecture and Wiki via Invoke-RestMethod succeeded. Search by ID, theorem and H3 found no resolution. No novelty inference. RAM/commit 21.59/47.02 GPU free 14.06 load 2%, Awake active, outer block 15213 not converged yet. Same restart commands as above.

### 2026-12-18 06:23:56 UTC - Complete second prime-product test and begin final checks (746 min elapsed, 33 full min left)

outer_limit.py full exit 0, 203280221 primes through 4294967295, wall 355.61 s. Recovery through 1522400000. RAM/commit 21.71/47.20 -PlannedGiB 4 passed, GPU 14.06 free 0%, Awake active. Use the freed CPU on mask 4 within the total mask 15. In order: check_front.py table, eleven101.py check, front_limit.py check, outer_limit.py check, check_record.py ledger --higher, check_record.py ledger, check_record.py constants .local/a211384-dec16/c_all_rounded.txt --higher, continuation.py check 14582, continuation.py match 14582, archive_summary.py 14582, extended_bounds.py 14582, singleton_records.py check 1 40900 24698, singleton_records.py check 2 43500 28539, check_singletons.py, audit_types.py .local/a211384-dec16/verify-record4.txt. Outputs in checked-final.txt. Stop at first failure.

### 2026-12-18 06:24:02 UTC - Fix PowerShell datetime comparison (747 min elapsed, 32 full min left)

The first audit shell command raised its own time guard before any test. The [datetime] cast converted a Z suffix to local time, compared to a UTC object without converting it back. Use [datetimeoffset]::Parse(...).UtcDateTime explicitly. The Python workers use aware UTC timestamps and are unaffected.

### 2026-12-18 06:25:45 UTC - All 15 checkpoint tests passed, smaller divisors (748 min elapsed, 31 full min left)

All exit 0 in checked-final.txt, including table, both match and check, two ledgers, exact constants, outer arithmetic and the Lean audit. Initial intuition about 25 at index 23 was wrong. A(23)=199, coprime to A(2138539682). The literal prefix through 10201 gives a cleaner input for each progression. A(11)=22 and gcd with A(1410894614) is 11, while A(101^2)=3042493721933775234238181379253 and gcd with A(2138539682) is 41. Also gcd of this last small term with A(1410894614) is 97949. Verify the two smaller common factors, add a lemma for all multiples of 11 and one for all multiples of 10201 with the corresponding shifted divisibilities, then specialize to progressions. RAM/commit 20.71/46.20 GiB planned 3, GPU free 14.06 load 0%, Awake active. Only the 1526916283 recovery remains running, through 1523000000 at 06:25:12 UTC.

### 2026-12-18 06:31:33 UTC - Agreement near the new shared divisor (754 min elapsed, 25 full min left)

The first meeting is 1525032600 at 06:30:22 UTC, wall 634.79 s, 33331 bits. Through 1525500000 all later blocks agree and 15 remain. RAM/commit 20.76/46.25 GPU 14.06 free load 0%, Awake active. outer_limit.py check with literal A(11) and A(10201) passed. After the job exits check archive, family and counts and run Lean demo before new changes. Restart outer_bridge.py recover 15213 2026-12-18T06:49:00Z on mask 11 if interrupted.

### 2026-12-18 06:35:07 UTC - Sixth range and exact divisor term (758 min elapsed, 21 full min left)

Recovery exit 0 at 06:34:49 UTC, wall 901.44 CPU 1459.55. outer_bridge.py write, match and check 15213 all passed. First meeting 1525032600. Complete suffix 1525100001..1527000000 contains 1810176 composites, minimum gap bits 355. Across six ranges 139200000 steps and 132755882 composites. A(1526916283) is 33402 bits, 8 mod 72, so the hoped-for factor 3 is absent. Check the gcd for k=33 and any new period exclusions using 2 or other factors. Memory -PlannedGiB 22 at 53.79/53.85, GPU 14.06 load 2%, Awake active. Start Verify demo on 8 without heavy concurrent work.

### 2026-12-18 06:35:41 UTC - Prove the smaller witness implications (758 min elapsed, 21 full min left)

Demo exit 0 with standard axiom triple. A(1646)=239304088569783, gcd with A(1526916283) is 1, so no k=33 exclusion. Test periodic_exclusion, eleven_progression and square_progression in Verify oeis-a211384 -PlannedGiB 22, mask 8, verify-record5.txt. Memory 53.74/53.80, GPU 14.06 free 0%, Awake active.

### 2026-12-18 06:36:27 UTC - Test periodic exclusions with the new factor (759 min elapsed, 20 full min left)

outer_orders.py write searches predecessor divisors through 100000 in the row 149683*101^k. Require a common factor with A(1526916283), verify each progression directly and compare two CRT counts to see if the upper fraction falls. Memory 41.15/37.8 planned 4, GPU 14.06 free 0%. Mask 4 separate from Lean on 8.

### 2026-12-18 06:38:46 UTC - Verified progressions and final period search (761 min elapsed, 18 full min left)

Verify-record5.txt exit 0, all 126 type and axiom checks passed with no warnings. LF SHA cdcec149620a8bcdfa9ab31c1c022f0244708c580474d89951ee97bafd3dbee2. Reviewed periodic_exclusion, eleven_progression using only 11 | A(1410894614), and square_progression using 41 in A(10201), A(2138539682). outer_orders.py write and all verified 49 further progressions and a new 149683 row fraction 0.155221611. Contribution 0.427953286 combined 0.655865008. Try million_orders.py search 2026-12-18T06:46:00Z, CPU sequential changing factorization, small-order and gcd tests using the validated 10 initial blocks, solely for positive witnesses. Require literal recurrence to 1000000, direct checks and both rounding directions by two CRT methods. No effect on earlier verified results unless new checks pass. Mask 8, -PlannedGiB 5 passed at 53.74/53.78, GPU 14.06 free 0%, Awake active.

### 2026-12-18 06:39:52 UTC - Check the larger progressions table (762 min elapsed, 17 full min left)

million_orders.py search exited 0, 358873 candidate hits before redundancy removal, 80163 additional records. Run million_orders.py check 2026-12-18T06:49:00Z for the independent recurrence, witness and CRT checks before using these numbers. RAM/commit 53.73/53.77 GiB, planned 6 passed, GPU 14.06 free load 0%, mask 8. The 46 GiB simultaneous replay plan failed the 8 GiB commit condition. Defer replay101.py --shared until the verification completes, budget 43 GiB as in the previous Python replay. outer_limit.py check including the shared value gives 258 maximal pairs, all 106 cases fail through 2124701601, 62 through 4294967295.

### 2026-12-18 06:41:45 UTC - Stronger 101-smooth coefficient and third replay (764 min elapsed, 15 full min left)

million_orders.py check exit 0 after independently recomputing the first 1000000 values by all multiples and both CRT bounds. All 80163 extra witnesses valid, 95398 in the count including 49 from the new shared term. Linear coefficient 0.393976853 for these 13 tails, combined 0.621888575 outside the joint family. A separate index-only check retained all 108 before the two large predecessor hits, first exponents unchanged. Replay replay101.py 2026-12-18T06:50:00Z --shared on mask 7 with incoming block hash from the matched recovery and full Python re-evaluation. RAM/commit 53.74/53.78 GiB, planned 43 passed, GPU 14.06 free load 0%, Awake active.

### 2026-12-18 06:42:46 UTC - First exponents in final table (765 min elapsed, 14 full min left)

The revised million_orders.py check recomputes the first exponents using the 54 omitted progressions and the two larger hits as well as the CRT calculation. Recheck and compare the output with the updated table in tail101-results.md. Memory -PlannedGiB 6 passed at 20.05/45.54, GPU 14.06 free load 0%, Awake active, mask 8 separate from replay 7. million_orders.py check 2026-12-18T06:49:00Z

### 2026-12-18 06:43:31 UTC - Independent shared replay and concrete growth implication (766 min elapsed, 13 full min left)

replay101.py --shared exit 0, 4737 primes, 4 selected terms and full block hashes confirmed in 93.17 wall 101.48 CPU seconds. Final H3 task: deduce 123137 from the 63293-prime hypothesis inside Lean using the degree-five exponential Taylor bound, then prove t≥j+13 under the two finite prime assumptions. This leaves only the specific prime-supply estimates outside Lean for this implication. Verify demo -PlannedGiB 22 on mask 4 with the CRT check on mask 8. Memory 49.15/49.20 GiB, GPU 14.04 free 0%, Awake active.

### 2026-12-18 06:44:45 UTC - Concrete exponent gap check (767 min elapsed, 12 full min left)

Verify demo passed on mask 4 with standard axiom triple. The amended million_orders.py check exited 0 preserving 13 row counts, first exponents and 0.621888575. Test records_123137 and seven_records, Verify oeis-a211384 -PlannedGiB 22 on mask 8, output verify-record6.txt. RAM/commit 49.39/49.47, GPU 14.04 load 0%, Awake active. If blocked retain the 126-statement checked version.

### 2026-12-18 06:45:36 UTC - Cross-check the high-threshold prime certificates (768 min elapsed, 11 full min left)

Use sample_record.py 2026-12-18T06:52:00Z to read all 3243 raw lists, compare digests, and independently recompute the base-3 order conditions in Python at both endpoints and 32 digest-selected positions per interval. This complements full GMP/Python verification. RAM/commit 35.61/32.29 GiB, planned 2, GPU free 14.04 load 0%, Awake active, mask 4 alongside Lean 8.

### 2026-12-18 06:47:10 UTC - Two exact Lean deductions and sampled orders (770 min elapsed, 9 full min left)

Verify-record6 exit 0, statements reviewed: records_123137 uses 63293 distinct primes with the gcd condition, seven_records assumes exactly two such intervals and the two term equalities and gives j+13≤t. No warnings or extra axioms. Updated audit and checked 128 types and 128 axiom reports, LF SHA b6bae00ecd6d1a72469d435d52403b712bec39c9d68cafe44d7f24f892a45144. sample_record.py rehashed all 14787017004 bytes in 3243 lists and independently passed 110249 order samples, wall 37.59s CPU-only. Link and AST check passed including all 13 updated rows compared to millionfinal.txt. Memory 49.37/49.45, GPU free 14.04 load 0%, Awake active. Remaining time for final mathematical and data audit.

### 2026-12-18 06:47:57 UTC - Check a larger exact prime cutoff on the 62 survivors (770 min elapsed, 9 full min left)

The smallest untested index divisor in these rows is often 101^5. Verify the interval 2^32 through 101^5-1=10510100500 using exact CPU prime products on the residuals of just the 62 cases. This goes beyond the verified uint32 GPU kernel, no floating-point screen used. Four contiguous pieces, worker pool within mask 15, 3 GiB planned with 49.38/49.47 available, GPU 14.04 free load 0%, Awake active. next_limit.py 2026-12-18T06:55:10Z. Keep the uint32 claim separate until the check passes.

### 2026-12-18 06:50:27 UTC - Extension through 101^5-1 (773 min elapsed, 6 full min left)

next_limit.py exact CPU controls all four child masks 15, exit 0. Each contiguous piece finished in 133 s, 273898947 primes in (2^32−1,10510100500], two residual factors 8518547003 and 9511188847. The 62 cases fail through 4474597242, 34 through 10510100500. Check endpoints and total independently via archive_summary.prime_counts using distinct quotients. Memory 53.67/53.76 planned 2, GPU free 14.04 load 0%, Awake active. Mask 8.

### 2026-12-18 06:51:21 UTC - Check archived index operands separately (774 min elapsed, 5 full min left)

next_limit.py check passed with trial divisions and independent quotient prime counts. Final targeted replay: authenticate all 500 base blocks, compare small operands and recompute complete blocks at 57750487, 60114493 and 70274689 for the two isolated n/p pairs outside the cache. Python segmented factorization, LCM and byte packing with previous block hash checked. Mask 7, RAM/commit 53.64/53.74 GiB planned 40 passed, GPU 14.04 free 0%, Awake active. replay_operands.py 2026-12-18T06:55:20Z.

### 2026-12-18 06:51:49 UTC - Replay ledger selection corrected (774 min elapsed, 5 full min left)

The first operand check reached the block endpoint assertion but used wide.csv, which begins above 100000000. These three blocks belong to verification.csv. Corrected the source and indices and rerun replay_operands.py 2026-12-18T06:55:20Z. No term disagreement. RAM/commit 53.65/53.74 planned 40, GPU 14.04 free 0%, mask 7.

### 2026-12-18 06:52:56 UTC - Independent block hash agreement (775 min elapsed, 4 full min left)

Corrected replay_operands.py exit 0 in 28.95s on mask 7. 100 operands through 50 million matched directly. Python replays of blocks 577, 601, 702 match the SHA-256 and the three larger index divisors. All 500 input digests and the preceding block digests passed. Prepare closing checks with no accelerated workload. RAM/commit 53.63/53.73 GiB planned 4, GPU 14.04 free 0%, Awake active. Check launcher, relevant saved tables, archive audit, file integrity, links, types and whitespace.

### 2026-12-18 06:53:37 UTC - Independent coverage check (776 min elapsed, 3 full min left)

The lab Run launcher and literal OEIS b-file comparison passed all 10000 entries. 30 Python files parsed and 10 changed JSON files read, 401 local links checked, all 13 printed table rows and 95398 total progressions match millionfinal.txt, git diff --check exit 0 with CRLF advisory notices. Added check_ranges.py to merge contiguous complete suffixes, check matching digests and minimum step records and sieve each whole range independently for the exact composite counts. Mask 8, RAM/commit 53.63/53.72 planned 4, GPU 14.04 free 0%, Awake active.

### 2026-12-18 06:54:13 UTC - Reconciliation of all disjoint ranges (777 min elapsed, 2 full min left)

check_ranges.py confirmed 132755882 composites and 139200000 steps with location and matching block commitments. Run the original record checkers together once more as a cross-check of the aggregate with the final sources, including the frozen base index in outer_bridge.py. Mask 4, memory 53.62/53.72 GiB planned 3, GPU 14.04 free 0%, Awake active. bridge_records.py bridge, bridge_records.py fifth, bridge_records.py mixed59, bridge_records.py pair101, singleton_records.py match 1 40900 24698, singleton_records.py match 2 43500 28539, outer_bridge.py match 15213, outer_limit.py check, next_limit.py check, audit_types.py .local/a211384-dec16/verify-record6.txt.

### 2026-12-18 06:55:12 UTC - Session delta certified (778 min elapsed, 1 full min left)

All 10 closing archive cross-checks passed, including the three full ledger matches, independent arithmetic and exact types. Recomputed SHA-256 of ordered digests at both the starting 12296 and final 14582 blocks. They match adec88f6215bef16e19825590a97c11b61bcbc1efa182df6fa0a41da50edcef0 and 8c6912d4f3ef4b0afbe81637a7daf3b42a33c03b6e34564d22891f5821a8d6ed. New continuous steps 228600000 of which 217723243 composite. Including the three new separated ranges, 302400000 steps and 288127650 composites added. Total covered composites 1518209857. PowerShell Select-Object failed to combine two index arrays during source viewing, resolved by reading slices separately. No numerical failures. Memory 53.63/53.73 GPU 14.04 free load 0%, Awake active. Final file checks and status handoff next.

### 2026-12-18 06:55:45 UTC - Closing assessment for the thirteen-hour continuation (778 min elapsed, 1 full min left)

A211384 only. The target and H3 remain open. No counterexample was found. Continuous coverage now ends at 1458200000 with 10 and 25 the only composite jumps. Two implementations shared archived operands. The six separately enumerated ranges are in bridges.md and their gaps are untested. At 4989502919 the common divisor 61 excludes a jump. The other isolated case 5832799187 reduces exactly to the multiplier congruence in singleton.md. Both prime-index values were recovered by two monotone recurrences. The 101-smooth reduction, 95398 progressions used in the count and the further exclusions are in tail101-results.md. The bound outside the two-variable family is 0.621888575 log X + O(1).

The reciprocal-sum proof in jump-mass.md is informal and self-reviewed. The finite growth argument in ap-record.md uses separate analytic and prime-supply inputs. Two sets of 63293 primes suffice to force t≥j+13 in the 5q case. All 128 exact Lean types and dependency reports are in lean-audit.md, checked locally on Lean 4.36.0. This includes conditional implications and supporting lemmas only. The upstream revision pins 4.33.1 and has not been compiled here. No priority or publication claim. No submission or automatic paid request, and no other model solicited for review.

Operational issues included a server restart, a memory-guard pause, a failed Lean attempt and shell and retrieval errors detailed above. Completed ledgers were reconciled after recovery. No unresolved worker failure contributes a claimed result. The direct OEIS refresh was unavailable on the final search, indexed text agreed, and the live tracker APIs still showed five open leaves. Checked 31 Python sources by AST, 10 JSON files, 404 relative links, table rows against checker output, git diff --check exit 0. Standard LF-to-CRLF notices. No unrelated paths in git status. Resources at the last check 53.60 GiB RAM, 53.71 GiB commit headroom, GPU 14.04 GiB free at 2%, Awake active. No remaining Python or Lean workers observed.

Next start from queue.md, first the two simultaneous powers for q and 5q. For computation, use reproduce.md. The first missing term in 15 early tests is at 2393389223 and in nine others at 2613873637. No job should auto-resume. Review public status again and give new work a new time budget.

### 2026-12-18 06:56:22 UTC - File audit before expiry (779 min elapsed, 0 full min left)

Direct CSV parse with all fields present: 3842 new continuation blocks relative to the 10740-block baseline, 539 continuation gcd rows, 80163 million-order rows, 3243 high-threshold lists, 49 extra shared-divisor rows. Source files and small certificates are in the campaign and visible to Git. No commit. SHA-256 of the current bytes: continuation.csv E67D0B7726F4BF3BFD1D6562A77EB2B044A1C55089A6FE080CF54352BDAA58D7, continuation-gcd.csv 0F943C2DBEC23E60E0BB2E3CFCECB22612EA0306BB5223F9183BFA780B8361CE, million-orders.csv 0CB36D501101509D08F6BEEEC6C0860410BCD812DE58A49C019851E4737329D5, lean-audit.md FFB49F36721303D7674F5A21D022033B6AA531FE426FDEA8A8F72B183F3A2277. For the proof itself use the LF-normalized digest recorded in lean-audit.md. RAM/commit 53.61/53.71 GiB, GPU free 14.04 GiB at 0%, Awake active.

### 2026-12-18 06:57:02 UTC - End of requested session

Elapsed 46,800 seconds (13 hours) since 2026-12-17 17:57:02 UTC. Final type check matched 128 statements and 128 axiom reports. Git diff --check passed. No compute workers before expiry or at close. StopAwake and AwakeStatus both reported inactive at 06:57:02 UTC. The conjecture and H3 remain open. No automatic continuation. See resume.md, queue.md and the closing assessment above.

### 2026-12-18 07:58:29 UTC - Nine-hour continuation (1 min elapsed, 538 full min left)

Start 2026-12-18T07:57:21Z, duration 32400 seconds, deadline 2026-12-18T16:57:21Z. A211384 only, active OpenAI session with self-review. No other research workers detected. Initial Awake attempt returned already active for this campaign through 16:56:33Z. StopAwake then Awake with the current deadline and AwakeStatus confirmed active. List and setup Check, Local, Test passed, demo axioms propext, Classical.choice, Quot.sound only. RAM/commit 53.48/53.64 GiB, RTX 5080 free 13.99 GiB, load 0%, NVRTC 13 present, nvcc absent. Read problem, queue, resume and last log. Start with public status, simultaneous prime powers for 5q and the extension at block 14582. Exact negation requires a composite jump away from 10 and 25 or a failure at either checked exception.


### 2026-12-18 07:59:30 UTC - Public check and GPU pilot (2 min elapsed, 537 full min left)

At about 07:59 UTC https://wiki.lefttosolve.com/api/frontier/oeis-a211384 still returned the same five leaves. https://lefttosolve.com/api/problems/ for root and all five leaves had no solution, Wiki failures for root and H3 showed no entries. Indexed OEIS https://oeis.org/A211384/internal revision 29 still states the conjecture. First web output used a missing content property, retried as text. Initial log duration display corrected to use DateTimeOffset. No proof identified. Prime screen pilot on RTX 5080 and mask 7 matched all 4928 CPU rows, including 63 positive controls, and 128 Python comparisons. CPU 55.5 ms vs GPU 12.3 ms including transfers, startup 176 ms. Plan continuation.py extend 16500 2026-12-18T16:36:00Z --gpu, from block 14582, with 3 logical processors of 16, shared authenticated operands, block memory checks and every 50th GPU batch checked on CPU. Stop and investigate any composite unit jump or new power. Pilot host 53.5/53.65 GiB available/commit with 43 planned, GPU 13.98 free at 1%, 1 planned.


### 2026-12-18 08:02:13 UTC - First extension pilot and tighter skipped-step bounds (4 min elapsed, 535 full min left)

Through 1459100000. GPU and CPU agreed on actual block 14582 (4820 rows, 17.9 vs 252.9 ms). Worker CPU time 289.52 s over wall 139.30 s, 13.0% of 16 threads. Active sleep request. For 5q checked growth.md and earlier log on scaling by 2 and 3. An interval of ratio 5 does not contain the log 6 rotation used there and the global polynomial assumption is missing. The old 40900 threshold has no survivor below 2393389223. Retry 39700 to find a late forced meeting. Added partial mode to singleton_bounds.py to omit blocks above target while preserving the existing GPU table and both CPU refinement orders. Run singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z on mask 8, 20.71/46.03 GiB with 10 additional planned (mapped blocks shared), GPU free 13.67 load 0%. No claim until bounding, trajectory agreement and checks.


### 2026-12-18 08:06:43 UTC - Recovery program and first bounds (9 min elapsed, 530 full min left)

shared101.py uses both endpoint bounds and deliberately separate partial ledgers. The earlier singleton scratch lookups lacked the five proper cofactors. Instead front_terms.lookup supplied all five, checked by index in the pilot. The refinement near the target shows a peak of 40599 at 2386123740. More of the interval is required before choosing a start. Read common-bound.md, jump-mass.md and earlier log. Summing cofactor bit lengths still allows a polynomial exponent above one for log A. Sieve methods allowing arbitrary classes of prime divisors do not control concentration in short scales for real A(q)=r^j. No proof from either route. Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.43 41.71 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.67
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 1001.1, 20476 mask 8 CPU 268.4
extend 2026-12-18T08:06:35+00:00 extend 1461500000 32456 356 [] wall 424.38 cpu 981.16
first 2026-12-18T08:06:34+00:00 23800 kept 24567 (40688, 2381714790) wall 260.42 cpu 258.86


### 2026-12-18 08:16:38 UTC - Paired scan and 39700-bit refinement (19 min elapsed, 520 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.84 42.94 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.67
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 2448.5, 20476 mask 8 CPU 862.5
extend 2026-12-18T08:16:31+00:00 extend 1466400000 32456 357 [] wall 1021.12 cpu 2427.94
first 2026-12-18T08:16:35+00:00 23450 kept 124476 (40734, 2358736380) wall 861.98 cpu 859.19


### 2026-12-18 08:26:10 UTC - Paired scan and 39700-bit refinement (28 min elapsed, 511 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.32 42.71 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.67
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 3831.8, 20476 mask 8 CPU 1432.8
extend 2026-12-18T08:26:06+00:00 extend 1471100000 32582 354 [] wall 1595.38 cpu 3823.25
first 2026-12-18T08:26:01+00:00 23100 kept 140932 (40734, 2358736380) wall 1427.42 cpu 1423.42


### 2026-12-18 08:35:46 UTC - Paired scan and 39700-bit refinement (38 min elapsed, 501 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.31 42.75 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.67
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 5225.7, 20476 mask 8 CPU 2007.7
extend 2026-12-18T08:35:39+00:00 extend 1475800000 32600 356 [] wall 2168.61 cpu 5204.75
first 2026-12-18T08:35:22+00:00 22750 kept 150677 (40734, 2358736380) wall 1989.20 cpu 1984.02


### 2026-12-18 08:36:39 UTC - First upper records (39 min elapsed, 500 full min left)

A rank check on 1205 completed refinement blocks gave the largest three bounds 40734 at 2358736380, 40727 at 2359655760 and 40717 at 2360087730. The next choice depends on their exact moduli and on how many earlier estimates are close. GPU and CPU matched at 14582, 14632, 14682 and 14732. Last sampled time 22.5 ms on device vs 259.1 ms on CPU. Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.33 42.77 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.67
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 5344.1, 20476 mask 8 CPU 2060
extend 2026-12-18T08:36:34+00:00 extend 1476200000 32600 354 [] wall 2223.50 cpu 5330.12
first 2026-12-18T08:35:22+00:00 22750 kept 150677 (40734, 2358736380) wall 1989.20 cpu 1984.02


### 2026-12-18 08:46:13 UTC - Further comparison of the two refinement orders (48 min elapsed, 491 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.52 42.75 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 6740.4, 20476 mask 8 CPU 2633.6
extend 2026-12-18T08:46:11+00:00 extend 1480900000 32613 354 [] wall 2800.68 cpu 6733.30
first 2026-12-18T08:45:23+00:00 22350 kept 150681 (40734, 2358736380) wall 2589.49 cpu 2582.83


### 2026-12-18 08:55:50 UTC - Further comparison of the two refinement orders (58 min elapsed, 481 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.64 43.95 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 8142.5, 20476 mask 8 CPU 3208.6
extend 2026-12-18T08:55:34+00:00 extend 1485500000 32613 357 [] wall 3363.19 cpu 8114.14
first 2026-12-18T08:55:06+00:00 21950 kept 150681 (40734, 2358736380) wall 3173.02 cpu 3165.23


### 2026-12-18 09:05:21 UTC - Further comparison of the two refinement orders (68 min elapsed, 471 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.3 42.63 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 9522.2, 20476 mask 8 CPU 3779.1
extend 2026-12-18T09:05:17+00:00 extend 1490200000 32613 190 [[38603, 2, 1]] wall 3946.34 cpu 9509.45
first 2026-12-18T09:05:19+00:00 21500 kept 150681 (40734, 2358736380) wall 3785.74 cpu 3776.88


### 2026-12-18 09:05:58 UTC - Worker state change (68 min elapsed, 471 full min left)

Resume continuation.py extend 16500 2026-12-18T16:36:00Z --gpu and singleton_bounds.py partial 24948 39700 21475 23934 2026-12-18T11:15:00Z with the same masks and memory checks. Next locate a record before 2393389223.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.77 45.16 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 9605.5
extend 2026-12-18T09:05:47+00:00 extend 1490400000 32613 358 [] wall 3977.12 cpu 9581.30
first 2026-12-18T09:05:54+00:00 21475 kept 150681 (40734, 2358736380) wall 3821.12 cpu 3812.22


### 2026-12-18 09:06:19 UTC - Completed the upper bounds for 23 times the fourth power of 101 (68 min elapsed, 471 full min left)

Exit 0 in 3821.12 wall seconds. Checked 22259869 coarse survivors among 2459 blocks and retained 150681. Upper sums before blocks 23448, 23487, 23519, 23587 and 23595 have lengths 40437, 40550, 40607, 40657 and 40735. Choose a start using exact moduli. Run singleton_bridge.py collect 1 2026-12-18T09:55:00Z 2358736380 2359655760 2360087730 2378187630 2381714790 2361769410 2351958840 2359131390 2365349910 2348736390 2344850970 with mask 8 and 12 planned (21.98/45.36 RAM/commit, GPU 13.6 free 7% load). The lower operands are shared with the live continuous check.


### 2026-12-18 09:09:36 UTC - Candidate obstruction to the mixed reciprocal mass strategy (72 min elapsed, 467 full min left)

New idea after searching for artificial sequences in the campaign. For an arbitrary true prefix, construct a strictly increasing divisibility sequence that still jumps by one at all odd primes and has mixed prime-power jumps of reciprocal mass comparable to log log X. Use disjoint blocks of prime indices in [M,M^(6/5)], one fresh term prime r per block, thinning the selected primes to avoid s | p-1 and s | pq-1. The latter has at most two factors above M. Force powers at selected primes and selected products with predecessor B(n-1)=r^j-1 using Euler and the lack of r factors at divisors of the predecessor. Fill other paired even/odd indices by congruences avoiding accidental r factors. This is a candidate about a relaxed recurrence only. Also try forcing infinitely many 5q jumps with r=7 via q=-1 mod all prefix indices. Need to verify against prefix boundaries and the use of minimal multiples. Public search on AP estimates (arxiv.org/abs/1802.00085, arxiv.org/abs/2612.01218) found no direct shortcut to a higher uniform threshold. The newer result assumes GRH. Continue collect as logged, then partial bounds for 43.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.88 40.23 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 10140.5, 16352 mask 8 CPU 195.5, 19828 mask 8 CPU 0
extend 2026-12-18T09:09:24+00:00 extend 1492200000 32613 192 [[38629, 2, 102]] wall 4194.18 cpu 10108.16
collect Collected 11800 1 wall 183.72 cpu 182.97


### 2026-12-18 09:19:13 UTC - Fixed cofactor upper bound and two constructions (81 min elapsed, 458 full min left)

Informal proof in fixed-cofactor.md. For fixed m>1 the sum of 1/q over odd primes with a prime-power unit jump at mq is at most (1/2)log log log X + O_m(1), using missing sets of size 3 rather than 2. The matching lower example at 5q after any prefix has exceptional steps of upper Banach density zero. Reviewed the two directions of conflict inside a stage and the Euler step with the protected predecessors. Rechecked Ford https://ford126.web.illinois.edu/sieve2023.pdf Thm 3.3(ii) and 3.4, and BMOR https://arxiv.org/pdf/1802.00085 Thm 1.2 on AP counts. The lower sieve argument reuses growing-cutoff.md with a subset of the active primes. mixed-example.md gives a separate varying-base construction after any prefix with mixed harmonic sum of order log log X, without sparse exceptions. Neither example follows the full recurrence. Added candidate Lean cofactor_sieve, not yet compiled. lab Verify demo -PlannedGiB 7 passed with expected axioms. Plan full Verify after stopping the prefix at a completed block past 1.5 billion. Continue peak collection as logged.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.53 41 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.6
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
1384 mask 7 CPU 11543.8, 16352 mask 8 CPU 771.1, 19828 mask 8 CPU 0
extend 2026-12-18T09:19:07+00:00 extend 1496900000 32716 356 [] wall 4776.54 cpu 11529.81
collect Collected 1398 1 wall 770.86 cpu 768.70


### 2026-12-18 09:25:10 UTC - 1.5 billion paired steps and next start (87 min elapsed, 452 full min left)

Cooperative pause-binary at exactly 1500000000, 4260 continuation blocks. Exit 0. Wall/CPU through last line 5115.38/12338.08 s, about 15.1% of capacity for the paired worker. Earlier continuation.py match 14582 passed before appending. Peak collection exit 0 with 88 operand blocks, top exact length 40517 at 2360087730. shared101.py bounds 23 23448 passed, upper seed 40437 bits from 17017510 refined and 25722 retained in 197300000 skipped steps. Next shared101.py recover 23 23448 2026-12-18T13:15:00Z. Before that verify cofactor_sieve via lab Verify oeis-a211384 -PlannedGiB 22. Available/commit 53.83/53.63, RTX 5080 free 13.88 GiB load 1%, Awake active. No other ongoing research.


### 2026-12-18 09:26:57 UTC - Archive at 1.5 billion and Lean type audit (89 min elapsed, 450 full min left)

continuation.py append 15000, archive_summary.py 15000 and extended_bounds.py 15000 all passed. Composites 1425273471 and only jumps 10 and 25. Ordered digest e78e0513dbfc59030499a1a169dde85db0266c211f295887487bc2c0c00409d0. All exponents for 3186 prime bases with known 5^2 exception. For 5q now j>=11659 and t>=11672. Lean 4.36 lab Verify oeis-a211384 exit 0, no warnings. Exact printed cofactor_sieve type inspected, it supplies the finite residue-mass inequality with 3 excluded classes on S, 1 elsewhere, for T of q>m,Y and q<X. No infinite or countermodel statement verified. Axioms propext, Classical.choice, Quot.sound. audit_types.py .local/a211384-dec16/dec18-proof1.txt --preview matched 128 previous types and checked 129 reports. Updated lean-audit.md and compared all 129 successfully. PlannedGiB 46 reported false with 53.65 commit. Read-only mappings of 25.48 GiB and less than 19.5 GiB additional private buffers give a 45 GiB plan. Passed at 53.82/53.64 with GPU 13.88 free and 1% load. Launch shared101.py recover 23 23448 2026-12-18T13:15:00Z mask 7.


### 2026-12-18 09:29:30 UTC - Secondary bound for the nine cases with cofactor 149683 (92 min elapsed, 447 full min left)

First five 23 blocks complete, lower 40343 bits upper 40437 bits, still separate as expected. The secondary refinement uses the same physical read-only cache, 8 GiB extra including the pointers and small cofactor blocks. Host 15.72/40.96 GiB before allocation. Each worker stops below 9/11 GiB. GPU load 2%, 13.88 GiB free. Awake active. Run singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z mask 8 with GPU digest and two CPU cross-checks. If successful the second band needs only blocks 26114 to 26138 inclusive.


### 2026-12-18 09:30:45 UTC - Paired trajectory pilot and second set of bounds (93 min elapsed, 446 full min left)

First second-band block had six estimates meeting threshold, subsequent peak at least 42258. Both workers passing. The full 1.5 billion archive and new Lean audit are safe to read. Resume shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z on mask 8, provided the shared-cache memory checks still pass. Follow with singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 14.18 39.39 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.88
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
3120 mask 8 CPU 74.6, 9572 mask 7 CPU 471.1, 10732 mask 8 CPU 0
target23 2026-12-18T09:30:31+00:00 23457 40343 40437 meet 0 wall 213.26 cpu 446.17
second 2026-12-18T09:30:20+00:00 26100 kept 68 (42258, 2611258650) wall 49.87 cpu 49.75


### 2026-12-18 09:40:20 UTC - Comparing trajectories and sifting for a second start (102 min elapsed, 437 full min left)

Resume shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z on mask 8, provided the shared-cache memory checks still pass. Follow with singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 14.39 39.51 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.88
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
3120 mask 8 CPU 648.8, 9572 mask 7 CPU 1837.6, 10732 mask 8 CPU 0
target23 2026-12-18T09:39:56+00:00 23489 40423 40437 meet 0 wall 778.83 cpu 1795.45
second 2026-12-18T09:40:19+00:00 25750 kept 2209 (42258, 2611258650) wall 648.70 cpu 647.12


### 2026-12-18 09:49:57 UTC - Comparing trajectories and sifting for a second start (112 min elapsed, 427 full min left)

Resume shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z on mask 8, provided the shared-cache memory checks still pass. Follow with singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.82 39.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.88
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
3120 mask 8 CPU 1223.8, 9572 mask 7 CPU 3229, 10732 mask 8 CPU 0
target23 2026-12-18T09:49:44+00:00 23522 40423 40437 meet 0 wall 1366.82 cpu 3192.47
second 2026-12-18T09:48:46+00:00 25450 kept 2985 (42258, 2611258650) wall 1155.78 cpu 1153.16


### 2026-12-18 09:59:28 UTC - Comparing trajectories and sifting for a second start (122 min elapsed, 417 full min left)

Resume shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z on mask 8, provided the shared-cache memory checks still pass. Follow with singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.59 41 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
3120 mask 8 CPU 1794, 9572 mask 7 CPU 4595.7, 10732 mask 8 CPU 0
target23 2026-12-18T09:59:21+00:00 23555 40423 40437 meet 0 wall 1943.75 cpu 4582.33
second 2026-12-18T09:58:26+00:00 25100 kept 4901 (42258, 2611258650) wall 1735.77 cpu 1731.84


### 2026-12-18 10:02:37 UTC - Worker state change (125 min elapsed, 414 full min left)

Resume shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and singleton_bounds.py partial 26114 41700 24948 26114 2026-12-18T12:45:00Z on mask 8, provided the shared-cache memory checks still pass. Follow with singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.77 42.3 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 5029.8
target23 2026-12-18T10:02:35+00:00 23566 40423 40437 meet 0 wall 2137.94 cpu 5025.30
second 2026-12-18T10:02:35+00:00 24948 kept 4907 (42258, 2611258650) wall 1984.66 cpu 1980.17


### 2026-12-18 10:02:48 UTC - Extending the 41700-bit test through 2613900000 (125 min elapsed, 414 full min left)

First part exited 0 in 1984.66 s wall, 1980.17 CPU. 4907 retained through block index 26113. Now run singleton_bounds.py partial 27400 41700 26114 26139 2026-12-18T12:50:00Z mask 8, RAM/commit 16.45/41.98, planned 8 shared. GPU 14.06 free 0%, Awake active.


### 2026-12-18 10:04:15 UTC - Choosing a start for 43 times 59 times the cube of 101 (126 min elapsed, 413 full min left)

Last 25 blocks exit 0. Both bands combined 1191 blocks, 10946685 coarse survivors, 5040 retained. Peak exponent 42258 at 2611258650. At block 26112 the upper maximum of earlier steps is 42211, close enough to require additional terms. Probe 15 large estimates including the final short band. singleton_bridge.py probe 2 2026-12-18T11:30:00Z 2611258650 2593547880 2592212700 2585937354 2543360820 2540169450 2541318780 2526544020 2606664060 2531108580 2595432840 2525602170 2581468890 2537715180 2612189580. Available/commit 16.86/42.41 GiB plan 10 shared, GPU free 14.06 0%, Awake active.


### 2026-12-18 10:09:56 UTC - First meeting for the shared divisor 2393389223 (132 min elapsed, 407 full min left)

Both extreme paths first matched at 2358736380 in block 23587. This uses the prior skipped-step bounds and monotonicity. Future agreement forced, continue both paths to check full blocks and the requested term. Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the 15-term probe from 10:04:15 UTC on mask 8. Recheck headroom before any restart.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.65 39.1 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 6092.6, 15796 mask 8 CPU 340
target23 2026-12-18T10:09:51+00:00 23591 40467 40467 meet 2359100001 wall 2573.65 cpu 6082.28
probe43 Collected 12716 1 wall 337.53 cpu 336.73


### 2026-12-18 10:19:31 UTC - Exact peak comparison and reconstruction after the meeting (142 min elapsed, 397 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the 15-term probe from 10:04:15 UTC on mask 8. Recheck headroom before any restart.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 11.59 36.98 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 7457.2, 15796 mask 8 CPU 914.3
target23 2026-12-18T10:19:21+00:00 23623 40517 40517 meet 2362300001 wall 3144.13 cpu 7431.33
probe43 Collected 5190 1 wall 908.16 cpu 906.53


### 2026-12-18 10:24:39 UTC - Worker state change (147 min elapsed, 392 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the 15-term probe from 10:04:15 UTC on mask 8. Recheck headroom before any restart.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.61 42.08 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 8177.4
target23 2026-12-18T10:24:30+00:00 23640 40517 40517 meet 2364000001 wall 3452.24 cpu 8151.00
probe43 Modulus 2612189580 41813 bits


### 2026-12-18 10:25:05 UTC - A tighter start by exact substitution (147 min elapsed, 392 full min left)

Probe exit 0 in 1221 s on mask 8. The largest upper estimate at 2611258650 has exact length only 41933. At 2593547880 the modulus has 42015 bits, the largest in this pilot. Before block 25935 the sum of estimates below 42010 has bit length 42011. Test all 76 estimates at or above 42010 by recovering the exact moduli. Use singleton_bridge.py probe 2 2026-12-18T12:50:00Z with the sorted 76 n in partial-refine-26114-26114-41700.jsonl with n<=2593500000 and b>=42010, mask 8. 16.61/42.08 GiB available, plan 9 additional with shared mapping, GPU 14.06 at 0%, Awake active. If any earlier exact peak dominates, move the start back and restrict the substitutions accordingly.


### 2026-12-18 10:35:47 UTC - Recovering precise bounds above 42009 bits (158 min elapsed, 381 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 9.19 34.6 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 9781.3, 17264 mask 8 CPU 639.8
target23 2026-12-18T10:35:30+00:00 23678 40517 40517 meet 2367800001 wall 4112.66 cpu 9731.56
refine43 Collected 12898 1 wall 613.99 cpu 613.06


### 2026-12-18 10:45:24 UTC - Recovering precise bounds above 42009 bits (168 min elapsed, 371 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 11.1 36.53 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 11151.2, 17264 mask 8 CPU 1215.4
target23 2026-12-18T10:45:09+00:00 23711 40517 40517 meet 2371100001 wall 4691.97 cpu 11132.19
refine43 Collected 12670 1 wall 1204.16 cpu 1202.33


### 2026-12-18 10:54:56 UTC - Recovering precise bounds above 42009 bits (177 min elapsed, 362 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 10.99 36.42 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 12510.5, 17264 mask 8 CPU 1786.7
target23 2026-12-18T10:54:45+00:00 23743 40517 40517 meet 2374300001 wall 5267.62 cpu 12493.19
refine43 Collected 8626 1 wall 1782.15 cpu 1779.66


### 2026-12-18 10:56:43 UTC - Two reachable predecessor terms (179 min elapsed, 360 full min left)

The 106 early cases include 10201*59^55 and 3*101^48, whose next predecessor divisors are respectively 2124701602 and 2510298074. Prepared adjacent101.py using the paired ledgers from 2095100000 and 2494800000. Both seed hashes and the six needed terms from lookup were available. The two continuations need 297 and 155 blocks. Preserved the 10740-block minimum in singleton_bridge.Inputs via a larger internal table for the shorter interval. In shared101.py added exact peak substitutions and per-list digests on the second set of bounds. A superfluous PowerShell Get-Item with a dummy path caused a parameter error while locating the scratch ledgers. The actual path listing succeeded. Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 10.69 36.13 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 12767.1, 17264 mask 8 CPU 1892.9
target23 2026-12-18T10:56:38+00:00 23749 40517 40517 meet 2374900001 wall 5380.69 cpu 12752.12
refine43 Collected 8603 1 wall 1894.65 cpu 1890.45


### 2026-12-18 11:06:25 UTC - Collecting shared operands and comparing full suffixes (189 min elapsed, 350 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 10.82 36.25 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 14167, 17264 mask 8 CPU 2473.5
target23 2026-12-18T11:06:17+00:00 23782 40517 40517 meet 2378200001 wall 5959.61 cpu 14144.50
refine43 Collected 8424 1 wall 2463.40 cpu 2458.31


### 2026-12-18 11:15:57 UTC - Collecting shared operands and comparing full suffixes (198 min elapsed, 341 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.08 37.53 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 15524.9, 17264 mask 8 CPU 3044.7
target23 2026-12-18T11:15:49+00:00 23814 40517 40517 meet 2381400001 wall 6531.32 cpu 15501.67
refine43 Collected 3673 1 wall 3042.55 cpu 3036.77


### 2026-12-18 11:22:12 UTC - Worker state change (204 min elapsed, 335 full min left)

Continue shared101.py recover 23 23448 2026-12-18T13:15:00Z on mask 7 and the sorted 76-term probe as specified at 10:25:05 UTC on mask 8. Guard headroom before any restart. Then shared101.py bounds 43 25935 with the recorded exact substitutions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.73 42.22 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 16415.3
target23 2026-12-18T11:22:02+00:00 23835 40517 40517 meet 2383500001 wall 6904.83 cpu 16394.39
refine43 Modulus 2593312260 41806 bits


### 2026-12-18 11:23:02 UTC - An exact start for the second shared divisor (205 min elapsed, 334 full min left)

All 76 exact moduli completed in the mask 8 probe (384 further blocks). Largest was 41946 bits at 2592212700. shared101.py bounds 43 25935 passed. Skipped 98700000, checked 8999499 coarse survivors, 4014 retained, after substitutions upper seed 42011 bits. Direct sum from there to just before n=2593547880 gives 42030 bits, too high to prove a meeting from its 42015-bit modulus. Four retained pairs precede n in that block, (2593508610,41830), (2593530030,42029), (2593538640,41830), (2593540950,41724). If the modulus at the unique 42029 estimate exceeds the current upper trajectory both paths meet there or have already met. Otherwise it at most doubles that trajectory. Twice the upper seed plus twice the sum of all other bounds before n has only 42012 bits (exact check using retrieved cofactors). Therefore the paths must agree no later than n. Run shared101.py recover 43 25935 2026-12-18T13:55:00Z after finishing the first recovery. The earlier bound used to start 23 is unchanged.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 18.4 43.88 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 16533.5
target23 2026-12-18T11:23:00+00:00 23839 40517 40517 meet 2383900001 wall 6962.39 cpu 16531.17
refine43 Modulus 2593312260 41806 bits


### 2026-12-18 11:33:21 UTC - Full block agreement up to the shared term (216 min elapsed, 323 full min left)

Finish shared101.py recover 23 23448 2026-12-18T13:15:00Z, then write, match and check. Next shared101.py recover 43 25935 2026-12-18T13:55:00Z. Added four optional modes to replay101.py for independent whole-block checks after reconstruction.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.41 40.89 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 17982.2
target23 2026-12-18T11:33:21+00:00 23879 40517 40517 meet 2387900001 wall 7583.18 cpu 17981.77


### 2026-12-18 11:42:47 UTC - Full block agreement up to the shared term (225 min elapsed, 314 full min left)

Finish shared101.py recover 23 23448 2026-12-18T13:15:00Z, then write, match and check. Next shared101.py recover 43 25935 2026-12-18T13:55:00Z. Added four optional modes to replay101.py for independent whole-block checks after reconstruction.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.28 41.76 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
9572 mask 7 CPU 19292.7
target23 2026-12-18T11:42:36+00:00 23914 40517 40517 meet 2391400001 wall 8138.55 cpu 19260.55


### 2026-12-18 11:47:30 UTC - Worker state change (230 min elapsed, 309 full min left)

Finish shared101.py recover 23 23448 2026-12-18T13:15:00Z, then write, match and check. Next shared101.py recover 43 25935 2026-12-18T13:55:00Z. Added four optional modes to replay101.py for independent whole-block checks after reconstruction.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.01 54.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
target23 Complete 23934 wall 8428.59 cpu 19943.55


### 2026-12-18 11:47:46 UTC - The term at 23 times 101 to the fourth power (230 min elapsed, 309 full min left)

Recovery complete exit 0, 8428.59 seconds wall, 19943.55 CPU on mask 7. shared101.py write, match and check 23 23448 passed. The full blocks 2358800001..2393400000 have 32997358 composites, minimum gap 201 bits, no unit jump. The target term has 40517 bits and is 40 modulo 72. Thus the hoped-for factor of 3 is absent. The term can still supply other gcd witnesses. Host 54.01/54.03 GiB RAM/commit, plan 45, GPU 14.06 free 3%, Awake active. Run shared101.py recover 43 25935 2026-12-18T13:55:00Z using the 76 substitutions from the previous pilot.


### 2026-12-18 11:49:55 UTC - Joint exponent calculation and exact second meeting (232 min elapsed, 307 full min left)

The second pair agreed at 2593547880, as proved by the doubling estimate. For the first term, 15 previously open early cases have no new gcd at available divisors. Small factors of the term at 2393389223 through 2000 are 2,5,11,23,41,103,199,379. Check new progression witnesses later. For the separate joint 59,101 count, a search over e<=100000 with both multiplicative orders dividing 2520 found 13 apparent new odd tests. Each was redundant because already excluded at twice a prime divisor. The gcd of 59^2520-1 and 101^2520-1 has 164 bits. All odd prime factors either fail the required parity or are already excluded. Next extend h from divisors of 360 to divisors of 2520 and compress the core pairs by simultaneous unit multiplication. No existing orbit reduction found in the log. Reuse the inputs in smooth101.md and verify all new witnesses separately.


### 2026-12-18 11:51:26 UTC - Orbit pilot (234 min elapsed, 305 full min left)

orbit101.py find and count with 12:30 UTC cutoff ran on mask 8. Found 1312 new small-prime witnesses in 142 cached blocks. 23562 scalar orbits at 2520, 1949 after the ten existing tests. Pilot gives a coefficient rounded up to 0.002030876 with prior large-prime factors. Not yet independently checked. Next try all h dividing 2520 for larger q using conditional bitsets on the orbits. Use GPU with CPU controls for modular tests, verify retained factors by block hashes and CPU arithmetic. Shared second recovery continues.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.65 41.15 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
19372 mask 7 CPU 465.7
target43 2026-12-18T11:51:14+00:00 25943 42015 42015 meet 2594300001 wall 207.16 cpu 436.66


### 2026-12-18 11:53:54 UTC - Improved joint exponent bound (236 min elapsed, 303 full min left)

large_orbits.py 2026-12-18T12:35:00Z generated 147340 further candidates. CUDA pilot on RTX 5080 compared all 1026 rows against exact CPU, GPU 3.18 ms incl transfers vs CPU 121 ms. Mask 8. Kept 111299 additional witnesses. check_orbits.py table 2026-12-18T12:28:00Z exit 0 (20.53 seconds) verified 179768 distinct term divisibilities against 500 hashed input blocks, with the four larger index terms as earlier inputs. Independent CPU count using normalized representatives, reversed group order, upper and lower rounding. Small-prime fraction <=0.081830986, full <=0.073360128 from 153597 active large primes. New quadratic coefficient <=0.001949168. Need second whole count and a proof writeup. The interval for 43 meets at 2593547880 and has no composite hit so far.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.31 40.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
19372 mask 7 CPU 816.2
target43 2026-12-18T11:53:45+00:00 25952 42015 42015 meet 2595200001 wall 357.77 cpu 789.88


### 2026-12-18 11:58:46 UTC - A 49-digit obstruction for the fixed divisor method (241 min elapsed, 298 full min left)

The first cutoff_prime.py search used trial splitting through 100000 and <=840-bit candidates. It produced no certificate and stopped at the assertion for missing output, an inconclusive search. Switched discovery to sympy factorint(n-1, limit=100000), odd a in [1,249], nonzero signed even b of magnitude <=250 coprime to a, <=320 bits. Search on mask 8 ending before 12:05 UTC found two records in about 5.3 s. cutoff_prime.py check passed again at 11:58:38 UTC with an independent recursive integer primality proof. (59^7*101^18-1)/2 is prime P=1488397095715058603690395984875655446489700614509. Thus for all early d with 3 not dividing A(d), no e<P can obstruct this pair by the predecessor gcd test. Periodicity extends the obstruction to infinitely many pairs. No assertion about actual jumps here.


### 2026-12-18 11:59:50 UTC - Second joint count and saturation (242 min elapsed, 297 full min left)

orbit101.py full 2026-12-18T12:08:00Z passed on the RTX 5080 with CPU controls. 664 small outside primes, 467032 active orbit tests, 153597 active large primes, 11374 distinct masks. Exact line arithmetic for small primes and upward rounding at 10^24 in ascending order give 0.073360128 and 0.001949168 again. cutoff_prime.py check now also factors the gcd of the two 2520th powers minus one by multiplying small prime powers. Among odd i, even j only 11,29,31,41,43,181,211,281 can divide the predecessor from that odd prime list, and all eight have existing exclusions. Thus no larger core-only test with both orders dividing 2520 helps for the given d cutoff. Next document the bound, then add progression tests for the new shared divisors.


### 2026-12-18 12:02:11 UTC - One-variable search with the first shared term (244 min elapsed, 295 full min left)

Documented the new joint bound, full core saturation and the finite obstruction in smooth101.md. Next longer_orders.py search 23 2026-12-18T12:36:00Z on mask 8. This uses sequential small-modulus order and gcd calculations. Retain additional sufficient tests for the term at 2393389223, for e through two million across all rows and for shorter periods through e=10000000. No exhaustiveness claim. Check table with a separate term reader, hashes, direct gcds, residue substitution and both integer CRT implementations. Memory 15.85/41.38, plan 6 passed, GPU 14.06 free, idle. Main worker continuing normally on mask 7.


### 2026-12-18 12:04:22 UTC - Pointwise obstruction for the H3 sieve, first plan (247 min elapsed, 292 full min left)

Try to attain the known X loglog X / log X upper order in a relaxed extension after any true prefix. Assign a fresh prime base to each dyadic interval P of small prime factors in [P,1.5P], p=5 mod 12. Pair with q=7 mod 12 about X/(4P) to X/(3P). The resulting distinct pq can share the same base across the interval. The three forced predecessor types are 4,6,10 mod 12. This separates p-1 from larger forced predecessors and q-1 from pq-1. Sieve away cases with an earlier q0-1 dividing q-1 and with p0,q0 of the same group dividing the new predecessors. Retain only pairs in the resulting graph. Need uniform estimates and full construction audit. 14.66/40.14, GPU 14.06 free, Awake active, masks 7 and 8. shared101.py recover 43 25935 2026-12-18T13:55:00Z at 25988. longer_orders.py search 23 2026-12-18T12:36:00Z past 1500000.


### 2026-12-18 12:07:29 UTC - 74,421 progression candidates and a pointwise lower example (250 min elapsed, 289 full min left)

longer_orders.py search 23 exited 0, 504644 candidate hits through 10000000, 74421 retained after deleting contained progressions. Test with longer_orders.py table 23 2026-12-18T12:35:00Z mask 8, Memory planned 6 passed at 14.65/40.15 and 14.06 GPU free, Awake active. The first shared reconstruction stays on 7 through 26139. Wrote pointwise-example.md. After any genuine prefix the relaxed rule can attain limsup >=1/(64 log 2) for mixed prime-power jump count scaled by log X / (X loglog X). Self-review of divisibility by earlier forced predecessors, CRT for ordinary steps, and two simultaneous linear forms using the earlier sieve. The lower construction does not apply to the true recurrence. External check of fixed-modulus PNT via the 2015 course notes on primes in arithmetic progressions, p. 2 at https://www.math.tau.ac.il/~rudnick/courses/sieves2015/fixed%20progressions.pdf . The Ford PDF web fetch showed a browser challenge for this query. No external dependence for the two-linear-form bound. Next test the proof more concretely, and look for ways to exploit the actual minimum rule.


### 2026-12-18 12:11:12 UTC - Extended linear bound and a four-exponent extension (253 min elapsed, 286 full min left)

longer_orders.py table 23 exit 0. Checked 74421 additions including 13242 using 2393389223, 77 hashed blocks, 169819 progressions altogether. Both counts give 0.386171450 and combined 0.614083172. All 106 remaining exponents through 100 still pass. Next try improving J_997 via CRT on exponent vectors modulo 60, using 12 and 5 separately, then additional primes q>5 with h dividing 12 and hq+1 prime. Core activation by 5th powers on 12^4 and 12th powers on 5^4 vectors. Outside tests by qth powers on 12^4 only. Use exact GPU masks with CPU verification, no unproved lower bound on the count. 15.26/40.78, GPU 14.06 free, Awake active. shared101.py recover 43 25935 2026-12-18T13:55:00Z through block 26010.


### 2026-12-18 12:13:01 UTC - Quartic witnesses and two counting methods (255 min elapsed, 284 full min left)

quartic60.py 2026-12-18T12:36:00Z mask 8 exit 0, 90295 witnesses in 9.6 s. Run check_quartic60.py gpu 2026-12-18T12:35:00Z on RTX 5080 with direct CPU pilot and spot controls, then table for CPU-only exact weights and authenticated gcd checks. Planned host 5 GiB passed at 15.22/40.74, GPU free 14.06 for 1 planned, Awake active. Require power-order conditions on the multiplier m as well as the four bases for every core row.


### 2026-12-18 12:14:21 UTC - GPU quartic count awaiting term audit (257 min elapsed, 282 full min left)

check_quartic60.py gpu exit 0 in 70.21 s. CUDA pilot 515 rows 15.78 ms versus CPU 31.88 ms. First pass 172 positive families, ceilings 555366 and 385659 per billion. Weighted case digest 5a62580533bc8842ba50da39e2d877f93af308b80cce461be41b71a814936caf. Run check_quartic60.py table 2026-12-18T12:38:00Z on mask 8, memory planned 5 passed at 15.78/41.31 GPU 14.06 free, Awake active. Check all operands as well as CPU masks and exact fractions, compare with the GPU rounded upper computation.


### 2026-12-18 12:15:41 UTC - Improved 997-smooth leading coefficient (258 min elapsed, 281 full min left)

check_quartic60.py table exit 0. Authenticated 947 terms in 165 blocks, all 29032 distinct gcds and 90295 tests checked. CPU exact fractions on 172 active rows yield 0.000555366 from the core alone, 0.000385659 after the outside primes, compared with 0.000609738. The 12-decimal digest of the per-family bounds matches the GPU computation with a different rational lower approximation for the logarithms. Next study a consequence of the least-multiple rule. Attempt a global upper bound for log A via records of the prime counts in multiplicative windows. This could impose a growth restriction absent from the relaxed examples.


### 2026-12-18 12:18:27 UTC - Reduction to a dyadic growth inequality (261 min elapsed, 278 full min left)

The naive sum over p|n uses all prime reciprocal powers. The first record majorant counts primes in windows (t/2,t] and seems to give exponent 1.25 but with little slack. Improved idea. Set F(x)=log A(floor x), F(0)=0, G(x)=F(x)-F(x/2). Bound G(n) via the largest earlier modulus L(m). For even m subtract the leading term and use the overlap at m/(2p), leaving only sums of G(m/p) over odd p|m. This suggests critical exponent s with sum over odd primes of p^(-s)=1. For least prime 3 a naive two-window sum exceeds 1, so cover the combined intervals [p,3p) by [u,2u) greedily at integers. Pilot through 512 suggests strict slack. Larger least primes easy. Aim to absorb log(n+1) at the critical exponent by subtracting 2 log(60n) in the induction. Need rational controls and boundary checks. CPU only, plan 4 passed 14.97/40.47, GPU 14.06 free, Awake active, mask 8, main target at 26034.


### 2026-12-18 12:20:47 UTC - Global upper growth bound (263 min elapsed, 276 full min left)

upper_growth.py passed. Rational enclosures of the odd-prime reciprocal power sum at s=153/125 and 49/40 are [1.001152,1.001304] and [0.997934,0.998085]. The 160 dyadic windows cover all 95 prime windows for a=3 up to 512. Costs bounded by 0.993340, 0.967508 and 0.888651 for a=3,5,>=7. upper-growth.md gives log A(n) <= 28 n^sigma for sigma the unique exponent >1 with odd-prime sum 1. Checks of endpoints, small n, correction term when 3 and 5 both occur, noninteger dyadic arguments and limitation of this inequality recorded. No archive input. Prepare a Lean theorem for the arithmetic reduction from actual recurrence to the product bound, and verify separately after recovery. Main worker through 26044. Resume shared101.py recover 43 25935 2026-12-18T13:55:00Z.


### 2026-12-18 12:22:35 UTC - Product bound prepared for Lean, counting proofs updated (265 min elapsed, 274 full min left)

Candidate anchor_product and growth_product in Proof.lean to verify when the recovery job frees memory. Keep these unverified until .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 with exact printed types and axiom reports. Earlier 129 audit is identified by its own source digest. Added quartic60 results, upper-growth.md and reproduction instructions. Continue shared101.py recover 43 25935 2026-12-18T13:55:00Z, then write, match and check 43 25935. The pilot at 2593547880 and the reconstructed suffix still require these verification steps.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.76 41.29 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
19372 mask 7 CPU 4867.9
target43 2026-12-18T12:22:26+00:00 26051 42015 42015 meet 2605100001 wall 2078.92 cpu 4850.62


### 2026-12-18 12:32:02 UTC - Continuing paired calculation for the 43 divisor (274 min elapsed, 265 full min left)

Progress through the last recorded paired block below. Restart with shared101.py recover 43 25935 2026-12-18T13:55:00Z if needed, then shared101.py write, match, check 43 25935. Await memory release for Verify and start the two adjacent predecessor runs next.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.63 41.16 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
19372 mask 7 CPU 6184.5
target43 2026-12-18T12:31:59+00:00 26085 42015 42015 meet 2608500001 wall 2651.82 cpu 6176.12


### 2026-12-18 12:41:28 UTC - Continuing paired calculation for the 43 divisor (284 min elapsed, 255 full min left)

Progress through the last recorded paired block below. Restart with shared101.py recover 43 25935 2026-12-18T13:55:00Z if needed, then shared101.py write, match, check 43 25935. Await memory release for Verify and start the two adjacent predecessor runs next.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.76 41.27 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
19372 mask 7 CPU 7513.6
target43 2026-12-18T12:41:22+00:00 26119 42015 42015 meet 2611900001 wall 3214.67 cpu 7506.00


### 2026-12-18 12:46:45 UTC - Worker state change (289 min elapsed, 250 full min left)

Progress through the last recorded paired block below. Restart with shared101.py recover 43 25935 2026-12-18T13:55:00Z if needed, then shared101.py write, match, check 43 25935. Await memory release for Verify and start the two adjacent predecessor runs next.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.98 54.04 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
target43 Complete 26139 wall 3534.05 cpu 8233.05


### 2026-12-18 12:47:05 UTC - Second shared value and Lean check (289 min elapsed, 250 full min left)

Recovery complete in 3534.05 wall seconds, 8233.05 CPU seconds. shared101.py write/match/check 43 25935 all passed. 98700000 steps skipped, 8999499 refined and 4014 retained, upper 42011 bits. Meeting 2593547880. Complete blocks 2593600001..2613900000 with 19363946 composites, minimum gap 205 bits. A(2613873637) has 42015 bits, mod 72 equals 32. Factor 3 fails. 15882-bit modulus and 15881-bit gap. Next .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 mask 8 with output dec18-proof2.txt. Memory 53.96/54.03 GPU 14.06 free Awake active. After Lean run longer_orders.py search 43 and adjacent101.py recover 2510 on masks 8 and 7.


### 2026-12-18 12:48:32 UTC - Checking progressions from 2613873637 (291 min elapsed, 248 full min left)

Use mask 4, separate from Lean on mask 8. longer_orders.py search 43 2026-12-18T13:20:00Z examines the 149683 row for positive witnesses through 10000000 with the same short-period filter above 2000000. Table check required after discovery. Memory planned 6 passed at 51.97/48.45 GPU 14.06 free. Lean startup with current mask slow but active.


### 2026-12-18 12:50:36 UTC - Finite growth step verified and first adjoining range (293 min elapsed, 246 full min left)

Verify oeis-a211384 exit 0 with no warnings. Inspected #print types for anchor_product and growth_product. For m>=2 one gets the modulus dividing A(m/b) times the product of exact cofactor ratios for every b in primeFactors m. For every n>=2 one m in [2,n] gives the bound on A(n) with (n+1) A(n/2) and those ratios for every such b. Axioms only propext Classical.choice Quot.sound. audit_types.py dec18-proof2.txt --preview matches 129 earlier statements and all 131 reports. LF digest 81adf2b5dd9fbb3b8cda321fd31e7b2916eba1ea4a34ab97437a48d76576fda4. Analytic estimate separate. longer_orders.py search 43 exit 0, seven retained out of 31454 candidates. Next adjacent101.py recover 2510 2026-12-18T14:15:00Z on mask 7. Exact start 2494800000 via singleton-1. RAM/commit 53.90/53.97 planned 45 passed, GPU 14.06 free, Awake active.


### 2026-12-18 12:51:06 UTC - Checking all thirteen rows again (293 min elapsed, 246 full min left)

Updated lean-audit.md and audit_types.py matched 131 exact statements and 131 axiom reports. Next longer_orders.py table 43 2026-12-18T13:18:00Z mask 8, reading all new witnesses, planned 6 passed at 28.02/49.01, GPU free 14.06. Paired continuation on mask 7.


### 2026-12-18 12:54:16 UTC - Updated density and extending the cutoff test (296 min elapsed, 243 full min left)

longer_orders.py table 43 passed. 169826 progressions, 78 authenticated new blocks, 106 cases still passing, 0.386159488 and combined 0.614071210. recovered_limit.py 0 checked 240 maximal pairs, same two hits and 69 of 106 now ruled out as far as a crossed-divisor test through 2^32-1 is concerned. No unit jump decision from a failed test. Next long_sieve.py gpu 2026-12-18T14:55:00Z mask 8. For all 108 remainders test primes in (2^32-1,101^5-1] and for the p=59 row continue to 59^6-1. GPU pilot compares odd sieve candidates with a separate exact CPU sieve, use GPU if faster on full segment. Batch product gcd by CPU, exact prime counts by independent floor quotients. Planned 4 passed at 15.74/41.25 GPU 14.06 free and 2% utilization, Awake active. Paired worker on mask 7 at 24955.


### 2026-12-18 12:55:31 UTC - GPU prime sieve pilot and adjoining blocks (298 min elapsed, 241 full min left)

long_sieve.py gpu 2026-12-18T14:55:00Z on mask 8. RTX 5080 tested 10007 odd candidates at the start and 8388608 at the other endpoint, 928 and 685060 primes. Exact CPU agreement. GPU on the full-sized segment 1.796 ms with transfers versus CPU 247.38 ms. CPU still checks every product gcd for all surviving primes. Added the two shared case descriptions, updated 13 rows and reproduction steps. Recheck the adjacent ranges before using them. Restart adjacent101.py recover 2510 2026-12-18T14:15:00Z on mask 7 first.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.98 41.21 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.78
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5504 mask 8 CPU 74, 8716 mask 7 CPU 0, 12844 mask 7 CPU 635.5
sieve 40 4966055935 30154887 [] seconds 49.42
div2510 2026-12-18T12:55:04+00:00 24959 41638 41638 meet 2495900001 wall 267.79 cpu 593.67


### 2026-12-18 13:05:12 UTC - Prime divisor coverage and exact adjacent steps (307 min elapsed, 232 full min left)

Continue adjacent101.py recover 2510 2026-12-18T14:15:00Z on mask 7 and long_sieve.py gpu 2026-12-18T14:55:00Z on mask 8. GPU and CPU controls in place. Need final independent prime counts and recovered_limit.py 1 after the two passes. Latest full segments and completed 100000-step blocks follow.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.5 40.72 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.78
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5504 mask 8 CPU 642.5, 8716 mask 7 CPU 0, 12844 mask 7 CPU 2048.5
div2510 2026-12-18T13:04:53+00:00 24991 41638 41638 meet 2499100001 wall 856.07 cpu 2005.94
sieve 1040 21734058003 478010917 [20911900673] seconds 649.61


### 2026-12-18 13:14:38 UTC - Worker state change (317 min elapsed, 222 full min left)

Continue adjacent101.py recover 2510 2026-12-18T14:15:00Z on mask 7 and long_sieve.py gpu 2026-12-18T14:55:00Z on mask 8. GPU and CPU controls in place. Need final independent prime counts and recovered_limit.py 1 after the two passes. Latest full segments and completed 100000-step blocks follow.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.86 41.4 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8716 mask 7 CPU 0, 12844 mask 7 CPU 3380.7
div2510 2026-12-18T13:14:36+00:00 25024 41638 41638 meet 2502400001 wall 1439.80 cpu 3375.81
sieve Band 10510100501 42180533640 count 1324000375 factors [20911900673]


### 2026-12-18 13:15:16 UTC - Two-band prime scan passed, testing remaining location 2322682889 (317 min elapsed, 222 full min left)

long_sieve.py gpu exit 0. First band primes 273898947, factors 5888910889 7489473139 8518547003 9511188847 of 38501-bit product. Second band 1324000375 primes and just 20911900673 dividing the 4321-bit product for all 14 p=59 cases. Both counts matched independent quotient counts. About 1000 s on CPU 8 and RTX 5080. Needed next, arithmetic audit of the resulting first unavailable divisor for each case, and recover a possible term at q=2322682889 dividing 10201*59^75-1. Top pilot from partial-refine-24948-23934-39700. Run singleton_bridge.py collect 1 2026-12-18T13:50:00Z 2292550260 2290704780 2291772210 2308526220 2306243940 2309547240 2295351240 2307775470 on mask 8. Shares immutable 25.48 GiB table, extra planned 9 passed at 16.04/41.56, GPU 14.06 free load 2%, Awake active. Adjacent run through block 25025 on mask 7.


### 2026-12-18 13:17:35 UTC - Extended arithmetic and one corrected check (320 min elapsed, 219 full min left)

Added the first missing divisor beyond the former 32-bit ceiling to recovered_limit.py extended. Initial overstrong sanity assertion failed for k=4 in the 407 row since 101^5 need not divide that index. Fixed to compare at the actual available exponent, retaining all cases. recovered_limit.py 0 extended passed with 240 maximal pairs and the previous two hits. Of the 14 cases with base 59, 11 have no witness through 42180533640, a twelfth (k=13) none through 20911900672. Pending terms for k=55,75. In the full 108, 69 have no witness through 4294967295 and 40 through 10510100500 among those 69. Recheck stage 1 after adjacent101.py recover 2510 2026-12-18T14:15:00Z and stage 2 after adjacent101.py recover 2124. New key 2322 in shared101.py uses the existing 39700 refinement and could address k=75. Pilot remains on mask 8.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 9.82 35.27 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
6920 mask 8 CPU 136.6, 8716 mask 7 CPU 0, 12844 mask 7 CPU 3805.5, 20056 mask 8 CPU 0
div2510 2026-12-18T13:17:33+00:00 25034 41638 41638 meet 2503400001 wall 1616.14 cpu 3799.95
probe2322 Collected 11538 1 wall 106.67 cpu 105.48


### 2026-12-18 13:24:40 UTC - Worker state change (327 min elapsed, 212 full min left)

Continue singleton_bridge.py collect 1 2026-12-18T13:50:00Z 2292550260 2290704780 2291772210 2308526220 2306243940 2309547240 2295351240 2307775470 on mask 8 as needed and adjacent101.py recover 2510 2026-12-18T14:15:00Z on mask 7. These peak values are used for planning only. No assertion about the true sequence in the skipped intervals.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.49 41.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8716 mask 7 CPU 0, 12844 mask 7 CPU 4814.7
probe2322 Modulus 2494751458 30190 bits
div2510 2026-12-18T13:24:27+00:00 25056 41638 41638 meet 2505600001 wall 2030.07 cpu 4775.64


### 2026-12-18 13:25:14 UTC - A prospective meeting before the missing prime (327 min elapsed, 212 full min left)

Eight-modulus pilot passed after collecting 63 blocks. Largest actual modulus has 40162 bits at 2307775470, but the direct seed is 40433 bits. At 2290704780 there is a 40061-bit modulus. Only 20 earlier estimates at least 40050, and removing them reduces the seed before block 22907 to 40046 bits. Compute the actual 20 with singleton_bridge.py collect 1 2026-12-18T14:04:00Z followed by the sorted n in partial-refine-24948-23934-39700.jsonl with n<=2290700000 and b>=40050. Mask 8, 9 planned additional passed at 15.47/40.99, GPU 14.06 free, Awake active. If the new upper seed permits, start shared101.py recover 2322 22907 after the adjacent intervals.


### 2026-12-18 13:35:57 UTC - Worker state change (338 min elapsed, 201 full min left)

Continue adjacent101.py recover 2510 2026-12-18T14:15:00Z as needed and the 20-term collection on mask 8 described at 13:25:14 UTC. Confirm both exit codes, then shared101.py bounds 2322 22907 and adjacent101.py write/match/check 2510. archive_summary.py 15000 rechecked the aggregate digest and 3186 prime bases (3145,35,6), now in the reproduction and exponent tables.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.2 41.74 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8716 mask 7 CPU 0, 12844 mask 7 CPU 6407.8
div2510 2026-12-18T13:35:50+00:00 25095 41638 41638 meet 2509500001 wall 2713.44 cpu 6398.56
refine2322 Modulus 2494751458 30190 bits


### 2026-12-18 13:36:10 UTC - Feasible bridge at 2322682889 (338 min elapsed, 201 full min left)

64 further blocks for 20 exact moduli succeeded on mask 8. Largest actual bit length 40017 versus leading estimate 40234. shared101.py bounds 2322 22907 gives 40046 bits after replacing those estimates. 143200000 skipped, 11667913 refined, 934 retained. No retained index from 2290700001 through 2290704779, so before 2290704780 the upper path is below 2^40046 + 4779*2^39699 < 2^40047. The pilot modulus has 40061 bits, forcing equality no later than that step. The later recovery itself will check it. Run shared101.py recover 2322 22907 after the two adjacent ranges. The early exponents with missing divisors should then be covered up to at least 2956198546 unless one of the new terms supplies a common factor.


### 2026-12-18 13:38:03 UTC - New exclusion for 3 times 101^48 (340 min elapsed, 199 full min left)

adjacent101.py recover 2510 exited 0 in 2824.38 seconds, CPU 6647.69. write/match/check 2510 and recovered_limit.py 1 extended passed. New 154+1 complete blocks 2494800001..2510300000 count 14784010 composites. A(2510298074) is 41638 bits, 6 mod 72. It has gcd 2 with A(312181203), so the term A(3)=4 already gives the exclusion for n=3*101^48. Verify the exact minimum cutoff and extend to a progression. Next adjacent101.py recover 2124 2026-12-18T15:15:00Z on mask 7 from 2095100000. Memory planned 45 passed at 53.98/54.06, GPU 14.06 free, Awake active.


### 2026-12-18 13:38:33 UTC - Minimal cutoff verified for 3 times 101^48 and CPU audit (341 min elapsed, 198 full min left)

The complete lists through 2510298074 have maximal index divisor 312181203 and predecessor divisors 2,1255149037,2510298074. Exact gcds with the first two terms equal 1. Thus the new cutoff is minimal. sympy n_order gives 627574518=2*3^2*4663*7477, pow(101,627574518,2510298074)=1. Additional period skipped in the density calculation since dividing by gcd with 332640 leaves two different primes. Prepare explicit checker and Lean corollary. For independent confirmation of the large sieve run long_sieve.py cpu 2026-12-18T15:05:00Z, mask 8. Compare every CPU-sieved segment with the recovered count and factor list, including tail segments, sequential CPU gcd and ordered prime batches. RAM/commit 29.37/49.80 planned 4 passed GPU free 14.06. Paired calculation on mask 7.


### 2026-12-18 13:39:52 UTC - Order and threshold checked for k=48 (342 min elapsed, 197 full min left)

recovered_limit.py 1 now checks the exact period by proper prime quotients, the two smaller failed predecessor gcds and the first positive test. Result documented in tail101-results.md. Added candidate three_progression to Proof.lean for verification after the adjacent run. Prior 131-declaration audit refers to the previous LF digest. Continue adjacent101.py recover 2124 2026-12-18T15:15:00Z and long_sieve.py cpu 2026-12-18T15:05:00Z. Next shared101.py recover 2322 22907 then replay101.py on the final target blocks. The optional check_ranges.py --current --prime assumes meeting within block 22907, check this explicitly before use.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.33 42.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8680 mask 7 CPU 211.2, 11788 mask 8 CPU 77.8
div2124 2026-12-18T13:39:48+00:00 20953 38269 38269 meet 2095300001 wall 104.68 cpu 199.92
audit-sieve 40 4966055935 30154887 [] seconds 48.63


### 2026-12-18 13:49:33 UTC - Adjoining interval from the paired 101 endpoint and CPU controls (352 min elapsed, 187 full min left)

Continue adjacent101.py recover 2124 2026-12-18T15:15:00Z at the next recorded block. In parallel long_sieve.py cpu 2026-12-18T15:05:00Z checks the prior GPU-selected segments with an independent CPU prime sieve. Use long_sieve.py check for totals after it passes. Next inspect the k=55 term, then Verify for the k=48 progression and any other new exclusions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.7 43.2 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8680 mask 7 CPU 1611.5, 11788 mask 8 CPU 659.2
div2124 2026-12-18T13:49:33+00:00 20989 38269 38269 meet 2098900001 wall 689.56 cpu 1609.44
audit-sieve 720 16365348883 251162205 [] seconds 650.76


### 2026-12-18 13:59:05 UTC - Adjoining interval from the paired 101 endpoint and CPU controls (361 min elapsed, 178 full min left)

Continue adjacent101.py recover 2124 2026-12-18T15:15:00Z at the next recorded block. In parallel long_sieve.py cpu 2026-12-18T15:05:00Z checks the prior GPU-selected segments with an independent CPU prime sieve. Use long_sieve.py check for totals after it passes. Next inspect the k=55 term, then Verify for the k=48 progression and any other new exclusions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.6 43.13 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8680 mask 7 CPU 2988.6, 11788 mask 8 CPU 1230.2
div2124 2026-12-18T13:59:00+00:00 21024 38269 38269 meet 2102400001 wall 1256.56 cpu 2973.39
audit-sieve 2000 37840185363 1146205324 [20911900673] seconds 1219.28


### 2026-12-18 14:03:46 UTC - Worker state change (366 min elapsed, 173 full min left)

Continue adjacent101.py recover 2124 2026-12-18T15:15:00Z at the next recorded block. In parallel long_sieve.py cpu 2026-12-18T15:05:00Z checks the prior GPU-selected segments with an independent CPU prime sieve. Use long_sieve.py check for totals after it passes. Next inspect the k=55 term, then Verify for the k=48 progression and any other new exclusions.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.82 43.39 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
8680 mask 7 CPU 3643.4
div2124 2026-12-18T14:03:44+00:00 21043 38269 38269 meet 2104300001 wall 1540.59 cpu 3638.62
audit-sieve Band 10510100501 42180533640 count 1324000375 factors [20911900673]


### 2026-12-18 14:04:32 UTC - CPU sieve verification passed, replaying the new records (367 min elapsed, 172 full min left)

long_sieve.py cpu exited 0, confirming all segment counts and divisors, including the two final prime counts and 5 factors from the GPU run. Next replay101.py 2026-12-18T14:24:00Z 23 on mask 8. Optimized the new replay cases only, using the native smallest factor table through half the endpoint, then the existing pure Python arithmetic at the actual target block. Earlier buffers share the read-only 25.48 GiB mappings, exact cache for block 23933 is 5.816 GiB, factor table 2.23 GiB and allowance 2+ for other private buffers. Drop intermediates after loading all required cofactors. Memory planned 11 passed at 17.94/43.49, GPU free 14.06, Awake active. If practical follow with 43 and 2510 while 2124 recovery continues on mask 7.


### 2026-12-18 14:07:37 UTC - First full Python target replay passed (370 min elapsed, 169 full min left)

replay101.py 2026-12-18T14:24:00Z 23 exit 0 in 171.69 s, all 100000 steps through 2393400000, 4636 primes, block and endpoint SHA-256 digests, minimum and 4 terms. Continue replay101.py 2026-12-18T14:32:00Z 43. Additional exact dependency cache 6.447 GiB, factor table 2.44 GiB plus 2 GiB allowance. Read-only lower mappings already shared. Mask 8, 11 planned passed at 18.04/43.60, GPU 14.06 free, Awake active. Paired recovery on mask 7 through 21057.


### 2026-12-18 14:10:39 UTC - Second replay passed, adjoining run paused by memory guard (373 min elapsed, 166 full min left)

replay101.py 43 passed 2613900000 with 4659 primes and 4 selected terms in 166.61 s. Infrastructure issue separate from the math. The concurrent recovery of 2124 paused while preparing block 21064 when the memory guard required 9.00 GiB available, observed 8.92 with 34.51 GiB commit. Last completed 21063 at 14:09:00 UTC. No incomplete block credited, no mathematical failure. Resume on its own with the full four-core pool 15, adjacent101.py recover 2124 2026-12-18T15:15:00Z. No simultaneous high-memory replays. Memory planned 45 passed at 53.93/54.03 and GPU 14.06 free with 0% load, Awake active.


### 2026-12-18 14:12:17 UTC - Sharper upper constant from the verified prefix (374 min elapsed, 165 full min left)

With the new global upper estimate in hand, test a quantitative version for the actual sequence using the first 15000 bit lengths. Pilot finds G(x)<=x^1.224/2000000+511 and F(x)<=7x^1.224/8000000+2340 using 0.694 as an upper bound on log 2. Test weaker offsets 600 and 2500 at log 2<0.7 using integer powers. For n<=10^12 there are at most 11 distinct primes. For larger n use the window cover with additive errors, and in the even case an omitted prime p<=n^(1/4), from central binomial divisibility. Aim for log A(n) <= n^sigma / 1000000 for n>=1500000000. The archive-free bound remains unchanged. Paired recovery resumed at 21064 on mask 15, new additional host need under 2, plan passed at 18.03/43.58 GPU free 14.06. Use one CPU thread on mask 8 in the same 4-processor pool.


### 2026-12-18 14:15:59 UTC - Upper estimate with the computed prefix (378 min elapsed, 161 full min left)

upper_prefix.py passed all 15000 block comparisons, induction thresholds and 700006, 644893, 520074, 420363 millionths upper bounds on the four coefficients. Reviewed the endpoint cases, constant propagation and binomial estimate in upper-growth.md. Informal result (6) log A(n)<=n^sigma/10^6 for n>=1500000000 uses the block lengths and exact rational bounds. It does not bound the least possible base away from 2. Continue adjacent101.py recover 2124 2026-12-18T15:15:00Z then write/match/check and shared101.py recover 2322 22907.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.82 43.38 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
6912 mask 15 CPU 0, 9716 mask 15 CPU 768.3
div2124b 2026-12-18T14:15:51+00:00 21083 38269 38269 meet 2108300001 wall 311.28 cpu 756.78


### 2026-12-18 14:25:28 UTC - Recovery to the next predecessor divisor (388 min elapsed, 151 full min left)

Restart with adjacent101.py recover 2124 2026-12-18T15:15:00Z mask 15. Next write/match/check, test k=55, then shared101.py recover 2322 22907. No claim for unfinished blocks.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.88 43.46 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
6912 mask 15 CPU 0, 9716 mask 15 CPU 2238
div2124b 2026-12-18T14:25:19+00:00 21125 38269 38269 meet 2112500001 wall 879.57 cpu 2221.22


### 2026-12-18 14:34:49 UTC - Recovery to the next predecessor divisor (397 min elapsed, 142 full min left)

Restart with adjacent101.py recover 2124 2026-12-18T15:15:00Z mask 15. Next write/match/check, test k=55, then shared101.py recover 2322 22907. No claim for unfinished blocks.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.13 44.7 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
6912 mask 15 CPU 0, 9716 mask 15 CPU 3682.3
div2124b 2026-12-18T14:34:41+00:00 21167 38269 38269 meet 2116700001 wall 1441.56 cpu 3668.98


### 2026-12-18 14:44:15 UTC - Recovery to the next predecessor divisor (406 min elapsed, 133 full min left)

Restart with adjacent101.py recover 2124 2026-12-18T15:15:00Z mask 15. Next write/match/check, test k=55, then shared101.py recover 2322 22907. No claim for unfinished blocks.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 17.94 43.51 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
6912 mask 15 CPU 0, 9716 mask 15 CPU 5149.3
div2124b 2026-12-18T14:44:08+00:00 21209 38304 38304 meet 2120900001 wall 2008.11 cpu 5135.81


### 2026-12-18 14:52:39 UTC - Worker state change (415 min elapsed, 124 full min left)

Restart with adjacent101.py recover 2124 2026-12-18T15:15:00Z mask 15. Next write/match/check, test k=55, then shared101.py recover 2322 22907. No claim for unfinished blocks.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.9 54.04 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 6
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
div2124b Complete 21248 wall 2515.33 cpu 6433.28


### 2026-12-18 14:52:59 UTC - Second new exclusion at k=55 and final large recovery (415 min elapsed, 124 full min left)

adjacent101.py 2124 recovered 297 full blocks including 28316300 composites, min 195 bits, exit 0. write/match/check passed. A(2124701602) has 38405 bits and residue 60 modulo 72, gcds 17,68,68 with terms at maximal predecessors 714924299,1223853461,2095071179 of the target 10201*59^55. recovered_limit.py 2 extended confirms the three pairs, check_ranges.py --current gives 1653490967 distinct composite indices. Next shared101.py recover 2322 22907 2026-12-18T16:40:00Z, mask 15, CPU exact sequential with native arithmetic, planned 45 passed 53.91/54.04, GPU free 14.06, Awake active. No overlapping replays.


### 2026-12-18 14:54:31 UTC - Exact order and minimality at 2124701602 (417 min elapsed, 122 full min left)

recovered_limit.py 2 extended passed including factor 17 at A(59)=3757, exact order 53117540=4*5*7*19^2*1051 and all six earlier maximal gcds 1. Documented in tail101-results.md. Lean isolated check of a 59=3757 initially lacked Mathlib natural notation, replacing by Nat in scratch succeeded by decide +kernel. Full new theorem seventeen_progression pending verification along with three_progression. The exact trajectories for 2322 met at 2290704780, as predicted. Continue shared101.py recover 2322 22907 2026-12-18T16:40:00Z.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.36 41.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 182.7
target2322 2026-12-18T14:54:23+00:00 22908 40061 40061 meet 2290800001 wall 83.75 cpu 152.56


### 2026-12-18 14:56:08 UTC - New approach to all bounded-factor indices for a fixed base (418 min elapsed, 121 full min left)

Reuse jump-mass.md (4)-(8) and fixed-cofactor.md. Let H=log(2+log log X) and D(q)=sum 1/s over primes through q with r|A(s). For n=mq and q largest prime, sieve q against k distinct m at once. For m<=H^4, the mass of q admitting at least k cofactors is at most H/(k+1)+O(log H), by including residue 1 with the k inverses. For larger m the moment argument with k near H can absorb a factor H^-6 from a tail of the Euler product. Aim for leading coefficient sum_i 1/((i+1)m_i) over eligible cofactors at any bounded number of prime divisors, and concentration outside the bound. Running worker shared101.py recover 2322 22907 2026-12-18T16:40:00Z on mask 15.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.87 42.46 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 432.8
target2322 2026-12-18T14:56:05+00:00 22915 40061 40061 meet 2291500001 wall 186.28 cpu 424.97


### 2026-12-18 14:59:03 UTC - Ranked cofactors and finite simultaneous sieve (421 min elapsed, 118 full min left)

Drafted ranked-cofactors.md with coefficient sum 1/((i+1)m_i) for the union of four restrictions on mixed jumps to powers of a fixed r. Includes all semiprimes. The screen gives coefficient below 0.100000014. Exact rational check of degree 40 exponential series at 21.2 gave floor 1610663494, and 20.7/(B-2)<14/10^9. Self-review of thresholds used Mertens estimates from jump-mass.md, two-residue bound all-factors.md, and collision argument with sampling normalization H. Finite simultaneous_sieve in Proof.lean pending complete Verify and type inspection. Continue shared101.py recover 2322 22907 2026-12-18T16:40:00Z, then write/match/check.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.87 42.44 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 874.7
target2322 2026-12-18T14:58:57+00:00 22927 40089 40089 meet 2292700001 wall 358.32 cpu 866.53


### 2026-12-18 15:08:33 UTC - The predecessor prime at 2322682889 (431 min elapsed, 108 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.83 41.39 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 2326.3
target2322 2026-12-18T15:08:28+00:00 22966 40097 40097 meet 2296600001 wall 928.38 cpu 2307.19


### 2026-12-18 15:17:54 UTC - The predecessor prime at 2322682889 (440 min elapsed, 99 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.7 42.28 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 3779.8
target2322 2026-12-18T15:17:41+00:00 23004 40097 40097 meet 2300400001 wall 1482.07 cpu 3747.09


### 2026-12-18 15:27:20 UTC - The predecessor prime at 2322682889 (449 min elapsed, 90 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.67 42.24 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 5221
target2322 2026-12-18T15:27:12+00:00 23043 40097 40097 meet 2304300001 wall 2053.15 cpu 5198.69


### 2026-12-18 15:36:41 UTC - The predecessor prime at 2322682889 (459 min elapsed, 80 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.37 41.94 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 6683.2
target2322 2026-12-18T15:36:29+00:00 23082 40162 40162 meet 2308200001 wall 2610.25 cpu 6648.05


### 2026-12-18 15:46:07 UTC - The predecessor prime at 2322682889 (468 min elapsed, 71 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.92 42.5 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 8138.6
target2322 2026-12-18T15:45:58+00:00 23121 40162 40162 meet 2312100001 wall 3179.32 cpu 8121.22


### 2026-12-18 15:55:28 UTC - The predecessor prime at 2322682889 (478 min elapsed, 61 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.81 42.39 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 9573.5
target2322 2026-12-18T15:55:10+00:00 23159 40162 40162 meet 2315900001 wall 3730.84 cpu 9539.58


### 2026-12-18 16:04:54 UTC - The predecessor prime at 2322682889 (487 min elapsed, 52 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.27 40.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
5168 mask 15 CPU 11034.7
target2322 2026-12-18T16:04:40+00:00 23198 40162 40162 meet 2319800001 wall 4300.49 cpu 10986.23


### 2026-12-18 16:11:30 UTC - Worker state change (494 min elapsed, 45 full min left)

Restart shared101.py recover 2322 22907 2026-12-18T16:40:00Z mask 15. Next write/match/check, recovered_limit.py 3 extended, check_ranges.py --current --prime and final independent replays. New Lean statements pending verification.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.86 53.98 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
target2322 Complete 23227 wall 4707.24 cpu 12033.62


### 2026-12-18 16:12:01 UTC - Fifth successful cutoff, including the third new family (494 min elapsed, 45 full min left)

shared101.py recover 2322 22907 completed exit 0 in 4707 seconds. write/match/check passed, A(2322682889) has 40162 bits, 55 modulo 72. All three maximal gcds 17, exact order 4*290335361 by division, trial primality and modular powering. check_ranges.py --current --prime confirms 319 new blocks here, 30420409 composites, min gap 197 bits, and 1683911376 distinct composite indices in total. Now verify simultaneous_sieve, three_progression, seventeen_progression and seventeen_prime_progression with .\lab.cmd Verify oeis-a211384 -PlannedGiB 22. CPU only, memory 53.85/53.98, GPU 14.06 free, Awake active. New statements pending until compilation, exact types and axiom inspection.


### 2026-12-18 16:14:19 UTC - Lean deprecation and extended divisor-list check (496 min elapsed, 43 full min left)

The first full Verify exited 0 with a warning on if_pos. Changed to ite_eq_left and rerun .\lab.cmd Verify oeis-a211384 -PlannedGiB 22, memory 53.79/53.95, GPU free 14.06, Awake active. No new formal certification until clean output and type review. The new assertion for the exponent 75 case expected [2,e] in both modes, but 2e=4645365778 is also present beyond 32 bits. Fixed the extended assertion, with no change to minimality below e. All eight combinations of recovered_limit.py stages 0 to 3 with or without extended passed. long_sieve.py check also passed.


### 2026-12-18 16:15:06 UTC - Next candidate for 667 times a power of 101 (497 min elapsed, 42 full min left)

Pilot a bridge for e=2956198547 dividing 667*101^51-1. Prior endpoint 2916400000 has 44355 bits. Added 29562 to singleton_bounds.py STAGES, leaving previous stop conditions unchanged. Run singleton_bounds.py gpu 29562 2026-12-18T16:20:00Z, CUDA with NVRTC and CPU comparisons, mask 7 concurrent with Lean mask 8. Host plan 3 passed 44.88/41.63 and GPU plan 7 passed 14.06 free, load 4 percent. Awake active. Only proceed with exact term recovery on a timely, demonstrable merger.


### 2026-12-18 16:16:08 UTC - Lean verification passed, refining the 398-block interval (498 min elapsed, 41 full min left)

Verify exit 0 clean. audit_types.py --preview matched 131 earlier statements and checked all 135 reports. Inspected exact new types. simultaneous_sieve counts one plus the distinct nonzero residues of the multipliers. three_progression assumes 2 divides A(2510298074), seventeen_progression and seventeen_prime_progression assume 17 divides A(2124701602) and A(2322682889) respectively. All four use only propext, Classical.choice and Quot.sound. SHA-256 a59c408a4f5ddda0ffc206fd700411756990b93b83aa45a74ee052aa47fd9525. GPU 29562 passed 6 controls CPU 0.01388 versus GPU+copy 0.00267 but 0.814 startup made a full sweep unprofitable. Added a bounded cpu mode. 398 coarse blocks, peak 67754. Next singleton_bounds.py partial 29562 44300 29164 29562 2026-12-18T16:30:00Z on CPU mask 7 using both exact refinement orders. Host plan 39 passed 53.8/53.97, GPU free 14.06, Awake active.


### 2026-12-18 16:18:19 UTC - Serial independent replays and handoff checks (500 min elapsed, 39 full min left)

audit_types.py now matches all 135 archived statements and the updated source hash. Updated tail101-results.md, bridges.md, problem.md and reproduce.md. Running replay101.py 2026-12-18T16:39:00Z for 2510 then 2124 then 2322, one at a time on mask 8. The small partial refinement (mask 7) has already read the shared 25.48 GiB mapped files. Available 25.13/50.75, additional plan 17 passed for private inputs, caches and transient buffers, with GPU 14.06 free. No full trajectory recovery alongside replays. Both computations have their own memory guards. Current refinement through block 29500 in descending order.


### 2026-12-18 16:27:23 UTC - All new target replays passed and short bridge probe (510 min elapsed, 29 full min left)

Serial replay101.py passed 2510 (4609 primes 150.34s), 2124 (4651 primes 129.99s), 2322 (4586 primes 140.26s). All four selected terms and whole 100000-step digests match in each case. Partial 29562 completed 398 blocks in 661.16s, retained 2585. Top estimates 44790 at 2951690280, 44774 at 2953928670 and 44773 at 2952584250. Run singleton_bridge.py probe 2 2026-12-18T16:35:00Z on the sorted entries at least 44700 from partial-refine-29562-29562-44300.jsonl. Extended probe 2 to use block 29562 input table for this range. Exact CPU mask 15, memory plan 45 passed 53.74/53.91, GPU 14.06 idle and Awake active. Decide on recovery after comparing record sizes.


### 2026-12-18 16:34:32 UTC - Exact moduli for ten large upper bounds (517 min elapsed, 22 full min left)

Check completion of singleton_bridge.py probe 2 with the 10 keys before shared101.py bounds 2956. Recovery only after probe is released and host plan 45 passes. Earlier simultaneous 45 plan deliberately returned False with 23.55 remaining while the probe was active. No overlapping heavy allocations.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.77 53.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
values2956 Modulus 2953928670 44537 bits


### 2026-12-18 16:35:03 UTC - The proposed short bridge remains inconclusive, extend the operand prefix (517 min elapsed, 22 full min left)

Probe exited 0. The exact moduli at the three largest estimated peaks have only 44466, 44537 and 44495 bits, below the upper seeds of 44687, 44699 and 44687 respectively after ten substitutions. This proves no merger there, in the sense that the sufficient size comparison is inconclusive. No 2956 recovery launched. Move to the other next operand 29*101^4=3017751629. Its final block requires terms through 1508900000. Time available fits a targeted push of 89 blocks at earlier 12.2s/block. Run continuation.py extend 15089 2026-12-18T16:54:00Z --gpu. Only completed ledger entries count, then append/match/check, archive_summary.py, extended_bounds.py, check_ranges.py --current --prime. Host plan 45 passed 53.76/53.92, GPU plan 2 passed 14.06 idle. CUDA prime screens with CPU controls and separate exact GMP passes, mask 15. Awake active.


### 2026-12-18 16:37:38 UTC - Closing public check and prefix extension (520 min elapsed, 19 full min left)

At 16:35 UTC the read-only root and all five leaf APIs returned no solution. The frontier had five needed nodes. Web index for https://oeis.org/A211384 still gave Lowell's conjecture and https://lefttosolve.com/p/oeis-a211384 classified the root as open. Direct OEIS internal and Wiki web opens failed. The native read-only Wiki GET succeeded. No novelty inference. Clarification of the earlier probe entry: the size comparison failed to prove a meeting, and does not prove nonmeeting. The 2956 work has no verified recurrence terms. Documented the 10 moduli in reproduce.md. Resume continuation.py extend 15089 2026-12-18T16:54:00Z --gpu mask 15. Block 15000 screen matched 4703 entries and 170 controls. Then archive completed blocks only and run numerical and documentation audits.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.04 45.39 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.78
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
20132 mask 15 CPU 327.9
extra 2026-12-18T16:37:36+00:00 extend 1501000000 32730 357 [] wall 153.09 cpu 322.95


### 2026-12-18 16:46:18 UTC - Last prefix blocks (528 min elapsed, 11 full min left)

Resume continuation.py extend 15089 2026-12-18T16:54:00Z --gpu. Then continuation.py append/match/check, archive_summary.py and extended_bounds.py with actual finished count. Check ranges with --current --prime. Leave no jobs running at 16:57:21 UTC.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.21 44.54 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.78
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
20132 mask 15 CPU 1673.9
extra 2026-12-18T16:46:11+00:00 extend 1505900000 32829 353 [] wall 667.35 cpu 1659.55


### 2026-12-18 16:51:25 UTC - Worker state change (534 min elapsed, 5 full min left)

Resume continuation.py extend 15089 2026-12-18T16:54:00Z --gpu. Then continuation.py append/match/check, archive_summary.py and extended_bounds.py with actual finished count. Check ranges with --current --prime. Leave no jobs running at 16:57:21 UTC.

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.79 53.98 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.06
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
extra Done 1508900000 wall 978.26 cpu 2436.09


### 2026-12-18 16:51:30 UTC - Operand prefix complete (534 min elapsed, 5 full min left)

Continuation exited 0 through 1508900000. Last 89 blocks in 978.26 seconds. Audit now with 53.79/53.98 host headroom and GPU 14.06, Awake active. Commands continuation.py append/match/check 15089 then archive_summary.py 15089, extended_bounds.py 15089, check_ranges.py --current --prime, upper_prefix.py and audit_types.py. Single CPU thread.


### 2026-12-18 16:52:05 UTC - Final aggregate audit passed, independent last-block replay (534 min elapsed, 5 full min left)

Continuation append, match and check passed for 4349 blocks with 602 prime-power gcd records. archive_summary.py 15089 finds 75147982 primes, 4092 prime squares, 1433752017 composites, 3192 bases and ordered digest 8b86749786863aaade50954455e9c406d40a899f482bf1236b5cc82c248508e2. extended_bounds.py gives B^2=2276779210000000000 and t>=11707 for 5q. check_ranges.py --current --prime has 1692389922 distinct composite indices, 174180065 new. All 135 Lean statements and the 15000-block growth estimate rechecked. Replay the 15089th block with Python integers, replay101.py 2026-12-18T16:55:50Z --last on mask 7. Host 53.76/53.95 plan 42, GPU free 14.06, Awake active.


### 2026-12-18 16:52:15 UTC - Replay setup correction (534 min elapsed, 5 full min left)

The new --last mode tried to load a terms field although this mode checks the whole block without a separate four-term file. KeyError before the recurrence, no arithmetic discrepancy. Read the field only for modes requiring it. Repeat replay101.py 2026-12-18T16:55:50Z --last with same limits. Plan 42 passed at 53.76/53.96, GPU free 14.06.


### 2026-12-18 16:53:59 UTC - Independent endpoint replay and coefficient controls (536 min elapsed, 3 full min left)

replay101.py --last exit 0 through 1508900000, 4746 prime steps, entire last 100000 steps, seed, SHA-256 digests, bit length and minimum composite gap all match. 90.60 wall seconds. Previous 14582 and 15000 ordered hashes retained. No broken local file links, new Python sources parse and interval table count verified. Recheck shared101.py 23,43,2322, adjacent101.py 2124 and 2510, upper_growth.py, cutoff_prime.py check, check_orbits.py check, check_quartic60.py check, longer_orders.py check 43 with deadline 16:56:45 UTC for the counts. Host 53.78/53.97 plan 6 passed, GPU free 14.06, CPU control only mask 8, Awake active.


### 2026-12-18 16:56:16 UTC - Review of all five summaries and sieve controls (538 min elapsed, 1 full min left)

Shared and adjacent archive checks all passed after the prefix extension. upper_growth.py confirmed 160 intervals and all three costs. A PowerShell invocation splatted a single argument into characters at cutoff_prime.py check. This was a wrapper error before arithmetic. Retried using an explicit argument array, verifying the 49-digit prime. check_orbits.py check matched 0.073360128 mass and 0.001949168 coefficient. check_quartic60.py check matched 0.000385659 with digest 5a62580533bc8842ba50da39e2d877f93af308b80cce461be41b71a814936caf. The earlier longer_orders.py table 43 already verified 169826 progression inputs, now repeating check mode up to 16:56:45 UTC. The new and updated local links and Python syntax passed. Final documentation and worker shutdown remain.


### 2026-12-18 16:56:55 UTC - Closing research handoff (539 min elapsed, 0 full min left)

The final redundant longer_orders.py check 43 stopped at its planned 16:56:45 UTC cutoff. No contradiction, earlier full table 43 verification passed with 169826 progressions. Use longer_orders.py check 43 with a fresh deadline for another recount. All research workers exited. The five new separated targets and the prefix endpoint passed Python replays with common lower data. 15089 blocks through 1508900000 and 2712 separated blocks. 182700000 new indices including 174180065 composites and no new unit jump. Three new infinite progressions excluded. 135 local Lean statements checked, including the three numerical implications. The analytic arguments are informal. H3 and Lowell remain open here. See resume.md, queue.md and reproduce.md for the two next divisors and the five checked thresholds. No paid requests or external submissions. Self-review only.

Closed 2026-12-18 16:57:21 UTC after the requested 32400 seconds. Final axiom and type comparison, both sieve bands, all 242 maximal pairs and the separate range recount passed. StopAwake completed. Inactive for oeis-a211384-divisibility-sequences. Python and Lean worker count 0.

### 2026-12-18 18:15:06 UTC - Thirteen more hours

Continuing only A211384 for 46,800 seconds until 2026-12-19 07:15:06 UTC. Active OpenAI session, self-review. No paid calls or submissions. Awake confirmed PID 23092. List, CURRENT.md, problem, latest log, resume and queue checked. Initial setup Check and Local passed. RTX 5080 free 14.16 GiB, driver NVRTC DLL present, nvcc absent. Host available 52.63 GiB, commit headroom 53.87 GiB. No competing research workers found. First refresh public frontier and H3, inspect 5q and review a paired continuation from block 29164 to 29562 then 30178. A failed equality at either of the two candidate terms will leave the corresponding family tests open.

### 2026-12-18 18:17:51 UTC - Public status, setup and paired continuation (165 s elapsed, 46635 s left)

https://lefttosolve.com/p/oeis-a211384 agrees with https://oeis.org/A211384 (indexed copy, direct /internal inaccessible). At 18:16 UTC https://wiki.lefttosolve.com/api/frontier/oeis-a211384 lists five needed leaves. Root and all five https://lefttosolve.com/api/problems/ entries have null solution. Wiki /api/failures/<id> returned 404, check endpoint format separately. No later solution found. Test exit 0 with Z3 and demo Lean (propext, Classical.choice, Quot.sound). Exact negation remaining is a composite n>=26 with A(n)=A(n-1)+1. The 5q case needs both prime powers and the predecessor identity, earlier_pair_exclusion lacks a uniform cutoff. Reviewed queue and the earlier 29562 probe. Trial division verifies prime 2956198547 and (667*101**51-1) divisible by it. Added adjacent101.py seed 2956. Matched seed b6a7952c93167ba1b0e8a3897cc3c227b73086aeac2dc677aa0926de2dd89aeb at 2916400000. Use adjacent101.py recover 2956 2026-12-18T23:45:00Z on 398 blocks with existing 3000 libraries, then write/match/check 2956. Two exact CPU paths share authenticated operands, sequential arbitrary precision. Plan 45 GiB initially failed during setup Test, passed after completion with 52.51/53.62 GiB, GPU free 14.1, mask 15/16 logical processors (four selected), Awake active.


### 2026-12-18 18:23:39 UTC - Larger native range checked and a new H3 estimate to test (513 s elapsed, 46287 s left)

First 14 blocks agree up to 2917800000 at 18:23:26 UTC. Worker 20152 on mask 15, 738.3 CPU seconds over about 320 seconds (~14.4% of machine), RAM 13.54, commit 39.4, GPU 14.1 free, Awake active. Keep adjacent101.py recover 2956 2026-12-18T23:45:00Z running. Compiled wide30178 and auditstream30178 from wide.c and auditstream.c with -DWIDE_BLOCKS=30178. New DLLs load, power controls pass. Last sieve prime 54983 squared 3023130289 suffices, first prime outside cache list 61 has 500*61>30178. Both 32-bit stride loops stay below 2^32. Python table(30178) found 15089 authenticated ledger entries by length/end, hashes to be checked when loading. New adjacent101 target 3017 needs completion of 2956. Mathematical attempts with constant multipliers still need unbounded gcd at coprime indices, and the first-moment central cofactor range remains. New idea for varying bases from jump-mass.md and upper-growth.md: a dyadic set of prime factors p with A(p)=r^j, j<=p^(1-delta), costs O(P^-delta) per base. Sum the complementary factor weights across bases, use shifted fixed-base sieve for small p. Seek a general criterion for o(log log X).


### 2026-12-18 18:27:11 UTC - Arbitrary exponent sets at marked divisors (725 s elapsed, 46075 s left)

New informal result in small-exponents.md. For varying prime bases and any number of index factors, mixed jumps carrying even one divisor d>1 with A(d)=r^j and j in a prescribed finite list of size T_a on 2^a<=d<2^(a+1) have reciprocal sum o(log log X) if sum T_a/2^a converges. Counts each such divisor. For prime marks j<=p^(1-delta), bound O_delta(H(1+log H)^2), H=log(2+log log X). Rechecked the earlier jump-mass.md moment and disjoint-class summation for a prime multiplier chosen separately by maximizing each class total, the only extra sieve loss is k/W. For composite marks drop omega(d)>L by an Euler product then lose kL/W. The d=n exception needs its own light-class argument, included. Repeated factors allowed, a single prime after removal corresponds to m=1. Added exponent_block_mass to Proof.lean, unverified pending a 22 GiB window between jobs. Does not bound the remaining large exponents, solve H3 or establish novelty. Recovery past 2919000000. Next finish adjacent101.py recover 2956, write, match, check and replay101.py <deadline> 2956, then verify Lean, extract divisibility information, run 3017.


### 2026-12-18 18:27:30 UTC - Paired work checkpoint (744 s elapsed, 46056 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.98 38.98 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 1362.703125 working set 40.01 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T18:27:22+00:00 29191 44355 44355 meet 2919100001 wall 554.73 cpu 1345.20


### 2026-12-18 18:28:49 UTC - Read-only status follow-up and long calculation (823 s elapsed, 45977 s left)

The documented Wiki endpoint https://wiki.lefttosolve.com/api/failures?target=oeis-a211384 and the same endpoint with target=oeis-a211384.R1.H1.R1.H2.R1.H3 both returned empty items at 18:28 UTC. This resolves the earlier 404. No submission. Paired worker reached 2919600000. A monitor records coverage, CPU, memory and Awake approximately every nine minutes as the two arbitrary-precision passes continue. For restarts use adjacent101.py recover 2956 2026-12-18T23:45:00Z. Next export write, match, check then check_ranges.py --current --prime 2956, replay101.py <deadline> 2956. The existing Lean audit predates the addition of exponent_block_mass. Use Verify oeis-a211384 -PlannedGiB 22 alone, then audit_types.py <report> --preview before updating the audit.


### 2026-12-18 18:36:46 UTC - Paired work checkpoint (1300 s elapsed, 45500 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.24 39.13 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 2823.90625 working set 39.84 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T18:36:27+00:00 29223 44461 44461 meet 2922300001 wall 1100.35 cpu 2779.59


### 2026-12-18 18:45:58 UTC - Paired work checkpoint (1852 s elapsed, 44948 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.41 39.32 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 4234.203125 working set 39.75 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T18:45:41+00:00 29255 44461 44461 meet 2925500001 wall 1653.65 cpu 4201.91


### 2026-12-18 18:55:15 UTC - Paired work checkpoint (2409 s elapsed, 44391 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.21 39.08 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 5642.421875 working set 40.18 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T18:55:01+00:00 29287 44461 44461 meet 2928700001 wall 2214.09 cpu 5607.27


### 2026-12-18 19:04:27 UTC - Paired work checkpoint (2961 s elapsed, 43839 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.76 39.62 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 7
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 7062.140625 working set 39.62 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:04:14+00:00 29319 44461 44461 meet 2931900001 wall 2767.41 cpu 7039.77


### 2026-12-18 19:13:47 UTC - Paired work checkpoint (3521 s elapsed, 43279 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.12 38.96 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 8510.234375 working set 40.27 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:13:25+00:00 29351 44461 44461 meet 2935100001 wall 3317.81 cpu 8471.06


### 2026-12-18 19:22:59 UTC - Paired work checkpoint (4073 s elapsed, 42727 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.85 38.67 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 9934.234375 working set 40.61 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:22:40+00:00 29383 44461 44461 meet 2938300001 wall 3872.97 cpu 9880.42


### 2026-12-18 19:32:17 UTC - Paired work checkpoint (4631 s elapsed, 42169 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.93 38.72 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 11379.390625 working set 40.56 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:32:06+00:00 29416 44461 44461 meet 2941600001 wall 4438.70 cpu 11343.70


### 2026-12-18 19:41:31 UTC - Paired work checkpoint (5185 s elapsed, 41615 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.54 38.31 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 12805.171875 working set 40.97 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:41:24+00:00 29448 44461 44461 meet 2944800001 wall 4996.76 cpu 12780.75


### 2026-12-18 19:50:48 UTC - Paired work checkpoint (5742 s elapsed, 41058 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.53 39.28 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 14246.921875 working set 40.02 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:50:35+00:00 29480 44461 44461 meet 2948000001 wall 5548.40 cpu 14211.33


### 2026-12-18 20:00:02 UTC - Paired work checkpoint (6296 s elapsed, 40504 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.94 38.67 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 15678.75 working set 40.65 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T19:59:49+00:00 29512 44506 44506 meet 2951200001 wall 6102.23 cpu 15634.78


### 2026-12-18 20:09:19 UTC - Paired work checkpoint (6853 s elapsed, 39947 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.09 38.81 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 20152 mask 15 CPU 17095.625 working set 40.49 GiB
Worker 20936 mask 15 CPU 0 working set 0 GiB

2026-12-18T20:09:08+00:00 29544 44537 44537 meet 2954400001 wall 6660.93 cpu 17059.92


### 2026-12-18 20:14:04 UTC - Worker exit 0 (7138 s elapsed, 39662 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2956 2026-12-18T23:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 52.75 53.74 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-18T20:14:00+00:00 29561 44537 44537 meet 2956100001 wall 6952.94 cpu 17802.17
Complete 29562 wall 6952.94 cpu 17802.17


### 2026-12-18 20:14:57 UTC - First direct continuation and two new negative gcds (7191 s elapsed, 39609 s left)

adjacent101.py recover 2956 exited 0 after 6952.94 s with 17802.17 CPU seconds, 16.0% across 16 processors. write, match, check all pass. Prime 2956198547 has a 44537-bit term equal to 1 mod 72. check_ranges.py --current --prime 2956 independently recounted primes. New 398 blocks with 37974474 composites from 2916400001 through 2956200000. Prefix plus separated ranges have 1730364396 distinct composites including 10,25. Both gcds at 687210767 and 2393389223 equal 1. recovered_limit.py 4 extended confirms 244 maximal comparisons and five successful cases. For the other 103 both-divisor tests now fail through 3017751628. Seed 3017 matches the digest of the 29562 endpoint. Running replay101.py 2026-12-18T20:26:00Z 2956 on mask 7 and checked stage 4 on mask 8. Next Lean Verify and second continuation.


### 2026-12-18 20:16:56 UTC - Worker exit 0 (7310 s elapsed, 39490 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-18T20:26:00Z 2956

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.31 53.81 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 2956169999 wall 126.26 cpu 148.45
Through 2956179999 wall 135.00 cpu 157.12
Through 2956189999 wall 143.69 cpu 165.80
Through 2956199999 wall 152.32 cpu 174.39
Done 2956200000 4591 primes 4 selected terms wall 152.54 cpu 174.62


### 2026-12-18 20:18:40 UTC - Independent first replay and a predecessor obstruction (7414 s elapsed, 39386 s left)

replay101.py 2026-12-18T20:26:00Z 2956 matched all 100000 steps with 4591 primes, the four target terms, gap and SHA-256 in 152.54 s. Setup Test included lab.ps1 Verify demo. Now .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 > .local/a211384-dec16/dec18-2017.txt with exponent_block_mass and pure_predecessor. New proof candidate: e>1, e and d=ke+1 both dividing N, A(N) prime power implies some c strictly between 1 and k divides d. Otherwise A(e) exceeds every proper divisor term at d yet divides both A(d) and A(d-1), impossible since the gap is at most their lcm modulus which is the largest proper-divisor term. First numerical example 5,1508900359,3772250897 and second 5,2000000323,5000000807, the latter remains beyond the planned prefix. All are primes by tentative full trial division. Seek formal verification and quantitative comparison for squarefree examples avoiding p|q-1. Then 3017.


### 2026-12-18 20:19:57 UTC - Two lemmas checked and two consequences in review (7491 s elapsed, 39309 s left)

Verify oeis-a211384 -PlannedGiB 22 dec18-2017 exited 0. audit_types.py --preview matched all 135 earlier declarations. Inspected exponent_block_mass for arbitrary allowed sets with P>0 and pure_predecessor for n>=3, prime r, 1<e dividing n-1 and both terms powers of r. Both have exactly propext, Classical.choice and Quot.sound. Source 958bb8e974e2673161a8d48df476b672c2805a9e985daf38d2d94bd38d518b71 before adding small_factor_predecessor and double_neighbor. Second run dec18-2020 underway. check_predecessor_pairs.py trial division checked both triples, direct recurrence through 3000 found only 10 and 25, and zero nested terms among 10125 tested pairs. Added predecessor-pairs.md with quantitative comparison, using CRT and earlier one-class progression bound for crossing prime pairs. No universal conclusion about jumps other than to a prime power.


### 2026-12-18 20:22:42 UTC - 139 exact Lean statements and the 3017 continuation (7656 s elapsed, 39144 s left)

The dec18-2020 compilation succeeded with one redundant simpa warning, rejected by audit_types.py. Replaced that step by simp. Verify oeis-a211384 -PlannedGiB 22 dec18-2021 exit 0 without warnings. Matched all earlier types and inspected all four additions. exponent_block_mass, pure_predecessor, small_factor_predecessor and double_neighbor each use propext, Classical.choice, Quot.sound. Refreshed lean-audit.md and compared all 139 declarations plus axiom reports and LF source hash 03c55701e7a2475458babed254f0cc749266af4249f316dfe2a6c7ebca9ec8b9. The asymptotic estimates are informal. Host 53.33/53.74 plan 45, GPU 14.1 free, Awake active. Launch adjacent101.py recover 3017 2026-12-19T01:00:00Z on mask 15. Direct and reverse CPU/GMP, authenticated common inputs. If A(29*101^4) is divisible by 3, eliminate both 667 and 24679 tails. Otherwise test individual gcds. Next write/match/check 3017, replay101.py <deadline> 3017, recovered_limit.py 5 extended and check_ranges.py --current --prime 3017.


### 2026-12-18 20:32:07 UTC - Paired work checkpoint (8221 s elapsed, 38579 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.46 39.33 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 1356.53125 working set 39.85 GiB

2026-12-18T20:32:03+00:00 29589 44537 44537 meet 2958900001 wall 557.77 cpu 1350.92


### 2026-12-18 20:41:19 UTC - Paired work checkpoint (8773 s elapsed, 38027 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 12.55 38.43 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 2785.1875 working set 40.78 GiB

2026-12-18T20:41:00+00:00 29620 44537 44537 meet 2962000001 wall 1094.27 cpu 2728.14


### 2026-12-18 20:50:36 UTC - Paired work checkpoint (9330 s elapsed, 37470 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.06 38.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 4203.4375 working set 40.24 GiB

2026-12-18T20:50:21+00:00 29652 44573 44573 meet 2965200001 wall 1655.72 cpu 4165.86


### 2026-12-18 20:59:48 UTC - Paired work checkpoint (9882 s elapsed, 36918 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.13 38.95 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 5639.890625 working set 40.25 GiB

2026-12-18T20:59:37+00:00 29684 44704 44704 meet 2968400001 wall 2210.99 cpu 5611.11


### 2026-12-18 21:09:05 UTC - Paired work checkpoint (10439 s elapsed, 36361 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.1 38.59 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 7063.09375 working set 40.63 GiB

2026-12-18T21:08:58+00:00 29716 44808 44808 meet 2971600001 wall 2771.85 cpu 7039.47


### 2026-12-18 21:18:17 UTC - Paired work checkpoint (10991 s elapsed, 35809 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.58 39.06 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 8492.375 working set 40.14 GiB

2026-12-18T21:18:00+00:00 29747 44809 44809 meet 2974700001 wall 3314.48 cpu 8461.91


### 2026-12-18 21:27:34 UTC - Paired work checkpoint (11548 s elapsed, 35252 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.24 38.72 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 9936.03125 working set 40.49 GiB

2026-12-18T21:27:22+00:00 29779 44832 44832 meet 2977900001 wall 3876.66 cpu 9907.84


### 2026-12-18 21:36:46 UTC - Paired work checkpoint (12100 s elapsed, 34700 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.16 38.51 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 11345.453125 working set 40.72 GiB

2026-12-18T21:36:34+00:00 29810 44832 44832 meet 2981000001 wall 4428.03 cpu 11310.86


### 2026-12-18 21:46:03 UTC - Paired work checkpoint (12657 s elapsed, 34143 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.08 38.44 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 12767.296875 working set 40.78 GiB

2026-12-18T21:45:53+00:00 29842 44832 44832 meet 2984200001 wall 4987.09 cpu 12730.66


### 2026-12-18 21:55:18 UTC - Paired work checkpoint (13212 s elapsed, 33588 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.37 38.73 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 14191.234375 working set 40.51 GiB

2026-12-18T21:55:12+00:00 29874 44832 44832 meet 2987400001 wall 5546.05 cpu 14176.92


### 2026-12-18 22:04:35 UTC - Paired work checkpoint (13769 s elapsed, 33031 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.47 38.82 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 15612.265625 working set 40.39 GiB

2026-12-18T22:04:25+00:00 29905 44832 44832 meet 2990500001 wall 6098.95 cpu 15584.58


### 2026-12-18 22:13:47 UTC - Paired work checkpoint (14321 s elapsed, 32479 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.49 38.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 17049.84375 working set 40.44 GiB

2026-12-18T22:13:41+00:00 29937 44933 44933 meet 2993700001 wall 6654.91 cpu 17032.72


### 2026-12-18 22:23:05 UTC - Paired work checkpoint (14879 s elapsed, 31921 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.12 38.66 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 18447.390625 working set 40.84 GiB

2026-12-18T22:22:36+00:00 29967 45010 45010 meet 2996700001 wall 7190.63 cpu 18392.25


### 2026-12-18 22:32:17 UTC - Paired work checkpoint (15431 s elapsed, 31369 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.93 39.32 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.1
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 19877.546875 working set 34.99 GiB

2026-12-18T22:31:54+00:00 29999 45080 45080 meet 2999900001 wall 7748.12 cpu 19844.33


### 2026-12-18 22:41:33 UTC - Paired work checkpoint (15987 s elapsed, 30813 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.89 39.04 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 21324.109375 working set 35.06 GiB

2026-12-18T22:41:25+00:00 30031 45080 45080 meet 3003100001 wall 8319.40 cpu 21309.58


### 2026-12-18 22:50:45 UTC - Paired work checkpoint (16539 s elapsed, 30261 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.51 38.69 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 22763.59375 working set 35.82 GiB

2026-12-18T22:50:32+00:00 30062 45258 45258 meet 3006200001 wall 8866.03 cpu 22724.12


### 2026-12-18 23:00:00 UTC - Paired work checkpoint (17094 s elapsed, 29706 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.34 37.52 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 6
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 24225.8125 working set 37.01 GiB

2026-12-18T22:59:45+00:00 30094 45258 45258 meet 3009400001 wall 9422.11 cpu 24175.02


### 2026-12-18 23:09:12 UTC - Paired work checkpoint (17646 s elapsed, 29154 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.97 39.18 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 25601.484375 working set 34.96 GiB

2026-12-18T23:08:52+00:00 30124 45258 45258 meet 3012400001 wall 9968.79 cpu 25541.09


### 2026-12-18 23:18:28 UTC - Paired work checkpoint (18202 s elapsed, 28598 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 16.41 38.64 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16304 mask 15 CPU 0 working set 0 GiB
Worker 23008 mask 15 CPU 27022.5625 working set 35.53 GiB

2026-12-18T23:18:03+00:00 30155 45258 45258 meet 3015500001 wall 10519.59 cpu 26974.19


### 2026-12-18 23:24:38 UTC - Worker exit 0 (18572 s elapsed, 28228 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3017 2026-12-19T01:00:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.08 53.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-18T23:23:40+00:00 30174 45258 45258 meet 3017400001 wall 10856.86 cpu 27825.09
2026-12-18T23:23:57+00:00 30175 45258 45258 meet 3017500001 wall 10874.05 cpu 27872.11
2026-12-18T23:24:19+00:00 30176 45258 45258 meet 3017600001 wall 10895.95 cpu 27928.02
2026-12-18T23:24:34+00:00 30177 45258 45258 meet 3017700001 wall 10910.34 cpu 27954.27
Complete 30178 wall 10910.34 cpu 27954.28


### 2026-12-18 23:25:39 UTC - Second direct continuation and unsuccessful factor-of-three test (18633 s elapsed, 28167 s left)

adjacent101.py recover 3017 completed 616 blocks in 10910.34 wall seconds and 27954.28 CPU (16.0% of machine). write/match/check 3017 passed. 3017751629 gives a term of 45258 bits, 64 mod 72, gcd 1 with A(2956198547). recovered_limit.py 5 extended has 253 maximal pairs, same five successful cases, all remaining 103 fail through 3574057632. check_ranges.py --current --prime 3017 recounted primes. Added 58777132 composites, total 96751606 this session in 1014 blocks. Running replay101.py 2026-12-18T23:38:00Z 3017 alone on mask 7, stage 5 unextended check also passed on 8. Small-factor screen through 29999 found 14243 at 3017751629 absent from A(23*101^4) A(667*101^3). Check this for new exclusions. Then prime_screen.py pilot and continuation.py extend 16500 with GPU and authenticated inputs, update overlap in aggregates.


### 2026-12-18 23:27:34 UTC - Worker exit 0 (18748 s elapsed, 28052 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-18T23:38:00Z 3017

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.06 53.94 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.08
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 3017769999 wall 128.57 cpu 151.41
Through 3017779999 wall 137.49 cpu 160.30
Through 3017789999 wall 146.41 cpu 169.22
Through 3017799999 wall 155.34 cpu 178.08
Done 3017800000 4586 primes 4 selected terms wall 155.56 cpu 178.30


### 2026-12-18 23:27:51 UTC - Second replay confirmed, factor 14243 candidates, GPU pilot (18765 s elapsed, 28035 s left)

replay101.py 3017 matched the target block of 100000, four selected values and 4586 primes in 155.56 s. recovered_limit.py 5 and 5 extended checked strengthened exact expected counts. factor14243.py 10 300000 with cutoff 23:30 UTC found 174 terms and 69 minimal indices with no new hit. factor14243.py 100 2000000 2026-12-18T23:29:00Z found 3332 with 677 minimal and seven possible new witnesses for 667 or 24679. Verify independently. prime_screen.py on RTX 5080 mask 15 matched 4928 rows including 63 controls and compared 128 with Python. CPU 55.12 ms, startup 342.36 ms, GPU 12.54 ms with transfers. 54.05 GiB available, commit 53.93, GPU free 14.08. Start continuation.py extend 16500 2026-12-19T04:50:00Z --gpu to extend the continuous scan and supply new operand blocks toward 3574057633 and 3586477781. Repeat the screen on CPU every 50 GPU blocks via Batch. Later account for overlap with outer-records.


### 2026-12-18 23:31:14 UTC - Worker exit 0 (18968 s elapsed, 27832 s left)

Command and restart from last saved block with project Python on processor mask 8 — more14243.py 500 5000000 2026-12-18T23:50:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.19 45.26 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 453.203125 working set 33.78 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

300 2139 341 16 52.62
350 2508 397 16 65.77
400 2845 458 18 76.21
450 3238 500 18 91.05
500 3634 570 20 102.76


### 2026-12-18 23:37:20 UTC - Worker exit 0 (19334 s elapsed, 27466 s left)

Command and restart from last saved block with project Python on processor mask 8 — check14243.py measure 2026-12-18T23:55:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.02 45.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 1368.71875 working set 33.84 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

24679 1862429 8030878 lower saving per trillion 37937
24679 1924947 5678700 lower saving per trillion 104697
24679 4963307 24974649 lower saving per trillion 7751
Row 24679 old 148569757 saving floor per trillion 1169740 cost ceiling per trillion 7 new 148568587
Total 386158755 combined 614070477


### 2026-12-18 23:37:20 UTC - Paired work checkpoint (19334 s elapsed, 27466 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.02 45.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 1368.796875 working set 33.84 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-18T23:37:13+00:00 extend 1513200000 32829 357 [] wall 558.88 cpu 1348.58


### 2026-12-18 23:37:29 UTC - Twenty checked progressions for 667 and 24679 (19343 s elapsed, 27457 s left)

more14243.py 500 5000000 2026-12-18T23:50:00Z finished on mask 8 with CPU control (five vectors 1.199 s vs RTX 5080 0.192 s including startup and transfers). Authenticated first 500 blocks. 3634 minimal indices and 570 candidate lists, 20 positive hits. Only the positive results are used. check14243.py write/check via measure verified all 20 pairs from 18 predecessors in 16 authenticated blocks, all three congruences per row, divisibility at D=3017751629, exponent lower bounds and each witness outside the old 169826 tests. New 13 + 7 records in witnesses14243.csv. Independent CRT measures and Bonferroni across new classes give upper fractions 0.091713075 and 0.148568587. Total 0.386158755, combined linear 0.614070477. Next try the 54 earlier front101 entries not used for counting and 5 large progressions with this method. A lookup for band_cuda.py first tried the current folder, then resolved via prime_screen.py to the existing NVRTC driver wrapper. No model requests. Reviewed the unchanged 40960 bit and 21475 block native limits for the 18000-block continuation cap and added mixed59 overlap checks.


### 2026-12-18 23:39:06 UTC - Upper growth using all omitted primes (19440 s elapsed, 27360 s left)

Existing upper-growth.md used one missing prime to absorb rounding and showed a limitation on improving the leading exponent. New approach for the true recurrence: s(y) solves sum over odd primes through the largest primorial <= exp(y) of p^-s=1, clipped at 1. Test whether the logarithm is bounded by a constant times exp(integral s up to log n). Shift the integrand forward by 4 log y to cover the descent by one small prime and backward for a comparison example. PNT from Dusart https://arxiv.org/pdf/1002.0442 Theorem 5.2 p.4 (checked 2026-12-18) supplies theta(x)~x and the prime tail. This could sharpen the exponent cap and the threshold in small-exponents.md. followup_count.py check passed 79 added progressions, measure still running on affinity 8.


### 2026-12-18 23:46:36 UTC - Paired work checkpoint (19890 s elapsed, 26910 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 18.81 43.86 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 7068 mask 8 CPU 0.015625 working set 0 GiB
Worker 11836 mask 15 CPU 2773.90625 working set 34.5 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 20792 mask 8 CPU 459.875 working set 0.17 GiB

2026-12-18T23:46:22+00:00 extend 1517800000 32960 361 [] wall 1108.02 cpu 2732.09


### 2026-12-18 23:47:03 UTC - Worker exit 0 (19917 s elapsed, 26883 s left)

Command and restart from last saved block with project Python on processor mask 8 — followup_count.py measure 2026-12-19T00:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.67 45.75 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 2832.1875 working set 33.27 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

24679 101 14 14 148569757 148497700 gain at least 72056923
103499 101 7 7 146466957 146135809 gain at least 331148204
149683 101 6 6 140694033 140261678 gain at least 432355413
205379 101 2 2 85386877 85366479 gain at least 20397896
Linear 385865758 combined 613777480


### 2026-12-18 23:48:08 UTC - Conditional count and comparison sequence (19982 s elapsed, 26818 s left)

followup_count.py check and measure succeeded with 79 additional progressions. Reducing the core by gcd after substituting k=r+t*j preserves the prime-power condition. 0.385865758 for the 13 rows and 0.613777480 including 97-smooth. Added primorial-growth.md. Self-review: shifting s by 4 log y changes the integral by O(1) from the summed jump sizes. For a lower comparison integer sequence, hold the added floor constant except at selected primorial multiples. Uniform approximation at n/p and n/(2p) costs O((log n)^-4), below the deliberate (log n)^-2 margin. Only the local increment inequalities are matched, no index divisibility. Next seek much more coverage by a finite simultaneous test of actual surviving exponents through 20000. Use only positive witnesses, authenticated terms, and test how multi-prime periods change the count by conditioning on surviving single-prime digits. Separate CPU mask 8 in shared 15, RAM 20.02/45.12, GPU 13.8 free.


### 2026-12-18 23:50:22 UTC - Positive witnesses above exponent 100 and new joint count (20116 s elapsed, 26684 s left)

mixed_tail.py 20000 1000000 2026-12-19T00:00:00Z returned 35049 exponents surviving the 169826+79 list. GPU on RTX 5080, pilot 1145 matches in 64 predecessor indices vs CPU, 147 ms vs 657 ms including initialization. 70786 candidate divisibilities, 4836 distinct period rows before containment pruning, 4668 after. joint_bound.py test 300 reproducible small systems passed direct full periods, no inference from missing hits. Running joint_bound.py measure 2026-12-19T00:15:00Z with mask 8, plan 5, alongside 16500 extension. Use a literal recurrence to 1000000 and condition on surviving digits modulo 332640, dropping conflicts with any older test at a shared prime. Upper-bound pair intersections by counting the possible core classes and imposing both new congruences only.


### 2026-12-18 23:54:01 UTC - Worker exit 0 (20335 s elapsed, 26465 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint_bound.py measure 2026-12-19T00:15:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.68 44.75 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 3890.78125 working set 34.24 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

24679 101 412 405 148569757 141764433 716185408524786268379903 35653052726223695148078 157.71
103499 101 427 427 146466957 137358688 974671766704018124951088 63844899519619500710687 174.26
149683 101 372 372 140694033 132433351 873249775029053220021821 47181578556319823738758 195.08
205379 101 269 265 85386877 81221772 442112505973710485631069 25601963562100209247420 214.05
Total 365512106 combined 593423828


### 2026-12-18 23:55:50 UTC - Paired work checkpoint (20444 s elapsed, 26356 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.39 44.47 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 4172.890625 working set 34.55 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-18T23:55:43+00:00 extend 1522700000 33159 359 [] wall 1668.87 cpu 4159.83


### 2026-12-18 23:56:25 UTC - Conditional count through exponent 20000 (20479 s elapsed, 26321 s left)

Joint measure exited successfully. Verified all 4668 and reduced 35049 to 29907 across 13 rows. Upper coefficient 0.365512106, combined 0.593423828. Tool status query for the already closed monitor cell failed, results preserved in the preceding exit record. Checkpoint active at 15227 blocks. Next try k through 50000 and e through 5000000 on the same control. The extra rows could be redundant or have high pair costs. Verify e up to a million by literal recurrence and larger e by direct digest-checked block reads. No reliance on absence of GPU hits.


### 2026-12-18 23:57:00 UTC - Discovery capacity correction (20514 s elapsed, 26286 s left)

Larger pilot passed all 2861 matches (GPU 0.168 s with transfers vs 1.995 s CPU) then halted by the output limit. At e=2 all 88076 cases pass so halving the predecessor range down to one still failed. Increased capacity to 131072, asserted row bound, shortened batches with utilization checks and bounded recovery. This was a tool failure. joint_bound.py test passed all 300 again after the archive reader change.


### 2026-12-19 00:00:11 UTC - Worker exit 0 (20705 s elapsed, 26095 s left)

Command and restart from last saved block with project Python on processor mask 8 — mixed_tail.py 50000 5000000 2026-12-19T00:15:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.51 44.59 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 4842.171875 working set 34.41 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 198149 wall 178.55
Found 17619 retained 16838
[(3, 2490, 0.07926), (11, 1278, 0.06945), (23, 1374, 0.04906), (43, 976, 0.04296), (59, 1212, 0.04898), (407, 953, 0.04112), (667, 929, 0.04443), (1067, 1064, 0.04918), (10201, 1353, 0.07693), (24679, 1429, 0.05058), (103499, 1447, 0.05613), (149683, 1344, 0.05556), (205379, 989, 0.05315)]


### 2026-12-19 00:03:25 UTC - Larger positive checks and next family (20899 s elapsed, 25901 s left)

Retried with bounded GPU storage. With 88076 trial cases control matched 2861, 0.244 s GPU vs 1.984 s CPU. 198149 divisibilities, 17619 candidate classes and 16838 retained. joint_bound.py measure 2026-12-19T00:40:00Z 50000 5000000 verified every row via prefix and block reads, leaving 69531 of 88076. Counting in progress. Documented argument in joint-periods.md and updated queue. Self-review of primorial-growth.md confirms slope comparison for fixed dilates, uniform domination for odd anchors and dyadic telescoping for the comparison function. The latter assumes no index divisibility. The central large-exponent mass still resists the existing shifted moment estimate. Next try additional simultaneous exclusions for the four remaining 97-smooth mixed rows via joint97.py. Confirmed all eight primary operand keys in get_terms().


### 2026-12-19 00:05:01 UTC - Paired work checkpoint (20995 s elapsed, 25805 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.33 44.38 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 5576.59375 working set 34.36 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 17336 mask 8 CPU 258.65625 working set 0.21 GiB
Worker 22140 mask 8 CPU 0 working set 0 GiB

2026-12-19T00:04:59+00:00 extend 1527500000 33402 359 [] wall 2224.88 cpu 5573.08


### 2026-12-19 00:06:22 UTC - Worker exit 0 (21076 s elapsed, 25724 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint_bound.py measure 2026-12-19T00:40:00Z 50000 5000000

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.48 44.57 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 5778.46875 working set 34.44 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

103499 101 1454 1453 146466957 133928853 1381678928982548406738710 127868537491200051279423 298.72
149683 101 1350 1348 140694033 129543651 1210108360802995315580038 95070157739784907417758 331.73
205379 101 991 983 85386877 79008467 711217505511259097966016 73376483715829584951917 357.92
Total 356538923 combined 584450645


### 2026-12-19 00:08:01 UTC - Worker exit 0 (21175 s elapsed, 25625 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint97.py find 50000 5000000 2026-12-19T00:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.8 44.89 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 6029.703125 working set 34.11 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 126176 wall 88.77
Found 8054 retained 7344
[(11, 2545, 0.08303), (17, 1773, 0.08449), (23, 1698, 0.0692), (83, 1328, 0.05047)]


### 2026-12-19 00:10:56 UTC - Worker exit 0 (21350 s elapsed, 25450 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint97.py measure 50000 5000000 2026-12-19T00:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.78 44.86 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 6472.59375 working set 34.13 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

11 73 2545 2544 269393250 247681010 2384247369713627706787104 213023452317303159319241 63.67
17 73 1773 1766 191260443 174426539 1866602945641694047967967 183212488601493407860565 101.09
23 73 1698 1691 186013635 173305647 1370541418682606132709731 99742643688024532522845 139.03
83 59 1328 1321 153251019 142389327 1171037305146270684080218 84868138655247977413655 159.66
97 upper per billion 213301865


### 2026-12-19 00:12:29 UTC - Four 97-smooth rows (21443 s elapsed, 25357 s left)

Joint97 find and measure 50000 5000000 succeeded with 40092 trials, 1581 matches in the control (0.167 s GPU vs 0.918 s CPU), 126176 modular divisibilities, 8054 distinct candidates, 7344 retained and checked. 31775 passing, 19 newly excluded through 100. 0.213301865 for 97, including pure 59, and 0.569840788 combined with 0.356538923 from 13 other families. An exact text replacement did not match in tail101-results.md, corrected. Next check all six residual exponent sets up to 100 including pure 2,59 with the old bank. Use direct discovery through 4294967295 with 32-bit unsigned divisors, 64-bit products and host bounds on output counters. Use front_limit.sieve on CPU for completeness, then classify effects of missing operands. Clock and hardware guards active.


### 2026-12-19 00:13:11 UTC - Worker exit 0 (21485 s elapsed, 25315 s left)

Command and restart from last saved block with project Python on processor mask 8 — cutoff97.py find 2026-12-19T00:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.62 44.71 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 6813.578125 working set 34.28 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 306 wall 35.55
Positive divisors 306 primes 60
Remaining product bits 21124


### 2026-12-19 00:14:17 UTC - Paired work checkpoint (21551 s elapsed, 25249 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.74 44.81 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 6975.6875 working set 34.55 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 18216 mask 8 CPU 0 working set 0 GiB
Worker 22112 mask 8 CPU 49.15625 working set 0.09 GiB

2026-12-19T00:14:09+00:00 extend 1532200000 33476 359 [] wall 2774.88 cpu 6954.08


### 2026-12-19 00:15:14 UTC - Six early exponent lists (21608 s elapsed, 25192 s left)

cutoff97.py find completed at 00:13:11 UTC on mask 8. All 70 passing exponents from each first unresolved to 100 inclusive over pure 2, pure 59, 11*73^k, 17*73^k, 23*73^k, 83*59^k. GPU pilot 38 matches over 32768 divisors (0.122 s GPU vs 0.475 s CPU). 306 positive divisors, 60 primes through 4294967295. Exact CPU segmented sieve running on stripped 21124-bit product via cutoff97.py full 2026-12-19T01:40:00Z. cutoff97.py small found common factors at 11*73^23, 11*73^55, 23*73^72, 17*73^80, 17*73^96. cutoff97_terms.py plan validated two isolated seed ledgers and found 26 maximal operands for the next test, including 2105009086 and 2601338672. After 16500, append/match/check and run cutoff97_terms.py write and match on processor mask 15 with 42 GiB. If 23*73^62 still passes, then 3024268981 is a missing operand close to 3017800000. Check its priority before extending. The target H3 is unresolved.


### 2026-12-19 00:19:09 UTC - Nearer unresolved operand (21843 s elapsed, 24957 s left)

90276686 has an 8600-bit term congruent to 63 modulo 72. Directly decoded archived delta block 902 with wide3000.dll and checked against verification.csv. GCDs with A(73^5), A(23*73^4) both 1. Thus the next test for 23*73^62 really is 67*45138343=3024268981. Audited bounds for 65 more 100000-step blocks. isqrt(3024300000)=54993, using primes through 55100, maximum represented smallest factor fits uint16 and one extra prime stride in uint32. First omitted cache prime 61 has 61*500>30243. Retain earlier named libraries. adjacent101.py seed 3024 passed matching adjacent-3017 and seed a9be7159df33a3fa10b477f18645bd09b28881edeefabbf122a6ce47bc365ed5. Built wide30243.dll (SHA256 682378A3D1953B4EDDA5C3C07CF3BDA9D8BE8D6E55E746F5B34E9B57584F3295) and auditstream30243.dll (98168E771096781C90CC735A65EC3482B6249FA46DA7A50C19ECD45ADCD213CE) with the documented flags and WIDE_BLOCKS=30243. Next after 16500 do adjacent101.py recover 3024, write/match/check and replay101.py with 3024, check_ranges.py --current --prime 3024. Use 45 GiB plan.


### 2026-12-19 00:19:21 UTC - Worker exit 0 (21855 s elapsed, 24945 s left)

Command and restart from last saved block with project Python on processor mask 8 — cutoff97.py full 2026-12-19T01:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.04 45.16 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 7739.28125 working set 34.25 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Through 3905000001 185663246 primes wall 322.66
Through 4005000001 190187956 primes wall 331.01
Through 4105000001 194706813 primes wall 337.82
Through 4205000001 199222395 primes wall 347.2
Through 4294967295 203280221 primes wall 358.11


### 2026-12-19 00:21:16 UTC - Completed 32-bit control and next band (21970 s elapsed, 24830 s left)

cutoff97.py full exited successfully after all 203280221 primes through 4294967295 in 358.11 s, verifying the preceding 306 divisor incidences. Next use long97.py gpu then cpu through 42180533640 for the same 70 cases. The next inaccessible full power in the 59 row is 59^6. The earlier crossing in the other rows will be accounted for separately. Reuse the reviewed segmented sieves from long_sieve.py, matching SHA-256 per sorted prime array, hit list and independent prime count. Mask 8, 3 GiB plan, 1 GiB GPU. Prior multiplier argument did not extend to the second singleton. No support for the hope that an upper bound on A(5832799186) alone will be below the 58338-bit threshold.


### 2026-12-19 00:23:30 UTC - Paired work checkpoint (22104 s elapsed, 24696 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.5 44.27 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 115.140625 working set 0.23 GiB
Worker 11836 mask 15 CPU 8371.0625 working set 34.17 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T00:23:20+00:00 extend 1536800000 33476 360 [] wall 3326.03 cpu 8341.30


### 2026-12-19 00:24:47 UTC - Product bound for arbitrary factors (22181 s elapsed, 24619 s left)

Proved informally in reduced-product.md that A(m) times the numerator of A(d)/A(d−1) in lowest terms divides A(md) whenever d≥3, m>0, md|N and A(N) is a prime power. Strict inequality with factor 2 is essential for base 2. Iteration permits any list of factors, with repetitions. Appended unverified drafts of pure_half, reduced_product, reduced_list and twenty_progressions to Proof.lean. The previous audit still applies to the 139 earlier declarations at the previous LF digest. Verify the expanded file when the prefix job releases RAM, then inspect exact types and axioms and refresh the audit. The longer sieve pilot had agreement at both endpoints and a full batch of 685060 primes on RTX 5080 in 0.00175 s vs CPU 0.146 s. SHA checks and integer comparisons still pending for the full range.


### 2026-12-19 00:30:47 UTC - Paired work checkpoint (22541 s elapsed, 24259 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py gpu 2026-12-19T02:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.47 44.23 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 505.46875 working set 0.24 GiB
Worker 11836 mask 15 CPU 9473.859375 working set 34.2 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

520 13019119615 382110770 [5115833777, 6493999367] seconds 549.16


### 2026-12-19 00:32:42 UTC - Paired work checkpoint (22656 s elapsed, 24144 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.6 44.37 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 608.03125 working set 0.24 GiB
Worker 11836 mask 15 CPU 9758.828125 working set 33.11 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T00:32:30+00:00 extend 1541300000 33476 359 [] wall 3875.83 cpu 9732.66


### 2026-12-19 00:39:59 UTC - Paired work checkpoint (23093 s elapsed, 23707 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py gpu 2026-12-19T02:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.05 43.86 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 1001.28125 working set 0.24 GiB
Worker 11836 mask 15 CPU 10859.921875 working set 31.49 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

1040 21743271935 752296580 [5115833777, 6493999367, 16121061317, 20908478287] seconds 1107.76


### 2026-12-19 00:41:56 UTC - Paired work checkpoint (23210 s elapsed, 23590 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.2 44.03 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 1107.0625 working set 0.24 GiB
Worker 11836 mask 15 CPU 11147.9375 working set 31.35 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T00:41:45+00:00 extend 1545800000 33476 361 [] wall 4430.23 cpu 11113.03


### 2026-12-19 00:49:16 UTC - Paired work checkpoint (23650 s elapsed, 23150 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py gpu 2026-12-19T02:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.04 44.73 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 1499.8125 working set 0.25 GiB
Worker 11836 mask 15 CPU 12266.359375 working set 30.66 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

1520 29796335615 1088283292 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 1626.33


### 2026-12-19 00:51:10 UTC - Paired work checkpoint (23764 s elapsed, 23036 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.71 44.42 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 1597.59375 working set 0.25 GiB
Worker 11836 mask 15 CPU 12551.8125 working set 30.97 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T00:50:52+00:00 extend 1550300000 33476 191 [[39373, 2, 24]] wall 4977.48 cpu 12511.22


### 2026-12-19 00:58:29 UTC - Paired work checkpoint (24203 s elapsed, 22597 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py gpu 2026-12-19T02:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.72 45.44 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 1991.65625 working set 0.25 GiB
Worker 11836 mask 15 CPU 13659.265625 working set 30.67 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2040 38520487935 1448025605 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2182.15


### 2026-12-19 01:00:22 UTC - Paired work checkpoint (24316 s elapsed, 22484 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.66 44.38 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 5200 mask 8 CPU 0 working set 0 GiB
Worker 11068 mask 8 CPU 2096.46875 working set 0.25 GiB
Worker 11836 mask 15 CPU 13950.625 working set 30.98 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T01:00:15+00:00 extend 1554900000 33476 364 [] wall 5540.79 cpu 13938.64


### 2026-12-19 01:01:50 UTC - Worker exit 0 (24404 s elapsed, 22396 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py gpu 2026-12-19T02:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.88 44.93 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 14170.125 working set 30.99 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2160 40533753855 1530534026 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2312.04
2200 41204842495 1557996029 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2356.59
2240 41875931135 1585445809 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2399.33
Sieve gpu segments 2259 primes 1597899322 factors [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319]
All predecessor divisors >1 339


### 2026-12-19 01:03:22 UTC - Two-band cutoff and first positive witnesses (24496 s elapsed, 22304 s left)

long97.py gpu finished all 2259 segments at 01:01:50 UTC. 1597899322 primes from 2^32 through 59^6−1; found 5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319. Including the earlier band gives 339 nontrivial predecessor divisors counted with cases. long97.py cpu 2026-12-19T03:25:00Z now compares every segment. check_cutoff97.py pilot confirmed the first five positive thresholds using indexed operands through 50 million. One earlier than the initial test is 5946184 with d=389017 for 17*73^80. Added cutoff97-index.json. Expanded cutoff97_terms.py plan from 26 maximal to 62 earlier operands so smaller positive thresholds can be found too. Again authenticated the two saved seeds. No conclusion on actual jumps at survivors.


### 2026-12-19 01:09:39 UTC - Paired work checkpoint (24873 s elapsed, 21927 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.45 44.49 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 6
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 15343.953125 working set 30.86 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 425.140625 working set 0.1 GiB

2026-12-19T01:09:28+00:00 extend 1559300000 33476 362 [] wall 6093.92 cpu 15320.61


### 2026-12-19 01:11:19 UTC - Paired work checkpoint (24973 s elapsed, 21827 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py cpu 2026-12-19T03:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.55 44.61 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 15584.890625 working set 31.19 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 516.390625 working set 0.11 GiB

480 12348030975 353262692 [5115833777, 6493999367] seconds 531.69


### 2026-12-19 01:18:50 UTC - Paired work checkpoint (25424 s elapsed, 21376 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.88 44.97 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 16719.828125 working set 30.85 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 927.515625 working set 0.1 GiB

2026-12-19T01:18:38+00:00 extend 1563700000 33476 363 [] wall 6643.51 cpu 16691.69


### 2026-12-19 01:20:31 UTC - Paired work checkpoint (25525 s elapsed, 21275 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py cpu 2026-12-19T03:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.53 45.63 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 16972.78125 working set 30.24 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 1018.1875 working set 0.1 GiB

960 20401094655 695830227 [5115833777, 6493999367, 16121061317] seconds 1080.18


### 2026-12-19 01:28:07 UTC - Paired work checkpoint (25981 s elapsed, 20819 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.47 45.59 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 6
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 18114.703125 working set 30.27 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 1436.34375 working set 0.11 GiB

2026-12-19T01:27:54+00:00 extend 1568100000 33476 363 [] wall 7199.97 cpu 18093.62


### 2026-12-19 01:29:43 UTC - Paired work checkpoint (26077 s elapsed, 20723 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py cpu 2026-12-19T03:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.91 44.03 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 18364.453125 working set 31.84 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 1519.9375 working set 0.11 GiB

1480 29125246975 1060446257 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 1661.68


### 2026-12-19 01:37:20 UTC - Paired work checkpoint (26534 s elapsed, 20266 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.17 45.2 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 19495.921875 working set 30.72 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 1939.71875 working set 0.11 GiB

2026-12-19T01:37:07+00:00 extend 1572500000 33476 366 [] wall 7752.98 cpu 19474.30


### 2026-12-19 01:38:55 UTC - Paired work checkpoint (26629 s elapsed, 20171 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py cpu 2026-12-19T03:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.61 44.65 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9336 mask 8 CPU 0 working set 0 GiB
Worker 11836 mask 15 CPU 19742.015625 working set 31.29 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13476 mask 8 CPU 2024.96875 working set 0.11 GiB

1960 37178310655 1392919381 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2209.9


### 2026-12-19 01:44:41 UTC - Worker exit 0 (26975 s elapsed, 19825 s left)

Command and restart from last saved block with project Python on processor mask 8 — long97.py cpu 2026-12-19T03:25:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.66 44.75 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 20615.796875 working set 31.32 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2240 41875931135 1585445809 [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319] seconds 2531.6
Sieve cpu segments 2259 primes 1597899322 factors [5115833777, 6493999367, 16121061317, 20908478287, 22517996983, 23840323319]
All predecessor divisors >1 339


### 2026-12-19 01:45:21 UTC - Long independent sieve check (27015 s elapsed, 19785 s left)

CPU-only replay matched every one of the 2259 segments including sorted prime SHA-256, counts and factors, with controls on the full prime count. long97-primes.json records six primes and the ledger digest. Discovered the older tail_front.py allocated for only 65536 outputs. Changed the shared CUDA capacity to default to 65536, defining 131072 explicitly only for the new runner. No run with the old caller during the mismatch. tail_front.py early 2026-12-19T01:55:00Z passed both controls and reproduced 526 divisibilities on 191 cases. Now repeat the four new discovery checks against the fixed CSV files with the capacity chosen at compile time. Continuation currently beyond 15762 blocks, no change in H3 status.


### 2026-12-19 01:45:29 UTC - Worker exit 0 (27023 s elapsed, 19777 s left)

Command and restart from last saved block with project Python on processor mask 8 — mixed_tail.py 20000 1000000 2026-12-19T02:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.21 45.33 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 20736.046875 working set 30.76 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 70786 wall 8.35
Found 4836 retained 4668
[(3, 693, 0.0546), (11, 362, 0.04723), (23, 345, 0.03075), (43, 281, 0.02953), (59, 329, 0.03115), (407, 249, 0.02618), (667, 267, 0.03015), (1067, 300, 0.03443), (10201, 391, 0.05432), (24679, 398, 0.0336), (103499, 420, 0.03883), (149683, 366, 0.03961), (205379, 267, 0.03232)]


### 2026-12-19 01:46:31 UTC - Paired work checkpoint (27085 s elapsed, 19715 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.74 44.59 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.57
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 20895.828125 working set 31 GiB
Worker 12136 mask 8 CPU 14.796875 working set 0.24 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13116 mask 8 CPU 0.015625 working set 0 GiB

2026-12-19T01:46:29+00:00 extend 1577100000 33476 365 [] wall 8314.56 cpu 20892.08


### 2026-12-19 01:48:49 UTC - Worker exit 0 (27223 s elapsed, 19577 s left)

Command and restart from last saved block with project Python on processor mask 8 — mixed_tail.py 50000 5000000 2026-12-19T02:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.46 44.58 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 21240.671875 working set 31.64 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 198149 wall 183.74
Found 17619 retained 16838
[(3, 2490, 0.07926), (11, 1278, 0.06945), (23, 1374, 0.04906), (43, 976, 0.04296), (59, 1212, 0.04898), (407, 953, 0.04112), (667, 929, 0.04443), (1067, 1064, 0.04918), (10201, 1353, 0.07693), (24679, 1429, 0.05058), (103499, 1447, 0.05613), (149683, 1344, 0.05556), (205379, 989, 0.05315)]


### 2026-12-19 01:50:21 UTC - Worker exit 0 (27315 s elapsed, 19485 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint97.py find 50000 5000000 2026-12-19T02:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.53 43.66 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 21474.515625 working set 32.44 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 126176 wall 84.46
Found 8054 retained 7344
[(11, 2545, 0.08303), (17, 1773, 0.08449), (23, 1698, 0.0692), (83, 1328, 0.05047)]


### 2026-12-19 01:50:59 UTC - Worker exit 0 (27353 s elapsed, 19447 s left)

Command and restart from last saved block with project Python on processor mask 8 — cutoff97.py find 2026-12-19T02:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.3 44.43 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 21575.515625 working set 31.68 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

Divisibilities 306 wall 34.26
Positive divisors 306 primes 60
Remaining product bits 21124


### 2026-12-19 01:51:04 UTC - Separate CRT audit (27358 s elapsed, 19442 s left)

The four discovery reruns completed. Next run audit_joint.py full 2026-12-19T03:45:00Z to assemble all seventeen mixed rows from archived witnesses, recheck modular powers, and compare both operands through 50M in one block pass, using the existing extra numerical operands above that. Count old prime-power conditions from the higher digits in check_lift.py, with new directed arithmetic at 10^31. Reverse core indices and use lcm(t,h,M) for pair costs. This challenges the earlier summation at both 97 and 101, retaining shared numerical premises. CPU 8 in shared mask, 5 GiB plan.


### 2026-12-19 01:55:43 UTC - Paired work checkpoint (27637 s elapsed, 19163 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.44 44.55 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 22290.5625 working set 30.86 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB
Worker 13076 mask 8 CPU 250.390625 working set 0.25 GiB
Worker 19360 mask 8 CPU 0 working set 0 GiB

2026-12-19T01:55:32+00:00 extend 1581700000 33476 367 [] wall 8857.84 cpu 22263.58


### 2026-12-19 01:59:12 UTC - Worker exit 0 (27846 s elapsed, 18954 s left)

Command and restart from last saved block with project Python on processor mask 8 — audit_joint.py full 2026-12-19T03:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.04 45.19 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 22826.1875 working set 31.25 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

103499 101 133928853 414.35
149683 101 129543651 439.38
205379 101 79008467 455.91
10201 59 135854320 482.71
97 and additional 101 per billion 213301865 356538923


### 2026-12-19 01:59:56 UTC - All seventeen period counts rechecked (27890 s elapsed, 18910 s left)

audit_joint.py full matched all 243884 classes on the two lists in 482.71 s. Rechecked 80866 distinct operands including 40 large values and the rest in 456 hash-checked blocks. Agreement to nine decimal places for every row and both aggregates with new rounding, ordering and pair-cost code. long97.py check passed all 2259 segment comparisons and 339 divisors. The independent 97-smooth cap is 0.213301865 and 13-row coefficient 0.356538923. Added checks and future commands to reproduce.md. Priority now to finish the paired continuation through 16500 without concurrent heavy memory pressure. At 01:59:18 UTC the ledger had 15835 complete blocks. After this job run continuation.py append/match/check 16500, audit the overlap, verify Lean and reconstruct the further terms as in resume.md.


### 2026-12-19 02:04:59 UTC - Paired work checkpoint (28193 s elapsed, 18607 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.15 45.31 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.8
LoadPercent : 15
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 23706.875 working set 31.18 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:04:47+00:00 extend 1586500000 33521 363 [] wall 9412.98 cpu 23678.47


### 2026-12-19 02:14:12 UTC - Paired work checkpoint (28746 s elapsed, 18054 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.15 44.57 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 25130.046875 working set 31.67 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:14:02+00:00 extend 1591600000 33769 363 [] wall 9967.38 cpu 25096.97


### 2026-12-19 02:23:28 UTC - Paired work checkpoint (29302 s elapsed, 17498 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.25 44.69 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 26553.375 working set 31.68 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:23:12+00:00 extend 1596600000 33891 367 [] wall 10517.60 cpu 26509.77


### 2026-12-19 02:32:41 UTC - Paired work checkpoint (29855 s elapsed, 16945 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 22.36 45.81 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 27973.75 working set 30.58 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:32:30+00:00 extend 1601700000 34003 367 [] wall 11076.12 cpu 27956.77


### 2026-12-19 02:41:59 UTC - Paired work checkpoint (30413 s elapsed, 16387 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.6 45.07 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 29413.25 working set 31.38 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:41:44+00:00 extend 1606700000 34035 366 [] wall 11629.20 cpu 29377.27


### 2026-12-19 02:51:11 UTC - Paired work checkpoint (30965 s elapsed, 15835 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.45 44.95 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 30814.625 working set 31.66 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T02:51:08+00:00 extend 1611800000 34080 368 [] wall 12193.34 cpu 30805.78


### 2026-12-19 03:00:30 UTC - Paired work checkpoint (31524 s elapsed, 15276 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.42 43.9 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 32263.625 working set 32.61 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:00:21+00:00 extend 1616800000 34080 367 [] wall 12746.37 cpu 32230.16


### 2026-12-19 03:09:44 UTC - Paired work checkpoint (32078 s elapsed, 14722 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.05 44.59 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 33700.21875 working set 31.96 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:09:35+00:00 extend 1621800000 34080 369 [] wall 13300.46 cpu 33668.53


### 2026-12-19 03:19:01 UTC - Paired work checkpoint (32635 s elapsed, 14165 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.4 44.95 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 35135.328125 working set 31.64 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:18:49+00:00 extend 1626800000 34080 370 [] wall 13855.12 cpu 35101.81


### 2026-12-19 03:28:13 UTC - Paired work checkpoint (33187 s elapsed, 13613 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.96 44.53 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 36559.171875 working set 32.09 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:28:00+00:00 extend 1631800000 34080 370 [] wall 14405.82 cpu 36517.70


### 2026-12-19 03:37:29 UTC - Paired work checkpoint (33743 s elapsed, 13057 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.84 45.45 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 37997.234375 working set 31.18 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:37:18+00:00 extend 1636800000 34080 364 [] wall 14963.23 cpu 37963.05


### 2026-12-19 03:46:43 UTC - Paired work checkpoint (34297 s elapsed, 12503 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.72 44.36 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 39424.109375 working set 32.31 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:46:35+00:00 extend 1641800000 34106 191 [[40519, 2, 198]] wall 15521.03 cpu 39396.75


### 2026-12-19 03:56:00 UTC - Paired work checkpoint (34854 s elapsed, 11946 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.07 44.7 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.94
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 11836 mask 15 CPU 40866.78125 working set 31.97 GiB
Worker 13032 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T03:55:49+00:00 extend 1646800000 34106 369 [] wall 16074.30 cpu 40827.80


### 2026-12-19 04:01:46 UTC - Worker exit 0 (35200 s elapsed, 11600 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 16500 2026-12-19T04:50:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.16 54.02 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T04:01:13+00:00 extend 1649700000 34125 369 [] wall 16398.30 cpu 41674.50
2026-12-19T04:01:23+00:00 extend 1649800000 34125 371 [] wall 16408.53 cpu 41695.41
2026-12-19T04:01:32+00:00 extend 1649900000 34125 365 [] wall 16417.95 cpu 41712.56
2026-12-19T04:01:42+00:00 extend 1650000000 34125 364 [] wall 16427.33 cpu 41721.94
Done 1650000000 wall 16427.36 cpu 41721.97


### 2026-12-19 04:02:14 UTC - Prefix 16500 complete (35228 s elapsed, 11572 s left)

The paired continuation completed 1411 more blocks at 04:01:42 UTC. continuation.py append, match, check 16500, archive_summary.py 16500, extended_bounds.py 16500 and check_ranges.py --current --prime 3017 passed. Cumulative 1568190730 composites, 81809269 primes, 4257 prime squares, 3322 settled bases. Ordered SHA-256 dc18bf58a2a3fd41c433db0ff102bc4fcd1c6d0c76875e9dd36fd8651899332e. Overlap of 19 blocks with outer-records matched. Union 2020700000 steps and 1921770065 composite indices, 229380143 new thus far. Gap upper case 5q requires j≥12156, t≥12169. Verifying Lean before further heavy work.


### 2026-12-19 04:05:02 UTC - First new Lean build rejected (35396 s elapsed, 11404 s left)

Verify dec19-0402 exit 1. In reduced_product the rewrite hi also changed the first gcd argument, causing three type and rewrite failures. The first output had sorryAx in that proof and reduced_list, rejected. Used transitivity to keep the gcd arguments intact until the final rewrite. Rerun Verify oeis-a211384 -PlannedGiB 22.


### 2026-12-19 04:06:36 UTC - 143 exact Lean statements audited (35490 s elapsed, 11310 s left)

Verify oeis-a211384 -PlannedGiB 22 exit 0, dec19-0405.txt without warnings on Lean and Mathlib 4.36.0. Confirmed exact printed statements for pure_half (d≥3), reduced_product (md|N and A(N) a prime power, gcd on d,d−1), reduced_list (positive m, each factor ≥3) and twenty_progressions (both large divisibilities as assumptions, j arbitrary). All 20 quadruples matched witnesses14243.csv. Each extra axiom report contains only propext, Classical.choice, Quot.sound. Earlier 139 exact statements unchanged. Updated lean-audit.md LF SHA-256 ff3e3119e5db0bfb3997d7a14c51cfb88f2ec7b34d443cfed17228c3139dab6a. H3 unresolved. Next run adjacent101.py recover 3024 2026-12-19T05:10:00Z from block 30178 in shared 15, 45 GiB plan.


### 2026-12-19 04:16:05 UTC - Paired work checkpoint (36059 s elapsed, 10741 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3024 2026-12-19T05:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.3 38.67 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 5
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 6468 mask 15 CPU 0 working set 0 GiB
Worker 16724 mask 15 CPU 1360.734375 working set 40.68 GiB

2026-12-19T04:15:54+00:00 30204 45258 45258 meet 3020400001 wall 554.75 cpu 1326.08


### 2026-12-19 04:25:17 UTC - Paired work checkpoint (36611 s elapsed, 10189 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3024 2026-12-19T05:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 13.29 38.67 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 6468 mask 15 CPU 0 working set 0 GiB
Worker 16724 mask 15 CPU 2799.15625 working set 40.67 GiB

2026-12-19T04:25:10+00:00 30236 45258 45258 meet 3023600001 wall 1110.97 cpu 2777.05


### 2026-12-19 04:27:14 UTC - Worker exit 0 (36728 s elapsed, 10072 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 3024 2026-12-19T05:10:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.03 53.97 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T04:26:01+00:00 30239 45258 45258 meet 3023900001 wall 1161.67 cpu 2919.42
2026-12-19T04:26:39+00:00 30240 45258 45258 meet 3024000001 wall 1199.51 cpu 2975.66
2026-12-19T04:26:55+00:00 30241 45258 45258 meet 3024100001 wall 1216.22 cpu 3015.98
2026-12-19T04:27:10+00:00 30242 45258 45258 meet 3024200001 wall 1230.62 cpu 3042.36
Complete 30243 wall 1230.62 cpu 3042.36


### 2026-12-19 04:27:45 UTC - Positive witness at 3024268981 (36759 s elapsed, 10041 s left)

Recovery completed through 3024300000. An earlier ledger query was premature during initialization. adjacent101.py write, match, check 3024 succeeded, with 6202285 composites and all 65 blocks including the first read from a common seed. check_ranges.py --current --prime 3024 matched 377200000 distinct later steps, 359781620 composites. At e=67*45138343 the 45258-bit term is 32 mod 72, gcd 8 with A(23*73^4) and 1 with A(73^5). Already gcd 4 with A(1679). Exact period 496521762, 23*73^62=1 mod e, 73^t=1 mod e and lowering t by each prime divisor 2,3,11,2539,2963 fails. This gives a new infinite progression. Replaying latest block using Python. Next recover the 62 remaining operands.


### 2026-12-19 04:30:08 UTC - Worker exit 0 (36902 s elapsed, 9898 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T04:50:00Z 3024

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.07 54.01 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 3024269999 wall 126.83 cpu 151.08
Through 3024279999 wall 135.73 cpu 159.98
Through 3024289999 wall 144.68 cpu 168.91
Through 3024299999 wall 153.67 cpu 177.78
Done 3024300000 4620 primes 4 selected terms wall 153.90 cpu 178.00


### 2026-12-19 04:30:15 UTC - Large predecessor replay (36909 s elapsed, 9891 s left)

replay101.py 2026-12-19T04:50:00Z 3024 matched every step digest, prior seed, minimum gap, four selected terms and 4620 primes in 153.9 s. Literal recurrence through 1679 gave 284428312960772 matching the stored value. Added the exact small premise and period to check_cutoff97.py, and described the test in bridges.md. Running cutoff97_terms.py write 2026-12-19T05:55:00Z against the 62 individual archived operands, no simultaneous heavy workers.


### 2026-12-19 04:39:37 UTC - Paired work checkpoint (37471 s elapsed, 9329 s left)

Command and restart from last saved block with project Python on processor mask 15 — cutoff97_terms.py write 2026-12-19T05:55:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 25.52 50.91 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 4736 mask 15 CPU 0 working set 0 GiB
Worker 23316 mask 15 CPU 733.421875 working set 28.5 GiB

Matched 336262034 5c42fa41478cafa17b0b82c0fc28331a2a15136326292eca6a893dddb271226b 558.58


### 2026-12-19 04:40:22 UTC - Worker exit 0 (37516 s elapsed, 9284 s left)

Command and restart from last saved block with project Python on processor mask 15 — cutoff97_terms.py write 2026-12-19T05:55:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54 53.94 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

381978, 383)]), (11, 73, 62, [(312380651, 342339362, 2), (312380651, 1198187767, 16)]), (23, 73, 72, [(653159543, 7858442, 2461232), (2073071593, 7858442, 199)]), (23, 73, 73, [(653159543, 1515742078, 2380), (2073071593, 1515742078, 35)]), (17, 73, 80, [(482770097, 713333072, 1075), (482770097, 987066544, 5), (2073071593, 713333072, 5), (2073071593, 987066544, 5)]), (17, 73, 84, [(482770097, 1078941008, 365), (2073071593, 1078941008, 5)]), (11, 73, 91, [(312380651, 1090759718, 2)]), (17, 73, 96, [(482770097, 35581712, 101), (2073071593, 35581712, 101)]), (11, 73, 98, [(312380651, 1549869818, 79184), (2073071593, 1549869818, 4949)])]
Missing first or cap+1 [(1833439859, 1), (1850633683, 1), (2348595131, 1), (2514653074, 1), (3024268981, 1), (3209158922, 1), (3863418497, 1), (4294967296, 46)]
All needed 11 [1833439859, 1850633683, 2348595131, 2514653074, 2515865158, 2661218842, 3024268981, 3209158922, 3666879718, 3701267366, 3863418497]


### 2026-12-19 04:41:21 UTC - First 18 exact thresholds (37575 s elapsed, 9225 s left)

cutoff97_terms.py write matched 62 requested terms in 10 minutes, including the saved separated ranges for 2105009086 and 2601338672. check_cutoff97.py write tested 2739 pairs and found 18 exact positive thresholds, including 23*73^62. A fresh match is running. For 59^43 both remaining divisors 2514653074 and 2515865158 are twice primes just beyond the last block for 2510. Their half terms are 1 mod 72 and coprime to A(59^5). Recover 44 + 12 blocks from the existing endpoint. Tested adjacent101.py seed 2514 (signature f2445e61d7640ea1d745ff131489e1677fa22931439027f62288146ad2556cdd). After both, run check_ranges.py --current --prime all. check_cutoff97.py extend will validate the historical pre-extension file and update the affected row. Allow a Python replay of both final blocks.


### 2026-12-19 04:49:54 UTC - Paired work checkpoint (38088 s elapsed, 8712 s left)

Command and restart from last saved block with project Python on processor mask 15 — cutoff97_terms.py match 2026-12-19T05:15:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 24.82 50.19 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9104 mask 15 CPU 731.46875 working set 29.18 GiB
Worker 21700 mask 15 CPU 0.015625 working set 0 GiB

Matched 336262034 5c42fa41478cafa17b0b82c0fc28331a2a15136326292eca6a893dddb271226b 556.33


### 2026-12-19 04:50:42 UTC - Worker exit 0 (38136 s elapsed, 8664 s left)

Command and restart from last saved block with project Python on processor mask 15 — cutoff97_terms.py match 2026-12-19T05:15:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.07 54 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.22
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

381978, 383)]), (11, 73, 62, [(312380651, 342339362, 2), (312380651, 1198187767, 16)]), (23, 73, 72, [(653159543, 7858442, 2461232), (2073071593, 7858442, 199)]), (23, 73, 73, [(653159543, 1515742078, 2380), (2073071593, 1515742078, 35)]), (17, 73, 80, [(482770097, 713333072, 1075), (482770097, 987066544, 5), (2073071593, 713333072, 5), (2073071593, 987066544, 5)]), (17, 73, 84, [(482770097, 1078941008, 365), (2073071593, 1078941008, 5)]), (11, 73, 91, [(312380651, 1090759718, 2)]), (17, 73, 96, [(482770097, 35581712, 101), (2073071593, 35581712, 101)]), (11, 73, 98, [(312380651, 1549869818, 79184), (2073071593, 1549869818, 4949)])]
Missing first or cap+1 [(1833439859, 1), (1850633683, 1), (2348595131, 1), (2514653074, 1), (3024268981, 1), (3209158922, 1), (3863418497, 1), (4294967296, 46)]
All needed 11 [1833439859, 1850633683, 2348595131, 2514653074, 2515865158, 2661218842, 3024268981, 3209158922, 3666879718, 3701267366, 3863418497]


### 2026-12-19 04:50:55 UTC - Repeated recovery and next experiment (38149 s elapsed, 8651 s left)

cutoff97_terms.py match exited 0, reproducing all 62 upper operands. Continue adjacent101.py recover 2514 2026-12-19T05:30:00Z with the known 2510 seed, then audit first 44 blocks and test 2515. The earlier script's list of missing values intentionally omits 3024268981 until check_cutoff97.py merges the separate ledger.


### 2026-12-19 05:00:12 UTC - Paired work checkpoint (38706 s elapsed, 8094 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2514 2026-12-19T05:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 15.74 41.2 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9560 mask 15 CPU 1364.96875 working set 37.99 GiB
Worker 20020 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T04:59:53+00:00 25133 41638 41638 meet 2513300001 wall 546.94 cpu 1319.25


### 2026-12-19 05:03:23 UTC - Worker exit 0 (38897 s elapsed, 7903 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2514 2026-12-19T05:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.84 53.82 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T05:02:31+00:00 25143 41638 41638 meet 2514300001 wall 705.63 cpu 1719.42
2026-12-19T05:02:48+00:00 25144 41638 41638 meet 2514400001 wall 722.13 cpu 1751.36
2026-12-19T05:03:03+00:00 25145 41638 41638 meet 2514500001 wall 737.14 cpu 1804.17
2026-12-19T05:03:19+00:00 25146 41638 41638 meet 2514600001 wall 753.50 cpu 1832.97
Complete 25147 wall 753.50 cpu 1832.97


### 2026-12-19 05:03:42 UTC - First larger predecessor for the pure power (38916 s elapsed, 7884 s left)

adjacent101.py write, match and check 2514 all succeeded. 4196444 composites in 44 complete blocks. A(2514653074) has 41638 bits, residue 48 mod 72, gcd with A(59^5) is 1. This test does not exclude 59^43. Running adjacent101.py recover 2515 2026-12-19T05:33:00Z with 45 GiB plan and then comparing all records and both target-block replays.


### 2026-12-19 05:07:40 UTC - Worker exit 0 (39154 s elapsed, 7646 s left)

Command and restart from last saved block with project Python on processor mask 15 — adjacent101.py recover 2515 2026-12-19T05:33:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.84 53.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T05:06:53+00:00 25155 41638 41638 meet 2515500001 wall 196.20 cpu 445.81
2026-12-19T05:07:06+00:00 25156 41638 41638 meet 2515600001 wall 209.70 cpu 472.84
2026-12-19T05:07:23+00:00 25157 41638 41638 meet 2515700001 wall 226.13 cpu 530.38
2026-12-19T05:07:36+00:00 25158 41638 41638 meet 2515800001 wall 239.68 cpu 554.38
Complete 25159 wall 239.69 cpu 554.38


### 2026-12-19 05:08:43 UTC - Period 43 found for pure 59 (39217 s elapsed, 7583 s left)

The new 12 blocks added 1144594 composite indices. adjacent101.py write, match, check 2515 passed. The second term is 21 mod 72 and shares factor 17 with A(59)=3757. This excludes every 59^(43j), j≥1. A parenthesis edit in check_ranges.py caused a syntax error during the first combined audit. Fixed the script and repeated it, 382800000 later steps with 365122658 composites at 16500, including 154570772 from 2862300001 to 3024300000. check_cutoff97.py extend then write/check/table verified 19 exact thresholds and 51 open among 70 with 2749 comparisons. Running serial Python integer replays for 2514 and 2515 mask 7. Recount pure periods with period43.py, then update the linear coefficient and verify the new implication in Lean.


### 2026-12-19 05:10:32 UTC - Worker exit 0 (39326 s elapsed, 7474 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T05:36:00Z 2514

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.66 53.63 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 13032 mask 8 CPU 0 working set 0 GiB
Worker 19604 mask 8 CPU 56.5625 working set 0.17 GiB

Through 2514669999 wall 109.07 cpu 128.45
Through 2514679999 wall 116.69 cpu 136.05
Through 2514689999 wall 124.34 cpu 143.67
Through 2514699999 wall 131.99 cpu 151.30
Done 2514700000 4608 primes 4 selected terms wall 132.20 cpu 151.52


### 2026-12-19 05:11:40 UTC - Worker exit 0 (39394 s elapsed, 7406 s left)

Command and restart from last saved block with project Python on processor mask 8 — joint97.py updated 50000 5000000 2026-12-19T05:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 25.69 51.13 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 10916 mask 7 CPU 93.890625 working set 27.97 GiB
Worker 20640 mask 7 CPU 0 working set 0 GiB

11 73 2551 2550 269393250 247680731 2384281133996773827816935 213029266889525309461440 47.52
17 73 1778 1771 191260443 174425893 1866687777353900380469319 183232725627881089872865 76.08
23 73 1704 1697 186013635 173304449 1370683071247291495469356 99764485878909109282939 103.34
83 59 1329 1322 153251019 142389319 1171038255238000024196868 84868238910170998267833 120.49
97 upper per billion 212737751


### 2026-12-19 05:12:55 UTC - Worker exit 0 (39469 s elapsed, 7331 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T05:36:00Z 2515

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.84 53.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 2515869999 wall 115.15 cpu 141.48
Through 2515879999 wall 122.78 cpu 149.09
Through 2515889999 wall 130.42 cpu 156.72
Through 2515899999 wall 138.06 cpu 164.36
Done 2515900000 4606 primes 4 selected terms wall 138.27 cpu 164.58


### 2026-12-19 05:13:00 UTC - All five target replays passed (39474 s elapsed, 7326 s left)

The two remaining Python replays at 2514 and 2515 passed, matching digests, selected terms and minimum gaps. period43.py two counts agree on 0.159194131 with period 43. joint97.py updated 50000 5000000 gives 0.212737751 for 97 after 18 further classes and period 43. Combined 0.569276674. A separate audit is queued. Added two Lean statements for 59^(43j) and 23*73^(62+496521762j), for verification before restarting the paired prefix.


### 2026-12-19 05:15:01 UTC - Audited recurrences for periods 43 and 496521762 (39595 s elapsed, 7205 s left)

Verify oeis-a211384 -PlannedGiB 22 dec19-0513.txt exit 0 and no warnings. Exact statement period_forty_three for positive k divisible by 43 uses only the term premise 17 divides A(2515865158). Exact twenty_three_progression requires both term divisibilities by 4. No assumptions on the modular powers. Axiom reports only propext, Classical.choice, Quot.sound. 145 statements and LF source af59e5eedc42c81d00995c1cc2314cebd8466a138076e459dbd8eb6016d71730 in lean-audit.md. Starting next 18000 cap from 16500 with a 07:01:00 UTC time stop. Use last complete block for summaries and reserve through 07:15:06 for final checks. Check an independent count via audit_joint.py updated alongside continuation.


### 2026-12-19 05:17:44 UTC - Worker exit 0 (39758 s elapsed, 7042 s left)

Command and restart from last saved block with project Python on processor mask 8 — audit_joint.py updated 2026-12-19T05:45:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.42 44.57 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 14708 mask 15 CPU 334.4375 working set 34.31 GiB
Worker 18876 mask 15 CPU 0.015625 working set 0 GiB

11 73 247680731 61.52
17 73 174425893 91.59
23 73 173304449 126.89
83 59 142389319 149.28
Updated 97 per billion 212737751


### 2026-12-19 05:19:00 UTC - Independent count and rational growth checks (39834 s elapsed, 6966 s left)

audit_joint.py updated succeeded with 57159 mixed records and 40921 distinct operands, 454 blocks and 19 larger inputs. Upper fractions per billion 247680731,174425893,173304449,142389319. Updated cap 212737751 per billion, combined 569276674. Locked both old and new expected totals in the checker and the shared pure bound in period43.py. Wrote the cutoff results and paired witness details, revised the summary and reproduction commands. CSV grouping confirms 51 unresolved, 46 through 4294967295 and 18 through 42180533640. Project Python upper_growth.py cost checks 993340,967508,888651 per million and upper_prefix.py 15000 passed. audit_types.py dec19-0513.txt again matched all 145 types and reports. Continuation remains active, target UTC pause 07:01. Next explore implications of the forced overlap among proper divisors in the growth bound and repeated prime-power predecessors.


### 2026-12-19 05:21:48 UTC - Fixed-base unrestricted cofactor estimate, proposed recursion (40002 s elapsed, 6798 s left)

A joint distribution issue at small primes was left open by the 2026-12-17 18:13 and 2026-12-18 14:59 reciprocal-sum arguments. Direct use of extra valuation overlaps in (4) of upper-growth.md stalled because the anchor contains potentially all the required pair overlaps. Instead pursue the mixed-jump reciprocal bound. Search of campaign notes identified jump-mass.md (4)-(7), ranked-cofactors.md, fixed-cofactor.md and growing-cutoff.md. New plan for normal prime sets S (p does not divide q-1 in S) with H=log(2+loglog X). Condition the largest prime modulo all primes through H^12 and use a collision estimate from simultaneous divisibilities for up to H intermediate primes, then recurse on compatible small parts. For a matching obstruction without minimality, impose -1 on newly added primes at all preceding primes, and force an even number of new factors in a mixed jump. Public searches for A211384 prime-power jumps and reciprocal sums of normal sets produced no direct result on this weighted integer count. Rechecked https://ford126.web.illinois.edu/sieve2023.pdf Theorems 3.3(ii) and 3.4 on 2026-12-19 UTC for a lower sieve and prime counts on progressions. No claim of priority. Next write and self-review both estimates.


### 2026-12-19 05:25:56 UTC - Paired work checkpoint (40250 s elapsed, 6550 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.83 44.8 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 14708 mask 15 CPU 1608.40625 working set 34.08 GiB
Worker 18876 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T05:25:52+00:00 extend 1655200000 34170 367 [] wall 646.86 cpu 1600.25


### 2026-12-19 05:26:15 UTC - Recursive fixed-base bound and sparse relaxed construction (40269 s elapsed, 6531 s left)

New informal proofs recursive-mass.md and recursive-example.md. For h0=H=log(2+loglog X) and h(j+1)=logloglog h(j), the sum of 1/n over jumps to powers of a single prime has upper bound O_d(h0...hd log hd) for every fixed d, uniformly in the prime. Key is M(X) ≪ H M(H^12) using restrictions on the small factor, a moment conditioned on q modulo the primorial through H^12, and the k-subset collision estimate for primes up to L^30. Larger primes use the 2026-12-17 collision bound in jump-mass.md. Self-review separated small pairs from the k-subset assertion, checked the progression modulus and the condition that b is a unit. No Lean claim for the asymptotics.

For any prescribed prime r≥5 a single relaxed extension after any prefix achieves Ω_d(h0...hd) in mixed jumps on a subsequence, all d fixed. It suffices to change the least multiple on a set of upper Banach density zero, by increasing the running modulus one integer per batch, lifting only active marks, and protecting exactly divisors of marked predecessors. Checked the dimension-two sieve level, the effect of growing Q, same-stage divisors and selection probabilities, odd total exponent in m, prefix consistency and the tail density argument. This includes r=7, and shows the ranked bound O(H) for bounded numbers of prime factors cannot be extended by these hypotheses alone. No example for the true recurrence. Added cross-references and the next question about exponent control. Last observed ledger 16543. Continue through the scheduled stop and verify the table and exact endpoint.


### 2026-12-19 05:28:45 UTC - Finite sieve on a progression, draft (40419 s elapsed, 6381 s left)

Added progression_missing_sets to Proof.lean to transfer the finite missing-set estimate to j<X with a+D*j avoiding b(p) for p≤Y. Tests at primes dividing D are empty. Uses full_period and the equality of the two residue masses. Unverified until compilation and exact audit. Rechecking audit_joint.py updated after pinning its numerical assertions. Checked syntax and local links, restored the updated-power-tests anchor and noted log.md trailing blank while writing checkpoints. Rehearsed numerical table substitutions at 16500 without editing. Memory -PlannedGiB 22 reports False while the continuation runs. Request the existing cooperative pause by creating .local/a211384-dec16/pause-binary, release after the worker finishes, then Verify and resume the same extend command through 07:01 UTC.


### 2026-12-19 05:29:01 UTC - Worker exit 0 (40435 s elapsed, 6365 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 53.68 53.49 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 9076 mask 8 CPU 0 working set 0 GiB
Worker 21696 mask 8 CPU 106.34375 working set 0.22 GiB

2026-12-19T05:28:05+00:00 extend 1656300000 34170 191 [[40697, 2, 1]] wall 780.11 cpu 1945.58
2026-12-19T05:28:18+00:00 extend 1656400000 34170 367 [] wall 792.30 cpu 1970.98
2026-12-19T05:28:32+00:00 extend 1656500000 34170 192 [[40699, 2, 40]] wall 806.48 cpu 2013.53
2026-12-19T05:28:44+00:00 extend 1656600000 34170 369 [] wall 818.98 cpu 2036.41
Planned pause after 5826 blocks, endpoint 1656600000


### 2026-12-19 05:29:38 UTC - Worker exit 0 (40472 s elapsed, 6328 s left)

Command and restart from last saved block with project Python on processor mask 8 — audit_joint.py updated 2026-12-19T05:48:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 46.36 42.8 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

11 73 247680731 79.52
17 73 174425893 106.11
23 73 173304449 129.87
83 59 142389319 146.85
Updated 97 per billion 212737751


### 2026-12-19 05:30:57 UTC - Lean verification of the progression sieve and restart (40551 s elapsed, 6249 s left)

Cooperative pause through 16566 blocks, 5826 of them in continuation.jsonl. Removed only my own verified pause file. audit_joint.py updated again passed with the pinned values. With 53.77 GiB RAM free, Verify oeis-a211384 -PlannedGiB 22 ran 05:29:11–05:30:29 UTC with exit 0, no warnings. .local/a211384-dec16/dec19-0529.txt has all 146 exact statements and reports. progression_missing_sets takes T ⊆ range X, arbitrary a,D, and forbidden sets b p empty at primes not coprime to D, with (a+D*j)%p outside b p for all j in T at primes through Y. It proves card T times residueMass b Y ≤ X+Y^4. Its report lists propext, Classical.choice and Quot.sound. Updated lean-audit.md and checked 146 matching types, source 004ca3a608db9cc32caada8d1fc344a42f3304b7c9b72d50ea50f8cb7c5573fa. Restarted continuation.py extend 18000 2026-12-19T07:01:00Z --gpu on mask 15. Last prefix for the final summary will be the actual saved endpoint. Final Python replay and intersection checks reserved before 07:15:06.


### 2026-12-19 05:40:06 UTC - Paired work checkpoint (41100 s elapsed, 5700 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.95 44.96 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 1396.203125 working set 34.47 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T05:39:55+00:00 extend 1661100000 34170 371 [] wall 554.83 cpu 1376.64


### 2026-12-19 05:49:19 UTC - Paired work checkpoint (41653 s elapsed, 5147 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.74 44.77 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 2823.734375 working set 34.12 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T05:49:07+00:00 extend 1666000000 34170 371 [] wall 1106.51 cpu 2787.66


### 2026-12-19 05:58:36 UTC - Paired work checkpoint (42210 s elapsed, 4590 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.5 44.51 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 4265.265625 working set 34.65 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T05:58:27+00:00 extend 1671000000 34365 371 [] wall 1666.78 cpu 4241.77


### 2026-12-19 06:07:48 UTC - Paired work checkpoint (42762 s elapsed, 4038 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.51 44.33 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 5689.375 working set 34.54 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:07:34+00:00 extend 1675800000 34815 370 [] wall 2213.79 cpu 5646.97


### 2026-12-19 06:12:49 UTC - All overlap locations agree through block 16755 (43063 s elapsed, 3737 s left)

The paired ledger passed 16784 blocks at 06:12 UTC. The 19 complete blocks from outer-records and nine from mixed59-records are now within the continuous prefix. Compared both raw hashes, last term digest, prime counts, lengths, minimum gaps and locations directly to continuation.jsonl. All 28 match, covering 2667825 composites. The first ad hoc parse treated a hex gap as decimal and failed before comparison. Retried with base 16 and added the location comparison to check_ranges.py for future checks. check_ranges.py --current --prime all passed on the 16500 CSV, with the earlier 19-block intersection. Use final endpoint for the full comparison after append. Re-running audit_joint.py full with both totals pinned, then continue the paired worker alone through the time stop. Repaired a missed markdown replacement before the 05:31 local link and syntax check, which found no further link or syntax issues.


### 2026-12-19 06:17:07 UTC - Paired work checkpoint (43321 s elapsed, 3479 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.02 43.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 16112 mask 8 CPU 0 working set 0 GiB
Worker 20528 mask 8 CPU 241.28125 working set 0.19 GiB
Worker 21184 mask 15 CPU 7122.5625 working set 34.36 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:16:54+00:00 extend 1680400000 34815 371 [] wall 2773.65 cpu 7083.00


### 2026-12-19 06:20:44 UTC - Worker exit 0 (43538 s elapsed, 3262 s left)

Command and restart from last saved block with project Python on processor mask 8 — audit_joint.py full 2026-12-19T06:44:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.62 44.46 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 7669.875 working set 34.41 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

103499 101 133928853 405.67
149683 101 129543651 431.25
205379 101 79008467 455.78
10201 59 135854320 477.73
97 and additional 101 per billion 213301865 356538923


### 2026-12-19 06:26:19 UTC - Paired work checkpoint (43873 s elapsed, 2927 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 19.63 44.51 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 8547.34375 working set 34.43 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:26:08+00:00 extend 1685000000 34815 371 [] wall 3328.46 cpu 8516.56


### 2026-12-19 06:35:35 UTC - Paired work checkpoint (44429 s elapsed, 2371 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 20.77 43.77 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 9983.140625 working set 31.88 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:35:28+00:00 extend 1689900000 34815 371 [] wall 3888.02 cpu 9969.58


### 2026-12-19 06:44:48 UTC - Paired work checkpoint (44982 s elapsed, 1818 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.52 44.55 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 11412.5 working set 31.4 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:44:36+00:00 extend 1694700000 34815 370 [] wall 4436.12 cpu 11386.66


### 2026-12-19 06:54:06 UTC - Paired work checkpoint (45540 s elapsed, 1260 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 21.74 44.6 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 13.73
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences
Worker 21184 mask 15 CPU 12866.25 working set 31.1 GiB
Worker 23148 mask 15 CPU 0.015625 working set 0 GiB

2026-12-19T06:53:53+00:00 extend 1699600000 34815 365 [] wall 4993.40 cpu 12828.72


### 2026-12-19 07:01:11 UTC - Worker exit 0 (45965 s elapsed, 835 s left)

Command and restart from last saved block with project Python on processor mask 15 — continuation.py extend 18000 2026-12-19T07:01:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.18 53.8 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T07:00:22+00:00 extend 1703000000 34815 372 [] wall 5382.13 cpu 13842.66
2026-12-19T07:00:34+00:00 extend 1703100000 34815 373 [] wall 5394.05 cpu 13874.34
2026-12-19T07:00:44+00:00 extend 1703200000 34815 192 [[41269, 2, 59]] wall 5403.67 cpu 13893.30
2026-12-19T07:00:56+00:00 extend 1703300000 34815 370 [] wall 5416.05 cpu 13931.92
Planned pause after 6293 blocks, endpoint 1703300000


### 2026-12-19 07:03:13 UTC - Worker exit 0 (46087 s elapsed, 713 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:11:00Z --last

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.18 53.82 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1703269999 wall 80.48 cpu 93.41
Through 1703279999 wall 86.03 cpu 98.94
Through 1703289999 wall 91.53 cpu 104.44
Through 1703299999 wall 96.98 cpu 109.89
Done 1703300000 4724 primes 0 selected terms wall 97.16 cpu 110.06


### 2026-12-19 07:03:27 UTC - Final coverage, first Python replay and public status (46101 s elapsed, 699 s left)

Ledger under .local/a211384-dec16 has a complete final line. Ran continuation.py append, match, check 17033, archive_summary.py 17033, extended_bounds.py 17033, check_ranges.py --current --prime all. 6293 continuation rows, 840 gcd rows, digest f972adc08dad14b74a3edbf8b486152287941e35f20b55c09383778a0c7d6e89. Prefix of 1703300000 has 1618981710 composites and 84318289 primes with 4322 prime squares, 3369 base checks. The older 28 blocks matched. Seven disjoint later intervals have 364265009 composites. Total 1983246719 composite indices, added 290856797. Wrote the new numbers to six campaign notes. block_counts.py 2026-12-19T07:08:00Z recomputed every block prime and prime-square count using an odd-only sieve and checked all available minimum locations for compositeness. Last 100000 terms replayed in Python with 4724 primes, matching digest and minimum. New --block option will let us independently verify the smallest recorded composite gap among the additions at 1522482361 (block 15225).

At 07:01–07:02 UTC https://wiki.lefttosolve.com/api/frontier/oeis-a211384 had five openNeeded leaves and the root and all five https://lefttosolve.com/api/problems/ responses had null solution. Both /api/failures?target= responses had empty items for root and H3. The indexed https://oeis.org/A211384/internal revision 29 still lists the conjecture. Search copies can lag. No external update made.


### 2026-12-19 07:05:06 UTC - Worker exit 0 (46200 s elapsed, 600 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:09:00Z --block 15225

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.19 53.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1522479999 wall 81.25 cpu 90.22
Through 1522489999 wall 86.30 cpu 95.25
Through 1522499999 wall 91.35 cpu 100.28
Minimum gap and index 10771127771602003541103857438677795524695162209433979175 1522482361
Done 1522500000 4789 primes 0 selected terms wall 91.52 cpu 100.45


### 2026-12-19 07:05:40 UTC - Replay of the minimum and a second cutoff calculation (46234 s elapsed, 566 s left)

The minimum in the added prefix rows and all five separate extensions occurs at 1522482361 = 39019^2, with gap 10771127771602003541103857438677795524695162209433979175 (183 bits). Confirmed by replay101.py --block 15225, trial division and a separate proper-divisor recurrence through 39019. A(39019) has 192 bits and is coprime to this gap. The new prefix adds 185229693 composites before subtracting 2667825 already known. The five new extensions contribute 108294929. The standard-library audit_cutoffs.py checks 339 predecessor divisor occurrences, with 2119 negative gcd tests plus the 19 witnesses and their periods. It uses the numerical data and earlier factor coverage as premises. Further replay queue, one heavy worker at a time through 07:12:30 cutoff, is blocks 15252, 16747 and --last after the option change. Updated problem, reproduction and evidence notes.


### 2026-12-19 07:06:48 UTC - Worker exit 0 (46302 s elapsed, 498 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:12:30Z --block 15252

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.16 53.77 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1525179999 wall 81.75 cpu 90.72
Through 1525189999 wall 86.83 cpu 95.81
Through 1525199999 wall 91.93 cpu 100.88
Minimum gap and index 932180079717835022597524303232314646351730035197697473177616719391266096662512651408169965868827205782334259 1525142911
Done 1525200000 4707 primes 0 selected terms wall 92.10 cpu 101.05


### 2026-12-19 07:07:40 UTC - Independent counts and closing control suite (46354 s elapsed, 446 s left)

The control suite on project Python mask 8 passed long97.py check (2259 matched segments and 339 divisor occurrences), check_cutoff97.py check (2749 gcd computations), check14243.py check (16 blocks, 18 different predecessors giving 20 progressions), audit_cutoffs.py, check_predecessor_pairs.py, upper_growth.py, upper_prefix.py and audit_types.py dec19-0529.txt. Replayed the first full overlapping block 15252 successfully. Added block_counts.py --added to compare the two handoffs, then reran. The 3051 unique new blocks cover 305100000 new indices and 290856797 new composite indices. Verified the minimum step and index from the combined public records. New resume.md gives reference commands and the remaining gaps.


### 2026-12-19 07:08:29 UTC - Worker exit 0 (46403 s elapsed, 397 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:12:30Z --block 16747

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.19 53.83 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1674679999 wall 85.07 cpu 98.19
Through 1674689999 wall 90.56 cpu 103.64
Through 1674699999 wall 95.99 cpu 109.06
Minimum gap and index 62325595894760445587952486003346828379356489036674297554519772034730150622975015495441210859020258380128108217 1674648169
Done 1674700000 4658 primes 0 selected terms wall 96.16 cpu 109.23


### 2026-12-19 07:10:15 UTC - Worker exit 0 (46509 s elapsed, 291 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:12:30Z --last

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.17 53.8 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1703279999 wall 85.56 cpu 98.62
Through 1703289999 wall 91.07 cpu 104.09
Through 1703299999 wall 96.53 cpu 109.53
Minimum gap and index 1301093957759669959565569203436235315117058523869314609296655920867441796465573069059929490594352966745753688368 1703277487
Done 1703300000 4724 primes 0 selected terms wall 96.71 cpu 109.70


### 2026-12-19 07:13:00 UTC - Final Lean build and hardware controls (46674 s elapsed, 126 s left)

At 07:08:29 UTC the second overlap block replay (16747) passed. The revised --last replay passed through 1703300000 at 07:10:15 UTC, minimum at 1703277487 and 4724 primes. Both overlap checks matched. Native .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 completed from 07:10:19 to 07:12:10 UTC with exit 0, no warnings or sorryAx. Reran the resume.md checks with dec19-0710.txt. All 146 exact types and axiom lists match, including progression_missing_sets and double_neighbor. The only axioms reported in the whole file were propext, Classical.choice and Quot.sound. Local 4.36.0 only. CPU and RTX 5080 filters matched again on 4928 rows (63 deliberate powers, 1646 sent to fallback) with Python control on 128. check_cutoff97.py table passed against local blocks and the saved CSV.

Last verification in progress is the first block after the old prefix, replay101.py 2026-12-19T07:14:40Z --block 15090. All remaining time is for verifying this boundary, the handoff, file checks and shutdown. Earlier tooling issues (candidate output buffer, an initial Lean rewrite, range checker edit, an incorrect endpoint and ad hoc log parsing) were corrected and rerun. The finite tests missing 51 cases, missing factors of three and unresolved H3 are mathematical limitations.


### 2026-12-19 07:14:24 UTC - Worker exit 0 (46758 s elapsed, 42 s left)

Command and restart from last saved block with project Python on processor mask 7 — replay101.py 2026-12-19T07:14:40Z --block 15090

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
 54.02 53.7 True
Index : 0
Device : NVIDIA GeForce RTX 5080
FreeGiB : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

Through 1508979999 wall 80.63 cpu 89.69
Through 1508989999 wall 85.58 cpu 94.64
Through 1508999999 wall 90.54 cpu 99.59
Minimum gap and index 1081859865558617499864488501077642005879725173946191019350468278322408978376973904714855261119661331728751948 1508966617
Done 1509000000 4654 primes 0 selected terms wall 90.70 cpu 99.77

### 2026-12-19 07:15:06 UTC - Session close (46800 s since start, 46800 s requested)

The requested 13 hours ran from 2026-12-18 18:15:06 to 2026-12-19 07:15:06 UTC. Only A211384 was active. The final handoff, exact restart commands and limits are in resume.md. No further workers are scheduled. The temporary sleep request was stopped and confirmed inactive. No submission, paid requests or external messages.

The checked prefix ends at 1,703,300,000. The seven disjoint later intervals end as high as 3,024,300,000 with gaps. Across 1,983,246,719 distinct composite indices, 290,856,797 newly covered in this run, only 10 and 25 have a unit step. These are finite recurrence checks with shared earlier data. The local Lean 4.36.0 audit now covers 146 statements, 11 added, including the unconditional two-divisor exclusion. The larger progression operands remain computational inputs. Informal arguments were self-reviewed. Neither Lowell nor H3 was proved or refuted. No novelty claim. The next main target is to control the two simultaneous prime-power identities for a mixed index pq.

Block 15090 replay passed with 4654 primes. The ten distinct replay blocks include both boundaries and one in each overlap. Final script syntax, JSON parsing, documentation links and git diff checks passed. All changes are local to this campaign. Earlier implementation and retrieval issues are recorded separately from the unresolved mathematical tests.

### 2026-12-19 08:12:15 UTC - New 24-hour session

Duration 86,400 seconds. Stop by 2026-12-20 08:12:15 UTC. OpenAI Codex,
self-review, only A211384 per CURRENT.md. No submissions or paid requests.
Read the previous close, queue and resume. The first task is H3 for a
product of distinct primes. A counterexample is a mixed index n with
A(n-1)+1=A(n)=r^t for prime r, t positive. Also extend the finite checks
to get the operands needed for the next missing divisors.

Readiness from the project root with .\lab.cmd List, .\setup.cmd Check
and Local passed. RTX 5080, 14.25 GiB free, load 1 percent. RAM and commit
headroom 52.2 and 55.04 GiB. Awake initially refused a duplicate request.
AwakeStatus and the command line confirm a preexisting same-campaign
helper through 2026-12-19T17:11:43Z. No scan worker detected. Check again
before extending. OEIS https://oeis.org/A211384 and revision 29 still
list the conjecture in indexed copies. At 08:13 UTC the Wiki frontier
https://wiki.lefttosolve.com/api/frontier/oeis-a211384 has five leaves
and /api/problems/ on lefttosolve.com returned no solution at the root
or any of those five IDs. No novelty or global status claim.

### 2026-12-19 08:15 UTC - Starting two-pass extension

Full setup.cmd Test exited 0, demo consecutive_even reported propext,
Classical.choice and Quot.sound. During Lean, the 43 GiB plan failed the
commit guard, so the scan was deferred. After Lean, 53.49 GiB RAM and
56.07 GiB headroom. No other worker detected. RTX 5080 prime_screen.py
pilot matched 4928 rows including 63 deliberate powers, 1646 fallbacks
and 128 Python controls. CPU 56 ms, GPU 11 ms with transfers plus 626 ms
startup. Starting from 17033. Target 18000 to enable both later operands.
From project root using the environment in resume.md (CPU affinity 15),
restart with the following command before the stage cutoff, subject to
resource checks and no other writer.
& $py "$dir/continuation.py" extend 18000 2026-12-19T14:00:00Z --gpu

### 2026-12-19 08:22:00 UTC (585 s elapsed, 85815 s left)

The flat-ratio approach at 5q still needs large common factors at
coprime indices. Repeating the double/ triple comparison alone stalls.
Instead sparse-scales.md gives a stronger restriction on all small
multipliers with fixed base. Self-reviewed informal argument. From
two earlier powers use many growth inequalities up to the third prime.
This supplies log A(f) >> log d log f. Use f and a fourth prime to
contradict a small ratio at a fifth prime. On [B,3B/2) for log log q,
four groups of bounded width suffice. For fixed exponent loss this
improves O(J/log J) to O(log(2J)), and for loss (log log q)^(-K)
gives O(log^2(2J)). Checked the floors, uniform constants, geometric
sum and exceptional zero factor against Thorner and Zaman v2 pp. 1-3,
https://arxiv.org/pdf/2108.10878. Uniform constants do not permit a
union over unboundedly many bases. The full H3 remains open.

Current worker 10752, affinity 15, two passes completed through
1705800000 in 350.46 s wall and 812.61 s CPU (about 14.5 percent
of the 16 logical processors). GPU matched 4759 real rows at block
17033. Awake active. Latest checks had 18.57 GiB RAM, 46.02 commit,
13.92 GiB free on the GPU. Stage restart as above. The active process
has the previous code loaded. Prepared the next stage after block 18000
in continuation.py, check_ranges.py, archive_summary.py, extended_bounds.py
and replay101.py. The binary bridge Prefix supports block indices 0..21474
using primes through 41 and archived operands below block 10740.
The last bound 2147500000 has 38940 bits in the previous bridge,
within the 40960-bit screen. Direct and audit loops use unsigned
32-bit indices, and the sieve stores factors at most 46341. The only
new unresolved predecessor operands below this limit are 1833439859
and 1850633683, both trial-division primes. The 2105009086 case already
has an earlier exclusion. Next check a historical match before the
extension. Use continuation.py extend 21475 with a fresh stage cutoff
before the session deadline and --gpu, after checking resources.

### 2026-12-19 08:23:38 UTC (683 s elapsed, 85717 s left)

Historical controls after the edits passed. continuation.py match 17033
compared 6293 summary and 840 gcd rows. check_ranges.py --current --prime all
reproduced 1983246719 composite checks, archive_summary.py 17033 reproduced
3369 prime bases and extended_bounds.py 17033 gave 12401 and 13 at p=5.
Added the finite pair_growth_chain and two_pair_growth proofs to Proof.lean.
Unverified pending a free 22 GiB plan after this stage. Next run the
launcher Verify oeis-a211384 -PlannedGiB 22, inspect statements and axioms,
update lean-audit.md and rerun audit_types.py. Stage 1 through 1706700000.
Automatic checkpoint monitor follows the active worker and reads resource
headroom and AwakeStatus during the long scan. The same command above
resumes the stage from the scratch ledger.

### 2026-12-19 08:31:49 UTC (1175 s elapsed, 85225 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.89             46.49        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T08:31:44+00:00 extend 1711100000 34815 371 [] wall 953.99 cpu 2404.80
2026-12-19T08:31:53+00:00 extend 1711200000 34815 372 [] wall 963.80 cpu 2424.27

### 2026-12-19 08:32:04 UTC (1189 s elapsed, 85211 s left)

The first monitor checkpoint was saved. Its final diagnostic for
ProcessorAffinity used a PowerShell comparison against an IntPtr and
failed after writing the record. Converted it with ToInt64() and tested
the expression on PID 10752. Affinity is 15 and the worker continued
uninterrupted. This was a monitor error only.

### 2026-12-19 08:41:37 UTC (1763 s elapsed, 84637 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.95             45.69        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T08:41:24+00:00 extend 1716200000 34815 369 [] wall 1534.10 cpu 3912.86
2026-12-19T08:41:36+00:00 extend 1716300000 34815 371 [] wall 1546.03 cpu 3949.09

### 2026-12-19 08:51:09 UTC (2334 s elapsed, 84066 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.86              45.6        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T08:50:57+00:00 extend 1721200000 34835 370 [] wall 2107.01 cpu 5402.28
2026-12-19T08:51:08+00:00 extend 1721300000 34835 370 [] wall 2118.81 cpu 5441.77

### 2026-12-19 09:00:44 UTC (2910 s elapsed, 83490 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.71             46.27        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:00:27+00:00 extend 1726100000 34872 374 [] wall 2677.27 cpu 6880.02
2026-12-19T09:00:37+00:00 extend 1726200000 34872 369 [] wall 2687.02 cpu 6898.47

### 2026-12-19 09:10:16 UTC (3481 s elapsed, 82919 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.69             46.18        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:10:05+00:00 extend 1731100000 34889 371 [] wall 3255.19 cpu 8361.36
2026-12-19T09:10:16+00:00 extend 1731200000 34950 374 [] wall 3266.47 cpu 8388.11

### 2026-12-19 09:19:52 UTC (4057 s elapsed, 82343 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.92             46.49        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:19:36+00:00 extend 1736100000 34950 369 [] wall 3826.52 cpu 9853.64
2026-12-19T09:19:46+00:00 extend 1736200000 34950 374 [] wall 3836.26 cpu 9871.34

### 2026-12-19 09:29:23 UTC (4628 s elapsed, 81772 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          22.01             46.58        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:29:13+00:00 extend 1741100000 34950 373 [] wall 4403.34 cpu 11351.09
2026-12-19T09:29:23+00:00 extend 1741200000 34950 372 [] wall 4413.09 cpu 11372.88

### 2026-12-19 09:38:59 UTC (5204 s elapsed, 81196 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.87             46.48        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:38:40+00:00 extend 1746000000 34950 375 [] wall 4970.27 cpu 12818.50
2026-12-19T09:38:52+00:00 extend 1746100000 34950 371 [] wall 4982.24 cpu 12846.42

### 2026-12-19 09:48:30 UTC (5775 s elapsed, 80625 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.41             46.02        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:48:21+00:00 extend 1751000000 35007 370 [] wall 5550.91 cpu 14326.16
2026-12-19T09:48:33+00:00 extend 1751100000 35007 372 [] wall 5563.31 cpu 14362.08

### 2026-12-19 09:58:06 UTC (6351 s elapsed, 80049 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           21.1             45.74        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T09:57:48+00:00 extend 1755800000 35137 373 [] wall 6118.12 cpu 15781.64
2026-12-19T09:58:01+00:00 extend 1755900000 35137 189 [[41903, 2, 1]] wall 6131.13 cpu 15822.58

### 2026-12-19 10:07:37 UTC (6922 s elapsed, 79478 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.18             45.83        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:07:25+00:00 extend 1760700000 35315 376 [] wall 6695.50 cpu 17280.75
2026-12-19T10:07:35+00:00 extend 1760800000 35315 377 [] wall 6705.40 cpu 17300.22

### 2026-12-19 10:17:13 UTC (7498 s elapsed, 78902 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.19             45.82        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:16:54+00:00 extend 1765500000 35572 187 [[42017, 2, 112]] wall 7264.30 cpu 18763.39
2026-12-19T10:17:04+00:00 extend 1765600000 35572 190 [[42019, 2, 3]] wall 7274.34 cpu 18782.12

### 2026-12-19 10:26:44 UTC (8070 s elapsed, 78330 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.61             46.28        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:26:28+00:00 extend 1770300000 35773 375 [] wall 7838.36 cpu 20244.45
2026-12-19T10:26:39+00:00 extend 1770400000 35773 375 [] wall 7849.08 cpu 20269.42

### 2026-12-19 10:36:20 UTC (8646 s elapsed, 77754 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.32             45.99        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:36:02+00:00 extend 1775100000 35780 189 [[42131, 2, 95]] wall 8412.53 cpu 21725.78
2026-12-19T10:36:12+00:00 extend 1775200000 35780 375 [] wall 8422.60 cpu 21745.67

### 2026-12-19 10:45:51 UTC (9217 s elapsed, 77183 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          21.02              45.7        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:45:40+00:00 extend 1780000000 35843 377 [] wall 8990.62 cpu 23237.61
2026-12-19T10:45:53+00:00 extend 1780100000 35843 376 [] wall 9003.27 cpu 23282.28

### 2026-12-19 10:55:27 UTC (9792 s elapsed, 76608 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.69             45.34        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T10:55:13+00:00 extend 1784800000 35875 376 [[1213, 3, 4]] wall 9563.65 cpu 24720.28
2026-12-19T10:55:27+00:00 extend 1784900000 35875 378 [] wall 9577.09 cpu 24766.52

### 2026-12-19 11:04:58 UTC (10364 s elapsed, 76036 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           21.2             45.87        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:04:49+00:00 extend 1789600000 35875 377 [] wall 10139.81 cpu 26210.86
2026-12-19T11:05:02+00:00 extend 1789700000 35875 374 [] wall 10152.72 cpu 26251.17

### 2026-12-19 11:14:34 UTC (10940 s elapsed, 75460 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.97             45.67        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:14:14+00:00 extend 1794300000 35875 189 [[42359, 2, 3]] wall 10704.44 cpu 27680.12
2026-12-19T11:14:25+00:00 extend 1794400000 35875 376 [] wall 10714.99 cpu 27704.97

### 2026-12-19 11:24:05 UTC (11511 s elapsed, 74889 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 18000 2026-12-19T14:00:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           21.3             46.02        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:23:49+00:00 extend 1799100000 35979 377 [] wall 11279.54 cpu 29185.33
2026-12-19T11:23:59+00:00 extend 1799200000 35979 378 [] wall 11289.74 cpu 29205.27

### 2026-12-19 11:26:20 UTC (11646 s elapsed, 74754 s left)

At 11:25:31 the first worker exited 0 at block 18000, 11380.94 s
wall and 29412.81 s CPU. Both recurrence paths agree, sharing earlier
data. No new composite jump or screened prime-power exception.
continuation.py append, match and check 18000 all passed (7260 and
955 rows). archive_summary.py 18000 reports 88862422 primes,
1711137577 composites, 3460 prime bases. check_ranges.py --current
--prime all gives 2075402586 distinct composite checks, 92155867
more than at the start. extended_bounds.py 18000 gives minimum j=12816
and t>=j+13 for 5q. Started native Verify after .\lab.cmd Memory
-PlannedGiB 22, 54.96 RAM and 56.02 commit available. Report file
.local/a211384-dec16/dec19-1125.txt. No other research workers.

### 2026-12-19 11:28:49 UTC (11794 s elapsed, 74606 s left)

Native .\lab.cmd Verify oeis-a211384 -PlannedGiB 22 exited 0. Checked
the exact printed statements and reports in dec19-1125.txt. pair_growth_chain
and two_pair_growth depend on propext, Classical.choice and Quot.sound.
Updated lean-audit.md and audit_types.py matched all 148 types and axiom
reports without warnings. Finite iterations only, prime-count assumptions
remain. Stage two planned on the same pool, with 46 GiB planned and 1 GiB
device. Prior bridge terms are independent upper endpoints for deciding
screen size, but use the same archived inputs. Restart from root with
the variables in resume.md and no other writer, stopping before cutoff.
& $py "$dir/continuation.py" extend 21475 2026-12-20T06:45:00Z --gpu

### 2026-12-19 11:32:45 UTC (12031 s elapsed, 74369 s left)

Next numerical target is a pair of divisors at 3574057633 and
3586477781. Direct recurrence over the entire missing range would be
too slow. Try a bound on the sum of missed increments and locate
a short interval where extremal trajectories coincide. C limits in
wide.c, binary_filter.c and cascade.c adjusted to 35865 blocks. For
the sieve 3586500000+60000 fits unsigned 32 bits, and 59999 squared
exceeds the endpoint. At most nine primes per factorization. The
GPU keeps its 64-bit strike offsets. The source and limb ABI remain
local. singleton_bounds.py now includes all products of two distinct
primes from 10 through 71 used in the deductions. The cofactor table
ends at 17933. Built four new 35865 DLLs as documented for 30178
but with binary_filter and cascade as well. RTX 5080 pilot with 8 GiB
device and 3 GiB host planned, mask 15. singleton_bounds.py gpu 35865
2026-12-19T11:36:00Z agreed on all 23 controls lasting 0.07576 s
CPU and 0.00228 s GPU with copies. 5622 blocks computed in 2.513 s
including startup and hashes, peak 77644. Too loose to recover a term.

Plan a small CPU/GMP refinement pilot within the existing affinity
mask. All 25.48 GiB of immutable mappings are already resident with
the main scan and use the same read-only files. Dependency simulation
from archive() over all 5622 blocks gives at most 5.09 GiB of live
unpacked data even counting the previous snapshot. Additional sieve
0.67 GiB, each temporary packed operand below 0.13 GiB unpacked.
Check 11 GiB additional headroom including variation in the primary.
The pilot compares every coarse hash and two opposite refinement
orders. Last 15 blocks first. The prefix worker PID 6256 remains on
mask 15 and GPU matched 4721 real entries at block 18000.

### 2026-12-19 11:34:35 UTC (12140 s elapsed, 74260 s left)

The 35865 pilot with singleton_bounds.py refine 35865 47000 35850
2026-12-19T11:40:00Z on mask 8 simultaneously with the main pass
completed in 84.20 s and 78.25 CPU s. Read-only mappings were shared,
available RAM 13.93 and commit 40.30 GiB during the pilot. Kept 41351
at 47000 but only 4247 at 48000. Maximum 48862 at 3586188060. Use
48000 on earlier blocks to bound memory and reduce ledgers. Need
the upper sum only through a starting endpoint below 3574057633.
Also validated seed ledgers and factorizations for potential continuations
to 2348595131 and 2661218842 via adjacent101.py seed 2348 and 2661.
Second worker restart on mask 8, after 11 GiB incremental headroom check
when the immutable cache is already mapped by the prefix scan. If alone,
check 40 GiB. No model tools.
& $py "$dir/singleton_bounds.py" partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

### 2026-12-19 11:38:45 UTC (12391 s elapsed, 74009 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.54             40.93        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:38:24+00:00 extend 1803900000 35979 376 [] wall 568.36 cpu 1385.53
2026-12-19T11:38:37+00:00 extend 1804000000 35979 192 [[42473, 2, 1]] wall 581.88 cpu 1411.36

### 2026-12-19 11:44:22 UTC (12727 s elapsed, 73673 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.44             40.79        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:40:13+00:00 35750 kept 30048 (48970, 3581227650) wall 331.78 cpu 299.45
2026-12-19T11:42:33+00:00 35700 kept 46978 (49146, 3571504860) wall 471.87 cpu 428.97

### 2026-12-19 11:48:17 UTC (12962 s elapsed, 73438 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.98             41.35        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:47:59+00:00 extend 1808000000 36213 378 [] wall 1143.25 cpu 2834.14
2026-12-19T11:48:12+00:00 extend 1808100000 36213 377 [] wall 1156.72 cpu 2867.08

### 2026-12-19 11:53:57 UTC (13303 s elapsed, 73097 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.77             41.13        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:49:53+00:00 35550 kept 94993 (49146, 3571504860) wall 912.19 cpu 831.59
2026-12-19T11:52:12+00:00 35500 kept 108460 (49146, 3571504860) wall 1051.35 cpu 963.77

### 2026-12-19 11:57:48 UTC (13533 s elapsed, 72867 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.19             40.53        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:57:24+00:00 extend 1812000000 36213 378 [] wall 1708.03 cpu 4245.22
2026-12-19T11:57:37+00:00 extend 1812100000 36213 379 [] wall 1721.71 cpu 4280.62

### 2026-12-19 12:03:28 UTC (13874 s elapsed, 72526 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.32             40.66        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T11:59:15+00:00 35350 kept 133611 (49146, 3571504860) wall 1474.41 cpu 1354.44
2026-12-19T12:01:38+00:00 35300 kept 135613 (49146, 3571504860) wall 1617.32 cpu 1484.14

### 2026-12-19 12:07:19 UTC (14105 s elapsed, 72295 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.09             41.45        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:06:58+00:00 extend 1816100000 36213 376 [] wall 2282.68 cpu 5703.00
2026-12-19T12:07:11+00:00 extend 1816200000 36213 374 [] wall 2295.28 cpu 5724.12

### 2026-12-19 12:13:04 UTC (14450 s elapsed, 71950 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.47             40.81        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:10:46+00:00 35100 kept 139098 (49146, 3571504860) wall 2164.89 cpu 1992.16
2026-12-19T12:13:02+00:00 35050 kept 139302 (49146, 3571504860) wall 2300.75 cpu 2118.77

### 2026-12-19 12:16:50 UTC (14676 s elapsed, 71724 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.09             40.43        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:16:28+00:00 extend 1820200000 36247 376 [] wall 2852.40 cpu 7135.38
2026-12-19T12:16:43+00:00 extend 1820300000 36247 378 [] wall 2867.88 cpu 7184.91

### 2026-12-19 12:22:35 UTC (15021 s elapsed, 71379 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.94             41.28        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:19:48+00:00 34900 kept 139842 (49146, 3571504860) wall 2707.63 cpu 2483.39
2026-12-19T12:21:57+00:00 34850 kept 140149 (49146, 3571504860) wall 2836.27 cpu 2602.83

### 2026-12-19 12:26:22 UTC (15247 s elapsed, 71153 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.62             40.97        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:26:02+00:00 extend 1824300000 36247 377 [] wall 3426.92 cpu 8598.89
2026-12-19T12:26:16+00:00 extend 1824400000 36247 378 [] wall 3440.16 cpu 8626.92

### 2026-12-19 12:32:11 UTC (15596 s elapsed, 70804 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          13.97              40.3        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:28:23+00:00 34700 kept 140513 (49146, 3571504860) wall 3222.25 cpu 2957.83
2026-12-19T12:30:28+00:00 34650 kept 140646 (49146, 3571504860) wall 3346.85 cpu 3070.83

### 2026-12-19 12:35:53 UTC (15818 s elapsed, 70582 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.29             41.64        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:35:38+00:00 extend 1828400000 36247 380 [] wall 4002.64 cpu 10055.27
2026-12-19T12:35:52+00:00 extend 1828500000 36247 378 [] wall 4016.11 cpu 10088.44

### 2026-12-19 12:41:42 UTC (16168 s elapsed, 70232 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.91             41.25        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:39:13+00:00 34450 kept 140727 (49146, 3571504860) wall 3872.19 cpu 3551.52
2026-12-19T12:41:14+00:00 34400 kept 140728 (49146, 3571504860) wall 3993.55 cpu 3664.12

### 2026-12-19 12:42:12 UTC (16198 s elapsed, 70202 s left)

Refinement continues. Top candidate so far 3571504860 with exponent
49146. Through block 35200 the maximum in the completed part is
48688. At 12:35 UTC 15.12 GiB RAM, commit 41.46, VRAM 14.02. CPU
about 3.43 cores on 16. Prepared shared101.py for 3574, plan to
try a start at block 35280 and then adjacent101.py for 3586 if
the bounding paths meet. No conclusion from the preliminary maxima.
The high-end cache must include primes 61, 67 and 71. Changed
singleton_bridge.Inputs to cover them and disable prefetch when
two snapshots would exceed 10.5 GiB. Simulated the dependency sets
for blocks 35280..35864. Single maximum 8.98 GiB, simultaneous
maximum without this change 13.32 GiB, 91 transitions above 10.5.
Use 47 GiB plan when running alone. The table through 17933 suffices.
The target 3586477781 equals 59^2 times 101^3 and its first cofactor
60787759 is in front-terms.json. One lookup failed due to missing HERE
import, corrected and verified via earlier(). The conditional coverage
and H3 proof are separate. Next test both intervening prime operands
when the prefix reaches 18507.

### 2026-12-19 12:45:24 UTC (16389 s elapsed, 70011 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.88             41.21        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:44:58+00:00 extend 1832400000 36247 379 [] wall 4562.86 cpu 11470.45
2026-12-19T12:45:12+00:00 extend 1832500000 36247 380 [] wall 4576.94 cpu 11509.73

### 2026-12-19 12:51:13 UTC (16739 s elapsed, 69661 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.86             41.21        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:47:40+00:00 34250 kept 140728 (49146, 3571504860) wall 4379.02 cpu 4017.39
2026-12-19T12:49:42+00:00 34200 kept 140728 (49146, 3571504860) wall 4501.52 cpu 4128.31

### 2026-12-19 12:54:55 UTC (16961 s elapsed, 69439 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.97             41.31        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:54:33+00:00 extend 1836500000 36289 379 [] wall 5137.31 cpu 12929.03
2026-12-19T12:54:46+00:00 extend 1836600000 36289 379 [] wall 5150.60 cpu 12953.00

### 2026-12-19 13:00:45 UTC (17310 s elapsed, 69090 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.39             40.74        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T12:57:55+00:00 34000 kept 140728 (49146, 3571504860) wall 4994.00 cpu 4581.03
2026-12-19T13:00:02+00:00 33950 kept 140728 (49146, 3571504860) wall 5121.17 cpu 4695.53

### 2026-12-19 13:04:31 UTC (17536 s elapsed, 68864 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           16.1             42.45        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:04:02+00:00 extend 1840600000 36289 380 [] wall 5706.97 cpu 14367.11
2026-12-19T13:04:18+00:00 extend 1840700000 36289 375 [] wall 5722.18 cpu 14416.58

### 2026-12-19 13:10:16 UTC (17881 s elapsed, 68519 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.16             41.51        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:07:59+00:00 33750 kept 140728 (49146, 3571504860) wall 5598.72 cpu 5137.94
2026-12-19T13:10:05+00:00 33700 kept 140728 (49146, 3571504860) wall 5723.81 cpu 5252.94

### 2026-12-19 13:14:02 UTC (18107 s elapsed, 68293 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.66             41.12        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:13:39+00:00 extend 1844700000 36289 379 [] wall 6283.52 cpu 15841.88
2026-12-19T13:13:53+00:00 extend 1844800000 36289 380 [] wall 6297.70 cpu 15869.83

### 2026-12-19 13:19:47 UTC (18453 s elapsed, 67947 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.53             40.98        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:16:01+00:00 33550 kept 140728 (49146, 3571504860) wall 6080.15 cpu 5578.09
2026-12-19T13:18:00+00:00 33500 kept 140728 (49146, 3571504860) wall 6199.58 cpu 5686.28

### 2026-12-19 13:23:38 UTC (18683 s elapsed, 67717 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.78             41.23        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:23:19+00:00 extend 1848800000 36317 379 [] wall 6863.91 cpu 17298.94
2026-12-19T13:23:34+00:00 extend 1848900000 36317 378 [] wall 6878.04 cpu 17338.95

### 2026-12-19 13:29:18 UTC (19024 s elapsed, 67376 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.67             41.13        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:27:20+00:00 33250 kept 140728 (49146, 3571504860) wall 6758.95 cpu 6201.98
2026-12-19T13:29:10+00:00 33200 kept 140728 (49146, 3571504860) wall 6869.54 cpu 6303.91

### 2026-12-19 13:33:09 UTC (19254 s elapsed, 67146 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.49             40.94        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:32:52+00:00 extend 1852900000 36317 378 [] wall 7436.56 cpu 18763.86
2026-12-19T13:33:06+00:00 extend 1853000000 36317 378 [] wall 7450.05 cpu 18797.55

### 2026-12-19 13:38:50 UTC (19595 s elapsed, 66805 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.81             41.26        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:36:48+00:00 33000 kept 140728 (49146, 3571504860) wall 7327.71 cpu 6718.28
2026-12-19T13:38:48+00:00 32950 kept 140728 (49146, 3571504860) wall 7447.19 cpu 6826.12

### 2026-12-19 13:42:45 UTC (19830 s elapsed, 66570 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.32             41.79        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 3
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:42:31+00:00 extend 1857000000 36317 377 [] wall 8015.76 cpu 20225.03
2026-12-19T13:42:45+00:00 extend 1857100000 36317 191 [[43093, 2, 1160]] wall 8029.92 cpu 20263.75

### 2026-12-19 13:42:59 UTC (19845 s elapsed, 66555 s left)

The main prefix passed both prime targets. With 4 GiB planned
and mask 15, continuation.py append 18507 saved 7767 and 1020 rows
and the two operand JSONs. The 36247- and 36317-bit values are
both 1 mod 72. Direct comparisons with all five and ten recorded
index divisors, respectively, gave gcd one throughout. The extra checker
next_cutoffs.py 0 reproduced all 70 rows and next_cutoffs.py 2 gave
failure through 3666879717 at 59^67 and 2661218841 at 11*73^74.
These are negative tests only. The next missing term is 2348595131.
Full Python integer replays are pending after the heavy workers.
The refined exponent records have reached block 32850 backwards,
140728 retained, currently 49146 maximum. Primary at 1857100000.
Estimated total CPU utilization 21 percent. Both job monitors active.

### 2026-12-19 13:48:21 UTC (20166 s elapsed, 66234 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.52                42        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:46:22+00:00 32750 kept 140728 (49146, 3571504860) wall 7901.70 cpu 7243.30
2026-12-19T13:48:17+00:00 32700 kept 140728 (49146, 3571504860) wall 8015.99 cpu 7346.34

### 2026-12-19 13:52:16 UTC (20401 s elapsed, 65999 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          13.69             40.13        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:51:53+00:00 extend 1861000000 36317 376 [] wall 8577.23 cpu 21638.84
2026-12-19T13:52:08+00:00 extend 1861100000 36317 379 [] wall 8592.63 cpu 21688.86

### 2026-12-19 13:57:52 UTC (20737 s elapsed, 65663 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.03              41.5        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T13:55:36+00:00 32500 kept 140728 (49146, 3571504860) wall 8455.55 cpu 7756.08
2026-12-19T13:57:22+00:00 32450 kept 140728 (49146, 3571504860) wall 8561.12 cpu 7856.23

### 2026-12-19 14:01:51 UTC (20977 s elapsed, 65423 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.38             41.86        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:01:36+00:00 extend 1865100000 36317 380 [] wall 9160.67 cpu 23123.41
2026-12-19T14:01:50+00:00 extend 1865200000 36317 380 [] wall 9174.43 cpu 23148.81

### 2026-12-19 14:07:23 UTC (21309 s elapsed, 65091 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.68             41.15        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:04:47+00:00 32250 kept 140728 (49146, 3571504860) wall 9006.65 cpu 8264.95
2026-12-19T14:06:36+00:00 32200 kept 140728 (49146, 3571504860) wall 9115.23 cpu 8362.42

### 2026-12-19 14:11:23 UTC (21548 s elapsed, 64852 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.65             41.09        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:11:04+00:00 extend 1869100000 36317 379 [] wall 9728.88 cpu 24553.77
2026-12-19T14:11:18+00:00 extend 1869200000 36317 377 [] wall 9742.64 cpu 24588.12

### 2026-12-19 14:16:54 UTC (21880 s elapsed, 64520 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.87             42.34        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:14:05+00:00 32000 kept 140728 (49146, 3571504860) wall 9563.83 cpu 8771.69
2026-12-19T14:15:51+00:00 31950 kept 140728 (49146, 3571504860) wall 9670.15 cpu 8869.36

### 2026-12-19 14:20:58 UTC (22124 s elapsed, 64276 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           15.2             41.66        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:20:31+00:00 extend 1873100000 36317 379 [] wall 10295.76 cpu 25990.36
2026-12-19T14:20:46+00:00 extend 1873200000 36317 381 [] wall 10310.43 cpu 26025.27

### 2026-12-19 14:26:26 UTC (22451 s elapsed, 63949 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.72             41.19        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:24:17+00:00 31700 kept 140728 (49146, 3571504860) wall 10176.34 cpu 9338.23
2026-12-19T14:25:48+00:00 31650 kept 140728 (49146, 3571504860) wall 10267.12 cpu 9421.27

### 2026-12-19 14:30:30 UTC (22695 s elapsed, 63705 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.28             40.73        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:30:12+00:00 extend 1877200000 36317 379 [] wall 10876.39 cpu 27453.27
2026-12-19T14:30:27+00:00 extend 1877300000 36317 380 [] wall 10891.72 cpu 27502.59

### 2026-12-19 14:35:57 UTC (23022 s elapsed, 63378 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.11             41.58        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:33:30+00:00 31400 kept 140728 (49146, 3571504860) wall 10728.94 cpu 9844.23
2026-12-19T14:35:03+00:00 31350 kept 140728 (49146, 3571504860) wall 10822.00 cpu 9928.34

### 2026-12-19 14:40:05 UTC (23271 s elapsed, 63129 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           14.9             41.36        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:39:52+00:00 extend 1881300000 36317 381 [] wall 11456.33 cpu 28926.94
2026-12-19T14:40:05+00:00 extend 1881400000 36317 380 [] wall 11469.84 cpu 28956.33

### 2026-12-19 14:45:28 UTC (23594 s elapsed, 62806 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.67             41.15        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:42:40+00:00 31100 kept 140728 (49146, 3571504860) wall 11278.97 cpu 10351.14
2026-12-19T14:44:15+00:00 31050 kept 140728 (49146, 3571504860) wall 11373.80 cpu 10435.28

### 2026-12-19 14:49:37 UTC (23842 s elapsed, 62558 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.75             41.19        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:49:17+00:00 extend 1885300000 36317 378 [] wall 12021.45 cpu 30364.52
2026-12-19T14:49:31+00:00 extend 1885400000 36317 379 [] wall 12035.58 cpu 30402.34

### 2026-12-19 14:54:59 UTC (24165 s elapsed, 62235 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.87             41.34        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:53:08+00:00 30750 kept 140728 (49146, 3571504860) wall 11907.59 cpu 10920.92
2026-12-19T14:54:39+00:00 30700 kept 140728 (49146, 3571504860) wall 11998.10 cpu 11003.92

### 2026-12-19 14:59:12 UTC (24418 s elapsed, 61982 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.51             42.01        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T14:58:58+00:00 extend 1889400000 36317 377 [] wall 12602.50 cpu 31847.69
2026-12-19T14:59:12+00:00 extend 1889500000 36317 379 [] wall 12616.73 cpu 31887.64

### 2026-12-19 15:04:31 UTC (24736 s elapsed, 61664 s left)

Project Python, affinity 8. Resume from last complete block before cutoff with
singleton_bounds.py partial 35865 48000 30243 35850 2026-12-19T19:30:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.86             41.34        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:01:43+00:00 30450 kept 140728 (49146, 3571504860) wall 12422.31 cpu 11393.06
2026-12-19T15:03:13+00:00 30400 kept 140728 (49146, 3571504860) wall 12511.85 cpu 11473.16

### 2026-12-19 15:08:43 UTC (24989 s elapsed, 61411 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.53             44.06        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:08:20+00:00 extend 1893400000 36441 379 [] wall 13164.21 cpu 33271.02
2026-12-19T15:08:34+00:00 extend 1893500000 36441 382 [] wall 13178.44 cpu 33319.97

### 2026-12-19 15:09:10 UTC (25016 s elapsed, 61384 s left)

Refinement finished at 15:07:27 UTC. Time 12766.07 s wall,
11704.88 CPU. Both CPU passes and the earlier GPU hashes agree on
the 5607 refined blocks. shared101.py bounds 3574 35280 passed.
Through 3528000000 the 503700000 omitted increments use 35263329
refinement candidates, 4630 retained and a 48689-bit upper bound.
The largest subsequent candidate bound 49146 is not a lower bound
or a meeting certificate. After the prefix run test actual meeting with
shared101.py recover 3574 35280 and a cutoff. Only the prefix worker
is active. No new jump recorded through 1893300000.

New direction for H3. Two earlier mixed prime-power values with large
coprime index factors supply the two pairs for sparse-scales.md even
when their bases are different. Try to force quadratic logarithmic
growth from every earlier subindex to n outside a small set of scales.

### 2026-12-19 15:11:13 UTC (25139 s elapsed, 61261 s left)

varying-bases.md now gives an informal restriction for H3 with both
factors large, uniform over bases. If A(n) is a prime power and n has
coprime divisors at least n^(1/(log log n)^K), two previous occupied
intervals suffice. The first gives enough growth at a divisor of
the second for that pair to give a factor y^(1-rho) at every step
of scale 2(1+rho). Summation forces quadratic logarithmic growth
with leading coefficient 1/(2 log 2) and relative loss O((log log n)^(-K))
over specified intervals, except O_K(log^2(2J)) indices among the
first J log-log intervals. Self-review checked oddness, reduced class,
shorter interval length, floor sum and the small starting-point case.
It does not control all 5q. The published prime estimate is the same
Thorner-Zaman result. First write failed on a quoting error, corrected
and read back. Prefix at 1894600000, worker 6256 still active on mask
15. Continue to 21475 with earlier command. Check the helper renewal
after 17:11:43 UTC. No other active computation.

### 2026-12-19 15:18:14 UTC (25560 s elapsed, 60840 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.24             44.77        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:17:59+00:00 extend 1898100000 36441 378 [] wall 13743.05 cpu 34797.20
2026-12-19T15:18:09+00:00 extend 1898200000 36441 380 [] wall 13753.44 cpu 34816.16

### 2026-12-19 15:27:46 UTC (26131 s elapsed, 60269 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.24             44.76        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:27:32+00:00 extend 1902700000 36441 380 [] wall 14316.87 cpu 36268.92
2026-12-19T15:27:45+00:00 extend 1902800000 36441 379 [] wall 14329.11 cpu 36295.95

### 2026-12-19 15:37:21 UTC (26707 s elapsed, 59693 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.99             44.52        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:37:05+00:00 extend 1907300000 36441 379 [] wall 14889.60 cpu 37760.27
2026-12-19T15:37:17+00:00 extend 1907400000 36441 375 [] wall 14901.23 cpu 37789.72

### 2026-12-19 15:46:53 UTC (27278 s elapsed, 59122 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.46             44.99        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:46:39+00:00 extend 1911900000 36532 381 [] wall 15463.18 cpu 39252.34
2026-12-19T15:46:49+00:00 extend 1912000000 36532 380 [] wall 15473.63 cpu 39272.75

### 2026-12-19 15:56:29 UTC (27854 s elapsed, 58546 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.42             44.96        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T15:56:12+00:00 extend 1916500000 36532 192 [[43777, 2, 77535]] wall 16036.33 cpu 40740.94
2026-12-19T15:56:24+00:00 extend 1916600000 36532 378 [] wall 16048.54 cpu 40768.00

### 2026-12-19 16:06:00 UTC (28425 s elapsed, 57975 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.67             45.21        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:05:48+00:00 extend 1921100000 36532 380 [] wall 16612.71 cpu 42228.23
2026-12-19T16:05:59+00:00 extend 1921200000 36532 382 [] wall 16623.22 cpu 42248.16

### 2026-12-19 16:15:36 UTC (29001 s elapsed, 57399 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.25             44.78        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:15:21+00:00 extend 1925700000 36674 380 [] wall 17185.72 cpu 43710.44
2026-12-19T16:15:32+00:00 extend 1925800000 36674 379 [] wall 17196.19 cpu 43729.59

### 2026-12-19 16:25:07 UTC (29572 s elapsed, 56828 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.38             43.91        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:24:54+00:00 extend 1930300000 36674 382 [] wall 17758.65 cpu 45203.19
2026-12-19T16:25:07+00:00 extend 1930400000 36674 379 [] wall 17771.32 cpu 45241.59

### 2026-12-19 16:34:43 UTC (30148 s elapsed, 56252 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.93             45.48        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:34:28+00:00 extend 1934900000 36690 192 [[43987, 2, 1]] wall 18332.52 cpu 46720.50
2026-12-19T16:34:40+00:00 extend 1935000000 36690 379 [] wall 18344.93 cpu 46743.47

### 2026-12-19 16:44:14 UTC (30719 s elapsed, 55681 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.16             44.69        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:44:04+00:00 extend 1939500000 36927 379 [] wall 18908.38 cpu 48223.56
2026-12-19T16:44:15+00:00 extend 1939600000 36927 382 [] wall 18919.07 cpu 48247.52

### 2026-12-19 16:53:50 UTC (31295 s elapsed, 55105 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           18.6             45.14        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T16:53:33+00:00 extend 1944000000 36927 380 [] wall 19478.01 cpu 49699.83
2026-12-19T16:53:46+00:00 extend 1944100000 36927 379 [] wall 19490.99 cpu 49730.02

### 2026-12-19 17:03:21 UTC (31866 s elapsed, 54534 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.56             44.09        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.02
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T17:03:12+00:00 extend 1948600000 36967 381 [] wall 20056.30 cpu 51190.78
2026-12-19T17:03:25+00:00 extend 1948700000 36967 378 [] wall 20069.91 cpu 51235.34

### 2026-12-19 17:11:45 UTC (32370 s elapsed, 54030 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.83             44.51        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.59
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences until 2026-12-20T08:12:15Z (PID 11772)

2026-12-19T17:11:40+00:00 extend 1952600000 36967 379 [] wall 20564.06 cpu 52516.38
2026-12-19T17:23:35+00:00 extend 1952700000 36967 190 [[44189, 2, 1]] wall 21279.43 cpu 52553.61

### 2026-12-19 17:23:59 UTC (33105 s elapsed, 53295 s left)

The tool host timed out while waiting for the recurrence and lost
the monitor cell. PowerShell checkpoint output was recovered. A block
took 715 seconds wall but only 37.23 seconds CPU between 17:11:40
and 17:23:35, cause unknown. The same worker 6256 continued through
1952800000, the ledger advanced and the new Awake helper PID 11772
is active to the original deadline. 17.03 GiB of RAM and 44.66 commit,
14.55 GiB GPU. No mathematical failure. Restore checkpoint monitoring
of session 33522 without starting a second writer.

### 2026-12-19 17:33:49 UTC (33694 s elapsed, 52706 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.51             44.58        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.3
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T17:33:39+00:00 extend 1957400000 36967 376 [] wall 21884.12 cpu 54113.88
2026-12-19T17:33:53+00:00 extend 1957500000 36967 379 [] wall 21897.41 cpu 54149.64

### 2026-12-19 17:43:25 UTC (34270 s elapsed, 52130 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.89             45.35        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.3
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T17:43:01+00:00 extend 1961900000 36967 190 [[44293, 2, 4]] wall 22445.30 cpu 55593.50
2026-12-19T17:43:16+00:00 extend 1962000000 36967 373 [] wall 22460.73 cpu 55631.81

### 2026-12-19 17:52:56 UTC (34841 s elapsed, 51559 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.12             44.62        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.3
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T17:52:45+00:00 extend 1966500000 36967 382 [] wall 23030.04 cpu 57116.06
2026-12-19T17:52:56+00:00 extend 1966600000 36967 374 [] wall 23040.74 cpu 57135.42

### 2026-12-19 18:02:32 UTC (35417 s elapsed, 50983 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.02              44.3        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.26
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:02:17+00:00 extend 1971000000 37065 382 [] wall 23602.04 cpu 58599.83
2026-12-19T18:02:31+00:00 extend 1971100000 37065 379 [] wall 23615.82 cpu 58644.00

### 2026-12-19 18:12:03 UTC (35989 s elapsed, 50411 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.58             44.91        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.26
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:11:55+00:00 extend 1975500000 37167 381 [] wall 24179.96 cpu 60108.88
2026-12-19T18:12:06+00:00 extend 1975600000 37167 381 [] wall 24190.76 cpu 60129.41

### 2026-12-19 18:21:39 UTC (36564 s elapsed, 49836 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.57             44.95        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.26
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:21:15+00:00 extend 1979900000 37451 383 [] wall 24739.66 cpu 61572.34
2026-12-19T18:21:35+00:00 extend 1980000000 37451 192 [[44497, 2, 12]] wall 24759.96 cpu 61609.75

### 2026-12-19 18:31:10 UTC (37136 s elapsed, 49264 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.54             44.93        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.26
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:30:59+00:00 extend 1984400000 37473 381 [] wall 25323.42 cpu 63082.92
2026-12-19T18:31:11+00:00 extend 1984500000 37473 377 [] wall 25335.79 cpu 63112.69

### 2026-12-19 18:40:46 UTC (37711 s elapsed, 48689 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.74             43.12        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:40:24+00:00 extend 1988800000 37473 382 [] wall 25888.79 cpu 64540.27
2026-12-19T18:40:39+00:00 extend 1988900000 37473 382 [] wall 25903.22 cpu 64591.83

### 2026-12-19 18:50:17 UTC (38283 s elapsed, 48117 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.56             43.98        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:50:06+00:00 extend 1993300000 37473 382 [] wall 26470.21 cpu 66049.95
2026-12-19T18:50:19+00:00 extend 1993400000 37473 193 [[44647, 2, 1440]] wall 26483.64 cpu 66087.45

### 2026-12-19 18:59:53 UTC (38858 s elapsed, 47542 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.25             43.68        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T18:59:33+00:00 extend 1997700000 37473 383 [] wall 27038.13 cpu 67536.25
2026-12-19T18:59:44+00:00 extend 1997800000 37473 383 [] wall 27049.04 cpu 67556.05

### 2026-12-19 19:09:24 UTC (39430 s elapsed, 46970 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.45             44.92        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:09:15+00:00 extend 2002200000 37473 383 [] wall 27620.12 cpu 69036.39
2026-12-19T19:09:29+00:00 extend 2002300000 37473 383 [] wall 27633.40 cpu 69071.80

### 2026-12-19 19:19:00 UTC (40005 s elapsed, 46395 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.23             44.72        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:18:36+00:00 extend 2006500000 37473 383 [] wall 28180.41 cpu 70486.22
2026-12-19T19:18:48+00:00 extend 2006600000 37473 382 [] wall 28193.11 cpu 70514.20

### 2026-12-19 19:28:31 UTC (40577 s elapsed, 45823 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.17             43.69        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:28:12+00:00 extend 2010900000 37473 194 [[44843, 2, 2]] wall 28756.52 cpu 71956.41
2026-12-19T19:28:24+00:00 extend 2011000000 37473 383 [] wall 28768.42 cpu 71983.80

### 2026-12-19 19:38:07 UTC (41152 s elapsed, 45248 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.89             44.35        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:37:51+00:00 extend 2015400000 37473 195 [[44893, 2, 55]] wall 29336.01 cpu 73477.42
2026-12-19T19:38:05+00:00 extend 2015500000 37473 383 [] wall 29349.20 cpu 73512.33

### 2026-12-19 19:47:38 UTC (41724 s elapsed, 44676 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.32             43.78        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:47:22+00:00 extend 2019800000 37473 385 [] wall 29906.92 cpu 74957.94
2026-12-19T19:47:36+00:00 extend 2019900000 37473 382 [] wall 29920.91 cpu 75004.25

### 2026-12-19 19:54:54 UTC (42159 s elapsed, 44241 s left)

The two-billion checkpoint passed continuation.py append 20000,
archive_summary.py 20000 and check_ranges.py --current --prime all.
At this checkpoint 1901777712 composite indices in the continuous
prefix and 2266042721 in the union. 3630 prime bases. At 19:54:27
the scratch ledger reached 2023100000. Next overlap starts after
2043100000. Compare all stored hashes and min gaps after the run.
Same restart command as above. The maximum limit remains 21475.
Both candidate tests at 18335 and 18507 need full Python replays.

### 2026-12-19 19:57:14 UTC (42299 s elapsed, 44101 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           19.1             43.29        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T19:56:51+00:00 extend 2024200000 37473 385 [] wall 30475.78 cpu 76446.16
2026-12-19T19:57:05+00:00 extend 2024300000 37473 383 [] wall 30489.50 cpu 76491.89

### 2026-12-19 20:06:45 UTC (42871 s elapsed, 43529 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.68             43.93        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.24
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:06:30+00:00 extend 2028600000 37474 385 [] wall 31054.54 cpu 77941.44
2026-12-19T20:06:43+00:00 extend 2028700000 37474 386 [] wall 31067.93 cpu 77977.05

### 2026-12-19 20:16:21 UTC (43446 s elapsed, 42954 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.55             44.04        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:16:04+00:00 extend 2033000000 37496 388 [] wall 31628.33 cpu 79435.02
2026-12-19T20:16:17+00:00 extend 2033100000 37496 387 [] wall 31642.08 cpu 79474.08

### 2026-12-19 20:25:52 UTC (44018 s elapsed, 42382 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.56             43.08        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:25:36+00:00 extend 2037400000 37516 194 [[45137, 2, 1]] wall 32200.58 cpu 80914.81
2026-12-19T20:25:51+00:00 extend 2037500000 37516 385 [] wall 32215.56 cpu 80966.27

### 2026-12-19 20:35:28 UTC (44594 s elapsed, 41806 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           19.4             43.95        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:35:12+00:00 extend 2041800000 37682 385 [] wall 32776.27 cpu 82411.84
2026-12-19T20:35:26+00:00 extend 2041900000 37682 385 [] wall 32790.32 cpu 82457.58

### 2026-12-19 20:44:59 UTC (45165 s elapsed, 41235 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.64             44.22        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:44:44+00:00 extend 2046100000 38019 195 [[45233, 2, 2]] wall 33348.66 cpu 83889.58
2026-12-19T20:44:57+00:00 extend 2046200000 38019 388 [] wall 33361.58 cpu 83918.20

### 2026-12-19 20:54:35 UTC (45741 s elapsed, 40659 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.88             44.48        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T20:54:20+00:00 extend 2050500000 38019 388 [] wall 33924.73 cpu 85399.83
2026-12-19T20:54:31+00:00 extend 2050600000 38019 388 [] wall 33935.78 cpu 85419.94

### 2026-12-19 21:04:06 UTC (46312 s elapsed, 40088 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          20.88             45.01        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:03:59+00:00 extend 2054900000 38019 389 [] wall 34503.57 cpu 86904.36
2026-12-19T21:04:11+00:00 extend 2055000000 38019 388 [] wall 34516.05 cpu 86927.77

### 2026-12-19 21:13:42 UTC (46888 s elapsed, 39512 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.81             39.45        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:13:23+00:00 extend 2059200000 38019 388 [] wall 35068.11 cpu 88372.42
2026-12-19T21:13:37+00:00 extend 2059300000 38019 388 [] wall 35081.97 cpu 88410.75

### 2026-12-19 21:23:13 UTC (47459 s elapsed, 38941 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           20.3             44.96        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:22:57+00:00 extend 2063600000 38019 385 [] wall 35641.62 cpu 89889.59
2026-12-19T21:23:08+00:00 extend 2063700000 38019 197 [[45427, 2, 4]] wall 35653.01 cpu 89921.19

### 2026-12-19 21:32:49 UTC (48035 s elapsed, 38365 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.11             43.86        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:32:25+00:00 extend 2067900000 38019 384 [] wall 36209.29 cpu 91360.44
2026-12-19T21:32:39+00:00 extend 2068000000 38019 386 [] wall 36223.56 cpu 91385.73

### 2026-12-19 21:42:20 UTC (48606 s elapsed, 37794 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.58             44.36        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:42:05+00:00 extend 2072300000 38019 387 [] wall 36789.70 cpu 92877.75
2026-12-19T21:42:20+00:00 extend 2072400000 38019 198 [[45523, 2, 90]] wall 36804.36 cpu 92911.27

### 2026-12-19 21:51:56 UTC (49182 s elapsed, 37218 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.47             43.26        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T21:51:38+00:00 extend 2076600000 38019 198 [[45569, 2, 19]] wall 37362.19 cpu 94351.12
2026-12-19T21:51:51+00:00 extend 2076700000 38019 386 [] wall 37375.88 cpu 94391.20

### 2026-12-19 22:01:27 UTC (49753 s elapsed, 36647 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.82             43.61        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:01:12+00:00 extend 2080900000 38019 389 [] wall 37936.88 cpu 95854.34
2026-12-19T22:01:25+00:00 extend 2081000000 38019 389 [] wall 37949.96 cpu 95887.97

### 2026-12-19 22:11:02 UTC (50327 s elapsed, 36073 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.62             44.45        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:10:42+00:00 extend 2085200000 38019 389 [] wall 38508.20 cpu 97341.45
2026-12-19T22:10:56+00:00 extend 2085300000 38019 387 [] wall 38521.88 cpu 97373.14

### 2026-12-19 22:20:33 UTC (50899 s elapsed, 35501 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.95              43.8        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:20:14+00:00 extend 2089500000 38212 388 [] wall 39080.27 cpu 98835.53
2026-12-19T22:20:26+00:00 extend 2089600000 38212 391 [] wall 39091.59 cpu 98857.92

### 2026-12-19 22:30:09 UTC (51474 s elapsed, 34926 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.27             43.11        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:29:47+00:00 extend 2093800000 38269 199 [[45757, 2, 7]] wall 39652.76 cpu 100313.39
2026-12-19T22:30:02+00:00 extend 2093900000 38269 389 [] wall 39667.54 cpu 100363.88

### 2026-12-19 22:39:40 UTC (52046 s elapsed, 34354 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.77             44.71        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:39:31+00:00 extend 2098100000 38269 390 [] wall 40236.50 cpu 101838.20
2026-12-19T22:39:42+00:00 extend 2098200000 38269 387 [] wall 40247.74 cpu 101858.66

### 2026-12-19 22:49:16 UTC (52622 s elapsed, 33778 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.36             44.19        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:48:56+00:00 extend 2102300000 38269 388 [] wall 40802.20 cpu 103305.92
2026-12-19T22:49:10+00:00 extend 2102400000 38269 390 [] wall 40815.38 cpu 103338.72

### 2026-12-19 22:58:48 UTC (53193 s elapsed, 33207 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.98              43.8        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T22:58:33+00:00 extend 2106600000 38269 391 [] wall 41378.43 cpu 104794.19
2026-12-19T22:58:46+00:00 extend 2106700000 38269 388 [] wall 41392.25 cpu 104830.41

### 2026-12-19 23:08:23 UTC (53769 s elapsed, 32631 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.85             43.69        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:08:07+00:00 extend 2110900000 38269 391 [] wall 41952.50 cpu 106306.62
2026-12-19T23:08:19+00:00 extend 2111000000 38269 387 [] wall 41964.67 cpu 106335.84

### 2026-12-19 23:17:55 UTC (54340 s elapsed, 32060 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          19.35             44.23        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:17:34+00:00 extend 2115100000 38269 388 [] wall 42520.32 cpu 107768.70
2026-12-19T23:17:47+00:00 extend 2115200000 38269 390 [] wall 42532.93 cpu 107802.81

### 2026-12-19 23:27:30 UTC (54916 s elapsed, 31484 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.75             43.67        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:27:10+00:00 extend 2119400000 38269 389 [] wall 43095.92 cpu 109271.00
2026-12-19T23:27:24+00:00 extend 2119500000 38269 388 [] wall 43110.27 cpu 109315.78

### 2026-12-19 23:37:02 UTC (55487 s elapsed, 30913 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.16             43.09        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:36:44+00:00 extend 2123700000 38375 392 [] wall 43669.79 cpu 110782.73
2026-12-19T23:36:55+00:00 extend 2123800000 38375 390 [] wall 43681.15 cpu 110803.34

### 2026-12-19 23:46:37 UTC (56063 s elapsed, 30337 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.95             43.92        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:46:13+00:00 extend 2127900000 38562 390 [] wall 44239.14 cpu 112267.91
2026-12-19T23:46:30+00:00 extend 2128000000 38562 386 [] wall 44256.14 cpu 112298.69

### 2026-12-19 23:56:09 UTC (56634 s elapsed, 29766 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.37             43.34        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-19T23:55:56+00:00 extend 2132200000 38574 389 [] wall 44822.16 cpu 113772.41
2026-12-19T23:56:11+00:00 extend 2132300000 38627 391 [] wall 44837.05 cpu 113824.00

### 2026-12-20 00:05:44 UTC (57210 s elapsed, 29190 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.55             43.55        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T00:05:24+00:00 extend 2136300000 38868 387 [] wall 45389.50 cpu 115236.67
2026-12-20T00:05:36+00:00 extend 2136400000 38868 389 [] wall 45402.26 cpu 115263.55

### 2026-12-20 00:15:16 UTC (57781 s elapsed, 28619 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.76             43.75        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T00:14:55+00:00 extend 2140500000 38940 388 [] wall 45960.76 cpu 116731.05
2026-12-20T00:15:06+00:00 extend 2140600000 38940 390 [] wall 45972.23 cpu 116752.72

### 2026-12-20 00:24:51 UTC (58357 s elapsed, 28043 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
continuation.py extend 21475 2026-12-20T06:45:00Z --gpu

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          18.38              43.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.22
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T00:24:27+00:00 extend 2144700000 38940 389 [] wall 46533.25 cpu 118228.25
2026-12-20T00:24:39+00:00 extend 2144800000 38940 390 [] wall 46544.74 cpu 118250.92

### 2026-12-20 00:31:22 UTC (58748 s elapsed, 27652 s left)

Prefix stage completed 00:30:39 UTC, wall 46905.08 CPU 119188.53 s.
continuation.py append, match and check 21475 passed. 10735 summary
and 1328 gcd rows. archive_summary.py 21475, extended_bounds.py 21475,
check_ranges.py --current --prime all and block_counts.py
2026-12-20T00:35:00Z --added passed. The --added subtotal is historical.
Through 2147500000 there are 2042401644 composites and 105098355 primes,
4792 prime squares, jumps [10,25]. 3741 prime bases and j>=13871 at
5q, with t>=j+13. 970 overlaps including 942 newly overlapping blocks
matched. Union 2316856527 composites (increase 333609808 before the
next recovery). Five ranges remain outside the prefix. No discovery
claim. Next recover 3574057633 from two bounding seeds. If successful
confirm its recurrence and try 3586477781 using the recovered seed.
Project Python, mask 15. .\lab.cmd Memory -PlannedGiB 47 and GPU first.
& $py "$dir/shared101.py" recover 3574 35280 2026-12-20T07:40:00Z

### 2026-12-20 00:42:54 UTC (59440 s elapsed, 26960 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.38              41.3        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T00:42:36+00:00 35308 48373 48689 meet 0 wall 668.15 cpu 1538.58
2026-12-20T00:42:53+00:00 35309 48373 48689 meet 0 wall 684.33 cpu 1567.91

### 2026-12-20 00:52:25 UTC (60011 s elapsed, 26389 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          12.85             39.77        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T00:52:09+00:00 35334 48373 48689 meet 0 wall 1240.73 cpu 2790.30
2026-12-20T00:52:28+00:00 35335 48373 48689 meet 0 wall 1259.77 cpu 2854.83

### 2026-12-20 01:02:01 UTC (60587 s elapsed, 25813 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.19             38.11        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 4
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:01:03+00:00 35359 48394 48689 meet 0 wall 1774.28 cpu 3988.73
2026-12-20T01:01:48+00:00 35360 48394 48689 meet 0 wall 1819.37 cpu 4072.39

### 2026-12-20 01:11:32 UTC (61158 s elapsed, 25242 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.49              38.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:11:00+00:00 35386 48446 48689 meet 0 wall 2371.22 cpu 5337.23
2026-12-20T01:11:16+00:00 35387 48480 48689 meet 0 wall 2387.47 cpu 5366.75

### 2026-12-20 01:21:08 UTC (61734 s elapsed, 24666 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.13             38.04        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:20:49+00:00 35412 48537 48689 meet 0 wall 2960.69 cpu 6600.33
2026-12-20T01:21:08+00:00 35413 48537 48689 meet 0 wall 2980.12 cpu 6646.66

### 2026-12-20 01:30:39 UTC (62305 s elapsed, 24095 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.25             38.16        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:30:03+00:00 35438 48602 48689 meet 0 wall 3514.48 cpu 7873.91
2026-12-20T01:30:19+00:00 35439 48602 48689 meet 0 wall 3530.73 cpu 7903.38

### 2026-12-20 01:40:15 UTC (62881 s elapsed, 23519 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.48             38.38        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:39:51+00:00 35464 48602 48689 meet 0 wall 4102.74 cpu 9141.88
2026-12-20T01:40:12+00:00 35465 48602 48689 meet 0 wall 4123.51 cpu 9208.72

### 2026-12-20 01:49:46 UTC (63452 s elapsed, 22948 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.16             38.07        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:49:24+00:00 35491 48621 48689 meet 0 wall 4675.65 cpu 10494.41
2026-12-20T01:49:42+00:00 35492 48621 48689 meet 0 wall 4693.84 cpu 10534.83

### 2026-12-20 01:59:22 UTC (64028 s elapsed, 22372 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          13.78             40.69        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T01:58:52+00:00 35518 48690 48690 meet 3551800001 wall 5243.40 cpu 11818.09
2026-12-20T01:59:08+00:00 35519 48690 48690 meet 3551900001 wall 5259.71 cpu 11847.72

### 2026-12-20 02:08:53 UTC (64599 s elapsed, 21801 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           11.2             38.09        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:08:41+00:00 35545 48767 48767 meet 3554500001 wall 5832.27 cpu 13159.75
2026-12-20T02:08:58+00:00 35546 48771 48771 meet 3554600001 wall 5849.42 cpu 13205.89

### 2026-12-20 02:18:29 UTC (65175 s elapsed, 21225 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.49              38.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:18:12+00:00 35571 48771 48771 meet 3557100001 wall 6404.17 cpu 14438.83
2026-12-20T02:18:29+00:00 35572 48771 48771 meet 3557200001 wall 6420.40 cpu 14468.42

### 2026-12-20 02:28:00 UTC (65746 s elapsed, 20654 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.47             38.39        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:27:30+00:00 35596 48771 48771 meet 3559600001 wall 6961.38 cpu 15639.81
2026-12-20T02:27:49+00:00 35597 48771 48771 meet 3559700001 wall 6981.09 cpu 15707.31

### 2026-12-20 02:37:36 UTC (66322 s elapsed, 20078 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.19             38.11        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:37:14+00:00 35622 48771 48771 meet 3562200001 wall 7545.36 cpu 16897.58
2026-12-20T02:37:32+00:00 35623 48771 48771 meet 3562300001 wall 7563.67 cpu 16951.42

### 2026-12-20 02:47:07 UTC (66893 s elapsed, 19507 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           9.99             36.88        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:46:41+00:00 35649 48771 48771 meet 3564900001 wall 8112.23 cpu 18278.16
2026-12-20T02:46:58+00:00 35650 48771 48771 meet 3565000001 wall 8129.98 cpu 18319.62

### 2026-12-20 02:56:43 UTC (67469 s elapsed, 18931 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.06             37.97        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T02:55:59+00:00 35675 48771 48771 meet 3567500001 wall 8670.78 cpu 19512.53
2026-12-20T02:56:37+00:00 35676 48771 48771 meet 3567600001 wall 8708.25 cpu 19576.39

### 2026-12-20 03:06:14 UTC (68040 s elapsed, 18360 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          10.55             37.44        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:05:45+00:00 35701 48821 48821 meet 3570100001 wall 9256.22 cpu 20813.08
2026-12-20T03:06:05+00:00 35702 48821 48821 meet 3570200001 wall 9276.29 cpu 20860.56

### 2026-12-20 03:15:50 UTC (68616 s elapsed, 17784 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
shared101.py recover 3574 35280 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.46             38.38        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:14:56+00:00 35727 48914 48914 meet 3572700001 wall 9807.19 cpu 22070.23
2026-12-20T03:15:37+00:00 35728 48914 48914 meet 3572800001 wall 9849.02 cpu 22131.73

### 2026-12-20 03:20:27 UTC (68892 s elapsed, 17508 s left)

High recovery finished at 03:19:59. 10110.53 wall and 22717.83 CPU
seconds. The bounds meet at 3550086540. shared101.py write, match,
check 3574 35280 passed. 240 complete blocks from 3550100001 through
3574100000 give 22908589 more composites. Term at 3574057633
has 48914 bits, is 1 mod 72. recovered_limit.py 6 extended found
no new obstruction among 256 maximal pairs. 16 cases need the term
at 3586477781 next. adjacent101.py seed 3586 matched. check_ranges.py
--latest gives 2339765116 distinct composite checks. No conclusion on gaps.
Next from project root on affinity 15 with 47 GiB host, 1 GiB device plan
& $py "$dir/adjacent101.py" recover 3586 2026-12-20T07:40:00Z

### 2026-12-20 03:30:44 UTC (69509 s elapsed, 16891 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 3586 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          10.02             36.92        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:30:23+00:00 35763 48914 48914 meet 3576300001 wall 594.34 cpu 1242.20
2026-12-20T03:30:40+00:00 35764 48914 48914 meet 3576400001 wall 611.25 cpu 1283.50

### 2026-12-20 03:40:20 UTC (70085 s elapsed, 16315 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 3586 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.46             38.11        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:39:30+00:00 35788 48914 48914 meet 3578800001 wall 1141.58 cpu 2453.92
2026-12-20T03:39:46+00:00 35789 48914 48914 meet 3578900001 wall 1157.90 cpu 2483.53

### 2026-12-20 03:49:51 UTC (70656 s elapsed, 15744 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 3586 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.36             37.99        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:49:17+00:00 35814 48914 48914 meet 3581400001 wall 1728.26 cpu 3715.34
2026-12-20T03:49:35+00:00 35815 48914 48914 meet 3581500001 wall 1746.95 cpu 3776.78

### 2026-12-20 03:59:27 UTC (71232 s elapsed, 15168 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 3586 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          11.27             37.91        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T03:58:27+00:00 35839 48914 48914 meet 3583900001 wall 2278.32 cpu 4909.73
2026-12-20T03:59:11+00:00 35840 48914 48914 meet 3584000001 wall 2323.06 cpu 4993.50

### 2026-12-20 04:08:34 UTC (71780 s elapsed, 14620 s left)

The 3586 continuation finished at 04:07:55 UTC with 2846.38 s
wall and 6132.12 CPU. The first adjacent101.py write 3586 audit
wrongly took the LCM of every value returned by lookup, which
includes the earlier table. Selected exactly the two proper cofactor
terms at n/59 and n/101 and added the index and predecessor checks.
write, match and check then passed. Both terms have 48914 bits and
their gcd is one. recovered_limit.py 7 extended checked 266 maximal
pairs. All 103 previously unresolved cases now fail through 3850234836
and 89 fail through 4474597242. No new exclusion. The full interval
3550100001..3586500000 adds 34745109 composites. check_ranges.py
--latest reached 2351601636 in the union. Next use the seed already
checked at 2322700000, mask 15, 45 GiB host plan.
& $py "$dir/adjacent101.py" recover 2348 2026-12-20T07:40:00Z

### 2026-12-20 04:11:58 UTC (71984 s elapsed, 14416 s left)

Updated reproduce.md with the compiler flags, pilot and main refinement
boundaries, continuation, recovery and audit commands for the new stages.
Still running adjacent101.py recover 2348 2026-12-20T07:40:00Z.
Both trajectories agree at the end of block 23235. Await completion,
then write, match, check and run next_cutoffs.py 3. The remaining
target 2661 and selected Python replays are pending.

### 2026-12-20 04:21:32 UTC (72558 s elapsed, 13842 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.36             43.02        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T04:21:07+00:00 23273 40162 40162 meet 2327300001 wall 751.16 cpu 1828.36
2026-12-20T04:21:20+00:00 23274 40162 40162 meet 2327400001 wall 764.57 cpu 1861.97

### 2026-12-20 04:31:03 UTC (73129 s elapsed, 13271 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.24              43.9        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T04:30:55+00:00 23313 40162 40162 meet 2331300001 wall 1339.66 cpu 3319.33
2026-12-20T04:31:08+00:00 23314 40162 40162 meet 2331400001 wall 1352.66 cpu 3346.78

### 2026-12-20 04:40:39 UTC (73705 s elapsed, 12695 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.13             43.78        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T04:40:07+00:00 23351 40162 40162 meet 2335100001 wall 1891.74 cpu 4750.73
2026-12-20T04:40:26+00:00 23352 40162 40162 meet 2335200001 wall 1910.31 cpu 4785.98

### 2026-12-20 04:50:10 UTC (74276 s elapsed, 12124 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.93             43.58        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T04:49:58+00:00 23391 40162 40162 meet 2339100001 wall 2482.03 cpu 6248.12
2026-12-20T04:50:14+00:00 23392 40162 40162 meet 2339200001 wall 2498.71 cpu 6274.69

### 2026-12-20 04:59:46 UTC (74851 s elapsed, 11549 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.59             43.23        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T04:59:18+00:00 23429 40162 40162 meet 2342900001 wall 3042.51 cpu 7679.50
2026-12-20T04:59:35+00:00 23430 40162 40162 meet 2343000001 wall 3059.23 cpu 7706.06

### 2026-12-20 05:09:17 UTC (75423 s elapsed, 10977 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2348 2026-12-20T07:40:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.25             43.91        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T05:08:56+00:00 23468 40343 40343 meet 2346800001 wall 3620.64 cpu 9121.05
2026-12-20T05:09:11+00:00 23469 40343 40343 meet 2346900001 wall 3635.68 cpu 9165.30

### 2026-12-20 05:13:24 UTC (75669 s elapsed, 10731 s left)

Block 23486 finished in 3868.39 s wall, 9758.81 s CPU.
adjacent101.py write, match and check 2348 agreed. All 259 blocks
are complete, adding 24699808 composites. The 40343-bit term at
2348595131 is 30 mod 72 and coprime to the term at 59^5.
next_cutoffs.py 3 increased the 59^29 failed bound to 4697190261.
No new exclusion. check_ranges.py --latest has union 2376301444.
Next use 45 GiB planned and mask 15 to reach the remaining operand.
& $py "$dir/adjacent101.py" recover 2661 2026-12-20T07:43:00Z

### 2026-12-20 05:15:13 UTC (75778 s elapsed, 10622 s left)

Extended the finite obstruction for 59^i 101^j in smooth101.md.
The new obstruction routine in recovered_limit.py 7 extended passed.
The five maximal products below 59*101^4 cover all 19 divisors
including 1 and have term residues 8, 29, 16, 44, 16 mod 72.
Thus for the existing factorial progression the crossed-divisor
test fails even for d through 6139563658 and e below the certified
prime P. This is a limitation of that test. No unit jump follows.
Worker adjacent101.py recover 2661 2026-12-20T07:43:00Z is active.

### 2026-12-20 05:24:49 UTC (76354 s elapsed, 10046 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.05              41.7        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T05:24:35+00:00 26177 42042 42042 meet 2617700001 wall 669.81 cpu 1680.70
2026-12-20T05:24:48+00:00 26178 42042 42042 meet 2617800001 wall 683.02 cpu 1704.69

### 2026-12-20 05:34:20 UTC (76926 s elapsed, 9474 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.44              42.1        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T05:33:58+00:00 26212 42314 42314 meet 2621200001 wall 1232.58 cpu 3095.84
2026-12-20T05:34:15+00:00 26213 42314 42314 meet 2621300001 wall 1249.88 cpu 3151.11

### 2026-12-20 05:43:56 UTC (77501 s elapsed, 8899 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.19             43.86        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T05:43:36+00:00 26248 42445 42445 meet 2624800001 wall 1811.21 cpu 4579.72
2026-12-20T05:43:53+00:00 26249 42445 42445 meet 2624900001 wall 1828.32 cpu 4642.70

### 2026-12-20 05:53:27 UTC (78072 s elapsed, 8328 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          14.82             41.49        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.5
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T05:53:02+00:00 26283 42524 42524 meet 2628300001 wall 2376.53 cpu 6029.61
2026-12-20T05:53:16+00:00 26284 42524 42524 meet 2628400001 wall 2391.14 cpu 6065.86

### 2026-12-20 06:03:03 UTC (78648 s elapsed, 7752 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.95             42.67        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.52
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:02:27+00:00 26318 42617 42617 meet 2631800001 wall 2942.13 cpu 7458.56
2026-12-20T06:02:44+00:00 26319 42617 42617 meet 2631900001 wall 2959.27 cpu 7516.64

### 2026-12-20 06:12:34 UTC (79219 s elapsed, 7181 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.22              42.7        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.52
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:12:20+00:00 26354 42667 42667 meet 2635400001 wall 3534.81 cpu 8963.59
2026-12-20T06:12:36+00:00 26355 42667 42667 meet 2635500001 wall 3550.64 cpu 9012.45

### 2026-12-20 06:22:09 UTC (79795 s elapsed, 6605 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.68             41.88        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:21:45+00:00 26389 42739 42739 meet 2638900001 wall 4099.80 cpu 10425.47
2026-12-20T06:22:00+00:00 26390 42739 42739 meet 2639000001 wall 4114.69 cpu 10463.66

### 2026-12-20 06:31:41 UTC (80366 s elapsed, 6034 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          15.95             42.42        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:31:30+00:00 26425 42739 42739 meet 2642500001 wall 4684.50 cpu 11910.20
2026-12-20T06:31:44+00:00 26426 42739 42739 meet 2642600001 wall 4699.00 cpu 11943.84

### 2026-12-20 06:41:16 UTC (80942 s elapsed, 5458 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.08             42.39        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:40:58+00:00 26460 42755 42755 meet 2646000001 wall 5253.13 cpu 13368.88
2026-12-20T06:41:12+00:00 26461 42755 42755 meet 2646100001 wall 5267.20 cpu 13406.22

### 2026-12-20 06:50:48 UTC (81513 s elapsed, 4887 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          16.29             42.31        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:50:15+00:00 26495 42813 42813 meet 2649500001 wall 5809.68 cpu 14830.25
2026-12-20T06:50:40+00:00 26496 42813 42813 meet 2649600001 wall 5834.65 cpu 14869.20

### 2026-12-20 07:00:23 UTC (82089 s elapsed, 4311 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           18.5             41.91        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.47
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T06:59:59+00:00 26531 42947 42947 meet 2653100001 wall 6394.14 cpu 16336.30
2026-12-20T07:00:19+00:00 26532 42947 42947 meet 2653200001 wall 6413.48 cpu 16373.14

### 2026-12-20 07:09:55 UTC (82660 s elapsed, 3740 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
             19             42.56        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T07:09:29+00:00 26566 42948 42948 meet 2656600001 wall 6963.39 cpu 17769.77
2026-12-20T07:09:46+00:00 26567 42948 42948 meet 2656700001 wall 6980.90 cpu 17830.45

### 2026-12-20 07:19:30 UTC (83236 s elapsed, 3164 s left)

Project Python, affinity 15. Resume from last complete block before cutoff with
adjacent101.py recover 2661 2026-12-20T07:43:00Z

AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          17.94             41.53        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

2026-12-20T07:19:06+00:00 26601 42948 42948 meet 2660100001 wall 7540.78 cpu 19245.25
2026-12-20T07:19:19+00:00 26602 42948 42948 meet 2660200001 wall 7554.11 cpu 19269.72

### 2026-12-20 07:22:49 UTC (83434 s elapsed, 2966 s left)

Completed through block 26613 at 07:22:04 UTC, 7719.04 s wall
19681.77 CPU. adjacent101.py write, match and check 2661 passed.
Added 45215656 composite steps. The term at e=2661218842 is 42
mod 72. next_cutoffs.py 4 gave a NEW EXCLUSION at 11*73^74.
My first stand-alone small-term check incorrectly initialized A(2)
by the general recurrence and got A(11)=11. Corrected to the defining
seeds 1 and 3. Exact small-term replay gives A(11)=22 and gcd 2.
Direct 11*73^74 mod e = 1. Period 665304710 = 2*5*7*9504353.
The corresponding four reduced powers give residues 2661218841,
1863176793, 2635543397 and 2619180157. Thus this entire progression
is excluded conditional on the large term. 50 still unresolved.
check_ranges.py --latest and block_counts.py 2026-12-20T08:09:00Z
--since-17033 agree on 2421517100 distinct composite indices, adding
438270381. Minimum new gap at 44089^2. Python integer replay of
the decisive block comes first. Then check three other isolated
targets, two prefix operands, the minimum and the last prefix block.

### 2026-12-20 07:22:49 UTC (83435 s elapsed, 2965 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z 2661
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.73             55.56        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:25:10 UTC (83576 s elapsed, 2824 s left), replay 2661 exit 0
Through 2661299999 wall 137.62 cpu 158.64
Done 2661300000 4554 primes 4 selected terms wall 137.84 cpu 158.86

### 2026-12-20 07:25:10 UTC (83576 s elapsed, 2824 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z 2348
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.73             55.58        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

### 2026-12-20 07:26:32 UTC (83658 s elapsed, 2742 s left)

The Python replay of 2661 matched the entire block and all four selected
terms. Added the conditional eleven_73_progression proof to Proof.lean
for testing after the replays. Its parity premise stays numerical.
Added new count paths in joint97.py and audit_joint.py for a density
comparison. audit_cutoffs.py and audit_cutoffs.py --extended passed
with 2119 and 2143 negative pairs respectively. Updated cutoff97.md,
bridges.md, problem.md and queue.md. The first combined patch missed
the ordering in problem.md, so rewrote the designated sections and
checked them separately. The next cutoff is 3209158922 at 17*73^99.

07:27:18 UTC (83703 s elapsed, 2697 s left), replay 2348 exit 0
Through 2348599999 wall 123.54 cpu 141.98
Done 2348600000 4569 primes 4 selected terms wall 123.74 cpu 142.19

### 2026-12-20 07:27:18 UTC (83703 s elapsed, 2697 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z 3574
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           54.7             55.54        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:30:20 UTC (83886 s elapsed, 2514 s left), replay 3574 exit 0
Through 3574099999 wall 174.49 cpu 207.86
Done 3574100000 4491 primes 4 selected terms wall 174.73 cpu 208.11

### 2026-12-20 07:30:20 UTC (83886 s elapsed, 2514 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z 3586
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
           54.7             55.55        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:33:19 UTC (84064 s elapsed, 2336 s left), replay 3586 exit 0
Through 3586499999 wall 174.63 cpu 208.20
Done 3586500000 4531 primes 4 selected terms wall 174.88 cpu 208.45

### 2026-12-20 07:33:19 UTC (84064 s elapsed, 2336 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 18335
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.71             55.55        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:35:07 UTC (84172 s elapsed, 2228 s left), replay 18335 exit 0
Minimum gap and index 78640297135055178929977106247893110742725509958130364021669103564152026340185899102146996904056901732227104144937 1833416239
Done 1833500000 4767 primes 4 selected terms wall 104.14 cpu 117.73

### 2026-12-20 07:35:07 UTC (84172 s elapsed, 2228 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 18507
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.71             55.55        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 1
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:36:55 UTC (84280 s elapsed, 2120 s left), replay 18507 exit 0
Minimum gap and index 4260380964419638686198949026853871965401189453654034503522 1850634361
Done 1850700000 4698 primes 4 selected terms wall 104.43 cpu 117.97

### 2026-12-20 07:36:55 UTC (84280 s elapsed, 2120 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 19439
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.71             55.56        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:38:45 UTC (84391 s elapsed, 2009 s left), replay 19439 exit 0
Minimum gap and index 19979034294266658370635715954076912571225892809988583131 1943839921
Done 1943900000 4596 primes 0 selected terms wall 106.95 cpu 123.17

### 2026-12-20 07:38:45 UTC (84391 s elapsed, 2009 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 21475
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.71             55.56        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:40:44 UTC (84510 s elapsed, 1890 s left), replay 21475 exit 0
Minimum gap and index 3985393309515631469965887844165675917074690676647406170979432318556687868316835925643834619678941779297641294084383872 2147471369
Done 2147500000 4651 primes 0 selected terms wall 115.32 cpu 134.30

### 2026-12-20 07:40:54 UTC (84519 s elapsed, 1881 s left)

All eight Python replays finished successfully. The small gap at
1943839921 and all six groups of four terms matched. Begin verification
of the conditional progression theorem on top of the earlier 148.
.\lab.cmd Verify oeis-a211384 -PlannedGiB 22 *> .local/a211384-dec16/dec20-0741.txt

### 2026-12-20 07:42:00 UTC (84585 s elapsed, 1815 s left)

Public status refresh 07:41 UTC. The Left to Solve public page still
states the open problem at https://lefttosolve.com/p/oeis-a211384.
Invoke-RestMethod on https://wiki.lefttosolve.com/api/frontier/oeis-a211384
reported five open needed leaves, zero ready. The root and all five node
IDs under https://lefttosolve.com/api/problems/ returned null solution
fields. Direct web opens of OEIS A211384 and its internal page failed,
so the earlier indexed copy is still the latest OEIS evidence here.
Updated problem.md and the replay details in bridges.md. Verification
is running on four logical processors, 53.81 GiB free at last check.

### 2026-12-20 07:44:06 UTC (84712 s elapsed, 1688 s left)

Local Lean 4.36.0 Verify completed at 07:43:32 UTC with exit 0.
Checked the exact type of Lowell.eleven_73_progression. It needs only
2 dividing A(2661218842) to exclude unit jumps at 11*73^(74+665304710*j)
for every natural j. Its reported axioms are propext, Classical.choice
and Quot.sound. audit_types.py .local/a211384-dec16/dec20-0741.txt
matched all 149 type and axiom reports after updating lean-audit.md.
No proof of the parity premise in Lean. Next check the joint arithmetic
with 4 logical CPUs, 5 GiB planned, one worker at a time.
& $py "$dir/joint97.py" extended 50000 5000000 2026-12-20T07:54:00Z
& $py "$dir/audit_joint.py" extended 2026-12-20T07:54:00Z

### 2026-12-20 07:48:22 UTC (84967 s elapsed, 1433 s left)

Both joint counts exited 0. In extended mode joint97.py has
2552 extra classes for 11*73^k and a fraction upper bound of
0.247680731. audit_joint.py verified 40922 operands, 20 of them
above 50 million, 57160 rows and 7363 extra classes across all
four mixed families. The two counts agree in all four rows.
The upper coefficients 0.212737751 and 0.569276674 are unchanged
at nine decimal places. Next use replay101.py 2026-12-20T08:07:00Z
--block with the first new block, two archive boundaries and
the start and end blocks of the overlapping ranges. Block 21475
has already passed, leaving six checks.

### 2026-12-20 07:48:22 UTC (84967 s elapsed, 1433 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 17034
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.37             55.38        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:50:02 UTC (85068 s elapsed, 1332 s left), replay 17034 exit 0
Minimum gap and index 2270628421554005560490058807183474563580388370607084789400312130724813468450716600694665149148798296711205519444 1703369501
Done 1703400000 4759 primes 0 selected terms wall 97.07 cpu 110.02

### 2026-12-20 07:50:02 UTC (85068 s elapsed, 1332 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 18000
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.38              55.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

### 2026-12-20 07:50:18 UTC (85084 s elapsed, 1316 s left)

The next missing e for 17*73^99 factors as 2*1604579461.
audit_cutoffs.terms() contains A(2) and the 34035-bit prime-index
term, which is 1 modulo 72. The two maximal index divisors below e
are 17*73^4 and 73^5 with term residues 65 and 1 modulo 72. Their
terms are odd. No parity shortcut like the one at exponent 74.
Existing partial-refine-35865-35850-48000.jsonl has no retained
candidate between blocks 30243 and 32092, which does not ensure a
meeting. After completing replays, test a lower threshold for this
region. The earlier joint counts are now in joint-periods.md.

07:51:49 UTC (85174 s elapsed, 1226 s left), replay 18000 exit 0
Minimum gap and index 648745768841521918234273173650761227974864943292766699634467064816397842896902690895503639148491903981822778785285 1799923057
Done 1800000000 4790 primes 0 selected terms wall 102.81 cpu 116.16

### 2026-12-20 07:51:49 UTC (85174 s elapsed, 1226 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 18001
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.39              55.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:53:35 UTC (85280 s elapsed, 1120 s left), replay 18001 exit 0
Minimum gap and index 43570497261973272251658642609707861059835336964044301705956657842586541866479601488208023638193176667376796532629 1800069919
Done 1800100000 4721 primes 0 selected terms wall 102.81 cpu 116.25

### 2026-12-20 07:53:35 UTC (85280 s elapsed, 1120 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 20432
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.38             55.39        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:55:30 UTC (85395 s elapsed, 1005 s left), replay 20432 exit 0
Minimum gap and index 276815343275552278409957456942367308162617307519956744871591764542554041818432343126442050976073408639824415947732546 2043110801
Done 2043200000 4647 primes 0 selected terms wall 111.17 cpu 129.28

### 2026-12-20 07:55:30 UTC (85395 s elapsed, 1005 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 21248
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.39              55.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:57:27 UTC (85513 s elapsed, 887 s left), replay 21248 exit 0
Minimum gap and index 5169803211116514354032273315040664876531964005803059655826844812779839298025610554336764988249415314036882769290128430 2124798233
Done 2124800000 4651 primes 0 selected terms wall 113.94 cpu 133.08

### 2026-12-20 07:57:27 UTC (85513 s elapsed, 887 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:07:00Z --block 21351
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.39             55.41        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 2
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

07:59:26 UTC (85631 s elapsed, 769 s left), replay 21351 exit 0
Minimum gap and index 289387230099114504243347519788317772469169562164334489152845191556694606730792458535874433939190080891953109301843498 2135025589
Done 2135100000 4617 primes 0 selected terms wall 115.09 cpu 134.19

### 2026-12-20 07:59:38 UTC (85643 s elapsed, 757 s left)

Six boundary replays all passed. Fourteen blocks now have an
additional Python recurrence check. Updated resume.md with the new
audit and results. Pilot the existing GPU-bound refinement over the
92 blocks finishing at 32092, host plan 40 GiB, mask 15.
& $py "$dir/singleton_bounds.py" partial 35865 45600 32000 32092 2026-12-20T08:08:30Z
These are bounds only, no extra terms or verified composite indices.

### 2026-12-20 08:03:13 UTC (85859 s elapsed, 541 s left)

Partial refinement at threshold 45600 over blocks 32000..32091
(zero based) completed in 199.20 s wall, 220.73 s CPU. Two orders
and GPU hashes matched. 1103335 candidates checked, 97824 retained,
97347 retained below the target. Extended the probe to accept indices
up to 3586500000. Try exact LCM checks for the three highest bounds.
All earlier operands fit the continuous prefix. Use mask 15, 46 GiB.
& $py "$dir/singleton_bridge.py" probe 2 2026-12-20T08:08:45Z 3207564360 3207298710 3209155950
The pilot is for planning only. No extension of verified intervals.

### 2026-12-20 08:06:35 UTC (86061 s elapsed, 339 s left)

The 22 operand blocks for the top three pilot estimates were checked.
singleton_bridge.py probe 2 finished in 191.10 s wall, 231.94 s CPU.
Exact lengths at 3207564360, 3207298710, 3209155950 were 46906, 46758,
46796 versus 47130, 47080, 47072. No determination of the target term.
Final checks from resume.md plus continuation.py check 21475,
cutoff_prime.py check, adjacent101.py match 2348, 2661 and 3586
and shared101.py match 3574 35280. Recheck the saved Lean report.

### 2026-12-20 08:07:21 UTC (86106 s elapsed, 294 s left)

Final verification commands in resume.md and extra checks above all
exited 0. The ordered prefix digest is ffa628d873ca2e7b8583f0294d689a65f4849622982c73c0404884a212caafd4.
All 167 Python files parse, checked links resolve and git diff --check
passed. Two additional Python replays will check the block containing
the largest prime square in the prefix (46337^2), and the last entire
input block used by the high scan (ceil(35865/2)). After those, check
the handoff and stop Awake by the original deadline.

### 2026-12-20 08:07:21 UTC (86107 s elapsed, 293 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:11:43Z --block 21472
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.36             55.38        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

08:09:20 UTC (86226 s elapsed, 174 s left), replay 21472 exit 0
Minimum gap and index 51931374835818349525517105904935326717736221406210419906724460 2147117569
Done 2147200000 4675 primes 0 selected terms wall 115.23 cpu 134.36

### 2026-12-20 08:09:20 UTC (86226 s elapsed, 174 s left)

Python replay from authenticated inputs, affinity 15.
& .\.local\venv\Scripts\python.exe "campaigns/oeis-a211384-divisibility-sequences/replay101.py" 2026-12-20T08:11:43Z --block 17933
AvailableRamGiB CommitHeadroomGiB WorkerReady
--------------- ----------------- -----------
          54.38              55.4        True
Index       : 0
Device      : NVIDIA GeForce RTX 5080
FreeGiB     : 14.51
LoadPercent : 0
MemoryReady : True
Active for oeis-a211384-divisibility-sequences

08:11:06 UTC (86331 s elapsed, 69 s left), replay 17933 exit 0
Minimum gap and index 806673748500536505833399072526373882092693915828683937846671056290222990931044610892918446684405273230734495374687 1793224393
Done 1793300000 4699 primes 0 selected terms wall 102.47 cpu 115.86

### 2026-12-20 08:11:37 UTC (86362 s elapsed, 38 s left)

Both final replays passed. Verified all 16 exit codes and local
transcripts. The minimum for block 21472 coincides with the stored
prime-square residue at 46337^2. Recounting the six disjoint ranges
plus prefix gives 2421517100. Local links, Python syntax and git
diff --check passed after the final handoff edits. No Python,
Lean or Lake worker remained at 08:11:30 UTC. The last pilot and
next missing term are recorded in resume.md and reproduce.md.
No solution of H3 or the root, no external submission or paid call.
Release the campaign helper, then confirm inactive.

SHA-256 of the eight new or extended data files as saved locally

~~~text
6f58cfad524e80ded51da9015251548d10e2bfe69651b93e3966423e5679d93c  continuation.csv
f858827b51e9c57e101a33b72efb1582ae96fa2583dfc98c409f339a0b1168b3  continuation-gcd.csv
270ebf488b7461aea8dc57449b1111159d6496b98cb7109156ce8490f1651d2e  operand-1833439859.json
bacbd32c22c28f5cdbfc204591e7e33e1fef3573686931e299526285d4cae755  operand-1850633683.json
e0d973d791ce45c7b98a78c26dc278c58b0c6c993018c7f5d7d769f500c2559e  shared-3574.json
18ad8067f7d79f825d790734becfbf0eb475466180ac7b47d0a4e7711c992f90  adjacent-3586.json
cf1d0b635e9afca30df23bbea259a416f6c594080e7f2b67854a994671c75f8c  adjacent-2348.json
15c044f31f6ce396c3c45cd28229bcbe74d91711b75070af21c4318d5b2a496f  adjacent-2661.json
~~~

### 2026-12-20 08:12:15 UTC (86400 s elapsed, 0 s left)

Closed the requested 24-hour window. All eight saved file hashes
and all continuation endpoints and power indices matched. StopAwake
and AwakeStatus confirmed release. Inactive for oeis-a211384-divisibility-sequences.
The conjecture and H3 remain open. The new exponent progression
is conditional on one numerically checked parity. The prefix ends at
2147500000. There are 2421517100 distinct composite indices covered
including the six later ranges. No jobs scheduled. See resume.md for
recheck commands and queue.md for the next questions.
