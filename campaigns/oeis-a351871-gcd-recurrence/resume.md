# Resume A351871 from the closing checkpoint

## Latest handoff, 14 December 2026 UTC

The continuation window was 05:09:08 to 08:09:08 UTC, duration 10800 seconds, with verification from 07:54:08. The [log](log.md) records an interruption while awaiting a tool approval. No automatic continuation. Only A351871 is in scope. Earlier instructions below to start with denominator 13 or resume background jobs are obsolete.

Read [continuation](continuation.md), [queue](queue.md), [problem](problem.md) and the latest log entries. Neither conjecture is settled. The denominator-13 replay and audit finished. The frontier is the aperiodic obstruction in [backward](backward.md), the 02 component in [cap](cap.md), and denominator 15 if a structural improvement is available. Use [words](words.md) to distinguish arbitrary finite powers of a fixed gcd word from powers along one orbit.

From the project root, PowerShell

    .\lab.cmd List
    (Get-Process -Id $PID).ProcessorAffinity=3
    $py=(Resolve-Path .\.local\venv\Scripts\python.exe).Path
    Set-Location .\campaigns\oeis-a351871-gcd-recurrence
    & $py inventory.py
    & $py scale13_audit.py
    & $py word_audit.py
    & $py identity_audit.py
    & $py cap_exit.py
    & $py -c "from scale_tight import test; print([(u,test(15,u,cut=1000000)) for u in [1,7,11,13]])"

The last command measures backward windows only. Its four output fields per numerator are node count, depth, exceptional positions and greatest exceptional height. The checked position counts for u=1,7,11,13 are respectively 4286748307716063, 4313, 0 and 161149538679. These counts include overlaps. The first and last are the expensive cases, and no new complete result for denominator 15 follows. For full reproductions see [verification](verification.md). No need to redo the GPU traversal simply to resume.

For a quick check without a GPU run the project interpreter on continuation_check.py. Before adding any new files, inventory.py should verify 269 hashes and 119 Python syntax checks. It also checks Markdown links, whose count changes as notes are edited. Keep earlier logs and output transcripts intact.

## Previous handoff, superseded

The user's current priority is exclusively A351871. The backup is parked with a separate [handoff](../oeis-a269304-sequence-coalescence/resume.md). This session has no automatic continuation. The scheduled research window was 13 December 2026 16:53:31 to 20:53:31 PST. See the final line of [log.md](log.md) for actual close. Older ongoing-job instructions below have expired.

## Start here

Read [problem](problem.md), [report](report.md), [queue](queue.md) and the end of [log](log.md). Both halves of the original conjecture remain open here. The next primary test is the odd denominator m=13. Use [scale.md](scale.md) and the independent backward enumerator in [rebuild_windows.py](rebuild_windows.py). Analyze window sizes before trying to run them. Do not extend the file-writing script scale_filter.py blindly, as it only writes windows for m<=11. For the mixed side see [mixed.md](mixed.md).

From C:\Users\david\math-2.0 use

    .\lab.cmd List
    .\lab.cmd Verify oeis-a351871
    Set-Location .\campaigns\oeis-a351871-gcd-recurrence
    $py='..\..\.local\venv\Scripts\python.exe'
    & $py inventory.py
    & $py last_checks.py
    & $py proof_checks.py
    & $py -c "from rebuild_windows import reconstruct; print([(u,sum(r[-1] for r in reconstruct(13,u))) for u in range(1,13,2)])"

The last measurement was verified by restart_check.py. At m=13 only u=1 and u=11 remain. Use separate output files and adapt the forward splitter to these two cases. For any extension add an explicit branch or depth budget first if termination is uncertain. No need to rerun completed multi-billion case searches merely to resume. See [verification](verification.md) for commands, [inventory](inventory.md) for files and [artifacts.sha256](artifacts.sha256) for integrity checks. The two extra checks of the mixed graph and the scale residues both completed. The independent divisor audit through one million and high-threshold audit through denominator 43 also passed.

## Superseded history

# Resume from project root

Session Dec 13 2026 PST 16:53:31 to 20:53:31, verification reserve 20:33:31. Check actual clock. No automatic continuation.

