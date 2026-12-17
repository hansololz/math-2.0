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