- Done readiness, 50 by 50 seed search, Lean sorted 3-cycle, effective finiteness draft, neutral enumeration to 10.
- Pending independent audit of neutral counts and finiteness.md, classify more cycles, attack parity, backup A269304, report. See log.md for failures.
- Reproduce as needed in PowerShell

    .\lab.cmd Run oeis-a351871
    .\lab.cmd Verify oeis-a351871
    Push-Location campaigns/oeis-a351871-gcd-recurrence
    ..\..\.local\venv\Scripts\python.exe drift.py
    ..\..\.local\venv\Scripts\python.exe neutral.py
    ..\..\.local\venv\Scripts\python.exe -c "from neutral import enumerate_period;[enumerate_period(p) for p in (8,9,10)]"
    Pop-Location

Lean requires user environment due to sandbox Lake.olean access. No package changes.
17:08:30 completed audit.py and neutral.md. Reproduce from campaign with ..\..\.local\venv\Scripts\python.exe audit.py and same for classify.py. Do not rerun original_search.py (memory cost). Check faster.txt for final p=6 line. Next verify boxes and classification. See finiteness.md.
17:18. From campaign use ..\..\.local\venv\Scripts\python.exe unified.py then grid.py with same interpreter. Read short.md escape.md neutral.md finiteness.md. Lean both results passed. Latest timed runs in unified.txt, grid.txt. Pending p9, audit and backup.
17:27. Latest Lean succeeds .\lab.cmd Verify oeis-a351871. Completed coprime.md and filter_rays.py with project Python. Read log. Pending exact ray reduction, p9 revised.txt and independent p8 eight.txt. Benchmark commands in each method note.
17:43. Read odd.txt fast.txt reduced.txt backcheck.txt for completed lines. Reproduce with corresponding .py using project interpreter. Read rays.md and quadratic.md. No global solution. See backup campaign for concurrent searches.
17:55. half.py exact limiting-block certificate pending independent review. Read density.md, fast.txt, odd_fast.txt. See backup before.txt, split.txt and continuation.txt.
18:06. See period_audit.py and residue.py. Active p11 and 12 outputs mixedlong.txt, mask.txt and odd_fast.txt. Short cycle proofs updated. Run using ..\..\.local\venv\Scripts\python.exe from this directory.
18:19. Read uniform.md and logs. Reproduce using low.py, low_audit.py, low_ties.py, high.py 10000, high_audit.py from campaign. Check still-running programs before repeating.
18:28. Completed period 11, see short.md. Check strips_odd.txt and strip_run.txt for 12. Reproduce via strips_odd.py, strip_run.py, neutral_mixed.py, ray_exact.py with project interpreter from this campaign. Latest theorem in rays.md. Pending sum descent, verification, period 12, long backup runs.
18:38. Period 12 mixed only complete. Odd pending. Stopped older 3 slow redundant odd programs. New branch on 1,3 gcd process. Backup has new sieve proof and 10^17 distinct, deep.py active.
18:50. Priority reread bounded.md for new theorem, single.md independent restricted theorem, classgraph.py cap10 / odd11, then verify analytic and group arguments. Session reserve 20:33:31 PST. Status of budget and time from Get-Date. Check ongoing terminal files strips_odd.txt, neutral_mixed.txt, ray_exact.txt, mixedlong.txt, and ../oeis-a269304-sequence-coalescence/{deep,nine,witness}.txt. Reproduce graph via ..\..\.local\venv\Scripts\python.exe -c "from classgraph import *;run(list(range(1,11)));run(list(range(1,12,2)))". See log for failures.
19:14. Read slopes.md, bounded.md including Section 6, and finiteness.md. Pending final Lean finiteHeight. Current logs longplus.txt, certificate0.txt, certificate1.txt, certificates.txt, strips_odd.txt. Reproduce via ..\..\.local\venv\Scripts\python.exe certificates.py and same interpreter -c "from certificates import cycles;cycles(0);cycles(1)". Run no second copy until checking Get-Process. Latest backup results in upper.md and delay.md. Read log for details.
19:32 PST. Lean finiteHeight passed. Independent low_weight_audit.py agrees on 12497500 inputs, max 150, total 374391057. Read uniform.md. Period 12 odd segments and backup deep/labels active. New task batch.py for first (1,1) deviation after index 3774 via q-binomial and chirp convolution modulo Q�1. See escape.md. Review all analytic arguments before reporting.
19:40 PST. batch0 and batch1 completed 125 billion k each, gcds 1 and P. batch_order.py confirms exact first failure at update 249580077008. Independent replay.py active session 82049. after.py direct first 100 then transported norm for 15000 pairs from J=249580077006. Prepare tail.md and many.md (Brun bands r=4 first 4 then +2, z=N^.104, length N^.1). Both original problems open.
19:50 PST. Breakthrough on bounded.md. For live finite closed class C reduce M to m=lcm of its actual labels. Projected chain agrees for all lifts in C, a positive fraction of uniform lifts. In projected graph choose p^A||m, at max p mark can force arbitrarily long all nonunit path. Thus original C has all-nonunit loop by positive fraction and Markov avoidance. Such loop rules out affine fixed point by positivity/contraction. Therefore transitive modulo every sufficiently large prime, power saving for fixed B and exponent 1-o(1) for growing B. Write power.md. See tail.md, many.md, after_audit.txt. Backup width.md candidate.
20:03. Mixed.frequent proved in Lean via rank plus two descents. Corrected omega index normalization after failed attempt. Seven axiom reports standard only. mixed.md also proves all mixed cycles have gcd at least 4, and a cap-three counting bound. Independent replay complete on A355898 and backup seven points. Next work until 20:33:31, then verify and report by 20:53:31. Read power.md and width.md for strongest general results.
20:14 PST. New progression obstruction stride.md requires at least two distinct odd prime factors in d. Lean Mixed.geometric and Mixed.periodic_large passed after one index normalization correction to the latter. Nine printed statements all standard axioms. Backup deep.txt completed beyond 10^18 and labeled 7 beyond 10^16. Check ongoing deep_audit.txt and path*.txt. Reserve 20:33:31-20:53:31 for verification. Next priority scrutinize mixed.md, stride.md and numerical scripts.
20:18. New peak exclusion. Any odd cycle maximum M needs a smaller preceding y with gcd g>=3 and gcd(M,g+(M+y)/g)>=3. OddPeaks.cs uses stock Windows managed compiler in memory. Initial Add-Type CompilerOptions incompatible, corrected to CompilerParameters, 50000 test passed. Segmented launch through 2000000, 12 workers. Read peaks.txt for last completed bound.
20:32. Unrestricted reduced denominator m<=11 excluded. Scale_tight cutoff result m<=43 and height>=10^87. Window audit passed 2744 trajectories and input hashes. Peak up to 1.6M so far, checking further. Second AuditOdd.cs run for direct divisors through 1M. Deadline 20:53:31. Final verification and documentation now.
## 20:43 PST checkpoint, primary only

This supersedes all old task lists above. Four-hour deadline 20:53:31 PST. Do not launch backup runs. See queue.md for the mathematical frontier. The original problem is unresolved. Formal partial results passed a fresh Verify, exit 0. No installs. From project root

    .\lab.cmd List
    .\lab.cmd Run oeis-a351871
    .\lab.cmd Verify oeis-a351871
    Set-Location .\campaigns\oeis-a351871-gcd-recurrence
    $py='..\..\.local\venv\Scripts\python.exe'
    & $py last_checks.py
    & $py period_audit.py
    & $py envelope_check.py
    & $py batch_order.py
    & $py rebuild_windows.py
    Get-Content auditmarks.txt,replayresidual.txt,auditodd.txt,peaks.txt -Tail 1

The launcher Verify needs access to Lake.olean outside the restricted sandbox. Keep the exact source and axiom output together. Last_checks replays reported witnesses and counts. Rebuild_windows requires todo.txt, regenerate as in scale.md if absent. Do not run generators against the only copy of a log. The completed primary totals are in peaks.md, last_checks.txt and grid_audit.txt. AuditOdd exit 0 through 1000000. Independent rebuild_windows verified every recorded backward and forward row. Check final lines of auditmarks and replayresidual for separate confirmation of exhaustive completion before crediting them. The two extra audits are not prerequisites for the original results. All individual proof notes remain present. Check report.md for final results and inventory.md for filenames when present.



## A351871 continuation, 2026-12-14 UTC

Started 05:09:08 UTC (21:09:08 PST Dec 13). Duration 10800 s, deadline 08:09:08 UTC. Reserve 07:54:08 onward for verification and reporting. Only A351871 active. Prior ef7f44d, skill 4625bb5, preserve pre-existing status entry. Begin with m=13, u=1 and 11.

05:14:20 UTC (312 s elapsed, 10488 s remaining). First NVRTC compilation failed code 7, explicit preload fixed local DLL lookup. GPU pilot gpu_peak.py (gpu_pilot.txt) CUDA sm_120 passed exact controls at both ends of largest u=1,11 progressions, about 1.3-1.5 billion positions/s over 2^25 cases. Use full direct replay including redundant possibilities to simplify proof, original rebuild_windows.reconstruct. From campaign run & $py gpu_peak.py 13 1 300 then & $py gpu_peak.py 13 11 600. Check 'complete' lines and compare an independent Euclidean implementation.

05:18:22 UTC (554 s elapsed, 10246 s remaining). u=11 passed complete 142078575253 positions, 945893415474 updates, max 340. gpu_euclid.py independently regenerated all rows and checked u=1,7,9 using reversed order and Euclidean remainders. u=11 second traversal underway (euclid_13_11.txt, 17179869184 so far, session 84175). Commands in campaign: & $py gpu_euclid.py 13 11 1500 (optional final argument is count to skip, initial zero for full verification). Provisional m>=15. Next: prove general obstruction to ultimately periodic constant backwards labels by choosing a nonzero stationary determinant phase. Review possible cap-three lattice improvement or prove infinitely many large marks. Deadline unchanged.

05:21:11 UTC (723 s elapsed, 10077 s remaining). Draft [backward](backward.md) now gives a quantitative O_H(log M) length bound on positive bounded slope segments in odd cycles, handles L=0 via minimum ratios, and excludes eventually periodic backward label tails for unbounded fixed peak fraction families. Check deterministic propagation, affine projection and stationary phases. Preliminary independent Euclidean counts agree through 85899345920 positions for u=11. Next check full totals, ask a bounded local high-effort critic on the proof after GPU finishes. Remaining possible arbitrary-denominator mechanism is aperiodic. Check whether the same deterministic record sharpens mixed slope results.

05:23:23 UTC (855 s elapsed, 9945 s remaining). Both reverse audits complete, exit 0. gpu_euclid.py 13 11 1500 verified full 142078575253 positions, same 945893415474 update total and maximum 340, in 347.51 s. u=1 totals match, u=7,9 match prior CPU overshoots, u=3,5 empty by restart check. Hence any odd cycle peak has M/gcd(y,M)>=15, computer-assisted. No claim for larger denominators. CPU mask 3 on 16 throughout (observed ~1.9 logical cores during GPU audit). No active GPU search. Proceed to structural review and mixed. From campaign & $py gpu_peak.py for controls, then & $py gpu_peak.py 13 1 300 and analogously 11, & $py gpu_euclid.py 13 1 1500 and analogously 7,9,11. See backward.md. Next all-scale m=15 u=1 leaves >4e15 cases before new reasoning, avoid blind extension.

07:40:52 UTC (9104 s elapsed, 1696 s remaining). Unexpected wall-clock interruption. At 05:24:26 UTC the private sandboxed Ollama service listed zero models even with explicit model directory. Requested external execution of the same CPU-limited reviewer. Next available clock 07:40:34 UTC, confirmed by Windows at 23:40:43 PST. Private service started 23:40:20 PST. Approx. 2h15m elapsed while the approval/tool call was pending, no research or interim checkpoints claimed for that gap. Deadline remains 08:09:08, start verification 07:54:08. Numerics documented in scale.md. Next prioritize adversarial review of backward.md and cap-three. No backup work.

07:43:34 UTC (9266 s elapsed, 1534 s remaining). High-effort local gpt-oss:20b critique completed stop, 4625 tokens, loop-review.txt. It questioned the nonzero phase shift. Explicit cyclic conjugacy now written in backward.md proves one phase suffices. Private server closed, only original Ollama remains. NEW cap-three result: cap_core.py compresses recurrent mark graphs by prime. At group 20, primes 5,11,13 suffice to leave only deterministic recurrent cycles. cap_direct.py independent direct graph modulo 715 confirms 879 residue vertices after peeling and 474 recurrent vertices on eight simple cycles, no recurrent branching. By Mixed.geometric and Drift.alternative no actual eventual cap-three path here. At group 02, primes 5,7,11 leave branching. Next prove a weighted bound on 02 using modular cuts; verify label formulas; analyze remaining 02.

07:47:04 UTC (9476 s elapsed, 1324 s remaining). cap_count.py noncontraction at s=1/5 (715) and 9/40 (55), corrected exploratory composite check to gcd(x,y,M)>1. At s=3/14 modulo 715, rigorous ceiling iteration gives norm <=996771798371/10^12 at step 321. This improves prefix count to O(N^(17/14)). Mixed breakthrough candidate: k repeats of actual gcd 213 require start height at least c 6^(k/2) via Q=2x²+xy-9y² centered at (-24,-10), inverse T=[-4,9;2,-3] scaling Q by -6. Lattice T^k Z² has balanced basis from same bound. Sieve free coordinates with CRT up to k/sqrt(log k), eliminating one coordinate for primes above box length. Center works away from 5, modulo 5 residue (0,2) cycles under B. Aim optimal seed size 6^(k/2+o(k)).

07:52:17 UTC (9789 s elapsed, 1011 s remaining). Major strengthening. [local words](local_words.py) verifies the 18-step return 231(211)^5 of product 192 passes all local tests (2,3,13,151) and 231 alone fails at 5. [Exit](cap_exit.py) checks mod 17 or 19 kills every nonconstant cycle of mod 715 after at most 15 laps. Residue (4,0) mod 5 can only continue via the 18-step word, except for <=2 returns at the end. Thus a bounded prefix and suffix surround a pure repeated word throughout any long finite 20 stretch. Sharp maximum time in 20 is (36+o(1)) log_192 N updates. Write cap.md and verify. Checked UTC before reserve.

07:53:43 UTC (9875 s elapsed, 925 s remaining). Main proof drafts [cap](cap.md), [balanced](balanced.md), [words](words.md), [backward](backward.md) and expanded [scale](scale.md) written. 20 sharp asymptotic and O(N^(17/14)) prefix count need final adversarial checks. Planned reserve commands: from campaign run & $py cap_direct.py, & $py cap_exit.py, & $py cap_count.py 715 3 14 550, & $py local_words.py. Verify all computational claims by alternate arithmetic and read back proofs. No new Lean changes so far. UTC verification boundary 07:54:08.

07:57:23 UTC (10095 s elapsed, 705 s remaining). Verification results: cap_audit.py reversed all edges, checked all 474 cycle vertices and modular exclusions, contracted specified cycles to a DAG (510759 vertices, longest path 395 edges), exact integer numerator power 321 ceil 1e12 norm 996771798140 vs upward bound 996771798371. word_audit.py forward graphs, SymPy center and quadratic identities, Euclidean replay all 25 saved 213 witnesses passed incl 3000 updates. long_control.py constructed and verified W^120, 2160 gcds with required starting residues. No claim beyond prefixes. Review by independent arithmetic, and self-review for new proofs after external call interruption.

08:04:33 UTC (10525 s elapsed, 275 s remaining). Continuation report saved, handoff links and current problem status updated. A BOM on resume.md prevented the first multi-file patch. Inserted the new headings while preserving the existing file bytes. Tested denominator-15 restart measurement, u=1 leaves 4286748307716063 positions. All 230 pre-existing evidence hashes match. Refreshed inventory.py --update, verified 267 hashes, 118 syntax checks, 593 links. Git diff --check passed with CRLF normalization notices. No edits to other campaigns or Proof.lean.

08:08:29 UTC (10761 s elapsed, 39 s remaining). End-of-session transcript comparison matched all output lines exactly for scale13_audit.py, word_audit.py, identity_audit.py, cap_exit.py, long_control.py and continuation_check.py. Final inventory check verified 269 hashes, 119 source parses and 599 local links. Reports and scripts are saved locally. No worker is scheduled to continue. Both halves remain unresolved. Read continuation.md then the current sections at the tops of queue.md and resume.md. Outstanding cases are aperiodic backward paths, the 02 component and escape outside the cap.
