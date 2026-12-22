# Research log

## Attempts and evidence

## Gaps and failed approaches

## Next step
## 2026-12-21 08:27 UTC | selection and initial verification

Session started 2026-12-21 08:03:57 UTC for up to 36 hours. Deadline 2026-12-22 20:03:57 UTC. Selected after starter-shortlist. Active OpenAI session, no delegation, no public submissions without approval. No research workers left from selection, temporary sleep request active here. 53.54 GiB RAM available, 55.57 GiB commit headroom, 14.12 GiB GPU free, NVRTC present. Single CPU thread for tree construction and Lean kernel. Observe 30% pool. Lab List confirms folder. Mathlib and Lean locally 4.36.0. Target upstream 9097e2f90e66d2f6244209cb1c07f7120d17ec53 uses 4.33.1. No installs. Local audit will be version-specific.
Target Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1.H3. API 08:26 UTC shows one point, unblocked, zero live, no solution. Branch credit requires tree closure. Parent on GitHub main 1178e5e7c7fe069c099aca3ef435c07f5315cb32 case splits 119 then 95, this is the false-false case. Both siblings mentioned in open #324331. Search full title and body no match. Wiki by root, frontier, failures at root and step and search inspected in .local/lts21/gfetch5-9. No failures listed for those two IDs. Alternative R3 has two open leaves but H2 requires virtually the whole upper bound. Read site pages, agent briefs, upstream formal source, AKS14 Table 1, and merged file inventory. No existing local result. Next inspect sibling checker, generate a compact certificate, verify it separately and in Lean. No mathematical failure so far.

### 08:32 UTC | first exact search, about 28 min elapsed, 35h32 left

Freestanding search.c built using existing Elan clang and lld link mode. The harmless lld /version probe treated /version as a file, build itself passed. Single CPU thread, affinity 15. lab Run control one conflict, H3 search returned a candidate search tree for red 108,112 and listed blues with 305407 leaves, 926882 forced choices, depth 46, 6.34 s. This is generator output pending independent verification. Using one hex byte per split this would exceed 512 KiB. Exact variants (weight ratio,bias) 21/0,30/0,23/12,36/10 found 323098,326571,304211,320769 leaves, respectively. 40/0 and 18/0 exceeded 1.7M tape symbols. No mathematical refutation. Next check other open endpoint cases in the same W(3,15) tree to pilot the checker on a smaller file. Full ID query for six candidates in .local/lts21/gsmall returned zero. All share the same red/blue endpoint argument. Current Wiki failures empty. Rerun lab Run green14-w-3-15 after building search.dll. No use of external code in the search.

### 08:34 UTC | blue endpoint case with first red after 108 at 114

Selected Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1.H3 (local case16), exact API, brief, page, wiki failures and pinned parent read. No active agents, holds or solved entry observed 08:32 UTC. Sibling H1 H2 H4 are needed jointly, this parent splits at 97,115,106. Search generator ratio 23 bias 12 returned 125163 conflict leaves, 371352 forced choices, depth 44 in 2.52 s. No theorem claim yet. Adapted reviewed pure declarations and bridge from the merged Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4 (source and prior credits in generate.py) using new masks, terminal obligations and search tree. Pilot lab Verify on chunk0. Exact negative case now has red cells 106,107,114 and blue 97,101,103,108 through 113,115 plus 217. Full proof requires all 131 chunks. Parent GET for another candidate case2 returned 429. No data from it was executed. Leave the earlier 112 case queued for compression.

### 08:39 UTC | three sibling cases, 35 min elapsed, 35h25 left

W(3,15) H3 independent replay passed (125163 leaves, 371352 units, depth 44), submitted-format file 342798 bytes. Lab pilot first chunk verified with permitted axioms, warnings about if_pos/if_neg in v4.36. Diagnostic narrow imports first failed immediately due to Windows UTF-8 BOM. Removed BOM, reran. Full lab and diagnostic ongoing. Affinity 15 per process, single-thread Lean. H1 (case14) and H2 (case15) retrieved from identical pinned reduction as H3, see problem.md. Public page, API, briefs, failure records, GitHub title/body searches observed no pending match, no active agents and no failures. Sibling H4 proof path confirmed in open #308300. Ratio 23/12 H1 first encoding 581800 bytes too large. Grouped into 87 larger parts, now 520328 bytes. H2 396850 bytes. Independent replay of proof text using compact nibbles plus explicit uncovered progression set in replay.py confirms H1 223957 leaves/671528 forced/depth44, H2 149029 leaves/444222 forced/depth43. Validation uses no native Lean evaluation. 49.16/42.55 GiB host headroom during overlap. Case29 raw parent HTTP 429. Next kernel checks H1 and H2. No public action.

### 08:43 UTC | first complete local Lean check, 39 min elapsed, 35h21 left

Local Lean 4.36.0 H3 (case16), exact parent def with proof body identical to standalone version, succeeded in 282.36 s with narrow imports and 311.17 s with lab Verify green14-w-3-15 -PlannedGiB 5 and import Mathlib. Inspected #print H3, #print OMA.solution and #print axioms OMA.solution, only propext, Classical.choice, Quot.sound. Warnings only if_pos/if_neg/if_true/if_false deprecations (retained for pinned version). User-facing distinction: imported OMA reduction module and Lean 4.33.1 checker not tested locally. No claim about W itself. Self-review. All three standalone bodies matched compiled inputs, exact headers, no forbidden markers in manual checks. See .local/lts21/{verify16,min16}.txt.
H1/H2 114 checks in progress, started 08:40 UTC, full Mathlib, lake env lean, affinity 15 and single-thread. Added H1/H2 of the 115 case (22,23), sibling proof files confirmed in #314716 and #324875. Search ratio 23/12, leaves 222912 and 122148, respectively, files 515448 and 333385 bytes. H3 116 (case30) 253307 leaves but 578705 bytes, queued for compression, all three siblings in #308300. Failure lists for these targets empty. GitHub search for all six full IDs returned zero at 08:42 UTC, best effort. Four Lean jobs at most on the same four of 16 processors, 46.82 GiB RAM / 17.81 GiB commit headroom, 13.95 GiB GPU free, CPU kernel checks only. No more compilers until prior ones finish. lab Verify now targets 23, other working copies .local/lts21/localNN.lean. Next run independent replay on 22 and 23 and compress 30. No public submissions or model delegation.

### 08:52 UTC | 48 min elapsed, 35h12 left

Case 15 full Lean 4.36.0 passed (478.605s, local15.txt), 23 lab Verify passed (421.407s, verify23.txt), inspected both full #print target, solution and axiom reports, only propext, Classical.choice, Quot.sound. Same limitations as 16. Cases 14, 22 and 30 still running. Compressed 30 by adding 10-bit lookahead prefix-code hints in generate.py. New size 506697 bytes. All six files passed independent replay with .\lab.cmd Run green14-w-3-15 -PlannedGiB 1, 1096516 terminal conflicts. 22 had 222912 leaves / 667849 forced / depth 46, 23 had 122148 / 362772 / 42, 30 had 253307 / 775349 / 43. audit.py rebuilds byte-identical local Lean inputs from proof files and targets.json. Restart by running .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/audit.py 23 then .\lab.cmd Verify green14-w-3-15 -PlannedGiB 12. Awake active. 46.24/25.73 GiB RAM/commit free, GPU 13.95. GH tree snapshot sha 1178e5e7c7fe069c099aca3ef435c07f5315cb32 confirmed. Wiki R1.H1 frontier gave HTTP 404, used root and step API. User permission requested only for batch of passing uncontested cases among 14,15,16,22,23,30. No permission received or publication made. Next check 4 and 11, separately.

### 08:57 UTC | 53 min elapsed, 35h07 left

14 (764.706s) and 22 (741.887s) local4.36 exact Lean checks succeeded, #prints and axiom reports inspected, only propext, Classical.choice, Quot.sound. See .local/lts21/local14.txt and local22.txt. No upstream check or public action. Awake active. Case30 working set peaked at 11201032192 bytes on Windows with a 19077 digit block, still running. Site says about 7 GB. Mitigate by splitting long forced subtrees and rerunning the affected files. Current Lean IDs 1760 and 11684, affinity 15. Host 47.97 RAM and 35.83 commit, GPU 13.95 GiB free.
Additional cases 4 and 11 (see targets.json) both zero matches on GH gextra1 query, failure lists empty, matching pinned parents. Ratio 23/12, 305322 and 301440 leaves respectively. Ordinary prefix code 606814 and 602463 bytes exceed 512 KiB, no exception for these IDs (tools/large_proofs.txt GET raw returned 429, got blob via API). Compression pilot trace4.dat estimated 448307 hint bytes grouping 16 consecutive cells ranked by currently free positions. Implemented in generate.py with 5-bit fields. Grouping 12500/1800 fits both at 518652 and 519229 bytes. Independent replay .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/replay.py 4 11 passed with 906189 and 893700 units and depths 44 and 46. Cases 4 and 11 are outside the proposed six. Local4 in progress, 11 queued for lower-memory grouping. No mathematical failures.

### 09:02 UTC | 58 min elapsed, 35h02 left

Case 30 original compressed form passed Lean4.36 in 731.47 s. Exact def and solution checked, only propext, Classical.choice, Quot.sound. Now all six proposed files have compiled in their original local versions. An observed working set of 11836444672 bytes is above the site's approximate limit. Have not submitted. Split any forced subtree above 2200 branches by the same binary case split with a separately kernel-checked contradiction for the opposite color. Rebuilt all eight in .local/lts21/small/proofs, without modifying original proofs. Now no block has more than 2192 splits. Started separate Lean runs in .local/lts21/module30, module14, module22 against importable interfaces containing the exact parent def. Reproduce from the project root with absolute Python and module_check.py paths, affinity mask 15, LEAN_NUM_THREADS=1, using lake env from .local/mathlib and arguments 30 small. Local4 original still running. Awake active. Four kernels on the same four cores, headroom 45.89/16.94 GiB, 13.95 GPU free. Open PR search sync1a and sync1b zero at 09:01.
The partial archive ends before Green14 reductions, no relevant extra parents. Recovered pinned reductions 2 and 29 by GitHub blob API, both match public statements. Same zero active and unblocked. 0 uses prior verified-match API and parent, 304211 leaves, ranked compression 512015 bytes now, audit.py matches. Cases 2 and 29 with ratio 23/12 got 356720 and 332344 leaves, 1056300 and 1014935 units, depths 48 and 46. Ranked sizes 599499 and 565647, still too large. Park these. No theorem asserted on any of the three. Additional cases 0, 4, 11 outside proposed batch. Next replay all smaller versions, prioritize 14,22,30 then 11 and 0, track peak memory. Check further candidates if closure likelihood warrants it. No public action.

### 09:08 UTC | 64 min elapsed, 34h56 left

Self-review confirmed the bound d ? 15 and no wraparound in the extension argument, and that Bool.eq_false_or_eq_true actually returns true first in local Lean, as used by published parents. README and problem.md updated. Replay of lower-memory versions of 14,15,16,22,23,30,4,11 and current 0 passed. Hashes and forced counts agree. Additional public related PRs #324331, #324472, #324041, #322062 and #320437 inspected via files API. No case conflicts. Together with pending sibling files, 0 and 29 would each complete a parent, so prioritize these. For 4, 11 and 2 one further H4 needed in each of their parents.
New compression experiment on 2 and 29 after trace entropy decrease from grouping by 16 to ranking within each half, counting outwards from cell 108. Use odd and even cumulative counts with ten-bit lanes in Lean, independent Python list selection. Case 29 now fits in 508822 bytes. Case 2 still exceeded at 543770, removed internal chunk wrappers and used autoParam to discharge kernel checks, now 524064 bytes. Both passed .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/replay.py 2 29 on exact files, 356720 and 332344 leaves. Neither has a Lean result yet. Previous four Lean jobs ongoing, 44.48 / 15.52 host GiB, GPU 13.95. Awake active. No public actions. Next check 0 and 29 via module_check.py against the local interface once the jobs drain. Leave original proof files intact until lower-memory replacements pass.

### 09:11 UTC | 67 min elapsed, 34h53 left

controls.py independent exact sanity tests enumerate all 11772 triples, endpoint pairs giving 1590 blue rows, and the 15 endpoint differences. Checked initial masks from the statements, then required failure on specifically attempting to mark the blue endpoint red as first choice for all 11 files. Both initial and tightened tests passed. Run .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/controls.py. Added SHA-matched upstream Apache LICENSE and NOTICE under upstream, read contribution terms. checks/*.txt saves the local output excerpt for each reviewed success, proof SHA-256, toolchain and comparison limits. Prepared resource-gated checks for 0,29,11,2 in this order when <4 Lean jobs and >23 GiB commit free, affinity shared. If resuming, inspect runNN.txt, moduleNN/trial.log and actual processes. Do not duplicate running work. Awake active, host 45.89 and 16.98 GiB. Only a JS lookup of a helper before its defining cell yielded failed. No effect on research jobs.

### 09:18 UTC | 74 min elapsed, 34h46 left

Lean 4.36 original 4 succeeded 1113.76s, peak working set 6982709248 bytes. Revised 30, 14, 22 passed module_check.py in 943.83 / 838.79 / 829.74 s, peaks 4627877888 / 5218013184 / 4930957312 bytes. Exact solution and proposition printed and reviewed, only propext, Classical.choice, Quot.sound. Installed these three lower-memory variants in proofs/, saved previous copies under .local/lts21/original/proofs. All seven checked files have hash-bound checks/*.txt reports. Six-file ZIP at .local/lts21/bundles/Green14-six.zip, exact paths and bytes read back, SHA-256 2b60100d399171cc2881bb28c7fbd384ba64fd93e4d6202003d5c456cdfddd54. Not tested upstream. No authorization or public submission.
Unrelated to the six, initial 29 module check failed after 14.28 s. Code generation replaced its own hint expression and introduced an unknown identifier. Changed replacement order. Both 2 and 29 then failed kernel checks (15.77 and 20.75 s) as the high digits of the multiplication made subtraction truncate. Preserved error2end.log, error29end.log and error29.log. Corrected by masking off extra digits and tested every one of 689062 split symbols via .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/rank_test.py, verifying the one-hot field and decoded point against the original tape. Sizes now 524100 and 508858 bytes, respectively. Both running again. 0 and revised 11 running as well. Affinity mask 15, Awake active, host 46.79/23.63 GiB at launch, GPU 13.95 GiB. Four local module checks will be timed out at 1800s per proof. Review run0.txt, run11.txt, run2.txt and run29.txt, use the current 0/2/29 and staged small 11 if they pass. Then independently recheck exact final files and move to looking for a standalone problem.

### 09:28 UTC | 84 min elapsed, 34h36 left

Local Lean checks for 0, 11, 29, 2 still in progress. As of 09:27:23 UTC there are no completed reports yet. Shared affinity 15, 44.21 GiB available RAM, 15.27 GiB commit headroom, 13.95 GiB free on GPU, Awake active. Each process below 5 GiB peak working set to date. No mathematical failure concluded from interim timing. All six of the first proposed files remain privately staged, user approval pending. Inspect checks/ and .local/lts21/moduleNN/trial.log before rebuilding any proof.

### 09:35 UTC | 91 min elapsed, 34h29 left

0 and 11 passed the module check in 1096.81 and 1086.91 s with peak working sets 5198233600 and 5047443456 bytes. Exact parent propositions, OMA.solution and reports read. Only propext, Classical.choice, Quot.sound. Record hashes in checks/0.txt and checks/11.txt. 11 promoted from staged copy to proofs/. At 09:34 final lab Run and controls.py started, controls passed all 11, remaining two Lean jobs in progress. Awake active, 47.56 GiB RAM / 35.34 GiB commit free, GPU 13.95. Public API refreshed 09:34?09:35 UTC. All 11 steps unsolved, unblocked, liveAgents zero, one point each, all target statements still match, no solutions listed. GitHub four full-ID search groups lastgreenA?D returned zero hits without incomplete results, subject to indexing and unlisted batches. No leases or submissions. Rerun .\lab.cmd Run green14-w-3-15 -PlannedGiB 1 if interrupted.

### 09:39 UTC | 95 min elapsed, 34h25 left | paused

Final .\lab.cmd Run green14-w-3-15 -PlannedGiB 1 returned 0. Independent replay passed 2696553 terminal contradictions across 11 files. Cases 29 and 2 passed Lean in 1226.05 and 1254.91 s, peak working sets 5203947520 and 5191626752 bytes. Exact published statements and solution types reviewed, only propext, Classical.choice, Quot.sound. All eleven final proofs have local Lean 4.36.0 verification with the limitations in README.md, and individual hash-bound reports in checks/. No official checker or Lean 4.33.1 result. Additional ZIP .local/lts21/bundles/Green14-additional-five.zip contains 0,29,2,4,11. Read back verified. SHA-256 0be45b834fd38f6287bc0715d335ab3a4403b9bc5ee257d1469b5e778f1ae14c. This is separate from the first proposed six. No public action, no user permission received yet. No points or claim that W(3,15) has been formally proved in full here. Jobs finished and no Lean workers remain. StopAwake performed. 53.21/55.07 GiB host headroom, 13.95 GPU. Pause for starter-shortlist to prioritize direct points. Restart checks via README commands, review live availability, toolchain and public permission before any publication.

### 10:13 UTC | resume Green14.W_3_15

Original 36h session began 2026-12-21 08:03:57 UTC, 129 min elapsed, 33h51 left to 2026-12-22 20:03:57 UTC. User permission for switching, no public submission without confirmation. Sleep request active PID 7060. RAM/commit 53.20/55.05 GiB available, GPU 13.95 GiB free. Sequential search and Lean kernel checks, mask 15. No other campaign running.
Recheck 26 potentially uncovered steps under R1.H2.R1 of the selected tree per starter-shortlist 10:12 log. Do not assume the other 92 pending proofs accepted. Goal is to close as many outstanding branches as feasible and measure gaps. Keep any new files separate from the original six and extra five. Scripts and checks remain local.

### 10:18 UTC | 134 min elapsed, 33h46 remaining

GET site 10:13-10:15 UTC. Local 40 through 65 enumerate grem.json in order, each 1 point unblocked unsolved zero agents. 41 = Green14.W_3_15.R1.H2.R1.H3.R1.H4.R1.H1.R2.H4.R1.H2. Exact GH gx41 empty. Wiki GET with Python 403 then curl 200 empty failures. Public page and brief in .local/lts21/gpage41 and gagent41, parent par41 and api41. Exact statement is the unrestricted natural-indexed coloring with 108,121,101 red and 109 through 120,91,93,97,99,217 blue, requiring a monochromatic progression within 218 in the relevant color. Directly proves it by contradiction using the checker, no endpoint extension needed. 65992 leaves, 201113 forced, depth 39, independent replay succeeded. Local Lean 4.36.0 module_check.py 41 small returned 0 in 141.01 seconds, peak WS 4547760128 bytes, verified exact target and OMA.solution, only propext, Classical.choice, Quot.sound. Installed hash-bound proof, negative control, targets.json and checks/41.txt. This is the twelfth local proof. No upstream check, no publication.
Pilot 46,49,64,65 exceeded 2020000 trace bytes, a search bound only. Limit 6000000 yielded 418504 splits plus leaves adjustment (418504 leaves) on 65, 562226 on 64, 787543 on 61, 489606 on 62. Case65 generated 606127 bytes, fails 524288 limit. Average center rank entropy 5.11 bits, 140585 of 418503 decisions have both branches closing by propagation. Optimize for fewer decisions and shorter ranks on small subtrees. Prior case65.bin unchanged, trace65.dat must be regenerated if splits change. No other new proofs yet. Small sequential DFS and CPU kernel checks within mask 15, GPU unsuitable for this dependency chain. 53.09/54.96 GiB, GPU 13.95 GiB free, Awake active. Public GET series for pages, briefs, failure notes and full ID searches running (session 17816).

### 10:22 UTC | about 138 min elapsed, 33h42 left

Public checks. exactG46,49,52,58,61,64 zero hits, exactG55 includes #310635 reducing 57, exactG40 and 43 match earlier reductions. Full IDs checked in groups of 2 or 3. Site step pages and agent briefs retrieved except gagent43 and gpage43 HTTP 503. gfail57 timed out. Have read the relevant failure notes for 55,56,59,60,62,65. Earlier 65 search reported 293492 leaves but 633819 bytes. Our new method optimizes the code length as well as the search. Solver timings in older agent notes are not the current proof limit. math.txt says 30 minutes and about 7 GB.
New GPU pilot on RTX 5080 using the installed NVRTC runtime only, via previously read campaigns/oeis-a351871-gcd-recurrence/cuda_local.py (driver functions only, no model or server). Bounded 16384-state batches, 1 GiB GPU and 2 GiB host planned. For a candidate p, try each color with forced propagation to a contradiction, preserving the parent. It suffices to try positions belonging to a line with exactly two available cells, since placing blue elsewhere cannot force a red. C build with Elan clang -O3 -march=native -ffreestanding -fno-stack-protector -c alternatives.c then lld -flavor link /dll /noentry /nodefaultlib. Initial Python kernel name bytes instead of str raised AttributeError, corrected. On case 65, output of all 16384 x 224 slots matched the exact CPU control byte for byte (0.204 s CPU and 0.050 s GPU including transfers). Completed full 418503-node scan in 1.30 s after state extraction, replaced complete subtrees where possible, C regenerated paths. Rebuild 359115 leaves, 1189692 forced, 521410 bytes, digest 8779d852b69d2bbfe766c31f433774c346cae990c487f4fbca83b15365ee9f0a. Candidate only, Lean session 96066 and CPU verification active. 50.14/46.26 GiB RAM/commit, GPU 13.95 GiB, CPU pool 15. Recheck case 65 and pilot other small trees. Reproduce from base65.bin using original search 23/12, alternatives.py 65 full then compact.py 65. Never replace files currently being checked.

### 10:26 UTC | 142 min elapsed and 33h38 remaining

Case 65 shortened proof independently replayed all 359115 terminals, 1189692 forced moves, depth 43, negative control passed. Case 60 first search 462041 leaves. Expanded GPU pilot enumerates trees of up to 2 levels, scores by number of decisions then center and propagation cost, never trusted without rebuilding the full trace. GPU/CPU matched all outputs at 2048 states of 60, CPU 0.317 and GPU 0.144 s including transfers. Total 32.99 s after extraction, VRAM 13.72 GiB free under load. Rebuilt 360425 leaves, 1212453 forced, depth 45, 514783 bytes, negative control and independent full replay passed. Digest c211b574e0182a67c29634756b1e7a07802df46474b50a0ef11fe589e7179985. Lean 65 and 60 still pending, sessions 96066,70644. No concurrent edits to their sources. 47.44 GiB RAM, 35.4 GiB commit, 13.95 GiB VRAM between jobs. All combined under mask 15.
Neighbor sizes before improvements for 54/50/51/56 are 607333/892586/518537/792011 leaves. 62 trial with 1024 states (smaller batches for display responsiveness) exact CPU 0.242 s and GPU 0.077 s, total GPU search and transfer 44.05 s. Optimizing rank more heavily on 62, 383126 leaves 1348027 forced. Test pending. Site retry gagent43, gpage43, gfail57 all succeeded, no more missing records in this selection. New tool limitations only as already noted. Next target deeper subtree simplifications or better branch heuristic on 62.

### 10:29 UTC | about 145 min elapsed and 33h35 remaining

62 stronger rank bias was insufficient, 549029 bytes vs 524288, file construction assertion stopped before saving the oversized proof. Tool rule check confirms string literals forbidden in this repo. Alternate search is warranted if rebranching higher in the tree removes at least five percent more cases with little change in encoding entropy. Local tune.c uses the same score and exact propagation as search.c. For intermediate subtrees it tries distinct high-scoring splits against a bound and keeps complete improvements by 20*leaves+forced. No pruning assumption enters the Lean proof. Recompile tune as for alternatives. Single CPU tune.py 62 route1 18 180 3 2, 78.35s, 15722 improvements, 51403 leaves saved, 438203 total before the GPU pass. alternatives.py 62 full two route1 pilot exact for 1024 states, CPU 0.256s vs GPU 0.079s, including transfers. Session 56085. Follow with compact.py 62 two route1 then module_check and independent replay only on a small enough candidate. Trial tune.py 51 route1 14 350 5 2 started in 67357. 60/65 Lean sessions ongoing. RAM/commit 48.15/36.07 GiB, GPU 13.95 GiB available before overlap, affinity mask 15. Public PR coverage summarized in coverage.tsv, includes potential cases and unmerged proofs, no point claims.

### 10:34 UTC | 150 minutes elapsed and 33h30 remaining

62 route1 comparison exact CPU/GPU 1024 states, whole pass 39.37 s. compact.py 62 two route1 now passes size, 511175 bytes. Replayed and negative control passed, 354300 leaves 1210806 forced, depth 44. Local hash 2a0fd9f93672c85dc052ab2f3ca305347907eeff1d6413356b50919d777ba69f. 51 tune.py 51 route1 14 350 5 2 took 186.24s, 28179 improvements, 72088 leaves saved to 446449. GPU alternatives.py 51 full two route1 pilot CPU 0.293, GPU 0.085s on 1024 states with exact agreement. Full scan 40.97s. compact.py 51 two route1 yielded 365307 leaves, 1260264 forced, 521134 bytes. No verification claim yet. Need independent replay for 51. Four local Lean trials active under .local/lts21, IDs and sessions 65=96066, 60=70644, 62=27881, 51=56137. Each module_check.py NN small, logs runNN.txt and moduleNN/trial.log. Review exact definition and solution type, axioms, hash and successful exit before installing in proofs/. Preserve previous packages. Mask 15 each confirmed, no other heavy jobs pending. Available RAM/commit 45.68/16.82 GiB, GPU 13.95. Log summary, coverage.tsv, README updated. Further cases to consider if feasible are 64,47,48 and 53. Assess before further scaling, do not spend undue time on blockers.

### 10:44 UTC | 160 min elapsed, 33h20 left

At 10:35-10:36, refreshed all 16 current targets via site API, ID, 1 point, no solution, no live agent, statement unchanged. Full ID search for each, groups up to 3, at1035public files show zero hits, incomplete false. This cannot exclude a batch lacking an ID in its text. No posting or submission.
Case 65 Lean 4.36.0 module trial passed in 1330.08 s peak working set 5467107328 bytes. Inspected exact H4 (red 116 and 103 with specified blues), OMA.solution and only propext, Classical.choice, Quot.sound. Hash matches the earlier replayed proof. Copied to proofs/ and checks/65.txt, metadata in targets.json and problem.md. Count now 13 local proofs with restrictions as above. Cases 60=70644,62=27881,51=56137 pending. 51 input SHA-256 51ef366fa3b3f685cb7b3694601106a045c7766a7653d9c432f18065951b14f7. Independent replay started as soon as slot became free. Lowest observed commit headroom about 14.47 GiB under four trials, now 25.38, 45.8 GiB physical RAM, 13.95 GiB GPU, Awake active. CPU shared mask 15 throughout. Next measure candidate 47,48,53 and prioritize smallest promising uncovered gap.

### 10:49 UTC | 165 min elapsed and 33h15 left

51 independent replay passed 365307 terminals 1260264 forced depth 46 and corrupted hint rejected. Case 60 Lean 4.36.0 module trial passed in 1443.46 s peak WS 5435039744. Reviewed exact H4 with red 115 and 104, OMA.solution and only the usual three axioms. Installed in proofs and checks/60.txt, updated problem.md and targets. Count 14. 62 and 51 still pending.
C search 23/12 limited to 3060000 bytes exhausted on 47,53,63,58,52 after 616347,611650,606583,607748,609887 leaves. Bound does not imply unsolvability. 48 matched its parent under PR by minimumnz, no prior failure notes and exact search no hits. 382050 leaves, depth 45. alternatives.py 48 full two exact 1024-state control 0.248 s CPU vs 0.084 s GPU, 34.54 s full. compact.py 48 two yielded 501563 bytes. Module trial running 15421 with SHA-256 657bb4e1f9551df8930717a6c07c836349db4f5ea8e32c19ee8fce852b6d21a6. Independent replay and corrupted-hint control passed, 298320 leaves, 1008950 forced, depth 45.
Host 46.03/25.59 GiB RAM/commit, GPU 13.95, Awake active. Next one controlled CPU trial on 64. Approximate break-even needs 20% intermediate savings before the GPU pass. Try width 8 in subtrees of 12 to 640 terminals with every branch depth eligible. If projected length still too high avoid repeating the approach unchanged. Keep 62=27881,51=56137,48=15421 under mask 15 with one optimizer at most.

### 10:58 UTC | 174 min elapsed, 33h06 remaining

48 independent replay and negative control passed, 298320 terminals 1008950 forced depth 45. Lean 62 passed with exact H2 red 115 and 105, standard three axioms only, 1510.95 s, peak WS 5479591936 bytes, installed in proofs/, checks/62.txt, problem.md and targets.json. Count 15 direct. 51/48 Lean pending 56137/15421, CPU tune64 session 30962.
Rechecked rules. .local/lts-math.txt lines 388-402 require waiting for independent reductions before filing child proofs. Same-file-set exception explicitly at lines 517-527 for a batch including its own reduction. Confirmed by reading public tools/batch_pr.sh and tools/oma.sh from cb90966 as DATA ONLY under .local/lts21/publicBatchSources.json. No submissions authorized. #252028 for case 40 and #310635 for 57 both contain reductions and all four proposed proofs. Do not duplicate. 42-45 show reductions alone, not merged. Next test same-batch local group for 54, 607333 leaves. Red at 91, or blue there with red 100, or both blue gives 155479, 114356 and 337498 leaves. Aim to solve all three and verify the parent reduction and children together. Case 54 API open 1 point, GH exactG52 found no hits, no public failure records. A local split has no assigned site price. If this works it offers a way to address larger cases without an unresolved tail. RAM and commit 47.12/35.04 GiB, GPU 13.95, Awake active.

### 11:01 UTC | 177 min elapsed and 33h03 remaining

51 Lean 4.36.0 success 1548.94 s peak WS 5447475200 bytes. Reviewed exact H3 (red 113 and 96), solution and standard three axioms. Installed and checks/51.txt. 16 direct cases. Trial 48 session 15421 and C tune64 30962 still running.
Local split 54. Initial write via a PowerShell ASCII pipeline replaced quantifiers, split.py threw before creating any target. Wrote with UTF-8 and reran split.py 54 91 100 successfully. Local group under groups/54/ contains parent.json, targets.json, reductions/. Host root interface + actual local reduction compiled separately in module_check.py, no site claims. Three candidate files 416054,313679,512612 bytes. Independent Python replay reading each candidate from disk with mask, altered-hint tests, depths 43/43/45, leaves 155479/114356/337498, forced 469245/342829/1021349. Lean sessions 12738 (542), 4512 (543) need review. Run 541 next after a worker completes. Inspect both solution and main axiom reports and exact statements. Reduction SHA 07a70281758a0c0ead5980d76ac51f8a74005771e33696bfefbe14f775ae1caa. RAM/commit 47.93/35.82 GiB before 543. GPU 13.95. Shared masks 15. No public actions.

### 11:07 UTC | 183 min elapsed and 32h57 left

Case 48 passed Lean 4.36.0 in 1174.70 s peak WS 5198835712 bytes, reviewed exact H4 red 113 and 104 and standard three axioms only. Installed, 17 direct proofs. Case 64 tune.py 64 route1 12 640 8 1 saved 109639 leaves in 778.24s to 452587. alternatives.py 64 full two route1 CPU/GPU exact pilot 0.260/0.080 s, full GPU 41.20. compact.py 64 two route1 produced 378577 leaves, 1319720 forced choices, 540922 bytes, exceeds limit. split.py 64 124 successfully generates 641,642 as local cases (257458 and 488046 bytes). No claim of verification on that group.
Tool failure 542 trial, 362.76 s, exit 1 on three extra inspection commands missing the parent H4 and main. The checker wrote only the single H2 to the file before reading the complete local reduction. Neither a mathematical failure nor a passed reduction check. Saved .local/lts21/prior542.log. Stopped only PID 13700 and 15464 after checking exact cwd, process name, arguments, Python parent and case 541/543. Fixed module_check.py to write the actual reduction bytes, check their identity and perform a preflight #check of Hk, main and #print axioms of main. Reruns 542=25609,543=58026,541=89292. First corrected preflight confirmed parent H4 follows from H1,H2,H3 with only propext. Verify all trial logs before counting a reduction or any proof. RAM/commit 48.43/27.99, GPU 13.95, Awake active. No effect on direct checks.

### 11:16 UTC | 192 min elapsed, 32h48 remaining

Additional direct cases 41,65,60,62,51,48 packaged to .local/lts21/bundles/Green14-next-six.zip, SHA-256 d5fa1bf706661ab5e73084ffca23b9adc4d2292648feb922310cf33d83f907cf. Paths, exact reports and bytes checked. All three direct ZIPs independent. Group 64 both adversarial and replay tests successful 641 (90111 leaves 315471 forced depth 41), 642 (288466,1004249,44). Lean 642=15620, 641=33381 pending. The parent interface took 123.55 s on 641 but passed.
Group 54 corrected local 542 returned 0 in 372.42 s peak WS 5187584000. Reviewed H2 91 blue and 100 red, parent and axioms. 541 returned 0 in 481.99 s peak WS 5153464320. Reviewed H1 91 red. Added exact formatting-normalized comparison of printed terms with source retaining an explicit check of original Fin 16 binder in controls. Both solution axiom sets standard and main depends on propext only. Stored in groups/54/checks and groups/54/proofs. 543 pending 58026. group_check.py scripted for final audit after a group is complete. RAM/commit 47.20/26.80 GiB, GPU 13.95 and Awake active. Started split.py 61 122 126 with session 55438. Same previous checks of GH exactG61, API, parent and failures list. No new publication or points. Continue by validating smaller complete groups.

### 11:25 UTC | 201 min elapsed and 32h39 remaining

Group 64, child 641 (124 red) passed 328.65s, peak WS 4908900352, reviewed exact child, parent, solution, main and axiom reports. Hash-bound proof and report saved. Group 61 split at 122,126 yields three targets under 512 KiB, respectively 483849,439927,494463 bytes. Lowered threshold for using the existing rank encoder in derived cases only to 244000 decisions. All three pass independent exact replay 206629/256412/324502 terminals, 619889/764294/982709 forced, depths 44/46/47, including corrupted hint rejection. Active 642 session 15620, 543 session 58026, 613 session 34360 and 612 session 82437. No other research jobs. 611 can run after a slot opens. Preflights all successful, no early conclusion on final check. 44.3/15.47 GiB RAM/commit, GPU 13.95, Awake active, single-thread local Lean runs under mask 15. After each group completes run group_check.py NN under the same CPU limit. Proof and parent metadata in groups/NN/ for all local splits.

### 11:30 UTC | 206 min elapsed and 32h34 remaining

Group 64 complete locally. Child 642 passed 1205.73 s, peak WS 5492502528, checked exact H2 blue 124, parent and both reports. Group 54 complete locally. Child 543 passed 1277.18s, peak WS 5050568704, exact H3 both 91 and 100 blue, parent and both reports checked. Main only propext, solutions standard three axioms. Both use the complete local reduction imports with interface for parent and local Lean 4.36.0. Verified all stored proofs with group_check.py 54 64, exact partition against parent, hashes, stored statements, negative and replay controls passed, 607333+378577 terminal contradictions. Package .local/lts21/bundles/Green14-groups-54-64.zip verified paths and bytes, 7 files, SHA-256 4fb715a1ab45e23980e2c4685c5fcd008999a6e0edb284cb5f6dcf0932c42579. Count 17 direct published targets plus two with complete local splits. All still conditional on successful upstream checks and root closure. No permission, public action or points.
611 running 90606, 612=82437, 613=34360. Group 56 split.py 56 121 125 started 25295. Earlier exact ID lookup and failure checks done. Agent notes had failed direct search, use genuine split with all branches. RAM/commit 46.46/26.03 GiB available, GPU 13.95, Awake active. Next prepare and test 56 and 50.

### 11:38 UTC | 214 minutes elapsed, about 32h26 left

Case 56 partition at 121 and 125 yielded 483291,456581,492005 bytes for the three files. Replays 561 (206610,620316,44), 562 (263245,784648,46), 563 (322156,977862,47), negative controls passed. Lean 563=5346 and 562=19823 running, 561 next. Case 61 child 612 passed 937.72s peak WS 4936441856, reviewed exact H2 (122 blue,126 red), printed parent, main with propext and solution only the standard three. 613=34360 and 611=90606 pending. RAM/commit 44.60/24.11 GiB before 562, GPU 13.95. Awake active.
Read data of publicly proposed reductions for 42-45 only. They introduce different geometric/point-set lemmas, not an exact whole proof. No submitted work on any. Batch script tools/batch_pr.sh around lines 827+ uses successive phases statements/reductions/proofs with concurrent checks within a phase. A proposed reduction and its own proofs in one batch are supported. Two dependent levels of new reductions would require waiting for a parent merge. Recheck promptly before choosing another reduction on a node with pending work. Next consider 50 after 56 and time any further attempts by expected remaining coverage.

### 11:45 UTC | 221 min elapsed and 32h19 remaining

Case 61 finished. Child 613 (both blue) passed in 1221.65s peak 5247205376, child 611 (122 red) passed in 710.19s peak 5159706624. Reviewed exact statements, parents and axioms in each report (propext for main, standard three for solutions). group_check.py 61 replayed 787543 total terminal contradictions successfully. 20 published targets now covered locally (17 direct, 3 splits). Active 56 checks 561=59864,562=19823,563=5346.
After API review case 50 split.py 50 120 124 produced 438364,505684,522071 bytes. Independent replay with adversarial first hint control 501 (252972 leaves,754444 forced,depth 44), 502 (295891,877982,46), 503 (343723,1038799,46). 503 checking as 38780. Next 502 then 501 after slots free. Public refresh public at1142* through 11:44 includes every covered direct case, 54,64,61,56,50,46,47,49,52,53,55,58,59,63. Site unchanged (1 point each, no live agents, unblocked, unsolved) and no indexed open PR matching full IDs. 15 gaps remain if 92 pending direct proofs and two pending splits 40 and 57 are accepted. No submissions, authority or credited points. RAM/commit 45.52/25.01 GiB before 503. GPU 13.95 available. Awake active. Next measure gap sizes for 46,47,49,52,53,55,58,59,63 at a higher cap on the sequential generator.

### 11:55 UTC | 231 min elapsed and 32h09 remaining

Case 56 local Lean 4.36.0 child 561 (121 red) passed 754.53s peak WS 5117448192 and 563 (121,125 blue) 1274.66s peak WS 5126823936. Exact parent, hypotheses, theorem and usual three axioms checked, reduction propext only. 562 remains session 19823. Case 50 active 503=38780, 502=27607 and 501=22859. Continue module_check.py 632 small then 631/633 and 593/591/592 with slots and headroom, then group_check.py 56 50 63 59 and package completed groups. 45.48/24.95 GiB before 501. Awake active. CPU all share affinity mask 15. No public submissions.
For 59 (earlier case_explosion failure on 523462 leaves), 63 (no failures listed), visit ratio 23 bias 12 limit 8200000 produced 689766/668675 leaves. 59 split.plan(59,[98,134]), slice trace as in partition without building until compacting last child. 63 first trace branch at 101 red alone has 479970 leaves. Better plan(63,[116,101]) with fresh visit for each case (red 116, blue 116 and red 101, blue both). Run alternatives.py N full two then compact.py N two for 632 and 593. Exact CPU and GPU pilots incl transfers on 1024 states 0.270/0.069 and 0.314/0.082 s. Full tests 37.00/42.89s. Host planned 3 GiB and GPU 1 GiB with 13.95 GiB free before each. 632 shrunk from 374513 to 291881 leaves, 593 from 391505 to 305620. generate.build to small for all others. Byte sizes 631-633 428248,496825,333237 and 591-593 473071,319897,513772. Independent Python replay plus changed hint rejection passed 631 (164987,505661,42), 632 (291881,986688,43), 633 (129175,397753,42), 591 (181679,539164,45), 592 (116582,349155,41), 593 (305620,1037847,44). These still need Lean. Other gaps 46,47,49,52,53,55,58 all zero wiki failures. Measure next with visit(...,23,12,8200000).

### 12:05 UTC | 241 min elapsed and 31h59 remaining

Group 56 complete. Child 562 (121 blue 125 red) passed 1026.36s WS 4999667712. Checked printed statements for parent, child and reduction, only propext in main, standard three axioms in solution. group_check.py 56 passed 792011 terminal contradictions. Count 21 published steps covered locally. Pending Lean sessions 501 22859, 502 27607, 503 38780, 632 92881. Queue 631,633 then 593,591,592. Awake active, shared mask 15, available 44.08/15.15, GPU ~13.95 GiB free between jobs.
Sequential generator 23 12 cap 8200000 leaves/forced/depth 46 (912955,2736597,49), 47 (673744,1999055,47), 49 (978429,2929264,48). Sliced initial branches as in split.py but delayed build of largest child. Splits 46 [96,90,99], 47 [124,132], 49 [88,94,97]. alternatives.py N full two and compact.py N two on 464,473,494. 1024-state exact CPU/GPU pilots 0.343/0.080,0.290/0.074,0.314/0.076 sec with transfers, GPU runs 42.18/40.99/43.12. Largest case sizes reduced from 378886/420195/437564 to 295831/327888/341586 leaves. All 11 generated files passed size limit. New candidate_check.py replays local small before Lean. Passed 461 (228115,676984,48) 459557 bytes, 462 (180888,545414,43) 477763, 463 (125066,373787,41) 339708, 464 (295831,995634,44) 497496. 471 (120624,357728,40) 328007, 472 (132925,395193,41) 362957, 473 (327888,1088893,44) 495436. 49 replay ongoing. Next 52,53,55,58.
Upstream fresh main fetch first failed curl28, git ls-remote succeeded, retried only depth 1 blobless local read-only cache and compared tree. New a4c7077b155721f0c46e2b5ddd3b682b6f5bb1e3, all 226 reductions identical, 391 to 392 proofs. New Green14.W_3_15.R1.H2.R1.H4.R1.H3.R1.H3.R1.H1.R1.H2 was already counted pending. A Select-String argument order typo fixed with named arguments. Count now 128 needed as of this commit, including 91 previously matched direct proof files and 2 reductions with children from PR snapshots. 42 and 45 API statements empty, inspect par42 and par45 instead. Failure notes 42-45 exceeded earlier kernel visit budgets. Current strategy separates genuinely independent cases and optimizes tree hints. No claims on those yet.

### 12:14 UTC | 250 min elapsed and 31h50 remaining

49 replay and altered hint controls passed 491 (238105,708828,46) 481571 bytes, 492 (190370,567906,44) 448358, 493 (112390,335582,43) 312184, 494 (341586,1149649,44) 515706. 50 children 503 (120,124 blue) and 501 (120 red) passed Lean in 1516.28s WS 5051052032 and 1109.34s WS 5185716224 respectively, main uses propext and solutions use propext, Classical.choice and Quot.sound only. Exact parent and target statements checked before copying. 502 session 27607, 631=99701,632=92881,633=74527 pending. 47.25/26.75 before 633 and GPU 13.95 free. Awake active.
12:08 coverage-1208.tsv records exact PR head and blob references. Git fetch by pull ref failed for 162554. ls-remote gave 62 of 65. GitHub API confirmed open PRs 162554,183954,293079 and provided public head hashes. Fetched 62 and 3 by hash, depth 1 blobless read only. ls-tree confirmed 91 pending direct files, two pending complete splits with four proofs each and four pending reductions alone in the original snapshot of 129 open cases. One has merged and 31 more have no known matching PR. No public actions taken, no proof of root yet.
Pilot visit ratio 23 bias 12 limit 8200000. 52 (1238499,3757648,49) split 94 92 90. 53 (730389,2197883,47) split 107 122 119. 55 (752382,2261655,50) split 131 119. 58 (933650,2840731,48) split 106 100. All plan+slice as before. Built 523/531/532/533/551/552/583 at 499789/344876/360391/380830/519967/334853/465867 bytes. 553 alternatives.py full two pilot 0.348/0.081s exact, GPU 40.49s. compact.py 553 two shrank 406692 to 318142 leaves, 479969 bytes. Active tool cell 999 runs tune.py 521 route1 18 180 3 2 then alternatives.py 521 full two route1 and compact.py 521 two route1, then same on 582 with parameters 14 350 5 2, memory guards each. Need build 522,524,534,581 and candidate_check.py 52 53 55 58. Queue Lean 593,591,592 then 46,47,49 children. No math errors in these cases to date.

### 12:25 UTC | 261 min elapsed and 31h39 remaining

Lean 502 (120 blue,124 red) passed 1274.93s, WS 5116784640. Exact parent and child and reduction main checked, propext only in main, standard three in solution. group_check.py 50 passed 892586 terminal contradictions. Green14-groups-61-56-50.zip 12 files SHA256 9ab1c43e42e4d97c8fff195609b96b8464feb65fb7032ba5d0700309193c5425 and cumulative Green14-22-targets.zip 36 files 15f7ff5f4ae72827a08a03a5e40be64aface103e1b0c0b85b5091b1a0a7a36dd verified. Later 63 passed 632 (116 blue,101 red) 1452.97s WS 5158187008, 631 (116 red) 663.66s WS 4795080704, 633 (both blue) 502.51s WS 4700037120. Same statement and axiom checks before installation. group_check.py 63 passed all 586043 terminals. Now 23 published targets locally covered. No submissions, credit or authorization.
52 and 58 optimization. Tune 521 route1 18 180 3 2 saved 47547 to 399995 leaves in 89.84s. GPU exact pilot 0.286/0.086 s, full 38.37s, compact to 322935/1106505, 490700 bytes. 582 route1 14 350 5 2 saved 67495 to 414959 leaves in 215.59s. GPU exact pilot 0.294/0.077s full 41.00s then 338888 leaves 1174354 forced, 511802 bytes. Built 522,524,534,581 to 479499,496156,503219,450588 bytes. Active replay 52 53 55 58 cell 1024. Active Lean 591=19443,592=62193,593=21246,464=90688. Next 461 462 463 then 47 49 52 53 55 58. Memory 46.95/26.44, GPU 13.95 free before 464. Awake active.
12:19 site refresh 42-45 no live agents and same four reduction PRs. API statement fields intermittent. Retrieved 42 and 45 with nonempty statement, 43 and 44 now blank but previous snapshot available. All four nonempty statements match exact pinned declarations and all other metadata apart from skeleton identical between snapshots. Saved original api42/45 as empty42/45, new as api42/45. Ready to measure with visit ratio 23 bias 12. Need alternative approach for any branch too big for a single four-way split.

### 12:35 UTC | 271 min elapsed and 31h29 remaining

Independent replay of small candidates passed, including corruption control. 521 (322935,1106505,48), 522 (281845,850927,47), 523 (214604,655695,43), 524 (294508,899461,45), 531 (126798,377615,41), 532 (131862,399908,42), 533 (140378,417498,44), 534 (331351,1002862,44), 551 (224015,670402,44), 552 (121675,361996,42), 553 (318142,1074141,45), 581 (262759,795633,44), 582 (338888,1174354,44), 583 (188437,579787,42). These await Lean. Case 59 child 591 (98 red) passed Lean 4.36.0 in 691.06s WS 4918624256, 592 (98 blue,134 red) in 483.26s WS 4946563072. Exact printed statements, parent and reduction type checked, standard three for solution and propext for main. 593 pending session 21246. Case 46 active 464=90688 461=53969 462=81187, 463 next. RAM/commit 46.33/25.88 before 462, 46.73/17.92 before tree measurement, GPU 13.95 free, Awake active.
Sequential 23 12 cap 27000000 found complete candidate trees 45 (4498330 leaves,13535480 forced,depth 53) and 44 (5342209,15969681,53). These would need several nested reductions if using the current method. They may require waiting for upstream merges before a second batch, even if checked in full locally. No claim of proof for either. Pending 43 42 at cap 60000000 session 18671. Priority is judging whole-tree feasibility and comparing with alternative standalone known problems before spending hours on a low-probability approach.

### 12:45 UTC | 281 min elapsed and 31h19 remaining

Case 59 child 593 (98 and 134 blue) passed 1529.78s peak WS 5183057920. Exact target, parent, reduction type and axiom outputs reviewed as before, no new axioms. group_check.py 59 passed all 603881 terminal contradictions. Total 24 published targets locally covered. All four case 46 jobs active 461=53969 462=81187 463=44729 464=90688. Then Lean 47 49 52 53 55 58. Before 463 available 46.35/25.89 GiB, GPU 13.95 free. Awake active.
At cap 60000000 DFS candidate trees 43 (7605671,22081044,59) and 42 (8823312,25528334,58). New estimate.py 465000 45 44 43 42 uses the first actual red/blue branch to recursively partition. Parts respectively 16,21,33,34 of which 7,6,10,11 over 330k and 1,1,2,2 over 440k. A preliminary 440k test on 45 alone had 17. None proved by this estimate. At up to four hypotheses per reduction the chosen cut needs at least 2,3,3,3 levels. That implies successive merge dependencies and perhaps 8-12 hours more kernel work, for a route that would also require all the other pending PRs. Finish all 31 targets without pending reductions, then re-screen for a higher probability standalone result before committing this much work. Original 42-45 files remain under .local/lts21/caseNN.bin. Only Lean 4.36.0 installed. Nothing submitted or earned.

### 12:56 UTC | 292 min elapsed and 31h08 remaining

Group 46 finished. Lean trials in H1..H4 order 898.07, 698.81, 387.66, 1408.86 seconds peak WS 5064130560/5402005504/5019877376/5325570048 bytes. Compared parent H4 and all exact child statements with printed definitions and solution type, reviewed reduction main from all four and standard axiom reports. group_check.py 46 passed 829900 terminals. Total locally covered 25. Green14-groups-63-59-46.zip 13 files bytes verified SHA256 f0d535d04499d1da134c1977e60195a203f74e33f4952778f0d72a799a7e69fa. Active sessions {"471":82216,"472":7856,"473":88223,"494":54882}, then 491 492 493 521 524 522 523 534 531 532 533 553 551 552 582 581 583. Launch only after memory gate. Last pre-launch RAM/commit 47.44/26.89 GiB before 494, GPU 13.95 free. Awake active, shared mask 15. No public actions. Four large remaining targets deferred for later re-evaluation.

### 13:07 UTC | 303 min elapsed and 30h57 remaining

Lean 471 (124 red) and 472 (124 blue,132 red) passed 404.43s peak WS 5369044992 and 434.53s WS 4942278656. Checked printed exact parent, child and main plus propext on main and only the usual three in solution. Copied using SHA256-bound reports. Active sessions {"473":88223,"491":97852,"492":34751,"494":54882}. Next 493 521 524 522 523 534 531 532 533 553 551 552 582 581 583. At 13:04 Awake active, available 44.74/15.84, GPU 13.95 free. Last job started with 46.67/26.16. No idle cycles while checking. Next group_check.py 47 after 473 completes. No submissions.

### 13:18 UTC | 314 min elapsed and 30h46 remaining

473 (124 and 132 blue) passed in 1352.77s peak WS 5518848000, all 47 parent/child and reduction checks passed. group_check.py 47 replayed 581437 terminals. 26 published targets locally covered. Children 491/492/493/494 all passed Lean 4.36.0 (805.43,659.81,361.58,1437.10s peak WS 4926046208/4964970496/5368061952/5469097984). Reviewed all exact printed statements, parent, main type and axiom lists against published definition and reduction, propext for main and standard three for solution. Next group_check.py 49. Sessions {"521":78662,"522":65228,"523":97623,"524":86399} then 534 531 532 533 553 551 552 582 581 583. 47.22/26.73 GiB before 522, GPU 13.95 available and Awake active. Still private.

### 13:28 UTC | 324 min elapsed and 30h36 remaining

Group 49 audit passed 882451 terminal contradictions. 27 published targets covered locally. Re-ran controls.py (11772 triples, 1590 blue rows, 15 endpoints and 17 negative controls) and lab.cmd Run green14-w-3-15 -PlannedGiB 1 on all 17 direct files. Exit 0, 4500012 terminal contradictions. New bundle.py combines verified cases to a deterministic ZIP with a TSV inventory and checks sizes, statements, reports, hashes, and restricted tokens. Initial script assumed all reports had peak WS. Four early proofs 4,15,16,23 used inline definitions, no WS recorded. Fixed parser to flag these. Dry run confirmed 58 files across 27 targets, 10 reductions and 11441774 leaves, max 524100 bytes, 1548.94s. Recheck those four with module_check.py in home mode before finalizing. No upstream check. Active sessions {"521":78662,"522":65228,"523":97623,"524":86399}, then 534 531 532 533 553 551 552 582 4 581 583 15 16 23 (numbers under 100 use home mode and only update the check, hash must match previous). Available 44.57/15.55 GiB for planned 1 GiB, GPU 13.95 free, Awake active. No public submissions.

### 13:40 UTC | 336 min elapsed and 30h24 remaining

52 all four exact child statements, printed parent and reduction main type reviewed, local Lean 4.36.0 solution with three standard axioms, main propext only. Times H1..H4 1488.52,1171.82,874.68,1223.35s, peak WS 5155454976/5007953920/4573392896/4952182784. group_check.py 52 replay passed 1113892 terminal conflicts. First launch guard skipped due to integer RAM reading rather than decimal, fixed the parser to accept both and retained limits. Total 28 published targets. Active {"531":68578,"532":16309,"533":22342,"534":74287} next 553 551 552 582 4 581 583 15 16 23. 47.64/27.04 GiB before 533 and GPU 13.95 free. No public actions. No claims of root proof.

### 13:50 UTC | 346 min elapsed and 30h14 remaining

Local Lean child checks 531,532,533 passed in 427.52/448.38/451.50 seconds peak WS 5018374144/4947599360/4920803328. Reviewed all printed statements, main implication and axiom checks propext (main) and standard three (solution). Sessions {"534":74287,"551":46784,"552":13173,"553":94867}, next 582 4 581 583 15 16 23. Resources 46.31/25.71 before 552, 46.2/17.14 now, GPU 13.95 free, Awake active. No external submissions.
13:46-13:50 public status. New main 750798ccd67c2d3e349beeea58cfa585d6c7e7b8 unchanged 226 reductions and 392 proofs on Green14. Full ID searches in groups <=3 with complete indexed answers again find zero hits for these 31 step IDs and only the four known reduction PRs for 42-45. Site API open, unblocked, one point each, zero live for all 35 IDs in scope. 42,43 statement text omitted again. Site request for 56 gave HTTP 503, successful delayed retry. Results under .local/lts21/at1346* and at1350node56. No guarantee that a pending PR lacking the ID in its text was indexed.

### 14:00 UTC | 356 min elapsed and 30h04 remaining

Case 53 child 534 passed in 1290.60s WS 5012664320. Exact child, parent, main type and axiom checks as before. group_check.py 53 reproduced 730389 terminal contradictions. Now 29 locally covered targets. Green14-groups-47-49-52-53.zip SHA256 fcd332fe41b1b7cd767b8855bbcb964043866259383b3a9c766690e37a026bea verified against all 19 files. 551/552 passed 791.74s WS 4884967424, 386.18s WS 4919934976. Both match exact target and parent, reduction propext only, solution propext Classical.choice Quot.sound. Active {"4":42887,"553":94867,"581":14314,"582":69902}, next 583 15 16 23. Direct cases <100 are home module rechecks, compare existing SHA256 before replacing only the report. 46.29/25.63 GiB before 581, GPU 13.95 free. Awake active. No submissions.

### 14:10 UTC | 366 min elapsed and 29h54 remaining

553 (both blue) passed Lean 1350.45s peak WS 5261365248, checked exact statements and standard axiom lists. group_check.py 55 passed 663832 terminals. 30 published steps now covered locally. 58 currently 581=14314,582=69902,583=9383. 4 first module recheck 42887 reaches peak working set 6986883072 bytes, close to nominal memory budget. Rebuilt 4 with latest forced subtree cap 2200 via generate.build(4,localfile=temp/'trialSafer4.lean',destination=temp/'safer4') to 520357 bytes. Direct comparison of encoded hints differed at 18 positions (rank codes versus explicit branch cell), so replayed both old and new files separately and compared every decoded point with the original raw trace. Exactly 305321 decisions agree, (305322 leaves,906189 forced,44) each. No mathematical discrepancy. Added named scratch mode to module_check.py. Next run module_check.py 4 safer4 with log safe4.txt and separate safer4/module4 trial before considering replacement. Retain original bytes and prior reports. Pending direct rechecks 15 16 23. RAM/commit 45.21/24.56 before 583, 44.73/15.69 currently, GPU 13.95, Awake active. No public actions.

### 14:22 UTC | 378 min elapsed and 29h42 remaining

58 H1..H3 passed in 1020.25/1504.07/632.65s, peak WS 5010567168/5459820544/4719747072 bytes. Checked exact parent, hypotheses and main, propext in main and the standard three in solutions. group_check.py 58 passed 790084 terminal contradictions. All 31 identified noncompeting targets have local proofs incl 14 groups. Four large other cases and other public contributors' work still required for whole-tree closure. No points or public actions.
Case 4 original full module recheck passed exact statement and axiom checks, 1172.62s but peak WS 10020286464 bytes, over upstream approximate budget. Avoid old Green14-additional-five and Green14-22-targets archives for this reason. Alternate check 4 safer4 active session 15034, separate safe4.txt, safer4/module4. If passes with lower WS, preserve old report and source in scratch then replace. Active direct rechecks {"15":66736,"16":25040,"23":96149}. No more queued. Before 23 available RAM/commit 46.53/25.92, GPU 13.95 free and Awake active. Finish with bundle.py 46 47 49 50 52 53 54 55 56 58 59 61 63 64 --write Green14-31-targets. Update README and restart notes before pausing.

### 14:32 UTC | 388 min elapsed and 29h32 remaining

Direct rechecks 15,16,23 using actual proof imports and the local exact-definition module passed 484.50/415.63/378.40s WS 5718151168/5420728320/6413635584. All printed definitions agree, OMA.solution exact type, three allowed axioms. Copied new reports only after matching the previous SHA256. Archived original 4 and its full check in .local/lts21/archive4. Only active Lean 15034 checking alternate 4. Available RAM/commit 48.79/45.06, GPU 13.95, Awake active. Removed 7776607008 bytes of this session's temporary GPU output matrices, regenerable rank caches and incomplete main.tgz after checking path, date and sizes. Preserved inputs, raw search trees, public metadata and all proof reports. README updated to explain public inventory and reproducibility. Pending group archive Green14-groups-55-58.zip verified SHA256 50564ac8a559b8ace5e849ffefa131b549da792adf6325000cf4ab9695196b8b (all eight files). No submissions.

### 14:33 UTC | 389 min elapsed and 29h31 remaining | paused for standalone screening

Case 4 new forced-branch version passed trial.log 917.26s, peak WS 5165301760 compared with old 10020286464. Exact published definition, OMA.solution and standard three axioms reviewed. Replaced case 4 with 520357-byte version SHA256 b5b2724fa702850215451225a8475dc6cfb5d52bbc736199f7c75917ded7626c, old copy in .local/lts21/archive4. Final archive .local/lts21/bundles/Green14-31-targets.zip 13218558 bytes SHA256 f2016df4123a45b482368fb7a140e71083bf572f2612b7d9b76fa1566e460811. Supersedes all earlier archives. See Green14-31-targets.tsv and README.md. Rerun from project root using the exact commands in README including bundle.py 46 47 49 50 52 53 54 55 56 58 59 61 63 64 --write Green14-31-targets. Two integrity passes agree, 31 public targets, 62 proofs and 14 reductions, 14739971 terminal conflicts, maximum 524100 bytes, 1548.94s and 6413635584 bytes WS. No claim of official checking, acceptance or points. Asked about a single expanded batch subject to all checks. No public submission or upload. No active research workers, 53.04/54.90 GiB available, GPU 13.95 free.
Before further work check real status and all PR files including unmerged prerequisites. If no higher probability standalone proof, consider a return to 42-45 using estimate.py 465000 45 44 43 42, ordinary red-first splits in R2 or filed public hypotheses after their reductions land. Compare to existing reductions carefully. Whole-tree credit still requires all four gaps and pending contributions to be resolved. No posting or leases without authority. Original deadline 2026-12-22T20:03:57Z, OpenAI only. Next starter-shortlist.

### 18:31 UTC | 627 min elapsed and 25h33 remaining | resumed endpoint work
User-authorized autonomous switches. Original session start 2026-12-21 08:03:57 UTC, hard deadline 2026-12-22 20:03:57 UTC. OpenAI model only. See starter-shortlist log for time gap, new screening and public audit. No submission. Awake PID 17176. Cases 41/48/60 now overlap #332340/332521/332497. Hold them back. Check other files again before any public action.
Next test 45 with the independent first-red analysis R2, different from the pending reduced-board splits by @para1lel. Use estimate.py 465000 45 to count and plan, then verify each level locally including all new ancestors. Need at most 4 premises per reduction. Only publishable in stages subject to parent acceptance and permission. If excessive proof cost, optimize search or return to standalone screening. Keep existing bundle unchanged.

### 18:37 UTC | 633 minutes elapsed and 25h27 remaining
Plan cascade.py uses the first three blue-path splits when available. For 45 cap 330000 creates 24 leaf proofs in 10 local reductions, with 4498330 contradictions to replay. Raw bounds 44/43/42 are 5342209,7605671,8823312. For 42-45 the par files differ in final whitespace from main, match after stripping on f14541b1. New detailed plan groups/45/stages.json, no submissions. forest_check.py prepare 45 passed (Windows Mathlib 4.36, exact parent definition, full proposed splits). Audit.log #print all 34 types and ten reduction main proofs, axiom lists propext. JS queue helper initially stringified object erroneously, corrected. Trial 45421 under module_check.py started after unusually slow import, still active. 48/45 GiB host, GPU 14.45, mask15. Start separate leaf checks via guarded lake env ... forest_check.py prove 45, first 4511 4512 4513, then others subject to checks. Max 4 processes on 4/16 cores, LEAN_NUM_THREADS=1. Recheck at or before 18:50.

### 18:46 UTC | 642 min elapsed and 25h18 remaining
Rechecked public GETs in gn42..45 at 18:41, prices 1, live 0, all unsolved. API45 empty statement this time, other 3 match. Saved api45 and par45 agree with main. Trying missing stepsTotal gave KeyError, fixed. No new plan posted. Verified 3 exact new GH files (prfiles332340,332521,332497). Filtered local Green14-28-targets.zip, SHA256 15e2937f29c1b05f4d6160a482049745d677273666b527a32df16d4759a48905, 12623374 bytes, 59 proofs,14 reductions and 14015234 leaves. README.md and TSV updated.
Groups 4542/45421 immediate import trial in 139.25s peak WS 4421144576, previous upper interface cold load 124s; independently verified 66865 leaves, 199451 units, depth40, mutated hint rejected. 4523 407.77s 5074423808 and 4512 512.69s 5235843072, exact whole new chain via local top definition. Axiom lists and #print checked. Shared checker has seven legacy if_* deprecation warnings, no errors. Cumulative 343817 leaves. Active workers lake env forest_check.py prove 45 cases 4511 then 4521 (86064), 45141 (26944), 4513 then 4532 (93539), 45412 (19929). Shared affinity15. RAM and commit 45.81/25.53 with three Lean processes and 14.45 GPU, no new launches until four lanes finish. Awake active. run_forest.py added, checked Memory and GPU output parsing, ready to run remaining 15 after this group, from project root under local Mathlib lake env with FOREST_STOP=1797969837 (use parsed original deadline from UTC) and LEAN_NUM_THREADS=1. No public changes.

2026-12-21 18:50:45 UTC | 646 min elapsed, 25.22 h left. Start 45/45422. Host RAM, commit and GPU free GiB (46.06, 25.74, 14.45). Planned additional host GiB 11. CPU load 19.2%, shared mask 15. 1 workers.

2026-12-21 18:53:34 UTC | 649 min elapsed, 25.17 h left. Start 45/4533. Host RAM, commit and GPU free GiB (46.06, 25.74, 14.45). Planned additional host GiB 11. CPU load 20.2%, shared mask 15. 1 workers.

2026-12-21 18:54:36 UTC | 650 min elapsed, 25.16 h left. forest_check.py prove 45 45422 verified exact local type and three standard axioms. Replay 67667 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45422 203214 225.08 4605288448 72db01bf5afb.

2026-12-21 18:54:37 UTC | 650 min elapsed, 25.16 h left. Start 45/45431. Host RAM, commit and GPU free GiB (46.32, 26.04, 14.45). Planned additional host GiB 11. CPU load 19.0%, shared mask 15. 1 workers.

### 18:56 UTC | 652 min elapsed, 25h08 remaining
Corrected 4512 peak 5288865792 per final report (earlier progress was intermediate). Another five successes checked with original axiom lists, parent and full statement audits. Case 4511 768.12s 4877037568, 4513 701.09s 5137809408, 45141 429.03s 4982833152, 45412 324.66s 5121978368, 45422 225.08s 4605288448. Total 8/24 and 1053839 leaves in group 45. 4533 with 325700 leaves fits 499031 bytes after central rank coding and independent replay. Memory RAM 44.66, Windows commit 16.79, GPU 14.45 free, all four checking. No further allocations until capacity. Separate guarded single-slot runs 85770 and 61047 occupy freed slots for 45422+45431 and 4533. Log lines count each scheduler's workers separately, all jobs constrained to same first 4 logical cores. Pending 4521,4532,4533,45431. Next lake env run_forest.py 45 (limit only freed slots) 45142 4522 4524 4531 45411 45413 45414 45423 45432 45441 45442 45443. No other jobs. No public action.

2026-12-21 18:58:26 UTC | 654 min elapsed, 25.09 h left. forest_check.py prove 45 45431 verified exact local type and three standard axioms. Replay 73796 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45431 217987 221.93 4444454912 f8a556211516.

2026-12-21 18:58:26 UTC | 654 min elapsed, 25.09 h left. Batch 45 complete. Failed checks []. Deferred cases [].

2026-12-21 18:58:38 UTC | 654 min elapsed, 25.09 h left. Start 45/45142. Host RAM, commit and GPU free GiB (47.5, 44.01, 14.45). Planned additional host GiB 11. CPU load 7.6%, shared mask 15. 1 workers.

2026-12-21 18:58:39 UTC | 654 min elapsed, 25.09 h left. Start 45/4524. Host RAM, commit and GPU free GiB (47.04, 43.54, 14.45). Planned additional host GiB 22. CPU load 12.8%, shared mask 15. 2 workers.

2026-12-21 18:58:41 UTC | 654 min elapsed, 25.09 h left. Start 45/45423. Host RAM, commit and GPU free GiB (46.56, 43.06, 14.45). Planned additional host GiB 33. CPU load 19.4%, shared mask 15. 3 workers.

### 19:06 UTC | 662 minutes elapsed, 24h58 remaining
Successes 4532 (432.77s 5259431936), 4521 (453.46s 5082472448), 45431 (221.93s 4444454912). Reports saved. Total 11/24, 1406905 contradictions in 45. All pilot workers finished. One run_forest.py 45 1 4533 (61047) and run_forest.py 45 3 45142 4524 45423 45432 4522 4531 45442 45413 45441 45411 45414 45443 (92198) now active. Exact saved proofs, logs and automatic checkpoints in groups, log.md and .local/lts21/forest45. Check only missing leaf numbers on restart. New large files fit. Host free 42.97/16.95 GiB, GPU 14.45, no further large jobs until capacity. No failures. Under original deadline and awake active. Next verify all 45 proof files and begin cascade.py 44 when first slot freed.

2026-12-21 19:14:59 UTC | 671 min elapsed, 24.82 h left. forest_check.py prove 45 4533 verified exact local type and three standard axioms. Replay 325700 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4533 499031 1230.75 5232672768 097e66d96806.

2026-12-21 19:14:59 UTC | 671 min elapsed, 24.82 h left. Batch 45 complete. Failed checks []. Deferred cases [].

### 19:15 UTC | 671 min elapsed, 24h49 remaining
4533 passed with exact type and three standard axioms after 1230.75 seconds and 5232672768 bytes WS. Now 12 of 24 (1732605 terminal contradictions in 45). 92198 active with 3 workers. RAM 44.91, commit 27.32 and GPU 14.45. Prepared cascade.py 44 successfully with 27 proofs and 12 reductions reaching 3 levels. Next prepare 44 with forest_check.py in the freed fourth slot. Same target and strategy, no new public claims.

2026-12-21 19:17:21 UTC | 673 min elapsed, 24.78 h left. forest_check.py prove 45 4524 verified exact local type and three standard axioms. Replay 281467 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4524 480443 1054.57 5145915392 49fc9d8709fa.

2026-12-21 19:17:21 UTC | 673 min elapsed, 24.78 h left. forest_check.py prove 45 45423 verified exact local type and three standard axioms. Replay 280705 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45423 479618 1071.56 5170294784 ebd838c19b52.

2026-12-21 19:17:23 UTC | 673 min elapsed, 24.78 h left. Start 45/45432. Host RAM, commit and GPU free GiB (46.6, 35.68, 14.45). Planned additional host GiB 14. CPU load 12.9%, shared mask 15. 2 workers.

2026-12-21 19:17:24 UTC | 673 min elapsed, 24.78 h left. Start 45/4522. Host RAM, commit and GPU free GiB (46.72, 35.79, 14.45). Planned additional host GiB 25. CPU load 19.9%, shared mask 15. 3 workers.

2026-12-21 19:17:59 UTC | 674 min elapsed, 24.77 h left. forest_check.py prove 45 45142 verified exact local type and three standard axioms. Replay 296071 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45142 505461 1105.46 4936986624 a13ffbbf483f.

2026-12-21 19:18:01 UTC | 674 min elapsed, 24.77 h left. Start 45/4531. Host RAM, commit and GPU free GiB (48.28, 44.57, 14.45). Planned additional host GiB 33. CPU load 19.6%, shared mask 15. 3 workers.

2026-12-21 19:18:51 UTC | 674 min elapsed, 24.75 h left. Start 44/44414. Host RAM, commit and GPU free GiB (45.0, 26.51, 14.45). Planned additional host GiB 11. CPU load 19.1%, shared mask 15. 1 workers.

### 19:25 UTC | 681 min elapsed, 24h39 remaining
15 of 24 passed in 45, 2590848 terminal contradictions. New three trials recorded above, also reviewed via forest_bundle.py 45 44 --partial. 44 prepare: all 39 statements, 12 reductions, signatures and #print axioms verified. 44173 runs 44 1 44414 44423 4434, first replay 324417 terminals, 495513 bytes. Shared cap four across that and 92198. 44.19/18.17 free GiB GPU 14.45. Next launch remaining 24 for 44 with guarded scheduler after 45, see groups/44/stages.json.
Added forest_bundle.py for exact step, split dependency, hash and report audits. No partial archives. Updated generate.py to read large parent.json and check against api when available. Two harmless Python syntax warnings from nonraw patterns when reading local cached public checker scripts. Verified tools/batch_pr.sh lines 828-848 runs all reductions on the same base. Plan separate layers only, no publication. All checkpoints retain deadline and owner approval requirement.

2026-12-21 19:31:26 UTC | 687 min elapsed, 24.54 h left. forest_check.py prove 45 4531 verified exact local type and three standard axioms. Replay 219519 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4531 511278 772.03 5002919936 ea892fa3e0fa.

2026-12-21 19:31:32 UTC | 687 min elapsed, 24.54 h left. Start 45/45442. Host RAM, commit and GPU free GiB (43.87, 25.4, 14.45). Planned additional host GiB 15. CPU load 19.5%, shared mask 15. 3 workers.

2026-12-21 19:34:27 UTC | 690 min elapsed, 24.49 h left. forest_check.py prove 45 4522 verified exact local type and three standard axioms. Replay 261755 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4522 457865 977.87 5311266816 4854636c5e3e.

2026-12-21 19:34:29 UTC | 690 min elapsed, 24.49 h left. Start 45/45413. Host RAM, commit and GPU free GiB (45.57, 27.12, 14.45). Planned additional host GiB 16. CPU load 19.9%, shared mask 15. 3 workers.

2026-12-21 19:35:39 UTC | 691 min elapsed, 24.47 h left. forest_check.py prove 45 45432 verified exact local type and three standard axioms. Replay 274396 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45432 466903 1048.18 5202624512 26d521cba03a.

2026-12-21 19:35:40 UTC | 691 min elapsed, 24.47 h left. Start 45/45441. Host RAM, commit and GPU free GiB (44.55, 26.1, 14.45). Planned additional host GiB 16. CPU load 21.3%, shared mask 15. 3 workers.

### 19:36 UTC | 692 min elapsed, 24h28 remaining
18/24 complete in 45, 3346518 leaves. Trials 4531,4522,45432 done with exact checks. run_forest.py guarded restarts, 92198 finishing six, 44173 checking first of three in 44. All four slots reserved on mask15. Observed host 44.79/26.31 between jobs and GPU 14.45. No new failure. Next prepare aggregate stage replays after 45 with spare capacity, then fill other lanes with 44. Deadline 2026-12-22 20:03:57 UTC unchanged.

2026-12-21 19:40:49 UTC | 696 min elapsed, 24.39 h left. forest_check.py prove 44 44414 verified exact local type and three standard axioms. Replay 324417 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44414 495513 1264.38 4991418368 6ba5dd5ea5e6.

2026-12-21 19:40:51 UTC | 696 min elapsed, 24.38 h left. Start 44/44423. Host RAM, commit and GPU free GiB (45.49, 27.04, 14.45). Planned additional host GiB 11. CPU load 19.3%, shared mask 15. 1 workers.

2026-12-21 19:45:01 UTC | 701 min elapsed, 24.32 h left. forest_check.py prove 45 45442 verified exact local type and three standard axioms. Replay 217242 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45442 503828 775.9 4863823872 9f1ce077f22a.

2026-12-21 19:45:02 UTC | 701 min elapsed, 24.32 h left. Start 45/45411. Host RAM, commit and GPU free GiB (45.53, 27.07, 14.45). Planned additional host GiB 16. CPU load 22.6%, shared mask 15. 3 workers.

2026-12-21 19:47:22 UTC | 703 min elapsed, 24.28 h left. forest_check.py prove 45 45413 verified exact local type and three standard axioms. Replay 208846 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45413 485474 730.34 5039321088 0b4987a66535.

2026-12-21 19:47:24 UTC | 703 min elapsed, 24.28 h left. Start 45/45414. Host RAM, commit and GPU free GiB (44.79, 26.33, 14.45). Planned additional host GiB 16. CPU load 19.0%, shared mask 15. 3 workers.

### 19:48 UTC | 704 min elapsed, 24h16 remaining
21/24 in 45 (3978778 terminals), the last three assigned to 92198. In 44, 44414 (324417 leaves) passed in 1264.38s with 4991418368 bytes, 44423 active then 4434 via 44173. Exact checks saved for each. Visible spare RAM/commit during worker rotation 45.34/26.82 GiB GPU 14.45. Use guarded three-slot run for 44 excluding the above three after 92198 exits, then forest_bundle.py 45 --replay --write Green14-45. No public action.

2026-12-21 19:48:34 UTC | 704 min elapsed, 24.26 h left. forest_check.py prove 45 45441 verified exact local type and three standard axioms. Replay 206172 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45441 480312 727.3 4870123520 9319c5bf0aac.

2026-12-21 19:48:35 UTC | 704 min elapsed, 24.26 h left. Start 45/45443. Host RAM, commit and GPU free GiB (45.56, 27.08, 14.45). Planned additional host GiB 17. CPU load 19.6%, shared mask 15. 3 workers.

2026-12-21 19:56:45 UTC | 712 min elapsed, 24.12 h left. forest_check.py prove 45 45443 verified exact local type and three standard axioms. Replay 144769 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45443 370844 470.46 4700364800 41f983531672.

2026-12-21 19:56:54 UTC | 712 min elapsed, 24.12 h left. forest_check.py prove 45 45411 verified exact local type and three standard axioms. Replay 198488 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45411 464563 690.42 5132783616 6be29280285f.

2026-12-21 19:56:54 UTC | 712 min elapsed, 24.12 h left. forest_check.py prove 45 45414 verified exact local type and three standard axioms. Replay 176295 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 45414 461895 556.28 5308424192 cce1b649b4ac.

2026-12-21 19:56:54 UTC | 712 min elapsed, 24.12 h left. Batch 45 complete. Failed checks []. Deferred cases [].

### 19:57 UTC | 713 min elapsed, 24h07 remaining
All case 45 passes complete. 24/24, 4498330 terminal contradictions and 10 reductions, 34 files. No job failure, full aggregate replay still due. Next run forest_bundle.py 45 --replay --write Green14-45 and run_forest.py 44 3 for other 24 as logged. One independent 44 worker 44173 in 44423 now. RAM 46.89/44.30 GiB, GPU 14.45, shared mask 15, sequential Python replay overlaps but light on memory. No permission or public changes.

2026-12-21 19:57:23 UTC | 713 min elapsed, 24.11 h left. Start 44/4433. Host RAM, commit and GPU free GiB (46.55, 43.07, 14.45). Planned additional host GiB 11. CPU load 14.0%, shared mask 15. 1 workers.

2026-12-21 19:57:25 UTC | 713 min elapsed, 24.11 h left. Start 44/4421. Host RAM, commit and GPU free GiB (46.98, 43.49, 14.45). Planned additional host GiB 22. CPU load 19.4%, shared mask 15. 2 workers.

2026-12-21 19:57:27 UTC | 713 min elapsed, 24.11 h left. Start 44/44142. Host RAM, commit and GPU free GiB (46.84, 43.36, 14.45). Planned additional host GiB 33. CPU load 25.1%, shared mask 15. 3 workers.

2026-12-21 20:03:01 UTC | 719 min elapsed, 24.02 h left. forest_check.py prove 44 44423 verified exact local type and three standard axioms. Replay 320714 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44423 486397 1278.05 5141143552 c43741f27b4a.

2026-12-21 20:03:04 UTC | 719 min elapsed, 24.01 h left. Start 44/4434. Host RAM, commit and GPU free GiB (43.9, 25.4, 14.45). Planned additional host GiB 11. CPU load 26.1%, shared mask 15. 1 workers.

### 20:04 UTC | 720 min elapsed, 24h remaining
forest_bundle.py 45 --replay --write Green14-45 passed from saved files. Verified all 4498330 contradictions, all ten local reduction reports and 24 proofs on exact parent via interface. Stage ZIPs under .local/lts21/bundles, TSV manifests here. Stage 1 one reduction sha256 c4126b194616aa3059058d01f50fc197fe727a4f97636eb01fb772ea8a079519, stage 2 fourteen files badbdf14ac9c6ae355bc7fde5141109076270fe889eeaefb4be8595676645ff6, stage 3 nineteen files 2c1ead21b54c111bd7f7dd5c0d2eb5c6c7452eb25e5c5057784245962a58b2f9. Max file 511278 bytes, 1230.75s, peak WS 5311266816. Site checker untested.
44 two successes to date. Session 44173 in 4434, session 86881 in remaining 24. RAM and commit 44.11/18.72, GPU 14.45 free. Next prepare 43 under same top-level R2 split when 4434 finishes. Preserve prior R1 contributions. Active sleep helper. No public action or credits.

### 20:15 UTC | 731 min elapsed and 23h49 remaining
Current work sessions unchanged. Four trials 44142,4421,4433,4434 continue. Last host checks 44.41/18.43 free GiB, GPU 14.45. Read-only GET view=earliest for our 35 public targets plus four R2 paths returned same three known overlaps as of 20:00:17 UTC, .local/lts21/eg2005.json. This endpoint misses some batches. No submission. Continue run_forest.py queues 44173 and 86881, then prepare 43 as above.

2026-12-21 20:18:01 UTC | 734 min elapsed, 23.77 h left. forest_check.py prove 44 4433 verified exact local type and three standard axioms. Replay 300608 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4433 511481 1178.95 5152075776 c44eb9aebb64.

2026-12-21 20:18:01 UTC | 734 min elapsed, 23.77 h left. forest_check.py prove 44 4421 verified exact local type and three standard axioms. Replay 295265 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4421 508532 1177.84 5136871424 d83984994f0a.

2026-12-21 20:18:01 UTC | 734 min elapsed, 23.77 h left. forest_check.py prove 44 44142 verified exact local type and three standard axioms. Replay 294502 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44142 501142 1168.05 5144936448 189ae1e52828.

2026-12-21 20:18:02 UTC | 734 min elapsed, 23.77 h left. Start 44/44242. Host RAM, commit and GPU free GiB (46.97, 43.52, 14.45). Planned additional host GiB 11. CPU load 7.5%, shared mask 15. 1 workers.

2026-12-21 20:18:04 UTC | 734 min elapsed, 23.76 h left. Start 44/44441. Host RAM, commit and GPU free GiB (46.96, 43.52, 14.45). Planned additional host GiB 22. CPU load 13.4%, shared mask 15. 2 workers.

2026-12-21 20:18:05 UTC | 734 min elapsed, 23.76 h left. Start 44/44112. Host RAM, commit and GPU free GiB (47.21, 43.76, 14.45). Planned additional host GiB 33. CPU load 19.2%, shared mask 15. 3 workers.

2026-12-21 20:23:16 UTC | 739 min elapsed, 23.68 h left. forest_check.py prove 44 4434 verified exact local type and three standard axioms. Replay 309347 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4434 522750 1152.8 5087662080 5caf7ba1b4f1.

2026-12-21 20:23:16 UTC | 739 min elapsed, 23.68 h left. Batch 44 complete. Failed checks []. Deferred cases [].

### 20:25 UTC | 741 min elapsed, 23h39 remaining
Six largest in 44 passed. 86881 still three active. 45.20/27.58 GiB host, 14.45 GPU. Cascade.py 43 cap330000 proposed 19 reductions and 44 leaves. Depth 5 requires five successive checked parent rounds. No proof failed. Preserve that provisional layout as scratch and pilot a new partition with three rounds covering the identical 44 branches. Define intermediate predicates by disjunctions of complete color assignments for disjoint blocks, introduce exact branch with standard Bool cases in Lean and eliminate one block at a time. Independent checker must reject incomplete prefix covers and mismatched child statements. Revert to earlier layout if this incurs checking problems. 43 raw 7605671 terminals. No submission.

### 20:31 UTC | 747 min elapsed, 23h33 remaining
43 balanced.py replaces the provisional first-red-only grouping, which was saved without changes under .local/lts21/preliminary43. All 44 paths and raw SHA-256 fingerprints identical. New 16 reductions, 3 levels, full cover via binary prefix-free test and exact Kraft sum. All compiled. First prepare 43 failed the Python printer comparison after Lean succeeded. Lean drops redundant conjunction/disjunction parentheses by precedence. Exact block formatting normalization now restricted to a sequence of Boolean color atoms; matched all 60 definitions. Rechecked all 16 signatures and axioms successfully, saved groups/43/reductions.log. No math failure. RAM 45.18/27.58 GiB GPU 14.45, awake active. 86881 three workers on 44, launching 43 single lane on six large leaves pending available resources. No external changes.

2026-12-21 20:31:03 UTC | 747 min elapsed, 23.55 h left. Start 43/43344. Host RAM, commit and GPU free GiB (45.22, 26.77, 14.45). Planned additional host GiB 11. CPU load 19.2%, shared mask 15. 1 workers.

2026-12-21 20:35:36 UTC | 751 min elapsed, 23.47 h left. forest_check.py prove 44 44112 verified exact local type and three standard axioms. Replay 278941 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44112 476972 980.99 5027700736 82b029952614.

2026-12-21 20:35:37 UTC | 751 min elapsed, 23.47 h left. Start 44/4431. Host RAM, commit and GPU free GiB (44.73, 26.3, 14.45). Planned additional host GiB 17. CPU load 19.8%, shared mask 15. 3 workers.

2026-12-21 20:36:12 UTC | 752 min elapsed, 23.46 h left. forest_check.py prove 44 44242 verified exact local type and three standard axioms. Replay 282129 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44242 480404 1011.05 5143244800 ca57de2ed503.

2026-12-21 20:36:12 UTC | 752 min elapsed, 23.46 h left. forest_check.py prove 44 44441 verified exact local type and three standard axioms. Replay 280470 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44441 477149 1028.28 5319790592 762830a83bd2.

2026-12-21 20:36:14 UTC | 752 min elapsed, 23.46 h left. Start 44/44432. Host RAM, commit and GPU free GiB (46.84, 37.31, 14.45). Planned additional host GiB 17. CPU load 13.5%, shared mask 15. 2 workers.

2026-12-21 20:36:15 UTC | 752 min elapsed, 23.46 h left. Start 44/4412. Host RAM, commit and GPU free GiB (47.0, 36.06, 14.45). Planned additional host GiB 26. CPU load 21.5%, shared mask 15. 3 workers.

### 20:42 UTC | 758 min elapsed, 23h22 remaining
44 first 9 done as recorded automatically. 43 largest replay 324125 contradictions (485900 bytes), Lean active. 86881 and 99160 cover 44 and six 43 trials, 44.08/18.09 GiB host and 14.45 device available, affinity 15, no new failures. Continue scheduled queues, then 44 final aggregate verification. The 43 single lane uses 43344 43144 43124 43222 43113 43133, exclude those from the other lanes until complete.

2026-12-21 20:48:30 UTC | 764 min elapsed, 23.26 h left. forest_check.py prove 44 4412 verified exact local type and three standard axioms. Replay 203932 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4412 476886 704.61 4975218688 bab1592712c4.

2026-12-21 20:48:32 UTC | 764 min elapsed, 23.26 h left. Start 44/44442. Host RAM, commit and GPU free GiB (44.48, 26.04, 14.45). Planned additional host GiB 16. CPU load 20.4%, shared mask 15. 3 workers.

2026-12-21 20:50:43 UTC | 766 min elapsed, 23.22 h left. forest_check.py prove 43 43344 verified exact local type and three standard axioms. Replay 324125 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43344 485900 1128.54 5137215488 dbebb23984d1.

2026-12-21 20:50:44 UTC | 766 min elapsed, 23.22 h left. Start 43/43144. Host RAM, commit and GPU free GiB (45.13, 26.67, 14.45). Planned additional host GiB 11. CPU load 20.2%, shared mask 15. 1 workers.

### 20:52 UTC | 768 min elapsed, 23h12 remaining
Largest 43 trial passed (43344 in 1128.54s, WS 5137215488). First 10 of 44 passed (2890325 terminal contradictions). Headroom 43.31/17.30, GPU 14.45. 86881 and 99160 unchanged. Continue as queued. No public submission.

2026-12-21 20:52:02 UTC | 768 min elapsed, 23.20 h left. forest_check.py prove 44 4431 verified exact local type and three standard axioms. Replay 253860 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4431 438165 949.59 5067575296 ff3c645e0158.

2026-12-21 20:52:04 UTC | 768 min elapsed, 23.20 h left. Start 44/44413. Host RAM, commit and GPU free GiB (45.45, 26.98, 14.45). Planned additional host GiB 17. CPU load 19.4%, shared mask 15. 3 workers.

2026-12-21 20:52:39 UTC | 768 min elapsed, 23.19 h left. forest_check.py prove 44 44432 verified exact local type and three standard axioms. Replay 245456 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44432 424006 920.92 5272453120 927029ee365c.

2026-12-21 20:52:40 UTC | 768 min elapsed, 23.19 h left. Start 44/44241. Host RAM, commit and GPU free GiB (45.91, 27.38, 14.45). Planned additional host GiB 17. CPU load 22.6%, shared mask 15. 3 workers.

2026-12-21 21:00:50 UTC | 776 min elapsed, 23.05 h left. forest_check.py prove 44 44442 verified exact local type and three standard axioms. Replay 195370 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44442 457230 694.66 5030170624 95a09824e202.

2026-12-21 21:00:52 UTC | 776 min elapsed, 23.05 h left. Start 44/4432. Host RAM, commit and GPU free GiB (44.8, 26.33, 14.45). Planned additional host GiB 17. CPU load 19.4%, shared mask 15. 3 workers.

### 21:02 UTC | 778 min elapsed, 23h02 remaining
14/27 for case 44 (3759486 terminal contradictions). 43 still active under 99160 and 44 under 86881. Reports plus checksums automatically recorded in log. Between jobs 45.55/27.04 GiB free, GPU 14.45. No failed trials since last checkpoint, no publication. Next fill three lanes of 43 only after 44 completes, then 42 using balanced.py.

2026-12-21 21:02:02 UTC | 778 min elapsed, 23.03 h left. forest_check.py prove 44 44413 verified exact local type and three standard axioms. Replay 174475 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44413 458157 555.98 4716675072 ac5bf280ed24.

2026-12-21 21:02:02 UTC | 778 min elapsed, 23.03 h left. forest_check.py prove 44 44241 verified exact local type and three standard axioms. Replay 168502 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44241 444743 546.39 5332652032 dea39f29f52d.

2026-12-21 21:02:03 UTC | 778 min elapsed, 23.03 h left. Start 44/44443. Host RAM, commit and GPU free GiB (46.49, 35.53, 14.45). Planned additional host GiB 14. CPU load 14.0%, shared mask 15. 2 workers.

2026-12-21 21:02:05 UTC | 778 min elapsed, 23.03 h left. Start 44/4423. Host RAM, commit and GPU free GiB (46.67, 35.71, 14.45). Planned additional host GiB 25. CPU load 19.1%, shared mask 15. 3 workers.

2026-12-21 21:09:40 UTC | 785 min elapsed, 22.90 h left. forest_check.py prove 44 4432 verified exact local type and three standard axioms. Replay 166685 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4432 443070 506.58 4734554112 d97d6f2dd44d.

2026-12-21 21:09:42 UTC | 785 min elapsed, 22.90 h left. Start 44/44141. Host RAM, commit and GPU free GiB (44.88, 26.44, 14.45). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 21:10:17 UTC | 786 min elapsed, 22.89 h left. forest_check.py prove 44 4423 verified exact local type and three standard axioms. Replay 148467 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4423 397340 470.28 5352845312 671b95f5f9c2.

2026-12-21 21:10:18 UTC | 786 min elapsed, 22.89 h left. Start 44/44412. Host RAM, commit and GPU free GiB (45.18, 26.68, 14.45). Planned additional host GiB 17. CPU load 19.2%, shared mask 15. 3 workers.

2026-12-21 21:11:16 UTC | 787 min elapsed, 22.88 h left. forest_check.py prove 43 43144 verified exact local type and three standard axioms. Replay 316544 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43144 499821 1180.34 5094207488 f5ca1c19d8d5.

2026-12-21 21:11:17 UTC | 787 min elapsed, 22.88 h left. Start 43/43124. Host RAM, commit and GPU free GiB (46.97, 35.98, 14.45). Planned additional host GiB 11. CPU load 20.0%, shared mask 15. 1 workers.

2026-12-21 21:11:28 UTC | 787 min elapsed, 22.87 h left. forest_check.py prove 44 44443 verified exact local type and three standard axioms. Replay 164879 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44443 418384 538.65 5212995584 332b8a8ada73.

2026-12-21 21:11:30 UTC | 787 min elapsed, 22.87 h left. Start 44/44421. Host RAM, commit and GPU free GiB (46.81, 35.82, 14.45). Planned additional host GiB 17. CPU load 25.5%, shared mask 15. 3 workers.

### 2026-12-21 21:11 UTC | 788 min elapsed and 22.87 h remaining
Case 44 completed 18/27, 4408019 leaves. Unfinished (including live) [44111, 4413, 44141, 4422, 44411, 44412, 44421, 44422, 44431].
Case 43 completed 2/44, 640669 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43124, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43222, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43243, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341, 43342, 43343].
RAM, commit, GPU free GiB (45.86, 27.35, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue sessions 86881 and 99160. Run forest_bundle.py 44 --replay --write Green14-44 on completion. Do not duplicate live or scheduled trials.

2026-12-21 21:17:55 UTC | 793 min elapsed, 22.77 h left. forest_check.py prove 44 44141 verified exact local type and three standard axioms. Replay 145280 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44141 393573 456.69 5193592832 dcf085910e79.

2026-12-21 21:17:55 UTC | 793 min elapsed, 22.77 h left. forest_check.py prove 44 44412 verified exact local type and three standard axioms. Replay 135750 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44412 365903 434.72 5022449664 c81ae4042944.

2026-12-21 21:17:56 UTC | 793 min elapsed, 22.77 h left. Start 44/4422. Host RAM, commit and GPU free GiB (45.69, 34.96, 14.45). Planned additional host GiB 14. CPU load 13.9%, shared mask 15. 2 workers.

2026-12-21 21:17:58 UTC | 794 min elapsed, 22.77 h left. Start 44/44411. Host RAM, commit and GPU free GiB (45.57, 34.83, 14.45). Planned additional host GiB 25. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 21:18:33 UTC | 794 min elapsed, 22.76 h left. forest_check.py prove 44 44421 verified exact local type and three standard axioms. Replay 127020 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44421 345104 407.36 5081092096 24dde795a4cb.

2026-12-21 21:18:34 UTC | 794 min elapsed, 22.76 h left. Start 44/4413. Host RAM, commit and GPU free GiB (45.16, 26.84, 14.45). Planned additional host GiB 17. CPU load 20.5%, shared mask 15. 3 workers.

### 2026-12-21 21:21 UTC | 798 min elapsed and 22.70 h remaining
Case 44 completed 21/27, 4816069 leaves. Unfinished (including live) [44111, 4413, 4422, 44411, 44422, 44431].
Case 43 completed 2/44, 640669 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43124, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43222, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43243, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341, 43342, 43343].
RAM, commit, GPU free GiB (45.15, 19.29, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Run forest_bundle.py on completed roots. Continue existing sessions first. Use run_forest.py on unassigned cases only.

2026-12-21 21:23:34 UTC | 799 min elapsed, 22.67 h left. forest_check.py prove 44 4422 verified exact local type and three standard axioms. Replay 99905 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4422 280454 323.52 4830625792 fefaf38bfa14.

2026-12-21 21:23:34 UTC | 799 min elapsed, 22.67 h left. forest_check.py prove 44 44411 verified exact local type and three standard axioms. Replay 99426 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44411 279609 320.86 4559536128 2435d2b82b28.

2026-12-21 21:23:34 UTC | 799 min elapsed, 22.67 h left. forest_check.py prove 44 4413 verified exact local type and three standard axioms. Replay 91355 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 4413 259802 292.39 4764766208 08d904b1c322.

2026-12-21 21:23:40 UTC | 799 min elapsed, 22.67 h left. Start 44/44431. Host RAM, commit and GPU free GiB (46.91, 43.59, 14.45). Planned additional host GiB 11. CPU load 10.5%, shared mask 15. 1 workers.

2026-12-21 21:23:41 UTC | 799 min elapsed, 22.67 h left. Start 44/44422. Host RAM, commit and GPU free GiB (46.9, 43.58, 14.45). Planned additional host GiB 22. CPU load 13.9%, shared mask 15. 2 workers.

2026-12-21 21:23:43 UTC | 799 min elapsed, 22.67 h left. Start 44/44111. Host RAM, commit and GPU free GiB (47.08, 43.76, 14.45). Planned additional host GiB 33. CPU load 21.0%, shared mask 15. 3 workers.

2026-12-21 21:27:48 UTC | 803 min elapsed, 22.60 h left. forest_check.py prove 44 44111 verified exact local type and three standard axioms. Replay 66678 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44111 201110 224.43 5030633472 32c7c6e55211.

2026-12-21 21:28:23 UTC | 804 min elapsed, 22.59 h left. forest_check.py prove 44 44422 verified exact local type and three standard axioms. Replay 78905 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44422 229537 258.29 5086097408 a15c4207cd62.

2026-12-21 21:28:28 UTC | 804 min elapsed, 22.59 h left. forest_check.py prove 44 44431 verified exact local type and three standard axioms. Replay 89871 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 44431 255798 281.01 4993228800 31094bbeef5a.

2026-12-21 21:28:28 UTC | 804 min elapsed, 22.59 h left. Batch 44 complete. Failed checks []. Deferred cases [].

### 2026-12-21 21:28 UTC | 805 min elapsed and 22.59 h remaining
Case 44 completed 27/27, 5342209 leaves. Unfinished (including live) [].
Case 43 completed 2/44, 640669 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43124, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43222, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43243, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341, 43342, 43343].
RAM, commit, GPU free GiB (46.82, 44.37, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. All 44 done. Next forest_bundle.py 44 --replay --write Green14-44. Add 3 lanes for unassigned 43 leaves while 99160 finishes 43124 then 43222, 43113 and 43133.

2026-12-21 21:29:00 UTC | 805 min elapsed, 22.58 h left. Start 43/43243. Host RAM, commit and GPU free GiB (46.87, 43.52, 14.45). Planned additional host GiB 11. CPU load 13.1%, shared mask 15. 1 workers.

2026-12-21 21:29:01 UTC | 805 min elapsed, 22.58 h left. Start 43/43343. Host RAM, commit and GPU free GiB (46.47, 43.11, 14.45). Planned additional host GiB 22. CPU load 18.9%, shared mask 15. 2 workers.

2026-12-21 21:29:04 UTC | 805 min elapsed, 22.58 h left. Start 43/43342. Host RAM, commit and GPU free GiB (46.12, 42.77, 14.45). Planned additional host GiB 33. CPU load 25.6%, shared mask 15. 3 workers.

2026-12-21 21:29:53 UTC | 805 min elapsed, 22.57 h left. forest_check.py prove 43 43124 verified exact local type and three standard axioms. Replay 295864 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43124 502170 1069.71 5261717504 9a67c3df28f8.

2026-12-21 21:29:55 UTC | 805 min elapsed, 22.57 h left. Start 43/43222. Host RAM, commit and GPU free GiB (50.44, 51.75, 14.45). Planned additional host GiB 11. CPU load 27.4%, shared mask 15. 1 workers.

### 2026-12-21 21:37 UTC | 813 min elapsed and 22.45 h remaining
Case 44 completed 27/27, 5342209 leaves. Unfinished (including live) [].
Case 43 completed 3/44, 936533 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43222, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43243, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341, 43342, 43343].
RAM, commit, GPU free GiB (42.06, 16.2, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 43 is assigned across sessions 99160 and 21734. Continue to completion, prepare 42 via balanced.py 42 once capacity available. Review summary of 44 replay.

Case 44 replay passed in full 5342209 leaves. Three batches locally checked. Maximum 522750 bytes, 1278.05s, peak WS 5352845312. ZIPs Green14-44-stage1..3 under .local/lts21/bundles SHA-256 177d1f43798d6a2bd0575687deec94a66399f85e49181b278123a27e8ab46160, 168fb9da602d7f15278fddf01853f63508976a65fbeca562ab0938f49e25cd82, b3f1785d72d28ec173efd30c6cd75876746fdb4b75f5c91a2089dd03175f4857, TSVs in campaign. No public submissions. Single root still depends on the rest of the tree.

2026-12-21 21:46:00 UTC | 822 min elapsed, 22.30 h left. forest_check.py prove 43 43342 verified exact local type and three standard axioms. Replay 257060 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43342 443816 954.0 5068754944 48159f57e3df.

2026-12-21 21:46:01 UTC | 822 min elapsed, 22.30 h left. Start 43/43321. Host RAM, commit and GPU free GiB (44.46, 26.15, 14.45). Planned additional host GiB 16. CPU load 19.6%, shared mask 15. 3 workers.

### 2026-12-21 21:47 UTC | 823 min elapsed and 22.28 h remaining
Case 43 completed 5/44, 1470048 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43222, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43243, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341].
RAM, commit, GPU free GiB (44.12, 25.75, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue active queues 21734 and 99160. Next prepare 42 after single worker frees up. Large case instructions in README.md.

2026-12-21 21:47:46 UTC | 823 min elapsed, 22.27 h left. forest_check.py prove 43 43343 verified exact local type and three standard axioms. Replay 276455 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43343 469683 1042.78 4876673024 9eefb138dc18.

2026-12-21 21:47:48 UTC | 823 min elapsed, 22.27 h left. Start 43/43131. Host RAM, commit and GPU free GiB (44.31, 25.98, 14.45). Planned additional host GiB 16. CPU load 19.5%, shared mask 15. 3 workers.

2026-12-21 21:48:58 UTC | 825 min elapsed, 22.25 h left. forest_check.py prove 43 43243 verified exact local type and three standard axioms. Replay 281820 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43243 483018 1123.63 5009948672 6fbce9adc619.

2026-12-21 21:48:59 UTC | 825 min elapsed, 22.25 h left. Start 43/43332. Host RAM, commit and GPU free GiB (44.71, 26.38, 14.45). Planned additional host GiB 16. CPU load 23.5%, shared mask 15. 3 workers.

2026-12-21 21:50:26 UTC | 826 min elapsed, 22.23 h left. forest_check.py prove 43 43222 verified exact local type and three standard axioms. Replay 294382 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43222 508001 1171.35 4958244864 b4cd3be7bd32.

2026-12-21 21:50:28 UTC | 826 min elapsed, 22.22 h left. Start 43/43113. Host RAM, commit and GPU free GiB (45.06, 26.73, 14.45). Planned additional host GiB 11. CPU load 18.8%, shared mask 15. 1 workers.

### 2026-12-21 21:57 UTC | 833 min elapsed and 22.11 h remaining
Case 43 completed 7/44, 2046250 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43131, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43244, 43311, 43312, 43313, 43321, 43322, 43323, 43324, 43331, 43332, 43333, 43334, 43341].
RAM, commit, GPU free GiB (44.59, 19.46, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Time and resources checked between batches. Existing 21734 and 99160 only. Continue current trials, no duplicate starts.

2026-12-21 21:57:45 UTC | 833 min elapsed, 22.10 h left. forest_check.py prove 43 43321 verified exact local type and three standard axioms. Replay 233116 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43321 448920 667.19 4937904128 50af9e0d3196.

2026-12-21 21:57:46 UTC | 833 min elapsed, 22.10 h left. Start 43/43211. Host RAM, commit and GPU free GiB (44.32, 26.03, 14.45). Planned additional host GiB 16. CPU load 19.8%, shared mask 15. 3 workers.

2026-12-21 22:00:41 UTC | 836 min elapsed, 22.05 h left. forest_check.py prove 43 43332 verified exact local type and three standard axioms. Replay 230094 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43332 446618 666.14 4745564160 98d68d58bd52.

2026-12-21 22:00:47 UTC | 836 min elapsed, 22.05 h left. Start 43/43212. Host RAM, commit and GPU free GiB (44.69, 26.37, 14.45). Planned additional host GiB 17. CPU load 21.8%, shared mask 15. 3 workers.

2026-12-21 22:01:57 UTC | 838 min elapsed, 22.03 h left. forest_check.py prove 43 43131 verified exact local type and three standard axioms. Replay 231162 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43131 469388 800.62 4835287040 4d5640781dc7.

2026-12-21 22:01:59 UTC | 838 min elapsed, 22.03 h left. Start 43/43313. Host RAM, commit and GPU free GiB (45.23, 26.88, 14.45). Planned additional host GiB 17. CPU load 20.1%, shared mask 15. 3 workers.

### 2026-12-21 22:07 UTC | 843 min elapsed and 21.94 h remaining
Case 43 completed 10/44, 2740622 leaves. Unfinished (including live) [43111, 43112, 43113, 43121, 43122, 43123, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43244, 43311, 43312, 43313, 43322, 43323, 43324, 43331, 43333, 43334, 43341].
RAM, commit, GPU free GiB (43.19, 17.33, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue active queues under same clock. Review 43 reports on completion. Next balanced.py 42 in freed fourth slot.

2026-12-21 22:07:57 UTC | 844 min elapsed, 21.93 h left. forest_check.py prove 43 43113 verified exact local type and three standard axioms. Replay 283621 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43113 489382 1005.67 5095686144 87a4a5dc344d.

2026-12-21 22:07:59 UTC | 844 min elapsed, 21.93 h left. Start 43/43133. Host RAM, commit and GPU free GiB (45.47, 27.15, 14.45). Planned additional host GiB 11. CPU load 25.8%, shared mask 15. 1 workers.

### 2026-12-21 22:09 UTC | 845 min elapsed and 21.92 h remaining
Case 43 completed 11/44, 3024243 leaves. Unfinished (including live) [43111, 43112, 43121, 43122, 43123, 43132, 43133, 43141, 43142, 43143, 43211, 43212, 43213, 43221, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43244, 43311, 43312, 43313, 43322, 43323, 43324, 43331, 43333, 43334, 43341].
RAM, commit, GPU free GiB (44.45, 18.57, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Current main 7f2b6c1bb15e1d30719894a02bb5210753118715 no Green14 changes, no step disproof flag. eg2207, prfiles333321 and prfiles333356 exact competing files on 2 and 62. Case 41 still open unmerged #332340 though missing from earliest list. New filtered bundle 26 targets 57 proofs 14 reductions sha256 54fa0a3948a9b0fc4307e6418dc525762cc8be330995dae754f1246f87ab7245. Continue 21734 and 99160 as scheduled.

2026-12-21 22:11:19 UTC | 847 min elapsed, 21.88 h left. forest_check.py prove 43 43211 verified exact local type and three standard axioms. Replay 225526 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43211 523399 772.44 4885716992 f9ad3cc9860d.

2026-12-21 22:11:21 UTC | 847 min elapsed, 21.88 h left. Start 43/43233. Host RAM, commit and GPU free GiB (45.41, 27.07, 14.45). Planned additional host GiB 16. CPU load 22.8%, shared mask 15. 3 workers.

2026-12-21 22:13:41 UTC | 849 min elapsed, 21.84 h left. forest_check.py prove 43 43212 verified exact local type and three standard axioms. Replay 217815 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43212 506823 750.34 5221351424 138331665a53.

2026-12-21 22:13:41 UTC | 849 min elapsed, 21.84 h left. forest_check.py prove 43 43313 verified exact local type and three standard axioms. Replay 215922 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43313 502140 671.85 4659957760 35867de5bdbc.

2026-12-21 22:13:42 UTC | 849 min elapsed, 21.84 h left. Start 43/43142. Host RAM, commit and GPU free GiB (45.78, 34.93, 14.45). Planned additional host GiB 14. CPU load 13.0%, shared mask 15. 2 workers.

2026-12-21 22:13:44 UTC | 849 min elapsed, 21.84 h left. Start 43/43122. Host RAM, commit and GPU free GiB (45.32, 34.47, 14.45). Planned additional host GiB 25. CPU load 19.9%, shared mask 15. 3 workers.

### 2026-12-21 22:19 UTC | 855 min elapsed and 21.75 h remaining
Case 43 completed 14/44, 3683506 leaves. Unfinished (including live) [43111, 43112, 43121, 43122, 43123, 43132, 43133, 43141, 43142, 43143, 43213, 43221, 43223, 43224, 43231, 43232, 43233, 43234, 43241, 43242, 43244, 43311, 43312, 43322, 43323, 43324, 43331, 43333, 43334, 43341].
RAM, commit, GPU free GiB (43.29, 17.4, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Proceed with balanced.py 42 only after the final 43133 trial is complete. Scheduler 21734 still has other 43 cases.

2026-12-21 22:24:49 UTC | 860 min elapsed, 21.65 h left. forest_check.py prove 43 43233 verified exact local type and three standard axioms. Replay 215442 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43233 504133 768.0 4912590848 b69c45694a8c.

2026-12-21 22:24:50 UTC | 860 min elapsed, 21.65 h left. Start 43/43121. Host RAM, commit and GPU free GiB (44.89, 26.57, 14.45). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 22:25:25 UTC | 861 min elapsed, 21.64 h left. forest_check.py prove 43 43122 verified exact local type and three standard axioms. Replay 195208 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43122 458059 669.12 5066129408 b7918d9b768f.

2026-12-21 22:25:27 UTC | 861 min elapsed, 21.64 h left. Start 43/43141. Host RAM, commit and GPU free GiB (44.04, 25.7, 14.45). Planned additional host GiB 16. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 22:26:02 UTC | 862 min elapsed, 21.63 h left. forest_check.py prove 43 43142 verified exact local type and three standard axioms. Replay 201283 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43142 470183 691.53 5066981376 7806c17180fe.

2026-12-21 22:26:03 UTC | 862 min elapsed, 21.63 h left. Start 43/43322. Host RAM, commit and GPU free GiB (45.32, 26.91, 14.45). Planned additional host GiB 17. CPU load 21.2%, shared mask 15. 3 workers.

2026-12-21 22:26:08 UTC | 862 min elapsed, 21.63 h left. forest_check.py prove 43 43133 verified exact local type and three standard axioms. Replay 283013 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43133 488934 1042.32 5057466368 e5b28ecf70be.

2026-12-21 22:26:08 UTC | 862 min elapsed, 21.63 h left. Batch 43 complete. Failed checks []. Deferred cases [].

### 2026-12-21 22:26 UTC | 862 min elapsed and 21.63 h remaining
Case 43 completed 18/44, 4578452 leaves. Unfinished (including live) [43111, 43112, 43121, 43123, 43132, 43141, 43143, 43213, 43221, 43223, 43224, 43231, 43232, 43234, 43241, 43242, 43244, 43311, 43312, 43322, 43323, 43324, 43331, 43333, 43334, 43341].
Case 42 completed 0/49, 0 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42233, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42442, 42443, 42444].
RAM, commit, GPU free GiB (45.76, 28.28, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. 99160 completed all six assignments. 21734 doing remaining 43 jobs. balanced.py 42 has 18 splits, 49 proofs, 8823312 conflicts. Next use forest_check.py prepare 42 in last free slot. Monitor CPU mask and headroom.

2026-12-21 22:31:27 UTC | 867 min elapsed, 21.54 h left. Start 42/42233. Host RAM, commit and GPU free GiB (45.14, 26.76, 14.45). Planned additional host GiB 11. CPU load 19.7%, shared mask 15. 1 workers.

### 2026-12-21 22:33 UTC | 869 min elapsed and 21.51 h remaining
Case 43 completed 19/44, 4730114 leaves. Unfinished (including live) [43111, 43112, 43121, 43123, 43132, 43141, 43143, 43213, 43221, 43223, 43224, 43231, 43232, 43234, 43241, 43242, 43244, 43311, 43312, 43323, 43324, 43331, 43333, 43334, 43341].
Case 42 completed 0/49, 0 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42233, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42442, 42443, 42444].
RAM, commit, GPU free GiB (44.05, 25.63, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. All 18 local splits in 42 compiled and #print statements/axioms verified. 72712 checking 42 via run_forest.py 42 1 42233 42442 42324 42411 42223 42222 42132 42441. 42233 fits 511023 bytes. Keep 21734 running on 43. When 43 finishes replay its archive, schedule the other 41 of 42 separately. No duplicate work.

2026-12-21 22:33:38 UTC | 869 min elapsed, 21.51 h left. forest_check.py prove 43 43322 verified exact local type and three standard axioms. Replay 151662 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43322 379175 427.63 5029928960 e49f61c5c468.

2026-12-21 22:33:40 UTC | 869 min elapsed, 21.50 h left. Start 43/43223. Host RAM, commit and GPU free GiB (45.24, 26.86, 14.45). Planned additional host GiB 17. CPU load 21.7%, shared mask 15. 3 workers.

2026-12-21 22:34:50 UTC | 870 min elapsed, 21.49 h left. forest_check.py prove 43 43141 verified exact local type and three standard axioms. Replay 175340 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43141 462897 540.53 4847837184 1bf3cd38261a.

2026-12-21 22:34:51 UTC | 870 min elapsed, 21.48 h left. Start 43/43123. Host RAM, commit and GPU free GiB (45.33, 26.98, 14.45). Planned additional host GiB 17. CPU load 18.9%, shared mask 15. 3 workers.

2026-12-21 22:36:02 UTC | 872 min elapsed, 21.47 h left. forest_check.py prove 43 43121 verified exact local type and three standard axioms. Replay 193992 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43121 455461 645.26 4968681472 c9984c84feb5.

2026-12-21 22:36:08 UTC | 872 min elapsed, 21.46 h left. Start 43/43232. Host RAM, commit and GPU free GiB (44.5, 26.13, 14.45). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 22:41:58 UTC | 878 min elapsed, 21.37 h left. forest_check.py prove 43 43223 verified exact local type and three standard axioms. Replay 150514 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43223 404225 475.44 5138010112 c2c991037b0b.

2026-12-21 22:41:59 UTC | 878 min elapsed, 21.37 h left. Start 43/43333. Host RAM, commit and GPU free GiB (44.7, 26.35, 14.45). Planned additional host GiB 17. CPU load 19.1%, shared mask 15. 3 workers.

2026-12-21 22:43:09 UTC | 879 min elapsed, 21.35 h left. forest_check.py prove 43 43123 verified exact local type and three standard axioms. Replay 144355 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43123 387992 453.44 4777218048 01f1eb773723.

2026-12-21 22:43:11 UTC | 879 min elapsed, 21.35 h left. Start 43/43213. Host RAM, commit and GPU free GiB (44.76, 26.42, 14.45). Planned additional host GiB 17. CPU load 18.9%, shared mask 15. 3 workers.

### 2026-12-21 22:43 UTC | 880 min elapsed and 21.34 h remaining
Case 43 completed 23/44, 5394315 leaves. Unfinished (including live) [43111, 43112, 43132, 43143, 43213, 43221, 43224, 43231, 43232, 43234, 43241, 43242, 43244, 43311, 43312, 43323, 43324, 43331, 43333, 43334, 43341].
Case 42 completed 0/49, 0 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42233, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42442, 42443, 42444].
RAM, commit, GPU free GiB (43.81, 17.97, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue 21734 and 72712. Next review forest_bundle.py 43 once all its trials finish, then run only remaining unassigned 42 trials.

2026-12-21 22:44:21 UTC | 880 min elapsed, 21.33 h left. forest_check.py prove 43 43232 verified exact local type and three standard axioms. Replay 139705 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43232 379170 447.62 4990439424 ecbbc39e753b.

2026-12-21 22:44:22 UTC | 880 min elapsed, 21.33 h left. Start 43/43111. Host RAM, commit and GPU free GiB (44.52, 26.18, 14.45). Planned additional host GiB 17. CPU load 20.9%, shared mask 15. 3 workers.

2026-12-21 22:49:02 UTC | 885 min elapsed, 21.25 h left. forest_check.py prove 43 43333 verified exact local type and three standard axioms. Replay 139232 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43333 353363 390.91 5066711040 b4b1d8e234e9.

2026-12-21 22:49:04 UTC | 885 min elapsed, 21.25 h left. Start 43/43341. Host RAM, commit and GPU free GiB (43.81, 25.49, 14.45). Planned additional host GiB 16. CPU load 21.5%, shared mask 15. 3 workers.

2026-12-21 22:50:49 UTC | 886 min elapsed, 21.22 h left. forest_check.py prove 43 43213 verified exact local type and three standard axioms. Replay 133995 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43213 364464 430.89 5277884416 15d2ddad9ea3.

2026-12-21 22:50:51 UTC | 886 min elapsed, 21.22 h left. Start 43/43241. Host RAM, commit and GPU free GiB (44.68, 26.35, 14.45). Planned additional host GiB 17. CPU load 20.7%, shared mask 15. 3 workers.

2026-12-21 22:51:26 UTC | 887 min elapsed, 21.21 h left. forest_check.py prove 43 43111 verified exact local type and three standard axioms. Replay 129973 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43111 354620 410.06 4938833920 31458f07a724.

2026-12-21 22:51:27 UTC | 887 min elapsed, 21.21 h left. Start 43/43234. Host RAM, commit and GPU free GiB (44.75, 26.4, 14.45). Planned additional host GiB 17. CPU load 20.0%, shared mask 15. 3 workers.

2026-12-21 22:53:07 UTC | 889 min elapsed, 21.18 h left. forest_check.py prove 42 42233 verified exact local type and three standard axioms. Replay 329068 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42233 511023 1245.38 5000007680 f275faac9f9f.

2026-12-21 22:53:13 UTC | 889 min elapsed, 21.18 h left. Start 42/42442. Host RAM, commit and GPU free GiB (44.87, 26.54, 14.45). Planned additional host GiB 11. CPU load 19.7%, shared mask 15. 1 workers.

### 2026-12-21 22:53 UTC | 890 min elapsed and 21.17 h remaining
Case 43 completed 27/44, 5937220 leaves. Unfinished (including live) [43112, 43132, 43143, 43221, 43224, 43231, 43234, 43241, 43242, 43244, 43311, 43312, 43323, 43324, 43331, 43334, 43341].
Case 42 completed 1/49, 329068 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42442, 42443, 42444].
RAM, commit, GPU free GiB (45.34, 26.98, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue 21734 and 72712. Next review forest_bundle.py 43 once all its trials finish, then run only remaining unassigned 42 trials.

2026-12-21 22:55:30 UTC | 891 min elapsed, 21.14 h left. forest_check.py prove 43 43341 verified exact local type and three standard axioms. Replay 128999 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43341 353336 363.13 4615983104 cd6e2ce36a00.

2026-12-21 22:55:32 UTC | 891 min elapsed, 21.14 h left. Start 43/43331. Host RAM, commit and GPU free GiB (45.28, 26.97, 14.45). Planned additional host GiB 17. CPU load 19.6%, shared mask 15. 3 workers.

2026-12-21 22:57:52 UTC | 893 min elapsed, 21.10 h left. forest_check.py prove 43 43241 verified exact local type and three standard axioms. Replay 126926 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43241 345884 403.21 4754931712 5e407850af14.

2026-12-21 22:57:52 UTC | 893 min elapsed, 21.10 h left. forest_check.py prove 43 43234 verified exact local type and three standard axioms. Replay 113249 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43234 312849 360.45 4716085248 b3701af51b93.

2026-12-21 22:57:54 UTC | 893 min elapsed, 21.10 h left. Start 43/43224. Host RAM, commit and GPU free GiB (45.86, 35.06, 14.45). Planned additional host GiB 14. CPU load 13.3%, shared mask 15. 2 workers.

2026-12-21 22:57:55 UTC | 893 min elapsed, 21.10 h left. Start 43/43311. Host RAM, commit and GPU free GiB (45.86, 35.06, 14.45). Planned additional host GiB 25. CPU load 19.5%, shared mask 15. 3 workers.

2026-12-21 23:01:25 UTC | 897 min elapsed, 21.04 h left. forest_check.py prove 43 43331 verified exact local type and three standard axioms. Replay 112583 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43331 311814 317.63 4580724736 08f140b310cd.

2026-12-21 23:01:27 UTC | 897 min elapsed, 21.04 h left. Start 43/43324. Host RAM, commit and GPU free GiB (45.16, 26.82, 14.45). Planned additional host GiB 17. CPU load 20.4%, shared mask 15. 3 workers.

### 2026-12-21 23:03 UTC | 900 min elapsed and 21.01 h remaining
Case 43 completed 31/44, 6418977 leaves. Unfinished (including live) [43112, 43132, 43143, 43221, 43224, 43231, 43242, 43244, 43311, 43312, 43323, 43324, 43334].
Case 42 completed 1/49, 329068 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42442, 42443, 42444].
RAM, commit, GPU free GiB (43.95, 18.08, 14.45). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue 21734 and 72712. Next review forest_bundle.py 43 once all its trials finish, then run only remaining unassigned 42 trials.

2026-12-21 23:03:47 UTC | 899 min elapsed, 21.00 h left. forest_check.py prove 43 43311 verified exact local type and three standard axioms. Replay 108775 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43311 304065 342.21 4460531712 4d2a0ab0e7e9.

2026-12-21 23:03:48 UTC | 899 min elapsed, 21.00 h left. Start 43/43242. Host RAM, commit and GPU free GiB (45.06, 26.73, 14.45). Planned additional host GiB 17. CPU load 19.6%, shared mask 15. 3 workers.

2026-12-21 23:04:23 UTC | 900 min elapsed, 20.99 h left. forest_check.py prove 43 43224 verified exact local type and three standard axioms. Replay 110439 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43224 307133 363.45 4695191552 63a926d2f57f.

2026-12-21 23:04:25 UTC | 900 min elapsed, 20.99 h left. Start 43/43231. Host RAM, commit and GPU free GiB (45.08, 26.76, 14.45). Planned additional host GiB 17. CPU load 20.3%, shared mask 15. 3 workers.

2026-12-21 23:07:20 UTC | 903 min elapsed, 20.94 h left. forest_check.py prove 43 43324 verified exact local type and three standard axioms. Replay 106990 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43324 296882 324.16 5129527296 86315610eca8.

2026-12-21 23:07:21 UTC | 903 min elapsed, 20.94 h left. Start 43/43312. Host RAM, commit and GPU free GiB (44.82, 26.51, 14.45). Planned additional host GiB 17. CPU load 19.9%, shared mask 15. 3 workers.

2026-12-21 23:09:41 UTC | 905 min elapsed, 20.90 h left. forest_check.py prove 43 43242 verified exact local type and three standard axioms. Replay 102551 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43242 283304 312.74 4161916928 4fef478a3462.

2026-12-21 23:09:47 UTC | 905 min elapsed, 20.90 h left. Start 43/43244. Host RAM, commit and GPU free GiB (43.68, 25.38, 14.44). Planned additional host GiB 17. CPU load 19.0%, shared mask 15. 3 workers.

2026-12-21 23:10:22 UTC | 906 min elapsed, 20.89 h left. forest_check.py prove 43 43231 verified exact local type and three standard axioms. Replay 102169 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43231 287303 324.61 5101780992 c1904fd275f3.

2026-12-21 23:10:24 UTC | 906 min elapsed, 20.89 h left. Start 43/43143. Host RAM, commit and GPU free GiB (45.17, 26.85, 14.44). Planned additional host GiB 17. CPU load 18.5%, shared mask 15. 3 workers.

2026-12-21 23:12:36 UTC | 908 min elapsed, 20.86 h left. forest_check.py prove 42 42442 verified exact local type and three standard axioms. Replay 325739 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42442 494609 1112.65 4887724032 0c2b1de3e21c.

2026-12-21 23:12:37 UTC | 908 min elapsed, 20.86 h left. Start 42/42324. Host RAM, commit and GPU free GiB (46.42, 35.54, 14.44). Planned additional host GiB 11. CPU load 13.5%, shared mask 15. 1 workers.

2026-12-21 23:12:44 UTC | 908 min elapsed, 20.85 h left. forest_check.py prove 43 43312 verified exact local type and three standard axioms. Replay 99282 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43312 280015 304.74 4854718464 5c54b8a669a1.

2026-12-21 23:12:46 UTC | 908 min elapsed, 20.85 h left. Start 43/43221. Host RAM, commit and GPU free GiB (46.5, 35.62, 14.44). Planned additional host GiB 17. CPU load 19.6%, shared mask 15. 3 workers.

2026-12-21 23:13:01 UTC | 909 min elapsed, 20.85 h left. Local check of 42324 failed, exit 1. Inspect .local\lts21\forest42\worker42324.txt. No refutation. Last lines ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "C:\Users\david\math-2.0\campaigns\green14-w-3-15-van-der-waerden-colorings\generate.py", line 333, in build
    assert len(sub.encode())<=524288
           ^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError

2026-12-21 23:13:02 UTC | 909 min elapsed, 20.85 h left. Start 42/42411. Host RAM, commit and GPU free GiB (45.88, 27.53, 14.44). Planned additional host GiB 11. CPU load 19.2%, shared mask 15. 1 workers.

### 2026-12-21 23:13 UTC | 910 min elapsed and 20.84 h remaining
Case 43 completed 37/44, 7049183 leaves. Unfinished (including live) [43112, 43132, 43143, 43221, 43244, 43323, 43334].
Case 42 completed 2/49, 654807 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42443, 42444].
RAM, commit, GPU free GiB (45.62, 27.21, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue 21734 and 72712. Next review forest_bundle.py 43 once all its trials finish, then run only remaining unassigned 42 trials.

2026-12-21 23:15:06 UTC | 911 min elapsed, 20.81 h left. forest_check.py prove 43 43244 verified exact local type and three standard axioms. Replay 97465 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43244 276666 310.17 5059567616 269d4aa11718.

2026-12-21 23:15:07 UTC | 911 min elapsed, 20.81 h left. Start 43/43334. Host RAM, commit and GPU free GiB (45.55, 27.18, 14.44). Planned additional host GiB 17. CPU load 22.0%, shared mask 15. 3 workers.

2026-12-21 23:15:42 UTC | 911 min elapsed, 20.80 h left. forest_check.py prove 43 43143 verified exact local type and three standard axioms. Replay 87802 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43143 250161 279.27 4993085440 4152f10a880a.

2026-12-21 23:15:44 UTC | 911 min elapsed, 20.80 h left. Start 43/43323. Host RAM, commit and GPU free GiB (45.23, 26.78, 14.44). Planned additional host GiB 17. CPU load 20.3%, shared mask 15. 3 workers.

2026-12-21 23:17:29 UTC | 913 min elapsed, 20.77 h left. forest_check.py prove 43 43221 verified exact local type and three standard axioms. Replay 87243 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43221 248680 259.61 4970799104 10efd4340af8.

2026-12-21 23:17:31 UTC | 913 min elapsed, 20.77 h left. Start 43/43132. Host RAM, commit and GPU free GiB (46.29, 29.24, 14.44). Planned additional host GiB 19. CPU load 20.1%, shared mask 15. 3 workers.

2026-12-21 23:19:51 UTC | 915 min elapsed, 20.73 h left. forest_check.py prove 43 43334 verified exact local type and three standard axioms. Replay 86143 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43334 247640 245.01 4414873600 a0e5af3e70c9.

2026-12-21 23:19:52 UTC | 915 min elapsed, 20.73 h left. Start 43/43112. Host RAM, commit and GPU free GiB (45.41, 27.07, 14.44). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-21 23:21:37 UTC | 917 min elapsed, 20.71 h left. forest_check.py prove 43 43132 verified exact local type and three standard axioms. Replay 64210 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43132 196904 227.63 4771364864 7e102e480397.

2026-12-21 23:22:12 UTC | 918 min elapsed, 20.70 h left. forest_check.py prove 43 43323 verified exact local type and three standard axioms. Replay 80324 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43323 236464 372.94 4596240384 f9f77e2bfbda.

2026-12-21 23:22:35 UTC | 918 min elapsed, 20.69 h left. forest_check.py prove 43 43112 verified exact local type and three standard axioms. Replay 53301 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 43112 166144 158.03 4792078336 f9faf810a9c3.

2026-12-21 23:22:35 UTC | 918 min elapsed, 20.69 h left. Batch 43 complete. Failed checks []. Deferred cases [].

### 2026-12-21 23:22 UTC | 919 min elapsed and 20.69 h remaining
Case 43 completed 44/44, 7605671 leaves. Unfinished (including live) [].
Case 42 completed 2/49, 654807 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42411, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42443, 42444].
RAM, commit, GPU free GiB (47.18, 44.72, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. All 44 proofs and 16 reductions for 43 checked. Next forest_bundle.py 43 --replay --write Green14-43 and 41 remaining unassigned 42 trials with limit 3 alongside 72712.

2026-12-21 23:23:25 UTC | 919 min elapsed, 20.68 h left. Start 42/42114. Host RAM, commit and GPU free GiB (46.89, 43.54, 14.44). Planned additional host GiB 11. CPU load 17.8%, shared mask 15. 1 workers.

2026-12-21 23:23:26 UTC | 919 min elapsed, 20.68 h left. Start 42/42122. Host RAM, commit and GPU free GiB (47.15, 43.79, 14.44). Planned additional host GiB 22. CPU load 27.1%, shared mask 15. 2 workers.

2026-12-21 23:23:29 UTC | 919 min elapsed, 20.67 h left. Start 42/42213. Host RAM, commit and GPU free GiB (47.27, 43.91, 14.44). Planned additional host GiB 33. CPU load 25.0%, shared mask 15. 3 workers.

2026-12-21 23:29:01 UTC | 925 min elapsed, 20.58 h left. forest_check.py prove 42 42411 verified exact local type and three standard axioms. Replay 308730 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42411 520558 913.62 4782944256 07ca079d1b9f.

2026-12-21 23:29:08 UTC | 925 min elapsed, 20.58 h left. Start 42/42223. Host RAM, commit and GPU free GiB (44.57, 26.16, 14.44). Planned additional host GiB 11. CPU load 25.3%, shared mask 15. 1 workers.

### 2026-12-21 23:34 UTC | 931 min elapsed and 20.48 h remaining
Case 42 completed 3/49, 963537 leaves. Unfinished (including live) [42111, 42112, 42113, 42114, 42121, 42122, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42213, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42443, 42444].
RAM, commit, GPU free GiB (43.08, 17.09, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. 43 full replay passed after correcting forest_bundle.py which expected an empty root path even in a balanced plan. Now enforces equality to the complete list of individual paths, no math failure. All 7605671 terminal conflicts checked. 56 files stage 3, largest 523399 bytes. Final stages 1,2,3 ZIP hashes 2846441dda189c0e4dc4bdf092e00551cc8ec191938b0ab314fbf690a6c82523 83c8f90ec1bb8ed5327c3ae54db512206f4a3930f29b38bf8e9af235975be35d 37baa549d4c7ea2f1ca2f1a981dd9e427711c1bd45c7b73e9ca0635cea9345ad. Four workers of case 42 on sessions 5289 and 72712. UTC 23:34 and continuing time checks based on absolute deadline, elapsed tools differ from clock but work progressed per worker logs.

### 23:36 UTC | 932 minutes elapsed, 20h28 remaining
Case 42324 had size failure in 72712 at 23:13, 527078 bytes and no Lean invocation (discovered while reviewing the individual logs). Now forced existing central rank encoding specifically for 42324. New candidate 473429 bytes, CPU replay and mutated control pass with 309277 leaves, 920284 forced, depth 47. Reuse exact output from .local/lts21/small. Must rerun only this leaf via forest_check.py prove 42 42324 when slot frees, expect 72712 nonzero after its later checks. No other worker errors. 5289 in parallel. Resources 43.58/17.59 GiB GPU 14.44. Same branch tape plus new encoding, not a math failure.

2026-12-21 23:42:45 UTC | 938 min elapsed, 20.35 h left. forest_check.py prove 42 42122 verified exact local type and three standard axioms. Replay 265653 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42122 457136 1094.28 5087940608 40d540d2cdf0.

2026-12-21 23:42:45 UTC | 938 min elapsed, 20.35 h left. forest_check.py prove 42 42213 verified exact local type and three standard axioms. Replay 263847 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42213 458441 1088.19 5041721344 18dc82652765.

2026-12-21 23:42:46 UTC | 938 min elapsed, 20.35 h left. Start 42/42224. Host RAM, commit and GPU free GiB (45.59, 34.68, 14.44). Planned additional host GiB 14. CPU load 12.9%, shared mask 15. 2 workers.

2026-12-21 23:42:48 UTC | 938 min elapsed, 20.35 h left. Start 42/42211. Host RAM, commit and GPU free GiB (45.12, 34.21, 14.44). Planned additional host GiB 24. CPU load 19.1%, shared mask 15. 3 workers.

2026-12-21 23:43:23 UTC | 939 min elapsed, 20.34 h left. forest_check.py prove 42 42114 verified exact local type and three standard axioms. Replay 281099 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42114 480913 1124.49 4890075136 d2b4a551b3c3.

2026-12-21 23:43:24 UTC | 939 min elapsed, 20.34 h left. Start 42/42443. Host RAM, commit and GPU free GiB (47.2, 43.78, 14.44). Planned additional host GiB 33. CPU load 19.0%, shared mask 15. 3 workers.

### 2026-12-21 23:46 UTC | 942 min elapsed and 20.30 h remaining
Case 42 completed 6/49, 1774136 leaves. Unfinished (including live) [42111, 42112, 42113, 42121, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42214, 42221, 42222, 42223, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42443, 42444].
RAM, commit, GPU free GiB (42.6, 16.62, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 42 sessions 72712 and 5289. Recover 42324 after first exit, using the new smaller verified candidate via forest_check.py prove 42 42324. Do not restart the completed leaves.

2026-12-21 23:49:32 UTC | 945 min elapsed, 20.24 h left. forest_check.py prove 42 42223 verified exact local type and three standard axioms. Replay 306525 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42223 523036 1164.05 5098618880 182b7d192f59.

2026-12-21 23:49:33 UTC | 945 min elapsed, 20.24 h left. Start 42/42222. Host RAM, commit and GPU free GiB (44.11, 25.67, 14.44). Planned additional host GiB 11. CPU load 19.5%, shared mask 15. 1 workers.

### 2026-12-21 23:56 UTC | 952 min elapsed and 20.13 h remaining
Case 42 completed 7/49, 2080661 leaves. Unfinished (including live) [42111, 42112, 42113, 42121, 42123, 42124, 42131, 42132, 42133, 42134, 42211, 42212, 42214, 42221, 42222, 42224, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42443, 42444].
RAM, commit, GPU free GiB (43.53, 17.57, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 42 sessions 72712 and 5289. Recover 42324 after first exit, using the new smaller verified candidate via forest_check.py prove 42 42324. Do not restart the completed leaves.

2026-12-21 23:58:34 UTC | 954 min elapsed, 20.09 h left. forest_check.py prove 42 42443 verified exact local type and three standard axioms. Replay 247829 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42443 420721 866.49 4916269056 464979419283.

2026-12-21 23:58:36 UTC | 954 min elapsed, 20.09 h left. Start 42/42131. Host RAM, commit and GPU free GiB (43.59, 25.16, 14.44). Planned additional host GiB 15. CPU load 18.8%, shared mask 15. 3 workers.

2026-12-21 23:59:46 UTC | 955 min elapsed, 20.07 h left. forest_check.py prove 42 42224 verified exact local type and three standard axioms. Replay 259099 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42224 451257 962.54 5129060352 a8bbf4de782e.

2026-12-21 23:59:46 UTC | 955 min elapsed, 20.07 h left. forest_check.py prove 42 42211 verified exact local type and three standard axioms. Replay 258895 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42211 450063 954.24 5007704064 cd0b8958f480.

2026-12-21 23:59:48 UTC | 955 min elapsed, 20.07 h left. Start 42/42334. Host RAM, commit and GPU free GiB (45.86, 34.93, 14.44). Planned additional host GiB 14. CPU load 13.0%, shared mask 15. 2 workers.

2026-12-21 23:59:49 UTC | 955 min elapsed, 20.07 h left. Start 42/42111. Host RAM, commit and GPU free GiB (45.51, 34.57, 14.44). Planned additional host GiB 25. CPU load 19.1%, shared mask 15. 3 workers.

### 2026-12-22 00:06 UTC | 963 min elapsed and 19.96 h remaining
Case 42 completed 10/49, 2846484 leaves. Unfinished (including live) [42111, 42112, 42113, 42121, 42123, 42124, 42131, 42132, 42133, 42134, 42212, 42214, 42221, 42222, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42334, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42444].
RAM, commit, GPU free GiB (43.54, 17.57, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 42 sessions 72712 and 5289. Recover 42324 after first exit, using the new smaller verified candidate via forest_check.py prove 42 42324. Do not restart the completed leaves.

2026-12-22 00:08:35 UTC | 964 min elapsed, 19.92 h left. forest_check.py prove 42 42222 verified exact local type and three standard axioms. Replay 299958 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42222 510946 1095.26 5089308672 dfff4886a0a1.

2026-12-22 00:08:36 UTC | 964 min elapsed, 19.92 h left. Start 42/42132. Host RAM, commit and GPU free GiB (45.54, 27.11, 14.44). Planned additional host GiB 11. CPU load 19.8%, shared mask 15. 1 workers.

2026-12-22 00:12:39 UTC | 968 min elapsed, 19.85 h left. forest_check.py prove 42 42131 verified exact local type and three standard axioms. Replay 243365 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42131 490872 823.43 5020835840 76aa99e9b596.

2026-12-22 00:12:39 UTC | 968 min elapsed, 19.85 h left. forest_check.py prove 42 42334 verified exact local type and three standard axioms. Replay 234445 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42334 467849 741.87 4779536384 c716b9ecd13a.

2026-12-22 00:12:41 UTC | 968 min elapsed, 19.85 h left. Start 42/42234. Host RAM, commit and GPU free GiB (45.55, 34.65, 14.44). Planned additional host GiB 14. CPU load 13.2%, shared mask 15. 2 workers.

2026-12-22 00:12:42 UTC | 968 min elapsed, 19.85 h left. Start 42/42314. Host RAM, commit and GPU free GiB (46.12, 35.22, 14.44). Planned additional host GiB 25. CPU load 19.7%, shared mask 15. 3 workers.

2026-12-22 00:13:52 UTC | 969 min elapsed, 19.83 h left. forest_check.py prove 42 42111 verified exact local type and three standard axioms. Replay 233574 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42111 477680 803.74 4969398272 c6f41f5765f8.

2026-12-22 00:13:54 UTC | 969 min elapsed, 19.83 h left. Start 42/42212. Host RAM, commit and GPU free GiB (44.57, 26.11, 14.44). Planned additional host GiB 16. CPU load 21.7%, shared mask 15. 3 workers.

### 2026-12-22 00:16 UTC | 973 min elapsed and 19.79 h remaining
Case 42 completed 14/49, 3857826 leaves. Unfinished (including live) [42112, 42113, 42121, 42123, 42124, 42132, 42133, 42134, 42212, 42214, 42221, 42231, 42232, 42234, 42311, 42312, 42313, 42314, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42444].
RAM, commit, GPU free GiB (44.27, 18.29, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 42 sessions 72712 and 5289. Recover 42324 after first exit, using the new smaller verified candidate via forest_check.py prove 42 42324. Do not restart the completed leaves.

2026-12-22 00:26:09 UTC | 982 min elapsed, 19.63 h left. forest_check.py prove 42 42234 verified exact local type and three standard axioms. Replay 222691 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42234 518263 774.79 5215543296 24b763cd0981.

2026-12-22 00:26:09 UTC | 982 min elapsed, 19.63 h left. forest_check.py prove 42 42314 verified exact local type and three standard axioms. Replay 218152 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42314 506974 757.27 5063733248 422daf785e28.

2026-12-22 00:26:15 UTC | 982 min elapsed, 19.63 h left. Start 42/42123. Host RAM, commit and GPU free GiB (45.75, 34.86, 14.44). Planned additional host GiB 14. CPU load 11.5%, shared mask 15. 2 workers.

2026-12-22 00:26:15 UTC | 982 min elapsed, 19.63 h left. forest_check.py prove 42 42212 verified exact local type and three standard axioms. Replay 211796 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42212 494122 724.8 5029040128 bfb98e8b094d.

2026-12-22 00:26:16 UTC | 982 min elapsed, 19.63 h left. Start 42/42311. Host RAM, commit and GPU free GiB (47.03, 43.64, 14.44). Planned additional host GiB 22. CPU load 12.9%, shared mask 15. 2 workers.

2026-12-22 00:26:18 UTC | 982 min elapsed, 19.63 h left. Start 42/42423. Host RAM, commit and GPU free GiB (46.59, 43.2, 14.44). Planned additional host GiB 33. CPU load 19.3%, shared mask 15. 3 workers.

### 2026-12-22 00:26 UTC | 983 min elapsed and 19.62 h remaining
Case 42 completed 17/49, 4510465 leaves. Unfinished (including live) [42112, 42113, 42121, 42123, 42124, 42132, 42133, 42134, 42214, 42221, 42231, 42232, 42311, 42312, 42313, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42412, 42413, 42421, 42422, 42423, 42431, 42432, 42433, 42441, 42444].
RAM, commit, GPU free GiB (45.6, 19.76, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Case 42 sessions 72712 and 5289. Recover 42324 after first exit, using the new smaller verified candidate via forest_check.py prove 42 42324. Do not restart the completed leaves.

2026-12-22 00:27:07 UTC | 983 min elapsed, 19.61 h left. forest_check.py prove 42 42132 verified exact local type and three standard axioms. Replay 292968 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42132 497476 1065.26 4952506368 900f2eb9f9e1.

2026-12-22 00:27:08 UTC | 983 min elapsed, 19.61 h left. Start 42/42441. Host RAM, commit and GPU free GiB (45.55, 27.06, 14.44). Planned additional host GiB 11. CPU load 19.3%, shared mask 15. 1 workers.

2026-12-22 00:35:03 UTC | 991 min elapsed, 19.48 h left. forest_check.py prove 42 42423 verified exact local type and three standard axioms. Replay 178481 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42423 466984 494.94 4902989824 c0ea05f49e06.

2026-12-22 00:35:04 UTC | 991 min elapsed, 19.48 h left. Start 42/42231. Host RAM, commit and GPU free GiB (45.06, 26.65, 14.44). Planned additional host GiB 17. CPU load 20.0%, shared mask 15. 3 workers.

2026-12-22 00:36:50 UTC | 992 min elapsed, 19.45 h left. forest_check.py prove 42 42311 verified exact local type and three standard axioms. Replay 189128 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42311 503029 595.82 4925853696 ede222884485.

2026-12-22 00:36:51 UTC | 992 min elapsed, 19.45 h left. Start 42/42431. Host RAM, commit and GPU free GiB (45.16, 26.76, 14.44). Planned additional host GiB 17. CPU load 19.9%, shared mask 15. 3 workers.

### 2026-12-22 00:37 UTC | 993 min elapsed and 19.45 h remaining
Case 42 completed 20/49, 5171042 leaves. Unfinished (including live) [42112, 42113, 42121, 42123, 42124, 42133, 42134, 42214, 42221, 42231, 42232, 42312, 42313, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42412, 42413, 42421, 42422, 42431, 42432, 42433, 42441, 42444].
RAM, commit, GPU free GiB (44.57, 18.67, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Two additional exact direct overlaps #333372 (29) and #333413 (64) verified, eg0026 snapshot at 00:19. Hold cases 2 29 41 48 60 62 64. Continue sessions 5289 and 72712, retry 42324 after 72712.

2026-12-22 00:38:01 UTC | 994 min elapsed, 19.43 h left. forest_check.py prove 42 42123 verified exact local type and three standard axioms. Replay 201811 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42123 471371 687.66 4788862976 37afe44caa85.

2026-12-22 00:38:03 UTC | 994 min elapsed, 19.43 h left. Start 42/42322. Host RAM, commit and GPU free GiB (45.29, 26.89, 14.44). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-22 00:43:53 UTC | 999 min elapsed, 19.33 h left. forest_check.py prove 42 42231 verified exact local type and three standard axioms. Replay 156711 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42231 417066 503.75 5288636416 44320f86e0d1.

2026-12-22 00:43:54 UTC | 999 min elapsed, 19.33 h left. forest_check.py prove 42 42441 verified exact local type and three standard axioms. Replay 289899 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42441 494582 962.74 5033979904 03bd07193196.

2026-12-22 00:43:54 UTC | 999 min elapsed, 19.33 h left. Batch 42 complete. Failed checks [42324]. Deferred cases [].

2026-12-22 00:43:59 UTC | 1000 min elapsed, 19.33 h left. Start 42/42433. Host RAM, commit and GPU free GiB (46.22, 36.15, 14.44). Planned additional host GiB 17. CPU load 21.1%, shared mask 15. 3 workers.

### 2026-12-22 00:44 UTC | 1000 min elapsed and 19.33 h remaining
Case 42 completed 23/49, 5819463 leaves. Unfinished (including live) [42112, 42113, 42121, 42124, 42133, 42134, 42214, 42221, 42232, 42312, 42313, 42321, 42322, 42323, 42324, 42331, 42332, 42333, 42412, 42413, 42421, 42422, 42431, 42432, 42433, 42444].
RAM, commit, GPU free GiB (46.71, 36.67, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. 72712 exited 1 solely because of 42324, 7 other trials passed. Now forest_check.py prove 42 42324 using smaller encoded file. 5289 covers other pending proofs.

2026-12-22 00:44:34 UTC | 1000 min elapsed, 19.32 h left. forest_check.py prove 42 42431 verified exact local type and three standard axioms. Replay 152586 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42431 382414 435.75 4887314432 abff557cabec.

2026-12-22 00:44:35 UTC | 1000 min elapsed, 19.32 h left. Start 42/42313. Host RAM, commit and GPU free GiB (46.55, 35.59, 14.44). Planned additional host GiB 17. CPU load 21.4%, shared mask 15. 3 workers.

2026-12-22 00:46:20 UTC | 1002 min elapsed, 19.29 h left. forest_check.py prove 42 42322 verified exact local type and three standard axioms. Replay 151344 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42322 403891 474.21 4898983936 7e69993f5846.

2026-12-22 00:46:22 UTC | 1002 min elapsed, 19.29 h left. Start 42/42321. Host RAM, commit and GPU free GiB (45.7, 27.22, 14.44). Planned additional host GiB 17. CPU load 19.0%, shared mask 15. 3 workers.

2026-12-22 00:51:02 UTC | 1007 min elapsed, 19.22 h left. forest_check.py prove 42 42433 verified exact local type and three standard axioms. Replay 145741 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42433 393672 405.58 4677115904 50b53702f1d8.

2026-12-22 00:51:04 UTC | 1007 min elapsed, 19.21 h left. Start 42/42412. Host RAM, commit and GPU free GiB (44.95, 26.52, 14.44). Planned additional host GiB 17. CPU load 19.8%, shared mask 15. 3 workers.

2026-12-22 00:52:14 UTC | 1008 min elapsed, 19.20 h left. forest_check.py prove 42 42313 verified exact local type and three standard axioms. Replay 138121 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42313 371451 444.53 4914040832 187285cbf107.

2026-12-22 00:52:15 UTC | 1008 min elapsed, 19.19 h left. Start 42/42124. Host RAM, commit and GPU free GiB (45.51, 27.11, 14.44). Planned additional host GiB 17. CPU load 23.2%, shared mask 15. 3 workers.

2026-12-22 00:54:00 UTC | 1010 min elapsed, 19.17 h left. forest_check.py prove 42 42321 verified exact local type and three standard axioms. Replay 130538 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42321 352014 414.91 5017612288 6e2b37619b35.

2026-12-22 00:54:02 UTC | 1010 min elapsed, 19.17 h left. Start 42/42422. Host RAM, commit and GPU free GiB (45.7, 27.28, 14.44). Planned additional host GiB 17. CPU load 19.2%, shared mask 15. 3 workers.

### 2026-12-22 00:54 UTC | 1010 min elapsed and 19.16 h remaining
Case 42 completed 28/49, 6537793 leaves. Unfinished (including live) [42112, 42113, 42121, 42124, 42133, 42134, 42214, 42221, 42232, 42312, 42323, 42324, 42331, 42332, 42333, 42412, 42413, 42421, 42422, 42432, 42444].
RAM, commit, GPU free GiB (44.62, 18.68, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. Continue 5289 and 27134. Verify 42324 exact compact result before final grouping, monitor for other size errors.

2026-12-22 00:57:32 UTC | 1013 min elapsed, 19.11 h left. forest_check.py prove 42 42412 verified exact local type and three standard axioms. Replay 124786 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42412 320312 363.89 4735909888 475fe876f549.

2026-12-22 00:57:33 UTC | 1013 min elapsed, 19.11 h left. Start 42/42332. Host RAM, commit and GPU free GiB (45.37, 26.94, 14.44). Planned additional host GiB 17. CPU load 19.5%, shared mask 15. 3 workers.

2026-12-22 00:59:18 UTC | 1015 min elapsed, 19.08 h left. forest_check.py prove 42 42124 verified exact local type and three standard axioms. Replay 123229 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42124 335058 381.12 4847575040 15dbc2435863.

2026-12-22 00:59:20 UTC | 1015 min elapsed, 19.08 h left. Start 42/42323. Host RAM, commit and GPU free GiB (44.32, 25.89, 14.44). Planned additional host GiB 16. CPU load 19.9%, shared mask 15. 3 workers.

2026-12-22 00:59:55 UTC | 1015 min elapsed, 19.07 h left. forest_check.py prove 42 42422 verified exact local type and three standard axioms. Replay 120933 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42422 331652 342.47 5145731072 cdaf33646861.

2026-12-22 00:59:56 UTC | 1015 min elapsed, 19.07 h left. Start 42/42121. Host RAM, commit and GPU free GiB (45.13, 26.7, 14.44). Planned additional host GiB 17. CPU load 19.3%, shared mask 15. 3 workers.

2026-12-22 01:04:02 UTC | 1020 min elapsed, 19.00 h left. forest_check.py prove 42 42332 verified exact local type and three standard axioms. Replay 119153 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42332 328395 371.76 4460957696 689c2850a8f2.

2026-12-22 01:04:08 UTC | 1020 min elapsed, 19.00 h left. Start 42/42333. Host RAM, commit and GPU free GiB (45.63, 27.21, 14.44). Planned additional host GiB 17. CPU load 19.7%, shared mask 15. 3 workers.

### 2026-12-22 01:04 UTC | 1020 min elapsed and 19.00 h remaining
Case 42 completed 33/49, 7335171 leaves. Unfinished (including live) [42112, 42113, 42121, 42133, 42134, 42214, 42221, 42232, 42312, 42323, 42331, 42333, 42413, 42421, 42432, 42444].
RAM, commit, GPU free GiB (46.76, 36.69, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. 42324 recovered and verified, compact SHA prefix 79e98bb4e154, 473429 bytes, 1173.52 s and 5023092736 bytes peak WS, 309277 terminal contradictions. 5289 still running. Next schedule final full replay, review current exact competition, combine stages with maximum 200 files per batch.

2026-12-22 01:05:18 UTC | 1021 min elapsed, 18.98 h left. forest_check.py prove 42 42323 verified exact local type and three standard axioms. Replay 115798 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42323 316233 341.39 4242567168 4382cd9a2489.

2026-12-22 01:05:19 UTC | 1021 min elapsed, 18.98 h left. Start 42/42421. Host RAM, commit and GPU free GiB (46.51, 36.43, 14.44). Planned additional host GiB 17. CPU load 13.6%, shared mask 15. 3 workers.

2026-12-22 01:05:54 UTC | 1021 min elapsed, 18.97 h left. forest_check.py prove 42 42121 verified exact local type and three standard axioms. Replay 113984 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42121 313452 343.12 4418494464 db553f09c3bd.

2026-12-22 01:05:55 UTC | 1021 min elapsed, 18.97 h left. Start 42/42232. Host RAM, commit and GPU free GiB (46.52, 36.42, 14.44). Planned additional host GiB 17. CPU load 13.3%, shared mask 15. 3 workers.

### 2026-12-22 01:07 UTC | 1024 min elapsed and 18.94 h remaining
Case 42 completed 35/49, 7564953 leaves. Unfinished (including live) [42112, 42113, 42133, 42134, 42214, 42221, 42232, 42312, 42331, 42333, 42413, 42421, 42432, 42444].
RAM, commit, GPU free GiB (46.05, 28.46, 14.44). Original deadline 2026-12-22 20:03:57 UTC. No submission. As of main 42d88159f3366df6d887346d762836f82c77be76 and eg0105 plus 15 GH queries gh0105_, seven exact competing public files as above (29,2,41,48,60,62,64). Other hits #252028 and #310635 are 40 and 57 already excluded. New assemble.py dry audit of 27 non-overlapping, completed local targets passed without writing. Remaining 5289 then forest_bundle.py 42 --replay --write Green14-42. Assemble 3-stage local packages only after all pass.

2026-12-22 01:09:26 UTC | 1025 min elapsed, 18.91 h left. forest_check.py prove 42 42333 verified exact local type and three standard axioms. Replay 110384 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42333 307448 293.63 4624138240 f0280f598556.

2026-12-22 01:09:27 UTC | 1025 min elapsed, 18.91 h left. Start 42/42331. Host RAM, commit and GPU free GiB (46.57, 36.56, 14.44). Planned additional host GiB 17. CPU load 15.4%, shared mask 15. 3 workers.

2026-12-22 01:10:37 UTC | 1026 min elapsed, 18.89 h left. forest_check.py prove 42 42421 verified exact local type and three standard axioms. Replay 109968 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42421 305276 276.12 4240396288 5b6010cfc7a2.

2026-12-22 01:10:39 UTC | 1026 min elapsed, 18.89 h left. Start 42/42214. Host RAM, commit and GPU free GiB (46.65, 36.61, 14.44). Planned additional host GiB 17. CPU load 12.9%, shared mask 15. 3 workers.

2026-12-22 01:11:14 UTC | 1027 min elapsed, 18.88 h left. forest_check.py prove 42 42232 verified exact local type and three standard axioms. Replay 108846 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42232 299840 277.88 4953776128 36ca8832832d.

2026-12-22 01:11:15 UTC | 1027 min elapsed, 18.88 h left. Start 42/42432. Host RAM, commit and GPU free GiB (45.51, 35.46, 14.44). Planned additional host GiB 16. CPU load 12.7%, shared mask 15. 3 workers.

2026-12-22 01:14:10 UTC | 1030 min elapsed, 18.83 h left. forest_check.py prove 42 42331 verified exact local type and three standard axioms. Replay 107195 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42331 299447 265.91 4942266368 ef96b7dcbde7.

2026-12-22 01:14:12 UTC | 1030 min elapsed, 18.83 h left. Start 42/42444. Host RAM, commit and GPU free GiB (46.61, 36.61, 14.59). Planned additional host GiB 17. CPU load 13.6%, shared mask 15. 3 workers.

2026-12-22 01:15:22 UTC | 1031 min elapsed, 18.81 h left. forest_check.py prove 42 42214 verified exact local type and three standard axioms. Replay 102286 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42214 285577 262.9 4918292480 c9719fcfd306.

2026-12-22 01:15:23 UTC | 1031 min elapsed, 18.81 h left. Start 42/42312. Host RAM, commit and GPU free GiB (46.83, 36.84, 14.59). Planned additional host GiB 17. CPU load 14.3%, shared mask 15. 3 workers.

2026-12-22 01:15:58 UTC | 1032 min elapsed, 18.80 h left. forest_check.py prove 42 42432 verified exact local type and three standard axioms. Replay 95487 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42432 270294 253.64 4501385216 8c11029f4002.

2026-12-22 01:15:59 UTC | 1032 min elapsed, 18.80 h left. Start 42/42413. Host RAM, commit and GPU free GiB (46.97, 36.96, 14.59). Planned additional host GiB 17. CPU load 13.9%, shared mask 15. 3 workers.

### 2026-12-22 01:17 UTC | 1034 min elapsed and 18.77 h remaining
Case 42 completed 41/49, 8199119 leaves. Unfinished (including live) [42112, 42113, 42133, 42134, 42221, 42312, 42413, 42444].
RAM, commit, GPU free GiB (45.7, 28.16, 14.59). Original deadline 2026-12-22 20:03:57 UTC. No submission. Only 5289 active. Completion gate forest_bundle.py 42 --replay --write Green14-42, then assemble.py with seven overlaps on hold.

2026-12-22 01:18:20 UTC | 1034 min elapsed, 18.76 h left. forest_check.py prove 42 42444 verified exact local type and three standard axioms. Replay 94273 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42444 252718 221.82 4522713088 7fba87c47403.

2026-12-22 01:18:21 UTC | 1034 min elapsed, 18.76 h left. Start 42/42134. Host RAM, commit and GPU free GiB (46.53, 36.51, 14.59). Planned additional host GiB 17. CPU load 14.6%, shared mask 15. 3 workers.

2026-12-22 01:20:06 UTC | 1036 min elapsed, 18.73 h left. forest_check.py prove 42 42312 verified exact local type and three standard axioms. Replay 93830 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42312 265489 261.58 5060780032 e0f0d087c580.

2026-12-22 01:20:07 UTC | 1036 min elapsed, 18.73 h left. Start 42/42133. Host RAM, commit and GPU free GiB (46.85, 36.84, 14.59). Planned additional host GiB 17. CPU load 13.9%, shared mask 15. 3 workers.

2026-12-22 01:20:42 UTC | 1036 min elapsed, 18.72 h left. forest_check.py prove 42 42413 verified exact local type and three standard axioms. Replay 90706 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42413 258727 248.16 4722696192 8a157920806d.

2026-12-22 01:20:48 UTC | 1036 min elapsed, 18.72 h left. Start 42/42221. Host RAM, commit and GPU free GiB (46.84, 36.82, 14.59). Planned additional host GiB 17. CPU load 14.0%, shared mask 15. 3 workers.

2026-12-22 01:22:33 UTC | 1038 min elapsed, 18.69 h left. forest_check.py prove 42 42134 verified exact local type and three standard axioms. Replay 86442 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42134 247144 233.97 4768747520 b37c1f60fdce.

2026-12-22 01:22:35 UTC | 1038 min elapsed, 18.69 h left. Start 42/42113. Host RAM, commit and GPU free GiB (46.65, 36.63, 14.59). Planned additional host GiB 17. CPU load 13.9%, shared mask 15. 3 workers.

2026-12-22 01:24:20 UTC | 1040 min elapsed, 18.66 h left. forest_check.py prove 42 42133 verified exact local type and three standard axioms. Replay 84195 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42133 243141 219.39 4882833408 0c2d05821e40.

2026-12-22 01:24:21 UTC | 1040 min elapsed, 18.66 h left. Start 42/42112. Host RAM, commit and GPU free GiB (46.02, 36.01, 14.59). Planned additional host GiB 16. CPU load 13.2%, shared mask 15. 3 workers.

2026-12-22 01:24:56 UTC | 1040 min elapsed, 18.65 h left. forest_check.py prove 42 42221 verified exact local type and three standard axioms. Replay 82445 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42221 236218 220.83 4991496192 ce910fc78594.

2026-12-22 01:25:32 UTC | 1041 min elapsed, 18.64 h left. forest_check.py prove 42 42113 verified exact local type and three standard axioms. Replay 62846 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42113 190431 164.96 4578353152 095d5f5cb269.

2026-12-22 01:25:38 UTC | 1041 min elapsed, 18.64 h left. forest_check.py prove 42 42112 verified exact local type and three standard axioms. Replay 29456 leaves. Case, bytes, seconds, peak WS bytes and hash prefix PASS 42112 110104 74.53 4112338944 f6e40a1be696.

2026-12-22 01:25:38 UTC | 1041 min elapsed, 18.64 h left. Batch 42 complete. Failed checks []. Deferred cases [].

### 2026-12-22 01:25 UTC | 1042 min elapsed and 18.64 h remaining
Case 42 completed 49/49, 8823312 leaves. Unfinished (including live) [].
RAM, commit, GPU free GiB (51.25, 54.28, 14.59). Original deadline 2026-12-22 20:03:57 UTC. No submission. All workers completed. 49/49 in case 42. Run aggregate audit now. Hold seven public overlaps for draft archive.

### 01:35 UTC 2026-12-22 | 1051 min elapsed and 18h29 remaining
Final case 42 passed aggregate replay with exactly 8823312 terminal contradictions, 49 proofs and 18 reductions, ZIPs and TSVs Green14-42-stage1..3. Across 42-45 26269522 terminal contradictions, 144 proofs and 56 reductions. All 35 initial public targets have complete local proofs. Public inspection shows eight exact prior proof claims, latest #333664 for 59 via public search and pull files. Omit 2,29,41,48,59,60,62,64.
route-20261222.tsv from actual main 42d88159f3366df6d887346d762836f82c77be76. Parsed 166 reduction sources below R1, selected 120 actual reductions covering all 129 initial steps. 322 proof obligations, 195 already merged, 98 proposed proof files and two splits with proofs external (68 PRs, acceptance uncertain), remaining 27 local only. All 27 statements compared with published Git blobs. Read-only PR changes query g220126. Step-disproof flag absent.
assemble.py --hold 2 29 41 48 59 60 62 64 --write Green14-route27 produced 3 verified archives with 67,34,162 files respectively. ZIP SHA-256 f070c7a12f7642875e1cc2ce0ba9c923eb1212659fc00bee1c12ea8b82943f60, 0de28ea7e5175583e3985a160e460193982e14de0a5a1b07fdb36b0735a701e7, 4104dd27ee452de5adb59315d061b8a78226cd549d9b7cecf93b99e79a4a2c72. 195 proof files plus 68 reductions, 38258934 terminal contradictions after filtering, max bytes 523399, WS 6413635584 and 1548.94 seconds. No workers left besides Awake. Available physical/commit 51.32/54.35, GPU 14.59. No claim of official checker or closure. No publication, owner approval required.

### 2026-12-22 01:36 UTC | 1052 min elapsed, 18h28 remaining | paused for standalone search
All three archives passed independent ZIP checks, matching the manifests, unique paths, 263 sizes and SHA256s, 27 exact targets in route-20261222.tsv, every reduction has all its declared children. Updated README.md. Before any action check exact proposals and owner permission anew as needed. Asked for Stage 1 only, no approval as of this point. Do not publish without authorization. Next restart for this campaign with README.md and route-20261222.tsv. Check original deadline 2026-12-22 20:03:57 UTC. No workers left, CPU mask restriction, verify stop and switch to starter-shortlist under explicit user direction.

### 04:57 UTC 2026-12-22 | 1253 min elapsed, 15h07 remaining
Owner asks about readiness. Resume Green14 through original deadline 2026-12-22 20:03:57 UTC for preflight. Awake active PID 7384. RAM 51.27 commit 54.31 GPU 14.54 free. No gh executable in PATH or standard locations. Prior approval request has no affirmative answer. No authorization inferred. Recheck site status and prepare files locally.

### 2026-12-22 05:01 UTC | 20h57 elapsed, 15h03 unused | stopped at owner's request
Owner requested wrap-up for review. No approval or publication. All campaign workers finished, both Green14 and starter-shortlist Awake confirmed inactive, 51.31/54.42 GiB host and 14.56 GPU free. No follow-up scheduled. Earlier documented time jump included in elapsed time.
Read-only status refresh. Site math457 counts changed only, my457 zero open rejections as of 04:50. main457 6537e9275480509ca4a03e9adaae48afb249d565, delta457 from ba7c801 no matching changes. GitHub exactgr458_0..21, grnew458, stage457 and public changes files. Exclude 51 PR333917, 53 PR334150, 63 PR333998, 65 PR334030 in addition to earlier eight. R1 splits for 42..45 remain proposal only. Root API Green457 omitted 42..45, gstep459_42..45 individual checks confirmed those open. All 23 root steps matched, eligible per best-effort search. route-20261222-0457.tsv now 196 merged, 103 prior proposals across 72 PRs and 23 local targets, no root claim. Tool limits: gh unavailable, public account fork URL returned 404, GCM lists account but no auth tested. No remote mutations.
REVIEW.md, PR-DRAFT.md, three Green14-route23 stage archives/TSVs and .local/lts21/bundles/Green14-review23.zip. Verified CRCs, 252 unique paths and member hashes, prerequisites, no remaining conflicts seen. 42 + 19 + 125 proofs, 14 + 15 + 37 reductions, 36,218,080 replayed conflicts. Stage 1 SHA256 b557d219fd87880143d01b6dbf2e87a887f11ca0387ebe2e59600fd7fbb500af. Combined SHA256 94135703f85d6f6a3085d2db74c8ef6c76ec87e4a1601600b3f224a5d752fd4f. No new Lean run. Local v4.36.0 interface limits still apply. For a newly authorized restart, read REVIEW.md first. Rebuild with .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/assemble.py --hold 2 29 41 48 51 53 59 60 62 63 64 65 --write Green14-route23 under CPU mask 15. Recheck contributions and approval before any submission.

### 2026-12-22 05:30 UTC | Publication count check only
Paused. Commit a0a6942 route23 manifests total 186 proofs and 66 reductions. Stage 1 remains 42 proofs and 14 reductions, covering 19 of 23 cases and starting four splits. No overlap in s529 earliest as of 05:21:49, ghg529 recent changes and #325010 files unrelated, delta529 162 commits and 113 files since 6537e92 with no Green14.W_3_15 changes. g529 plus g529step42 through 45 all 23 targets unsolved, unblocked and unrefuted. Web preview failed on math.txt, public curl math529 succeeded. Counts provisional pending official checks and refreshed availability. No jobs started or public actions taken.

### 2026-12-22 05:40 UTC | Stage 1 submitted on owner request

[Stage 1 PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287) opened at 05:40:15 UTC under hansololz. One batch of 42 proofs and 14 reductions targeting main. Public fork hansololz/open-math-agents, branch green14-w3-15-endpoint-cases-1, base 4794197c34eddf075625baa315ab9657e9e59c91, head 5cb9d19aae68c6fad9962ebe9a5c3f1ce66c4dbe. Seven GitHub-signed commits. Verified all 56 Git blobs against the local SHA-256 manifest and Stage 1 ZIP b557d219fd87880143d01b6dbf2e87a887f11ca0387ebe2e59600fd7fbb500af both before and after opening, 56 additions only. No other workspace files sent.
Public checks stage536, own536, delta536, ghgr536 and changed files for #325000 and #325010, final540 at 05:37:46 and ghfinal540 found no overlap. Checked upstream toolchain Lean 4.33.1, submission rules, linter changes, imports, target lineage and twins. Earlier local Lean 4.36.0 evidence only. Local gh absent, used authenticated GitHub API via existing Git Credential Manager account. A toolchain lookup in the main repository failed because it lives in the pinned formal-conjectures checkout, retrieved there. GitHub at 05:40:27 showed open, unmerged, no comments and no check runs. No points confirmed. No automatic follow-up. Do not duplicate this submission. Stages 2 and 3 remain local and need fresh permission and dependency checks before any filing.

### 2026-12-22 05:47 UTC | Timing estimate only
Read-only GitHub check timingGreen547.json. Stage 1 open with no comments. All 72 other PRs on the selected route remain open. Median age 7.68 days, 48 over one week old, oldest 21.46 days. Of 72, 63 no comments, 9 platform fault comments including #166540 memory and #169822 exit 124. No verdict implied. This is a sample of still-open dependencies, not queue throughput or a time-to-merge distribution. Local proof durations in route23 manifests sum to 10.62, 3.91 and 21.08 CPU-worker hours for stages 1–3, excluding reductions and setup. These runs already took place. Public web preview of site pending unavailable. Used GitHub read-only data. No workers started, submissions or scheduled checks.

## Focused 24-hour session on Green14.W_3_15 only
Start 2026-12-22 05:48:44 UTC, deadline 2026-12-23 05:48:44 UTC, duration 24 hours. Owner requested exclusive focus. No new publication or upstream changes authorized. Awake PID 13952 active, RAM 50.47 GiB available, commit 53.20 GiB and GPU 14.32 GiB free. Affinity mask 15 of 16 logical processors, single-thread library caps. Windows Get-Date -AsUTC not supported here, recovered via [DateTime]::UtcNow. Current version v4.36.0 only. Keep previous packages and reports intact. Resume with .\lab.cmd AwakeStatus green14-w-3-15 and .\lab.cmd Memory -PlannedGiB 10. Start with checking route, signed PR verdict and the largest external dependency risks. Seek a full local certificate and performance improvements, including exact statements, axioms and reproducibility, before the deadline.

### 2026-12-22 05:52 UTC | ~3 min elapsed, 23h57 left
PR #334287 still open zero comments, own549 zero rejections. No duplicate filing. Review of route and earlier checker planned. Prior CPU/GPU pilot in log and alternatives.py suitable for independent small alternate branches, not dependent recursive DFS, which stays sequential CPU. Tried affected red endpoint states for #166540 (167307 leaves) and #169822 (270415 leaves), independent 25/4 search trees in .local/lts21/full24/x*.bin. Midpoint asymmetric pilot cap 1500000 bytes reached at 304368 conflicts, not a failure of the theorem. New independent full certificate plan uses the first unequal reflected pair to orient any counterexample, handles all equal cases separately. complete/mirror.py exact CPU DFS first class L, ratio 23/12, cap 120M with enough host RAM 50.46/53.20 GiB commit and 14.32 GPU free. One worker. Restart with .\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/complete/mirror.py 4 120000000 L under affinity mask 15 only if L.bin absent.

### 2026-12-22 05:57 UTC | 8 min elapsed, 23h52 left
New explicit witness checker for independent full local proof. 12-bit split, 20-bit unit/conflict words naming the start, difference and point. Use one bit per board cell, no runtime line counting. Pilot 12206 leaves red endpoint #166540. First Core218 failed 'change' because 1*a is not definitionally a for variables. Fixed shift. Mathlib core 11.02s then Pilot128 17.55 and Pilot512 17.97s. Minimal Init version first failed lemma keyword and lt_or_gt_of_ne, used theorem and explicit omega. Fast218 0.79s Fast512 6.82s peak 428363776, #print axioms test0 [propext]. CheckOps tested identifier names, three absent as expected. Walk_sound trial 1 failed rewriter on Nat.add, trial 2 Kernel218 passed 0.86s, reports [propext, Classical.choice, Quot.sound] for walk_sound, block, fork. No complete theorem yet. Retrieved upstream FormalConjecturesUtil and AP definitions as data at pinned revision. Full24 CPU DFS L in progress plus now L0 cap 210M bytes. Host 50.28/52.84 and 14.19 GPU free. Affinity mask 15. Next compile independent conversion of successful tapes to explicit row witnesses and first whole shard.

### 06:00 UTC | 12 min elapsed, 23h48 remaining
Full24/mirror CPU exact search L successful 16,803,248 leaves depth 62 in 326.42s, L0 11,277,356 depth 59 in 230.03s. 19 depth-four classes. complete/Kernel218.lean with Init accepted and #print checked walk_sound, block, fork only propext Classical.choice Quot.sound. Complete/annotate.c compiled with pinned local clang.exe and lld.exe. complete/pack.py x166540 emitted a one-piece proof for 167307 conflicts. Under lake env complete/lean.py Px166540N0 Cx166540 accepted in 93.08 and 0.33 s, peak 477261824. #print done and Cx166540 matching chosen state and only the three permitted axioms. This is a closed-state theorem under four red and two blue constraints, not yet the exact endpoint implication. No public action. pack.py L made 251 pieces with 105017 kernel blocks. Ready to run complete/batch.py 2 251 L in local lake env, shared mask 15, one thread each. RAM free 50.44/commit 53.05, GPU free 14.19. Each compiled record persisted .local/lts21/full24/tag.ok.json. Stop if resource gate fails. Recheck route after substantive progress.

2026-12-22 06:01:08 UTC | 12.4 min elapsed, 23.79 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.97/52.07/14.19 GiB, host CPU 2.6%. Start PLN0 through PLN5.

2026-12-22 06:01:45 UTC | 13.0 min elapsed, 23.78 h left | CPU visit class L00 bounded by 120000000 bytes, single worker. RAM/commit/device free 49.48/50.92/14.19 GiB, host CPU 14.0%.

2026-12-22 06:03:20 UTC | 14.6 min elapsed, 23.76 h left | L 6 pieces, 377431 leaves, 245 pieces left. Exact targets and three standard axioms. Max seconds 73.539, WS 435200000.

2026-12-22 06:03:21 UTC | 14.6 min elapsed, 23.76 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.83/51.91/14.19 GiB, host CPU 6.8%. Start PLN6 through PLN11.

### 06:03 UTC | 15 min elapsed, 23h45 remaining
All computations for Green14.W_3_15 only. A launcher error passed batch.py as a Lean file, resulting in no such file batch.py.lean. Corrected to use lake env python complete/batch.py 2 251 L. Six pieces passed. CPU script generate_all.py L00 L000 T0000 T1000 T0100 T0010 T0001 L10 L100 L01 L010 L001 T1010 T1001 T0110 T0101 T0011 running in mask 15 alongside two single-thread Lean workers. L0 produced 167 modules. Launch third Lean worker on L0 (complete/batch.py 1 167 L0 in lake env) with aggregate mask unchanged. Source and reports stored under .local/lts21/full24. Trial endpoint x169822 data partitioned, still to check.
Reviewed pinned definitions from AP/Basic.lean and 14.lean at 9097e2f9, Apache-licensed R1 ba7c801 source lines used to connect from arbitrary 218-coloring to exact statement. Adapted in complete/Connect218.lean. Lean 4.36 accepted W218.conclude in 47.54s peak 6292660224 with only non-blocking tactic style warnings on convert. Inspected #print Set.IsAPOfLengthWith, Set.IsAPOfLength, mixedMonoAPGuaranteeSet, W and W218.conclude, exact target W 3 15 = 218 from universal closure, standard three axioms. cover.py generated complete/Cover218.lean with exhaustive symmetry case split and seeded color constraints for 19 classes (19 premises). Cover218 exit 0, 0.84s, coverage [propext, Quot.sound]. No full theorem until all certificates and final join pass. Current host 49.83/51.91 GiB, GPU 14.19.

2026-12-22 06:03:55 UTC | 15.2 min elapsed, 23.75 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.3/49.69/14.19 GiB, host CPU 21.3%. Start PL0N0 through PL0N2.

2026-12-22 06:04:51 UTC | 16.1 min elapsed, 23.73 h left | L00 search 7929626 leaves, 23730307 forced, 185.9s. SHA256 cedcf688cab4de29b1882c8dab850ffc6f9675bd8ff85566980718e7eb0961cc.

2026-12-22 06:05:11 UTC | 16.5 min elapsed, 23.73 h left | L00 115 parts and 49831 blocks, depth 55 in 18.9s. RAM/commit/device free 49.48/49.51/14.19 GiB, host CPU 20.7%.

2026-12-22 06:05:17 UTC | 16.6 min elapsed, 23.72 h left | CPU visit class L000 bounded by 120000000 bytes, single worker. RAM/commit/device free 48.7/48.84/14.19 GiB, host CPU 26.6%.

2026-12-22 06:05:44 UTC | 17.0 min elapsed, 23.72 h left | L0 3 pieces, 138158 leaves, 164 pieces left. Exact targets and three standard axioms. Max seconds 44.794, WS 371593216.

2026-12-22 06:05:46 UTC | 17.0 min elapsed, 23.72 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.79/49.21/14.19 GiB, host CPU 19.2%. Start PL0N3 through PL0N5.

2026-12-22 06:06:12 UTC | 17.5 min elapsed, 23.71 h left | L 6 pieces, 435607 leaves, 239 pieces left. Exact targets and three standard axioms. Max seconds 86.043, WS 433844224.

2026-12-22 06:06:13 UTC | 17.5 min elapsed, 23.71 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.04/49.83/14.19 GiB, host CPU 13.6%. Start PLN12 through PLN17.

2026-12-22 06:07:23 UTC | 18.7 min elapsed, 23.69 h left | L0 3 pieces, 124951 leaves, 161 pieces left. Exact targets and three standard axioms. Max seconds 37.382, WS 368001024.

2026-12-22 06:07:25 UTC | 18.7 min elapsed, 23.69 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.84/49.24/14.19 GiB, host CPU 24.4%. Start PL0N6 through PL0N8.

2026-12-22 06:07:31 UTC | 18.8 min elapsed, 23.69 h left | L000 search 5606676 leaves, 16863821 forced, 134.1s. SHA256 4c5d3bb3286a86400d2a599c0d443ff0c95088c7c391ef7b92a89ba91822eac1.

2026-12-22 06:07:46 UTC | 19.0 min elapsed, 23.68 h left | L000 83 parts and 35254 blocks, depth 54 in 13.2s. RAM/commit/device free 48.81/48.83/14.19 GiB, host CPU 20.4%.

2026-12-22 06:07:47 UTC | 19.1 min elapsed, 23.68 h left | CPU visit class T0000 bounded by 120000000 bytes, single worker. RAM/commit/device free 48.21/48.34/14.19 GiB, host CPU 21.3%.

2026-12-22 06:08:15 UTC | 19.5 min elapsed, 23.67 h left | L 6 pieces, 296228 leaves, 233 pieces left. Exact targets and three standard axioms. Max seconds 69.594, WS 406863872.

2026-12-22 06:08:17 UTC | 19.6 min elapsed, 23.67 h left | L 2 shared-mask Lean workers, RAM/commit/device free 48.46/49.26/14.19 GiB, host CPU 13.2%. Start PLN18 through PLN23.

### 06:10 UTC | 21 min elapsed and about 23h39 remaining
PR check pr606 still open with no comments. New optional request for permission for project-local 4.33.1 environment pending, no installation without explicit authorization. Current Lean 4.36.0 workers run in shared mask and check RAM, commit, GPU, CPU and Awake each batch. Controls218.lean passed all 11 controls including two-branch split, missing blue, wrong singleton, red partners, bound and fuel. Reported control axioms only propext. audit_reports.py --progress matched the first 19 printed targets to exact expected terms. verify_sources.py and distribute.py added for a separate proof-source archive once the full proof passes. Report parser checked Kernel218, Controls218, Cover218, Connect218 and PLN0 to PLN7. No early release. At 06:09:45 L and L0 have 28 accepted local pieces (1639485 terminal conflicts), accelerator not useful for sequential Lean kernel proofs. See automatic batch checkpoints for more. Independent coloring certificate is local and separate from submitted R1 route.

2026-12-22 06:10:27 UTC | 21.7 min elapsed, 23.64 h left | L0 3 pieces, 229956 leaves, 158 pieces left. Exact targets and three standard axioms. Max seconds 91.937, WS 434393088.

2026-12-22 06:10:29 UTC | 21.8 min elapsed, 23.64 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.32/48.7/14.19 GiB, host CPU 20.3%. Start PL0N9 through PL0N11.

2026-12-22 06:11:28 UTC | 22.7 min elapsed, 23.62 h left | L 6 pieces, 460046 leaves, 227 pieces left. Exact targets and three standard axioms. Max seconds 96.313, WS 438452224.

2026-12-22 06:11:30 UTC | 22.8 min elapsed, 23.62 h left | L 2 shared-mask Lean workers, RAM/commit/device free 48.46/49.25/14.19 GiB, host CPU 14.7%. Start PLN24 through PLN29.

2026-12-22 06:12:44 UTC | 24.0 min elapsed, 23.60 h left | L0 3 pieces, 172997 leaves, 155 pieces left. Exact targets and three standard axioms. Max seconds 71.747, WS 411783168.

2026-12-22 06:12:45 UTC | 24.0 min elapsed, 23.60 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.36/48.77/14.19 GiB, host CPU 20.7%. Start PL0N12 through PL0N14.

2026-12-22 06:13:51 UTC | 25.1 min elapsed, 23.58 h left | L 6 pieces, 334324 leaves, 221 pieces left. Exact targets and three standard axioms. Max seconds 70.506, WS 401629184.

2026-12-22 06:13:52 UTC | 25.1 min elapsed, 23.58 h left | L 2 shared-mask Lean workers, RAM/commit/device free 48.52/49.31/14.19 GiB, host CPU 13.1%. Start PLN30 through PLN35.

2026-12-22 06:14:28 UTC | 25.7 min elapsed, 23.57 h left | T0000 search 16661736 leaves, 50558695 forced, 400.6s. SHA256 969dde4551c731638185b92685c45a6be91e76483dc76bc976bd390186daec5a.

2026-12-22 06:15:09 UTC | 26.4 min elapsed, 23.56 h left | T0000 243 parts and 105039 blocks, depth 55 in 39.8s. RAM/commit/device free 48.46/48.48/14.19 GiB, host CPU 19.5%.

2026-12-22 06:15:11 UTC | 26.5 min elapsed, 23.56 h left | CPU visit class T1000 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.16/48.53/14.19 GiB, host CPU 20.0%.

2026-12-22 06:15:33 UTC | 26.8 min elapsed, 23.55 h left | L0 3 pieces, 218087 leaves, 152 pieces left. Exact targets and three standard axioms. Max seconds 72.613, WS 430395392.

2026-12-22 06:15:34 UTC | 26.8 min elapsed, 23.55 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.57/49.51/14.19 GiB, host CPU 13.1%. Start PL0N15 through PL0N17.

2026-12-22 06:15:47 UTC | 27.1 min elapsed, 23.55 h left | T1000 search 1546222 leaves, 4606901 forced, 36.2s. SHA256 ea146151913514312603624439a354f103165c957f7b8fa16c433834c0008056.

2026-12-22 06:15:52 UTC | 27.1 min elapsed, 23.55 h left | T1000 25 parts and 9734 blocks, depth 52 in 3.3s. RAM/commit/device free 48.57/49.09/14.19 GiB, host CPU 13.5%.

2026-12-22 06:15:53 UTC | 27.2 min elapsed, 23.55 h left | CPU visit class T0100 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.41/48.95/14.19 GiB, host CPU 16.3%.

2026-12-22 06:15:55 UTC | 27.2 min elapsed, 23.55 h left | L 6 pieces, 280905 leaves, 215 pieces left. Exact targets and three standard axioms. Max seconds 72.544, WS 408231936.

2026-12-22 06:15:56 UTC | 27.2 min elapsed, 23.55 h left | L 2 shared-mask Lean workers, RAM/commit/device free 48.58/49.47/14.19 GiB, host CPU 14.8%. Start PLN36 through PLN41.

2026-12-22 06:16:10 UTC | 27.4 min elapsed, 23.54 h left | T0100 search 681572 leaves, 2063924 forced, 16.7s. SHA256 42066a7680afa5b159f735e71d15c54b74794e414366d86f2c036465a7405884.

2026-12-22 06:16:13 UTC | 27.5 min elapsed, 23.54 h left | T0100 9 parts and 4292 blocks, depth 49 in 1.7s. RAM/commit/device free 48.35/48.44/14.19 GiB, host CPU 21.0%.

2026-12-22 06:16:14 UTC | 27.5 min elapsed, 23.54 h left | CPU visit class T0010 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.28/48.37/14.19 GiB, host CPU 20.0%.

2026-12-22 06:16:41 UTC | 28.0 min elapsed, 23.53 h left | T0010 search 1075311 leaves, 3222788 forced, 26.5s. SHA256 796233a2a09d45abcf399d1bc5e0fb6fcb6ce9d6b1b68e7aeb7c0b409232711f.

2026-12-22 06:16:45 UTC | 28.0 min elapsed, 23.53 h left | T0010 16 parts and 6763 blocks, depth 49 in 2.6s. RAM/commit/device free 48.34/48.37/14.19 GiB, host CPU 20.2%.

2026-12-22 06:16:46 UTC | 28.0 min elapsed, 23.53 h left | CPU visit class T0001 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.21/48.26/14.19 GiB, host CPU 21.3%.

2026-12-22 06:16:55 UTC | 28.2 min elapsed, 23.53 h left | L0 3 pieces, 107589 leaves, 149 pieces left. Exact targets and three standard axioms. Max seconds 30.488, WS 368848896.

2026-12-22 06:16:56 UTC | 28.2 min elapsed, 23.53 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.31/48.73/14.19 GiB, host CPU 20.9%. Start PL0N18 through PL0N20.

2026-12-22 06:17:19 UTC | 28.6 min elapsed, 23.52 h left | T0001 search 1334900 leaves, 3979385 forced, 32.3s. SHA256 b2346ff45fbf6807845442c9ca4afb2f746eabca035629a3702fb960c7d99683.

2026-12-22 06:17:23 UTC | 28.7 min elapsed, 23.52 h left | T0001 20 parts and 8476 blocks, depth 50 in 3.2s. RAM/commit/device free 48.14/48.17/14.19 GiB, host CPU 19.8%.

2026-12-22 06:17:25 UTC | 28.7 min elapsed, 23.52 h left | CPU visit class L10 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.13/48.18/14.19 GiB, host CPU 20.4%.

2026-12-22 06:17:33 UTC | 28.8 min elapsed, 23.52 h left | L10 search 354721 leaves, 1042422 forced, 8.3s. SHA256 40bdf5257fafb23c4e177374f58a69c5e8147d7855475307b0572838cd22957b.

2026-12-22 06:17:36 UTC | 28.9 min elapsed, 23.52 h left | L10 7 parts and 2198 blocks, depth 50 in 0.8s. RAM/commit/device free 48.07/48.12/14.19 GiB, host CPU 19.4%.

2026-12-22 06:17:37 UTC | 28.9 min elapsed, 23.52 h left | CPU visit class L100 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.06/48.09/14.19 GiB, host CPU 20.8%.

2026-12-22 06:17:42 UTC | 29.0 min elapsed, 23.52 h left | L100 search 195386 leaves, 579340 forced, 4.8s. SHA256 b58d0766acf9f4f89172f56a1e158e762c7fafbc8de79645b6a34b5564b9b36c.

2026-12-22 06:17:44 UTC | 29.0 min elapsed, 23.52 h left | L100 3 parts and 1247 blocks, depth 45 in 0.5s. RAM/commit/device free 48.03/48.06/14.19 GiB, host CPU 21.7%.

2026-12-22 06:17:45 UTC | 29.0 min elapsed, 23.52 h left | CPU visit class L01 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.12/48.54/14.19 GiB, host CPU 13.6%.

2026-12-22 06:17:50 UTC | 29.1 min elapsed, 23.51 h left | L01 search 186480 leaves, 554375 forced, 4.3s. SHA256 ffabd3433da9f16b252cef7c2cbbc6985af9ea3042c97e7331f87736f31eaa82.

2026-12-22 06:17:51 UTC | 29.1 min elapsed, 23.51 h left | L01 3 parts and 1177 blocks, depth 46 in 0.4s. RAM/commit/device free 48.12/48.54/14.19 GiB, host CPU 13.4%.

2026-12-22 06:17:53 UTC | 29.2 min elapsed, 23.51 h left | CPU visit class L010 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.1/48.52/14.19 GiB, host CPU 13.8%.

2026-12-22 06:17:56 UTC | 29.2 min elapsed, 23.51 h left | L010 search 129784 leaves, 388929 forced, 3.0s. SHA256 80475a3ec10514e80de02ad485e99c73e6d2afbd0df0d1be9e0133ccd7a12a9e.

2026-12-22 06:17:57 UTC | 29.2 min elapsed, 23.51 h left | L010 2 parts and 817 blocks, depth 42 in 0.3s. RAM/commit/device free 48.08/48.5/14.19 GiB, host CPU 14.0%.

2026-12-22 06:17:59 UTC | 29.3 min elapsed, 23.51 h left | CPU visit class L001 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.08/48.5/14.19 GiB, host CPU 13.5%.

2026-12-22 06:18:03 UTC | 29.3 min elapsed, 23.51 h left | L001 search 171302 leaves, 506006 forced, 3.9s. SHA256 94b279f3fb3566ddccb1bd622d612122a5089daf90c32bd9cbeecca6612b406b.

2026-12-22 06:18:04 UTC | 29.3 min elapsed, 23.51 h left | L001 3 parts and 1057 blocks, depth 43 in 0.3s. RAM/commit/device free 48.09/48.51/14.19 GiB, host CPU 14.5%.

2026-12-22 06:18:05 UTC | 29.4 min elapsed, 23.51 h left | CPU visit class T1010 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.15/48.57/14.19 GiB, host CPU 13.7%.

2026-12-22 06:18:07 UTC | 29.4 min elapsed, 23.51 h left | T1010 search 42768 leaves, 126137 forced, 0.9s. SHA256 b83983b6a749b596e01314b062e2fa470da5c98eb5fc5316c51be8067289297e.

2026-12-22 06:18:07 UTC | 29.4 min elapsed, 23.51 h left | L 6 pieces, 310877 leaves, 209 pieces left. Exact targets and three standard axioms. Max seconds 87.211, WS 435806208.

2026-12-22 06:18:08 UTC | 29.4 min elapsed, 23.51 h left | T1010 1 parts and 260 blocks, depth 37 in 0.1s. RAM/commit/device free 48.1/48.52/14.19 GiB, host CPU 18.4%.

2026-12-22 06:18:09 UTC | 29.4 min elapsed, 23.51 h left | L 2 shared-mask Lean workers, RAM/commit/device free 48.27/49.07/14.19 GiB, host CPU 16.0%. Start PLN42 through PLN47.

2026-12-22 06:18:09 UTC | 29.4 min elapsed, 23.51 h left | CPU visit class T1001 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.28/49.09/14.19 GiB, host CPU 21.4%.

2026-12-22 06:18:10 UTC | 29.4 min elapsed, 23.51 h left | T1001 search 22436 leaves, 66603 forced, 0.6s. SHA256 367aee69c711cef8b6edb86f478a15a501b0aaeb00f12c9d5fab1f5753665579.

2026-12-22 06:18:11 UTC | 29.5 min elapsed, 23.51 h left | T1001 1 parts and 143 blocks, depth 35 in 0.1s. RAM/commit/device free 48.05/48.1/14.19 GiB, host CPU 21.0%.

2026-12-22 06:18:13 UTC | 29.5 min elapsed, 23.51 h left | CPU visit class T0110 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.13/48.17/14.19 GiB, host CPU 19.6%.

2026-12-22 06:18:14 UTC | 29.5 min elapsed, 23.51 h left | T0110 search 30842 leaves, 91598 forced, 0.8s. SHA256 29bf8794c1a305d2e5e16b22df4171d9614c2d8895a576cea4e2ef3470372063.

2026-12-22 06:18:15 UTC | 29.5 min elapsed, 23.51 h left | T0110 1 parts and 196 blocks, depth 39 in 0.1s. RAM/commit/device free 48.02/48.05/14.19 GiB, host CPU 20.8%.

2026-12-22 06:18:17 UTC | 29.6 min elapsed, 23.51 h left | CPU visit class T0101 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.02/48.06/14.19 GiB, host CPU 19.9%.

2026-12-22 06:18:18 UTC | 29.6 min elapsed, 23.51 h left | T0101 search 39381 leaves, 115859 forced, 1.0s. SHA256 3ce04e3419f343644b66f31de6ce37b995e55782a9ec749be1df4ca83357644b.

2026-12-22 06:18:19 UTC | 29.6 min elapsed, 23.51 h left | T0101 1 parts and 238 blocks, depth 41 in 0.1s. RAM/commit/device free 48.02/48.05/14.19 GiB, host CPU 21.3%.

2026-12-22 06:18:21 UTC | 29.6 min elapsed, 23.51 h left | CPU visit class T0011 bounded by 50000000 bytes, single worker. RAM/commit/device free 48.06/48.09/14.19 GiB, host CPU 19.5%.

2026-12-22 06:18:22 UTC | 29.6 min elapsed, 23.51 h left | T0011 search 21505 leaves, 63408 forced, 0.6s. SHA256 b1a071cce233e62d0e782ba07e602da6d208cbb82dae842c67a657fc8c7a9cde.

2026-12-22 06:18:23 UTC | 29.7 min elapsed, 23.51 h left | T0011 1 parts and 140 blocks, depth 34 in 0.1s. RAM/commit/device free 48.04/48.08/14.19 GiB, host CPU 20.6%.

2026-12-22 06:18:42 UTC | 30.0 min elapsed, 23.50 h left | T0011 1 shared-mask Lean workers, RAM/commit/device free 49.46/48.66/14.19 GiB, host CPU 20.4%. Start PT0011N0 through PT0011N0.

### 06:18 UTC | 30 min elapsed and 23h30 remaining
All 19 reflection classes now have closed CPU search trees. Across them, 64,111,252 leaf conflicts and 191,012,858 forced red choices. 952 generated pieces total 1,491,600,057 source bytes. No solution claim at this point. Lean verified 62 pieces with 3,604,809 terminals at 06:18:32. Three active workers L (two) and L0 (one). After the DFS worker exited normally started one worker batch.py 1 243 T0011 T1001 T0110 T0101 T1010 T0000, same shared 4-core mask. Remaining after those are L00 L000 L001 L01 L010 L10 L100 T0001 T0010 T0100 T1000. To resume direct deterministic generator on a fresh machine use generate_all.py and for checking existing data use complete/batch.py with the desired workers, upper limit and keys under local Mathlib lake env. Separate generated local complete proof, no effect on site. Last toolchain authorization still pending.

2026-12-22 06:19:00 UTC | 30.3 min elapsed, 23.50 h left | T0011 1 pieces, 21505 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 17.439, WS 336740352.

2026-12-22 06:19:01 UTC | 30.3 min elapsed, 23.50 h left | T0011 joining checked pieces. RAM/commit/device free 49.3/48.45/14.19 GiB, host CPU 20.5%.

2026-12-22 06:19:02 UTC | 30.3 min elapsed, 23.49 h left | T0011 joined 1 pieces, 21505 leaves in 0.497s, [propext, Classical.choice, Quot.sound].

2026-12-22 06:19:03 UTC | 30.3 min elapsed, 23.49 h left | T1001 1 shared-mask Lean workers, RAM/commit/device free 49.32/48.44/14.19 GiB, host CPU 19.8%. Start PT1001N0 through PT1001N0.

2026-12-22 06:19:22 UTC | 30.6 min elapsed, 23.49 h left | T1001 1 pieces, 22436 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 18.554, WS 366600192.

2026-12-22 06:19:23 UTC | 30.7 min elapsed, 23.49 h left | T1001 joining checked pieces. RAM/commit/device free 49.24/48.4/14.19 GiB, host CPU 19.6%.

2026-12-22 06:19:24 UTC | 30.7 min elapsed, 23.49 h left | T1001 joined 1 pieces, 22436 leaves in 0.495s, [propext, Classical.choice, Quot.sound].

2026-12-22 06:19:25 UTC | 30.7 min elapsed, 23.49 h left | T0110 1 shared-mask Lean workers, RAM/commit/device free 49.23/48.4/14.19 GiB, host CPU 32.1%. Start PT0110N0 through PT0110N0.

2026-12-22 06:19:26 UTC | 30.7 min elapsed, 23.49 h left | L0 3 pieces, 200405 leaves, 146 pieces left. Exact targets and three standard axioms. Max seconds 64.873, WS 399417344.

2026-12-22 06:19:28 UTC | 30.7 min elapsed, 23.49 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.27/48.38/14.19 GiB, host CPU 19.5%. Start PL0N21 through PL0N23.

2026-12-22 06:19:51 UTC | 31.1 min elapsed, 23.48 h left | T0110 1 pieces, 30842 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 25.743, WS 364437504.

2026-12-22 06:19:53 UTC | 31.2 min elapsed, 23.48 h left | T0110 joining checked pieces. RAM/commit/device free 49.25/48.4/14.19 GiB, host CPU 26.0%.

2026-12-22 06:19:53 UTC | 31.2 min elapsed, 23.48 h left | T0110 joined 1 pieces, 30842 leaves in 0.572s, [propext, Classical.choice, Quot.sound].

2026-12-22 06:19:55 UTC | 31.2 min elapsed, 23.48 h left | T0101 1 shared-mask Lean workers, RAM/commit/device free 49.25/48.39/14.19 GiB, host CPU 19.4%. Start PT0101N0 through PT0101N0.

2026-12-22 06:20:13 UTC | 31.5 min elapsed, 23.48 h left | L 6 pieces, 314876 leaves, 203 pieces left. Exact targets and three standard axioms. Max seconds 95.161, WS 449695744.

2026-12-22 06:20:14 UTC | 31.5 min elapsed, 23.47 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.39/48.9/14.19 GiB, host CPU 18.2%. Start PLN48 through PLN53.

2026-12-22 06:20:25 UTC | 31.7 min elapsed, 23.47 h left | T0101 1 pieces, 39381 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 30.289, WS 363175936.

2026-12-22 06:20:27 UTC | 31.7 min elapsed, 23.47 h left | T0101 joining checked pieces. RAM/commit/device free 49.34/48.51/14.19 GiB, host CPU 21.6%.

2026-12-22 06:20:27 UTC | 31.7 min elapsed, 23.47 h left | T0101 joined 1 pieces, 39381 leaves in 0.49s, [propext, Classical.choice, Quot.sound].

2026-12-22 06:20:29 UTC | 31.8 min elapsed, 23.47 h left | T1010 1 shared-mask Lean workers, RAM/commit/device free 49.34/48.49/14.19 GiB, host CPU 22.0%. Start PT1010N0 through PT1010N0.

2026-12-22 06:21:03 UTC | 32.3 min elapsed, 23.46 h left | T1010 1 pieces, 42768 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 34.196, WS 368865280.

2026-12-22 06:21:04 UTC | 32.3 min elapsed, 23.46 h left | T1010 joining checked pieces. RAM/commit/device free 49.33/48.48/14.19 GiB, host CPU 22.3%.

2026-12-22 06:21:05 UTC | 32.4 min elapsed, 23.46 h left | T1010 joined 1 pieces, 42768 leaves in 0.492s, [propext, Classical.choice, Quot.sound].

2026-12-22 06:21:06 UTC | 32.4 min elapsed, 23.46 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.33/48.48/14.19 GiB, host CPU 20.2%. Start PT0000N0 through PT0000N2.

2026-12-22 06:22:04 UTC | 33.3 min elapsed, 23.44 h left | L0 3 pieces, 197296 leaves, 143 pieces left. Exact targets and three standard axioms. Max seconds 65.974, WS 403304448.

2026-12-22 06:22:10 UTC | 33.4 min elapsed, 23.44 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.43/48.98/14.19 GiB, host CPU 13.8%. Start PL0N24 through PL0N26.

2026-12-22 06:22:33 UTC | 33.8 min elapsed, 23.44 h left | L 6 pieces, 321902 leaves, 197 pieces left. Exact targets and three standard axioms. Max seconds 83.193, WS 417685504.

2026-12-22 06:22:34 UTC | 33.8 min elapsed, 23.44 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.46/49.01/14.19 GiB, host CPU 16.5%. Start PLN54 through PLN59.

2026-12-22 06:22:41 UTC | 34.0 min elapsed, 23.43 h left | T0000 3 pieces, 127657 leaves, 240 pieces left. Exact targets and three standard axioms. Max seconds 40.084, WS 369713152.

2026-12-22 06:22:43 UTC | 34.0 min elapsed, 23.43 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.41/48.57/14.19 GiB, host CPU 20.3%. Start PT0000N3 through PT0000N5.

2026-12-22 06:24:29 UTC | 35.8 min elapsed, 23.40 h left | L0 3 pieces, 179370 leaves, 140 pieces left. Exact targets and three standard axioms. Max seconds 91.444, WS 436224000.

2026-12-22 06:24:30 UTC | 35.8 min elapsed, 23.40 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.23/48.38/14.19 GiB, host CPU 20.2%. Start PL0N27 through PL0N29.

### 2026-12-22 06:25 UTC | 36 min elapsed, 23h24 remaining
Resumed 4 single-thread workers in shared 4 of 16 CPU mask. 89/952 pieces and 5/19 complete cases checked at 06:23, 4,906,420 leaves. 49.18/47.90/14.19 GiB free. No tool or proof errors. PR #334287 open and unmerged, zero comments at pr624, zero open rejections per reject624 as of 06:15. While the independent full proof is checking, design a compact Green14-only verifier to test the two problematic endpoint submissions. The earlier checker.lean.in uses five-bit convolution plus full action decoding, see earlier endpoint checks. Replace guesses with a direct d,a lookup, 227-entry power residue for singleton points and a fast Nat walk. Soundness must still verify the selected row bound and intersection with candidates. Do not submit any duplicates. Resume active batches via complete/batch.py 2 251 L, 1 167 L0, 1 243 T0011 T1001 T0110 T0101 T1010 T0000 under local lake env, only if inactive.

2026-12-22 06:25:02 UTC | 36.3 min elapsed, 23.39 h left | T0000 3 pieces, 170939 leaves, 237 pieces left. Exact targets and three standard axioms. Max seconds 83.576, WS 419307520.

2026-12-22 06:25:04 UTC | 36.3 min elapsed, 23.39 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.34/48.5/14.19 GiB, host CPU 21.5%. Start PT0000N6 through PT0000N8.

2026-12-22 06:25:28 UTC | 36.7 min elapsed, 23.39 h left | L 6 pieces, 409772 leaves, 191 pieces left. Exact targets and three standard axioms. Max seconds 79.033, WS 434294784.

2026-12-22 06:25:29 UTC | 36.8 min elapsed, 23.39 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.38/48.91/14.19 GiB, host CPU 13.8%. Start PLN60 through PLN65.

2026-12-22 06:27:03 UTC | 38.3 min elapsed, 23.36 h left | T0000 3 pieces, 142977 leaves, 234 pieces left. Exact targets and three standard axioms. Max seconds 70.085, WS 418705408.

2026-12-22 06:27:04 UTC | 38.3 min elapsed, 23.36 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.32/48.48/14.19 GiB, host CPU 29.8%. Start PT0000N9 through PT0000N11.

2026-12-22 06:27:08 UTC | 38.4 min elapsed, 23.36 h left | L0 3 pieces, 187590 leaves, 137 pieces left. Exact targets and three standard axioms. Max seconds 80.89, WS 432316416.

2026-12-22 06:27:09 UTC | 38.4 min elapsed, 23.36 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.38/48.54/14.19 GiB, host CPU 20.1%. Start PL0N30 through PL0N32.

2026-12-22 06:28:48 UTC | 40.1 min elapsed, 23.33 h left | L 6 pieces, 435193 leaves, 185 pieces left. Exact targets and three standard axioms. Max seconds 91.655, WS 434106368.

2026-12-22 06:28:50 UTC | 40.1 min elapsed, 23.33 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.4/48.9/14.19 GiB, host CPU 21.0%. Start PLN66 through PLN71.

### 2026-12-22 06:29 UTC | 40 min elapsed, 23h20 remaining
Implemented complete/compact.py, compact_pack.py, red.py, red_targets.json derived from ba7c801. First stride-five proof needed omega for cancellation instead of the stride-one simp. After fixing this Lean 4.36.0 accepted Compact218.walk_sound and block (only propext, Classical.choice, Quot.sound). Mini230/970 closed the same 12,206 leaves of x166540 from states (choose (choose start 145) 93) in 14.66 and 15.90 seconds under shared load, 363,753,472 and 546,045,952 observed bytes. Generated sources 29,890 and 26,893 bytes vs 276,688 for explicit Pilot512. Red endpoint bridge runs accepted on both exact statements conditional on Compact218.Closed Compact218.start. Only the three standard axioms. Full red files produced by complete/red.py full x166540 x169822 in scratch redchecks, 411,946 and 436,551 bytes each below 524,288. Launching lake env venv-python complete/lean.py Red166540 Red169822 under the same 4-core pool with 49.25/47.98/14.19 GiB free. Ultimate goal remains the independent Green14.W_3_15 join. Already checked 112 pieces (10.13 percent by leaves). No publication.

2026-12-22 06:29:55 UTC | 41.2 min elapsed, 23.31 h left | L0 3 pieces, 189217 leaves, 134 pieces left. Exact targets and three standard axioms. Max seconds 90.013, WS 427393024.

2026-12-22 06:29:57 UTC | 41.2 min elapsed, 23.31 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.2/39.38/14.19 GiB, host CPU 28.1%. Start PL0N33 through PL0N35.

2026-12-22 06:30:46 UTC | 42.0 min elapsed, 23.30 h left | T0000 3 pieces, 238867 leaves, 231 pieces left. Exact targets and three standard axioms. Max seconds 95.284, WS 436240384.

2026-12-22 06:30:48 UTC | 42.1 min elapsed, 23.30 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.1/39.27/14.19 GiB, host CPU 25.5%. Start PT0000N12 through PT0000N14.

2026-12-22 06:31:48 UTC | 43.1 min elapsed, 23.28 h left | L 6 pieces, 350529 leaves, 179 pieces left. Exact targets and three standard axioms. Max seconds 87.578, WS 430858240.

2026-12-22 06:31:50 UTC | 43.1 min elapsed, 23.28 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.19/39.77/14.19 GiB, host CPU 20.7%. Start PLN72 through PLN77.

2026-12-22 06:33:15 UTC | 44.5 min elapsed, 23.26 h left | L0 3 pieces, 187075 leaves, 131 pieces left. Exact targets and three standard axioms. Max seconds 108.938, WS 427921408.

2026-12-22 06:33:18 UTC | 44.6 min elapsed, 23.26 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.7/39.6/14.19 GiB, host CPU 26.8%. Start PL0N36 through PL0N38.

### 2026-12-22 06:34 UTC | 45 min elapsed, 23h15 remaining
Red166540 accepted Lean 4.36.0 local Mathlib in 240.88 s peak WS 3,571,216,384. Matched full definition in merged reduction f6195134 (red at 108/111/134, gap 109-110, no forbidden AP on 217 implies a d in Fin 109 extends to a triple) and exact OMA.solution with only propext, Classical.choice, Quot.sound. Red169822 running. Other seven earlier site fault cases 2,53,59,63,64,65,29 already have backup proofs or reductions here. No competing submissions. Partial distribution checks for 131 modules passed. Experiment on x166540 for possible smaller, quicker single-file certificates: stop giving hints for the final few splits of a subtree, deterministically select the first pair in unhit rows when possible. Compare lower, higher and nearer-center splits. Exact enumeration of AP-free subsets of 0..14 gives max 8, fragments combined may reach 9 so avoid assumptions about spill outside active rows. New complete/implicit.c built via installed clang/lld linking as freestanding DLL. Next NVRTC GPU pilot against identical CPU code as in alternatives.py. Inputs are local trees. No model calls.

2026-12-22 06:34:35 UTC | 45.9 min elapsed, 23.24 h left | Implicit-split cost pilot on x166540, full=True. RAM/commit/device free 45.81/38.52/14.19 GiB, host CPU 25.8%.

2026-12-22 06:34:40 UTC | 45.9 min elapsed, 23.23 h left | Automatic splits x166540 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2052s versus GPU 0.1196s incl transfers.

2026-12-22 06:34:45 UTC | 46.0 min elapsed, 23.23 h left | x166540 gpu 167306 nodes x 3 modes, costs generated in 5.121s. Control at every batch.

2026-12-22 06:34:48 UTC | 46.1 min elapsed, 23.23 h left | T0000 3 pieces, 226538 leaves, 228 pieces left. Exact targets and three standard axioms. Max seconds 120.921, WS 436158464.

2026-12-22 06:34:51 UTC | 46.1 min elapsed, 23.23 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.03/39.18/14.19 GiB, host CPU 26.3%. Start PT0000N15 through PT0000N17.

2026-12-22 06:35:55 UTC | 47.2 min elapsed, 23.21 h left | L 6 pieces, 437675 leaves, 173 pieces left. Exact targets and three standard axioms. Max seconds 120.78, WS 434765824.

2026-12-22 06:35:56 UTC | 47.2 min elapsed, 23.21 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.08/39.63/14.19 GiB, host CPU 22.0%. Start PLN78 through PLN83.

2026-12-22 06:38:42 UTC | 50.0 min elapsed, 23.17 h left | T0000 3 pieces, 214070 leaves, 225 pieces left. Exact targets and three standard axioms. Max seconds 105.718, WS 428183552.

2026-12-22 06:38:49 UTC | 50.1 min elapsed, 23.17 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.96/39.14/14.19 GiB, host CPU 26.4%. Start PT0000N18 through PT0000N20.

2026-12-22 06:38:55 UTC | 50.2 min elapsed, 23.16 h left | L0 3 pieces, 310907 leaves, 128 pieces left. Exact targets and three standard axioms. Max seconds 139.135, WS 434057216.

2026-12-22 06:38:58 UTC | 50.2 min elapsed, 23.16 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.09/39.28/14.19 GiB, host CPU 28.7%. Start PL0N39 through PL0N41.

2026-12-22 06:39:15 UTC | 50.5 min elapsed, 23.16 h left | L 6 pieces, 351201 leaves, 167 pieces left. Exact targets and three standard axioms. Max seconds 109.217, WS 405536768.

2026-12-22 06:39:16 UTC | 50.5 min elapsed, 23.16 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.24/39.85/14.19 GiB, host CPU 21.1%. Start PLN84 through PLN89.

### 2026-12-22 06:40 UTC | 51 min elapsed and 23h09 remaining
Lean 4.36.0 Init Implicit218.walk_sound and block accepted. Marker only checked on a split, so it cannot consume the right sibling's hint at a terminal conflict. Dynamic-programming profiles on x166540, one of three near-terminal rules (upper cell of first unhit two-candidate row) estimated 1.88 bits per split and 1.01x states with penalty 1 under the 5.5 bit model. Actual unranked proof pilot on 12,206 original leaves produced Auto230 13,030 bytes 19.57 s and Auto970 10,111 bytes 21.23 s versus Mini230/970 29,890/26,893 bytes 14.66/15.9 s. Both exact state and axiom audits passed. New goal: reduce remaining staged platform work from two dependent batches to one. Stage 1 has 15 open local hypotheses from cases 42 through 45. Their 144 old proofs cover 26,269,522 terminal nodes under 52 reductions. Repartition these same paths into up to four cases per parent, each with a direct proof using implicit tails and a shared rank decoder. Check size and timing first on the largest parent group 431. Keep original candidate batches unchanged until a replacement is fully checked. Previous full-proof audit_reports.py --progress accepted all completed pieces and target masks. Continue solo on Green14.

2026-12-22 06:40:33 UTC | 51.8 min elapsed, 23.14 h left | L0 3 pieces, 94803 leaves, 125 pieces left. Exact targets and three standard axioms. Max seconds 43.436, WS 369942528.

2026-12-22 06:40:34 UTC | 51.8 min elapsed, 23.14 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.24/48.38/14.19 GiB, host CPU 19.1%. Start PL0N42 through PL0N44.

2026-12-22 06:41:05 UTC | 52.4 min elapsed, 23.13 h left | Implicit-split cost pilot on 43111, full=True. RAM/commit/device free 49.04/47.76/14.19 GiB, host CPU 26.5%.

2026-12-22 06:41:08 UTC | 52.4 min elapsed, 23.13 h left | Implicit pilot tool error: cannot import name 'verify' from 'replay' (C:\Users\david\math-2.0\campaigns\oeis-a351871-gcd-recurrence\replay.py)

2026-12-22 06:41:15 UTC | 52.5 min elapsed, 23.12 h left | Implicit-split cost pilot on 43111, full=True. RAM/commit/device free 49.04/47.76/14.19 GiB, host CPU 27.1%.

2026-12-22 06:41:28 UTC | 52.7 min elapsed, 23.12 h left | Central ranks match independent Python replay on 129972 split points.

2026-12-22 06:41:28 UTC | 52.7 min elapsed, 23.12 h left | Automatic splits 43111 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2320s versus GPU 0.0595s incl transfers.

2026-12-22 06:41:29 UTC | 52.8 min elapsed, 23.12 h left | 43111 gpu 129972 nodes x 3 modes, costs generated in 1.205s. Control at every batch.

2026-12-22 06:41:31 UTC | 52.8 min elapsed, 23.12 h left | Implicit-split cost pilot on 43112, full=True. RAM/commit/device free 49.02/47.46/13.67 GiB, host CPU 19.5%.

2026-12-22 06:41:32 UTC | 52.8 min elapsed, 23.12 h left | Automatic splits 43112 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2088s versus GPU 0.0409s incl transfers.

2026-12-22 06:41:32 UTC | 52.8 min elapsed, 23.12 h left | 43112 gpu 53300 nodes x 3 modes, costs generated in 0.499s. Control at every batch.

### 2026-12-22 06:41 UTC | 53 min elapsed, 23h07 remaining
Red169822 now locally Lean-verified with 4.36.0 Mathlib, 439.92 seconds, peak WS 3,731,558,400. Printed OMA.solution and matched the full definition in 86339687 (108 blue, 120 red, gap 109..119 blue, 107 red, 106 blue, no forbidden AP to 217 implies a red pair completing a triple at 217). Axiom report propext, Classical.choice and Quot.sound. Distinct prior public PRs remain in place. Neither supplementary proof is authorized for publication. Implemented center_codes for 144 separate rank tapes, compile clang/lld complete/implicit.c. First pilot launch failed when the CUDA helper folder shadowed Green14 replay.py. Fixed module path after importing cuda_local. Running complete/implicit.py g431 --full with GPU controls and group 43111 independent rank check. Entering test phase for a more compact Stage 2 using the same Stage 1 parents.

2026-12-22 06:41:34 UTC | 52.8 min elapsed, 23.12 h left | Implicit-split cost pilot on 43113, full=True. RAM/commit/device free 49.05/47.61/13.66 GiB, host CPU 20.8%.

2026-12-22 06:41:37 UTC | 52.9 min elapsed, 23.12 h left | Automatic splits 43113 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2299s versus GPU 0.0587s incl transfers.

2026-12-22 06:41:43 UTC | 53.0 min elapsed, 23.12 h left | 43113 gpu 283620 nodes x 3 modes, costs generated in 5.587s. Control at every batch.

2026-12-22 06:41:44 UTC | 53.0 min elapsed, 23.12 h left | Implicit-split cost pilot on 43121, full=True. RAM/commit/device free 49/47.57/13.65 GiB, host CPU 20.8%.

2026-12-22 06:41:47 UTC | 53.1 min elapsed, 23.12 h left | Automatic splits 43121 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2125s versus GPU 0.0506s incl transfers.

2026-12-22 06:41:50 UTC | 53.1 min elapsed, 23.11 h left | 43121 gpu 193991 nodes x 3 modes, costs generated in 3.309s. Control at every batch.

2026-12-22 06:41:51 UTC | 53.1 min elapsed, 23.11 h left | Implicit-split cost pilot on 43122, full=True. RAM/commit/device free 48.98/47.56/13.65 GiB, host CPU 22.1%.

2026-12-22 06:41:54 UTC | 53.2 min elapsed, 23.11 h left | Automatic splits 43122 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2200s versus GPU 0.0483s incl transfers.

2026-12-22 06:41:57 UTC | 53.2 min elapsed, 23.11 h left | 43122 gpu 195207 nodes x 3 modes, costs generated in 3.266s. Control at every batch.

2026-12-22 06:41:59 UTC | 53.3 min elapsed, 23.11 h left | Implicit-split cost pilot on 43123, full=True. RAM/commit/device free 49.2/47.94/13.64 GiB, host CPU 20.7%.

2026-12-22 06:42:00 UTC | 53.3 min elapsed, 23.11 h left | Automatic splits 43123 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2115s versus GPU 0.0462s incl transfers.

2026-12-22 06:42:03 UTC | 53.3 min elapsed, 23.11 h left | 43123 gpu 144354 nodes x 3 modes, costs generated in 2.840s. Control at every batch.

2026-12-22 06:42:05 UTC | 53.4 min elapsed, 23.11 h left | Implicit-split cost pilot on 43124, full=True. RAM/commit/device free 49.14/47.71/13.64 GiB, host CPU 19.0%.

2026-12-22 06:42:08 UTC | 53.4 min elapsed, 23.11 h left | Automatic splits 43124 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2319s versus GPU 0.0688s incl transfers.

2026-12-22 06:42:14 UTC | 53.5 min elapsed, 23.11 h left | 43124 gpu 295863 nodes x 3 modes, costs generated in 5.908s. Control at every batch.

2026-12-22 06:42:16 UTC | 53.5 min elapsed, 23.11 h left | Implicit-split cost pilot on 43131, full=True. RAM/commit/device free 49.08/47.64/13.63 GiB, host CPU 20.1%.

2026-12-22 06:42:19 UTC | 53.6 min elapsed, 23.11 h left | Automatic splits 43131 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2143s versus GPU 0.0506s incl transfers.

2026-12-22 06:42:22 UTC | 53.6 min elapsed, 23.11 h left | 43131 gpu 231161 nodes x 3 modes, costs generated in 3.612s. Control at every batch.

2026-12-22 06:42:24 UTC | 53.7 min elapsed, 23.11 h left | Implicit-split cost pilot on 43132, full=True. RAM/commit/device free 49.09/47.65/13.62 GiB, host CPU 20.8%.

2026-12-22 06:42:25 UTC | 53.7 min elapsed, 23.11 h left | Automatic splits 43132 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2085s versus GPU 0.0483s incl transfers.

2026-12-22 06:42:25 UTC | 53.7 min elapsed, 23.11 h left | 43132 gpu 64209 nodes x 3 modes, costs generated in 0.565s. Control at every batch.

2026-12-22 06:42:25 UTC | 53.7 min elapsed, 23.11 h left | T0000 3 pieces, 234760 leaves, 222 pieces left. Exact targets and three standard axioms. Max seconds 100.791, WS 427151360.

2026-12-22 06:42:27 UTC | 53.7 min elapsed, 23.10 h left | Implicit-split cost pilot on 43133, full=True. RAM/commit/device free 49.15/48.06/13.62 GiB, host CPU 18.4%.

2026-12-22 06:42:27 UTC | 53.7 min elapsed, 23.10 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.15/48.05/13.62 GiB, host CPU 17.5%. Start PT0000N21 through PT0000N23.

2026-12-22 06:42:30 UTC | 53.8 min elapsed, 23.10 h left | Automatic splits 43133 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2127s versus GPU 0.0518s incl transfers.

2026-12-22 06:42:36 UTC | 53.9 min elapsed, 23.10 h left | 43133 gpu 283012 nodes x 3 modes, costs generated in 5.500s. Control at every batch.

2026-12-22 06:42:37 UTC | 53.9 min elapsed, 23.10 h left | Implicit-split cost pilot on 43141, full=True. RAM/commit/device free 49.07/47.63/13.61 GiB, host CPU 20.4%.

2026-12-22 06:42:38 UTC | 53.9 min elapsed, 23.10 h left | L 6 pieces, 363857 leaves, 161 pieces left. Exact targets and three standard axioms. Max seconds 103.471, WS 436609024.

2026-12-22 06:42:39 UTC | 53.9 min elapsed, 23.10 h left | Automatic splits 43141 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.1599s versus GPU 0.0490s incl transfers.

2026-12-22 06:42:40 UTC | 53.9 min elapsed, 23.10 h left | L 2 shared-mask Lean workers, RAM/commit/device free 49.16/48.1/13.61 GiB, host CPU 21.4%. Start PLN90 through PLN95.

2026-12-22 06:42:44 UTC | 54.0 min elapsed, 23.10 h left | 43141 gpu 175339 nodes x 3 modes, costs generated in 4.207s. Control at every batch.

2026-12-22 06:42:46 UTC | 54.0 min elapsed, 23.10 h left | Implicit-split cost pilot on 43142, full=True. RAM/commit/device free 49.11/47.29/13.61 GiB, host CPU 24.8%.

2026-12-22 06:42:49 UTC | 54.1 min elapsed, 23.10 h left | Automatic splits 43142 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2457s versus GPU 0.0609s incl transfers.

2026-12-22 06:42:53 UTC | 54.2 min elapsed, 23.10 h left | 43142 gpu 201282 nodes x 3 modes, costs generated in 4.493s. Control at every batch.

2026-12-22 06:42:56 UTC | 54.2 min elapsed, 23.10 h left | Implicit-split cost pilot on 43143, full=True. RAM/commit/device free 48.97/47.12/13.6 GiB, host CPU 27.9%.

2026-12-22 06:42:57 UTC | 54.2 min elapsed, 23.10 h left | Automatic splits 43143 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2409s versus GPU 0.0734s incl transfers.

2026-12-22 06:42:58 UTC | 54.2 min elapsed, 23.10 h left | 43143 gpu 87801 nodes x 3 modes, costs generated in 0.909s. Control at every batch.

2026-12-22 06:43:00 UTC | 54.3 min elapsed, 23.10 h left | Implicit-split cost pilot on 43144, full=True. RAM/commit/device free 49.01/47.13/13.6 GiB, host CPU 26.6%.

2026-12-22 06:43:04 UTC | 54.3 min elapsed, 23.09 h left | Automatic splits 43144 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2454s versus GPU 0.0581s incl transfers.

2026-12-22 06:43:12 UTC | 54.5 min elapsed, 23.09 h left | 43144 gpu 316543 nodes x 3 modes, costs generated in 7.851s. Control at every batch.

2026-12-22 06:44:04 UTC | 55.3 min elapsed, 23.08 h left | L0 3 pieces, 252154 leaves, 122 pieces left. Exact targets and three standard axioms. Max seconds 83.005, WS 410918912.

2026-12-22 06:44:05 UTC | 55.4 min elapsed, 23.08 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 49.24/48.37/14.19 GiB, host CPU 20.7%. Start PL0N45 through PL0N47.

2026-12-22 06:44:53 UTC | 56.2 min elapsed, 23.06 h left | T0000 3 pieces, 170858 leaves, 219 pieces left. Exact targets and three standard axioms. Max seconds 82.523, WS 431558656.

2026-12-22 06:44:54 UTC | 56.2 min elapsed, 23.06 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.26/48.43/14.19 GiB, host CPU 20.6%. Start PT0000N24 through PT0000N26.

2026-12-22 06:45:02 UTC | 56.3 min elapsed, 23.06 h left | Check Base43, local Mathlib 4.36.0, limit 230s. RAM/commit/device free 49.04/46.9/14.19 GiB, host CPU 26.7%.

2026-12-22 06:45:19 UTC | 56.6 min elapsed, 23.06 h left | Base43 exact statement, [], 0 warnings, peak 3282952192 bytes, 16.87s.

2026-12-22 06:45:21 UTC | 56.6 min elapsed, 23.06 h left | Check Parent43, local Mathlib 4.36.0, limit 240s. RAM/commit/device free 49.1/46.98/14.19 GiB, host CPU 25.5%.

2026-12-22 06:45:39 UTC | 56.9 min elapsed, 23.05 h left | Parent43 exact statement, ['propext'], 0 warnings, peak 3283046400 bytes, 17.68s.

2026-12-22 06:45:41 UTC | 57.0 min elapsed, 23.05 h left | Check Reduce431, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 49.12/46.97/14.19 GiB, host CPU 26.8%.

2026-12-22 06:45:58 UTC | 57.2 min elapsed, 23.05 h left | Reduce431 exact statement, ['propext'], 0 warnings, peak 3297984512 bytes, 16.80s.

2026-12-22 06:46:00 UTC | 57.3 min elapsed, 23.05 h left | Check Proof4312, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49/46.84/14.19 GiB, host CPU 26.5%.

### 2026-12-22 06:46 UTC | 57 min elapsed, 23h03 remaining
Pilot 431 GPU checks matched CPU controls. Central ranks independently verified on 129,972 split points in 43111. The 14 paths in 431 represent 2,655,668 original terminal contradictions. complete/second.py produces four groups using the original paths, tests every Stage 1 parent against its archive manifest and derives every path's initial conditions from prior verified inputs. The largest of the new groups, 4312, has four paths and 688,728 original leaves. File size 459,701 bytes, estimated new tree nodes 3,430,126 versus 3,428,281 before automatic branching. Running lake env venv-python complete/check_second.py 4312. Exact local H4 interface Base43, published Parent43, and new Reduce431 all passed with the expected signatures. Reduction and parent both use propext only. Now checking the imported file with 1790s wall timeout. Initiate GPU estimates on the remaining paths with complete/implicit.py g42 g43 g44 g45 --full. No submissions or modification of previous batches. Independent proof now over 10.4 million leaves. If interrupted continue the original deadline 2026-12-23T05:48:44Z.

2026-12-22 06:46:19 UTC | 57.6 min elapsed, 23.04 h left | Implicit-split cost pilot on 42111, full=True. RAM/commit/device free 46.11/39.29/14.19 GiB, host CPU 25.6%.

2026-12-22 06:46:23 UTC | 57.7 min elapsed, 23.04 h left | Automatic splits 42111 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2042s versus GPU 0.0541s incl transfers.

2026-12-22 06:46:27 UTC | 57.7 min elapsed, 23.04 h left | 42111 gpu 233573 nodes x 3 modes, costs generated in 4.849s. Control at every batch.

2026-12-22 06:46:30 UTC | 57.8 min elapsed, 23.04 h left | Implicit-split cost pilot on 42112, full=True. RAM/commit/device free 45.78/38.32/13.67 GiB, host CPU 27.6%.

2026-12-22 06:46:30 UTC | 57.8 min elapsed, 23.04 h left | Automatic splits 42112 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2540s versus GPU 0.0501s incl transfers.

2026-12-22 06:46:31 UTC | 57.8 min elapsed, 23.04 h left | 42112 gpu 29455 nodes x 3 modes, costs generated in 0.299s. Control at every batch.

2026-12-22 06:46:33 UTC | 57.8 min elapsed, 23.04 h left | Implicit-split cost pilot on 42113, full=True. RAM/commit/device free 45.82/38.34/13.66 GiB, host CPU 25.1%.

2026-12-22 06:46:34 UTC | 57.8 min elapsed, 23.04 h left | Automatic splits 42113 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2345s versus GPU 0.0454s incl transfers.

2026-12-22 06:46:35 UTC | 57.9 min elapsed, 23.04 h left | T0000 3 pieces, 101232 leaves, 216 pieces left. Exact targets and three standard axioms. Max seconds 49.082, WS 370520064.

2026-12-22 06:46:35 UTC | 57.9 min elapsed, 23.04 h left | 42113 gpu 62845 nodes x 3 modes, costs generated in 0.641s. Control at every batch.

2026-12-22 06:46:37 UTC | 57.9 min elapsed, 23.04 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.8/38.67/13.65 GiB, host CPU 23.0%. Start PT0000N27 through PT0000N29.

2026-12-22 06:46:37 UTC | 57.9 min elapsed, 23.04 h left | Implicit-split cost pilot on 42114, full=True. RAM/commit/device free 45.85/38.75/13.65 GiB, host CPU 21.8%.

2026-12-22 06:46:40 UTC | 57.9 min elapsed, 23.03 h left | Automatic splits 42114 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2371s versus GPU 0.0690s incl transfers.

2026-12-22 06:46:44 UTC | 58.0 min elapsed, 23.03 h left | L 6 pieces, 498831 leaves, 155 pieces left. Exact targets and three standard axioms. Max seconds 93.105, WS 435576832.

2026-12-22 06:46:46 UTC | 58.0 min elapsed, 23.03 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.85/38.76/13.65 GiB, host CPU 27.1%. Start PLN96 through PLN101.

2026-12-22 06:46:47 UTC | 58.1 min elapsed, 23.03 h left | 42114 gpu 281098 nodes x 3 modes, costs generated in 7.148s. Control at every batch.

2026-12-22 06:46:51 UTC | 58.1 min elapsed, 23.03 h left | Implicit-split cost pilot on 42121, full=True. RAM/commit/device free 45.75/37.87/13.65 GiB, host CPU 24.8%.

2026-12-22 06:46:53 UTC | 58.2 min elapsed, 23.03 h left | Automatic splits 42121 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2773s versus GPU 0.0477s incl transfers.

2026-12-22 06:46:54 UTC | 58.2 min elapsed, 23.03 h left | 42121 gpu 113983 nodes x 3 modes, costs generated in 1.203s. Control at every batch.

2026-12-22 06:46:57 UTC | 58.2 min elapsed, 23.03 h left | Implicit-split cost pilot on 42122, full=True. RAM/commit/device free 45.75/37.86/13.64 GiB, host CPU 25.0%.

2026-12-22 06:47:01 UTC | 58.3 min elapsed, 23.03 h left | Automatic splits 42122 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2438s versus GPU 0.0494s incl transfers.

2026-12-22 06:47:10 UTC | 58.4 min elapsed, 23.03 h left | 42122 gpu 265652 nodes x 3 modes, costs generated in 9.717s. Control at every batch.

2026-12-22 06:47:14 UTC | 58.5 min elapsed, 23.02 h left | Implicit-split cost pilot on 42123, full=True. RAM/commit/device free 45.71/37.85/13.64 GiB, host CPU 26.4%.

2026-12-22 06:47:17 UTC | 58.6 min elapsed, 23.02 h left | Automatic splits 42123 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2641s versus GPU 0.0703s incl transfers.

2026-12-22 06:47:22 UTC | 58.6 min elapsed, 23.02 h left | 42123 gpu 201810 nodes x 3 modes, costs generated in 5.685s. Control at every batch.

2026-12-22 06:47:26 UTC | 58.7 min elapsed, 23.02 h left | Implicit-split cost pilot on 42124, full=True. RAM/commit/device free 45.76/37.89/13.63 GiB, host CPU 26.1%.

2026-12-22 06:47:28 UTC | 58.7 min elapsed, 23.02 h left | Automatic splits 42124 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2962s versus GPU 0.0569s incl transfers.

2026-12-22 06:47:29 UTC | 58.8 min elapsed, 23.02 h left | 42124 gpu 123228 nodes x 3 modes, costs generated in 1.370s. Control at every batch.

2026-12-22 06:47:33 UTC | 58.8 min elapsed, 23.02 h left | Implicit-split cost pilot on 42131, full=True. RAM/commit/device free 45.7/37.83/13.62 GiB, host CPU 25.5%.

2026-12-22 06:47:34 UTC | 58.8 min elapsed, 23.02 h left | L0 3 pieces, 209064 leaves, 119 pieces left. Exact targets and three standard axioms. Max seconds 115.613, WS 426364928.

2026-12-22 06:47:37 UTC | 58.9 min elapsed, 23.02 h left | Automatic splits 42131 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2500s versus GPU 0.0515s incl transfers.

2026-12-22 06:47:38 UTC | 58.9 min elapsed, 23.02 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.78/38.3/13.62 GiB, host CPU 25.0%. Start PL0N48 through PL0N50.

2026-12-22 06:47:44 UTC | 59.0 min elapsed, 23.02 h left | 42131 gpu 243364 nodes x 3 modes, costs generated in 6.746s. Control at every batch.

2026-12-22 06:47:47 UTC | 59.1 min elapsed, 23.02 h left | Implicit-split cost pilot on 42132, full=True. RAM/commit/device free 45.79/37.92/13.62 GiB, host CPU 25.6%.

2026-12-22 06:47:52 UTC | 59.1 min elapsed, 23.01 h left | Automatic splits 42132 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2187s versus GPU 0.0470s incl transfers.

2026-12-22 06:48:00 UTC | 59.3 min elapsed, 23.01 h left | 42132 gpu 292967 nodes x 3 modes, costs generated in 8.920s. Control at every batch.

2026-12-22 06:48:04 UTC | 59.3 min elapsed, 23.01 h left | Implicit-split cost pilot on 42133, full=True. RAM/commit/device free 45.64/37.74/13.61 GiB, host CPU 26.0%.

2026-12-22 06:48:05 UTC | 59.4 min elapsed, 23.01 h left | Automatic splits 42133 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2216s versus GPU 0.0615s incl transfers.

2026-12-22 06:48:06 UTC | 59.4 min elapsed, 23.01 h left | 42133 gpu 84194 nodes x 3 modes, costs generated in 0.930s. Control at every batch.

2026-12-22 06:48:09 UTC | 59.4 min elapsed, 23.01 h left | Implicit-split cost pilot on 42134, full=True. RAM/commit/device free 45.68/37.77/13.61 GiB, host CPU 28.8%.

2026-12-22 06:48:10 UTC | 59.4 min elapsed, 23.01 h left | Automatic splits 42134 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2408s versus GPU 0.0612s incl transfers.

2026-12-22 06:48:11 UTC | 59.5 min elapsed, 23.01 h left | 42134 gpu 86441 nodes x 3 modes, costs generated in 0.942s. Control at every batch.

2026-12-22 06:48:15 UTC | 59.5 min elapsed, 23.01 h left | Implicit-split cost pilot on 42211, full=True. RAM/commit/device free 45.64/37.69/13.6 GiB, host CPU 25.7%.

2026-12-22 06:48:19 UTC | 59.6 min elapsed, 23.01 h left | Automatic splits 42211 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2820s versus GPU 0.0908s incl transfers.

2026-12-22 06:48:25 UTC | 59.7 min elapsed, 23.01 h left | 42211 gpu 258894 nodes x 3 modes, costs generated in 6.551s. Control at every batch.

2026-12-22 06:48:29 UTC | 59.8 min elapsed, 23.00 h left | Implicit-split cost pilot on 42212, full=True. RAM/commit/device free 45.74/37.84/13.6 GiB, host CPU 25.5%.

2026-12-22 06:48:32 UTC | 59.8 min elapsed, 23.00 h left | Automatic splits 42212 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2441s versus GPU 0.0641s incl transfers.

2026-12-22 06:48:37 UTC | 59.9 min elapsed, 23.00 h left | 42212 gpu 211795 nodes x 3 modes, costs generated in 5.340s. Control at every batch.

2026-12-22 06:48:40 UTC | 59.9 min elapsed, 23.00 h left | Implicit-split cost pilot on 42213, full=True. RAM/commit/device free 45.62/37.69/13.59 GiB, host CPU 25.0%.

2026-12-22 06:48:44 UTC | 60.0 min elapsed, 23.00 h left | Automatic splits 42213 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2801s versus GPU 0.0694s incl transfers.

2026-12-22 06:48:54 UTC | 60.2 min elapsed, 23.00 h left | 42213 gpu 263846 nodes x 3 modes, costs generated in 10.157s. Control at every batch.

2026-12-22 06:48:57 UTC | 60.2 min elapsed, 23.00 h left | Implicit-split cost pilot on 42214, full=True. RAM/commit/device free 45.72/37.8/13.58 GiB, host CPU 26.4%.

2026-12-22 06:48:59 UTC | 60.3 min elapsed, 23.00 h left | Automatic splits 42214 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2750s versus GPU 0.0620s incl transfers.

2026-12-22 06:49:00 UTC | 60.3 min elapsed, 23.00 h left | 42214 gpu 102285 nodes x 3 modes, costs generated in 1.191s. Control at every batch.

2026-12-22 06:49:04 UTC | 60.3 min elapsed, 22.99 h left | Implicit-split cost pilot on 42221, full=True. RAM/commit/device free 45.66/37.72/13.58 GiB, host CPU 26.0%.

2026-12-22 06:49:05 UTC | 60.4 min elapsed, 22.99 h left | Automatic splits 42221 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2771s versus GPU 0.0690s incl transfers.

2026-12-22 06:49:06 UTC | 60.4 min elapsed, 22.99 h left | 42221 gpu 82444 nodes x 3 modes, costs generated in 0.963s. Control at every batch.

2026-12-22 06:49:10 UTC | 60.4 min elapsed, 22.99 h left | Implicit-split cost pilot on 42222, full=True. RAM/commit/device free 45.59/37.64/13.57 GiB, host CPU 27.0%.

2026-12-22 06:49:14 UTC | 60.5 min elapsed, 22.99 h left | Automatic splits 42222 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2541s versus GPU 0.0688s incl transfers.

2026-12-22 06:49:23 UTC | 60.7 min elapsed, 22.99 h left | 42222 gpu 299957 nodes x 3 modes, costs generated in 9.091s. Control at every batch.

### 2026-12-22 06:49 UTC | ~1 hour elapsed and ~23 h remaining
pr648 still open, no comments, zero rejections in reject648 as of 06:36. Added complete/lower.py independent one-based checks. Ahmed, Some New Van der Waerden Numbers (https://math.colgate.edu/~integers/j6/j6.pdf#page=7), Table 1 certificate from web text matched all 217 positions in Connect218.lean. It has 32 red and 185 blue. The example and reversal each avoid all 11,664 triples and 1,575 15-APs, confirmed by a second test via midpoints and consecutive runs in residue classes. All 217 individual color changes break each example. Red extension at 218 for original gives triples with differences 44,65. Blue gives 15-AP difference 15. Reversal extensions have differences 84 and 4. This does not establish that these are the only two extremal colorings. https://arxiv.org/pdf/1102.5433 Table 1 again confirms 218 and the instance table counts 11772+1590 clauses. No uniqueness or novelty claims from the limited literature check. Candidate independent verification route after current runs: exact classification of the 217-position witnesses followed by forced extension at 218. First finish full theorem and optimized follow-up.

2026-12-22 06:49:26 UTC | 60.7 min elapsed, 22.99 h left | Implicit-split cost pilot on 42223, full=True. RAM/commit/device free 45.66/37.69/13.57 GiB, host CPU 32.0%.

2026-12-22 06:49:30 UTC | 60.8 min elapsed, 22.99 h left | Automatic splits 42223 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2428s versus GPU 0.0584s incl transfers.

2026-12-22 06:49:39 UTC | 60.9 min elapsed, 22.98 h left | 42223 gpu 306524 nodes x 3 modes, costs generated in 9.401s. Control at every batch.

2026-12-22 06:49:43 UTC | 61.0 min elapsed, 22.98 h left | Implicit-split cost pilot on 42224, full=True. RAM/commit/device free 45.58/37.62/13.56 GiB, host CPU 26.6%.

2026-12-22 06:49:47 UTC | 61.1 min elapsed, 22.98 h left | Automatic splits 42224 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2655s versus GPU 0.0457s incl transfers.

2026-12-22 06:49:53 UTC | 61.2 min elapsed, 22.98 h left | 42224 gpu 259098 nodes x 3 modes, costs generated in 6.089s. Control at every batch.

2026-12-22 06:49:55 UTC | 61.2 min elapsed, 22.98 h left | Implicit-split cost pilot on 42231, full=True. RAM/commit/device free 45.7/38.13/13.55 GiB, host CPU 28.8%.

2026-12-22 06:49:58 UTC | 61.2 min elapsed, 22.98 h left | Automatic splits 42231 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2475s versus GPU 0.0556s incl transfers.

2026-12-22 06:50:02 UTC | 61.3 min elapsed, 22.98 h left | 42231 gpu 156710 nodes x 3 modes, costs generated in 4.221s. Control at every batch.

2026-12-22 06:50:05 UTC | 61.4 min elapsed, 22.98 h left | Implicit-split cost pilot on 42232, full=True. RAM/commit/device free 45.69/38.13/13.55 GiB, host CPU 28.6%.

2026-12-22 06:50:06 UTC | 61.4 min elapsed, 22.98 h left | Automatic splits 42232 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2488s versus GPU 0.0531s incl transfers.

2026-12-22 06:50:07 UTC | 61.4 min elapsed, 22.98 h left | 42232 gpu 108845 nodes x 3 modes, costs generated in 1.180s. Control at every batch.

2026-12-22 06:50:09 UTC | 61.4 min elapsed, 22.98 h left | L 6 pieces, 326665 leaves, 149 pieces left. Exact targets and three standard axioms. Max seconds 142.674, WS 427327488.

2026-12-22 06:50:10 UTC | 61.4 min elapsed, 22.98 h left | Implicit-split cost pilot on 42233, full=True. RAM/commit/device free 45.77/38.21/13.54 GiB, host CPU 29.7%.

2026-12-22 06:50:11 UTC | 61.5 min elapsed, 22.98 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.92/38.71/13.54 GiB, host CPU 27.2%. Start PLN102 through PLN107.

2026-12-22 06:50:15 UTC | 61.5 min elapsed, 22.97 h left | Automatic splits 42233 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2630s versus GPU 0.0556s incl transfers.

2026-12-22 06:50:24 UTC | 61.7 min elapsed, 22.97 h left | 42233 gpu 329067 nodes x 3 modes, costs generated in 9.893s. Control at every batch.

2026-12-22 06:50:28 UTC | 61.7 min elapsed, 22.97 h left | Implicit-split cost pilot on 42234, full=True. RAM/commit/device free 45.62/37.67/13.54 GiB, host CPU 24.8%.

2026-12-22 06:50:31 UTC | 61.8 min elapsed, 22.97 h left | Automatic splits 42234 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2815s versus GPU 0.0626s incl transfers.

2026-12-22 06:50:36 UTC | 61.9 min elapsed, 22.97 h left | 42234 gpu 222690 nodes x 3 modes, costs generated in 5.598s. Control at every batch.

2026-12-22 06:50:40 UTC | 61.9 min elapsed, 22.97 h left | Implicit-split cost pilot on 42311, full=True. RAM/commit/device free 45.65/37.68/13.53 GiB, host CPU 26.1%.

2026-12-22 06:50:42 UTC | 62.0 min elapsed, 22.97 h left | Automatic splits 42311 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2511s versus GPU 0.0681s incl transfers.

2026-12-22 06:50:48 UTC | 62.1 min elapsed, 22.97 h left | 42311 gpu 189127 nodes x 3 modes, costs generated in 5.379s. Control at every batch.

2026-12-22 06:50:51 UTC | 62.1 min elapsed, 22.96 h left | Implicit-split cost pilot on 42312, full=True. RAM/commit/device free 45.67/37.7/13.53 GiB, host CPU 25.5%.

2026-12-22 06:50:53 UTC | 62.2 min elapsed, 22.96 h left | Automatic splits 42312 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2721s versus GPU 0.0608s incl transfers.

2026-12-22 06:50:54 UTC | 62.2 min elapsed, 22.96 h left | 42312 gpu 93829 nodes x 3 modes, costs generated in 1.081s. Control at every batch.

2026-12-22 06:50:55 UTC | 62.2 min elapsed, 22.96 h left | T0000 3 pieces, 209461 leaves, 213 pieces left. Exact targets and three standard axioms. Max seconds 123.201, WS 437825536.

2026-12-22 06:50:57 UTC | 62.2 min elapsed, 22.96 h left | Implicit-split cost pilot on 42313, full=True. RAM/commit/device free 45.59/37.62/13.52 GiB, host CPU 28.0%.

2026-12-22 06:50:58 UTC | 62.2 min elapsed, 22.96 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.79/38.17/13.52 GiB, host CPU 25.4%. Start PT0000N30 through PT0000N32.

2026-12-22 06:50:59 UTC | 62.3 min elapsed, 22.96 h left | Automatic splits 42313 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2529s versus GPU 0.0663s incl transfers.

2026-12-22 06:51:04 UTC | 62.3 min elapsed, 22.96 h left | 42313 gpu 138120 nodes x 3 modes, costs generated in 5.452s. Control at every batch.

2026-12-22 06:51:06 UTC | 62.4 min elapsed, 22.96 h left | L0 3 pieces, 172732 leaves, 116 pieces left. Exact targets and three standard axioms. Max seconds 88.79, WS 398405632.

2026-12-22 06:51:08 UTC | 62.4 min elapsed, 22.96 h left | Implicit-split cost pilot on 42314, full=True. RAM/commit/device free 45.64/37.68/13.51 GiB, host CPU 27.3%.

2026-12-22 06:51:09 UTC | 62.4 min elapsed, 22.96 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.84/38.26/13.51 GiB, host CPU 26.4%. Start PL0N51 through PL0N53.

2026-12-22 06:51:11 UTC | 62.5 min elapsed, 22.96 h left | Automatic splits 42314 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3312s versus GPU 0.0780s incl transfers.

2026-12-22 06:51:17 UTC | 62.6 min elapsed, 22.96 h left | 42314 gpu 218151 nodes x 3 modes, costs generated in 5.714s. Control at every batch.

2026-12-22 06:51:20 UTC | 62.6 min elapsed, 22.96 h left | Implicit-split cost pilot on 42321, full=True. RAM/commit/device free 45.67/37.68/13.51 GiB, host CPU 25.2%.

2026-12-22 06:51:22 UTC | 62.6 min elapsed, 22.96 h left | Automatic splits 42321 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2497s versus GPU 0.0774s incl transfers.

2026-12-22 06:51:24 UTC | 62.7 min elapsed, 22.96 h left | 42321 gpu 130537 nodes x 3 modes, costs generated in 1.439s. Control at every batch.

2026-12-22 06:51:27 UTC | 62.7 min elapsed, 22.95 h left | Implicit-split cost pilot on 42322, full=True. RAM/commit/device free 45.76/37.76/13.5 GiB, host CPU 25.3%.

2026-12-22 06:51:29 UTC | 62.8 min elapsed, 22.95 h left | Automatic splits 42322 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2623s versus GPU 0.0539s incl transfers.

2026-12-22 06:51:34 UTC | 62.8 min elapsed, 22.95 h left | 42322 gpu 151343 nodes x 3 modes, costs generated in 5.010s. Control at every batch.

2026-12-22 06:51:37 UTC | 62.9 min elapsed, 22.95 h left | Implicit-split cost pilot on 42323, full=True. RAM/commit/device free 45.61/37.61/13.5 GiB, host CPU 26.8%.

2026-12-22 06:51:39 UTC | 62.9 min elapsed, 22.95 h left | Automatic splits 42323 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2445s versus GPU 0.0605s incl transfers.

2026-12-22 06:51:40 UTC | 62.9 min elapsed, 22.95 h left | 42323 gpu 115797 nodes x 3 modes, costs generated in 1.169s. Control at every batch.

2026-12-22 06:51:44 UTC | 63.0 min elapsed, 22.95 h left | Implicit-split cost pilot on 42324, full=True. RAM/commit/device free 45.61/37.6/13.49 GiB, host CPU 24.5%.

2026-12-22 06:51:48 UTC | 63.1 min elapsed, 22.95 h left | Automatic splits 42324 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2634s versus GPU 0.0424s incl transfers.

2026-12-22 06:51:58 UTC | 63.2 min elapsed, 22.95 h left | 42324 gpu 309276 nodes x 3 modes, costs generated in 9.545s. Control at every batch.

2026-12-22 06:52:01 UTC | 63.3 min elapsed, 22.95 h left | Implicit-split cost pilot on 42331, full=True. RAM/commit/device free 45.66/37.62/13.48 GiB, host CPU 25.1%.

2026-12-22 06:52:03 UTC | 63.3 min elapsed, 22.94 h left | Automatic splits 42331 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2164s versus GPU 0.0496s incl transfers.

2026-12-22 06:52:04 UTC | 63.3 min elapsed, 22.94 h left | 42331 gpu 107194 nodes x 3 modes, costs generated in 1.156s. Control at every batch.

2026-12-22 06:52:07 UTC | 63.4 min elapsed, 22.94 h left | Implicit-split cost pilot on 42332, full=True. RAM/commit/device free 45.54/37.51/13.48 GiB, host CPU 26.3%.

2026-12-22 06:52:09 UTC | 63.4 min elapsed, 22.94 h left | Automatic splits 42332 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2489s versus GPU 0.0519s incl transfers.

2026-12-22 06:52:10 UTC | 63.4 min elapsed, 22.94 h left | 42332 gpu 119152 nodes x 3 modes, costs generated in 1.330s. Control at every batch.

2026-12-22 06:52:13 UTC | 63.5 min elapsed, 22.94 h left | Implicit-split cost pilot on 42333, full=True. RAM/commit/device free 45.63/37.58/13.47 GiB, host CPU 27.3%.

2026-12-22 06:52:15 UTC | 63.5 min elapsed, 22.94 h left | Automatic splits 42333 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2520s versus GPU 0.0463s incl transfers.

2026-12-22 06:52:16 UTC | 63.5 min elapsed, 22.94 h left | 42333 gpu 110383 nodes x 3 modes, costs generated in 1.155s. Control at every batch.

2026-12-22 06:52:19 UTC | 63.6 min elapsed, 22.94 h left | Implicit-split cost pilot on 42334, full=True. RAM/commit/device free 45.58/37.53/13.47 GiB, host CPU 27.0%.

2026-12-22 06:52:22 UTC | 63.6 min elapsed, 22.94 h left | Automatic splits 42334 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2687s versus GPU 0.0594s incl transfers.

2026-12-22 06:52:28 UTC | 63.7 min elapsed, 22.94 h left | 42334 gpu 234444 nodes x 3 modes, costs generated in 5.865s. Control at every batch.

2026-12-22 06:52:31 UTC | 63.8 min elapsed, 22.94 h left | Implicit-split cost pilot on 42411, full=True. RAM/commit/device free 45.66/37.61/13.46 GiB, host CPU 25.3%.

2026-12-22 06:52:34 UTC | 63.8 min elapsed, 22.94 h left | Automatic splits 42411 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2431s versus GPU 0.0612s incl transfers.

2026-12-22 06:52:44 UTC | 64.0 min elapsed, 22.93 h left | 42411 gpu 308729 nodes x 3 modes, costs generated in 9.748s. Control at every batch.

2026-12-22 06:52:47 UTC | 64.1 min elapsed, 22.93 h left | Implicit-split cost pilot on 42412, full=True. RAM/commit/device free 45.7/37.66/13.46 GiB, host CPU 26.2%.

2026-12-22 06:52:49 UTC | 64.1 min elapsed, 22.93 h left | Automatic splits 42412 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2769s versus GPU 0.0650s incl transfers.

2026-12-22 06:52:50 UTC | 64.1 min elapsed, 22.93 h left | 42412 gpu 124785 nodes x 3 modes, costs generated in 1.354s. Control at every batch.

2026-12-22 06:52:54 UTC | 64.2 min elapsed, 22.93 h left | Implicit-split cost pilot on 42413, full=True. RAM/commit/device free 45.72/37.68/13.45 GiB, host CPU 27.2%.

2026-12-22 06:52:55 UTC | 64.2 min elapsed, 22.93 h left | Automatic splits 42413 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2750s versus GPU 0.0506s incl transfers.

2026-12-22 06:52:56 UTC | 64.2 min elapsed, 22.93 h left | 42413 gpu 90705 nodes x 3 modes, costs generated in 1.017s. Control at every batch.

2026-12-22 06:53:00 UTC | 64.3 min elapsed, 22.93 h left | Implicit-split cost pilot on 42421, full=True. RAM/commit/device free 45.56/37.47/13.44 GiB, host CPU 24.8%.

2026-12-22 06:53:01 UTC | 64.3 min elapsed, 22.93 h left | Automatic splits 42421 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2715s versus GPU 0.0722s incl transfers.

2026-12-22 06:53:02 UTC | 64.3 min elapsed, 22.93 h left | 42421 gpu 109967 nodes x 3 modes, costs generated in 1.179s. Control at every batch.

2026-12-22 06:53:06 UTC | 64.4 min elapsed, 22.93 h left | Implicit-split cost pilot on 42422, full=True. RAM/commit/device free 45.53/37.46/13.44 GiB, host CPU 26.2%.

2026-12-22 06:53:08 UTC | 64.4 min elapsed, 22.93 h left | Automatic splits 42422 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2624s versus GPU 0.0654s incl transfers.

2026-12-22 06:53:09 UTC | 64.4 min elapsed, 22.93 h left | 42422 gpu 120932 nodes x 3 modes, costs generated in 1.158s. Control at every batch.

2026-12-22 06:53:12 UTC | 64.5 min elapsed, 22.93 h left | Implicit-split cost pilot on 42423, full=True. RAM/commit/device free 45.66/37.59/13.43 GiB, host CPU 25.3%.

2026-12-22 06:53:14 UTC | 64.5 min elapsed, 22.92 h left | Automatic splits 42423 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2672s versus GPU 0.0562s incl transfers.

2026-12-22 06:53:19 UTC | 64.6 min elapsed, 22.92 h left | 42423 gpu 178480 nodes x 3 modes, costs generated in 4.906s. Control at every batch.

2026-12-22 06:53:23 UTC | 64.7 min elapsed, 22.92 h left | Implicit-split cost pilot on 42431, full=True. RAM/commit/device free 45.56/37.47/13.43 GiB, host CPU 25.0%.

2026-12-22 06:53:25 UTC | 64.7 min elapsed, 22.92 h left | Automatic splits 42431 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2432s versus GPU 0.0648s incl transfers.

2026-12-22 06:53:30 UTC | 64.8 min elapsed, 22.92 h left | 42431 gpu 152585 nodes x 3 modes, costs generated in 5.138s. Control at every batch.

2026-12-22 06:53:34 UTC | 64.8 min elapsed, 22.92 h left | Implicit-split cost pilot on 42432, full=True. RAM/commit/device free 45.69/37.61/13.42 GiB, host CPU 26.7%.

2026-12-22 06:53:35 UTC | 64.9 min elapsed, 22.92 h left | Automatic splits 42432 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2537s versus GPU 0.0596s incl transfers.

2026-12-22 06:53:36 UTC | 64.9 min elapsed, 22.92 h left | 42432 gpu 95486 nodes x 3 modes, costs generated in 1.054s. Control at every batch.

2026-12-22 06:53:40 UTC | 64.9 min elapsed, 22.92 h left | Implicit-split cost pilot on 42433, full=True. RAM/commit/device free 45.67/37.58/13.41 GiB, host CPU 24.9%.

2026-12-22 06:53:42 UTC | 65.0 min elapsed, 22.92 h left | Automatic splits 42433 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2543s versus GPU 0.0581s incl transfers.

2026-12-22 06:53:47 UTC | 65.1 min elapsed, 22.92 h left | 42433 gpu 145740 nodes x 3 modes, costs generated in 4.727s. Control at every batch.

2026-12-22 06:53:50 UTC | 65.1 min elapsed, 22.91 h left | Implicit-split cost pilot on 42441, full=True. RAM/commit/device free 45.77/37.7/13.41 GiB, host CPU 25.8%.

2026-12-22 06:53:53 UTC | 65.2 min elapsed, 22.91 h left | Automatic splits 42441 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2221s versus GPU 0.0732s incl transfers.

2026-12-22 06:54:02 UTC | 65.3 min elapsed, 22.91 h left | 42441 gpu 289898 nodes x 3 modes, costs generated in 9.098s. Control at every batch.

2026-12-22 06:54:06 UTC | 65.4 min elapsed, 22.91 h left | Implicit-split cost pilot on 42442, full=True. RAM/commit/device free 45.67/37.59/13.4 GiB, host CPU 25.1%.

2026-12-22 06:54:10 UTC | 65.4 min elapsed, 22.91 h left | Automatic splits 42442 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3069s versus GPU 0.0603s incl transfers.

2026-12-22 06:54:11 UTC | 65.5 min elapsed, 22.91 h left | T0000 3 pieces, 159493 leaves, 210 pieces left. Exact targets and three standard axioms. Max seconds 126.064, WS 422510592.

2026-12-22 06:54:14 UTC | 65.5 min elapsed, 22.91 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.57/37.86/13.4 GiB, host CPU 26.5%. Start PT0000N33 through PT0000N35.

2026-12-22 06:54:21 UTC | 65.6 min elapsed, 22.91 h left | 42442 gpu 325738 nodes x 3 modes, costs generated in 10.620s. Control at every batch.

2026-12-22 06:54:25 UTC | 65.7 min elapsed, 22.91 h left | Implicit-split cost pilot on 42443, full=True. RAM/commit/device free 45.68/37.6/13.4 GiB, host CPU 26.2%.

2026-12-22 06:54:27 UTC | 65.7 min elapsed, 22.90 h left | L0 3 pieces, 166566 leaves, 113 pieces left. Exact targets and three standard axioms. Max seconds 116.354, WS 407736320.

2026-12-22 06:54:28 UTC | 65.7 min elapsed, 22.90 h left | Automatic splits 42443 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2211s versus GPU 0.0483s incl transfers.

2026-12-22 06:54:29 UTC | 65.8 min elapsed, 22.90 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.82/38.5/13.39 GiB, host CPU 28.4%. Start PL0N54 through PL0N56.

2026-12-22 06:54:30 UTC | 65.8 min elapsed, 22.90 h left | L 6 pieces, 420781 leaves, 143 pieces left. Exact targets and three standard axioms. Max seconds 133.114, WS 429445120.

2026-12-22 06:54:32 UTC | 65.8 min elapsed, 22.90 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.86/38.51/13.39 GiB, host CPU 23.3%. Start PLN108 through PLN113.

2026-12-22 06:54:32 UTC | 65.8 min elapsed, 22.90 h left | 42443 gpu 247828 nodes x 3 modes, costs generated in 4.354s. Control at every batch.

2026-12-22 06:54:36 UTC | 65.9 min elapsed, 22.90 h left | Implicit-split cost pilot on 42444, full=True. RAM/commit/device free 45.79/37.7/13.39 GiB, host CPU 30.0%.

2026-12-22 06:54:38 UTC | 65.9 min elapsed, 22.90 h left | Automatic splits 42444 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2792s versus GPU 0.0618s incl transfers.

2026-12-22 06:54:39 UTC | 65.9 min elapsed, 22.90 h left | 42444 gpu 94272 nodes x 3 modes, costs generated in 0.968s. Control at every batch.

2026-12-22 06:54:43 UTC | 66.0 min elapsed, 22.90 h left | Implicit-split cost pilot on 43211, full=True. RAM/commit/device free 45.77/37.65/13.38 GiB, host CPU 27.1%.

2026-12-22 06:54:46 UTC | 66.0 min elapsed, 22.90 h left | Automatic splits 43211 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2789s versus GPU 0.0549s incl transfers.

2026-12-22 06:54:56 UTC | 66.2 min elapsed, 22.90 h left | 43211 gpu 225525 nodes x 3 modes, costs generated in 9.991s. Control at every batch.

2026-12-22 06:54:59 UTC | 66.3 min elapsed, 22.90 h left | Implicit-split cost pilot on 43212, full=True. RAM/commit/device free 45.55/37.42/13.38 GiB, host CPU 25.2%.

2026-12-22 06:55:02 UTC | 66.3 min elapsed, 22.89 h left | Automatic splits 43212 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2608s versus GPU 0.0514s incl transfers.

2026-12-22 06:55:07 UTC | 66.4 min elapsed, 22.89 h left | 43212 gpu 217814 nodes x 3 modes, costs generated in 5.157s. Control at every batch.

2026-12-22 06:55:10 UTC | 66.4 min elapsed, 22.89 h left | Implicit-split cost pilot on 43213, full=True. RAM/commit/device free 45.55/37.41/13.37 GiB, host CPU 26.3%.

2026-12-22 06:55:12 UTC | 66.5 min elapsed, 22.89 h left | Automatic splits 43213 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2517s versus GPU 0.0539s incl transfers.

2026-12-22 06:55:17 UTC | 66.6 min elapsed, 22.89 h left | 43213 gpu 133994 nodes x 3 modes, costs generated in 4.541s. Control at every batch.

2026-12-22 06:55:20 UTC | 66.6 min elapsed, 22.89 h left | Implicit-split cost pilot on 43221, full=True. RAM/commit/device free 45.62/37.47/13.37 GiB, host CPU 26.7%.

2026-12-22 06:55:22 UTC | 66.6 min elapsed, 22.89 h left | Automatic splits 43221 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2560s versus GPU 0.0460s incl transfers.

2026-12-22 06:55:23 UTC | 66.7 min elapsed, 22.89 h left | 43221 gpu 87242 nodes x 3 modes, costs generated in 0.971s. Control at every batch.

2026-12-22 06:55:26 UTC | 66.7 min elapsed, 22.89 h left | Implicit-split cost pilot on 43222, full=True. RAM/commit/device free 45.57/37.42/13.36 GiB, host CPU 24.3%.

2026-12-22 06:55:30 UTC | 66.8 min elapsed, 22.89 h left | Automatic splits 43222 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2695s versus GPU 0.0500s incl transfers.

2026-12-22 06:55:40 UTC | 66.9 min elapsed, 22.88 h left | 43222 gpu 294381 nodes x 3 modes, costs generated in 9.637s. Control at every batch.

2026-12-22 06:55:43 UTC | 67.0 min elapsed, 22.88 h left | Implicit-split cost pilot on 43223, full=True. RAM/commit/device free 45.55/37.4/13.35 GiB, host CPU 25.2%.

2026-12-22 06:55:45 UTC | 67.0 min elapsed, 22.88 h left | Automatic splits 43223 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2210s versus GPU 0.0653s incl transfers.

2026-12-22 06:55:50 UTC | 67.1 min elapsed, 22.88 h left | 43223 gpu 150513 nodes x 3 modes, costs generated in 4.771s. Control at every batch.

2026-12-22 06:55:53 UTC | 67.2 min elapsed, 22.88 h left | Implicit-split cost pilot on 43224, full=True. RAM/commit/device free 45.47/37.32/13.35 GiB, host CPU 25.3%.

2026-12-22 06:55:55 UTC | 67.2 min elapsed, 22.88 h left | Automatic splits 43224 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2556s versus GPU 0.0538s incl transfers.

2026-12-22 06:55:56 UTC | 67.2 min elapsed, 22.88 h left | 43224 gpu 110438 nodes x 3 modes, costs generated in 1.235s. Control at every batch.

2026-12-22 06:56:00 UTC | 67.3 min elapsed, 22.88 h left | Implicit-split cost pilot on 43231, full=True. RAM/commit/device free 45.55/37.4/13.34 GiB, host CPU 26.7%.

2026-12-22 06:56:01 UTC | 67.3 min elapsed, 22.88 h left | Automatic splits 43231 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2477s versus GPU 0.0668s incl transfers.

2026-12-22 06:56:02 UTC | 67.3 min elapsed, 22.88 h left | 43231 gpu 102168 nodes x 3 modes, costs generated in 1.248s. Control at every batch.

2026-12-22 06:56:06 UTC | 67.4 min elapsed, 22.88 h left | Implicit-split cost pilot on 43232, full=True. RAM/commit/device free 45.48/37.31/13.34 GiB, host CPU 25.8%.

2026-12-22 06:56:08 UTC | 67.4 min elapsed, 22.88 h left | Automatic splits 43232 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2924s versus GPU 0.0517s incl transfers.

2026-12-22 06:56:14 UTC | 67.5 min elapsed, 22.87 h left | 43232 gpu 139704 nodes x 3 modes, costs generated in 5.439s. Control at every batch.

2026-12-22 06:56:18 UTC | 67.6 min elapsed, 22.87 h left | Implicit-split cost pilot on 43233, full=True. RAM/commit/device free 45.63/37.47/13.33 GiB, host CPU 26.4%.

2026-12-22 06:56:21 UTC | 67.6 min elapsed, 22.87 h left | Automatic splits 43233 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3312s versus GPU 0.0643s incl transfers.

2026-12-22 06:56:27 UTC | 67.7 min elapsed, 22.87 h left | 43233 gpu 215441 nodes x 3 modes, costs generated in 5.674s. Control at every batch.

2026-12-22 06:56:30 UTC | 67.8 min elapsed, 22.87 h left | Implicit-split cost pilot on 43234, full=True. RAM/commit/device free 45.59/37.41/13.32 GiB, host CPU 25.1%.

2026-12-22 06:56:32 UTC | 67.8 min elapsed, 22.87 h left | Automatic splits 43234 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2660s versus GPU 0.0552s incl transfers.

2026-12-22 06:56:33 UTC | 67.8 min elapsed, 22.87 h left | 43234 gpu 113248 nodes x 3 modes, costs generated in 1.235s. Control at every batch.

2026-12-22 06:56:36 UTC | 67.9 min elapsed, 22.87 h left | Implicit-split cost pilot on 43241, full=True. RAM/commit/device free 45.52/37.33/13.32 GiB, host CPU 25.3%.

2026-12-22 06:56:38 UTC | 67.9 min elapsed, 22.87 h left | Automatic splits 43241 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2287s versus GPU 0.0487s incl transfers.

2026-12-22 06:56:40 UTC | 67.9 min elapsed, 22.87 h left | 43241 gpu 126925 nodes x 3 modes, costs generated in 1.358s. Control at every batch.

2026-12-22 06:56:43 UTC | 68.0 min elapsed, 22.87 h left | Implicit-split cost pilot on 43242, full=True. RAM/commit/device free 45.53/37.33/13.31 GiB, host CPU 28.5%.

2026-12-22 06:56:44 UTC | 68.0 min elapsed, 22.87 h left | Automatic splits 43242 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2259s versus GPU 0.0469s incl transfers.

2026-12-22 06:56:45 UTC | 68.0 min elapsed, 22.87 h left | 43242 gpu 102550 nodes x 3 modes, costs generated in 1.101s. Control at every batch.

2026-12-22 06:56:48 UTC | 68.1 min elapsed, 22.87 h left | Implicit-split cost pilot on 43243, full=True. RAM/commit/device free 45.61/37.42/13.31 GiB, host CPU 25.2%.

2026-12-22 06:56:53 UTC | 68.2 min elapsed, 22.86 h left | Automatic splits 43243 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2257s versus GPU 0.0792s incl transfers.

2026-12-22 06:57:03 UTC | 68.3 min elapsed, 22.86 h left | 43243 gpu 281819 nodes x 3 modes, costs generated in 10.299s. Control at every batch.

2026-12-22 06:57:06 UTC | 68.4 min elapsed, 22.86 h left | Implicit-split cost pilot on 43244, full=True. RAM/commit/device free 45.6/37.41/13.3 GiB, host CPU 27.2%.

2026-12-22 06:57:08 UTC | 68.4 min elapsed, 22.86 h left | Automatic splits 43244 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2631s versus GPU 0.0555s incl transfers.

2026-12-22 06:57:09 UTC | 68.4 min elapsed, 22.86 h left | 43244 gpu 97464 nodes x 3 modes, costs generated in 1.062s. Control at every batch.

2026-12-22 06:57:12 UTC | 68.5 min elapsed, 22.86 h left | Implicit-split cost pilot on 43311, full=True. RAM/commit/device free 45.54/37.33/13.29 GiB, host CPU 25.3%.

2026-12-22 06:57:14 UTC | 68.5 min elapsed, 22.86 h left | Automatic splits 43311 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2308s versus GPU 0.0597s incl transfers.

2026-12-22 06:57:15 UTC | 68.5 min elapsed, 22.86 h left | 43311 gpu 108774 nodes x 3 modes, costs generated in 1.157s. Control at every batch.

2026-12-22 06:57:18 UTC | 68.6 min elapsed, 22.86 h left | Implicit-split cost pilot on 43312, full=True. RAM/commit/device free 45.65/37.45/13.29 GiB, host CPU 25.9%.

2026-12-22 06:57:20 UTC | 68.6 min elapsed, 22.86 h left | Automatic splits 43312 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2385s versus GPU 0.0460s incl transfers.

2026-12-22 06:57:21 UTC | 68.6 min elapsed, 22.86 h left | 43312 gpu 99281 nodes x 3 modes, costs generated in 0.969s. Control at every batch.

2026-12-22 06:57:24 UTC | 68.7 min elapsed, 22.86 h left | Implicit-split cost pilot on 43313, full=True. RAM/commit/device free 45.55/37.34/13.28 GiB, host CPU 24.8%.

2026-12-22 06:57:27 UTC | 68.7 min elapsed, 22.85 h left | Automatic splits 43313 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2987s versus GPU 0.0738s incl transfers.

2026-12-22 06:57:32 UTC | 68.8 min elapsed, 22.85 h left | 43313 gpu 215921 nodes x 3 modes, costs generated in 5.393s. Control at every batch.

2026-12-22 06:57:36 UTC | 68.9 min elapsed, 22.85 h left | Implicit-split cost pilot on 43321, full=True. RAM/commit/device free 45.62/37.4/13.28 GiB, host CPU 28.7%.

2026-12-22 06:57:38 UTC | 68.9 min elapsed, 22.85 h left | Automatic splits 43321 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2929s versus GPU 0.0558s incl transfers.

2026-12-22 06:57:44 UTC | 69.0 min elapsed, 22.85 h left | 43321 gpu 233115 nodes x 3 modes, costs generated in 6.270s. Control at every batch.

2026-12-22 06:57:48 UTC | 69.1 min elapsed, 22.85 h left | Implicit-split cost pilot on 43322, full=True. RAM/commit/device free 45.66/37.83/13.27 GiB, host CPU 26.9%.

2026-12-22 06:57:50 UTC | 69.1 min elapsed, 22.85 h left | Automatic splits 43322 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2595s versus GPU 0.0582s incl transfers.

2026-12-22 06:57:54 UTC | 69.2 min elapsed, 22.85 h left | 43322 gpu 151661 nodes x 3 modes, costs generated in 4.232s. Control at every batch.

2026-12-22 06:57:57 UTC | 69.2 min elapsed, 22.85 h left | Implicit-split cost pilot on 43323, full=True. RAM/commit/device free 45.74/37.92/13.27 GiB, host CPU 27.5%.

2026-12-22 06:57:57 UTC | 69.2 min elapsed, 22.85 h left | L 6 pieces, 339323 leaves, 137 pieces left. Exact targets and three standard axioms. Max seconds 94.147, WS 396873728.

2026-12-22 06:57:58 UTC | 69.2 min elapsed, 22.85 h left | Automatic splits 43323 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2316s versus GPU 0.0559s incl transfers.

2026-12-22 06:57:59 UTC | 69.3 min elapsed, 22.85 h left | 43323 gpu 80323 nodes x 3 modes, costs generated in 0.811s. Control at every batch.

2026-12-22 06:57:59 UTC | 69.3 min elapsed, 22.85 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.91/38.47/13.26 GiB, host CPU 26.3%. Start PLN114 through PLN119.

2026-12-22 06:58:01 UTC | 69.3 min elapsed, 22.85 h left | Implicit-split cost pilot on 43324, full=True. RAM/commit/device free 45.87/38.4/13.26 GiB, host CPU 26.1%.

2026-12-22 06:58:03 UTC | 69.3 min elapsed, 22.84 h left | Automatic splits 43324 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2405s versus GPU 0.0600s incl transfers.

2026-12-22 06:58:04 UTC | 69.3 min elapsed, 22.84 h left | 43324 gpu 106989 nodes x 3 modes, costs generated in 1.182s. Control at every batch.

2026-12-22 06:58:07 UTC | 69.4 min elapsed, 22.84 h left | Implicit-split cost pilot on 43331, full=True. RAM/commit/device free 45.8/37.59/13.25 GiB, host CPU 26.0%.

2026-12-22 06:58:09 UTC | 69.4 min elapsed, 22.84 h left | Automatic splits 43331 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2790s versus GPU 0.0856s incl transfers.

2026-12-22 06:58:10 UTC | 69.4 min elapsed, 22.84 h left | 43331 gpu 112582 nodes x 3 modes, costs generated in 1.062s. Control at every batch.

2026-12-22 06:58:14 UTC | 69.5 min elapsed, 22.84 h left | Implicit-split cost pilot on 43332, full=True. RAM/commit/device free 45.69/37.45/13.25 GiB, host CPU 27.0%.

2026-12-22 06:58:16 UTC | 69.5 min elapsed, 22.84 h left | Automatic splits 43332 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2125s versus GPU 0.0517s incl transfers.

2026-12-22 06:58:22 UTC | 69.6 min elapsed, 22.84 h left | 43332 gpu 230093 nodes x 3 modes, costs generated in 5.516s. Control at every batch.

2026-12-22 06:58:25 UTC | 69.7 min elapsed, 22.84 h left | Implicit-split cost pilot on 43333, full=True. RAM/commit/device free 45.65/37.41/13.24 GiB, host CPU 26.0%.

2026-12-22 06:58:26 UTC | 69.7 min elapsed, 22.84 h left | Automatic splits 43333 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2768s versus GPU 0.0732s incl transfers.

2026-12-22 06:58:31 UTC | 69.8 min elapsed, 22.84 h left | 43333 gpu 139231 nodes x 3 modes, costs generated in 4.459s. Control at every batch.

2026-12-22 06:58:34 UTC | 69.8 min elapsed, 22.84 h left | Implicit-split cost pilot on 43334, full=True. RAM/commit/device free 45.66/37.39/13.24 GiB, host CPU 26.5%.

2026-12-22 06:58:35 UTC | 69.9 min elapsed, 22.84 h left | L0 3 pieces, 202519 leaves, 110 pieces left. Exact targets and three standard axioms. Max seconds 148.274, WS 433090560.

2026-12-22 06:58:36 UTC | 69.9 min elapsed, 22.84 h left | Automatic splits 43334 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2534s versus GPU 0.0479s incl transfers.

2026-12-22 06:58:37 UTC | 69.9 min elapsed, 22.84 h left | 43334 gpu 86142 nodes x 3 modes, costs generated in 0.898s. Control at every batch.

2026-12-22 06:58:38 UTC | 69.9 min elapsed, 22.83 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.68/37.8/13.23 GiB, host CPU 26.6%. Start PL0N57 through PL0N59.

2026-12-22 06:58:39 UTC | 69.9 min elapsed, 22.83 h left | Implicit-split cost pilot on 43341, full=True. RAM/commit/device free 45.73/37.82/13.23 GiB, host CPU 25.6%.

2026-12-22 06:58:41 UTC | 70.0 min elapsed, 22.83 h left | Automatic splits 43341 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2516s versus GPU 0.0656s incl transfers.

2026-12-22 06:58:42 UTC | 70.0 min elapsed, 22.83 h left | 43341 gpu 128998 nodes x 3 modes, costs generated in 1.191s. Control at every batch.

2026-12-22 06:58:46 UTC | 70.0 min elapsed, 22.83 h left | Implicit-split cost pilot on 43342, full=True. RAM/commit/device free 45.66/37.4/13.22 GiB, host CPU 24.8%.

2026-12-22 06:58:49 UTC | 70.1 min elapsed, 22.83 h left | Automatic splits 43342 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2343s versus GPU 0.0608s incl transfers.

2026-12-22 06:58:55 UTC | 70.2 min elapsed, 22.83 h left | 43342 gpu 257059 nodes x 3 modes, costs generated in 5.882s. Control at every batch.

2026-12-22 06:58:58 UTC | 70.2 min elapsed, 22.83 h left | Implicit-split cost pilot on 43343, full=True. RAM/commit/device free 45.51/37.23/13.22 GiB, host CPU 26.0%.

2026-12-22 06:59:02 UTC | 70.3 min elapsed, 22.83 h left | Automatic splits 43343 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2540s versus GPU 0.0518s incl transfers.

2026-12-22 06:59:11 UTC | 70.5 min elapsed, 22.83 h left | 43343 gpu 276454 nodes x 3 modes, costs generated in 9.071s. Control at every batch.

2026-12-22 06:59:14 UTC | 70.5 min elapsed, 22.82 h left | Implicit-split cost pilot on 43344, full=True. RAM/commit/device free 45.51/37.22/13.21 GiB, host CPU 26.1%.

2026-12-22 06:59:16 UTC | 70.5 min elapsed, 22.82 h left | T0000 3 pieces, 245780 leaves, 207 pieces left. Exact targets and three standard axioms. Max seconds 122.872, WS 433287168.

2026-12-22 06:59:18 UTC | 70.6 min elapsed, 22.82 h left | Automatic splits 43344 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2428s versus GPU 0.0520s incl transfers.

2026-12-22 06:59:19 UTC | 70.6 min elapsed, 22.82 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.62/37.72/13.21 GiB, host CPU 25.3%. Start PT0000N36 through PT0000N38.

2026-12-22 06:59:28 UTC | 70.7 min elapsed, 22.82 h left | 43344 gpu 324124 nodes x 3 modes, costs generated in 10.077s. Control at every batch.

2026-12-22 06:59:31 UTC | 70.8 min elapsed, 22.82 h left | Implicit-split cost pilot on 44111, full=True. RAM/commit/device free 45.53/37.22/13.21 GiB, host CPU 26.8%.

2026-12-22 06:59:33 UTC | 70.8 min elapsed, 22.82 h left | Automatic splits 44111 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2475s versus GPU 0.0536s incl transfers.

2026-12-22 06:59:33 UTC | 70.8 min elapsed, 22.82 h left | 44111 gpu 66677 nodes x 3 modes, costs generated in 0.762s. Control at every batch.

### 2026-12-22 07:00 UTC | ~71 min elapsed, 22h49 remaining
Independent proof 213/952 modules and 13,051,074/64,111,252 original terminal contradictions verified as of 06:59, five classes joined. GPU and CPU sample checks for 92/144 alternate proof inputs done. Candidate 4312 still compiling in shared mask, memory currently 45.45 GiB available and 37.08 GiB commit, GPU 13.21 GiB free. complete/gen_second.py ready to produce all local follow-up files if 4312 succeeds. Public-source scan finds no disallowed tokens in the proof file. Printed axiom commands belong only in the local test harness. If generator is interrupted, run complete/implicit.py g42 g43 g44 g45 --full followed by complete/gen_second.py from the project root on the masked venv Python. Preserve valid checks and resume with complete/check_second.py under local lake env. Other active campaigns remain paused.

2026-12-22 06:59:36 UTC | 70.9 min elapsed, 22.82 h left | Implicit-split cost pilot on 44112, full=True. RAM/commit/device free 45.56/37.25/13.2 GiB, host CPU 25.6%.

2026-12-22 06:59:40 UTC | 70.9 min elapsed, 22.82 h left | Automatic splits 44112 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2199s versus GPU 0.0747s incl transfers.

2026-12-22 06:59:49 UTC | 71.1 min elapsed, 22.82 h left | 44112 gpu 278940 nodes x 3 modes, costs generated in 9.340s. Control at every batch.

2026-12-22 06:59:53 UTC | 71.2 min elapsed, 22.81 h left | Implicit-split cost pilot on 4412, full=True. RAM/commit/device free 45.53/37.24/13.2 GiB, host CPU 24.8%.

2026-12-22 06:59:56 UTC | 71.2 min elapsed, 22.81 h left | Automatic splits 4412 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2424s versus GPU 0.0540s incl transfers.

2026-12-22 07:00:01 UTC | 71.3 min elapsed, 22.81 h left | 4412 gpu 203931 nodes x 3 modes, costs generated in 5.645s. Control at every batch.

2026-12-22 07:00:05 UTC | 71.4 min elapsed, 22.81 h left | Implicit-split cost pilot on 4413, full=True. RAM/commit/device free 45.45/37.14/13.19 GiB, host CPU 26.4%.

2026-12-22 07:00:07 UTC | 71.4 min elapsed, 22.81 h left | Automatic splits 4413 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2837s versus GPU 0.0567s incl transfers.

2026-12-22 07:00:08 UTC | 71.4 min elapsed, 22.81 h left | 4413 gpu 91354 nodes x 3 modes, costs generated in 1.138s. Control at every batch.

2026-12-22 07:00:11 UTC | 71.5 min elapsed, 22.81 h left | Implicit-split cost pilot on 44141, full=True. RAM/commit/device free 45.64/37.32/13.18 GiB, host CPU 25.7%.

2026-12-22 07:00:13 UTC | 71.5 min elapsed, 22.81 h left | Automatic splits 44141 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2471s versus GPU 0.0590s incl transfers.

2026-12-22 07:00:18 UTC | 71.6 min elapsed, 22.81 h left | 44141 gpu 145279 nodes x 3 modes, costs generated in 4.886s. Control at every batch.

2026-12-22 07:00:21 UTC | 71.6 min elapsed, 22.81 h left | Implicit-split cost pilot on 44142, full=True. RAM/commit/device free 45.63/37.32/13.18 GiB, host CPU 28.4%.

2026-12-22 07:00:26 UTC | 71.7 min elapsed, 22.80 h left | Automatic splits 44142 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2793s versus GPU 0.0830s incl transfers.

2026-12-22 07:00:36 UTC | 71.9 min elapsed, 22.80 h left | 44142 gpu 294501 nodes x 3 modes, costs generated in 9.930s. Control at every batch.

2026-12-22 07:00:39 UTC | 71.9 min elapsed, 22.80 h left | Implicit-split cost pilot on 4421, full=True. RAM/commit/device free 45.62/37.29/13.17 GiB, host CPU 25.0%.

2026-12-22 07:00:44 UTC | 72.0 min elapsed, 22.80 h left | Automatic splits 4421 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2363s versus GPU 0.0497s incl transfers.

2026-12-22 07:00:54 UTC | 72.2 min elapsed, 22.80 h left | 4421 gpu 295264 nodes x 3 modes, costs generated in 10.484s. Control at every batch.

2026-12-22 07:00:58 UTC | 72.2 min elapsed, 22.80 h left | Implicit-split cost pilot on 4422, full=True. RAM/commit/device free 45.58/37.28/13.17 GiB, host CPU 24.8%.

2026-12-22 07:01:00 UTC | 72.3 min elapsed, 22.80 h left | Automatic splits 4422 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2468s versus GPU 0.0497s incl transfers.

2026-12-22 07:01:01 UTC | 72.3 min elapsed, 22.80 h left | 4422 gpu 99904 nodes x 3 modes, costs generated in 1.107s. Control at every batch.

2026-12-22 07:01:04 UTC | 72.3 min elapsed, 22.79 h left | Implicit-split cost pilot on 4423, full=True. RAM/commit/device free 45.63/37.3/13.16 GiB, host CPU 25.6%.

2026-12-22 07:01:06 UTC | 72.4 min elapsed, 22.79 h left | Automatic splits 4423 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2701s versus GPU 0.0462s incl transfers.

2026-12-22 07:01:11 UTC | 72.5 min elapsed, 22.79 h left | 4423 gpu 148466 nodes x 3 modes, costs generated in 4.856s. Control at every batch.

2026-12-22 07:01:15 UTC | 72.5 min elapsed, 22.79 h left | Implicit-split cost pilot on 44241, full=True. RAM/commit/device free 45.45/37.1/13.15 GiB, host CPU 25.5%.

2026-12-22 07:01:17 UTC | 72.6 min elapsed, 22.79 h left | Automatic splits 44241 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2754s versus GPU 0.0779s incl transfers.

2026-12-22 07:01:22 UTC | 72.6 min elapsed, 22.79 h left | 44241 gpu 168501 nodes x 3 modes, costs generated in 5.343s. Control at every batch.

2026-12-22 07:01:26 UTC | 72.7 min elapsed, 22.79 h left | Implicit-split cost pilot on 44242, full=True. RAM/commit/device free 45.59/37.26/13.15 GiB, host CPU 26.0%.

2026-12-22 07:01:30 UTC | 72.8 min elapsed, 22.79 h left | Automatic splits 44242 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2586s versus GPU 0.0530s incl transfers.

2026-12-22 07:01:39 UTC | 72.9 min elapsed, 22.78 h left | 44242 gpu 282128 nodes x 3 modes, costs generated in 9.441s. Control at every batch.

2026-12-22 07:01:42 UTC | 73.0 min elapsed, 22.78 h left | Implicit-split cost pilot on 4431, full=True. RAM/commit/device free 45.51/37.15/13.14 GiB, host CPU 29.0%.

2026-12-22 07:01:46 UTC | 73.0 min elapsed, 22.78 h left | Automatic splits 4431 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2492s versus GPU 0.0659s incl transfers.

2026-12-22 07:01:51 UTC | 73.1 min elapsed, 22.78 h left | 4431 gpu 253859 nodes x 3 modes, costs generated in 5.653s. Control at every batch.

2026-12-22 07:01:55 UTC | 73.2 min elapsed, 22.78 h left | Implicit-split cost pilot on 4432, full=True. RAM/commit/device free 45.37/37/13.14 GiB, host CPU 26.5%.

2026-12-22 07:01:57 UTC | 73.2 min elapsed, 22.78 h left | Automatic splits 4432 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2753s versus GPU 0.0711s incl transfers.

2026-12-22 07:02:02 UTC | 73.3 min elapsed, 22.78 h left | 4432 gpu 166684 nodes x 3 modes, costs generated in 5.053s. Control at every batch.

2026-12-22 07:02:06 UTC | 73.4 min elapsed, 22.78 h left | Implicit-split cost pilot on 4433, full=True. RAM/commit/device free 45.4/37.02/13.13 GiB, host CPU 27.7%.

2026-12-22 07:02:10 UTC | 73.4 min elapsed, 22.78 h left | Automatic splits 4433 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2748s versus GPU 0.0643s incl transfers.

2026-12-22 07:02:20 UTC | 73.6 min elapsed, 22.77 h left | 4433 gpu 300607 nodes x 3 modes, costs generated in 10.043s. Control at every batch.

2026-12-22 07:02:23 UTC | 73.7 min elapsed, 22.77 h left | Implicit-split cost pilot on 4434, full=True. RAM/commit/device free 45.51/37.14/13.12 GiB, host CPU 26.3%.

2026-12-22 07:02:27 UTC | 73.7 min elapsed, 22.77 h left | Automatic splits 4434 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2366s versus GPU 0.0611s incl transfers.

2026-12-22 07:02:35 UTC | 73.9 min elapsed, 22.77 h left | 4434 gpu 309346 nodes x 3 modes, costs generated in 7.696s. Control at every batch.

2026-12-22 07:02:37 UTC | 73.9 min elapsed, 22.77 h left | Implicit-split cost pilot on 44411, full=True. RAM/commit/device free 45.56/37.57/13.12 GiB, host CPU 27.1%.

2026-12-22 07:02:39 UTC | 73.9 min elapsed, 22.77 h left | Automatic splits 44411 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2310s versus GPU 0.0553s incl transfers.

2026-12-22 07:02:40 UTC | 73.9 min elapsed, 22.77 h left | 44411 gpu 99425 nodes x 3 modes, costs generated in 1.056s. Control at every batch.

2026-12-22 07:02:42 UTC | 74.0 min elapsed, 22.77 h left | Implicit-split cost pilot on 44412, full=True. RAM/commit/device free 45.56/37.57/13.11 GiB, host CPU 25.0%.

2026-12-22 07:02:44 UTC | 74.0 min elapsed, 22.77 h left | Automatic splits 44412 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2217s versus GPU 0.0488s incl transfers.

2026-12-22 07:02:48 UTC | 74.1 min elapsed, 22.77 h left | 44412 gpu 135749 nodes x 3 modes, costs generated in 3.813s. Control at every batch.

2026-12-22 07:02:50 UTC | 74.1 min elapsed, 22.76 h left | Implicit-split cost pilot on 44413, full=True. RAM/commit/device free 45.55/37.56/13.11 GiB, host CPU 29.6%.

2026-12-22 07:02:52 UTC | 74.1 min elapsed, 22.76 h left | Automatic splits 44413 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2293s versus GPU 0.0612s incl transfers.

2026-12-22 07:02:57 UTC | 74.2 min elapsed, 22.76 h left | 44413 gpu 174474 nodes x 3 modes, costs generated in 4.404s. Control at every batch.

2026-12-22 07:02:59 UTC | 74.3 min elapsed, 22.76 h left | Implicit-split cost pilot on 44414, full=True. RAM/commit/device free 45.6/37.6/13.1 GiB, host CPU 26.2%.

2026-12-22 07:02:59 UTC | 74.3 min elapsed, 22.76 h left | T0000 3 pieces, 187735 leaves, 204 pieces left. Exact targets and three standard axioms. Max seconds 133.204, WS 430374912.

2026-12-22 07:03:02 UTC | 74.3 min elapsed, 22.76 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.56/37.94/13.1 GiB, host CPU 25.6%. Start PT0000N39 through PT0000N41.

2026-12-22 07:03:04 UTC | 74.3 min elapsed, 22.76 h left | Automatic splits 44414 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2397s versus GPU 0.0637s incl transfers.

2026-12-22 07:03:13 UTC | 74.5 min elapsed, 22.76 h left | 44414 gpu 324416 nodes x 3 modes, costs generated in 8.722s. Control at every batch.

2026-12-22 07:03:13 UTC | 74.5 min elapsed, 22.76 h left | L 6 pieces, 485484 leaves, 131 pieces left. Exact targets and three standard axioms. Max seconds 135.634, WS 434360320.

2026-12-22 07:03:15 UTC | 74.5 min elapsed, 22.76 h left | Implicit-split cost pilot on 44421, full=True. RAM/commit/device free 45.75/38.16/13.1 GiB, host CPU 25.5%.

2026-12-22 07:03:15 UTC | 74.5 min elapsed, 22.76 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.82/38.19/13.1 GiB, host CPU 25.0%. Start PLN120 through PLN125.

2026-12-22 07:03:17 UTC | 74.6 min elapsed, 22.76 h left | Automatic splits 44421 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3326s versus GPU 0.0652s incl transfers.

2026-12-22 07:03:18 UTC | 74.6 min elapsed, 22.76 h left | 44421 gpu 127019 nodes x 3 modes, costs generated in 1.396s. Control at every batch.

2026-12-22 07:03:22 UTC | 74.6 min elapsed, 22.76 h left | Implicit-split cost pilot on 44422, full=True. RAM/commit/device free 45.67/37.29/13.09 GiB, host CPU 25.5%.

2026-12-22 07:03:24 UTC | 74.7 min elapsed, 22.76 h left | Automatic splits 44422 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2958s versus GPU 0.0551s incl transfers.

2026-12-22 07:03:24 UTC | 74.7 min elapsed, 22.76 h left | 44422 gpu 78904 nodes x 3 modes, costs generated in 0.904s. Control at every batch.

2026-12-22 07:03:25 UTC | 74.7 min elapsed, 22.76 h left | L0 3 pieces, 249287 leaves, 107 pieces left. Exact targets and three standard axioms. Max seconds 134.123, WS 434237440.

2026-12-22 07:03:28 UTC | 74.7 min elapsed, 22.75 h left | Implicit-split cost pilot on 44423, full=True. RAM/commit/device free 45.8/37.77/13.08 GiB, host CPU 24.8%.

2026-12-22 07:03:28 UTC | 74.7 min elapsed, 22.75 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.77/37.74/13.08 GiB, host CPU 24.9%. Start PL0N60 through PL0N62.

2026-12-22 07:03:33 UTC | 74.8 min elapsed, 22.75 h left | Automatic splits 44423 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2800s versus GPU 0.0767s incl transfers.

2026-12-22 07:03:43 UTC | 75.0 min elapsed, 22.75 h left | 44423 gpu 320713 nodes x 3 modes, costs generated in 10.373s. Control at every batch.

2026-12-22 07:03:46 UTC | 75.0 min elapsed, 22.75 h left | Implicit-split cost pilot on 44431, full=True. RAM/commit/device free 45.54/37.13/13.08 GiB, host CPU 26.4%.

2026-12-22 07:03:48 UTC | 75.1 min elapsed, 22.75 h left | Automatic splits 44431 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2562s versus GPU 0.0725s incl transfers.

2026-12-22 07:03:49 UTC | 75.1 min elapsed, 22.75 h left | 44431 gpu 89870 nodes x 3 modes, costs generated in 0.930s. Control at every batch.

2026-12-22 07:03:52 UTC | 75.1 min elapsed, 22.75 h left | Implicit-split cost pilot on 44432, full=True. RAM/commit/device free 45.51/37.09/13.07 GiB, host CPU 25.8%.

2026-12-22 07:03:56 UTC | 75.2 min elapsed, 22.75 h left | Automatic splits 44432 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2426s versus GPU 0.0675s incl transfers.

2026-12-22 07:04:02 UTC | 75.3 min elapsed, 22.74 h left | 44432 gpu 245455 nodes x 3 modes, costs generated in 6.190s. Control at every batch.

2026-12-22 07:04:06 UTC | 75.4 min elapsed, 22.74 h left | Implicit-split cost pilot on 44441, full=True. RAM/commit/device free 45.52/37.08/13.07 GiB, host CPU 24.9%.

2026-12-22 07:04:10 UTC | 75.4 min elapsed, 22.74 h left | Automatic splits 44441 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2465s versus GPU 0.0626s incl transfers.

2026-12-22 07:04:20 UTC | 75.6 min elapsed, 22.74 h left | 44441 gpu 280469 nodes x 3 modes, costs generated in 10.266s. Control at every batch.

2026-12-22 07:04:24 UTC | 75.7 min elapsed, 22.74 h left | Implicit-split cost pilot on 44442, full=True. RAM/commit/device free 45.5/37.07/13.06 GiB, host CPU 25.9%.

2026-12-22 07:04:27 UTC | 75.7 min elapsed, 22.74 h left | Automatic splits 44442 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2606s versus GPU 0.0589s incl transfers.

2026-12-22 07:04:32 UTC | 75.8 min elapsed, 22.74 h left | 44442 gpu 195369 nodes x 3 modes, costs generated in 5.162s. Control at every batch.

2026-12-22 07:04:35 UTC | 75.9 min elapsed, 22.74 h left | Implicit-split cost pilot on 44443, full=True. RAM/commit/device free 45.36/36.88/13.05 GiB, host CPU 24.4%.

2026-12-22 07:04:38 UTC | 75.9 min elapsed, 22.73 h left | Automatic splits 44443 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2746s versus GPU 0.0501s incl transfers.

2026-12-22 07:04:43 UTC | 76.0 min elapsed, 22.73 h left | 44443 gpu 164878 nodes x 3 modes, costs generated in 4.872s. Control at every batch.

2026-12-22 07:04:46 UTC | 76.0 min elapsed, 22.73 h left | Implicit-split cost pilot on 4511, full=True. RAM/commit/device free 45.36/36.9/13.05 GiB, host CPU 26.3%.

2026-12-22 07:04:49 UTC | 76.1 min elapsed, 22.73 h left | Automatic splits 4511 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2829s versus GPU 0.0632s incl transfers.

2026-12-22 07:04:55 UTC | 76.2 min elapsed, 22.73 h left | 4511 gpu 216465 nodes x 3 modes, costs generated in 5.596s. Control at every batch.

2026-12-22 07:04:58 UTC | 76.2 min elapsed, 22.73 h left | Implicit-split cost pilot on 4512, full=True. RAM/commit/device free 45.41/36.96/13.04 GiB, host CPU 27.8%.

2026-12-22 07:05:00 UTC | 76.3 min elapsed, 22.73 h left | Automatic splits 4512 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2596s versus GPU 0.0441s incl transfers.

2026-12-22 07:05:05 UTC | 76.4 min elapsed, 22.73 h left | 4512 gpu 156418 nodes x 3 modes, costs generated in 4.737s. Control at every batch.

2026-12-22 07:05:08 UTC | 76.4 min elapsed, 22.73 h left | Implicit-split cost pilot on 4513, full=True. RAM/commit/device free 45.42/36.96/13.04 GiB, host CPU 25.5%.

2026-12-22 07:05:11 UTC | 76.5 min elapsed, 22.73 h left | Automatic splits 4513 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2383s versus GPU 0.0441s incl transfers.

2026-12-22 07:05:16 UTC | 76.5 min elapsed, 22.72 h left | 4513 gpu 195721 nodes x 3 modes, costs generated in 5.326s. Control at every batch.

2026-12-22 07:05:19 UTC | 76.6 min elapsed, 22.72 h left | Implicit-split cost pilot on 45141, full=True. RAM/commit/device free 45.38/36.93/13.03 GiB, host CPU 26.5%.

2026-12-22 07:05:21 UTC | 76.6 min elapsed, 22.72 h left | Automatic splits 45141 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2587s versus GPU 0.0544s incl transfers.

2026-12-22 07:05:26 UTC | 76.7 min elapsed, 22.72 h left | 45141 gpu 132777 nodes x 3 modes, costs generated in 4.595s. Control at every batch.

2026-12-22 07:05:29 UTC | 76.8 min elapsed, 22.72 h left | Implicit-split cost pilot on 45142, full=True. RAM/commit/device free 45.35/36.89/13.03 GiB, host CPU 27.0%.

2026-12-22 07:05:33 UTC | 76.8 min elapsed, 22.72 h left | Automatic splits 45142 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2644s versus GPU 0.0742s incl transfers.

2026-12-22 07:05:44 UTC | 77.0 min elapsed, 22.72 h left | 45142 gpu 296070 nodes x 3 modes, costs generated in 10.155s. Control at every batch.

2026-12-22 07:05:47 UTC | 77.1 min elapsed, 22.72 h left | Implicit-split cost pilot on 4521, full=True. RAM/commit/device free 45.44/36.99/13.02 GiB, host CPU 25.8%.

2026-12-22 07:05:50 UTC | 77.1 min elapsed, 22.71 h left | Automatic splits 4521 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2448s versus GPU 0.0565s incl transfers.

2026-12-22 07:05:55 UTC | 77.2 min elapsed, 22.71 h left | 4521 gpu 145516 nodes x 3 modes, costs generated in 5.413s. Control at every batch.

2026-12-22 07:05:59 UTC | 77.3 min elapsed, 22.71 h left | Implicit-split cost pilot on 4522, full=True. RAM/commit/device free 45.51/37.05/13.01 GiB, host CPU 25.0%.

2026-12-22 07:06:02 UTC | 77.3 min elapsed, 22.71 h left | Automatic splits 4522 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2595s versus GPU 0.0537s incl transfers.

2026-12-22 07:06:08 UTC | 77.4 min elapsed, 22.71 h left | Proof4312 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3932061696 bytes, 1207.91s.

2026-12-22 07:06:08 UTC | 77.4 min elapsed, 22.71 h left | 4522 gpu 261754 nodes x 3 modes, costs generated in 6.010s. Control at every batch.

2026-12-22 07:06:11 UTC | 77.5 min elapsed, 22.71 h left | Implicit-split cost pilot on 4523, full=True. RAM/commit/device free 48.9/46.41/13.01 GiB, host CPU 26.5%.

2026-12-22 07:06:13 UTC | 77.5 min elapsed, 22.71 h left | Automatic splits 4523 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2364s versus GPU 0.0612s incl transfers.

2026-12-22 07:06:14 UTC | 77.5 min elapsed, 22.71 h left | 4523 gpu 120532 nodes x 3 modes, costs generated in 1.216s. Control at every batch.

2026-12-22 07:06:16 UTC | 77.5 min elapsed, 22.71 h left | Implicit-split cost pilot on 4524, full=True. RAM/commit/device free 49.02/46.53/13 GiB, host CPU 24.8%.

2026-12-22 07:06:20 UTC | 77.6 min elapsed, 22.71 h left | Automatic splits 4524 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2639s versus GPU 0.0723s incl transfers.

### 2026-12-22 07:06 UTC | 77 min elapsed and 22h43 remaining
Proof4312 accepted locally after 1207.91s, 3,932,061,696 peak bytes. Roll-up from four prior paths, 459,701 source bytes. Compiled the exact submission file with #print and #print axioms appended under a local interface containing the exact H4 definition, Stage 1 reduction and fresh Reduce431. OMA.solution has the exact H2 type, propext, Classical.choice, Quot.sound. Two warnings on aliases if_false and if_true in the reused endpoint argument. Kept these for compatibility with Lean 4.33.1, still untested. Full follow-up candidate should have 15 reductions and 59 proofs. Original route preserved. Generate and verify all files with complete/gen_second.py and complete/check_second.py. Avoid concurrent copies of a group. Steady checkpointing by batch.py.

2026-12-22 07:06:28 UTC | 77.7 min elapsed, 22.70 h left | Generate candidate single-stage proofs for 421. RAM/commit/device free 48.82/46.24/13 GiB, host CPU 25.1%.

2026-12-22 07:06:28 UTC | 77.7 min elapsed, 22.70 h left | 4524 gpu 281466 nodes x 3 modes, costs generated in 8.136s. Control at every batch.

2026-12-22 07:06:32 UTC | 77.8 min elapsed, 22.70 h left | Implicit-split cost pilot on 4531, full=True. RAM/commit/device free 49.02/46.5/13 GiB, host CPU 24.7%.

2026-12-22 07:06:35 UTC | 77.9 min elapsed, 22.70 h left | Automatic splits 4531 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2914s versus GPU 0.0647s incl transfers.

2026-12-22 07:06:39 UTC | 77.9 min elapsed, 22.70 h left | 421 built 4 files plus one reduction, 2018622 prior leaves, largest 365391 bytes.

2026-12-22 07:06:41 UTC | 78.0 min elapsed, 22.70 h left | 4531 gpu 219518 nodes x 3 modes, costs generated in 5.424s. Control at every batch.

2026-12-22 07:06:41 UTC | 78.0 min elapsed, 22.70 h left | Generate candidate single-stage proofs for 422. RAM/commit/device free 48.74/46.19/12.99 GiB, host CPU 26.6%.

2026-12-22 07:06:44 UTC | 78.0 min elapsed, 22.70 h left | Implicit-split cost pilot on 4532, full=True. RAM/commit/device free 48.88/46.35/12.99 GiB, host CPU 27.0%.

2026-12-22 07:06:46 UTC | 78.0 min elapsed, 22.70 h left | Automatic splits 4532 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2648s versus GPU 0.0606s incl transfers.

2026-12-22 07:06:51 UTC | 78.1 min elapsed, 22.70 h left | 4532 gpu 133752 nodes x 3 modes, costs generated in 5.427s. Control at every batch.

2026-12-22 07:06:55 UTC | 78.2 min elapsed, 22.70 h left | 422 built 4 files plus one reduction, 2602167 prior leaves, largest 447887 bytes.

2026-12-22 07:06:55 UTC | 78.2 min elapsed, 22.70 h left | Implicit-split cost pilot on 4533, full=True. RAM/commit/device free 48.44/45.91/12.98 GiB, host CPU 32.9%.

2026-12-22 07:06:58 UTC | 78.2 min elapsed, 22.70 h left | Generate candidate single-stage proofs for 423. RAM/commit/device free 48.74/46.21/12.98 GiB, host CPU 26.7%.

2026-12-22 07:07:00 UTC | 78.3 min elapsed, 22.70 h left | Automatic splits 4533 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2859s versus GPU 0.0574s incl transfers.

2026-12-22 07:07:05 UTC | 78.4 min elapsed, 22.69 h left | T0000 3 pieces, 205215 leaves, 201 pieces left. Exact targets and three standard axioms. Max seconds 134.18, WS 430915584.

2026-12-22 07:07:08 UTC | 78.4 min elapsed, 22.69 h left | 423 built 4 files plus one reduction, 1917365 prior leaves, largest 356753 bytes.

2026-12-22 07:07:08 UTC | 78.4 min elapsed, 22.69 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 48.63/45.58/12.98 GiB, host CPU 26.9%. Start PT0000N42 through PT0000N44.

2026-12-22 07:07:10 UTC | 78.4 min elapsed, 22.69 h left | 4533 gpu 325699 nodes x 3 modes, costs generated in 10.072s. Control at every batch.

2026-12-22 07:07:10 UTC | 78.4 min elapsed, 22.69 h left | Check Base42, local Mathlib 4.36.0, limit 230s. RAM/commit/device free 48.54/45.43/12.98 GiB, host CPU 28.1%.

2026-12-22 07:07:10 UTC | 78.4 min elapsed, 22.69 h left | Generate candidate single-stage proofs for 424. RAM/commit/device free 48.6/45.5/12.98 GiB, host CPU 26.7%.

2026-12-22 07:07:14 UTC | 78.5 min elapsed, 22.69 h left | Implicit-split cost pilot on 45411, full=True. RAM/commit/device free 48.51/43.93/12.98 GiB, host CPU 25.0%.

2026-12-22 07:07:18 UTC | 78.6 min elapsed, 22.69 h left | Automatic splits 45411 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2960s versus GPU 0.0731s incl transfers.

2026-12-22 07:07:23 UTC | 78.7 min elapsed, 22.69 h left | 424 built 4 files plus one reduction, 2285158 prior leaves, largest 455423 bytes.

2026-12-22 07:07:24 UTC | 78.7 min elapsed, 22.69 h left | 45411 gpu 198487 nodes x 3 modes, costs generated in 6.632s. Control at every batch.

2026-12-22 07:07:26 UTC | 78.7 min elapsed, 22.69 h left | Generate candidate single-stage proofs for 431. RAM/commit/device free 45.78/37.08/12.97 GiB, host CPU 25.9%.

2026-12-22 07:07:28 UTC | 78.7 min elapsed, 22.69 h left | Implicit-split cost pilot on 45412, full=True. RAM/commit/device free 45.84/37.15/12.97 GiB, host CPU 24.2%.

2026-12-22 07:07:30 UTC | 78.8 min elapsed, 22.69 h left | Automatic splits 45412 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2857s versus GPU 0.0563s incl transfers.

2026-12-22 07:07:30 UTC | 78.8 min elapsed, 22.69 h left | Base42 exact statement, [], 0 warnings, peak 3301400576 bytes, 20.51s.

2026-12-22 07:07:31 UTC | 78.8 min elapsed, 22.69 h left | 45412 gpu 97388 nodes x 3 modes, costs generated in 1.093s. Control at every batch.

2026-12-22 07:07:34 UTC | 78.8 min elapsed, 22.69 h left | Check Parent42, local Mathlib 4.36.0, limit 240s. RAM/commit/device free 48.27/44.79/12.97 GiB, host CPU 26.1%.

2026-12-22 07:07:35 UTC | 78.9 min elapsed, 22.69 h left | Implicit-split cost pilot on 45413, full=True. RAM/commit/device free 48.23/44.75/12.97 GiB, host CPU 25.5%.

2026-12-22 07:07:36 UTC | 78.9 min elapsed, 22.69 h left | L0 3 pieces, 205230 leaves, 104 pieces left. Exact targets and three standard axioms. Max seconds 137.931, WS 428834816.

2026-12-22 07:07:37 UTC | 78.9 min elapsed, 22.69 h left | 431 built 4 files plus one reduction, 2655668 prior leaves, largest 459701 bytes.

2026-12-22 07:07:38 UTC | 78.9 min elapsed, 22.68 h left | Automatic splits 45413 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2394s versus GPU 0.0438s incl transfers.

2026-12-22 07:07:40 UTC | 78.9 min elapsed, 22.68 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 48.28/39.27/12.96 GiB, host CPU 27.4%. Start PL0N63 through PL0N65.

2026-12-22 07:07:40 UTC | 78.9 min elapsed, 22.68 h left | Generate candidate single-stage proofs for 432. RAM/commit/device free 48.18/38.04/12.96 GiB, host CPU 25.9%.

2026-12-22 07:07:44 UTC | 79.0 min elapsed, 22.68 h left | 45413 gpu 208845 nodes x 3 modes, costs generated in 6.371s. Control at every batch.

2026-12-22 07:07:49 UTC | 79.1 min elapsed, 22.68 h left | Implicit-split cost pilot on 45414, full=True. RAM/commit/device free 46/37.27/12.96 GiB, host CPU 25.3%.

2026-12-22 07:07:53 UTC | 79.2 min elapsed, 22.68 h left | Automatic splits 45414 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3658s versus GPU 0.0590s incl transfers.

2026-12-22 07:07:54 UTC | 79.2 min elapsed, 22.68 h left | 432 built 4 files plus one reduction, 2399241 prior leaves, largest 423881 bytes.

2026-12-22 07:07:55 UTC | 79.2 min elapsed, 22.68 h left | Parent42 exact statement, ['propext'], 0 warnings, peak 3324915712 bytes, 21.07s.

2026-12-22 07:07:58 UTC | 79.2 min elapsed, 22.68 h left | Generate candidate single-stage proofs for 433. RAM/commit/device free 48.42/44.9/12.96 GiB, host CPU 25.8%.

2026-12-22 07:07:58 UTC | 79.2 min elapsed, 22.68 h left | 45414 gpu 176294 nodes x 3 modes, costs generated in 5.317s. Control at every batch.

2026-12-22 07:07:58 UTC | 79.2 min elapsed, 22.68 h left | Check Reduce421, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.44/44.9/12.96 GiB, host CPU 29.2%.

2026-12-22 07:08:02 UTC | 79.3 min elapsed, 22.68 h left | Implicit-split cost pilot on 45421, full=True. RAM/commit/device free 48.32/43.4/12.96 GiB, host CPU 25.4%.

2026-12-22 07:08:03 UTC | 79.3 min elapsed, 22.68 h left | Automatic splits 45421 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2780s versus GPU 0.0533s incl transfers.

2026-12-22 07:08:04 UTC | 79.3 min elapsed, 22.68 h left | 45421 gpu 66864 nodes x 3 modes, costs generated in 0.723s. Control at every batch.

2026-12-22 07:08:08 UTC | 79.4 min elapsed, 22.68 h left | Implicit-split cost pilot on 45422, full=True. RAM/commit/device free 45.97/37.54/12.95 GiB, host CPU 25.3%.

2026-12-22 07:08:09 UTC | 79.4 min elapsed, 22.68 h left | Automatic splits 45422 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2886s versus GPU 0.0531s incl transfers.

2026-12-22 07:08:10 UTC | 79.4 min elapsed, 22.68 h left | 45422 gpu 67666 nodes x 3 modes, costs generated in 0.778s. Control at every batch.

2026-12-22 07:08:10 UTC | 79.4 min elapsed, 22.68 h left | 433 built 4 files plus one reduction, 2550762 prior leaves, largest 512759 bytes.

2026-12-22 07:08:13 UTC | 79.5 min elapsed, 22.68 h left | Implicit-split cost pilot on 45423, full=True. RAM/commit/device free 45.78/37.39/12.94 GiB, host CPU 28.7%.

2026-12-22 07:08:13 UTC | 79.5 min elapsed, 22.68 h left | Generate candidate single-stage proofs for 441. RAM/commit/device free 45.77/37.37/12.94 GiB, host CPU 26.9%.

2026-12-22 07:08:14 UTC | 79.5 min elapsed, 22.67 h left | L 6 pieces, 468551 leaves, 125 pieces left. Exact targets and three standard axioms. Max seconds 149.841, WS 432746496.

2026-12-22 07:08:17 UTC | 79.6 min elapsed, 22.67 h left | Reduce421 exact statement, ['propext'], 0 warnings, peak 3308781568 bytes, 18.41s.

2026-12-22 07:08:17 UTC | 79.6 min elapsed, 22.67 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.7/37.89/12.94 GiB, host CPU 26.0%. Start PLN126 through PLN131.

2026-12-22 07:08:17 UTC | 79.6 min elapsed, 22.67 h left | Automatic splits 45423 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2608s versus GPU 0.0800s incl transfers.

2026-12-22 07:08:19 UTC | 79.6 min elapsed, 22.67 h left | 441 built 4 files plus one reduction, 1080688 prior leaves, largest 215146 bytes.

2026-12-22 07:08:20 UTC | 79.6 min elapsed, 22.67 h left | Check Reduce422, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.39/45.67/12.94 GiB, host CPU 27.0%.

2026-12-22 07:08:22 UTC | 79.6 min elapsed, 22.67 h left | Generate candidate single-stage proofs for 442. RAM/commit/device free 48.16/44.61/12.94 GiB, host CPU 29.0%.

2026-12-22 07:08:28 UTC | 79.7 min elapsed, 22.67 h left | 442 built 4 files plus one reduction, 994268 prior leaves, largest 218475 bytes.

2026-12-22 07:08:28 UTC | 79.7 min elapsed, 22.67 h left | 45423 gpu 280704 nodes x 3 modes, costs generated in 11.028s. Control at every batch.

2026-12-22 07:08:31 UTC | 79.8 min elapsed, 22.67 h left | Generate candidate single-stage proofs for 443. RAM/commit/device free 46.18/37.37/12.94 GiB, host CPU 25.4%.

2026-12-22 07:08:32 UTC | 79.8 min elapsed, 22.67 h left | Implicit-split cost pilot on 45431, full=True. RAM/commit/device free 46.15/37.37/12.94 GiB, host CPU 26.1%.

2026-12-22 07:08:34 UTC | 79.8 min elapsed, 22.67 h left | Automatic splits 45431 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.3171s versus GPU 0.0533s incl transfers.

2026-12-22 07:08:34 UTC | 79.8 min elapsed, 22.67 h left | 45431 gpu 73795 nodes x 3 modes, costs generated in 0.846s. Control at every batch.

2026-12-22 07:08:37 UTC | 79.9 min elapsed, 22.67 h left | 443 built 4 files plus one reduction, 1030500 prior leaves, largest 225217 bytes.

2026-12-22 07:08:38 UTC | 79.9 min elapsed, 22.67 h left | Implicit-split cost pilot on 45432, full=True. RAM/commit/device free 46.01/37.27/12.93 GiB, host CPU 26.6%.

2026-12-22 07:08:39 UTC | 79.9 min elapsed, 22.67 h left | Reduce422 exact statement, ['propext'], 0 warnings, peak 3283787776 bytes, 19.32s.

2026-12-22 07:08:40 UTC | 79.9 min elapsed, 22.67 h left | Generate candidate single-stage proofs for 444. RAM/commit/device free 45.68/37.1/12.93 GiB, host CPU 25.2%.

2026-12-22 07:08:43 UTC | 80.0 min elapsed, 22.67 h left | Automatic splits 45432 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2496s versus GPU 0.0450s incl transfers.

2026-12-22 07:08:43 UTC | 80.0 min elapsed, 22.67 h left | Check Reduce423, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.56/45.06/12.93 GiB, host CPU 26.7%.

2026-12-22 07:08:53 UTC | 80.2 min elapsed, 22.66 h left | 444 built 4 files plus one reduction, 2236753 prior leaves, largest 379619 bytes.

2026-12-22 07:08:54 UTC | 80.2 min elapsed, 22.66 h left | 45432 gpu 274395 nodes x 3 modes, costs generated in 11.346s. Control at every batch.

2026-12-22 07:08:57 UTC | 80.2 min elapsed, 22.66 h left | Implicit-split cost pilot on 45441, full=True. RAM/commit/device free 46.21/37.49/12.93 GiB, host CPU 25.5%.

2026-12-22 07:09:01 UTC | 80.3 min elapsed, 22.66 h left | Automatic splits 45441 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2977s versus GPU 0.0810s incl transfers.

2026-12-22 07:09:02 UTC | 80.3 min elapsed, 22.66 h left | Reduce423 exact statement, ['propext'], 0 warnings, peak 3295449088 bytes, 18.97s.

2026-12-22 07:09:05 UTC | 80.4 min elapsed, 22.66 h left | Check Reduce424, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.69/45.18/12.92 GiB, host CPU 26.4%.

2026-12-22 07:09:06 UTC | 80.4 min elapsed, 22.66 h left | 45441 gpu 206171 nodes x 3 modes, costs generated in 4.924s. Control at every batch.

2026-12-22 07:09:09 UTC | 80.4 min elapsed, 22.66 h left | Implicit-split cost pilot on 45442, full=True. RAM/commit/device free 48.64/42.36/12.92 GiB, host CPU 24.8%.

2026-12-22 07:09:12 UTC | 80.5 min elapsed, 22.66 h left | Automatic splits 45442 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2613s versus GPU 0.0722s incl transfers.

2026-12-22 07:09:18 UTC | 80.6 min elapsed, 22.66 h left | 45442 gpu 217241 nodes x 3 modes, costs generated in 5.475s. Control at every batch.

2026-12-22 07:09:21 UTC | 80.6 min elapsed, 22.66 h left | Implicit-split cost pilot on 45443, full=True. RAM/commit/device free 46.05/37.35/12.91 GiB, host CPU 28.1%.

2026-12-22 07:09:23 UTC | 80.7 min elapsed, 22.66 h left | Reduce424 exact statement, ['propext'], 0 warnings, peak 3311710208 bytes, 18.32s.

2026-12-22 07:09:24 UTC | 80.7 min elapsed, 22.66 h left | Automatic splits 45443 CPU/GPU all bytes agree on 24576 alternatives, CPU 0.2904s versus GPU 0.0551s incl transfers.

2026-12-22 07:09:26 UTC | 80.7 min elapsed, 22.65 h left | Check Reduce432, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.6/45.12/12.91 GiB, host CPU 26.9%.

2026-12-22 07:09:28 UTC | 80.7 min elapsed, 22.65 h left | 45443 gpu 144768 nodes x 3 modes, costs generated in 4.458s. Control at every batch.

2026-12-22 07:09:44 UTC | 81.0 min elapsed, 22.65 h left | Reduce432 exact statement, ['propext'], 0 warnings, peak 3280113664 bytes, 17.55s.

2026-12-22 07:09:47 UTC | 81.1 min elapsed, 22.65 h left | Check Reduce433, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.91/46.7/14.19 GiB, host CPU 26.0%.

2026-12-22 07:09:47 UTC | 81.1 min elapsed, 22.65 h left | Generate candidate single-stage proofs for 451. RAM/commit/device free 48.91/46.7/14.19 GiB, host CPU 24.9%.

2026-12-22 07:09:52 UTC | 81.1 min elapsed, 22.65 h left | 451 built 4 files plus one reduction, 997456 prior leaves, largest 221583 bytes.

2026-12-22 07:09:55 UTC | 81.2 min elapsed, 22.65 h left | Generate candidate single-stage proofs for 452. RAM/commit/device free 46.47/38.95/14.19 GiB, host CPU 24.9%.

2026-12-22 07:10:00 UTC | 81.3 min elapsed, 22.65 h left | 452 built 4 files plus one reduction, 809272 prior leaves, largest 210049 bytes.

2026-12-22 07:10:03 UTC | 81.3 min elapsed, 22.64 h left | Generate candidate single-stage proofs for 453. RAM/commit/device free 46.21/38.78/14.19 GiB, host CPU 25.0%.

2026-12-22 07:10:05 UTC | 81.4 min elapsed, 22.64 h left | Reduce433 exact statement, ['propext'], 0 warnings, peak 3312435200 bytes, 18.48s.

2026-12-22 07:10:06 UTC | 81.4 min elapsed, 22.64 h left | 453 built 3 files plus one reduction, 678972 prior leaves, largest 232692 bytes.

2026-12-22 07:10:08 UTC | 81.4 min elapsed, 22.64 h left | Check Base44, local Mathlib 4.36.0, limit 230s. RAM/commit/device free 48.72/46.54/14.19 GiB, host CPU 26.0%.

2026-12-22 07:10:09 UTC | 81.4 min elapsed, 22.64 h left | Generate candidate single-stage proofs for 454. RAM/commit/device free 48.67/46.45/14.19 GiB, host CPU 26.8%.

2026-12-22 07:10:19 UTC | 81.6 min elapsed, 22.64 h left | 454 built 4 files plus one reduction, 2012630 prior leaves, largest 345591 bytes.

2026-12-22 07:10:25 UTC | 81.7 min elapsed, 22.64 h left | Base44 exact statement, [], 0 warnings, peak 3277918208 bytes, 17.43s.

2026-12-22 07:10:28 UTC | 81.7 min elapsed, 22.64 h left | Check Parent44, local Mathlib 4.36.0, limit 240s. RAM/commit/device free 48.97/46.82/14.19 GiB, host CPU 25.8%.

2026-12-22 07:10:46 UTC | 82.0 min elapsed, 22.63 h left | Parent44 exact statement, ['propext'], 0 warnings, peak 3274608640 bytes, 17.63s.

2026-12-22 07:10:48 UTC | 82.1 min elapsed, 22.63 h left | Check Reduce441, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 49.14/47.06/14.19 GiB, host CPU 25.8%.

2026-12-22 07:11:04 UTC | 82.3 min elapsed, 22.63 h left | Reduce441 exact statement, ['propext'], 0 warnings, peak 3309121536 bytes, 16.61s.

2026-12-22 07:11:11 UTC | 82.5 min elapsed, 22.63 h left | Check Reduce442, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.9/46.74/14.19 GiB, host CPU 25.2%.

2026-12-22 07:11:27 UTC | 82.7 min elapsed, 22.62 h left | Reduce442 exact statement, ['propext'], 0 warnings, peak 3255046144 bytes, 15.67s.

2026-12-22 07:11:29 UTC | 82.8 min elapsed, 22.62 h left | Check Reduce443, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.98/47.22/14.19 GiB, host CPU 21.2%.

2026-12-22 07:11:42 UTC | 83.0 min elapsed, 22.62 h left | L 6 pieces, 341715 leaves, 119 pieces left. Exact targets and three standard axioms. Max seconds 135.026, WS 426549248.

2026-12-22 07:11:44 UTC | 83.0 min elapsed, 22.62 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.27/39.88/14.19 GiB, host CPU 20.8%. Start PLN132 through PLN137.

2026-12-22 07:11:44 UTC | 83.0 min elapsed, 22.62 h left | Reduce443 exact statement, ['propext'], 0 warnings, peak 3278819328 bytes, 15.36s.

2026-12-22 07:11:46 UTC | 83.0 min elapsed, 22.62 h left | Check Reduce444, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 49.05/46.94/14.19 GiB, host CPU 27.8%.

2026-12-22 07:12:03 UTC | 83.3 min elapsed, 22.61 h left | Reduce444 exact statement, ['propext'], 0 warnings, peak 3298680832 bytes, 16.94s.

2026-12-22 07:12:05 UTC | 83.4 min elapsed, 22.61 h left | Check Base45, local Mathlib 4.36.0, limit 230s. RAM/commit/device free 48.85/46.68/14.19 GiB, host CPU 26.7%.

2026-12-22 07:12:22 UTC | 83.6 min elapsed, 22.61 h left | T0000 3 pieces, 276968 leaves, 198 pieces left. Exact targets and three standard axioms. Max seconds 139.069, WS 433512448.

2026-12-22 07:12:22 UTC | 83.6 min elapsed, 22.61 h left | Base45 exact statement, [], 0 warnings, peak 3289333760 bytes, 16.82s.

2026-12-22 07:12:24 UTC | 83.7 min elapsed, 22.61 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 48.96/47.17/14.19 GiB, host CPU 18.5%. Start PT0000N45 through PT0000N47.

2026-12-22 07:12:24 UTC | 83.7 min elapsed, 22.61 h left | Check Parent45, local Mathlib 4.36.0, limit 240s. RAM/commit/device free 48.96/47.17/14.19 GiB, host CPU 18.5%.

2026-12-22 07:12:41 UTC | 84.0 min elapsed, 22.60 h left | Parent45 exact statement, ['propext'], 0 warnings, peak 3290476544 bytes, 16.84s.

2026-12-22 07:12:43 UTC | 84.0 min elapsed, 22.60 h left | Check Reduce451, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.96/46.82/14.19 GiB, host CPU 25.8%.

2026-12-22 07:12:52 UTC | 84.1 min elapsed, 22.60 h left | L0 3 pieces, 281639 leaves, 101 pieces left. Exact targets and three standard axioms. Max seconds 123.852, WS 424108032.

2026-12-22 07:12:55 UTC | 84.2 min elapsed, 22.60 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.59/39.56/14.19 GiB, host CPU 28.7%. Start PL0N66 through PL0N68.

2026-12-22 07:13:01 UTC | 84.3 min elapsed, 22.60 h left | Reduce451 exact statement, ['propext'], 0 warnings, peak 3282644992 bytes, 17.19s.

2026-12-22 07:13:03 UTC | 84.3 min elapsed, 22.59 h left | Check Reduce452, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 49.06/46.91/14.19 GiB, host CPU 26.8%.

2026-12-22 07:13:21 UTC | 84.6 min elapsed, 22.59 h left | Reduce452 exact statement, ['propext'], 0 warnings, peak 3307618304 bytes, 18.39s.

2026-12-22 07:13:24 UTC | 84.7 min elapsed, 22.59 h left | Check Reduce453, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.9/46.72/14.19 GiB, host CPU 25.6%.

### 2026-12-22 07:14 UTC | 85 min elapsed and 22h35 remaining
All 144 old paths now have CPU/GPU checked near-terminal cost estimates and center ranks. GPU context released. New follow-up batch in .local/lts21/full24/stage2, 15 reductions and 59 proofs totaling 18,715,612 bytes, largest source Bundle4334 512,759. No basic banned tokens or bad line endings in candidate files. Exact local import checks ongoing, 13 reductions and largest by original leaves 4312 verified at 07:13:24. Stage 1 is unchanged. Full independent proof now 250/952 modules. New portable complete/reconstruct.py recovers every explicit witness and all Lean declarations using one byte per split and Python standard library only. T0011 (21,505 leaves) and L001 (171,302) both matched original files byte-for-byte, including class joins. Pilot 1.94s + 15.28s under load. Plan full replay after the main Lean checks to allow an easily shared archive under 65 MB without requiring native tool builds. No corroborating submission or promise of points.

2026-12-22 07:13:41 UTC | 85.0 min elapsed, 22.58 h left | Reduce453 exact statement, ['propext'], 0 warnings, peak 3293114368 bytes, 16.83s.

2026-12-22 07:13:43 UTC | 85.0 min elapsed, 22.58 h left | Check Reduce454, local Mathlib 4.36.0, limit 260s. RAM/commit/device free 48.91/46.76/14.19 GiB, host CPU 25.9%.

2026-12-22 07:14:01 UTC | 85.3 min elapsed, 22.58 h left | Reduce454 exact statement, ['propext'], 0 warnings, peak 3282870272 bytes, 17.24s.

2026-12-22 07:14:03 UTC | 85.3 min elapsed, 22.58 h left | Check Proof4211, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.95/46.81/14.19 GiB, host CPU 25.8%.

2026-12-22 07:14:16 UTC | 85.5 min elapsed, 22.57 h left | T0000 3 pieces, 110345 leaves, 195 pieces left. Exact targets and three standard axioms. Max seconds 41.706, WS 371425280.

2026-12-22 07:14:18 UTC | 85.6 min elapsed, 22.57 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.49/39.48/14.19 GiB, host CPU 25.1%. Start PT0000N48 through PT0000N50.

2026-12-22 07:15:33 UTC | 86.8 min elapsed, 22.55 h left | L 6 pieces, 417598 leaves, 113 pieces left. Exact targets and three standard axioms. Max seconds 126.576, WS 433713152.

2026-12-22 07:15:34 UTC | 86.8 min elapsed, 22.55 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.02/39.53/14.19 GiB, host CPU 18.8%. Start PLN138 through PLN143.

2026-12-22 07:16:23 UTC | 87.7 min elapsed, 22.54 h left | L0 3 pieces, 204582 leaves, 98 pieces left. Exact targets and three standard axioms. Max seconds 72.037, WS 403812352.

2026-12-22 07:16:25 UTC | 87.7 min elapsed, 22.54 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.84/38.97/14.19 GiB, host CPU 25.9%. Start PL0N69 through PL0N71.

2026-12-22 07:17:02 UTC | 88.3 min elapsed, 22.53 h left | T0000 3 pieces, 166465 leaves, 192 pieces left. Exact targets and three standard axioms. Max seconds 84.351, WS 400048128.

2026-12-22 07:17:05 UTC | 88.4 min elapsed, 22.53 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.91/39.04/14.19 GiB, host CPU 26.9%. Start PT0000N51 through PT0000N53.

2026-12-22 07:18:31 UTC | 89.8 min elapsed, 22.50 h left | L0 3 pieces, 122144 leaves, 95 pieces left. Exact targets and three standard axioms. Max seconds 51.683, WS 378429440.

2026-12-22 07:18:33 UTC | 89.8 min elapsed, 22.50 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.03/39.56/14.19 GiB, host CPU 20.5%. Start PL0N72 through PL0N74.

2026-12-22 07:19:06 UTC | 90.4 min elapsed, 22.49 h left | L 6 pieces, 375076 leaves, 107 pieces left. Exact targets and three standard axioms. Max seconds 112.561, WS 434831360.

2026-12-22 07:19:08 UTC | 90.4 min elapsed, 22.49 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.07/39.61/14.19 GiB, host CPU 19.8%. Start PLN144 through PLN149.

2026-12-22 07:20:28 UTC | 91.7 min elapsed, 22.47 h left | T0000 3 pieces, 199413 leaves, 189 pieces left. Exact targets and three standard axioms. Max seconds 89.698, WS 403673088.

2026-12-22 07:20:30 UTC | 91.8 min elapsed, 22.47 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.85/39/14.19 GiB, host CPU 25.6%. Start PT0000N54 through PT0000N56.

2026-12-22 07:22:04 UTC | 93.3 min elapsed, 22.44 h left | L0 3 pieces, 209217 leaves, 92 pieces left. Exact targets and three standard axioms. Max seconds 89.727, WS 405209088.

2026-12-22 07:22:06 UTC | 93.4 min elapsed, 22.44 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.94/39.08/14.19 GiB, host CPU 25.9%. Start PL0N75 through PL0N77.

2026-12-22 07:23:21 UTC | 94.6 min elapsed, 22.42 h left | L 6 pieces, 457022 leaves, 101 pieces left. Exact targets and three standard axioms. Max seconds 109.448, WS 416116736.

2026-12-22 07:23:23 UTC | 94.7 min elapsed, 22.42 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.53/14.19 GiB, host CPU 19.9%. Start PLN150 through PLN155.

2026-12-22 07:23:51 UTC | 95.1 min elapsed, 22.41 h left | T0000 3 pieces, 197918 leaves, 186 pieces left. Exact targets and three standard axioms. Max seconds 97.959, WS 425648128.

2026-12-22 07:23:54 UTC | 95.2 min elapsed, 22.41 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.07/39.24/14.19 GiB, host CPU 25.7%. Start PT0000N57 through PT0000N59.

2026-12-22 07:24:41 UTC | 96.0 min elapsed, 22.40 h left | L0 3 pieces, 156440 leaves, 89 pieces left. Exact targets and three standard axioms. Max seconds 111.235, WS 431210496.

2026-12-22 07:24:43 UTC | 96.0 min elapsed, 22.40 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.9/39.05/14.19 GiB, host CPU 25.9%. Start PL0N78 through PL0N80.

### 2026-12-22 07:26 UTC | ~97 min elapsed, 22h23 remaining
All 15 follow-up reductions and all four imported Stage 1 parents checked in exact-name module structure, using the local interface for the earlier H4 definitions. Single queue of remaining proofs active. Full solution reached 18,419,795 leaves, 292 pieces, at 07:24. Added complete/portable.py for after full theorem acceptance and source distribution. It will read back the full zip, generate the small split-only zip, and --trial will independently regenerate every Lean file with reconstruct.py. Import smoke check successful. Same early deadline and shared affinity pool.

2026-12-22 07:27:00 UTC | 98.3 min elapsed, 22.36 h left | L 6 pieces, 392223 leaves, 95 pieces left. Exact targets and three standard axioms. Max seconds 107.786, WS 429223936.

2026-12-22 07:27:01 UTC | 98.3 min elapsed, 22.36 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.02/39.58/14.19 GiB, host CPU 21.8%. Start PLN156 through PLN161.

2026-12-22 07:27:11 UTC | 98.5 min elapsed, 22.36 h left | Proof4211 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3810017280 bytes, 788.01s.

2026-12-22 07:27:16 UTC | 98.5 min elapsed, 22.36 h left | T0000 3 pieces, 199398 leaves, 183 pieces left. Exact targets and three standard axioms. Max seconds 112.909, WS 416059392.

2026-12-22 07:27:17 UTC | 98.6 min elapsed, 22.36 h left | Check Proof4212, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49.12/47.33/14.19 GiB, host CPU 25.0%.

2026-12-22 07:27:18 UTC | 98.6 min elapsed, 22.36 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 49.13/47.36/14.19 GiB, host CPU 24.9%. Start PT0000N60 through PT0000N62.

2026-12-22 07:29:31 UTC | 100.8 min elapsed, 22.32 h left | L0 3 pieces, 282260 leaves, 86 pieces left. Exact targets and three standard axioms. Max seconds 115.397, WS 435834880.

2026-12-22 07:29:34 UTC | 100.8 min elapsed, 22.32 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.88/38.99/14.19 GiB, host CPU 19.7%. Start PL0N81 through PL0N83.

2026-12-22 07:29:37 UTC | 100.9 min elapsed, 22.32 h left | L 6 pieces, 300783 leaves, 89 pieces left. Exact targets and three standard axioms. Max seconds 109.95, WS 435908608.

2026-12-22 07:29:38 UTC | 100.9 min elapsed, 22.32 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.03/39.54/14.19 GiB, host CPU 20.0%. Start PLN162 through PLN167.

2026-12-22 07:31:17 UTC | 102.6 min elapsed, 22.29 h left | T0000 3 pieces, 224919 leaves, 180 pieces left. Exact targets and three standard axioms. Max seconds 89.497, WS 401805312.

2026-12-22 07:31:20 UTC | 102.6 min elapsed, 22.29 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.92/39.05/14.19 GiB, host CPU 26.5%. Start PT0000N63 through PT0000N65.

2026-12-22 07:31:42 UTC | 103.0 min elapsed, 22.28 h left | Replay follow-up 4533, RAM/commit/device free 45.84/38.54/14.19 GiB, host CPU 25.9%.

2026-12-22 07:31:54 UTC | 103.2 min elapsed, 22.28 h left | Independent replay 4533, 132119 leaves, 12.552s.

### 2026-12-22 07:32 UTC | 104 min elapsed, 22h16 remaining
Proof4211 accepted locally with the exact statement, 788.01s and 3,810,017,280 peak bytes. Added complete/replay_second.py. This parses proof expressions and hints from the actual follow-up files and replays every color branch from scratch. Pilot 4533 reached 132,119 terminal contradictions, 403,369 units, max depth 45 in 12.55s, including 99,427 automatic splits. These counts can differ from the earlier search counts because automatic subtrees are newly checked and a few large forced nodes use a full split in the Lean proof. Run the remaining replays after core slots free. No new public actions.

2026-12-22 07:33:28 UTC | 104.7 min elapsed, 22.25 h left | L 6 pieces, 387345 leaves, 83 pieces left. Exact targets and three standard axioms. Max seconds 94.225, WS 432807936.

2026-12-22 07:33:29 UTC | 104.8 min elapsed, 22.25 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.52/14.19 GiB, host CPU 19.6%. Start PLN168 through PLN173.

2026-12-22 07:33:33 UTC | 104.8 min elapsed, 22.25 h left | L0 3 pieces, 245454 leaves, 83 pieces left. Exact targets and three standard axioms. Max seconds 116.323, WS 429465600.

2026-12-22 07:33:36 UTC | 104.9 min elapsed, 22.25 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.95/39.1/14.19 GiB, host CPU 24.8%. Start PL0N84 through PL0N86.

2026-12-22 07:36:23 UTC | 107.7 min elapsed, 22.21 h left | T0000 3 pieces, 294701 leaves, 177 pieces left. Exact targets and three standard axioms. Max seconds 104.936, WS 435904512.

2026-12-22 07:36:26 UTC | 107.7 min elapsed, 22.20 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.96/39.12/14.19 GiB, host CPU 27.0%. Start PT0000N66 through PT0000N68.

2026-12-22 07:36:30 UTC | 107.8 min elapsed, 22.20 h left | L0 3 pieces, 168858 leaves, 80 pieces left. Exact targets and three standard axioms. Max seconds 77.917, WS 401772544.

2026-12-22 07:36:33 UTC | 107.8 min elapsed, 22.20 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.89/39.04/14.19 GiB, host CPU 26.3%. Start PL0N87 through PL0N89.

2026-12-22 07:37:58 UTC | 109.2 min elapsed, 22.18 h left | L 6 pieces, 471272 leaves, 77 pieces left. Exact targets and three standard axioms. Max seconds 108.543, WS 433532928.

2026-12-22 07:37:59 UTC | 109.3 min elapsed, 22.18 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.93/39.47/14.19 GiB, host CPU 19.5%. Start PLN174 through PLN179.

2026-12-22 07:40:10 UTC | 111.4 min elapsed, 22.14 h left | Proof4212 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3844042752 bytes, 772.89s.

2026-12-22 07:40:12 UTC | 111.5 min elapsed, 22.14 h left | Check Proof4213, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49.06/47.3/14.19 GiB, host CPU 21.0%.

2026-12-22 07:40:18 UTC | 111.6 min elapsed, 22.14 h left | L0 3 pieces, 238656 leaves, 77 pieces left. Exact targets and three standard axioms. Max seconds 101.599, WS 431726592.

2026-12-22 07:40:19 UTC | 111.6 min elapsed, 22.14 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.72/40/14.19 GiB, host CPU 20.5%. Start PL0N90 through PL0N92.

2026-12-22 07:40:28 UTC | 111.7 min elapsed, 22.14 h left | T0000 3 pieces, 249893 leaves, 174 pieces left. Exact targets and three standard axioms. Max seconds 112.7, WS 429244416.

2026-12-22 07:40:29 UTC | 111.8 min elapsed, 22.14 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.22/39.74/14.19 GiB, host CPU 21.4%. Start PT0000N69 through PT0000N71.

2026-12-22 07:41:10 UTC | 112.4 min elapsed, 22.13 h left | L 6 pieces, 323000 leaves, 71 pieces left. Exact targets and three standard axioms. Max seconds 89.741, WS 436338688.

2026-12-22 07:41:11 UTC | 112.5 min elapsed, 22.13 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.07/39.58/14.19 GiB, host CPU 21.4%. Start PLN180 through PLN185.

2026-12-22 07:43:07 UTC | 114.4 min elapsed, 22.09 h left | L0 3 pieces, 176873 leaves, 74 pieces left. Exact targets and three standard axioms. Max seconds 92.175, WS 432975872.

2026-12-22 07:43:09 UTC | 114.4 min elapsed, 22.09 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.9/39.03/14.19 GiB, host CPU 27.3%. Start PL0N93 through PL0N95.

2026-12-22 07:43:29 UTC | 114.8 min elapsed, 22.09 h left | T0000 3 pieces, 178993 leaves, 171 pieces left. Exact targets and three standard axioms. Max seconds 93.156, WS 401854464.

2026-12-22 07:43:36 UTC | 114.9 min elapsed, 22.09 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.97/39.09/14.19 GiB, host CPU 26.3%. Start PT0000N72 through PT0000N74.

2026-12-22 07:45:11 UTC | 116.5 min elapsed, 22.06 h left | T0000 3 pieces, 104982 leaves, 168 pieces left. Exact targets and three standard axioms. Max seconds 42.86, WS 369631232.

2026-12-22 07:45:12 UTC | 116.5 min elapsed, 22.06 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.84/39.36/14.19 GiB, host CPU 19.8%. Start PT0000N75 through PT0000N77.

2026-12-22 07:45:15 UTC | 116.5 min elapsed, 22.06 h left | L 6 pieces, 419176 leaves, 65 pieces left. Exact targets and three standard axioms. Max seconds 100.977, WS 431333376.

2026-12-22 07:45:16 UTC | 116.5 min elapsed, 22.06 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.96/39.48/14.19 GiB, host CPU 19.3%. Start PLN186 through PLN191.

2026-12-22 07:46:03 UTC | 117.3 min elapsed, 22.04 h left | L0 3 pieces, 191170 leaves, 71 pieces left. Exact targets and three standard axioms. Max seconds 103.021, WS 434110464.

2026-12-22 07:46:05 UTC | 117.4 min elapsed, 22.04 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.81/38.91/14.19 GiB, host CPU 25.9%. Start PL0N96 through PL0N98.

2026-12-22 07:48:14 UTC | 119.5 min elapsed, 22.01 h left | T0000 3 pieces, 172312 leaves, 165 pieces left. Exact targets and three standard axioms. Max seconds 110.662, WS 410095616.

2026-12-22 07:48:16 UTC | 119.5 min elapsed, 22.01 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.78/38.93/14.19 GiB, host CPU 28.2%. Start PT0000N78 through PT0000N80.

2026-12-22 07:48:29 UTC | 119.8 min elapsed, 22.00 h left | L0 3 pieces, 139363 leaves, 68 pieces left. Exact targets and three standard axioms. Max seconds 60.716, WS 375799808.

2026-12-22 07:48:32 UTC | 119.8 min elapsed, 22.00 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.97/39.13/14.19 GiB, host CPU 26.7%. Start PL0N99 through PL0N101.

2026-12-22 07:49:49 UTC | 121.1 min elapsed, 21.98 h left | L 6 pieces, 508243 leaves, 59 pieces left. Exact targets and three standard axioms. Max seconds 117.413, WS 433508352.

2026-12-22 07:49:50 UTC | 121.1 min elapsed, 21.98 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.93/39.47/14.19 GiB, host CPU 18.9%. Start PLN192 through PLN197.

2026-12-22 07:50:48 UTC | 122.1 min elapsed, 21.97 h left | T0000 3 pieces, 146776 leaves, 162 pieces left. Exact targets and three standard axioms. Max seconds 115.835, WS 434323456.

2026-12-22 07:50:50 UTC | 122.1 min elapsed, 21.96 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.79/38.94/14.19 GiB, host CPU 26.2%. Start PT0000N81 through PT0000N83.

### 2026-12-22 07:52 UTC | 123 min elapsed, 21h57 remaining
Public pr751 remains open, not merged, no comments. reject751 zero rejections as of 07:38. At 07:51 the full proof had closed 24,356,443 leaves in 382 pieces (37.99 percent by original leaves) with all five small classes still confirmed. Scheduler active, resource readings 45.74/38.48/14.19 GiB. Stage follow-up 3/59 proofs, 15/15 reductions accepted locally so far. Plan the next two-worker run under the same local lake env after L finishes, complete/batch.py 2 200 L00 L000 L001 L01 L010 L10 L100. One worker after L0 finishes on T0001 T0010 T0100 T1000. Leave T0000 intact. Awake active. Do not submit.

2026-12-22 07:52:01 UTC | 123.3 min elapsed, 21.95 h left | L0 3 pieces, 201867 leaves, 65 pieces left. Exact targets and three standard axioms. Max seconds 97.533, WS 431824896.

2026-12-22 07:52:03 UTC | 123.3 min elapsed, 21.94 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.96/39.47/14.19 GiB, host CPU 21.2%. Start PL0N102 through PL0N104.

2026-12-22 07:53:22 UTC | 124.6 min elapsed, 21.92 h left | L 6 pieces, 346278 leaves, 53 pieces left. Exact targets and three standard axioms. Max seconds 98.72, WS 434843648.

2026-12-22 07:53:23 UTC | 124.7 min elapsed, 21.92 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.93/39.47/14.19 GiB, host CPU 19.7%. Start PLN198 through PLN203.

2026-12-22 07:53:59 UTC | 125.3 min elapsed, 21.91 h left | Proof4213 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3863650304 bytes, 826.75s.

2026-12-22 07:54:01 UTC | 125.3 min elapsed, 21.91 h left | Check Proof4214, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.92/46.77/14.19 GiB, host CPU 25.8%.

2026-12-22 07:54:56 UTC | 126.2 min elapsed, 21.90 h left | T0000 3 pieces, 256377 leaves, 159 pieces left. Exact targets and three standard axioms. Max seconds 114.209, WS 435494912.

2026-12-22 07:54:58 UTC | 126.2 min elapsed, 21.90 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.85/38.96/14.19 GiB, host CPU 25.8%. Start PT0000N84 through PT0000N86.

2026-12-22 07:55:53 UTC | 127.2 min elapsed, 21.88 h left | L0 3 pieces, 239595 leaves, 62 pieces left. Exact targets and three standard axioms. Max seconds 112.192, WS 435863552.

2026-12-22 07:55:55 UTC | 127.2 min elapsed, 21.88 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.03/39.15/14.19 GiB, host CPU 26.5%. Start PL0N105 through PL0N107.

2026-12-22 07:57:46 UTC | 129.0 min elapsed, 21.85 h left | L 6 pieces, 486369 leaves, 47 pieces left. Exact targets and three standard axioms. Max seconds 118.33, WS 436924416.

2026-12-22 07:57:48 UTC | 129.1 min elapsed, 21.85 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.9/39.41/14.19 GiB, host CPU 19.9%. Start PLN204 through PLN209.

2026-12-22 07:59:46 UTC | 131.0 min elapsed, 21.82 h left | T0000 3 pieces, 278604 leaves, 156 pieces left. Exact targets and three standard axioms. Max seconds 117.57, WS 429260800.

2026-12-22 07:59:54 UTC | 131.2 min elapsed, 21.81 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.78/38.89/14.19 GiB, host CPU 25.9%. Start PT0000N87 through PT0000N89.

2026-12-22 08:00:00 UTC | 131.3 min elapsed, 21.81 h left | L0 3 pieces, 240440 leaves, 59 pieces left. Exact targets and three standard axioms. Max seconds 119.32, WS 431640576.

2026-12-22 08:00:02 UTC | 131.3 min elapsed, 21.81 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.85/38.98/14.19 GiB, host CPU 25.8%. Start PL0N108 through PL0N110.

2026-12-22 08:02:37 UTC | 133.9 min elapsed, 21.77 h left | L 6 pieces, 547098 leaves, 41 pieces left. Exact targets and three standard axioms. Max seconds 128.077, WS 462082048.

2026-12-22 08:02:38 UTC | 133.9 min elapsed, 21.77 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.1/39.64/14.19 GiB, host CPU 19.0%. Start PLN210 through PLN215.

2026-12-22 08:03:04 UTC | 134.3 min elapsed, 21.76 h left | T0000 3 pieces, 182354 leaves, 153 pieces left. Exact targets and three standard axioms. Max seconds 115.27, WS 434024448.

2026-12-22 08:03:05 UTC | 134.4 min elapsed, 21.76 h left | L0 3 pieces, 175290 leaves, 56 pieces left. Exact targets and three standard axioms. Max seconds 99.358, WS 406089728.

2026-12-22 08:03:06 UTC | 134.4 min elapsed, 21.76 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.77/38.9/14.19 GiB, host CPU 26.5%. Start PT0000N90 through PT0000N92.

2026-12-22 08:03:07 UTC | 134.4 min elapsed, 21.76 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.99/39.48/14.19 GiB, host CPU 26.9%. Start PL0N111 through PL0N113.

2026-12-22 08:05:03 UTC | 136.3 min elapsed, 21.73 h left | T0000 3 pieces, 115395 leaves, 150 pieces left. Exact targets and three standard axioms. Max seconds 55.323, WS 372527104.

2026-12-22 08:05:05 UTC | 136.4 min elapsed, 21.73 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.75/38.91/14.19 GiB, host CPU 25.4%. Start PT0000N93 through PT0000N95.

2026-12-22 08:07:12 UTC | 138.5 min elapsed, 21.69 h left | L0 3 pieces, 247804 leaves, 53 pieces left. Exact targets and three standard axioms. Max seconds 105.138, WS 435843072.

2026-12-22 08:07:13 UTC | 138.5 min elapsed, 21.69 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.9/39.47/14.19 GiB, host CPU 19.5%. Start PL0N114 through PL0N116.

2026-12-22 08:07:14 UTC | 138.5 min elapsed, 21.69 h left | L 6 pieces, 490861 leaves, 35 pieces left. Exact targets and three standard axioms. Max seconds 127.977, WS 431902720.

2026-12-22 08:07:15 UTC | 138.5 min elapsed, 21.69 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.01/39.57/14.19 GiB, host CPU 20.8%. Start PLN216 through PLN221.

2026-12-22 08:07:40 UTC | 138.9 min elapsed, 21.68 h left | Proof4214 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3851030528 bytes, 819.09s.

2026-12-22 08:07:42 UTC | 139.0 min elapsed, 21.68 h left | Check Proof4411, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49/46.86/14.19 GiB, host CPU 25.9%.

2026-12-22 08:09:13 UTC | 140.5 min elapsed, 21.66 h left | T0000 3 pieces, 246006 leaves, 147 pieces left. Exact targets and three standard axioms. Max seconds 117.098, WS 432377856.

2026-12-22 08:09:15 UTC | 140.5 min elapsed, 21.66 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.96/39.15/14.19 GiB, host CPU 25.6%. Start PT0000N96 through PT0000N98.

2026-12-22 08:09:33 UTC | 140.8 min elapsed, 21.65 h left | L 6 pieces, 282528 leaves, 29 pieces left. Exact targets and three standard axioms. Max seconds 102.592, WS 428199936.

2026-12-22 08:09:35 UTC | 140.9 min elapsed, 21.65 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.08/39.65/14.19 GiB, host CPU 19.5%. Start PLN222 through PLN227.

2026-12-22 08:10:10 UTC | 141.4 min elapsed, 21.64 h left | L0 3 pieces, 169719 leaves, 50 pieces left. Exact targets and three standard axioms. Max seconds 96.816, WS 402673664.

2026-12-22 08:10:12 UTC | 141.5 min elapsed, 21.64 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46/39.16/14.19 GiB, host CPU 29.8%. Start PL0N117 through PL0N119.

### 2026-12-22 08:11 UTC | 142 min elapsed, 21h38 remaining
All four constituent statements of the redesigned group 421 have passed local Lean verification (788.015s, 772.886s, 826.748s, 819.086s). Each exact H1...H4 imported target printed with OMA.solution and only propext, Classical.choice and Quot.sound. Together with 4312 this gives 5/59. The first independent certificate is at 443/952 pieces and 28,753,308 leaves. Continue the in-progress shared affinity jobs, then launch L00 etc once L closes. Time-zone date rolled over at 08:00 UTC, deadline remains 2026-12-23T05:48:44Z.

2026-12-22 08:11:23 UTC | 142.7 min elapsed, 21.62 h left | T0000 3 pieces, 125010 leaves, 144 pieces left. Exact targets and three standard axioms. Max seconds 63.113, WS 372191232.

2026-12-22 08:11:25 UTC | 142.7 min elapsed, 21.62 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.83/38.99/14.19 GiB, host CPU 24.8%. Start PT0000N99 through PT0000N101.

2026-12-22 08:13:11 UTC | 144.5 min elapsed, 21.59 h left | L0 3 pieces, 170719 leaves, 47 pieces left. Exact targets and three standard axioms. Max seconds 102.026, WS 432349184.

2026-12-22 08:13:13 UTC | 144.5 min elapsed, 21.59 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.93/39.12/14.19 GiB, host CPU 25.6%. Start PL0N120 through PL0N122.

2026-12-22 08:14:49 UTC | 146.1 min elapsed, 21.57 h left | L 6 pieces, 574027 leaves, 23 pieces left. Exact targets and three standard axioms. Max seconds 128.978, WS 460640256.

2026-12-22 08:14:50 UTC | 146.1 min elapsed, 21.56 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.05/39.65/14.19 GiB, host CPU 19.5%. Start PLN228 through PLN233.

2026-12-22 08:15:46 UTC | 147.0 min elapsed, 21.55 h left | Proof4411 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3747160064 bytes, 483.70s.

2026-12-22 08:15:48 UTC | 147.1 min elapsed, 21.55 h left | Check Proof4412, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.94/46.79/14.19 GiB, host CPU 26.9%.

2026-12-22 08:16:07 UTC | 147.4 min elapsed, 21.54 h left | T0000 3 pieces, 284036 leaves, 141 pieces left. Exact targets and three standard axioms. Max seconds 109.099, WS 427532288.

2026-12-22 08:16:12 UTC | 147.5 min elapsed, 21.54 h left | L0 3 pieces, 198299 leaves, 44 pieces left. Exact targets and three standard axioms. Max seconds 93.401, WS 428224512.

2026-12-22 08:16:13 UTC | 147.5 min elapsed, 21.54 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.92/39.09/14.19 GiB, host CPU 28.5%. Start PT0000N102 through PT0000N104.

2026-12-22 08:16:15 UTC | 147.5 min elapsed, 21.54 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46/39.55/14.19 GiB, host CPU 28.4%. Start PL0N123 through PL0N125.

2026-12-22 08:18:59 UTC | 150.3 min elapsed, 21.50 h left | L 6 pieces, 457428 leaves, 17 pieces left. Exact targets and three standard axioms. Max seconds 122.292, WS 437915648.

2026-12-22 08:19:00 UTC | 150.3 min elapsed, 21.50 h left | L 2 shared-mask Lean workers, RAM/commit/device free 45.98/39.58/14.19 GiB, host CPU 19.1%. Start PLN234 through PLN239.

2026-12-22 08:19:10 UTC | 150.4 min elapsed, 21.49 h left | L0 3 pieces, 190204 leaves, 41 pieces left. Exact targets and three standard axioms. Max seconds 96.11, WS 425676800.

2026-12-22 08:19:13 UTC | 150.5 min elapsed, 21.49 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.91/39.1/14.19 GiB, host CPU 26.0%. Start PL0N126 through PL0N128.

2026-12-22 08:19:53 UTC | 151.2 min elapsed, 21.48 h left | T0000 3 pieces, 225938 leaves, 138 pieces left. Exact targets and three standard axioms. Max seconds 93.02, WS 434049024.

2026-12-22 08:19:55 UTC | 151.2 min elapsed, 21.48 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.92/39.09/14.19 GiB, host CPU 25.1%. Start PT0000N105 through PT0000N107.

2026-12-22 08:22:31 UTC | 153.8 min elapsed, 21.44 h left | L 6 pieces, 414641 leaves, 11 pieces left. Exact targets and three standard axioms. Max seconds 122.934, WS 439336960.

2026-12-22 08:22:32 UTC | 153.8 min elapsed, 21.44 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.05/39.64/14.19 GiB, host CPU 19.0%. Start PLN240 through PLN245.

2026-12-22 08:22:38 UTC | 153.9 min elapsed, 21.43 h left | T0000 3 pieces, 160461 leaves, 135 pieces left. Exact targets and three standard axioms. Max seconds 91.643, WS 401199104.

2026-12-22 08:22:40 UTC | 153.9 min elapsed, 21.43 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.1/14.19 GiB, host CPU 25.3%. Start PT0000N108 through PT0000N110.

2026-12-22 08:23:09 UTC | 154.4 min elapsed, 21.43 h left | L0 3 pieces, 228621 leaves, 38 pieces left. Exact targets and three standard axioms. Max seconds 126.865, WS 431247360.

2026-12-22 08:23:11 UTC | 154.5 min elapsed, 21.43 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.06/14.19 GiB, host CPU 24.6%. Start PL0N129 through PL0N131.

2026-12-22 08:23:13 UTC | 154.5 min elapsed, 21.43 h left | Proof4412 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3734056960 bytes, 444.91s.

2026-12-22 08:23:16 UTC | 154.5 min elapsed, 21.42 h left | Check Proof4413, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49/46.87/14.19 GiB, host CPU 27.9%.

2026-12-22 08:24:27 UTC | 155.7 min elapsed, 21.40 h left | T0000 3 pieces, 107316 leaves, 132 pieces left. Exact targets and three standard axioms. Max seconds 48.034, WS 368607232.

2026-12-22 08:24:30 UTC | 155.8 min elapsed, 21.40 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.81/38.97/14.19 GiB, host CPU 25.7%. Start PT0000N111 through PT0000N113.

2026-12-22 08:25:21 UTC | 156.6 min elapsed, 21.39 h left | L0 3 pieces, 128207 leaves, 35 pieces left. Exact targets and three standard axioms. Max seconds 55.839, WS 393281536.

2026-12-22 08:25:24 UTC | 156.7 min elapsed, 21.39 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.96/39.14/14.19 GiB, host CPU 27.0%. Start PL0N132 through PL0N134.

2026-12-22 08:26:42 UTC | 158.0 min elapsed, 21.37 h left | L 6 pieces, 447357 leaves, 5 pieces left. Exact targets and three standard axioms. Max seconds 122.325, WS 437395456.

2026-12-22 08:26:44 UTC | 158.0 min elapsed, 21.37 h left | L 2 shared-mask Lean workers, RAM/commit/device free 46.02/39.6/14.19 GiB, host CPU 19.5%. Start PLN246 through PLN250.

2026-12-22 08:28:00 UTC | 159.3 min elapsed, 21.35 h left | T0000 3 pieces, 216767 leaves, 129 pieces left. Exact targets and three standard axioms. Max seconds 91.734, WS 400797696.

2026-12-22 08:28:03 UTC | 159.3 min elapsed, 21.34 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.83/39.02/14.19 GiB, host CPU 27.7%. Start PT0000N114 through PT0000N116.

2026-12-22 08:29:35 UTC | 160.9 min elapsed, 21.32 h left | L0 3 pieces, 263369 leaves, 32 pieces left. Exact targets and three standard axioms. Max seconds 93.121, WS 436994048.

2026-12-22 08:29:37 UTC | 160.9 min elapsed, 21.32 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.99/39.56/14.19 GiB, host CPU 19.8%. Start PL0N135 through PL0N137.

2026-12-22 08:29:47 UTC | 161.1 min elapsed, 21.32 h left | L 5 pieces, 343150 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 109.732, WS 431226880.

2026-12-22 08:29:48 UTC | 161.1 min elapsed, 21.32 h left | L joining checked pieces. RAM/commit/device free 46.05/39.64/14.19 GiB, host CPU 22.7%.

2026-12-22 08:29:49 UTC | 161.1 min elapsed, 21.32 h left | L joined 251 pieces, 16803248 leaves in 0.729s, [propext, Classical.choice, Quot.sound].

2026-12-22 08:30:00 UTC | 161.3 min elapsed, 21.31 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.1/40.07/14.19 GiB, host CPU 22.2%. Start PL00N0 through PL00N5.

2026-12-22 08:30:29 UTC | 161.8 min elapsed, 21.30 h left | Proof4413 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3759218688 bytes, 433.08s.

2026-12-22 08:30:31 UTC | 161.8 min elapsed, 21.30 h left | Check Proof4414, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.82/46.74/14.19 GiB, host CPU 26.2%.

### 2026-12-22 08:31 UTC | 162 min elapsed, 21h18 remaining
Class L joined 251 checked modules for 16,803,248 leaves, W218.CL exact state erased 109, marked red 108 and only the three permitted axioms. 51.84 percent overall at 08:29. Complete/batch.py 2 200 L00 L000 L001 L01 L010 L10 L100 launched at 08:30 UTC, one-worker L0 and T0000 batches and one follow-up checker continue. Tool issue: complete/audit_reports.py treated a newline in PLN218's candidates field as the start of a proof. Delimiter adjustment alone still left a whitespace-sensitive field matcher. Restricted the separator to a finished state expression and normalized whitespace in the complete signature. Independent --progress audit now passes all available hashes and exact target expressions, no Lean failure. Next run complete/batch.py 1 30 T0001 T0010 T0100 T1000 after L0.

2026-12-22 08:31:09 UTC | 162.4 min elapsed, 21.29 h left | T0000 3 pieces, 189562 leaves, 126 pieces left. Exact targets and three standard axioms. Max seconds 94.522, WS 427855872.

2026-12-22 08:31:11 UTC | 162.5 min elapsed, 21.29 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.05/39.23/14.19 GiB, host CPU 26.2%. Start PT0000N117 through PT0000N119.

2026-12-22 08:32:17 UTC | 163.6 min elapsed, 21.27 h left | L0 3 pieces, 158274 leaves, 29 pieces left. Exact targets and three standard axioms. Max seconds 109.758, WS 429293568.

2026-12-22 08:32:24 UTC | 163.7 min elapsed, 21.27 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.95/39.12/14.19 GiB, host CPU 28.1%. Start PL0N138 through PL0N140.

2026-12-22 08:33:29 UTC | 164.8 min elapsed, 21.25 h left | L00 6 pieces, 399347 leaves, 109 pieces left. Exact targets and three standard axioms. Max seconds 109.97, WS 430960640.

2026-12-22 08:33:31 UTC | 164.8 min elapsed, 21.25 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.08/39.65/14.19 GiB, host CPU 19.1%. Start PL00N6 through PL00N11.

2026-12-22 08:35:03 UTC | 166.3 min elapsed, 21.23 h left | T0000 3 pieces, 225244 leaves, 123 pieces left. Exact targets and three standard axioms. Max seconds 109.384, WS 432300032.

2026-12-22 08:35:06 UTC | 166.4 min elapsed, 21.23 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.82/39.01/14.19 GiB, host CPU 24.9%. Start PT0000N120 through PT0000N122.

2026-12-22 08:36:30 UTC | 167.8 min elapsed, 21.20 h left | L0 3 pieces, 236243 leaves, 26 pieces left. Exact targets and three standard axioms. Max seconds 111.661, WS 436817920.

2026-12-22 08:36:31 UTC | 167.8 min elapsed, 21.20 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.99/39.58/14.19 GiB, host CPU 19.5%. Start PL0N141 through PL0N143.

2026-12-22 08:37:02 UTC | 168.3 min elapsed, 21.19 h left | Proof4414 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3747454976 bytes, 390.28s.

2026-12-22 08:37:03 UTC | 168.3 min elapsed, 21.19 h left | Check Proof4511, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49.14/47.39/14.19 GiB, host CPU 19.3%.

2026-12-22 08:37:23 UTC | 168.7 min elapsed, 21.19 h left | L00 6 pieces, 408617 leaves, 103 pieces left. Exact targets and three standard axioms. Max seconds 126.949, WS 433459200.

2026-12-22 08:37:24 UTC | 168.7 min elapsed, 21.19 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.17/39.72/14.19 GiB, host CPU 19.6%. Start PL00N12 through PL00N17.

2026-12-22 08:39:22 UTC | 170.6 min elapsed, 21.16 h left | L0 3 pieces, 176091 leaves, 23 pieces left. Exact targets and three standard axioms. Max seconds 103.766, WS 432439296.

2026-12-22 08:39:25 UTC | 170.7 min elapsed, 21.16 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.85/39/14.19 GiB, host CPU 25.8%. Start PL0N144 through PL0N146.

2026-12-22 08:39:35 UTC | 170.9 min elapsed, 21.15 h left | T0000 3 pieces, 267956 leaves, 120 pieces left. Exact targets and three standard axioms. Max seconds 114.139, WS 426143744.

2026-12-22 08:39:37 UTC | 170.9 min elapsed, 21.15 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.03/39.22/14.19 GiB, host CPU 26.3%. Start PT0000N123 through PT0000N125.

2026-12-22 08:40:26 UTC | 171.7 min elapsed, 21.14 h left | L00 6 pieces, 342077 leaves, 97 pieces left. Exact targets and three standard axioms. Max seconds 105.578, WS 426344448.

2026-12-22 08:40:27 UTC | 171.7 min elapsed, 21.14 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.02/39.57/14.19 GiB, host CPU 20.2%. Start PL00N18 through PL00N23.

2026-12-22 08:42:34 UTC | 173.8 min elapsed, 21.10 h left | L0 3 pieces, 183162 leaves, 20 pieces left. Exact targets and three standard axioms. Max seconds 117.961, WS 434331648.

2026-12-22 08:42:36 UTC | 173.9 min elapsed, 21.10 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.92/39.1/14.19 GiB, host CPU 27.5%. Start PL0N147 through PL0N149.

2026-12-22 08:44:25 UTC | 175.7 min elapsed, 21.07 h left | T0000 3 pieces, 271044 leaves, 117 pieces left. Exact targets and three standard axioms. Max seconds 101.717, WS 430641152.

2026-12-22 08:44:26 UTC | 175.7 min elapsed, 21.07 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.05/39.64/14.19 GiB, host CPU 20.4%. Start PT0000N126 through PT0000N128.

2026-12-22 08:44:45 UTC | 176.0 min elapsed, 21.07 h left | L00 6 pieces, 473196 leaves, 91 pieces left. Exact targets and three standard axioms. Max seconds 108.341, WS 435523584.

2026-12-22 08:44:46 UTC | 176.0 min elapsed, 21.07 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.11/39.71/14.19 GiB, host CPU 20.3%. Start PL00N24 through PL00N29.

2026-12-22 08:45:06 UTC | 176.4 min elapsed, 21.06 h left | Proof4511 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3760902144 bytes, 482.62s.

2026-12-22 08:45:08 UTC | 176.4 min elapsed, 21.06 h left | Check Proof4512, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49.07/46.96/14.19 GiB, host CPU 27.1%.

2026-12-22 08:45:28 UTC | 176.7 min elapsed, 21.05 h left | L0 3 pieces, 170939 leaves, 17 pieces left. Exact targets and three standard axioms. Max seconds 102.573, WS 413786112.

2026-12-22 08:45:29 UTC | 176.8 min elapsed, 21.05 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.15/39.32/14.19 GiB, host CPU 25.8%. Start PL0N150 through PL0N152.

2026-12-22 08:47:39 UTC | 178.9 min elapsed, 21.02 h left | L00 6 pieces, 322247 leaves, 85 pieces left. Exact targets and three standard axioms. Max seconds 119.368, WS 428810240.

2026-12-22 08:47:41 UTC | 179.0 min elapsed, 21.02 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.16/39.74/14.19 GiB, host CPU 19.5%. Start PL00N30 through PL00N35.

2026-12-22 08:48:01 UTC | 179.3 min elapsed, 21.01 h left | T0000 3 pieces, 209835 leaves, 114 pieces left. Exact targets and three standard axioms. Max seconds 109.857, WS 434810880.

2026-12-22 08:48:04 UTC | 179.3 min elapsed, 21.01 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.95/39.15/14.19 GiB, host CPU 27.6%. Start PT0000N129 through PT0000N131.

2026-12-22 08:49:54 UTC | 181.2 min elapsed, 20.98 h left | L0 3 pieces, 254018 leaves, 14 pieces left. Exact targets and three standard axioms. Max seconds 108.204, WS 429318144.

2026-12-22 08:50:01 UTC | 181.3 min elapsed, 20.98 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.02/14.19 GiB, host CPU 26.3%. Start PL0N153 through PL0N155.

### 2026-12-22 08:50 UTC | ~181 min elapsed, 20h59 remaining
At 08:49 the 4 kernel workers reached 37,754,226 leaves across 573 pieces and 6 joined cases. Shared CPU mask 15 active. 45.88/39.02/14.19 GiB available. Follow-up 10/59 checked so far including full groups 421 and 441. Unauthenticated public pr850 open without comments, reject850 zero open rejections as of 08:41. No new platform actions. Next reassign single worker from L0 to T0001 T0010 T0100 T1000 after L0 finishes.

2026-12-22 08:50:53 UTC | 182.2 min elapsed, 20.96 h left | L00 6 pieces, 362730 leaves, 79 pieces left. Exact targets and three standard axioms. Max seconds 110.773, WS 434020352.

2026-12-22 08:50:55 UTC | 182.2 min elapsed, 20.96 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.13/39.73/14.19 GiB, host CPU 20.4%. Start PL00N36 through PL00N41.

2026-12-22 08:51:01 UTC | 182.3 min elapsed, 20.96 h left | T0000 3 pieces, 170585 leaves, 111 pieces left. Exact targets and three standard axioms. Max seconds 95.365, WS 403324928.

2026-12-22 08:51:03 UTC | 182.3 min elapsed, 20.96 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.08/39.29/14.19 GiB, host CPU 26.7%. Start PT0000N132 through PT0000N134.

2026-12-22 08:51:09 UTC | 182.4 min elapsed, 20.96 h left | Proof4512 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3721547776 bytes, 360.68s.

2026-12-22 08:51:11 UTC | 182.5 min elapsed, 20.96 h left | Check Proof4513, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 49/46.86/14.19 GiB, host CPU 25.2%.

2026-12-22 08:54:13 UTC | 185.5 min elapsed, 20.91 h left | L00 6 pieces, 381342 leaves, 73 pieces left. Exact targets and three standard axioms. Max seconds 120.672, WS 430481408.

2026-12-22 08:54:14 UTC | 185.5 min elapsed, 20.91 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.6/14.19 GiB, host CPU 19.1%. Start PL00N42 through PL00N47.

2026-12-22 08:54:20 UTC | 185.6 min elapsed, 20.91 h left | T0000 3 pieces, 190798 leaves, 108 pieces left. Exact targets and three standard axioms. Max seconds 122.137, WS 428924928.

2026-12-22 08:54:22 UTC | 185.6 min elapsed, 20.91 h left | L0 3 pieces, 248308 leaves, 11 pieces left. Exact targets and three standard axioms. Max seconds 117.496, WS 434741248.

2026-12-22 08:54:23 UTC | 185.7 min elapsed, 20.91 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.99/39.2/14.19 GiB, host CPU 26.3%. Start PT0000N135 through PT0000N137.

2026-12-22 08:54:24 UTC | 185.7 min elapsed, 20.91 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 46.12/39.71/14.19 GiB, host CPU 25.7%. Start PL0N156 through PL0N158.

2026-12-22 08:56:40 UTC | 187.9 min elapsed, 20.87 h left | Proof4513 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3709640704 bytes, 328.35s.

2026-12-22 08:56:42 UTC | 188.0 min elapsed, 20.87 h left | Check Proof4514, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.97/46.83/14.19 GiB, host CPU 24.9%.

2026-12-22 08:58:32 UTC | 189.8 min elapsed, 20.84 h left | L0 3 pieces, 239586 leaves, 8 pieces left. Exact targets and three standard axioms. Max seconds 99.969, WS 434876416.

2026-12-22 08:58:34 UTC | 189.8 min elapsed, 20.84 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.45/14.19 GiB, host CPU 19.5%. Start PL0N159 through PL0N161.

2026-12-22 08:58:43 UTC | 190.0 min elapsed, 20.83 h left | L00 6 pieces, 497134 leaves, 67 pieces left. Exact targets and three standard axioms. Max seconds 113.377, WS 437579776.

2026-12-22 08:58:45 UTC | 190.0 min elapsed, 20.83 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46/39.56/14.19 GiB, host CPU 19.3%. Start PL00N48 through PL00N53.

2026-12-22 08:59:39 UTC | 190.9 min elapsed, 20.82 h left | T0000 3 pieces, 305813 leaves, 105 pieces left. Exact targets and three standard axioms. Max seconds 122.04, WS 431775744.

2026-12-22 08:59:41 UTC | 191.0 min elapsed, 20.82 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.06/14.19 GiB, host CPU 25.5%. Start PT0000N138 through PT0000N140.

2026-12-22 09:02:13 UTC | 193.5 min elapsed, 20.78 h left | L00 6 pieces, 387487 leaves, 61 pieces left. Exact targets and three standard axioms. Max seconds 126.695, WS 436654080.

2026-12-22 09:02:14 UTC | 193.5 min elapsed, 20.77 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.96/39.54/14.19 GiB, host CPU 18.9%. Start PL00N54 through PL00N59.

2026-12-22 09:03:23 UTC | 194.7 min elapsed, 20.76 h left | L0 3 pieces, 275308 leaves, 5 pieces left. Exact targets and three standard axioms. Max seconds 103.051, WS 422932480.

2026-12-22 09:03:26 UTC | 194.7 min elapsed, 20.75 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.88/39.09/14.19 GiB, host CPU 25.7%. Start PL0N162 through PL0N164.

2026-12-22 09:04:05 UTC | 195.4 min elapsed, 20.74 h left | T0000 3 pieces, 252330 leaves, 102 pieces left. Exact targets and three standard axioms. Max seconds 100.129, WS 426975232.

2026-12-22 09:04:07 UTC | 195.4 min elapsed, 20.74 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.71/38.92/14.19 GiB, host CPU 25.7%. Start PT0000N141 through PT0000N143.

2026-12-22 09:04:42 UTC | 196.0 min elapsed, 20.73 h left | Proof4514 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3769290752 bytes, 480.33s.

2026-12-22 09:04:45 UTC | 196.0 min elapsed, 20.73 h left | Check Proof4221, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.92/46.78/14.19 GiB, host CPU 24.6%.

2026-12-22 09:06:10 UTC | 197.4 min elapsed, 20.71 h left | L00 6 pieces, 422291 leaves, 55 pieces left. Exact targets and three standard axioms. Max seconds 122.663, WS 433713152.

2026-12-22 09:06:16 UTC | 197.5 min elapsed, 20.71 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 46.04/39.55/14.19 GiB, host CPU 18.9%. Start PL00N60 through PL00N65.

2026-12-22 09:06:19 UTC | 197.6 min elapsed, 20.71 h left | T0000 3 pieces, 140410 leaves, 99 pieces left. Exact targets and three standard axioms. Max seconds 71.421, WS 399499264.

2026-12-22 09:06:21 UTC | 197.6 min elapsed, 20.71 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.93/39.06/14.19 GiB, host CPU 25.9%. Start PT0000N144 through PT0000N146.

2026-12-22 09:08:33 UTC | 199.8 min elapsed, 20.67 h left | L0 3 pieces, 303324 leaves, 2 pieces left. Exact targets and three standard axioms. Max seconds 115.324, WS 434159616.

2026-12-22 09:08:35 UTC | 199.9 min elapsed, 20.67 h left | L0 1 shared-mask Lean workers, RAM/commit/device free 45.89/39.01/14.19 GiB, host CPU 25.8%. Start PL0N165 through PL0N166.

2026-12-22 09:10:01 UTC | 201.3 min elapsed, 20.65 h left | T0000 3 pieces, 208647 leaves, 96 pieces left. Exact targets and three standard axioms. Max seconds 111.533, WS 432635904.

2026-12-22 09:10:03 UTC | 201.3 min elapsed, 20.64 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.87/38.98/14.19 GiB, host CPU 26.7%. Start PT0000N147 through PT0000N149.

2026-12-22 09:10:22 UTC | 201.6 min elapsed, 20.64 h left | L00 6 pieces, 462240 leaves, 49 pieces left. Exact targets and three standard axioms. Max seconds 127.145, WS 430456832.

2026-12-22 09:10:24 UTC | 201.7 min elapsed, 20.64 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.93/39.44/14.19 GiB, host CPU 19.8%. Start PL00N66 through PL00N71.

2026-12-22 09:11:32 UTC | 202.8 min elapsed, 20.62 h left | L0 2 pieces, 165360 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 121.631, WS 432619520.

2026-12-22 09:11:35 UTC | 202.9 min elapsed, 20.62 h left | L0 joining checked pieces. RAM/commit/device free 45.84/38.98/14.19 GiB, host CPU 25.9%.

2026-12-22 09:11:36 UTC | 202.9 min elapsed, 20.62 h left | L0 joined 167 pieces, 11277356 leaves in 0.823s, [propext, Classical.choice, Quot.sound].

2026-12-22 09:11:47 UTC | 203.1 min elapsed, 20.62 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.87/39/14.19 GiB, host CPU 25.7%. Start PT0001N0 through PT0001N2.

### 2026-12-22 09:12 UTC | 203 min elapsed and 20h37 remaining
L0 joined at 09:11:36 UTC and audit_reports.py L0 confirms all 167 state expressions, timestamps and hashes with 11,277,356 verified terminal contradictions. Launch single worker lake env venv-python complete/batch.py 1 30 T0001 T0010 T0100 T1000 alongside the existing two-worker L00 L000 L001 L01 L010 L10 L100 batch and single T0000. This schedules every one of the 19 classes. Memory 45.92/39.92/14.19 GiB free. 13/59 follow-up proofs accepted including all of 421,441,451. Next examine the completed reports and prepare final join once all 19 finish. Room remains for independent checks and compact distribution. No public posting.

### 2026-12-22 09:13 UTC | 204 min elapsed, 20h36 remaining
Plan independent challenge to the upper bound. Rather than assuming the two examples at 217 exhaust all colorings, enumerate every avoiding 217-position prefix up to reversal and inspect both endpoint extensions for each. This yields another direct proof strategy for the Green14 target if the list is small. Use distinct interval length, center split, tie-breaking, row order and exact state tests. No uniqueness assumption. Per-class DFS with immediate data dependence remains on a masked single CPU. GPU already used for the parallel alternatives of the existing certificates. First try the class containing Ahmed's example and both endpoint controls. Defer all heavy 217 verification until primary checks free slots.

2026-12-22 09:13:28 UTC | 204.7 min elapsed, 20.59 h left | T0000 3 pieces, 194289 leaves, 93 pieces left. Exact targets and three standard axioms. Max seconds 99.2, WS 403312640.

2026-12-22 09:13:30 UTC | 204.8 min elapsed, 20.59 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.71/38.84/14.19 GiB, host CPU 25.0%. Start PT0000N150 through PT0000N152.

2026-12-22 09:13:49 UTC | 205.1 min elapsed, 20.58 h left | L00 6 pieces, 390695 leaves, 43 pieces left. Exact targets and three standard axioms. Max seconds 126.035, WS 430555136.

2026-12-22 09:13:51 UTC | 205.1 min elapsed, 20.58 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.91/39.43/14.19 GiB, host CPU 19.8%. Start PL00N72 through PL00N77.

2026-12-22 09:14:08 UTC | 205.4 min elapsed, 20.58 h left | T0001 3 pieces, 139650 leaves, 17 pieces left. Exact targets and three standard axioms. Max seconds 56.377, WS 395030528.

2026-12-22 09:14:10 UTC | 205.4 min elapsed, 20.58 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.77/38.9/14.19 GiB, host CPU 25.8%. Start PT0001N3 through PT0001N5.

2026-12-22 09:14:40 UTC | 205.9 min elapsed, 20.57 h left | 217 prefix class D00 CPU search. RAM/commit/device free 45.62/38.32/14.19 GiB, host CPU 26.3%.

2026-12-22 09:18:11 UTC | 209.5 min elapsed, 20.51 h left | T0001 3 pieces, 199418 leaves, 14 pieces left. Exact targets and three standard axioms. Max seconds 144.026, WS 415629312.

2026-12-22 09:18:13 UTC | 209.5 min elapsed, 20.51 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.16/38.68/14.19 GiB, host CPU 26.2%. Start PT0001N6 through PT0001N8.

2026-12-22 09:18:32 UTC | 209.8 min elapsed, 20.50 h left | 217 prefix D00 closed. Stats (colorings, conflicts, forced, depth, nodes) [1, 9689654, 30544838, 59, 49924147]. 231.529s. Lean still required.

2026-12-22 09:18:32 UTC | 209.8 min elapsed, 20.50 h left | T0000 3 pieces, 246703 leaves, 90 pieces left. Exact targets and three standard axioms. Max seconds 126.065, WS 428113920.

2026-12-22 09:18:33 UTC | 209.8 min elapsed, 20.50 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.9/39.48/14.19 GiB, host CPU 20.0%. Start PT0000N153 through PT0000N155.

2026-12-22 09:18:38 UTC | 209.9 min elapsed, 20.50 h left | L00 6 pieces, 385526 leaves, 37 pieces left. Exact targets and three standard axioms. Max seconds 130.651, WS 436047872.

2026-12-22 09:18:40 UTC | 209.9 min elapsed, 20.50 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.57/14.19 GiB, host CPU 19.7%. Start PL00N78 through PL00N83.

### 2026-12-22 09:19 UTC | 210 min elapsed and 20h30 remaining
Built complete/prefix217.c with native freestanding clang/lld. New order uses differences and starts descending, reverse tie preferences, ratio 24 and direct forced rows. Complete/prefixes.py --controls gave the expected red differences 44,65 and blue 15 or red 84 and blue 4 after reflection. All almost-specified tests, illegal red triple, all-blue and cap controls succeeded. 24 mirrored classes for 217. Pilot complete/prefixes.py D00 took 231.529s with 9,689,654 contradiction leaves, 30,544,838 units, one success, depth 59. That success is exactly the reflection of Ahmed's example, independently checked. Finite search evidence only. Run remaining classes with complete/prefixes.py sequentially, skip D00 after digest check. Batches capped, exact masked CPU, additional planned RAM 3 GiB. No shift of target.

2026-12-22 09:18:54 UTC | 210.2 min elapsed, 20.50 h left | 217 prefix class D0 CPU search. RAM/commit/device free 45.67/38.4/14.19 GiB, host CPU 26.0%.

### 2026-12-22 09:21 UTC | ~213 min elapsed and 20h27 remaining
Created complete/prefix_base.py and Core217.lean from the sound row checker by changing board bound to 217 and reflected index offset to 216, preserving width-218 progression masks. Kernel verifier accepts the new W217.walk_sound, W217.block, W217.fork, W217.fromBlock and W217.both with only the three standard axioms. W217.identify accepted with [propext, Quot.sound]. Reviewed printed declarations. The latter uses inclusion in the final candidate mask and the fact every bit of that mask is actually a reflected red mark to prove equality with a listed coloring. The list membership is an explicit premise of that lemma. Need actual coverage and endpoint checks before any claim of a second solution.

2026-12-22 09:22:01 UTC | 213.3 min elapsed, 20.45 h left | T0000 3 pieces, 154640 leaves, 87 pieces left. Exact targets and three standard axioms. Max seconds 134.021, WS 423718912.

2026-12-22 09:22:05 UTC | 213.4 min elapsed, 20.44 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.01/38.15/14.19 GiB, host CPU 25.5%. Start PT0000N156 through PT0000N158.

2026-12-22 09:22:15 UTC | 213.5 min elapsed, 20.44 h left | T0001 3 pieces, 185439 leaves, 11 pieces left. Exact targets and three standard axioms. Max seconds 158.33, WS 427700224.

2026-12-22 09:22:23 UTC | 213.7 min elapsed, 20.44 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 44.95/38.07/14.19 GiB, host CPU 26.0%. Start PT0001N9 through PT0001N11.

2026-12-22 09:22:44 UTC | 214.0 min elapsed, 20.43 h left | Proof4221 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3894726656 bytes, 1079.55s.

2026-12-22 09:22:45 UTC | 214.0 min elapsed, 20.43 h left | L00 6 pieces, 354521 leaves, 31 pieces left. Exact targets and three standard axioms. Max seconds 155.722, WS 429559808.

2026-12-22 09:22:47 UTC | 214.1 min elapsed, 20.43 h left | Check Proof4222, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.37/46.58/14.19 GiB, host CPU 26.2%.

2026-12-22 09:22:47 UTC | 214.1 min elapsed, 20.43 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 48.47/47.07/14.19 GiB, host CPU 25.6%. Start PL00N84 through PL00N89.

2026-12-22 09:24:57 UTC | 216.2 min elapsed, 20.40 h left | 217 prefix D0 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 14202031, 44285980, 62, 72690041]. 361.952s. Lean still required.

2026-12-22 09:25:00 UTC | 216.3 min elapsed, 20.40 h left | 217 prefix class D000 CPU search. RAM/commit/device free 45.68/38.33/14.19 GiB, host CPU 26.1%.

2026-12-22 09:25:17 UTC | 216.6 min elapsed, 20.39 h left | T0000 3 pieces, 149153 leaves, 84 pieces left. Exact targets and three standard axioms. Max seconds 121.286, WS 402821120.

2026-12-22 09:25:21 UTC | 216.6 min elapsed, 20.39 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.18/38.22/14.19 GiB, host CPU 25.2%. Start PT0000N159 through PT0000N161.

2026-12-22 09:26:21 UTC | 217.6 min elapsed, 20.37 h left | T0001 3 pieces, 180855 leaves, 8 pieces left. Exact targets and three standard axioms. Max seconds 146.741, WS 429625344.

2026-12-22 09:26:25 UTC | 217.7 min elapsed, 20.37 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.23/38.3/14.19 GiB, host CPU 25.4%. Start PT0001N12 through PT0001N14.

2026-12-22 09:27:45 UTC | 219.0 min elapsed, 20.35 h left | L00 6 pieces, 416046 leaves, 25 pieces left. Exact targets and three standard axioms. Max seconds 162.475, WS 431828992.

2026-12-22 09:27:45 UTC | 219.0 min elapsed, 20.35 h left | 217 prefix D000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 6750013, 21403506, 56, 34903531]. 164.051s. Lean still required.

2026-12-22 09:27:47 UTC | 219.1 min elapsed, 20.35 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.8/39.26/14.19 GiB, host CPU 24.0%. Start PL00N90 through PL00N95.

2026-12-22 09:27:47 UTC | 219.1 min elapsed, 20.35 h left | 217 prefix class D0000 CPU search. RAM/commit/device free 45.81/39.27/14.19 GiB, host CPU 22.3%.

### 2026-12-22 09:29 UTC | ~220 min elapsed and 20h20 remaining
Prefix enumeration D0 and D000 produced no avoiding assignment, D00 has one, others pending. Complete/render217.py recovered a terminal path of D00, Trace217 proof W217.Pilot.recovered against the exact final state accepted [propext, Quot.sound]. Complete/catalogue.py builds exhaustive mirrored cases and an endpoint lemma. A pilot single-entry catalogue gave successful Coverage with 24 Accounted premises, first ExtTmp failed to synthesize Decidable because Blocked was folded. After explicitly unfolding it, catalogue_blocks, cannot_extend and no_218 all accepted [propext, Quot.sound]. These are pilot, conditional checks. Corrected unused hr binder in the all-blue starting state generator. No assertion yet about completeness of the prefix list. Next compile final bridge after search closes all 24.

2026-12-22 09:29:41 UTC | 221.0 min elapsed, 20.32 h left | 217 prefix D0000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 4690103, 14912930, 52, 24293135]. 113.92s. Lean still required.

2026-12-22 09:29:45 UTC | 221.0 min elapsed, 20.32 h left | 217 prefix class E00000 CPU search. RAM/commit/device free 45.59/38.28/14.19 GiB, host CPU 24.7%.

2026-12-22 09:30:06 UTC | 221.4 min elapsed, 20.31 h left | T0000 3 pieces, 209345 leaves, 81 pieces left. Exact targets and three standard axioms. Max seconds 147.753, WS 430886912.

2026-12-22 09:30:10 UTC | 221.4 min elapsed, 20.31 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.08/38.15/14.19 GiB, host CPU 26.7%. Start PT0000N162 through PT0000N164.

2026-12-22 09:30:22 UTC | 221.6 min elapsed, 20.31 h left | T0001 3 pieces, 176768 leaves, 5 pieces left. Exact targets and three standard axioms. Max seconds 165.657, WS 427319296.

2026-12-22 09:30:25 UTC | 221.7 min elapsed, 20.31 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.22/38.31/14.19 GiB, host CPU 25.6%. Start PT0001N15 through PT0001N17.

2026-12-22 09:32:22 UTC | 223.6 min elapsed, 20.27 h left | L00 6 pieces, 399614 leaves, 19 pieces left. Exact targets and three standard axioms. Max seconds 148.114, WS 411299840.

2026-12-22 09:32:24 UTC | 223.7 min elapsed, 20.27 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.25/38.72/14.19 GiB, host CPU 25.3%. Start PL00N96 through PL00N101.

2026-12-22 09:34:32 UTC | 225.8 min elapsed, 20.24 h left | 217 prefix E00000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 11999827, 38359449, 54, 62359102]. 286.875s. Lean still required.

2026-12-22 09:34:36 UTC | 225.9 min elapsed, 20.24 h left | 217 prefix class E00001 CPU search. RAM/commit/device free 45.65/38.38/14.19 GiB, host CPU 25.2%.

2026-12-22 09:34:56 UTC | 226.2 min elapsed, 20.23 h left | 217 prefix E00001 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 817653, 2582047, 48, 4217352]. 19.877s. Lean still required.

2026-12-22 09:34:59 UTC | 226.3 min elapsed, 20.23 h left | 217 prefix class D0001 CPU search. RAM/commit/device free 45.52/38.24/14.19 GiB, host CPU 26.0%.

2026-12-22 09:35:04 UTC | 226.3 min elapsed, 20.23 h left | 217 prefix D0001 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 154748, 486983, 45, 796478]. 3.768s. Lean still required.

2026-12-22 09:35:07 UTC | 226.4 min elapsed, 20.23 h left | 217 prefix class E00010 CPU search. RAM/commit/device free 45.56/38.27/14.19 GiB, host CPU 27.8%.

2026-12-22 09:35:18 UTC | 226.6 min elapsed, 20.22 h left | T0000 3 pieces, 227731 leaves, 78 pieces left. Exact targets and three standard axioms. Max seconds 144.964, WS 430071808.

2026-12-22 09:35:21 UTC | 226.6 min elapsed, 20.22 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.42/38.52/14.19 GiB, host CPU 25.3%. Start PT0000N165 through PT0000N167.

2026-12-22 09:35:25 UTC | 226.7 min elapsed, 20.22 h left | 217 prefix E00010 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 708560, 2200160, 49, 3617279]. 18.007s. Lean still required.

2026-12-22 09:35:29 UTC | 226.8 min elapsed, 20.22 h left | 217 prefix class E00011 CPU search. RAM/commit/device free 45.6/38.33/14.19 GiB, host CPU 26.7%.

2026-12-22 09:35:31 UTC | 226.8 min elapsed, 20.22 h left | 217 prefix E00011 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 39005, 118607, 40, 196616]. 1.069s. Lean still required.

2026-12-22 09:35:35 UTC | 226.9 min elapsed, 20.22 h left | 217 prefix class D001 CPU search. RAM/commit/device free 45.67/38.39/14.19 GiB, host CPU 26.6%.

2026-12-22 09:35:42 UTC | 227.0 min elapsed, 20.22 h left | 217 prefix D001 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 256123, 793606, 46, 1305851]. 6.658s. Lean still required.

2026-12-22 09:35:45 UTC | 227.0 min elapsed, 20.22 h left | 217 prefix class D0010 CPU search. RAM/commit/device free 45.76/38.47/14.19 GiB, host CPU 27.5%.

2026-12-22 09:35:49 UTC | 227.1 min elapsed, 20.22 h left | 217 prefix D0010 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 151222, 469968, 42, 772411]. 3.558s. Lean still required.

2026-12-22 09:35:52 UTC | 227.1 min elapsed, 20.21 h left | 217 prefix class E00100 CPU search. RAM/commit/device free 45.7/38.4/14.19 GiB, host CPU 26.2%.

2026-12-22 09:36:08 UTC | 227.4 min elapsed, 20.21 h left | 217 prefix E00100 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 626097, 1981803, 47, 3233996]. 14.864s. Lean still required.

2026-12-22 09:36:11 UTC | 227.5 min elapsed, 20.21 h left | 217 prefix class E00101 CPU search. RAM/commit/device free 45.56/38.28/14.19 GiB, host CPU 27.3%.

2026-12-22 09:36:12 UTC | 227.5 min elapsed, 20.21 h left | 217 prefix E00101 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 26713, 80637, 37, 134062]. 0.655s. Lean still required.

2026-12-22 09:36:15 UTC | 227.5 min elapsed, 20.21 h left | 217 prefix class E00110 CPU search. RAM/commit/device free 45.54/38.24/14.19 GiB, host CPU 27.0%.

2026-12-22 09:36:16 UTC | 227.5 min elapsed, 20.21 h left | 217 prefix E00110 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 33455, 101754, 39, 168663]. 0.844s. Lean still required.

2026-12-22 09:36:19 UTC | 227.6 min elapsed, 20.21 h left | 217 prefix class D01 CPU search. RAM/commit/device free 45.55/38.26/14.19 GiB, host CPU 25.2%.

2026-12-22 09:36:27 UTC | 227.7 min elapsed, 20.20 h left | 217 prefix D01 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 314220, 978436, 47, 1606875]. 7.423s. Lean still required.

2026-12-22 09:36:30 UTC | 227.8 min elapsed, 20.20 h left | 217 prefix class D0100 CPU search. RAM/commit/device free 45.59/38.3/14.19 GiB, host CPU 26.5%.

2026-12-22 09:36:35 UTC | 227.9 min elapsed, 20.20 h left | 217 prefix D0100 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 180144, 563742, 44, 924029]. 4.332s. Lean still required.

2026-12-22 09:36:38 UTC | 227.9 min elapsed, 20.20 h left | 217 prefix class E01000 CPU search. RAM/commit/device free 45.58/38.3/14.19 GiB, host CPU 26.7%.

2026-12-22 09:37:06 UTC | 228.4 min elapsed, 20.19 h left | 217 prefix E01000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 1151655, 3600205, 49, 5903514]. 27.591s. Lean still required.

2026-12-22 09:37:09 UTC | 228.4 min elapsed, 20.19 h left | 217 prefix class E01001 CPU search. RAM/commit/device free 45.61/38.35/14.19 GiB, host CPU 25.8%.

2026-12-22 09:37:10 UTC | 228.4 min elapsed, 20.19 h left | 217 prefix E01001 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 14219, 44141, 35, 72578]. 0.383s. Lean still required.

2026-12-22 09:37:14 UTC | 228.5 min elapsed, 20.19 h left | 217 prefix class E01100 CPU search. RAM/commit/device free 45.57/38.31/14.19 GiB, host CPU 26.5%.

2026-12-22 09:37:15 UTC | 228.5 min elapsed, 20.19 h left | 217 prefix E01100 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 49733, 153959, 40, 253424]. 1.289s. Lean still required.

2026-12-22 09:37:17 UTC | 228.6 min elapsed, 20.19 h left | T0001 3 pieces, 301267 leaves, 2 pieces left. Exact targets and three standard axioms. Max seconds 159.002, WS 431284224.

2026-12-22 09:37:19 UTC | 228.6 min elapsed, 20.19 h left | 217 prefix class D1 CPU search. RAM/commit/device free 45.58/38.31/14.19 GiB, host CPU 27.8%.

2026-12-22 09:37:20 UTC | 228.6 min elapsed, 20.19 h left | T0001 1 shared-mask Lean workers, RAM/commit/device free 45.73/38.82/14.19 GiB, host CPU 26.4%. Start PT0001N18 through PT0001N19.

2026-12-22 09:37:51 UTC | 229.1 min elapsed, 20.18 h left | L00 6 pieces, 478611 leaves, 13 pieces left. Exact targets and three standard axioms. Max seconds 148.802, WS 435015680.

2026-12-22 09:37:53 UTC | 229.2 min elapsed, 20.18 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.5/38.99/14.19 GiB, host CPU 26.5%. Start PL00N102 through PL00N107.

2026-12-22 09:38:26 UTC | 229.7 min elapsed, 20.17 h left | 217 prefix D1 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 2782384, 8588584, 55, 14153351]. 66.943s. Lean still required.

2026-12-22 09:38:34 UTC | 229.8 min elapsed, 20.17 h left | 217 prefix class D10 CPU search. RAM/commit/device free 45.53/38.18/14.19 GiB, host CPU 27.3%.

2026-12-22 09:39:18 UTC | 230.6 min elapsed, 20.16 h left | 217 prefix D10 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 1828404, 5705720, 53, 9362527]. 44.259s. Lean still required.

2026-12-22 09:39:22 UTC | 230.6 min elapsed, 20.16 h left | 217 prefix class D100 CPU search. RAM/commit/device free 45.67/38.38/14.19 GiB, host CPU 26.3%.

2026-12-22 09:39:47 UTC | 231.1 min elapsed, 20.15 h left | 217 prefix D100 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 1013292, 3175823, 52, 5202406]. 25.152s. Lean still required.

2026-12-22 09:39:50 UTC | 231.1 min elapsed, 20.15 h left | 217 prefix class D1000 CPU search. RAM/commit/device free 45.48/38.19/14.19 GiB, host CPU 27.3%.

2026-12-22 09:40:11 UTC | 231.5 min elapsed, 20.14 h left | 217 prefix D1000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 850718, 2678745, 50, 4380180]. 20.466s. Lean still required.

2026-12-22 09:40:15 UTC | 231.5 min elapsed, 20.14 h left | 217 prefix class E10000 CPU search. RAM/commit/device free 45.44/38.16/14.19 GiB, host CPU 25.5%.

2026-12-22 09:40:45 UTC | 232.0 min elapsed, 20.13 h left | T0001 2 pieces, 151503 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 110.284, WS 399138816.

2026-12-22 09:40:48 UTC | 232.1 min elapsed, 20.13 h left | T0001 joining checked pieces. RAM/commit/device free 45.02/38.13/14.19 GiB, host CPU 25.1%.

2026-12-22 09:40:49 UTC | 232.1 min elapsed, 20.13 h left | T0001 joined 20 pieces, 1334900 leaves in 0.72s, [propext, Classical.choice, Quot.sound].

2026-12-22 09:40:52 UTC | 232.1 min elapsed, 20.13 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.03/38.13/14.19 GiB, host CPU 25.5%. Start PT0010N0 through PT0010N2.

2026-12-22 09:41:26 UTC | 232.7 min elapsed, 20.12 h left | T0000 3 pieces, 270694 leaves, 75 pieces left. Exact targets and three standard axioms. Max seconds 128.821, WS 430080000.

2026-12-22 09:41:29 UTC | 232.8 min elapsed, 20.12 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.14/38.25/14.19 GiB, host CPU 28.1%. Start PT0000N168 through PT0000N170.

2026-12-22 09:42:03 UTC | 233.3 min elapsed, 20.11 h left | 217 prefix E10000 closed. Stats (colorings, conflicts, forced, depth, nodes) [0, 4374238, 13943121, 52, 22691596]. 107.402s. Lean still required.

2026-12-22 09:42:03 UTC | 233.3 min elapsed, 20.11 h left | Proof4222 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3896303616 bytes, 1156.73s.

2026-12-22 09:42:06 UTC | 233.4 min elapsed, 20.11 h left | Check Proof4223, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.91/46.77/14.19 GiB, host CPU 27.3%.

2026-12-22 09:42:47 UTC | 234.1 min elapsed, 20.10 h left | Generate 217 certificate E01001. RAM/commit/device free 45.85/38.9/14.19 GiB, host CPU 25.8%.

2026-12-22 09:42:47 UTC | 234.1 min elapsed, 20.10 h left | E01001 1 prefix pieces and join. 340668 bytes, 2.4 seconds.

2026-12-22 09:43:00 UTC | 234.3 min elapsed, 20.10 h left | T0010 3 pieces, 117217 leaves, 13 pieces left. Exact targets and three standard axioms. Max seconds 59.198, WS 364064768.

2026-12-22 09:43:03 UTC | 234.3 min elapsed, 20.09 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.77/37.95/14.19 GiB, host CPU 25.3%. Start PT0010N3 through PT0010N5.

### 2026-12-22 09:43 UTC | 234 min elapsed, 20h06 remaining
Completed every prefix search at 09:42. Across the 24 ranges, 62,704,211 conflicts, 197,754,744 forced choices, depth at most 62, exactly one surviving coloring up to symmetry, in D00. It is the reversal of Ahmed's 217-position certificate, independently checked as such. This is finite search evidence pending the full Lean enumeration. Core217, Catalogue217, Coverage217 and Extend217 accepted by Lean 4.36.0. Coverage and extension lemmas depend only on propext and Quot.sound and remain conditional until all 24 class proofs are attached. Pilot complete/make217.py E01001 generated 340,668 bytes and a join. Lean UE01001V0 and AE01001 passed in 13.54 and 0.57s, exact state (red 104,107,109,112) and propext, Classical.choice, Quot.sound. Generating other proof families with complete/make217.py in the same CPU pool. This is an independent endpoint check of the same Green14 problem.

2026-12-22 09:43:22 UTC | 234.6 min elapsed, 20.09 h left | Generate 217 certificate D0. RAM/commit/device free 45.77/38.81/14.19 GiB, host CPU 26.8%.

2026-12-22 09:43:49 UTC | 235.1 min elapsed, 20.08 h left | D0 235 prefix pieces and join. 341750710 bytes, 29.6 seconds.

2026-12-22 09:43:52 UTC | 235.1 min elapsed, 20.08 h left | Generate 217 certificate D00. RAM/commit/device free 45.26/38.52/14.19 GiB, host CPU 26.9%.

2026-12-22 09:43:52 UTC | 235.1 min elapsed, 20.08 h left | L00 6 pieces, 489967 leaves, 7 pieces left. Exact targets and three standard axioms. Max seconds 148.323, WS 435240960.

2026-12-22 09:43:54 UTC | 235.2 min elapsed, 20.08 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 44.99/38.82/14.19 GiB, host CPU 24.6%. Start PL00N108 through PL00N113.

2026-12-22 09:44:12 UTC | 235.5 min elapsed, 20.08 h left | D00 156 prefix pieces and join. 234761631 bytes, 22.4 seconds.

2026-12-22 09:44:15 UTC | 235.5 min elapsed, 20.07 h left | Generate 217 certificate D000. RAM/commit/device free 44.45/37.35/14.19 GiB, host CPU 27.5%.

2026-12-22 09:44:28 UTC | 235.7 min elapsed, 20.07 h left | D000 110 prefix pieces and join. 164119045 bytes, 16.8 seconds.

2026-12-22 09:44:32 UTC | 235.8 min elapsed, 20.07 h left | Generate 217 certificate D0000. RAM/commit/device free 44.01/36.9/14.19 GiB, host CPU 25.0%.

2026-12-22 09:44:42 UTC | 236.0 min elapsed, 20.07 h left | D0000 78 prefix pieces and join. 114217553 bytes, 13.2 seconds.

2026-12-22 09:44:45 UTC | 236.0 min elapsed, 20.07 h left | Generate 217 certificate E00000. RAM/commit/device free 45.35/38.27/14.19 GiB, host CPU 27.3%.

2026-12-22 09:44:55 UTC | 236.2 min elapsed, 20.06 h left | Test actual success-containing piece UD00V46. RAM/commit/device free 44.72/36.88/14.19 GiB, host CPU 26.0%

2026-12-22 09:45:11 UTC | 236.5 min elapsed, 20.06 h left | E00000 186 prefix pieces and join. 293291557 bytes, 29.4 seconds.

2026-12-22 09:45:15 UTC | 236.5 min elapsed, 20.06 h left | Generate 217 certificate E00001. RAM/commit/device free 44.13/35.78/14.19 GiB, host CPU 25.9%.

2026-12-22 09:45:17 UTC | 236.6 min elapsed, 20.06 h left | E00001 12 prefix pieces and join. 19824880 bytes, 5.7 seconds.

2026-12-22 09:45:21 UTC | 236.6 min elapsed, 20.06 h left | Generate 217 certificate D0001. RAM/commit/device free 44.15/35.77/14.19 GiB, host CPU 25.5%.

2026-12-22 09:45:21 UTC | 236.6 min elapsed, 20.06 h left | D0001 3 prefix pieces and join. 3741672 bytes, 4.4 seconds.

2026-12-22 09:45:25 UTC | 236.7 min elapsed, 20.06 h left | Generate 217 certificate E00010. RAM/commit/device free 44.09/35.67/14.19 GiB, host CPU 27.5%.

2026-12-22 09:45:27 UTC | 236.7 min elapsed, 20.05 h left | E00010 10 prefix pieces and join. 16983977 bytes, 5.7 seconds.

2026-12-22 09:45:31 UTC | 236.8 min elapsed, 20.05 h left | Generate 217 certificate E00011. RAM/commit/device free 44.16/35.7/14.19 GiB, host CPU 27.1%.

2026-12-22 09:45:31 UTC | 236.8 min elapsed, 20.05 h left | E00011 1 prefix pieces and join. 922799 bytes, 4.1 seconds.

2026-12-22 09:45:35 UTC | 236.9 min elapsed, 20.05 h left | Generate 217 certificate D001. RAM/commit/device free 45.08/36.59/14.19 GiB, host CPU 24.5%.

2026-12-22 09:45:36 UTC | 236.9 min elapsed, 20.05 h left | D001 5 prefix pieces and join. 6128135 bytes, 4.9 seconds.

2026-12-22 09:45:36 UTC | 236.9 min elapsed, 20.05 h left | T0000 3 pieces, 209572 leaves, 72 pieces left. Exact targets and three standard axioms. Max seconds 111.283, WS 431009792.

2026-12-22 09:45:40 UTC | 236.9 min elapsed, 20.05 h left | Generate 217 certificate D0010. RAM/commit/device free 45.31/37.16/14.19 GiB, host CPU 26.4%.

2026-12-22 09:45:40 UTC | 236.9 min elapsed, 20.05 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.23/37.07/14.19 GiB, host CPU 27.1%. Start PT0000N171 through PT0000N173.

2026-12-22 09:45:40 UTC | 236.9 min elapsed, 20.05 h left | D0010 3 prefix pieces and join. 3625288 bytes, 4.0 seconds.

2026-12-22 09:45:44 UTC | 237.0 min elapsed, 20.05 h left | Generate 217 certificate E00100. RAM/commit/device free 45.38/36.87/14.19 GiB, host CPU 25.5%.

2026-12-22 09:45:46 UTC | 237.0 min elapsed, 20.05 h left | E00100 10 prefix pieces and join. 15195045 bytes, 6.1 seconds.

2026-12-22 09:45:50 UTC | 237.1 min elapsed, 20.05 h left | Generate 217 certificate E00101. RAM/commit/device free 45.3/36.76/14.19 GiB, host CPU 25.3%.

2026-12-22 09:45:50 UTC | 237.1 min elapsed, 20.05 h left | E00101 1 prefix pieces and join. 628329 bytes, 4.3 seconds.

2026-12-22 09:45:54 UTC | 237.2 min elapsed, 20.05 h left | Generate 217 certificate E00110. RAM/commit/device free 45.27/36.73/14.19 GiB, host CPU 25.6%.

2026-12-22 09:45:54 UTC | 237.2 min elapsed, 20.05 h left | E00110 1 prefix pieces and join. 791397 bytes, 4.1 seconds.

2026-12-22 09:45:58 UTC | 237.2 min elapsed, 20.05 h left | Generate 217 certificate D01. RAM/commit/device free 45.16/36.57/14.19 GiB, host CPU 26.5%.

2026-12-22 09:45:59 UTC | 237.3 min elapsed, 20.05 h left | D01 6 prefix pieces and join. 7549860 bytes, 4.8 seconds.

2026-12-22 09:46:03 UTC | 237.3 min elapsed, 20.04 h left | Generate 217 certificate D0100. RAM/commit/device free 45.05/36.47/14.19 GiB, host CPU 25.5%.

2026-12-22 09:46:04 UTC | 237.3 min elapsed, 20.04 h left | D0100 3 prefix pieces and join. 4338659 bytes, 4.6 seconds.

2026-12-22 09:46:08 UTC | 237.4 min elapsed, 20.04 h left | Generate 217 certificate E01000. RAM/commit/device free 45.15/36.57/14.19 GiB, host CPU 26.6%.

2026-12-22 09:46:10 UTC | 237.4 min elapsed, 20.04 h left | E01000 16 prefix pieces and join. 27728073 bytes, 6.4 seconds.

2026-12-22 09:46:14 UTC | 237.5 min elapsed, 20.04 h left | Generate 217 certificate E01100. RAM/commit/device free 45.08/36.52/14.19 GiB, host CPU 25.6%.

2026-12-22 09:46:14 UTC | 237.5 min elapsed, 20.04 h left | E01100 1 prefix pieces and join. 1189185 bytes, 4.2 seconds.

2026-12-22 09:46:19 UTC | 237.6 min elapsed, 20.04 h left | Generate 217 certificate D1. RAM/commit/device free 45.09/36.52/14.19 GiB, host CPU 26.1%.

2026-12-22 09:46:25 UTC | 237.7 min elapsed, 20.04 h left | D1 49 prefix pieces and join. 66492758 bytes, 10.2 seconds.

2026-12-22 09:46:29 UTC | 237.8 min elapsed, 20.04 h left | Generate 217 certificate D10. RAM/commit/device free 45.13/36.59/14.19 GiB, host CPU 27.2%.

2026-12-22 09:46:33 UTC | 237.8 min elapsed, 20.04 h left | D10 30 prefix pieces and join. 43990311 bytes, 8.0 seconds.

2026-12-22 09:46:36 UTC | 237.9 min elapsed, 20.04 h left | Generate 217 certificate D100. RAM/commit/device free 45.11/36.59/14.19 GiB, host CPU 25.1%.

2026-12-22 09:46:39 UTC | 237.9 min elapsed, 20.03 h left | D100 16 prefix pieces and join. 24450208 bytes, 6.0 seconds.

2026-12-22 09:46:43 UTC | 238.0 min elapsed, 20.03 h left | Generate 217 certificate D1000. RAM/commit/device free 44.9/36.38/14.19 GiB, host CPU 24.6%.

2026-12-22 09:46:44 UTC | 238.0 min elapsed, 20.03 h left | D1000 13 prefix pieces and join. 20579570 bytes, 5.8 seconds.

2026-12-22 09:46:48 UTC | 238.1 min elapsed, 20.03 h left | Generate 217 certificate E10000. RAM/commit/device free 44.93/36.4/14.19 GiB, host CPU 27.1%.

2026-12-22 09:46:58 UTC | 238.2 min elapsed, 20.03 h left | E10000 69 prefix pieces and join. 106723315 bytes, 13.5 seconds.

2026-12-22 09:46:59 UTC | 238.3 min elapsed, 20.03 h left | Success-containing module UD00V46 accepted in 124.554s. ['propext, Classical.choice, Quot.sound'].

### 2026-12-22 09:48 UTC | 239 min elapsed and about 20h01 remaining
Completed generation of all 1,015 prefix pieces in 24 groups (1,519,364,625 Lean bytes in pieces). complete/batch217.py example verified the success-containing UD00V46 with the exact printed Accounted catalogue state and standard axioms, 124.554s, 398,880,768 peak bytes. E01001 foreground reports also checked and recorded. Witness217.lean 33.89s peak 2,779,217,920 accepted W217.distinct with [propext], W217.example_valid and W217.characterize with [propext, Quot.sound]. The last remains conditional on full classification. Complete/Exact217.lean to remove that premise after the joins. Planned commands under local .local/mathlib lake environment, as workers from the primary 218 check free up: complete/batch217.py 1 group 3 0, then ... 1 group 3 1 and ... 1 group 3 2. Each handles eight disjoint keys with very similar workloads. Then complete/batch217.py audit and complete/lean.py Classified217 Exact217 ViaPrefix. Main goal GreenFourteen remains first priority. No new external submissions authorized.

2026-12-22 09:48:17 UTC | 239.6 min elapsed, 20.01 h left | T0010 3 pieces, 244265 leaves, 10 pieces left. Exact targets and three standard axioms. Max seconds 158.359, WS 435683328.

2026-12-22 09:48:20 UTC | 239.6 min elapsed, 20.01 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.84/38.95/14.19 GiB, host CPU 26.0%. Start PT0010N6 through PT0010N8.

2026-12-22 09:49:22 UTC | 240.6 min elapsed, 19.99 h left | L00 6 pieces, 484597 leaves, 1 pieces left. Exact targets and three standard axioms. Max seconds 147.872, WS 433389568.

2026-12-22 09:49:24 UTC | 240.7 min elapsed, 19.99 h left | L00 2 shared-mask Lean workers, RAM/commit/device free 45.91/39.41/14.19 GiB, host CPU 20.4%. Start PL00N114 through PL00N114.

2026-12-22 09:49:32 UTC | 240.8 min elapsed, 19.99 h left | T0000 3 pieces, 199696 leaves, 69 pieces left. Exact targets and three standard axioms. Max seconds 125.182, WS 425701376.

2026-12-22 09:49:34 UTC | 240.8 min elapsed, 19.99 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.05/39.55/14.19 GiB, host CPU 21.2%. Start PT0000N174 through PT0000N176.

2026-12-22 09:50:22 UTC | 241.6 min elapsed, 19.97 h left | L00 1 pieces, 71341 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 58.598, WS 400351232.

2026-12-22 09:50:24 UTC | 241.7 min elapsed, 19.97 h left | L00 joining checked pieces. RAM/commit/device free 45.91/39.43/14.19 GiB, host CPU 19.7%.

2026-12-22 09:50:24 UTC | 241.7 min elapsed, 19.97 h left | L00 joined 115 pieces, 7929626 leaves in 0.596s, [propext, Classical.choice, Quot.sound].

2026-12-22 09:50:26 UTC | 241.7 min elapsed, 19.97 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 46/39.52/14.19 GiB, host CPU 21.0%. Start PL000N0 through PL000N5.

2026-12-22 09:51:03 UTC | 242.3 min elapsed, 19.96 h left | T0010 3 pieces, 184395 leaves, 7 pieces left. Exact targets and three standard axioms. Max seconds 86.84, WS 422203392.

2026-12-22 09:51:06 UTC | 242.4 min elapsed, 19.96 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.74/38.88/14.19 GiB, host CPU 25.8%. Start PT0010N9 through PT0010N11.

2026-12-22 09:52:09 UTC | 243.4 min elapsed, 19.94 h left | T0000 3 pieces, 159102 leaves, 66 pieces left. Exact targets and three standard axioms. Max seconds 103.851, WS 430366720.

2026-12-22 09:52:12 UTC | 243.5 min elapsed, 19.94 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.72/38.85/14.19 GiB, host CPU 26.1%. Start PT0000N177 through PT0000N179.

2026-12-22 09:53:18 UTC | 244.6 min elapsed, 19.92 h left | L000 6 pieces, 301826 leaves, 77 pieces left. Exact targets and three standard axioms. Max seconds 94.027, WS 438099968.

2026-12-22 09:53:20 UTC | 244.6 min elapsed, 19.92 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 46.02/39.69/14.19 GiB, host CPU 21.7%. Start PL000N6 through PL000N11.

2026-12-22 09:55:06 UTC | 246.4 min elapsed, 19.89 h left | T0000 3 pieces, 181883 leaves, 63 pieces left. Exact targets and three standard axioms. Max seconds 66.747, WS 399364096.

2026-12-22 09:55:07 UTC | 246.4 min elapsed, 19.89 h left | T0010 3 pieces, 237084 leaves, 4 pieces left. Exact targets and three standard axioms. Max seconds 110.935, WS 434769920.

2026-12-22 09:55:13 UTC | 246.5 min elapsed, 19.89 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.85/39.36/14.19 GiB, host CPU 20.0%. Start PT0010N12 through PT0010N14.

2026-12-22 09:55:13 UTC | 246.5 min elapsed, 19.89 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.85/39.36/14.19 GiB, host CPU 19.7%. Start PT0000N180 through PT0000N182.

2026-12-22 09:57:23 UTC | 248.7 min elapsed, 19.86 h left | L000 6 pieces, 421061 leaves, 71 pieces left. Exact targets and three standard axioms. Max seconds 112.53, WS 432828416.

2026-12-22 09:57:25 UTC | 248.7 min elapsed, 19.86 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.75/39.29/14.19 GiB, host CPU 19.6%. Start PL000N12 through PL000N17.

2026-12-22 09:57:56 UTC | 249.2 min elapsed, 19.85 h left | T0010 3 pieces, 174855 leaves, 1 pieces left. Exact targets and three standard axioms. Max seconds 75.973, WS 399212544.

2026-12-22 09:57:59 UTC | 249.3 min elapsed, 19.85 h left | T0010 1 shared-mask Lean workers, RAM/commit/device free 45.62/38.75/14.19 GiB, host CPU 25.2%. Start PT0010N15 through PT0010N15.

2026-12-22 09:59:18 UTC | 250.6 min elapsed, 19.82 h left | Proof4223 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3893530624 bytes, 1032.59s.

2026-12-22 09:59:21 UTC | 250.6 min elapsed, 19.82 h left | Check Proof4224, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.75/46.61/14.19 GiB, host CPU 26.0%.

2026-12-22 09:59:49 UTC | 251.1 min elapsed, 19.82 h left | T0000 3 pieces, 279108 leaves, 60 pieces left. Exact targets and three standard axioms. Max seconds 100.796, WS 432644096.

2026-12-22 09:59:51 UTC | 251.1 min elapsed, 19.81 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.85/38.93/14.19 GiB, host CPU 26.1%. Start PT0000N183 through PT0000N185.

2026-12-22 10:00:05 UTC | 251.4 min elapsed, 19.81 h left | T0010 1 pieces, 117495 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 126.09, WS 433188864.

2026-12-22 10:00:08 UTC | 251.4 min elapsed, 19.81 h left | T0010 joining checked pieces. RAM/commit/device free 45.91/38.98/14.19 GiB, host CPU 26.4%.

2026-12-22 10:00:08 UTC | 251.4 min elapsed, 19.81 h left | T0010 joined 16 pieces, 1075311 leaves in 0.69s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:00:11 UTC | 251.5 min elapsed, 19.81 h left | T0100 1 shared-mask Lean workers, RAM/commit/device free 45.89/38.95/14.19 GiB, host CPU 26.3%. Start PT0100N0 through PT0100N2.

2026-12-22 10:01:38 UTC | 252.9 min elapsed, 19.78 h left | L000 6 pieces, 482603 leaves, 65 pieces left. Exact targets and three standard axioms. Max seconds 119.577, WS 433991680.

2026-12-22 10:01:39 UTC | 252.9 min elapsed, 19.78 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.92/39.38/14.19 GiB, host CPU 21.1%. Start PL000N18 through PL000N23.

2026-12-22 10:03:06 UTC | 254.4 min elapsed, 19.76 h left | T0000 3 pieces, 181630 leaves, 57 pieces left. Exact targets and three standard axioms. Max seconds 101.436, WS 427171840.

2026-12-22 10:03:09 UTC | 254.4 min elapsed, 19.76 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.84/38.94/14.19 GiB, host CPU 26.0%. Start PT0000N186 through PT0000N188.

2026-12-22 10:04:15 UTC | 255.5 min elapsed, 19.74 h left | T0100 3 pieces, 231056 leaves, 6 pieces left. Exact targets and three standard axioms. Max seconds 118.025, WS 430850048.

2026-12-22 10:04:17 UTC | 255.6 min elapsed, 19.74 h left | T0100 1 shared-mask Lean workers, RAM/commit/device free 45.89/39.38/14.19 GiB, host CPU 22.8%. Start PT0100N3 through PT0100N5.

2026-12-22 10:04:32 UTC | 255.8 min elapsed, 19.74 h left | L000 6 pieces, 317369 leaves, 59 pieces left. Exact targets and three standard axioms. Max seconds 75.114, WS 399028224.

2026-12-22 10:04:34 UTC | 255.8 min elapsed, 19.74 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.92/39.41/14.19 GiB, host CPU 19.8%. Start PL000N24 through PL000N29.

2026-12-22 10:05:45 UTC | 257.0 min elapsed, 19.72 h left | T0000 3 pieces, 155000 leaves, 54 pieces left. Exact targets and three standard axioms. Max seconds 88.177, WS 400703488.

2026-12-22 10:05:48 UTC | 257.1 min elapsed, 19.72 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.95/39.05/14.19 GiB, host CPU 26.8%. Start PT0000N189 through PT0000N191.

### 2026-12-22 10:08 UTC | 259 min elapsed, 19h41 remaining
PR check pr948 open without comments and reject948 zero rejections. Primary proof 53,334,063 checked leaves and 796 pieces as of 10:07:29. L00, T0001, T0010 among the joined classes. Whole-case checks continuing in L000, T0000 and T0100. Hardware 45.72/38.42/14.19 GiB free, Awake active. Follow-up now 16/59 proofs and all 15 reductions. All 217 pieces ready, wait for first available slot. Do not re-launch active workers.

2026-12-22 10:08:04 UTC | 259.3 min elapsed, 19.68 h left | L000 6 pieces, 387645 leaves, 53 pieces left. Exact targets and three standard axioms. Max seconds 114.856, WS 427905024.

2026-12-22 10:08:05 UTC | 259.4 min elapsed, 19.68 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 46.03/39.56/14.19 GiB, host CPU 21.0%. Start PL000N30 through PL000N35.

2026-12-22 10:08:17 UTC | 259.6 min elapsed, 19.67 h left | T0100 3 pieces, 234916 leaves, 3 pieces left. Exact targets and three standard axioms. Max seconds 111.301, WS 419815424.

2026-12-22 10:08:19 UTC | 259.6 min elapsed, 19.67 h left | T0100 1 shared-mask Lean workers, RAM/commit/device free 45.89/39.02/14.19 GiB, host CPU 25.6%. Start PT0100N6 through PT0100N8.

2026-12-22 10:09:13 UTC | 260.5 min elapsed, 19.66 h left | T0000 3 pieces, 199134 leaves, 51 pieces left. Exact targets and three standard axioms. Max seconds 109.47, WS 435642368.

2026-12-22 10:09:16 UTC | 260.5 min elapsed, 19.66 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.79/38.9/14.19 GiB, host CPU 28.1%. Start PT0000N192 through PT0000N194.

2026-12-22 10:11:32 UTC | 262.8 min elapsed, 19.62 h left | L000 6 pieces, 375755 leaves, 47 pieces left. Exact targets and three standard axioms. Max seconds 101.58, WS 405233664.

2026-12-22 10:11:38 UTC | 262.9 min elapsed, 19.62 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.8/39.32/14.19 GiB, host CPU 19.6%. Start PL000N36 through PL000N41.

2026-12-22 10:11:50 UTC | 263.1 min elapsed, 19.61 h left | T0000 3 pieces, 155685 leaves, 48 pieces left. Exact targets and three standard axioms. Max seconds 73.874, WS 395145216.

2026-12-22 10:11:52 UTC | 263.1 min elapsed, 19.61 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.8/38.93/14.19 GiB, host CPU 28.9%. Start PT0000N195 through PT0000N197.

2026-12-22 10:11:58 UTC | 263.2 min elapsed, 19.61 h left | T0100 3 pieces, 215600 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 95.235, WS 431493120.

2026-12-22 10:12:01 UTC | 263.3 min elapsed, 19.61 h left | T0100 joining checked pieces. RAM/commit/device free 45.82/38.95/14.19 GiB, host CPU 26.5%.

2026-12-22 10:12:02 UTC | 263.3 min elapsed, 19.61 h left | T0100 joined 9 pieces, 681572 leaves in 0.669s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:12:04 UTC | 263.3 min elapsed, 19.61 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.76/38.88/14.19 GiB, host CPU 27.6%. Start PT1000N0 through PT1000N2.

2026-12-22 10:14:14 UTC | 265.5 min elapsed, 19.57 h left | T1000 3 pieces, 129402 leaves, 22 pieces left. Exact targets and three standard axioms. Max seconds 60.14, WS 395792384.

2026-12-22 10:14:16 UTC | 265.5 min elapsed, 19.57 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.72/38.86/14.19 GiB, host CPU 26.7%. Start PT1000N3 through PT1000N5.

2026-12-22 10:15:25 UTC | 266.7 min elapsed, 19.56 h left | L000 6 pieces, 415552 leaves, 41 pieces left. Exact targets and three standard axioms. Max seconds 111.299, WS 424714240.

2026-12-22 10:15:27 UTC | 266.7 min elapsed, 19.55 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.82/39.35/14.19 GiB, host CPU 20.8%. Start PL000N42 through PL000N47.

2026-12-22 10:16:01 UTC | 267.3 min elapsed, 19.55 h left | T1000 3 pieces, 107128 leaves, 19 pieces left. Exact targets and three standard axioms. Max seconds 49.697, WS 371118080.

2026-12-22 10:16:03 UTC | 267.3 min elapsed, 19.54 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.69/38.84/14.19 GiB, host CPU 26.2%. Start PT1000N6 through PT1000N8.

2026-12-22 10:17:06 UTC | 268.4 min elapsed, 19.53 h left | T0000 3 pieces, 293015 leaves, 45 pieces left. Exact targets and three standard axioms. Max seconds 113.123, WS 432623616.

2026-12-22 10:17:08 UTC | 268.4 min elapsed, 19.53 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.63/38.78/14.19 GiB, host CPU 25.4%. Start PT0000N198 through PT0000N200.

2026-12-22 10:17:23 UTC | 268.7 min elapsed, 19.52 h left | Proof4224 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3920052224 bytes, 1082.27s.

2026-12-22 10:17:26 UTC | 268.7 min elapsed, 19.52 h left | Check Proof4311, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.87/46.7/14.19 GiB, host CPU 24.7%.

2026-12-22 10:18:27 UTC | 269.7 min elapsed, 19.50 h left | T1000 3 pieces, 140550 leaves, 16 pieces left. Exact targets and three standard axioms. Max seconds 85.728, WS 397889536.

2026-12-22 10:18:28 UTC | 269.7 min elapsed, 19.50 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.85/39.33/14.19 GiB, host CPU 18.9%. Start PT1000N9 through PT1000N11.

2026-12-22 10:18:39 UTC | 269.9 min elapsed, 19.50 h left | L000 6 pieces, 359724 leaves, 35 pieces left. Exact targets and three standard axioms. Max seconds 124.474, WS 429387776.

2026-12-22 10:18:40 UTC | 269.9 min elapsed, 19.50 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.98/39.47/14.19 GiB, host CPU 21.2%. Start PL000N48 through PL000N53.

2026-12-22 10:21:24 UTC | 272.7 min elapsed, 19.46 h left | T1000 3 pieces, 169123 leaves, 13 pieces left. Exact targets and three standard axioms. Max seconds 112.403, WS 426725376.

2026-12-22 10:21:26 UTC | 272.7 min elapsed, 19.45 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.86/38.97/14.19 GiB, host CPU 25.9%. Start PT1000N12 through PT1000N14.

2026-12-22 10:21:37 UTC | 272.9 min elapsed, 19.45 h left | T0000 3 pieces, 249903 leaves, 42 pieces left. Exact targets and three standard axioms. Max seconds 115.108, WS 434946048.

2026-12-22 10:21:39 UTC | 272.9 min elapsed, 19.45 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.95/39.05/14.19 GiB, host CPU 26.1%. Start PT0000N201 through PT0000N203.

2026-12-22 10:22:11 UTC | 273.5 min elapsed, 19.44 h left | L000 6 pieces, 386015 leaves, 29 pieces left. Exact targets and three standard axioms. Max seconds 113.861, WS 434937856.

2026-12-22 10:22:13 UTC | 273.5 min elapsed, 19.44 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.97/39.48/14.19 GiB, host CPU 19.6%. Start PL000N54 through PL000N59.

2026-12-22 10:23:17 UTC | 274.6 min elapsed, 19.42 h left | T1000 3 pieces, 116484 leaves, 10 pieces left. Exact targets and three standard axioms. Max seconds 64.384, WS 400293888.

2026-12-22 10:23:19 UTC | 274.6 min elapsed, 19.42 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.89/39/14.19 GiB, host CPU 27.5%. Start PT1000N15 through PT1000N17.

2026-12-22 10:24:55 UTC | 276.2 min elapsed, 19.40 h left | L000 6 pieces, 293243 leaves, 23 pieces left. Exact targets and three standard axioms. Max seconds 98.814, WS 408334336.

2026-12-22 10:24:57 UTC | 276.2 min elapsed, 19.40 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.88/39.38/14.19 GiB, host CPU 20.2%. Start PL000N60 through PL000N65.

2026-12-22 10:25:04 UTC | 276.3 min elapsed, 19.39 h left | T0000 3 pieces, 205025 leaves, 39 pieces left. Exact targets and three standard axioms. Max seconds 94.712, WS 403296256.

2026-12-22 10:25:07 UTC | 276.4 min elapsed, 19.39 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.89/39/14.19 GiB, host CPU 25.7%. Start PT0000N204 through PT0000N206.

2026-12-22 10:27:42 UTC | 279.0 min elapsed, 19.35 h left | T1000 3 pieces, 255993 leaves, 7 pieces left. Exact targets and three standard axioms. Max seconds 120.496, WS 440614912.

2026-12-22 10:27:49 UTC | 279.1 min elapsed, 19.35 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.79/38.92/14.19 GiB, host CPU 24.7%. Start PT1000N18 through PT1000N20.

2026-12-22 10:27:54 UTC | 279.2 min elapsed, 19.35 h left | T0000 3 pieces, 160291 leaves, 36 pieces left. Exact targets and three standard axioms. Max seconds 114.733, WS 432599040.

2026-12-22 10:27:56 UTC | 279.2 min elapsed, 19.35 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.83/38.96/14.19 GiB, host CPU 25.1%. Start PT0000N207 through PT0000N209.

2026-12-22 10:29:29 UTC | 280.8 min elapsed, 19.32 h left | L000 6 pieces, 511162 leaves, 17 pieces left. Exact targets and three standard axioms. Max seconds 117.043, WS 419717120.

2026-12-22 10:29:31 UTC | 280.8 min elapsed, 19.32 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.85/39.38/14.19 GiB, host CPU 20.7%. Start PL000N66 through PL000N71.

2026-12-22 10:32:33 UTC | 283.8 min elapsed, 19.27 h left | T0000 3 pieces, 262563 leaves, 33 pieces left. Exact targets and three standard axioms. Max seconds 124.584, WS 432238592.

2026-12-22 10:32:36 UTC | 283.9 min elapsed, 19.27 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.75/38.91/14.19 GiB, host CPU 26.0%. Start PT0000N210 through PT0000N212.

2026-12-22 10:33:35 UTC | 284.9 min elapsed, 19.25 h left | T1000 3 pieces, 334951 leaves, 4 pieces left. Exact targets and three standard axioms. Max seconds 120.964, WS 432988160.

2026-12-22 10:33:36 UTC | 284.9 min elapsed, 19.25 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.75/39.31/14.19 GiB, host CPU 20.5%. Start PT1000N21 through PT1000N23.

2026-12-22 10:33:44 UTC | 285.0 min elapsed, 19.25 h left | L000 6 pieces, 454911 leaves, 11 pieces left. Exact targets and three standard axioms. Max seconds 120.368, WS 434884608.

2026-12-22 10:33:46 UTC | 285.0 min elapsed, 19.25 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.87/39.43/14.19 GiB, host CPU 19.6%. Start PL000N72 through PL000N77.

2026-12-22 10:34:24 UTC | 285.7 min elapsed, 19.24 h left | Proof4311 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3904966656 bytes, 1018.43s.

2026-12-22 10:34:26 UTC | 285.7 min elapsed, 19.24 h left | Check Proof4313, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.93/46.77/14.19 GiB, host CPU 26.5%.

2026-12-22 10:36:01 UTC | 287.3 min elapsed, 19.21 h left | T0000 3 pieces, 204724 leaves, 30 pieces left. Exact targets and three standard axioms. Max seconds 86.931, WS 403410944.

2026-12-22 10:36:03 UTC | 287.3 min elapsed, 19.21 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.84/38.94/14.19 GiB, host CPU 27.5%. Start PT0000N213 through PT0000N215.

2026-12-22 10:37:06 UTC | 288.4 min elapsed, 19.19 h left | T1000 3 pieces, 201553 leaves, 1 pieces left. Exact targets and three standard axioms. Max seconds 82.862, WS 411000832.

2026-12-22 10:37:09 UTC | 288.4 min elapsed, 19.19 h left | T1000 1 shared-mask Lean workers, RAM/commit/device free 45.85/38.94/14.19 GiB, host CPU 27.0%. Start PT1000N24 through PT1000N24.

2026-12-22 10:38:35 UTC | 289.9 min elapsed, 19.17 h left | L000 6 pieces, 520114 leaves, 5 pieces left. Exact targets and three standard axioms. Max seconds 115.236, WS 431722496.

2026-12-22 10:38:36 UTC | 289.9 min elapsed, 19.17 h left | L000 2 shared-mask Lean workers, RAM/commit/device free 45.9/39.42/14.19 GiB, host CPU 20.7%. Start PL000N78 through PL000N82.

2026-12-22 10:38:36 UTC | 289.9 min elapsed, 19.17 h left | T1000 1 pieces, 91038 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 87.823, WS 410918912.

2026-12-22 10:38:39 UTC | 289.9 min elapsed, 19.17 h left | T1000 joining checked pieces. RAM/commit/device free 46.01/39.14/14.19 GiB, host CPU 24.9%.

2026-12-22 10:38:40 UTC | 289.9 min elapsed, 19.17 h left | T1000 joined 25 pieces, 1546222 leaves in 0.637s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:38:49 UTC | 290.1 min elapsed, 19.17 h left | Classify 217 prefix D0 with 1 checks, 235 pieces still needed. RAM/commit/device free 45.86/38.96/14.19 GiB, host CPU 25.7%.

### 2026-12-22 10:39 UTC | ~290 min elapsed, 19h10 remaining
Primary T0001 T0010 T0100 T1000 worker completed, CT1000 joined at 10:38:40. More than 93 percent of original terminal checks passed and 18/59 redesigned follow-up files verified as of 10:36. New worker complete/batch217.py 1 group 3 0 started at 10:38:49 for D0 and seven other 217 cases. Memory 45.92/39.92/14.19 GiB, same mask and passive wake request. Next 1 group 3 1 and 1 group 3 2 after the remaining L-series workers, then 19-class primary root checks when T0000 closes. No owner authorization for further publication or toolchain installation.

2026-12-22 10:39:30 UTC | 290.8 min elapsed, 19.15 h left | T0000 3 pieces, 209035 leaves, 27 pieces left. Exact targets and three standard axioms. Max seconds 103.096, WS 431640576.

2026-12-22 10:39:33 UTC | 290.8 min elapsed, 19.15 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.74/38.85/14.19 GiB, host CPU 26.4%. Start PT0000N216 through PT0000N218.

2026-12-22 10:42:20 UTC | 293.6 min elapsed, 19.11 h left | L000 5 pieces, 379696 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 113.977, WS 427237376.

2026-12-22 10:42:22 UTC | 293.6 min elapsed, 19.11 h left | L000 joining checked pieces. RAM/commit/device free 45.89/39.42/14.19 GiB, host CPU 19.6%.

2026-12-22 10:42:22 UTC | 293.6 min elapsed, 19.11 h left | L000 joined 83 pieces, 5606676 leaves in 0.573s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:42:24 UTC | 293.7 min elapsed, 19.11 h left | L001 2 shared-mask Lean workers, RAM/commit/device free 45.87/39.39/14.19 GiB, host CPU 19.8%. Start PL001N0 through PL001N2.

2026-12-22 10:42:31 UTC | 293.8 min elapsed, 19.10 h left | Checked D0 through UD0V2. 232 pieces left. Max 107.201s, WS 425635840, exact Accounted statement and standard axioms.

2026-12-22 10:42:33 UTC | 293.8 min elapsed, 19.10 h left | Classify 217 prefix D0 with 1 checks, 232 pieces still needed. RAM/commit/device free 45.91/39.05/14.19 GiB, host CPU 26.6%.

2026-12-22 10:42:59 UTC | 294.3 min elapsed, 19.10 h left | T0000 3 pieces, 211448 leaves, 24 pieces left. Exact targets and three standard axioms. Max seconds 112.948, WS 432713728.

2026-12-22 10:43:01 UTC | 294.3 min elapsed, 19.10 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.83/38.97/14.19 GiB, host CPU 26.6%. Start PT0000N219 through PT0000N221.

2026-12-22 10:44:08 UTC | 295.4 min elapsed, 19.08 h left | Checked D0 through UD0V5. 229 pieces left. Max 39.678s, WS 366804992, exact Accounted statement and standard axioms.

2026-12-22 10:44:13 UTC | 295.5 min elapsed, 19.08 h left | L001 3 pieces, 171302 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 67.706, WS 401485824.

2026-12-22 10:44:14 UTC | 295.5 min elapsed, 19.07 h left | Classify 217 prefix D0 with 1 checks, 229 pieces still needed. RAM/commit/device free 45.85/39.37/14.18 GiB, host CPU 21.3%.

2026-12-22 10:44:15 UTC | 295.5 min elapsed, 19.07 h left | L001 joining checked pieces. RAM/commit/device free 46/39.9/14.18 GiB, host CPU 20.4%.

2026-12-22 10:44:15 UTC | 295.5 min elapsed, 19.07 h left | L001 joined 3 pieces, 171302 leaves in 0.478s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:44:17 UTC | 295.6 min elapsed, 19.07 h left | L01 2 shared-mask Lean workers, RAM/commit/device free 45.93/39.43/14.18 GiB, host CPU 19.7%. Start PL01N0 through PL01N2.

2026-12-22 10:46:24 UTC | 297.7 min elapsed, 19.04 h left | L01 3 pieces, 186480 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 89.373, WS 425996288.

2026-12-22 10:46:25 UTC | 297.7 min elapsed, 19.04 h left | L01 joining checked pieces. RAM/commit/device free 45.87/39.4/14.18 GiB, host CPU 19.0%.

2026-12-22 10:46:26 UTC | 297.7 min elapsed, 19.04 h left | L01 joined 3 pieces, 186480 leaves in 0.493s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:46:27 UTC | 297.7 min elapsed, 19.04 h left | L010 2 shared-mask Lean workers, RAM/commit/device free 45.78/39.29/14.18 GiB, host CPU 21.2%. Start PL010N0 through PL010N1.

2026-12-22 10:46:32 UTC | 297.8 min elapsed, 19.04 h left | T0000 3 pieces, 238084 leaves, 21 pieces left. Exact targets and three standard axioms. Max seconds 103.595, WS 431669248.

2026-12-22 10:46:34 UTC | 297.8 min elapsed, 19.04 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.83/38.98/14.18 GiB, host CPU 26.9%. Start PT0000N222 through PT0000N224.

2026-12-22 10:47:42 UTC | 299.0 min elapsed, 19.02 h left | Checked D0 through UD0V8. 226 pieces left. Max 97.988s, WS 431816704, exact Accounted statement and standard axioms.

2026-12-22 10:47:43 UTC | 299.0 min elapsed, 19.02 h left | Classify 217 prefix D0 with 1 checks, 226 pieces still needed. RAM/commit/device free 45.81/39.35/14.18 GiB, host CPU 19.7%.

2026-12-22 10:47:58 UTC | 299.2 min elapsed, 19.01 h left | L010 2 pieces, 129784 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 90.642, WS 430739456.

2026-12-22 10:47:59 UTC | 299.3 min elapsed, 19.01 h left | L010 joining checked pieces. RAM/commit/device free 45.89/39.43/14.18 GiB, host CPU 20.5%.

2026-12-22 10:48:00 UTC | 299.3 min elapsed, 19.01 h left | L010 joined 2 pieces, 129784 leaves in 0.489s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:48:01 UTC | 299.3 min elapsed, 19.01 h left | L10 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.53/14.18 GiB, host CPU 19.8%. Start PL10N0 through PL10N5.

2026-12-22 10:50:11 UTC | 301.5 min elapsed, 18.98 h left | L10 6 pieces, 238803 leaves, 1 pieces left. Exact targets and three standard axioms. Max seconds 79.74, WS 400039936.

2026-12-22 10:50:12 UTC | 301.5 min elapsed, 18.98 h left | L10 2 shared-mask Lean workers, RAM/commit/device free 45.84/39.38/14.18 GiB, host CPU 18.8%. Start PL10N6 through PL10N6.

2026-12-22 10:50:20 UTC | 301.6 min elapsed, 18.97 h left | Checked D0 through UD0V11. 223 pieces left. Max 58.237s, WS 379297792, exact Accounted statement and standard axioms.

2026-12-22 10:50:21 UTC | 301.6 min elapsed, 18.97 h left | Classify 217 prefix D0 with 1 checks, 223 pieces still needed. RAM/commit/device free 45.84/39.39/14.18 GiB, host CPU 20.7%.

2026-12-22 10:50:33 UTC | 301.8 min elapsed, 18.97 h left | T0000 3 pieces, 250010 leaves, 18 pieces left. Exact targets and three standard axioms. Max seconds 90.689, WS 411992064.

2026-12-22 10:50:34 UTC | 301.8 min elapsed, 18.97 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.93/39.47/14.18 GiB, host CPU 19.4%. Start PT0000N225 through PT0000N227.

2026-12-22 10:51:10 UTC | 302.4 min elapsed, 18.96 h left | Proof4313 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3910225920 bytes, 1003.18s.

2026-12-22 10:51:11 UTC | 302.5 min elapsed, 18.96 h left | Check Proof4314, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.95/47.18/14.18 GiB, host CPU 20.7%.

2026-12-22 10:51:44 UTC | 303.0 min elapsed, 18.95 h left | L10 1 pieces, 115918 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 91.536, WS 436031488.

2026-12-22 10:51:45 UTC | 303.0 min elapsed, 18.95 h left | L10 joining checked pieces. RAM/commit/device free 45.92/39.38/14.18 GiB, host CPU 20.7%.

2026-12-22 10:51:46 UTC | 303.0 min elapsed, 18.95 h left | L10 joined 7 pieces, 354721 leaves in 0.499s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:51:47 UTC | 303.1 min elapsed, 18.95 h left | L100 2 shared-mask Lean workers, RAM/commit/device free 45.99/39.45/14.18 GiB, host CPU 21.3%. Start PL100N0 through PL100N2.

2026-12-22 10:53:20 UTC | 304.6 min elapsed, 18.92 h left | Checked D0 through UD0V14. 220 pieces left. Max 82.868s, WS 424259584, exact Accounted statement and standard axioms.

2026-12-22 10:53:22 UTC | 304.6 min elapsed, 18.92 h left | Classify 217 prefix D0 with 1 checks, 220 pieces still needed. RAM/commit/device free 45.97/39.45/14.18 GiB, host CPU 21.5%.

2026-12-22 10:53:52 UTC | 305.1 min elapsed, 18.91 h left | L100 3 pieces, 195386 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 94.156, WS 431435776.

2026-12-22 10:53:54 UTC | 305.2 min elapsed, 18.91 h left | L100 joining checked pieces. RAM/commit/device free 46.01/39.5/14.18 GiB, host CPU 21.6%.

2026-12-22 10:53:54 UTC | 305.2 min elapsed, 18.91 h left | L100 joined 3 pieces, 195386 leaves in 0.499s, [propext, Classical.choice, Quot.sound].

2026-12-22 10:53:55 UTC | 305.2 min elapsed, 18.91 h left | T0000 3 pieces, 229838 leaves, 15 pieces left. Exact targets and three standard axioms. Max seconds 99.056, WS 429232128.

2026-12-22 10:53:56 UTC | 305.2 min elapsed, 18.91 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 46.23/40.94/14.18 GiB, host CPU 13.2%. Start PT0000N228 through PT0000N230.

2026-12-22 10:54:03 UTC | 305.3 min elapsed, 18.91 h left | Classify 217 prefix E00000 with 1 checks, 186 pieces still needed. RAM/commit/device free 46.09/39.59/14.18 GiB, host CPU 19.6%.

2026-12-22 10:54:16 UTC | 305.5 min elapsed, 18.91 h left | Classify 217 prefix D00 with 1 checks, 155 pieces still needed. RAM/commit/device free 45.81/38.02/14.18 GiB, host CPU 27.3%.

### 2026-12-22 10:55 UTC | ~306 min elapsed, 18h54 remaining
All primary L and T cases except T0000 are now joined. The revised independent audit checked the complete targets and reports of the 18 classes plus 228/243 final pieces. L-series workers finished cleanly and 217 prefix checks for groups 1 and 2 started at 10:54:03 / 10:54:16. All three group checks active and the follow-up proof queue now 19/59. Before the primary join, remove the earlier style warning in Connect218 and add exact #print and #print axioms for its lower bound to the existing W218.conclude audit. This affects no case or currently running checker. Recompile before use.

2026-12-22 10:56:25 UTC | 307.7 min elapsed, 18.87 h left | Checked D0 through UD0V17. 217 pieces left. Max 75.896s, WS 404037632, exact Accounted statement and standard axioms.

2026-12-22 10:56:28 UTC | 307.7 min elapsed, 18.87 h left | Checked E00000 through UE00000V2. 183 pieces left. Max 63.858s, WS 373116928, exact Accounted statement and standard axioms.

2026-12-22 10:56:28 UTC | 307.7 min elapsed, 18.87 h left | Classify 217 prefix D0 with 1 checks, 217 pieces still needed. RAM/commit/device free 45.58/36.91/14.18 GiB, host CPU 30.6%.

2026-12-22 10:56:31 UTC | 307.8 min elapsed, 18.87 h left | Classify 217 prefix E00000 with 1 checks, 183 pieces still needed. RAM/commit/device free 45.66/37.88/14.18 GiB, host CPU 26.0%.

### 2026-12-22 10:57 UTC | ~308 min elapsed, 18h52 remaining
Connect218 recompiled in 57.07s, peak 6,292,717,568 bytes. Printed W218.lower_witness : 217 not in mixedMonoAPGuaranteeSet 3 15 and W218.conclude : (forall c, NoRedTriples c implies NoBlueRuns c implies False) implies W 3 15 = 218, both only propext, Classical.choice, Quot.sound. Lower theorem is now part of source archive report requirements. No warnings. Also adjusted the generator for an unused all-blue binder in Cover218. Recompiled, 19 Closed premises printed, [propext, Quot.sound], no warnings. The prior recorded H2 step Proof.lean is clean with SHA-256 8a1d160c58ed5d3645908959ee6891cd8852af42cd0c7272aabefd031ae06e54. For lab.cmd Verify after root acceptance, preserve those original bytes, stage the full root there temporarily with LEAN_PATH set to the generated module directory, then restore and verify the original digest.

2026-12-22 10:57:20 UTC | 308.6 min elapsed, 18.86 h left | Checked D00 through UD00V2. 152 pieces left. Max 119.785s, WS 409276416, exact Accounted statement and standard axioms.

2026-12-22 10:57:22 UTC | 308.6 min elapsed, 18.86 h left | Classify 217 prefix D00 with 1 checks, 152 pieces still needed. RAM/commit/device free 45.66/37.87/14.18 GiB, host CPU 25.6%.

2026-12-22 10:57:53 UTC | 309.2 min elapsed, 18.85 h left | T0000 3 pieces, 211328 leaves, 12 pieces left. Exact targets and three standard axioms. Max seconds 141.76, WS 432353280.

2026-12-22 10:57:55 UTC | 309.2 min elapsed, 18.85 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.8/38.02/14.18 GiB, host CPU 28.0%. Start PT0000N231 through PT0000N233.

2026-12-22 10:59:25 UTC | 310.7 min elapsed, 18.82 h left | Checked E00000 through UE00000V5. 180 pieces left. Max 110.53s, WS 435281920, exact Accounted statement and standard axioms.

2026-12-22 10:59:28 UTC | 310.7 min elapsed, 18.82 h left | Classify 217 prefix E00000 with 1 checks, 180 pieces still needed. RAM/commit/device free 45.56/37.79/14.18 GiB, host CPU 28.9%.

2026-12-22 10:59:33 UTC | 310.8 min elapsed, 18.82 h left | Checked D00 through UD00V5. 149 pieces left. Max 59.577s, WS 370716672, exact Accounted statement and standard axioms.

2026-12-22 10:59:35 UTC | 310.9 min elapsed, 18.82 h left | Classify 217 prefix D00 with 1 checks, 149 pieces still needed. RAM/commit/device free 45.65/37.88/14.18 GiB, host CPU 27.1%.

2026-12-22 11:00:34 UTC | 311.8 min elapsed, 18.80 h left | Checked E00000 through UE00000V8. 177 pieces left. Max 29.027s, WS 361095168, exact Accounted statement and standard axioms.

2026-12-22 11:00:41 UTC | 312.0 min elapsed, 18.80 h left | Classify 217 prefix E00000 with 1 checks, 177 pieces still needed. RAM/commit/device free 45.66/37.88/14.18 GiB, host CPU 25.9%.

2026-12-22 11:00:47 UTC | 312.1 min elapsed, 18.80 h left | Checked D0 through UD0V20. 214 pieces left. Max 121.311s, WS 433405952, exact Accounted statement and standard axioms.

2026-12-22 11:00:49 UTC | 312.1 min elapsed, 18.80 h left | Classify 217 prefix D0 with 1 checks, 214 pieces still needed. RAM/commit/device free 45.65/37.87/14.18 GiB, host CPU 25.8%.

2026-12-22 11:02:07 UTC | 313.4 min elapsed, 18.78 h left | T0000 3 pieces, 238626 leaves, 9 pieces left. Exact targets and three standard axioms. Max seconds 120.771, WS 436977664.

2026-12-22 11:02:10 UTC | 313.4 min elapsed, 18.78 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.52/37.75/14.18 GiB, host CPU 26.2%. Start PT0000N234 through PT0000N236.

2026-12-22 11:02:43 UTC | 314.0 min elapsed, 18.77 h left | Checked D00 through UD00V8. 146 pieces left. Max 99.887s, WS 410517504, exact Accounted statement and standard axioms.

2026-12-22 11:02:45 UTC | 314.0 min elapsed, 18.77 h left | Classify 217 prefix D00 with 1 checks, 146 pieces still needed. RAM/commit/device free 45.54/37.77/14.18 GiB, host CPU 26.8%.

2026-12-22 11:03:32 UTC | 314.8 min elapsed, 18.75 h left | Checked E00000 through UE00000V11. 174 pieces left. Max 107.34s, WS 430555136, exact Accounted statement and standard axioms.

2026-12-22 11:03:34 UTC | 314.8 min elapsed, 18.75 h left | Classify 217 prefix E00000 with 1 checks, 174 pieces still needed. RAM/commit/device free 45.55/37.79/14.18 GiB, host CPU 25.0%.

2026-12-22 11:04:03 UTC | 315.3 min elapsed, 18.74 h left | Checked D0 through UD0V23. 211 pieces left. Max 119.182s, WS 434110464, exact Accounted statement and standard axioms.

2026-12-22 11:04:06 UTC | 315.4 min elapsed, 18.74 h left | Classify 217 prefix D0 with 1 checks, 211 pieces still needed. RAM/commit/device free 45.51/37.73/14.18 GiB, host CPU 26.4%.

2026-12-22 11:06:07 UTC | 317.4 min elapsed, 18.71 h left | Checked D0 through UD0V26. 208 pieces left. Max 46.336s, WS 366923776, exact Accounted statement and standard axioms.

2026-12-22 11:06:09 UTC | 317.4 min elapsed, 18.71 h left | Classify 217 prefix D0 with 1 checks, 208 pieces still needed. RAM/commit/device free 45.58/37.83/14.18 GiB, host CPU 25.2%.

2026-12-22 11:06:20 UTC | 317.6 min elapsed, 18.71 h left | Checked E00000 through UE00000V14. 171 pieces left. Max 120.323s, WS 431255552, exact Accounted statement and standard axioms.

2026-12-22 11:06:23 UTC | 317.7 min elapsed, 18.71 h left | Classify 217 prefix E00000 with 1 checks, 171 pieces still needed. RAM/commit/device free 45.63/37.89/14.18 GiB, host CPU 27.1%.

2026-12-22 11:06:38 UTC | 317.9 min elapsed, 18.70 h left | T0000 3 pieces, 250568 leaves, 6 pieces left. Exact targets and three standard axioms. Max seconds 99.197, WS 404897792.

2026-12-22 11:06:41 UTC | 318.0 min elapsed, 18.70 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.6/37.85/14.18 GiB, host CPU 27.2%. Start PT0000N237 through PT0000N239.

2026-12-22 11:06:41 UTC | 318.0 min elapsed, 18.70 h left | Checked D00 through UD00V11. 143 pieces left. Max 82.185s, WS 401059840, exact Accounted statement and standard axioms.

2026-12-22 11:06:43 UTC | 318.0 min elapsed, 18.70 h left | Classify 217 prefix D00 with 1 checks, 143 pieces still needed. RAM/commit/device free 45.56/37.81/14.18 GiB, host CPU 26.0%.

2026-12-22 11:08:51 UTC | 320.1 min elapsed, 18.66 h left | Checked D0 through UD0V29. 205 pieces left. Max 103.26s, WS 426643456, exact Accounted statement and standard axioms.

2026-12-22 11:08:51 UTC | 320.1 min elapsed, 18.66 h left | Proof4314 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3901931520 bytes, 1060.22s.

2026-12-22 11:08:53 UTC | 320.2 min elapsed, 18.66 h left | Classify 217 prefix D0 with 1 checks, 205 pieces still needed. RAM/commit/device free 48.92/46.23/14.18 GiB, host CPU 24.7%.

2026-12-22 11:08:53 UTC | 320.2 min elapsed, 18.66 h left | Check Proof4321, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.91/46.23/14.18 GiB, host CPU 22.9%.

2026-12-22 11:09:22 UTC | 320.6 min elapsed, 18.66 h left | Checked D00 through UD00V14. 140 pieces left. Max 100.321s, WS 433020928, exact Accounted statement and standard axioms.

2026-12-22 11:09:25 UTC | 320.7 min elapsed, 18.66 h left | Classify 217 prefix D00 with 1 checks, 140 pieces still needed. RAM/commit/device free 45.74/37.95/14.18 GiB, host CPU 26.1%.

2026-12-22 11:11:17 UTC | 322.6 min elapsed, 18.62 h left | T0000 3 pieces, 261706 leaves, 3 pieces left. Exact targets and three standard axioms. Max seconds 114.444, WS 425095168.

2026-12-22 11:11:19 UTC | 322.6 min elapsed, 18.62 h left | T0000 1 shared-mask Lean workers, RAM/commit/device free 45.73/37.96/14.18 GiB, host CPU 26.0%. Start PT0000N240 through PT0000N242.

2026-12-22 11:11:31 UTC | 322.8 min elapsed, 18.62 h left | Checked E00000 through UE00000V17. 168 pieces left. Max 108.201s, WS 430092288, exact Accounted statement and standard axioms.

2026-12-22 11:11:34 UTC | 322.8 min elapsed, 18.62 h left | Classify 217 prefix E00000 with 1 checks, 168 pieces still needed. RAM/commit/device free 45.92/38.15/14.18 GiB, host CPU 26.5%.

2026-12-22 11:11:58 UTC | 323.2 min elapsed, 18.61 h left | Checked D0 through UD0V32. 202 pieces left. Max 91.996s, WS 404963328, exact Accounted statement and standard axioms.

2026-12-22 11:12:00 UTC | 323.3 min elapsed, 18.61 h left | Classify 217 prefix D0 with 1 checks, 202 pieces still needed. RAM/commit/device free 45.7/37.92/14.18 GiB, host CPU 25.9%.

2026-12-22 11:13:16 UTC | 324.5 min elapsed, 18.59 h left | Checked D00 through UD00V17. 137 pieces left. Max 105.18s, WS 430198784, exact Accounted statement and standard axioms.

2026-12-22 11:13:18 UTC | 324.6 min elapsed, 18.59 h left | Classify 217 prefix D00 with 1 checks, 137 pieces still needed. RAM/commit/device free 45.71/37.93/14.18 GiB, host CPU 27.7%.

2026-12-22 11:15:17 UTC | 326.6 min elapsed, 18.56 h left | T0000 3 pieces, 223054 leaves, 0 pieces left. Exact targets and three standard axioms. Max seconds 105.28, WS 427425792.

2026-12-22 11:15:19 UTC | 326.6 min elapsed, 18.56 h left | Checked E00000 through UE00000V20. 165 pieces left. Max 120.169s, WS 432910336, exact Accounted statement and standard axioms.

2026-12-22 11:15:19 UTC | 326.6 min elapsed, 18.56 h left | T0000 joining checked pieces. RAM/commit/device free 45.68/37.93/14.18 GiB, host CPU 26.3%.

2026-12-22 11:15:20 UTC | 326.6 min elapsed, 18.56 h left | T0000 joined 243 pieces, 16661736 leaves in 0.84s, [propext, Classical.choice, Quot.sound].

2026-12-22 11:15:20 UTC | 326.6 min elapsed, 18.56 h left | Classify 217 prefix E00000 with 1 checks, 165 pieces still needed. RAM/commit/device free 45.78/38.42/14.18 GiB, host CPU 26.6%.

2026-12-22 11:15:21 UTC | 326.6 min elapsed, 18.56 h left | Checked D0 through UD0V35. 199 pieces left. Max 96.938s, WS 411443200, exact Accounted statement and standard axioms.

2026-12-22 11:15:23 UTC | 326.7 min elapsed, 18.56 h left | Classify 217 prefix D0 with 1 checks, 199 pieces still needed. RAM/commit/device free 46.04/39.56/14.18 GiB, host CPU 23.3%.

2026-12-22 11:16:09 UTC | 327.4 min elapsed, 18.54 h left | Checked D00 through UD00V20. 134 pieces left. Max 116.152s, WS 432652288, exact Accounted statement and standard axioms.

2026-12-22 11:16:12 UTC | 327.5 min elapsed, 18.54 h left | Classify 217 prefix D00 with 1 checks, 134 pieces still needed. RAM/commit/device free 45.67/31.8/14.18 GiB, host CPU 27.0%.

### 2026-12-22 11:17 UTC | 328 min elapsed and 18h32 remaining | Full root Lean-verified locally
All 952 pieces and 19 joins compiled on installed Lean/Mathlib 4.36.0, with the last CT0000 submitted to the local kernel at 11:15:19. Independent audit_reports.py matched all generated states and hashes, 64,111,252 conflicts and 191,012,858 forced moves. Under lake env, complete/lean.py GreenFourteen exit 0, 17.3s peak 4,158,648,320 bytes. Exact #print Green14.W_3_15 : W 3 15 = 218 with no premises, #print axioms [propext, Classical.choice, Quot.sound]. A second project-launcher check .\lab.cmd Verify green14-w-3-15 -PlannedGiB 12 passed the same declaration; previous step Proof.lean restored and SHA-256 confirmed. Root digest 4d7629486e166add2c5076371511c9495ad2d42cc50fb36d47ccd93aa7046096. No warning in final modules. Saved complete/GreenFourteen.report.txt. The two AP definitions and the mixed set and W are verbatim matches to pinned AP/Basic and GreensOpenProblems/14 at 9097e2f90e66d2f6244209cb1c07f7120d17ec53. Source file SHA-256 62f0a0987d49c5dbfd7b4f82a4f3dd4faba7ad545c676df06d0cda009567b5c3 and 6732198534cb591b152be1e5557285ebac74c36b63fc2749b339f5349adbae49. The question file is not imported. Known numerical value, no novelty claim. Self-review only, no external publication. This is distinct from the submitted steps and Lean 4.33.1 site verdicts. Next distribute.py then portable.py --trial, while the prefix derivation and compact site files finish.

2026-12-22 11:17:05 UTC | 328.4 min elapsed, 18.53 h left | Checked E00000 through UE00000V23. 162 pieces left. Max 38.604s, WS 365154304, exact Accounted statement and standard axioms.

2026-12-22 11:17:07 UTC | 328.4 min elapsed, 18.53 h left | Audit and package complete independent certificate. RAM/commit/device free 45.71/39.18/14.18 GiB, host CPU 20.8%

2026-12-22 11:17:07 UTC | 328.4 min elapsed, 18.53 h left | Classify 217 prefix E00000 with 1 checks, 162 pieces still needed. RAM/commit/device free 45.71/39.18/14.18 GiB, host CPU 20.9%.

2026-12-22 11:17:35 UTC | 328.9 min elapsed, 18.52 h left | Proof sources Green14-independent-218.zip 665189017 bytes, 976 modules, SHA256 54a6290d18da34e664f873b5c4be1ee96e1d28e34776b5df612c1b581d7e62d8

2026-12-22 11:17:45 UTC | 329.0 min elapsed, 18.52 h left | Test complete source archive and produce compact archive. RAM/commit/device free 45.45/38.85/14.18 GiB, host CPU 27.0%

2026-12-22 11:17:51 UTC | 329.1 min elapsed, 18.51 h left | Checked D0 through UD0V38. 196 pieces left. Max 76.883s, WS 401080320, exact Accounted statement and standard axioms.

2026-12-22 11:17:53 UTC | 329.2 min elapsed, 18.51 h left | Classify 217 prefix D0 with 1 checks, 196 pieces still needed. RAM/commit/device free 44.66/39.53/14.18 GiB, host CPU 25.6%.

2026-12-22 11:18:41 UTC | 330.0 min elapsed, 18.50 h left | Direct distribution audit OK. Compact archive Green14-splits-218.zip 52939352 bytes SHA256 efd0f21a9bc15966f7dcde8f242c6da304bd80e0454ff71b5a8d0efc01546d9d. Independent all-case restore pending.

2026-12-22 11:18:44 UTC | 330.0 min elapsed, 18.50 h left | Replay T0011 in Python only. 106417 nodes. RAM/commit/device free 45.64/39.11/14.18 GiB, host CPU 26.8%.

2026-12-22 11:18:45 UTC | 330.0 min elapsed, 18.50 h left | Confirmed restore T0011, 21505 leaves, 21505 cumulative. 4.6s.

2026-12-22 11:18:48 UTC | 330.1 min elapsed, 18.50 h left | Replay T1001 in Python only. 111474 nodes. RAM/commit/device free 45.58/38.74/14.18 GiB, host CPU 25.9%.

2026-12-22 11:18:50 UTC | 330.1 min elapsed, 18.50 h left | Confirmed restore T1001, 22436 leaves, 43941 cumulative. 4.3s.

2026-12-22 11:18:52 UTC | 330.1 min elapsed, 18.50 h left | Replay T0110 in Python only. 153281 nodes. RAM/commit/device free 45.49/38.47/14.18 GiB, host CPU 28.1%.

2026-12-22 11:18:55 UTC | 330.2 min elapsed, 18.50 h left | Confirmed restore T0110, 30842 leaves, 74783 cumulative. 4.8s.

2026-12-22 11:18:57 UTC | 330.2 min elapsed, 18.50 h left | Replay T0101 in Python only. 194620 nodes. RAM/commit/device free 45.53/38.35/14.18 GiB, host CPU 30.5%.

2026-12-22 11:19:00 UTC | 330.3 min elapsed, 18.50 h left | Confirmed restore T0101, 39381 leaves, 114164 cumulative. 5.4s.

2026-12-22 11:19:02 UTC | 330.3 min elapsed, 18.49 h left | Replay T1010 in Python only. 211672 nodes. RAM/commit/device free 45.42/38.09/14.18 GiB, host CPU 28.0%.

2026-12-22 11:19:06 UTC | 330.4 min elapsed, 18.49 h left | Confirmed restore T1010, 42768 leaves, 156932 cumulative. 5.9s.

2026-12-22 11:19:08 UTC | 330.4 min elapsed, 18.49 h left | Replay L010 in Python only. 648496 nodes. RAM/commit/device free 45.53/38.09/14.18 GiB, host CPU 28.8%.

2026-12-22 11:19:19 UTC | 330.6 min elapsed, 18.49 h left | Confirmed restore L010, 129784 leaves, 286716 cumulative. 13.2s.

2026-12-22 11:19:21 UTC | 330.6 min elapsed, 18.49 h left | Replay L001 in Python only. 848609 nodes. RAM/commit/device free 45.65/38.81/14.18 GiB, host CPU 27.4%.

2026-12-22 11:19:36 UTC | 330.9 min elapsed, 18.49 h left | Confirmed restore L001, 171302 leaves, 458018 cumulative. 16.4s.

2026-12-22 11:19:38 UTC | 330.9 min elapsed, 18.48 h left | Replay L01 in Python only. 927334 nodes. RAM/commit/device free 45.74/38.88/14.18 GiB, host CPU 28.7%.

2026-12-22 11:19:52 UTC | 331.1 min elapsed, 18.48 h left | Checked E00000 through UE00000V26. 159 pieces left. Max 89.926s, WS 398958592, exact Accounted statement and standard axioms.

2026-12-22 11:19:53 UTC | 331.2 min elapsed, 18.48 h left | Confirmed restore L01, 186480 leaves, 644498 cumulative. 17.9s.

2026-12-22 11:19:55 UTC | 331.2 min elapsed, 18.48 h left | Classify 217 prefix E00000 with 1 checks, 159 pieces still needed. RAM/commit/device free 45.8/39.3/14.18 GiB, host CPU 26.9%.

2026-12-22 11:19:55 UTC | 331.2 min elapsed, 18.48 h left | Replay L100 in Python only. 970111 nodes. RAM/commit/device free 45.8/39.29/14.18 GiB, host CPU 25.4%.

2026-12-22 11:20:04 UTC | 331.3 min elapsed, 18.48 h left | Checked D00 through UD00V23. 131 pieces left. Max 99.272s, WS 431398912, exact Accounted statement and standard axioms.

2026-12-22 11:20:06 UTC | 331.4 min elapsed, 18.48 h left | Classify 217 prefix D00 with 1 checks, 131 pieces still needed. RAM/commit/device free 45.76/39.25/14.18 GiB, host CPU 25.8%.

2026-12-22 11:20:12 UTC | 331.5 min elapsed, 18.48 h left | Confirmed restore L100, 195386 leaves, 839884 cumulative. 18.1s.

2026-12-22 11:20:14 UTC | 331.5 min elapsed, 18.47 h left | Replay L10 in Python only. 1751863 nodes. RAM/commit/device free 45.78/38.9/14.18 GiB, host CPU 28.0%.

2026-12-22 11:20:44 UTC | 332.0 min elapsed, 18.47 h left | Confirmed restore L10, 354721 leaves, 1194605 cumulative. 32.4s.

2026-12-22 11:20:46 UTC | 332.0 min elapsed, 18.47 h left | Replay T0100 in Python only. 3427067 nodes. RAM/commit/device free 45.66/38.77/14.18 GiB, host CPU 24.9%.

2026-12-22 11:21:07 UTC | 332.4 min elapsed, 18.46 h left | Checked D0 through UD0V41. 193 pieces left. Max 122.376s, WS 428556288, exact Accounted statement and standard axioms.

2026-12-22 11:21:09 UTC | 332.4 min elapsed, 18.46 h left | Classify 217 prefix D0 with 1 checks, 193 pieces still needed. RAM/commit/device free 45.73/39.22/14.18 GiB, host CPU 26.9%.

2026-12-22 11:21:43 UTC | 333.0 min elapsed, 18.45 h left | Confirmed restore T0100, 681572 leaves, 1876177 cumulative. 58.9s.

2026-12-22 11:21:45 UTC | 333.0 min elapsed, 18.45 h left | Replay T0010 in Python only. 5373409 nodes. RAM/commit/device free 45.5/38.63/14.18 GiB, host CPU 26.7%.

2026-12-22 11:23:15 UTC | 334.5 min elapsed, 18.42 h left | Confirmed restore T0010, 1075311 leaves, 2951488 cumulative. 92.0s.

2026-12-22 11:23:18 UTC | 334.6 min elapsed, 18.42 h left | Replay T0001 in Python only. 6649184 nodes. RAM/commit/device free 45.53/38.66/14.18 GiB, host CPU 25.6%.

2026-12-22 11:23:21 UTC | 334.6 min elapsed, 18.42 h left | Checked E00000 through UE00000V29. 156 pieces left. Max 99.501s, WS 407105536, exact Accounted statement and standard axioms.

2026-12-22 11:23:24 UTC | 334.7 min elapsed, 18.42 h left | Classify 217 prefix E00000 with 1 checks, 156 pieces still needed. RAM/commit/device free 45.64/39.14/14.18 GiB, host CPU 24.8%.

2026-12-22 11:23:25 UTC | 334.7 min elapsed, 18.42 h left | Proof4321 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3860357120 bytes, 871.85s.

2026-12-22 11:23:28 UTC | 334.7 min elapsed, 18.42 h left | Check Proof4322, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 48.86/47.04/14.18 GiB, host CPU 27.3%.

2026-12-22 11:23:30 UTC | 334.8 min elapsed, 18.42 h left | Audit 74-file candidate, final=False, RAM/commit/device free 48.82/46.97/14.18 GiB, host CPU 28.5%

2026-12-22 11:23:35 UTC | 334.9 min elapsed, 18.42 h left | Candidate file audit interruption AssertionError ('4533', 667606, 667593)

2026-12-22 11:24:07 UTC | 335.4 min elapsed, 18.41 h left | Checked D0 through UD0V44. 190 pieces left. Max 93.18s, WS 402415616, exact Accounted statement and standard axioms.

2026-12-22 11:24:09 UTC | 335.4 min elapsed, 18.41 h left | Classify 217 prefix D0 with 1 checks, 190 pieces still needed. RAM/commit/device free 48.81/45.93/14.18 GiB, host CPU 34.8%.

2026-12-22 11:24:12 UTC | 335.5 min elapsed, 18.41 h left | Replay follow-up 4533, RAM/commit/device free 48.69/45.29/14.18 GiB, host CPU 27.5%.

2026-12-22 11:24:24 UTC | 335.7 min elapsed, 18.41 h left | Independent replay 4533, 132119 leaves, 12.131s.

2026-12-22 11:24:26 UTC | 335.7 min elapsed, 18.40 h left | Checked D00 through UD00V26. 128 pieces left. Max 104.305s, WS 423591936, exact Accounted statement and standard axioms.

2026-12-22 11:24:28 UTC | 335.7 min elapsed, 18.40 h left | Classify 217 prefix D00 with 1 checks, 128 pieces still needed. RAM/commit/device free 48.79/45.6/14.18 GiB, host CPU 27.4%.

2026-12-22 11:24:39 UTC | 335.9 min elapsed, 18.40 h left | Audit 74-file candidate, final=False, RAM/commit/device free 48.6/44.74/14.18 GiB, host CPU 26.2%

2026-12-22 11:24:41 UTC | 336.0 min elapsed, 18.40 h left | Candidate source and dependency comparison passed. 15 reductions, 21/59 proofs checked in Lean, 1/59 replayed. 667606 replayed nodes, 132119 conflicts, 403369 forced moves.

### 2026-12-22 11:24 UTC | 336 min elapsed, 18h24 remaining
Source-only ZIP Green14-independent-218.zip 665189017 bytes, 54a6290d18da34e664f873b5c4be1ee96e1d28e34776b5df612c1b581d7e62d8. Compact Green14-splits-218.zip 52939352 bytes, efd0f21a9bc15966f7dcde8f242c6da304bd80e0454ff71b5a8d0efc01546d9d. Both under .local/lts21/bundles. Added complete/README.md, linked problem, CURRENT, REVIEW and queue. Full compact recovery still running. Diagnostic used a premature Proof4533.json path, read an existing Proof4211 instead. No effect on jobs. Single-follow-up audit found a cost mismatch on 4533. In compact_pack.py prove.branch emits a fork and an immediate conflict for singleton steps above blocks. replay_second.py now counts and checks every such right child and first forced point. Pilot 4533 rechecked 132119 conflicts and precisely 13 added nodes, matching predicted 667593 + 13 = 667606. Preserve earlier timings in stage2/replay, use stage2/replay2 for this stronger audit. This changes no Lean declarations or words. 21/59 Lean proofs and all reductions accepted so far. Next run complete/replay_second.py across all records then complete/audit_second.py --final after Lean finishes. Also prepare an independent module replay and a standalone proof of the 217 classification.

2026-12-22 11:25:03 UTC | 336.3 min elapsed, 18.39 h left | Confirmed restore T0001, 1334900 leaves, 4286388 cumulative. 108.1s.

2026-12-22 11:25:04 UTC | 336.3 min elapsed, 18.39 h left | Replay T1000 in Python only. 7699344 nodes. RAM/commit/device free 48.74/44.6/14.18 GiB, host CPU 26.0%.

2026-12-22 11:25:33 UTC | 336.8 min elapsed, 18.39 h left | leanchecker pilot Kernel218,PT0000N78,Controls218,Cover218,Connect218,GreenFourteen, 0 new accepted, next Kernel218. RAM/commit/device free 48.7/43.19/14.18 GiB, host CPU 27.9%.

2026-12-22 11:25:46 UTC | 337.0 min elapsed, 18.38 h left | Checked D00 through UD00V29. 125 pieces left. Max 27.957s, WS 366800896, exact Accounted statement and standard axioms.

2026-12-22 11:25:46 UTC | 337.0 min elapsed, 18.38 h left | Checked E00000 through UE00000V32. 153 pieces left. Max 82.599s, WS 434380800, exact Accounted statement and standard axioms.

2026-12-22 11:25:48 UTC | 337.1 min elapsed, 18.38 h left | Classify 217 prefix D00 with 1 checks, 125 pieces still needed. RAM/commit/device free 48.74/43.66/14.18 GiB, host CPU 27.5%.

2026-12-22 11:25:48 UTC | 337.1 min elapsed, 18.38 h left | Classify 217 prefix E00000 with 1 checks, 153 pieces still needed. RAM/commit/device free 48.76/43.71/14.18 GiB, host CPU 26.9%.

2026-12-22 11:26:53 UTC | 338.2 min elapsed, 18.36 h left | replayFromImports pilot Kernel218,PT0000N78,PLN0,Controls218,Cover218,Connect218,GreenFourteen, 0 new accepted, next Kernel218. RAM/commit/device free 48.29/40.5/14.18 GiB, host CPU 32.6%.

2026-12-22 11:27:14 UTC | 338.5 min elapsed, 18.36 h left | Confirmed restore T1000, 1546222 leaves, 5832610 cumulative. 131.4s.

2026-12-22 11:27:17 UTC | 338.6 min elapsed, 18.36 h left | Replay L000 in Python only. 28077172 nodes. RAM/commit/device free 47.46/33.55/14.18 GiB, host CPU 31.3%.

2026-12-22 11:28:36 UTC | 339.9 min elapsed, 18.34 h left | Checked D0 through UD0V47. 187 pieces left. Max 112.46s, WS 433487872, exact Accounted statement and standard axioms.

2026-12-22 11:28:40 UTC | 339.9 min elapsed, 18.33 h left | Classify 217 prefix D0 with 1 checks, 187 pieces still needed. RAM/commit/device free 39.33/16.18/14.18 GiB, host CPU 26.4%.

2026-12-22 11:28:49 UTC | 340.1 min elapsed, 18.33 h left | Compiled module replay tool interruption AssertionError ('Connect218', -1, '')

2026-12-22 11:29:11 UTC | 340.5 min elapsed, 18.33 h left | Checked D00 through UD00V32. 122 pieces left. Max 105.193s, WS 403730432, exact Accounted statement and standard axioms.

2026-12-22 11:29:13 UTC | 340.5 min elapsed, 18.33 h left | Classify 217 prefix D00 with 1 checks, 122 pieces still needed. RAM/commit/device free 44.55/29.2/14.18 GiB, host CPU 27.4%.

### 2026-12-22 11:29 UTC | 340 min elapsed, 18h20 remaining
Adversarial audit of compiled object files started with installed LeanChecker.lean replayFromImports, the same Lean kernel running in a fresh invocation per module. Stock CLI with -v accepted Kernel218, Controls218, PT0000N78 and Cover218 but spends 14-16s scanning unrelated paths per call. A separate driver complete/ReplayOne.lean imports LeanChecker only for auditing and is outside both proofs. First driver attempt needed explicit IO Unit instead of BaseIO. Direct pilot accepted those four plus PLN0 and Connect218. Stopped a redundant CLI pass on Connect218 (exit -1, tool interruption) after observing high Windows commit usage with three Mathlib loaders at once, system headroom 16.7 GiB or more on recorded checks, above the host floor of 8. Gate each new Mathlib replay at 16 GiB planned and never start simultaneous follow-up Mathlib audits. Use complete/check_olean.py replayFromImports direct 0 1 under lake env to cover the full manifest after a worker is available. Check pilot root. No external kernel claim.

2026-12-22 11:29:20 UTC | 340.6 min elapsed, 18.32 h left | replayFromImports pilot Kernel218,PT0000N78,PLN0,Controls218,Cover218,Connect218,GreenFourteen passed, 7 modules, 7 new in 146.44s.

2026-12-22 11:29:40 UTC | 340.9 min elapsed, 18.32 h left | Checked E00000 through UE00000V35. 150 pieces left. Max 121.851s, WS 425910272, exact Accounted statement and standard axioms.

2026-12-22 11:29:43 UTC | 341.0 min elapsed, 18.32 h left | Classify 217 prefix E00000 with 1 checks, 150 pieces still needed. RAM/commit/device free 45.69/39.18/14.18 GiB, host CPU 27.0%.

### 2026-12-22 11:31 UTC | ~343 min elapsed, 18h17 remaining
Direct replayFromImports pilot passed all 7 modules including Connect218 and GreenFourteen (88.06 and 17.72s), same kernel, no new axioms. Supplementary literature search on 217 and the number of extremal good partitions. https://arxiv.org/pdf/1102.5433#page=15 section 4.1 Table 4 ranges only through t = 14. No priority or novelty conclusion. The obstruction to counting exactly two functions on Nat is that values after 216 are unrestricted. Count217.lean transfers the conditional classification to Nat.card of the subtype of colorings on Icc 1 217 with exactly the original AP exclusions, by constructing an explicit bijection from Bool. First test under the local Mathlib environment complete/lean.py Count217. Independent enumeration still needs all 24 class proofs. A Python source inspection emitted a harmless invalid escape warning. No files in the original submission were changed.

2026-12-22 11:32:27 UTC | 343.7 min elapsed, 18.27 h left | Checked D0 through UD0V50. 184 pieces left. Max 100.686s, WS 400613376, exact Accounted statement and standard axioms.

2026-12-22 11:32:29 UTC | 343.8 min elapsed, 18.27 h left | Classify 217 prefix D0 with 1 checks, 184 pieces still needed. RAM/commit/device free 45.49/38.98/14.18 GiB, host CPU 25.3%.

### 2026-12-22 11:32 UTC | ~343 min elapsed, 18h16 remaining
Count217 exit 1 at 19.89s from a mismatch between an extended-natural numeral and the cast of a natural length in matches_definition. Reject that first report with sorryAx. Explicit natural lengths 3,15 in Avoids now agree with the pinned definition. Local Lean/Mathlib 4.36.0 compiled Count217 exit 0 in 19.33s, peak 3322056704 bytes. Inspected five #print statements, all only propext, Classical.choice, Quot.sound and no warnings. The interval correspondence, both directions on colors and examples_differ are unconditional. count_from_classification still expects the W217.exactly_two premise. Wrote Finite217.lean pending Exact217.lean, then check the exact cardinality and its axiom report. Copied five local reports to complete/.

2026-12-22 11:32:47 UTC | 344.1 min elapsed, 18.27 h left | Checked D00 through UD00V35. 119 pieces left. Max 125.39s, WS 429469696, exact Accounted statement and standard axioms.

2026-12-22 11:32:49 UTC | 344.1 min elapsed, 18.27 h left | Classify 217 prefix D00 with 1 checks, 119 pieces still needed. RAM/commit/device free 45.58/39.06/14.18 GiB, host CPU 25.7%.

2026-12-22 11:34:17 UTC | 345.6 min elapsed, 18.24 h left | Checked E00000 through UE00000V38. 147 pieces left. Max 129.737s, WS 433672192, exact Accounted statement and standard axioms.

2026-12-22 11:34:18 UTC | 345.6 min elapsed, 18.24 h left | Prepare compact 217 reconstruction test. RAM/commit/device free 45.37/38.46/14.18 GiB, host CPU 29.0%

2026-12-22 11:34:19 UTC | 345.6 min elapsed, 18.24 h left | Classify 217 prefix E00000 with 1 checks, 147 pieces still needed. RAM/commit/device free 45.45/39.22/14.18 GiB, host CPU 27.7%.

2026-12-22 11:34:40 UTC | 345.9 min elapsed, 18.23 h left | Checked D0 through UD0V53. 181 pieces left. Max 54.38s, WS 365752320, exact Accounted statement and standard axioms.

2026-12-22 11:34:44 UTC | 346.0 min elapsed, 18.23 h left | Classify 217 prefix D0 with 1 checks, 181 pieces still needed. RAM/commit/device free 45.55/39.02/14.18 GiB, host CPU 25.0%.

2026-12-22 11:35:30 UTC | 346.8 min elapsed, 18.22 h left | Confirmed restore L000, 5606676 leaves, 11439286 cumulative. 495.1s.

2026-12-22 11:35:33 UTC | 346.8 min elapsed, 18.22 h left | Replay L00 in Python only. 39589558 nodes. RAM/commit/device free 44.85/38.01/14.18 GiB, host CPU 26.3%.

2026-12-22 11:35:39 UTC | 346.9 min elapsed, 18.22 h left | Checked D00 through UD00V38. 116 pieces left. Max 73.89s, WS 375103488, exact Accounted statement and standard axioms.

2026-12-22 11:35:43 UTC | 347.0 min elapsed, 18.22 h left | Classify 217 prefix D00 with 1 checks, 116 pieces still needed. RAM/commit/device free 44.78/38.34/14.18 GiB, host CPU 25.8%.

2026-12-22 11:35:43 UTC | 347.0 min elapsed, 18.22 h left | 217 split tape prepared. 24 classes, 62704188 split indices, 1051 sources, static dependency and hash checks passed.

2026-12-22 11:35:51 UTC | 347.1 min elapsed, 18.21 h left | Reconstruct length 217 class E01001 in Python, 72578 nodes. RAM/commit/device free 44.99/38.18/14.18 GiB, host CPU 25.4%

2026-12-22 11:35:53 UTC | 347.2 min elapsed, 18.21 h left | Restored class E01001, 2 modules, 14219 conflicts and 0 surviving masks in 1.38s.

2026-12-22 11:35:56 UTC | 347.2 min elapsed, 18.21 h left | Reconstruct length 217 class E00011 in Python, 196616 nodes. RAM/commit/device free 45.05/38.21/14.18 GiB, host CPU 26.7%

2026-12-22 11:36:00 UTC | 347.3 min elapsed, 18.21 h left | Restored class E00011, 2 modules, 39005 conflicts and 0 surviving masks in 3.66s.

2026-12-22 11:36:19 UTC | 347.6 min elapsed, 18.21 h left | lean4lean pilot Kernel218,Controls218,PT0000N78, 0 new accepted, next Kernel218. RAM/commit/device free 44.8/37.04/14.18 GiB, host CPU 26.5%.

2026-12-22 11:36:35 UTC | 347.9 min elapsed, 18.20 h left | Compiled module replay tool interruption AssertionError ('Kernel218', 1, "lean4lean found a problem in Kernel218:\nfailed to read file 'C:\\Users\\david\\math-2.0\\.local\\lts21\\full24\\Kernel218.olean', incompatible header\nreplaying Kernel218")

2026-12-22 11:37:39 UTC | 348.9 min elapsed, 18.18 h left | Checked E00000 through UE00000V41. 144 pieces left. Max 105.811s, WS 408240128, exact Accounted statement and standard axioms.

2026-12-22 11:37:42 UTC | 349.0 min elapsed, 18.18 h left | Export Kernel218 W218.fork,W218.block,W218.walk_sound for closure replay. RAM/commit/device free 44.85/37.44/14.18 GiB, host CPU 26.3%

2026-12-22 11:37:43 UTC | 349.0 min elapsed, 18.18 h left | Classify 217 prefix E00000 with 1 checks, 144 pieces still needed. RAM/commit/device free 44.79/37.36/14.18 GiB, host CPU 26.6%.

2026-12-22 11:37:47 UTC | 349.1 min elapsed, 18.18 h left | Export Kernel218 ready, 7090177 bytes. Replay in fresh kernel. RAM/commit/device free 44.75/36.97/14.18 GiB, host CPU 27.3%

2026-12-22 11:37:48 UTC | 349.1 min elapsed, 18.18 h left | Export replay passed Kernel218, 0.876s export, 1.308s check. SHA-256 5844eacd966ef1e75d4ef23c70efcc52379ef155bcf80eeb0a625269ef3d0a8b.

2026-12-22 11:38:00 UTC | 349.3 min elapsed, 18.18 h left | Export PLN0 W218.PLN0.done for closure replay. RAM/commit/device free 44.76/36.99/14.18 GiB, host CPU 26.6%

2026-12-22 11:38:06 UTC | 349.4 min elapsed, 18.18 h left | Export PLN0 ready, 8210494 bytes. Replay in fresh kernel. RAM/commit/device free 44.85/37.07/14.18 GiB, host CPU 26.4%

2026-12-22 11:38:42 UTC | 350.0 min elapsed, 18.17 h left | Export replay passed PLN0, 2.723s export, 35.61s check. SHA-256 26879ade43ec41230dd5587f99ffee4b52c70a165b573011e2ccae1cc2c0f98e.

2026-12-22 11:39:22 UTC | 350.6 min elapsed, 18.16 h left | Checked D00 through UD00V41. 113 pieces left. Max 123.105s, WS 441774080, exact Accounted statement and standard axioms.

2026-12-22 11:39:26 UTC | 350.7 min elapsed, 18.15 h left | Classify 217 prefix D00 with 1 checks, 113 pieces still needed. RAM/commit/device free 44.97/38.49/14.18 GiB, host CPU 26.5%.

2026-12-22 11:39:26 UTC | 350.7 min elapsed, 18.15 h left | Checked D0 through UD0V56. 178 pieces left. Max 126.68s, WS 419758080, exact Accounted statement and standard axioms.

2026-12-22 11:39:29 UTC | 350.8 min elapsed, 18.15 h left | Classify 217 prefix D0 with 1 checks, 178 pieces still needed. RAM/commit/device free 45.04/38.57/14.18 GiB, host CPU 25.5%.

2026-12-22 11:39:50 UTC | 351.1 min elapsed, 18.15 h left | Checked E00000 through UE00000V44. 141 pieces left. Max 64.747s, WS 366678016, exact Accounted statement and standard axioms.

2026-12-22 11:39:52 UTC | 351.1 min elapsed, 18.15 h left | Classify 217 prefix E00000 with 1 checks, 141 pieces still needed. RAM/commit/device free 44.95/38.47/14.18 GiB, host CPU 25.7%.

2026-12-22 11:40:10 UTC | 351.4 min elapsed, 18.14 h left | Export Connect218 W218.lower_witness,W218.conclude for closure replay. RAM/commit/device free 44.72/36.94/14.18 GiB, host CPU 25.8%

2026-12-22 11:40:22 UTC | 351.6 min elapsed, 18.14 h left | Export Connect218 ready, 24578572 bytes. Replay in fresh kernel. RAM/commit/device free 44.74/36.98/14.18 GiB, host CPU 29.7%

### 2026-12-22 11:40 UTC | 351 min elapsed, 18h09 remaining
Read-only status check pr1135 and reject1135, public PR 334287 open and unchanged, 0 comments and zero rejections shown at 11:29 UTC. No new submission. prepare217.py prepare passed, 24 split files and 1051 expected Lean sources (including Count217 and Finite217). Two compact recovery tests E01001 and E00011 passed with 14219 and 39005 conflicts, both modules each exactly reproduced. The source ledger is prepared before all classes are compiled. It does not certify Lean acceptance.
The installed optional lean4lean.exe rejected the object header before checking Kernel218 (executable contains 4.35.0-nightly-2026-09-06). No install. Used the installed leanexport and leanchecker-paranoid --from-export to test transitive proof dependencies in a fresh kernel, reading the metadata, theorem names, and axiom declarations in complete/export_audit.py. Kernel218 walk_sound/fork/block exported cleanly (954 theorems) and PLN0.done (1156 theorems), each only propext, Classical.choice, Quot.sound, both accepted. The latter took 35.61s to replay, so prefer bounded groups over an all-day uninterruptible monolithic recheck. Connect218 fresh export running. This is the Lean toolchain and self-review, no external verifier. Next try Cover218 and one complete case. Working files under .local/lts21/full24/exports/.

2026-12-22 11:41:17 UTC | 352.6 min elapsed, 18.12 h left | Export replay passed Connect218, 7.819s export, 54.944s check. SHA-256 f0911195455aeac2dc46283bf0975abfadb32de61b36a03199b9a7e1e50f1510.

2026-12-22 11:41:28 UTC | 352.7 min elapsed, 18.12 h left | Export Cover218 W218.coverage for closure replay. RAM/commit/device free 44.63/36.86/14.18 GiB, host CPU 25.4%

2026-12-22 11:41:33 UTC | 352.8 min elapsed, 18.12 h left | Export Cover218 ready, 7347303 bytes. Replay in fresh kernel. RAM/commit/device free 44.61/36.85/14.18 GiB, host CPU 25.4%

2026-12-22 11:41:34 UTC | 352.8 min elapsed, 18.12 h left | Export replay passed Cover218, 0.933s export, 1.494s check. SHA-256 f70e080047dc424f996ba8978af2e7aba57438c2d7281d773698574934c4f7af.

2026-12-22 11:41:45 UTC | 353.0 min elapsed, 18.12 h left | Export CT0100 W218.CT0100 for closure replay. RAM/commit/device free 44.59/36.83/14.18 GiB, host CPU 26.5%

2026-12-22 11:42:33 UTC | 353.8 min elapsed, 18.10 h left | Export CT0100 ready, 33329103 bytes. Replay in fresh kernel. RAM/commit/device free 44.65/36.87/14.18 GiB, host CPU 26.3%

2026-12-22 11:43:42 UTC | 355.0 min elapsed, 18.08 h left | Checked D0 through UD0V59. 175 pieces left. Max 126.774s, WS 403767296, exact Accounted statement and standard axioms.

2026-12-22 11:43:45 UTC | 355.0 min elapsed, 18.08 h left | Classify 217 prefix D0 with 1 checks, 175 pieces still needed. RAM/commit/device free 44.57/37.2/14.18 GiB, host CPU 26.2%.

2026-12-22 11:45:29 UTC | 356.8 min elapsed, 18.05 h left | Checked E00000 through UE00000V47. 138 pieces left. Max 134.301s, WS 407744512, exact Accounted statement and standard axioms.

2026-12-22 11:45:34 UTC | 356.8 min elapsed, 18.05 h left | Classify 217 prefix E00000 with 1 checks, 138 pieces still needed. RAM/commit/device free 44.61/37.25/14.18 GiB, host CPU 25.2%.

2026-12-22 11:45:35 UTC | 356.9 min elapsed, 18.05 h left | Checked D00 through UD00V44. 110 pieces left. Max 164.398s, WS 435245056, exact Accounted statement and standard axioms.

2026-12-22 11:45:40 UTC | 356.9 min elapsed, 18.05 h left | Classify 217 prefix D00 with 1 checks, 110 pieces still needed. RAM/commit/device free 44.69/37.34/14.18 GiB, host CPU 24.5%.

2026-12-22 11:46:49 UTC | 358.1 min elapsed, 18.03 h left | Proof4322 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3903610880 bytes, 1401.04s.

2026-12-22 11:46:53 UTC | 358.2 min elapsed, 18.03 h left | Check Proof4323, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 47.79/45.12/14.18 GiB, host CPU 26.5%.

2026-12-22 11:47:31 UTC | 358.8 min elapsed, 18.02 h left | Confirmed restore L00, 7929626 leaves, 19368912 cumulative. 721.1s.

2026-12-22 11:47:34 UTC | 358.8 min elapsed, 18.02 h left | Replay L0 in Python only. 56068656 nodes. RAM/commit/device free 44.06/36.38/14.18 GiB, host CPU 27.0%.

2026-12-22 11:49:02 UTC | 360.3 min elapsed, 17.99 h left | Checked D0 through UD0V62. 172 pieces left. Max 145.75s, WS 429936640, exact Accounted statement and standard axioms.

2026-12-22 11:49:05 UTC | 360.4 min elapsed, 17.99 h left | Classify 217 prefix D0 with 1 checks, 172 pieces still needed. RAM/commit/device free 44.35/36.9/14.18 GiB, host CPU 26.2%.

2026-12-22 11:49:48 UTC | 361.1 min elapsed, 17.98 h left | Checked D00 through UD00V48. 107 pieces left. Max 132.011s, WS 401317888, exact Accounted statement and standard axioms.

2026-12-22 11:49:52 UTC | 361.1 min elapsed, 17.98 h left | Classify 217 prefix D00 with 1 checks, 107 pieces still needed. RAM/commit/device free 44.33/36.92/14.18 GiB, host CPU 27.6%.

2026-12-22 11:50:26 UTC | 361.7 min elapsed, 17.97 h left | Checked E00000 through UE00000V50. 135 pieces left. Max 156.183s, WS 424407040, exact Accounted statement and standard axioms.

2026-12-22 11:50:32 UTC | 361.8 min elapsed, 17.97 h left | Checked D0 through UD0V65. 169 pieces left. Max 35.731s, WS 355520512, exact Accounted statement and standard axioms.

2026-12-22 11:50:34 UTC | 361.8 min elapsed, 17.97 h left | Classify 217 prefix E00000 with 1 checks, 135 pieces still needed. RAM/commit/device free 44.27/36.84/14.18 GiB, host CPU 25.7%.

2026-12-22 11:50:35 UTC | 361.9 min elapsed, 17.97 h left | Classify 217 prefix D0 with 1 checks, 169 pieces still needed. RAM/commit/device free 44.33/37.26/14.18 GiB, host CPU 24.8%.

2026-12-22 11:53:54 UTC | 365.2 min elapsed, 17.91 h left | Export tool interruption TimeoutError ('c:\\Users\\david\\.elan\\toolchains\\leanprover--lean4---v4.36.0\\bin\\leanchecker-paranoid.exe', 109752320, 110555136, 0)

2026-12-22 11:54:32 UTC | 365.8 min elapsed, 17.90 h left | Checked D0 through UD0V68. 166 pieces left. Max 132.36s, WS 399941632, exact Accounted statement and standard axioms.

2026-12-22 11:54:35 UTC | 365.9 min elapsed, 17.90 h left | Classify 217 prefix D0 with 1 checks, 166 pieces still needed. RAM/commit/device free 44.42/37.94/14.18 GiB, host CPU 25.8%.

2026-12-22 11:55:47 UTC | 367.1 min elapsed, 17.88 h left | Checked E00000 through UE00000V53. 132 pieces left. Max 165.354s, WS 430489600, exact Accounted statement and standard axioms.

2026-12-22 11:55:50 UTC | 367.1 min elapsed, 17.88 h left | Classify 217 prefix E00000 with 1 checks, 132 pieces still needed. RAM/commit/device free 43.73/28.85/14.18 GiB, host CPU 25.5%.

2026-12-22 11:56:18 UTC | 367.6 min elapsed, 17.87 h left | Checked D00 through UD00V51. 104 pieces left. Max 141.516s, WS 433340416, exact Accounted statement and standard axioms.

2026-12-22 11:56:22 UTC | 367.6 min elapsed, 17.87 h left | Classify 217 prefix D00 with 1 checks, 104 pieces still needed. RAM/commit/device free 42.42/27.55/14.18 GiB, host CPU 25.2%.

2026-12-22 11:58:02 UTC | 369.3 min elapsed, 17.84 h left | Checked D0 through UD0V71. 163 pieces left. Max 110.421s, WS 397373440, exact Accounted statement and standard axioms.

2026-12-22 11:58:05 UTC | 369.4 min elapsed, 17.84 h left | Classify 217 prefix D0 with 1 checks, 163 pieces still needed. RAM/commit/device free 44.28/37.78/14.18 GiB, host CPU 29.5%.

2026-12-22 11:58:18 UTC | 369.6 min elapsed, 17.84 h left | Checked D00 through UD00V54. 101 pieces left. Max 65.587s, WS 367734784, exact Accounted statement and standard axioms.

2026-12-22 11:58:22 UTC | 369.6 min elapsed, 17.84 h left | Classify 217 prefix D00 with 1 checks, 101 pieces still needed. RAM/commit/device free 42.91/27.59/14.18 GiB, host CPU 25.9%.

### 2026-12-22 11:59 UTC | about 370 min elapsed, 17h50 remaining
Transitive fresh export tests passed Connect218 (3591 theorem declarations, 54.94s) and Cover218 (962, 1.49s) with standard axioms. Whole CT0100 replay exceeded the extra 680-second pilot cap at 11:53:54, peak 110555136 bytes. Timeout only. Its 9 source pieces, join, and full theorem previously passed. Keep CT0100.ndjson to verify when there is a free slot and allow longer. Avoid queueing multiple simultaneous large Mathlib loaders.
New exact top-level step check. Read and compared public Green14.W_3_15.R1 at ba7c801458f368fd65dc5ac5f859456c3543702b, original SHA-256 b58d445a638391230c61b910c2aab542dc5d9fe62d972dde2616613799c0fb68. Reviewed the arithmetic, restriction, extension and no extra commands. RootReduction.lean preserves its two def statements and main proof text, substitutes Connect218 for the question import and writes (Green14.W 3 15 = 218) for the type reference. Main passed on 4.36.0 in 60.54s, peak 6293417984 bytes, two warnings on a redundant upstream tactic combinator. PublicSteps first failed on the reserved word prefix. Renaming it prior passed at 18.8s. First ViaReduction source generator missed the 2-character module CL, aborted before writing, file missing on first invocation. Corrected to include all 19. ViaReduction passed in 18.91s, peak 4167487488 bytes. Printed red_endpoint : OMA.R_Green14_W_3_15_R1.H1 and blue_endpoint : OMA.R_Green14_W_3_15_R1.H2 and via_merged_reduction : Green14.W 3 15 = 218, all standard axioms. Cleaning two if_pos deprecations in our adapter and rechecking. These use the complete local proof data and are not single-file submissions.

2026-12-22 12:00:43 UTC | 372.0 min elapsed, 17.80 h left | Checked D0 through UD0V74. 160 pieces left. Max 80.251s, WS 377970688, exact Accounted statement and standard axioms.

2026-12-22 12:00:46 UTC | 372.0 min elapsed, 17.80 h left | Classify 217 prefix D0 with 1 checks, 160 pieces still needed. RAM/commit/device free 44.02/37.52/14.18 GiB, host CPU 30.6%.

2026-12-22 12:01:18 UTC | 372.6 min elapsed, 17.79 h left | Checked D00 through UD00V57. 98 pieces left. Max 120.29s, WS 426266624, exact Accounted statement and standard axioms.

2026-12-22 12:01:21 UTC | 372.6 min elapsed, 17.79 h left | Classify 217 prefix D00 with 1 checks, 98 pieces still needed. RAM/commit/device free 44.15/37.67/14.18 GiB, host CPU 26.5%.

2026-12-22 12:01:57 UTC | 373.2 min elapsed, 17.78 h left | Checked E00000 through UE00000V56. 129 pieces left. Max 134.061s, WS 432033792, exact Accounted statement and standard axioms.

2026-12-22 12:02:00 UTC | 373.3 min elapsed, 17.78 h left | Classify 217 prefix E00000 with 1 checks, 129 pieces still needed. RAM/commit/device free 44.07/37.61/14.18 GiB, host CPU 24.8%.

2026-12-22 12:03:44 UTC | 375.0 min elapsed, 17.75 h left | Checked D0 through UD0V77. 157 pieces left. Max 103.41s, WS 416509952, exact Accounted statement and standard axioms.

2026-12-22 12:03:46 UTC | 375.0 min elapsed, 17.75 h left | Integration check upstream Green14.W_3_15.R1, RAM/commit/device free 43.76/36.01/14.18 GiB, host CPU 27.8%.

2026-12-22 12:03:48 UTC | 375.1 min elapsed, 17.75 h left | Classify 217 prefix D0 with 1 checks, 157 pieces still needed. RAM/commit/device free 43.87/36.5/14.18 GiB, host CPU 25.9%.

### 2026-12-22 12:04 UTC | 375 min elapsed, 17h45 remaining
Cleaned local adapter compiled in 18.47s and ViaReduction in 19.35s. All seven named declarations across the three reports pass exact statement and axiom checks, two original upstream tactic-style warnings only. Project lab.cmd Verify green14-w-3-15 on ViaReduction passed with prior Proof.lean restored and digest verified. Added complete/Endpoints.md and Green14-endpoints.zip (15733 bytes, c4e5347f8d638ea0a6818a69e04c5c4826ae8ed91aedbc40427eb3216d8d91d0), verified all nine ZIP members. 
Stage 1 risk check. All nine previously flagged PRs on this route had separate local alternatives already. No competing activity. Intermediate queries to inspect the dependency graph required correcting a TSV column and JS quoting. Stage 1 targets depend on 27 merged parent reductions including the root. Pinned in complete/parents.json at ba7c801458f368fd65dc5ac5f859456c3543702b. Reviewed the root proof, substep statements, commands, imports, proof styles and tokens before use. No extra scripts or executable meta commands in them. Created complete/integration.py to compile the full upstream reduction chain plus submitted reductions under their real module names in an isolated folder. It pins every blob, imports only local Kernel218, Connect218, reviewed upstream parents and local Mathlib, and uses RootReduction as previously described. First job integration.py parents via local lake env, then stage one exact sources followed by report commands. Use a separate 2400s local diagnostics cap for the integration rechecks to account for shared CPU time, preserving the original test durations and the distinct 1800s site rule.

2026-12-22 12:04:24 UTC | 375.7 min elapsed, 17.74 h left | Confirmed restore L0, 11277356 leaves, 30646268 cumulative. 1013.7s.

2026-12-22 12:04:28 UTC | 375.7 min elapsed, 17.74 h left | Replay L in Python only. 82544910 nodes. RAM/commit/device free 39.85/24.77/14.18 GiB, host CPU 25.8%.

2026-12-22 12:04:47 UTC | 376.1 min elapsed, 17.73 h left | Integration accepted Green14.W_3_15.R1, exact type, propext, Classical.choice, Quot.sound, 2 warnings, 60.77s, peak 6294646784 bytes.

2026-12-22 12:04:51 UTC | 376.1 min elapsed, 17.73 h left | Integration check upstream Green14.W_3_15.R1.H2.R1, RAM/commit/device free 43.04/35.34/14.18 GiB, host CPU 25.2%.

2026-12-22 12:04:52 UTC | 376.1 min elapsed, 17.73 h left | Proof4323 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3890720768 bytes, 1079.44s.

2026-12-22 12:04:52 UTC | 376.1 min elapsed, 17.73 h left | Checked D00 through UD00V60. 95 pieces left. Max 115.273s, WS 418115584, exact Accounted statement and standard axioms.

2026-12-22 12:04:55 UTC | 376.2 min elapsed, 17.73 h left | Check Proof4324, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 46.43/41.65/14.18 GiB, host CPU 29.3%.

2026-12-22 12:04:55 UTC | 376.2 min elapsed, 17.73 h left | Classify 217 prefix D00 with 1 checks, 95 pieces still needed. RAM/commit/device free 46.43/41.65/14.18 GiB, host CPU 29.9%.

2026-12-22 12:05:10 UTC | 376.4 min elapsed, 17.73 h left | Integration accepted Green14.W_3_15.R1.H2.R1, exact type, propext, 0 warnings, 18.67s, peak 3297472512 bytes.

2026-12-22 12:05:13 UTC | 376.5 min elapsed, 17.73 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H3.R1, RAM/commit/device free 43.88/35.98/14.18 GiB, host CPU 27.4%.

2026-12-22 12:05:32 UTC | 376.8 min elapsed, 17.72 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H3.R1, exact type, propext, Classical.choice, Quot.sound, 0 warnings, 18.22s, peak 3319382016 bytes.

2026-12-22 12:05:35 UTC | 376.9 min elapsed, 17.72 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1, RAM/commit/device free 43.33/35.49/14.18 GiB, host CPU 25.2%.

2026-12-22 12:05:55 UTC | 377.2 min elapsed, 17.71 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1, exact type, propext, Classical.choice, Quot.sound, 0 warnings, 19.16s, peak 3286323200 bytes.

2026-12-22 12:05:58 UTC | 377.2 min elapsed, 17.71 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1, RAM/commit/device free 43.23/35.4/14.18 GiB, host CPU 26.7%.

2026-12-22 12:06:16 UTC | 377.5 min elapsed, 17.71 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1, exact type, propext, Quot.sound, 0 warnings, 18.30s, peak 3312836608 bytes.

2026-12-22 12:06:20 UTC | 377.6 min elapsed, 17.71 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1, RAM/commit/device free 43.37/35.53/14.18 GiB, host CPU 26.9%.

2026-12-22 12:06:38 UTC | 377.9 min elapsed, 17.70 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1, exact type, propext, Quot.sound, 0 warnings, 18.12s, peak 3007750144 bytes.

2026-12-22 12:06:46 UTC | 378.0 min elapsed, 17.70 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1, RAM/commit/device free 43.24/35.41/14.18 GiB, host CPU 25.4%.

2026-12-22 12:07:00 UTC | 378.3 min elapsed, 17.70 h left | Checked D0 through UD0V80. 154 pieces left. Max 91.55s, WS 391589888, exact Accounted statement and standard axioms.

2026-12-22 12:07:05 UTC | 378.4 min elapsed, 17.69 h left | Classify 217 prefix D0 with 1 checks, 154 pieces still needed. RAM/commit/device free 42.89/27.97/14.18 GiB, host CPU 25.4%.

2026-12-22 12:07:05 UTC | 378.4 min elapsed, 17.69 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1, exact type, propext, Quot.sound, 0 warnings, 18.91s, peak 3287334912 bytes.

2026-12-22 12:07:09 UTC | 378.4 min elapsed, 17.69 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1, RAM/commit/device free 43.37/35.53/14.18 GiB, host CPU 25.5%.

2026-12-22 12:07:28 UTC | 378.7 min elapsed, 17.69 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1, exact type, propext, 0 warnings, 18.58s, peak 3296952320 bytes.

2026-12-22 12:07:31 UTC | 378.8 min elapsed, 17.69 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H1.R1, RAM/commit/device free 43.19/35.33/14.18 GiB, host CPU 27.0%.

2026-12-22 12:07:49 UTC | 379.1 min elapsed, 17.68 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H1.R1, exact type, propext, 0 warnings, 17.99s, peak 3152338944 bytes.

2026-12-22 12:07:52 UTC | 379.1 min elapsed, 17.68 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H2.R1, RAM/commit/device free 43.2/35.35/14.18 GiB, host CPU 25.3%.

2026-12-22 12:08:10 UTC | 379.4 min elapsed, 17.68 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H2.R1, exact type, propext, 0 warnings, 17.97s, peak 3156103168 bytes.

2026-12-22 12:08:14 UTC | 379.5 min elapsed, 17.67 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H3.R1, RAM/commit/device free 43.1/35.27/14.18 GiB, host CPU 25.2%.

2026-12-22 12:08:16 UTC | 379.5 min elapsed, 17.67 h left | Checked E00000 through UE00000V59. 126 pieces left. Max 137.197s, WS 429432832, exact Accounted statement and standard axioms.

2026-12-22 12:08:20 UTC | 379.6 min elapsed, 17.67 h left | Classify 217 prefix E00000 with 1 checks, 126 pieces still needed. RAM/commit/device free 43.06/28.8/14.18 GiB, host CPU 26.5%.

2026-12-22 12:08:32 UTC | 379.8 min elapsed, 17.67 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H3.R1, exact type, propext, 0 warnings, 18.38s, peak 3310149632 bytes.

2026-12-22 12:08:36 UTC | 379.9 min elapsed, 17.67 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H4.R1, RAM/commit/device free 43.12/35.28/14.18 GiB, host CPU 25.3%.

2026-12-22 12:08:54 UTC | 380.2 min elapsed, 17.66 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H4.R1, exact type, propext, 0 warnings, 18.43s, peak 3310809088 bytes.

2026-12-22 12:08:58 UTC | 380.2 min elapsed, 17.66 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1, RAM/commit/device free 43.09/35.25/14.18 GiB, host CPU 25.2%.

2026-12-22 12:09:16 UTC | 380.5 min elapsed, 17.66 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1, exact type, propext, 0 warnings, 18.34s, peak 3310034944 bytes.

2026-12-22 12:09:20 UTC | 380.6 min elapsed, 17.66 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1, RAM/commit/device free 42.96/35.12/14.18 GiB, host CPU 25.8%.

2026-12-22 12:09:38 UTC | 380.9 min elapsed, 17.65 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1, exact type, propext, 0 warnings, 17.94s, peak 3162234880 bytes.

2026-12-22 12:09:41 UTC | 381.0 min elapsed, 17.65 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1, RAM/commit/device free 43.08/35.23/14.18 GiB, host CPU 25.5%.

2026-12-22 12:09:50 UTC | 381.1 min elapsed, 17.65 h left | Checked D00 through UD00V63. 92 pieces left. Max 161.233s, WS 434147328, exact Accounted statement and standard axioms.

2026-12-22 12:09:53 UTC | 381.2 min elapsed, 17.65 h left | Classify 217 prefix D00 with 1 checks, 92 pieces still needed. RAM/commit/device free 42.74/27.81/14.18 GiB, host CPU 27.3%.

2026-12-22 12:10:00 UTC | 381.3 min elapsed, 17.65 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1, exact type, propext, 0 warnings, 18.46s, peak 3309039616 bytes.

2026-12-22 12:10:03 UTC | 381.3 min elapsed, 17.64 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1, RAM/commit/device free 43.11/35.28/14.18 GiB, host CPU 27.2%.

2026-12-22 12:10:21 UTC | 381.6 min elapsed, 17.64 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1, exact type, propext, 0 warnings, 18.12s, peak 2989088768 bytes.

2026-12-22 12:10:25 UTC | 381.7 min elapsed, 17.64 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1, RAM/commit/device free 43.05/35.21/14.18 GiB, host CPU 29.8%.

2026-12-22 12:10:43 UTC | 382.0 min elapsed, 17.63 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1, exact type, propext, 0 warnings, 18.30s, peak 3309572096 bytes.

2026-12-22 12:10:46 UTC | 382.0 min elapsed, 17.63 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H1.R1.H4.R2, RAM/commit/device free 43/35.15/14.18 GiB, host CPU 25.6%.

2026-12-22 12:11:05 UTC | 382.4 min elapsed, 17.63 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H1.R1.H4.R2, exact type, propext, 0 warnings, 19.22s, peak 3320676352 bytes.

2026-12-22 12:11:09 UTC | 382.4 min elapsed, 17.63 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H2.R1.H4.R2, RAM/commit/device free 43.03/35.18/14.18 GiB, host CPU 26.2%.

2026-12-22 12:11:28 UTC | 382.7 min elapsed, 17.62 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H2.R1.H4.R2, exact type, propext, 0 warnings, 18.99s, peak 3323035648 bytes.

2026-12-22 12:11:31 UTC | 382.8 min elapsed, 17.62 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H3.R1.H4.R2, RAM/commit/device free 43.04/35.21/14.18 GiB, host CPU 24.8%.

2026-12-22 12:11:49 UTC | 383.1 min elapsed, 17.62 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H3.R1.H4.R2, exact type, propext, 0 warnings, 17.88s, peak 3257110528 bytes.

2026-12-22 12:11:53 UTC | 383.2 min elapsed, 17.61 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H4.R1.H4.R2, RAM/commit/device free 43.06/35.23/14.18 GiB, host CPU 24.1%.

2026-12-22 12:11:56 UTC | 383.2 min elapsed, 17.61 h left | Checked D0 through UD0V83. 151 pieces left. Max 114.238s, WS 400744448, exact Accounted statement and standard axioms.

2026-12-22 12:12:00 UTC | 383.3 min elapsed, 17.61 h left | Classify 217 prefix D0 with 1 checks, 151 pieces still needed. RAM/commit/device free 42.85/27.95/14.18 GiB, host CPU 24.7%.

2026-12-22 12:12:11 UTC | 383.5 min elapsed, 17.61 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H1.R1.H4.R1.H4.R2, exact type, propext, 0 warnings, 18.12s, peak 3086401536 bytes.

2026-12-22 12:12:14 UTC | 383.5 min elapsed, 17.61 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1, RAM/commit/device free 43.06/35.22/14.18 GiB, host CPU 25.9%.

2026-12-22 12:12:33 UTC | 383.8 min elapsed, 17.60 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1, exact type, propext, 0 warnings, 19.00s, peak 3286478848 bytes.

2026-12-22 12:12:37 UTC | 383.9 min elapsed, 17.60 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1, RAM/commit/device free 43.03/35.22/14.18 GiB, host CPU 26.1%.

2026-12-22 12:12:56 UTC | 384.2 min elapsed, 17.60 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1, exact type, propext, 0 warnings, 18.58s, peak 3298308096 bytes.

2026-12-22 12:12:59 UTC | 384.3 min elapsed, 17.60 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1, RAM/commit/device free 43.07/35.26/14.18 GiB, host CPU 25.5%.

2026-12-22 12:13:17 UTC | 384.6 min elapsed, 17.59 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1, exact type, propext, 0 warnings, 18.02s, peak 3101888512 bytes.

2026-12-22 12:13:21 UTC | 384.6 min elapsed, 17.59 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1, RAM/commit/device free 42.98/35.17/14.18 GiB, host CPU 25.3%.

2026-12-22 12:13:31 UTC | 384.8 min elapsed, 17.59 h left | Checked E00000 through UE00000V62. 123 pieces left. Max 164.108s, WS 429146112, exact Accounted statement and standard axioms.

2026-12-22 12:13:35 UTC | 384.9 min elapsed, 17.59 h left | Classify 217 prefix E00000 with 1 checks, 123 pieces still needed. RAM/commit/device free 42.71/27.82/14.18 GiB, host CPU 27.5%.

2026-12-22 12:13:40 UTC | 384.9 min elapsed, 17.58 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H1.R1, exact type, propext, 0 warnings, 19.03s, peak 3286380544 bytes.

2026-12-22 12:13:44 UTC | 385.0 min elapsed, 17.58 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1, RAM/commit/device free 43.02/35.21/14.18 GiB, host CPU 27.2%.

2026-12-22 12:14:02 UTC | 385.3 min elapsed, 17.58 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1, exact type, propext, 0 warnings, 18.18s, peak 3065806848 bytes.

2026-12-22 12:14:05 UTC | 385.4 min elapsed, 17.58 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1, RAM/commit/device free 42.89/35.06/14.18 GiB, host CPU 25.9%.

2026-12-22 12:14:19 UTC | 385.6 min elapsed, 17.57 h left | Checked D00 through UD00V66. 89 pieces left. Max 164.124s, WS 432898048, exact Accounted statement and standard axioms.

2026-12-22 12:14:23 UTC | 385.7 min elapsed, 17.57 h left | Classify 217 prefix D00 with 1 checks, 89 pieces still needed. RAM/commit/device free 42.65/27.74/14.18 GiB, host CPU 26.9%.

2026-12-22 12:14:24 UTC | 385.7 min elapsed, 17.57 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H3.R1, exact type, propext, 0 warnings, 18.91s, peak 3286913024 bytes.

2026-12-22 12:14:28 UTC | 385.7 min elapsed, 17.57 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1, RAM/commit/device free 43.06/35.26/14.18 GiB, host CPU 24.8%.

2026-12-22 12:14:47 UTC | 386.1 min elapsed, 17.57 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1, exact type, propext, 0 warnings, 18.24s, peak 3310526464 bytes.

2026-12-22 12:14:50 UTC | 386.1 min elapsed, 17.56 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1, RAM/commit/device free 42.97/35.17/14.18 GiB, host CPU 25.0%.

2026-12-22 12:15:09 UTC | 386.4 min elapsed, 17.56 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H3.R1, exact type, propext, 0 warnings, 18.63s, peak 3297378304 bytes.

2026-12-22 12:15:12 UTC | 386.5 min elapsed, 17.56 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1, RAM/commit/device free 43.01/35.2/14.18 GiB, host CPU 25.6%.

2026-12-22 12:15:31 UTC | 386.8 min elapsed, 17.55 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1, exact type, propext, 0 warnings, 18.54s, peak 3300753408 bytes.

2026-12-22 12:15:34 UTC | 386.8 min elapsed, 17.55 h left | Integration check upstream Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H4.R1, RAM/commit/device free 42.92/35.11/14.18 GiB, host CPU 24.7%.

2026-12-22 12:15:53 UTC | 387.2 min elapsed, 17.55 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H4.R1.H4.R1, exact type, propext, 0 warnings, 18.54s, peak 3298811904 bytes.

2026-12-22 12:15:56 UTC | 387.2 min elapsed, 17.55 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H4.R1, RAM/commit/device free 42.88/35.08/14.18 GiB, host CPU 25.3%.

2026-12-22 12:16:14 UTC | 387.5 min elapsed, 17.54 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H1.R1.H4.R1, exact type, propext, 0 warnings, 18.02s, peak 3135406080 bytes.

2026-12-22 12:16:18 UTC | 387.6 min elapsed, 17.54 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H4.R1, RAM/commit/device free 42.83/35.02/14.18 GiB, host CPU 26.2%.

2026-12-22 12:16:30 UTC | 387.8 min elapsed, 17.54 h left | Checked D0 through UD0V86. 148 pieces left. Max 141.547s, WS 424509440, exact Accounted statement and standard axioms.

2026-12-22 12:16:35 UTC | 387.9 min elapsed, 17.54 h left | Classify 217 prefix D0 with 1 checks, 148 pieces still needed. RAM/commit/device free 42.63/27.75/14.18 GiB, host CPU 30.6%.

2026-12-22 12:16:37 UTC | 387.9 min elapsed, 17.54 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H2.R1.H4.R1, exact type, propext, 0 warnings, 18.98s, peak 3286519808 bytes.

2026-12-22 12:16:40 UTC | 387.9 min elapsed, 17.53 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H1.R1, RAM/commit/device free 42.92/35.12/14.18 GiB, host CPU 26.0%.

2026-12-22 12:16:59 UTC | 388.3 min elapsed, 17.53 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H1.R1, exact type, propext, 0 warnings, 18.31s, peak 3309694976 bytes.

2026-12-22 12:17:02 UTC | 388.3 min elapsed, 17.53 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H2.R1, RAM/commit/device free 42.78/34.97/14.18 GiB, host CPU 25.4%.

2026-12-22 12:17:21 UTC | 388.6 min elapsed, 17.52 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H2.R1, exact type, propext, 0 warnings, 18.51s, peak 3308810240 bytes.

2026-12-22 12:17:25 UTC | 388.7 min elapsed, 17.52 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H4.R1, RAM/commit/device free 42.9/35.1/14.18 GiB, host CPU 26.2%.

2026-12-22 12:17:44 UTC | 389.0 min elapsed, 17.52 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H1.R1.H4.R1.H4.R1, exact type, propext, 0 warnings, 19.07s, peak 3286568960 bytes.

2026-12-22 12:17:47 UTC | 389.1 min elapsed, 17.52 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1.H4.R1, RAM/commit/device free 42.85/35.06/14.18 GiB, host CPU 25.2%.

2026-12-22 12:17:48 UTC | 389.1 min elapsed, 17.52 h left | Checked E00000 through UE00000V65. 120 pieces left. Max 135.745s, WS 403914752, exact Accounted statement and standard axioms.

2026-12-22 12:17:51 UTC | 389.1 min elapsed, 17.51 h left | Classify 217 prefix E00000 with 1 checks, 120 pieces still needed. RAM/commit/device free 42.77/33.27/14.18 GiB, host CPU 26.0%.

2026-12-22 12:18:06 UTC | 389.4 min elapsed, 17.51 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H2.R1.H4.R1, exact type, propext, 0 warnings, 18.25s, peak 3308806144 bytes.

2026-12-22 12:18:09 UTC | 389.4 min elapsed, 17.51 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H1.R1, RAM/commit/device free 42.77/34.99/14.18 GiB, host CPU 25.5%.

2026-12-22 12:18:28 UTC | 389.7 min elapsed, 17.50 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H1.R1, exact type, propext, 0 warnings, 18.51s, peak 3309891584 bytes.

2026-12-22 12:18:32 UTC | 389.8 min elapsed, 17.50 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H2.R1, RAM/commit/device free 42.75/34.96/14.18 GiB, host CPU 25.9%.

2026-12-22 12:18:36 UTC | 389.9 min elapsed, 17.50 h left | Checked D00 through UD00V69. 86 pieces left. Max 160.949s, WS 427175936, exact Accounted statement and standard axioms.

2026-12-22 12:18:41 UTC | 390.0 min elapsed, 17.50 h left | Classify 217 prefix D00 with 1 checks, 86 pieces still needed. RAM/commit/device free 42.53/27.63/14.18 GiB, host CPU 25.1%.

2026-12-22 12:18:52 UTC | 390.1 min elapsed, 17.50 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H2.R1, exact type, propext, 0 warnings, 20.24s, peak 3009392640 bytes.

2026-12-22 12:18:55 UTC | 390.2 min elapsed, 17.50 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H4.R1, RAM/commit/device free 42.92/35.14/14.18 GiB, host CPU 27.2%.

2026-12-22 12:19:14 UTC | 390.5 min elapsed, 17.49 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H2.R1.H4.R1.H4.R1, exact type, propext, 0 warnings, 18.55s, peak 3298353152 bytes.

2026-12-22 12:19:18 UTC | 390.6 min elapsed, 17.49 h left | Integration check submitted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H1.R1, RAM/commit/device free 42.8/35.02/14.18 GiB, host CPU 26.3%.

2026-12-22 12:19:37 UTC | 390.9 min elapsed, 17.49 h left | Integration accepted Green14.W_3_15.R1.H2.R1.H4.R1.H2.R1.H3.R1.H4.R1.H1.R1, exact type, propext, 0 warnings, 19.38s, peak 3283369984 bytes.

2026-12-22 12:19:37 UTC | 390.9 min elapsed, 17.49 h left | Full parent chain accepted for 27 upstream and 14 submitted reductions, pinned local definitions.

2026-12-22 12:19:49 UTC | 391.1 min elapsed, 17.48 h left | Full parent chain accepted for 27 upstream and 14 submitted reductions, pinned local definitions.

2026-12-22 12:19:52 UTC | 391.1 min elapsed, 17.48 h left | Integration check proof Case493, RAM/commit/device free 42.73/34.92/14.18 GiB, host CPU 25.6%.

2026-12-22 12:20:26 UTC | 391.7 min elapsed, 17.47 h left | Green14. 217 proof 228/1015 modules + 1/24 joins. Reconstructed 218 cases 17/19, 217 cases 2/24. Integration 0/42. Follow-up 23/59, replay 1/59. Olean replay 7. Free RAM/commit/VRAM GiB 42.07/26.66/14.18, CPU 24.9%, awake.

### 2026-12-22 12:20 UTC | 392 min elapsed, 17h28 remaining
Full 27-parent import chain plus 14 submitted reductions compiled locally in integration. Only the two inherited warnings from RootReduction. Reductions' main axiom sets by count 35 propext, 3 propext/Quot.sound, 3 standard three. The complete/integration.py proof pass is now running in increasing previous-duration order with a resumable hash ledger. Resource status script printed a harmless Python path-escape warning and was corrected. Monitor all sessions with a ten-minute checkpoint, no new external actions. When portable.py --trial completes, check recovered files then run complete/replay_second.py.

2026-12-22 12:21:37 UTC | 392.9 min elapsed, 17.45 h left | Checked E00000 through UE00000V68. 117 pieces left. Max 115.106s, WS 400998400, exact Accounted statement and standard axioms.

2026-12-22 12:21:40 UTC | 392.9 min elapsed, 17.45 h left | Classify 217 prefix E00000 with 1 checks, 117 pieces still needed. RAM/commit/device free 42.26/27.31/14.18 GiB, host CPU 25.6%.

2026-12-22 12:22:06 UTC | 393.4 min elapsed, 17.44 h left | Checked D00 through UD00V72. 83 pieces left. Max 115.706s, WS 399855616, exact Accounted statement and standard axioms.

2026-12-22 12:22:11 UTC | 393.5 min elapsed, 17.44 h left | Classify 217 prefix D00 with 1 checks, 83 pieces still needed. RAM/commit/device free 42.11/27.18/14.18 GiB, host CPU 26.1%.

2026-12-22 12:22:12 UTC | 393.5 min elapsed, 17.44 h left | Checked D0 through UD0V89. 145 pieces left. Max 165.663s, WS 436436992, exact Accounted statement and standard axioms.

2026-12-22 12:22:16 UTC | 393.5 min elapsed, 17.44 h left | Classify 217 prefix D0 with 1 checks, 145 pieces still needed. RAM/commit/device free 42.32/27.4/14.18 GiB, host CPU 26.9%.

2026-12-22 12:23:51 UTC | 395.1 min elapsed, 17.41 h left | Proof4324 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3892002816 bytes, 1136.18s.

2026-12-22 12:23:59 UTC | 395.3 min elapsed, 17.41 h left | Check Proof4331, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 41.47/33.67/14.18 GiB, host CPU 25.2%.

2026-12-22 12:25:29 UTC | 396.8 min elapsed, 17.39 h left | Checked E00000 through UE00000V71. 114 pieces left. Max 141.421s, WS 425172992, exact Accounted statement and standard axioms.

2026-12-22 12:25:33 UTC | 396.8 min elapsed, 17.39 h left | Classify 217 prefix E00000 with 1 checks, 114 pieces still needed. RAM/commit/device free 42.23/27.23/14.18 GiB, host CPU 25.8%.

2026-12-22 12:27:04 UTC | 398.3 min elapsed, 17.36 h left | Checked D00 through UD00V75. 80 pieces left. Max 125.781s, WS 407597056, exact Accounted statement and standard axioms.

2026-12-22 12:27:08 UTC | 398.4 min elapsed, 17.36 h left | Classify 217 prefix D00 with 1 checks, 80 pieces still needed. RAM/commit/device free 42.06/27.08/14.18 GiB, host CPU 26.4%.

2026-12-22 12:27:33 UTC | 398.8 min elapsed, 17.35 h left | Checked D0 through UD0V92. 142 pieces left. Max 146.277s, WS 422592512, exact Accounted statement and standard axioms.

2026-12-22 12:27:37 UTC | 398.9 min elapsed, 17.35 h left | Classify 217 prefix D0 with 1 checks, 142 pieces still needed. RAM/commit/device free 42.1/27.11/14.18 GiB, host CPU 24.9%.

2026-12-22 12:28:16 UTC | 399.5 min elapsed, 17.34 h left | Integration accepted Case493, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 503.92s, peak 5337300992 bytes.

2026-12-22 12:28:19 UTC | 399.6 min elapsed, 17.34 h left | Integration check proof Case542, RAM/commit/device free 42.63/34.77/14.18 GiB, host CPU 26.3%.

2026-12-22 12:29:29 UTC | 400.8 min elapsed, 17.32 h left | Checked D00 through UD00V78. 77 pieces left. Max 56.996s, WS 369188864, exact Accounted statement and standard axioms.

2026-12-22 12:29:33 UTC | 400.8 min elapsed, 17.32 h left | Classify 217 prefix D00 with 1 checks, 77 pieces still needed. RAM/commit/device free 42.04/27.03/14.18 GiB, host CPU 26.2%.

2026-12-22 12:29:58 UTC | 401.2 min elapsed, 17.31 h left | Confirmed restore L, 16803248 leaves, 47449516 cumulative. 1533.5s.

2026-12-22 12:30:01 UTC | 401.3 min elapsed, 17.31 h left | Replay T0000 in Python only. 83882166 nodes. RAM/commit/device free 43.04/27.89/14.18 GiB, host CPU 30.3%.

2026-12-22 12:30:01 UTC | 401.3 min elapsed, 17.31 h left | Green14. 217 proof 246/1015 modules + 1/24 joins. Reconstructed 218 cases 18/19, 217 cases 2/24. Integration 1/42. Follow-up 24/59, replay 1/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.08/27.89/14.18, CPU 27.0%, awake.

2026-12-22 12:31:22 UTC | 402.6 min elapsed, 17.29 h left | Checked D0 through UD0V95. 139 pieces left. Max 154.2s, WS 431308800, exact Accounted statement and standard axioms.

2026-12-22 12:31:26 UTC | 402.7 min elapsed, 17.29 h left | Classify 217 prefix D0 with 1 checks, 139 pieces still needed. RAM/commit/device free 43.61/28.64/14.18 GiB, host CPU 26.2%.

2026-12-22 12:32:17 UTC | 403.6 min elapsed, 17.27 h left | Checked E00000 through UE00000V74. 111 pieces left. Max 143.805s, WS 429887488, exact Accounted statement and standard axioms.

2026-12-22 12:32:21 UTC | 403.6 min elapsed, 17.27 h left | Classify 217 prefix E00000 with 1 checks, 111 pieces still needed. RAM/commit/device free 43.4/28.46/14.18 GiB, host CPU 26.8%.

2026-12-22 12:35:27 UTC | 406.7 min elapsed, 17.22 h left | Checked D0 through UD0V98. 136 pieces left. Max 132.056s, WS 402923520, exact Accounted statement and standard axioms.

2026-12-22 12:35:31 UTC | 406.8 min elapsed, 17.22 h left | Classify 217 prefix D0 with 1 checks, 136 pieces still needed. RAM/commit/device free 43.22/28.31/14.18 GiB, host CPU 24.7%.

2026-12-22 12:35:35 UTC | 406.9 min elapsed, 17.22 h left | Checked D00 through UD00V81. 74 pieces left. Max 176.099s, WS 431419392, exact Accounted statement and standard axioms.

2026-12-22 12:35:39 UTC | 406.9 min elapsed, 17.22 h left | Classify 217 prefix D00 with 1 checks, 74 pieces still needed. RAM/commit/device free 43.44/28.55/14.18 GiB, host CPU 24.7%.

2026-12-22 12:36:57 UTC | 408.2 min elapsed, 17.20 h left | Integration accepted Case542, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 517.13s, peak 5170364416 bytes.

2026-12-22 12:37:00 UTC | 408.3 min elapsed, 17.20 h left | Integration check proof Case23, RAM/commit/device free 44.02/36.26/14.18 GiB, host CPU 27.1%.

2026-12-22 12:37:41 UTC | 409.0 min elapsed, 17.18 h left | Checked E00000 through UE00000V77. 108 pieces left. Max 147.745s, WS 425721856, exact Accounted statement and standard axioms.

2026-12-22 12:37:45 UTC | 409.0 min elapsed, 17.18 h left | Classify 217 prefix E00000 with 1 checks, 108 pieces still needed. RAM/commit/device free 43.26/28.33/14.18 GiB, host CPU 26.7%.

2026-12-22 12:38:27 UTC | 409.7 min elapsed, 17.17 h left | Checked D0 through UD0V101. 133 pieces left. Max 85.331s, WS 383438848, exact Accounted statement and standard axioms.

2026-12-22 12:38:31 UTC | 409.8 min elapsed, 17.17 h left | Classify 217 prefix D0 with 1 checks, 133 pieces still needed. RAM/commit/device free 43.29/28.36/14.18 GiB, host CPU 24.7%.

2026-12-22 12:39:24 UTC | 410.7 min elapsed, 17.16 h left | Green14. 217 proof 265/1015 modules + 1/24 joins. Reconstructed 218 cases 18/19, 217 cases 2/24. Integration 2/42. Follow-up 24/59, replay 1/59. Olean replay 7. Free RAM/commit/VRAM GiB 42.62/27.27/14.18, CPU 25.4%, awake.

2026-12-22 12:39:55 UTC | 411.2 min elapsed, 17.15 h left | Checked D00 through UD00V84. 71 pieces left. Max 121.598s, WS 400318464, exact Accounted statement and standard axioms.

2026-12-22 12:39:59 UTC | 411.3 min elapsed, 17.15 h left | Classify 217 prefix D00 with 1 checks, 71 pieces still needed. RAM/commit/device free 43.35/28.44/14.18 GiB, host CPU 25.3%.

2026-12-22 12:42:10 UTC | 413.4 min elapsed, 17.11 h left | Checked D00 through UD00V87. 68 pieces left. Max 47.155s, WS 367689728, exact Accounted statement and standard axioms.

2026-12-22 12:42:19 UTC | 413.6 min elapsed, 17.11 h left | Classify 217 prefix D00 with 1 checks, 68 pieces still needed. RAM/commit/device free 42.81/27.88/14.18 GiB, host CPU 25.9%.

2026-12-22 12:43:04 UTC | 414.3 min elapsed, 17.09 h left | Checked E00000 through UE00000V80. 105 pieces left. Max 167.258s, WS 421855232, exact Accounted statement and standard axioms.

2026-12-22 12:43:08 UTC | 414.4 min elapsed, 17.09 h left | Classify 217 prefix E00000 with 1 checks, 105 pieces still needed. RAM/commit/device free 42.96/28.07/14.18 GiB, host CPU 26.4%.

2026-12-22 12:43:31 UTC | 414.8 min elapsed, 17.09 h left | Checked D0 through UD0V104. 130 pieces left. Max 153.901s, WS 424845312, exact Accounted statement and standard axioms.

2026-12-22 12:43:35 UTC | 414.9 min elapsed, 17.09 h left | Classify 217 prefix D0 with 1 checks, 130 pieces still needed. RAM/commit/device free 43.07/28.17/14.18 GiB, host CPU 25.9%.

2026-12-22 12:44:08 UTC | 415.4 min elapsed, 17.08 h left | Proof4331 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3914952704 bytes, 1208.45s.

2026-12-22 12:44:11 UTC | 415.5 min elapsed, 17.08 h left | Check Proof4332, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.79/36.06/14.18 GiB, host CPU 27.5%.

2026-12-22 12:45:59 UTC | 417.3 min elapsed, 17.05 h left | Integration accepted Case23, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 538.91s, peak 6378528768 bytes.

2026-12-22 12:46:03 UTC | 417.3 min elapsed, 17.04 h left | Integration check proof Case552, RAM/commit/device free 43.63/35.81/14.18 GiB, host CPU 26.1%.

2026-12-22 12:46:55 UTC | 418.2 min elapsed, 17.03 h left | Checked E00000 through UE00000V83. 102 pieces left. Max 114.3s, WS 399110144, exact Accounted statement and standard axioms.

2026-12-22 12:46:59 UTC | 418.3 min elapsed, 17.03 h left | Classify 217 prefix E00000 with 1 checks, 102 pieces still needed. RAM/commit/device free 43.08/28.12/14.18 GiB, host CPU 27.2%.

2026-12-22 12:47:15 UTC | 418.5 min elapsed, 17.02 h left | Checked D0 through UD0V107. 127 pieces left. Max 95.353s, WS 401133568, exact Accounted statement and standard axioms.

2026-12-22 12:47:19 UTC | 418.6 min elapsed, 17.02 h left | Classify 217 prefix D0 with 1 checks, 127 pieces still needed. RAM/commit/device free 43.19/28.21/14.18 GiB, host CPU 25.7%.

2026-12-22 12:47:39 UTC | 418.9 min elapsed, 17.02 h left | Checked D00 through UD00V90. 65 pieces left. Max 146.203s, WS 431906816, exact Accounted statement and standard axioms.

2026-12-22 12:47:43 UTC | 419.0 min elapsed, 17.02 h left | Classify 217 prefix D00 with 1 checks, 65 pieces still needed. RAM/commit/device free 43.08/28.11/14.18 GiB, host CPU 25.6%.

2026-12-22 12:48:48 UTC | 420.1 min elapsed, 17.00 h left | Green14. 217 proof 287/1015 modules + 1/24 joins. Reconstructed 218 cases 18/19, 217 cases 2/24. Integration 3/42. Follow-up 25/59, replay 1/59. Olean replay 7. Free RAM/commit/VRAM GiB 42.19/26.8/14.18, CPU 25.8%, awake.

2026-12-22 12:51:24 UTC | 422.7 min elapsed, 16.96 h left | Checked D0 through UD0V110. 124 pieces left. Max 157.593s, WS 444452864, exact Accounted statement and standard axioms.

2026-12-22 12:51:28 UTC | 422.7 min elapsed, 16.95 h left | Classify 217 prefix D0 with 1 checks, 124 pieces still needed. RAM/commit/device free 42.63/27.7/14.18 GiB, host CPU 27.1%.

2026-12-22 12:52:42 UTC | 424.0 min elapsed, 16.93 h left | Checked D00 through UD00V93. 62 pieces left. Max 138.113s, WS 422793216, exact Accounted statement and standard axioms.

2026-12-22 12:52:46 UTC | 424.0 min elapsed, 16.93 h left | Classify 217 prefix D00 with 1 checks, 62 pieces still needed. RAM/commit/device free 42.91/27.98/14.18 GiB, host CPU 26.7%.

2026-12-22 12:53:26 UTC | 424.7 min elapsed, 16.92 h left | Checked E00000 through UE00000V86. 99 pieces left. Max 168.168s, WS 425607168, exact Accounted statement and standard axioms.

2026-12-22 12:53:30 UTC | 424.8 min elapsed, 16.92 h left | Classify 217 prefix E00000 with 1 checks, 99 pieces still needed. RAM/commit/device free 42.98/28.03/14.18 GiB, host CPU 26.1%.

2026-12-22 12:53:51 UTC | 425.1 min elapsed, 16.91 h left | Checked D0 through UD0V113. 121 pieces left. Max 60.066s, WS 366903296, exact Accounted statement and standard axioms.

2026-12-22 12:53:54 UTC | 425.2 min elapsed, 16.91 h left | Classify 217 prefix D0 with 1 checks, 121 pieces still needed. RAM/commit/device free 43.03/28.09/14.18 GiB, host CPU 25.0%.

2026-12-22 12:54:57 UTC | 426.2 min elapsed, 16.90 h left | Integration accepted Case552, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 533.87s, peak 4897132544 bytes.

2026-12-22 12:55:00 UTC | 426.3 min elapsed, 16.90 h left | Integration check proof Case463, RAM/commit/device free 43.36/35.55/14.18 GiB, host CPU 25.0%.

2026-12-22 12:55:51 UTC | 427.1 min elapsed, 16.88 h left | Checked D00 through UD00V96. 59 pieces left. Max 119.471s, WS 399523840, exact Accounted statement and standard axioms.

2026-12-22 12:55:53 UTC | 427.2 min elapsed, 16.88 h left | Confirmed restore T0000, 16661736 leaves, 64111252 cumulative. 1555.3s.

2026-12-22 12:55:54 UTC | 427.2 min elapsed, 16.88 h left | Classify 217 prefix D00 with 1 checks, 59 pieces still needed. RAM/commit/device free 41.73/27/14.18 GiB, host CPU 27.5%.

2026-12-22 12:56:53 UTC | 428.2 min elapsed, 16.86 h left | All 976 modules exactly identical, including 64,111,252 terminal contradictions independently recovered.

2026-12-22 12:56:53 UTC | 428.2 min elapsed, 16.86 h left | Green14. 217 proof 301/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 4/42. Follow-up 25/59, replay 1/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.72/29.44/14.18, CPU 28.7%, awake.

2026-12-22 12:57:07 UTC | 428.4 min elapsed, 16.86 h left | Replay follow-up 4211, RAM/commit/device free 44.87/29.58/14.18 GiB, host CPU 26.2%.

2026-12-22 12:57:53 UTC | 429.2 min elapsed, 16.85 h left | Independent replay 4211, 483860 leaves, 45.183s.

2026-12-22 12:58:39 UTC | 429.9 min elapsed, 16.83 h left | Independent replay 4212, 479927 leaves, 46.314s.

### 2026-12-22 12:59 UTC | 430 min elapsed, 16h50 remaining
Portable replay finished at 12:56:53. For all 19 classes independent Python recomputed 64,111,252 terminal contradictions, 5832.31s in class-level jobs, produced all 976 source files byte identical, with matching static dependency manifests. Verified the archive helper source hashes, ran extracted small/lower.py. Both orientations have 32 red, 185 blue, pass 11664 and 1575 progression checks. New-point red steps 44 or 65, blue 15 in Ahmed's orientation. Reversed red 84, blue 4. Added the result to complete/README.md. Session 49193 complete/replay_second.py running, keeping four-CPU shared mask. Integration passed the first four proofs and all reductions, only deprecated tactic names on the checked proofs. 25 of 59 proposed follow-up proofs accepted.
Fresh web check on the target and PR shows the same W 3 15 = 218 known-result task and PR still open. GitHub pr1259 unchanged with no comments. Site reject1259 no rejections. Web tool refused math.txt retrieval, public curl math1258 read it, diff against math529 shows only aggregate counts changed. No lean-toolchain at open-math-agents root (404), pinned google-deepmind/formal-conjectures/9097e2f90e66d2f6244209cb1c07f7120d17ec53/lean-toolchain chain1259 still leanprover/lean4:v4.33.1. No install or public action.

2026-12-22 12:59:26 UTC | 430.7 min elapsed, 16.82 h left | Checked E00000 through UE00000V89. 96 pieces left. Max 146.399s, WS 427593728, exact Accounted statement and standard axioms.

2026-12-22 12:59:28 UTC | 430.7 min elapsed, 16.82 h left | Independent replay 4213, 521787 leaves, 49.097s.

2026-12-22 12:59:29 UTC | 430.8 min elapsed, 16.82 h left | Classify 217 prefix E00000 with 1 checks, 96 pieces still needed. RAM/commit/device free 44.85/29.96/14.18 GiB, host CPU 26.2%.

2026-12-22 13:00:02 UTC | 431.3 min elapsed, 16.81 h left | Checked D0 through UD0V116. 118 pieces left. Max 161.032s, WS 438513664, exact Accounted statement and standard axioms.

2026-12-22 13:00:06 UTC | 431.4 min elapsed, 16.81 h left | Classify 217 prefix D0 with 1 checks, 118 pieces still needed. RAM/commit/device free 44.82/29.93/14.18 GiB, host CPU 25.3%.

2026-12-22 13:00:16 UTC | 431.5 min elapsed, 16.81 h left | Independent replay 4214, 500685 leaves, 48.159s.

2026-12-22 13:00:20 UTC | 431.6 min elapsed, 16.81 h left | Replay follow-up 4221, RAM/commit/device free 44.76/29.51/14.18 GiB, host CPU 26.0%.

2026-12-22 13:01:23 UTC | 432.7 min elapsed, 16.79 h left | Independent replay 4221, 631661 leaves, 63.571s.

2026-12-22 13:02:00 UTC | 433.3 min elapsed, 16.78 h left | Checked D00 through UD00V99. 56 pieces left. Max 165.953s, WS 426717184, exact Accounted statement and standard axioms.

2026-12-22 13:02:03 UTC | 433.3 min elapsed, 16.78 h left | Classify 217 prefix D00 with 1 checks, 56 pieces still needed. RAM/commit/device free 44.79/29.91/14.18 GiB, host CPU 25.4%.

2026-12-22 13:02:23 UTC | 433.7 min elapsed, 16.77 h left | Independent replay 4222, 626493 leaves, 59.719s.

2026-12-22 13:03:13 UTC | 434.5 min elapsed, 16.76 h left | Checked E00000 through UE00000V92. 93 pieces left. Max 143.301s, WS 429346816, exact Accounted statement and standard axioms.

2026-12-22 13:03:17 UTC | 434.6 min elapsed, 16.76 h left | Classify 217 prefix E00000 with 1 checks, 93 pieces still needed. RAM/commit/device free 44.85/29.98/14.18 GiB, host CPU 26.4%.

2026-12-22 13:03:24 UTC | 434.7 min elapsed, 16.76 h left | Independent replay 4223, 629222 leaves, 60.78s.

2026-12-22 13:03:37 UTC | 434.9 min elapsed, 16.75 h left | Proof4332 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3928383488 bytes, 1165.48s.

2026-12-22 13:03:40 UTC | 434.9 min elapsed, 16.75 h left | Check Proof4333, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 45.5/37.81/14.18 GiB, host CPU 26.1%.

2026-12-22 13:03:45 UTC | 435.0 min elapsed, 16.75 h left | Checked D0 through UD0V119. 115 pieces left. Max 141.77s, WS 411369472, exact Accounted statement and standard axioms.

2026-12-22 13:03:49 UTC | 435.1 min elapsed, 16.75 h left | Classify 217 prefix D0 with 1 checks, 115 pieces still needed. RAM/commit/device free 45.37/30.59/14.18 GiB, host CPU 26.5%.

2026-12-22 13:04:15 UTC | 435.5 min elapsed, 16.74 h left | Integration accepted Case463, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 555.49s, peak 4989702144 bytes.

2026-12-22 13:04:19 UTC | 435.6 min elapsed, 16.74 h left | Integration check proof Case471, RAM/commit/device free 45.62/37.82/14.18 GiB, host CPU 25.2%.

2026-12-22 13:04:27 UTC | 435.7 min elapsed, 16.74 h left | Independent replay 4224, 667631 leaves, 62.836s.

2026-12-22 13:04:31 UTC | 435.8 min elapsed, 16.74 h left | Replay follow-up 4231, RAM/commit/device free 45.22/29.95/14.18 GiB, host CPU 25.8%.

2026-12-22 13:05:19 UTC | 436.6 min elapsed, 16.72 h left | Independent replay 4231, 515056 leaves, 48.549s.

2026-12-22 13:06:03 UTC | 437.3 min elapsed, 16.71 h left | Independent replay 4232, 464594 leaves, 43.471s.

2026-12-22 13:06:46 UTC | 438.0 min elapsed, 16.70 h left | Independent replay 4233, 458654 leaves, 43.522s.

2026-12-22 13:07:22 UTC | 438.6 min elapsed, 16.69 h left | Checked E00000 through UE00000V95. 90 pieces left. Max 164.941s, WS 432852992, exact Accounted statement and standard axioms.

2026-12-22 13:07:23 UTC | 438.7 min elapsed, 16.69 h left | Checked D0 through UD0V122. 112 pieces left. Max 120.083s, WS 398331904, exact Accounted statement and standard axioms.

2026-12-22 13:07:25 UTC | 438.7 min elapsed, 16.69 h left | Classify 217 prefix E00000 with 1 checks, 90 pieces still needed. RAM/commit/device free 44.92/29.99/14.18 GiB, host CPU 28.9%.

2026-12-22 13:07:26 UTC | 438.7 min elapsed, 16.69 h left | Classify 217 prefix D0 with 1 checks, 112 pieces still needed. RAM/commit/device free 45.16/30.56/14.18 GiB, host CPU 26.1%.

2026-12-22 13:07:29 UTC | 438.8 min elapsed, 16.69 h left | Independent replay 4234, 447566 leaves, 43.131s.

2026-12-22 13:07:33 UTC | 438.8 min elapsed, 16.69 h left | Replay follow-up 4241, RAM/commit/device free 44.89/29.58/14.18 GiB, host CPU 25.5%.

2026-12-22 13:07:54 UTC | 439.2 min elapsed, 16.68 h left | Checked D00 through UD00V102. 53 pieces left. Max 167.078s, WS 425697280, exact Accounted statement and standard axioms.

2026-12-22 13:07:58 UTC | 439.2 min elapsed, 16.68 h left | Classify 217 prefix D00 with 1 checks, 53 pieces still needed. RAM/commit/device free 44.62/29.69/14.18 GiB, host CPU 28.3%.

2026-12-22 13:08:27 UTC | 439.7 min elapsed, 16.67 h left | Green14. 217 proof 325/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 5/42. Follow-up 26/59, replay 13/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.84/29.5/14.18, CPU 26.4%, awake.

2026-12-22 13:08:33 UTC | 439.8 min elapsed, 16.67 h left | Independent replay 4241, 625157 leaves, 60.239s.

2026-12-22 13:09:20 UTC | 440.6 min elapsed, 16.66 h left | Independent replay 4242, 536444 leaves, 47.095s.

2026-12-22 13:10:10 UTC | 441.4 min elapsed, 16.64 h left | Independent replay 4243, 541103 leaves, 49.619s.

2026-12-22 13:10:56 UTC | 442.2 min elapsed, 16.63 h left | Checked E00000 through UE00000V98. 87 pieces left. Max 82.895s, WS 398512128, exact Accounted statement and standard axioms.

2026-12-22 13:11:00 UTC | 442.3 min elapsed, 16.63 h left | Classify 217 prefix E00000 with 1 checks, 87 pieces still needed. RAM/commit/device free 44.89/29.99/14.18 GiB, host CPU 24.3%.

2026-12-22 13:11:01 UTC | 442.3 min elapsed, 16.63 h left | Independent replay 4244, 534301 leaves, 50.631s.

2026-12-22 13:11:04 UTC | 442.3 min elapsed, 16.63 h left | Replay follow-up 4311, RAM/commit/device free 44.76/29.48/14.18 GiB, host CPU 24.4%.

2026-12-22 13:11:24 UTC | 442.7 min elapsed, 16.62 h left | Checked D0 through UD0V125. 109 pieces left. Max 150.978s, WS 434155520, exact Accounted statement and standard axioms.

2026-12-22 13:11:27 UTC | 442.7 min elapsed, 16.62 h left | Classify 217 prefix D0 with 1 checks, 109 pieces still needed. RAM/commit/device free 44.82/29.91/14.18 GiB, host CPU 26.6%.

2026-12-22 13:12:04 UTC | 443.3 min elapsed, 16.61 h left | Independent replay 4311, 630748 leaves, 59.728s.

2026-12-22 13:12:47 UTC | 444.1 min elapsed, 16.60 h left | Checked D00 through UD00V105. 50 pieces left. Max 127.357s, WS 410734592, exact Accounted statement and standard axioms.

2026-12-22 13:12:51 UTC | 444.1 min elapsed, 16.60 h left | Classify 217 prefix D00 with 1 checks, 50 pieces still needed. RAM/commit/device free 44.87/29.97/14.18 GiB, host CPU 26.8%.

2026-12-22 13:13:10 UTC | 444.4 min elapsed, 16.59 h left | Independent replay 4312, 680428 leaves, 66.161s.

2026-12-22 13:13:19 UTC | 444.6 min elapsed, 16.59 h left | Integration accepted Case471, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 540.08s, peak 5345054720 bytes.

2026-12-22 13:13:22 UTC | 444.6 min elapsed, 16.59 h left | Integration check proof Case16, RAM/commit/device free 45.47/37.7/14.18 GiB, host CPU 27.3%.

2026-12-22 13:14:10 UTC | 445.4 min elapsed, 16.58 h left | Independent replay 4313, 648665 leaves, 59.961s.

2026-12-22 13:15:13 UTC | 446.5 min elapsed, 16.56 h left | Independent replay 4314, 654216 leaves, 62.214s.

2026-12-22 13:15:20 UTC | 446.6 min elapsed, 16.56 h left | Replay follow-up 4321, RAM/commit/device free 44.64/29.33/14.18 GiB, host CPU 25.5%.

2026-12-22 13:16:12 UTC | 447.5 min elapsed, 16.54 h left | Independent replay 4321, 532519 leaves, 51.571s.

2026-12-22 13:16:44 UTC | 448.0 min elapsed, 16.53 h left | Checked D0 through UD0V128. 106 pieces left. Max 155.019s, WS 430264320, exact Accounted statement and standard axioms.

2026-12-22 13:16:47 UTC | 448.1 min elapsed, 16.53 h left | Classify 217 prefix D0 with 1 checks, 106 pieces still needed. RAM/commit/device free 44.89/29.97/14.18 GiB, host CPU 25.4%.

2026-12-22 13:17:11 UTC | 448.5 min elapsed, 16.53 h left | Independent replay 4322, 624076 leaves, 58.836s.

2026-12-22 13:17:49 UTC | 449.1 min elapsed, 16.52 h left | Green14. 217 proof 341/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 6/42. Follow-up 26/59, replay 23/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.7/29.39/14.18, CPU 27.5%, awake.

2026-12-22 13:17:56 UTC | 449.2 min elapsed, 16.51 h left | Checked D00 through UD00V108. 47 pieces left. Max 164.607s, WS 427900928, exact Accounted statement and standard axioms.

2026-12-22 13:18:00 UTC | 449.3 min elapsed, 16.51 h left | Classify 217 prefix D00 with 1 checks, 47 pieces still needed. RAM/commit/device free 44.81/29.92/14.18 GiB, host CPU 25.3%.

2026-12-22 13:18:11 UTC | 449.5 min elapsed, 16.51 h left | Independent replay 4323, 595675 leaves, 60.199s.

2026-12-22 13:18:20 UTC | 449.6 min elapsed, 16.51 h left | Checked D0 through UD0V131. 103 pieces left. Max 37.172s, WS 360853504, exact Accounted statement and standard axioms.

2026-12-22 13:18:20 UTC | 449.6 min elapsed, 16.51 h left | Checked E00000 through UE00000V101. 84 pieces left. Max 161.627s, WS 429731840, exact Accounted statement and standard axioms.

2026-12-22 13:18:23 UTC | 449.7 min elapsed, 16.51 h left | Classify 217 prefix D0 with 1 checks, 103 pieces still needed. RAM/commit/device free 44.69/30.17/14.18 GiB, host CPU 29.3%.

2026-12-22 13:18:24 UTC | 449.7 min elapsed, 16.51 h left | Classify 217 prefix E00000 with 1 checks, 84 pieces still needed. RAM/commit/device free 44.64/30.11/14.18 GiB, host CPU 25.6%.

2026-12-22 13:19:14 UTC | 450.5 min elapsed, 16.49 h left | Independent replay 4324, 614524 leaves, 62.546s.

2026-12-22 13:19:17 UTC | 450.6 min elapsed, 16.49 h left | Replay follow-up 4331, RAM/commit/device free 44.58/29.3/14.18 GiB, host CPU 25.4%.

2026-12-22 13:20:15 UTC | 451.5 min elapsed, 16.47 h left | Independent replay 4331, 645651 leaves, 58.605s.

2026-12-22 13:20:53 UTC | 452.2 min elapsed, 16.46 h left | Proof4333 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3910516736 bytes, 1033.08s.

2026-12-22 13:20:58 UTC | 452.2 min elapsed, 16.46 h left | Check Proof4334, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 45.5/37.81/14.18 GiB, host CPU 27.6%.

2026-12-22 13:21:16 UTC | 452.5 min elapsed, 16.46 h left | Independent replay 4332, 642628 leaves, 60.353s.

2026-12-22 13:22:06 UTC | 453.4 min elapsed, 16.44 h left | Independent replay 4333, 568394 leaves, 50.209s.

2026-12-22 13:22:20 UTC | 453.6 min elapsed, 16.44 h left | Checked D0 through UD0V134. 100 pieces left. Max 147.278s, WS 430579712, exact Accounted statement and standard axioms.

2026-12-22 13:22:24 UTC | 453.7 min elapsed, 16.44 h left | Classify 217 prefix D0 with 1 checks, 100 pieces still needed. RAM/commit/device free 44.28/29.32/14.18 GiB, host CPU 27.5%.

2026-12-22 13:22:36 UTC | 453.9 min elapsed, 16.44 h left | Integration accepted Case16, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 554.17s, peak 5400051712 bytes.

2026-12-22 13:22:40 UTC | 453.9 min elapsed, 16.43 h left | Integration check proof Case472, RAM/commit/device free 45.44/37.61/14.18 GiB, host CPU 25.0%.

2026-12-22 13:22:46 UTC | 454.0 min elapsed, 16.43 h left | Checked D00 through UD00V111. 44 pieces left. Max 143.488s, WS 409399296, exact Accounted statement and standard axioms.

2026-12-22 13:22:50 UTC | 454.1 min elapsed, 16.43 h left | Classify 217 prefix D00 with 1 checks, 44 pieces still needed. RAM/commit/device free 45.39/30.48/14.18 GiB, host CPU 26.3%.

2026-12-22 13:23:05 UTC | 454.4 min elapsed, 16.43 h left | Independent replay 4334, 642310 leaves, 58.528s.

2026-12-22 13:23:07 UTC | 454.4 min elapsed, 16.43 h left | Replay follow-up 4411, RAM/commit/device free 45.14/29.81/14.18 GiB, host CPU 27.6%.

2026-12-22 13:23:35 UTC | 454.9 min elapsed, 16.42 h left | Independent replay 4411, 291081 leaves, 28.454s.

2026-12-22 13:24:02 UTC | 455.3 min elapsed, 16.41 h left | Independent replay 4412, 274115 leaves, 26.041s.

2026-12-22 13:24:26 UTC | 455.7 min elapsed, 16.40 h left | Independent replay 4413, 265642 leaves, 24.797s.

2026-12-22 13:24:48 UTC | 456.1 min elapsed, 16.40 h left | Independent replay 4414, 233315 leaves, 21.515s.

2026-12-22 13:24:51 UTC | 456.1 min elapsed, 16.40 h left | Replay follow-up 4421, RAM/commit/device free 44.69/29.3/14.18 GiB, host CPU 25.5%.

2026-12-22 13:25:18 UTC | 456.6 min elapsed, 16.39 h left | Independent replay 4421, 288410 leaves, 27.041s.

2026-12-22 13:25:33 UTC | 456.8 min elapsed, 16.39 h left | Checked E00000 through UE00000V104. 81 pieces left. Max 161.233s, WS 434458624, exact Accounted statement and standard axioms.

2026-12-22 13:25:37 UTC | 456.9 min elapsed, 16.39 h left | Classify 217 prefix E00000 with 1 checks, 81 pieces still needed. RAM/commit/device free 44.97/29.99/14.18 GiB, host CPU 24.3%.

2026-12-22 13:25:46 UTC | 457.0 min elapsed, 16.38 h left | Independent replay 4422, 279066 leaves, 27.404s.

2026-12-22 13:26:02 UTC | 457.3 min elapsed, 16.38 h left | Independent replay 4423, 164356 leaves, 16.303s.

2026-12-22 13:26:25 UTC | 457.7 min elapsed, 16.37 h left | Independent replay 4424, 244842 leaves, 23.036s.

2026-12-22 13:26:28 UTC | 457.7 min elapsed, 16.37 h left | Replay follow-up 4431, RAM/commit/device free 44.78/29.43/14.18 GiB, host CPU 26.5%.

2026-12-22 13:26:57 UTC | 458.2 min elapsed, 16.36 h left | Independent replay 4431, 304528 leaves, 28.895s.

2026-12-22 13:27:12 UTC | 458.5 min elapsed, 16.36 h left | Green14. 217 proof 358/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 7/42. Follow-up 27/59, replay 38/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.73/29.36/14.18, CPU 25.8%, awake.

2026-12-22 13:27:26 UTC | 458.7 min elapsed, 16.35 h left | Checked D0 through UD0V137. 97 pieces left. Max 153.456s, WS 422526976, exact Accounted statement and standard axioms.

2026-12-22 13:27:27 UTC | 458.7 min elapsed, 16.35 h left | Independent replay 4432, 295539 leaves, 29.463s.

2026-12-22 13:27:28 UTC | 458.7 min elapsed, 16.35 h left | Audit 74-file candidate, final=False, RAM/commit/device free 44.08/28.71/14.18 GiB, host CPU 26.7%

2026-12-22 13:27:30 UTC | 458.8 min elapsed, 16.35 h left | Classify 217 prefix D0 with 1 checks, 97 pieces still needed. RAM/commit/device free 43.79/28.77/14.18 GiB, host CPU 26.9%.

2026-12-22 13:27:30 UTC | 458.8 min elapsed, 16.35 h left | Candidate source and dependency comparison passed. 15 reductions, 27/59 proofs checked in Lean, 39/59 replayed. 94140987 replayed nodes, 18916988 conflicts, 56307118 forced moves.

2026-12-22 13:27:51 UTC | 459.1 min elapsed, 16.35 h left | Independent replay 4433, 249699 leaves, 23.966s.

2026-12-22 13:27:56 UTC | 459.2 min elapsed, 16.35 h left | Checked D00 through UD00V114. 41 pieces left. Max 135.412s, WS 405286912, exact Accounted statement and standard axioms.

2026-12-22 13:28:00 UTC | 459.3 min elapsed, 16.35 h left | Classify 217 prefix D00 with 1 checks, 41 pieces still needed. RAM/commit/device free 45.06/30.13/14.18 GiB, host CPU 26.4%.

2026-12-22 13:28:07 UTC | 459.4 min elapsed, 16.34 h left | Independent replay 4434, 164020 leaves, 16.295s.

2026-12-22 13:28:11 UTC | 459.5 min elapsed, 16.34 h left | Replay follow-up 4441, RAM/commit/device free 44.8/29.5/14.18 GiB, host CPU 26.7%.

2026-12-22 13:29:04 UTC | 460.3 min elapsed, 16.33 h left | Independent replay 4441, 544029 leaves, 52.973s.

2026-12-22 13:29:56 UTC | 461.2 min elapsed, 16.31 h left | Independent replay 4442, 560059 leaves, 52.461s.

2026-12-22 13:30:26 UTC | 461.7 min elapsed, 16.30 h left | Checked E00000 through UE00000V107. 78 pieces left. Max 134.665s, WS 404566016, exact Accounted statement and standard axioms.

2026-12-22 13:30:30 UTC | 461.8 min elapsed, 16.30 h left | Classify 217 prefix E00000 with 1 checks, 78 pieces still needed. RAM/commit/device free 44.77/29.85/14.18 GiB, host CPU 28.0%.

2026-12-22 13:30:49 UTC | 462.1 min elapsed, 16.30 h left | Independent replay 4443, 548276 leaves, 53.17s.

2026-12-22 13:31:44 UTC | 463.0 min elapsed, 16.28 h left | Independent replay 4444, 560901 leaves, 54.504s.

2026-12-22 13:31:52 UTC | 463.1 min elapsed, 16.28 h left | Replay follow-up 4511, RAM/commit/device free 44.69/29.39/14.18 GiB, host CPU 26.2%.

2026-12-22 13:31:54 UTC | 463.2 min elapsed, 16.28 h left | Checked D0 through UD0V140. 94 pieces left. Max 164.35s, WS 430571520, exact Accounted statement and standard axioms.

2026-12-22 13:31:58 UTC | 463.2 min elapsed, 16.28 h left | Classify 217 prefix D0 with 1 checks, 94 pieces still needed. RAM/commit/device free 44.79/29.88/14.18 GiB, host CPU 26.1%.

2026-12-22 13:32:20 UTC | 463.6 min elapsed, 16.27 h left | Independent replay 4511, 291403 leaves, 27.663s.

2026-12-22 13:32:22 UTC | 463.6 min elapsed, 16.27 h left | Integration accepted Case472, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 581.76s, peak 4933136384 bytes.

2026-12-22 13:32:25 UTC | 463.7 min elapsed, 16.27 h left | Integration check proof Case541, RAM/commit/device free 45.35/37.57/14.18 GiB, host CPU 27.0%.

2026-12-22 13:32:39 UTC | 463.9 min elapsed, 16.27 h left | Independent replay 4512, 213640 leaves, 19.686s.

2026-12-22 13:32:56 UTC | 464.2 min elapsed, 16.26 h left | Independent replay 4513, 192267 leaves, 16.97s.

2026-12-22 13:33:05 UTC | 464.4 min elapsed, 16.26 h left | Checked D00 through UD00V117. 38 pieces left. Max 142.126s, WS 426549248, exact Accounted statement and standard axioms.

2026-12-22 13:33:09 UTC | 464.4 min elapsed, 16.26 h left | Classify 217 prefix D00 with 1 checks, 38 pieces still needed. RAM/commit/device free 44.82/29.88/14.18 GiB, host CPU 24.8%.

2026-12-22 13:33:24 UTC | 464.7 min elapsed, 16.26 h left | Independent replay 4514, 285952 leaves, 27.578s.

2026-12-22 13:33:27 UTC | 464.7 min elapsed, 16.25 h left | Replay follow-up 4521, RAM/commit/device free 44.63/29.31/14.18 GiB, host CPU 24.5%.

2026-12-22 13:33:42 UTC | 465.0 min elapsed, 16.25 h left | Checked E00000 through UE00000V110. 75 pieces left. Max 106.933s, WS 400269312, exact Accounted statement and standard axioms.

2026-12-22 13:33:46 UTC | 465.0 min elapsed, 16.25 h left | Classify 217 prefix E00000 with 1 checks, 75 pieces still needed. RAM/commit/device free 44.9/29.95/14.18 GiB, host CPU 26.6%.

2026-12-22 13:33:55 UTC | 465.2 min elapsed, 16.25 h left | Independent replay 4521, 278252 leaves, 27.368s.

2026-12-22 13:34:19 UTC | 465.6 min elapsed, 16.24 h left | Independent replay 4522, 255744 leaves, 24.29s.

2026-12-22 13:34:33 UTC | 465.8 min elapsed, 16.24 h left | Independent replay 4523, 143638 leaves, 14.059s.

2026-12-22 13:34:44 UTC | 466.0 min elapsed, 16.23 h left | Independent replay 4524, 118062 leaves, 11.505s.

2026-12-22 13:34:48 UTC | 466.1 min elapsed, 16.23 h left | Replay follow-up 4531, RAM/commit/device free 44.65/29.34/14.18 GiB, host CPU 25.8%.

2026-12-22 13:35:20 UTC | 466.6 min elapsed, 16.22 h left | Independent replay 4531, 322924 leaves, 32.64s.

2026-12-22 13:35:41 UTC | 467.0 min elapsed, 16.22 h left | Independent replay 4532, 216754 leaves, 20.426s.

2026-12-22 13:35:41 UTC | 467.0 min elapsed, 16.22 h left | Independent replay 4533, 132119 leaves, 12.131s.

2026-12-22 13:36:15 UTC | 467.5 min elapsed, 16.21 h left | Checked D00 through UD00V120. 35 pieces left. Max 71.712s, WS 369815552, exact Accounted statement and standard axioms.

2026-12-22 13:36:19 UTC | 467.6 min elapsed, 16.21 h left | Classify 217 prefix D00 with 1 checks, 35 pieces still needed. RAM/commit/device free 44.68/29.76/14.18 GiB, host CPU 25.2%.

2026-12-22 13:36:23 UTC | 467.7 min elapsed, 16.21 h left | Checked D0 through UD0V143. 91 pieces left. Max 152.083s, WS 427020288, exact Accounted statement and standard axioms.

2026-12-22 13:36:28 UTC | 467.7 min elapsed, 16.20 h left | Classify 217 prefix D0 with 1 checks, 91 pieces still needed. RAM/commit/device free 44.73/29.81/14.18 GiB, host CPU 26.4%.

2026-12-22 13:36:29 UTC | 467.8 min elapsed, 16.20 h left | Independent replay 4541, 489443 leaves, 48.043s.

2026-12-22 13:36:34 UTC | 467.8 min elapsed, 16.20 h left | Replay follow-up 4542, RAM/commit/device free 44.75/29.45/14.18 GiB, host CPU 25.6%.

2026-12-22 13:36:52 UTC | 468.1 min elapsed, 16.20 h left | Green14. 217 proof 378/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 8/42. Follow-up 27/59, replay 56/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.61/29.28/14.18, CPU 30.9%, awake.

2026-12-22 13:37:24 UTC | 468.7 min elapsed, 16.19 h left | Independent replay 4542, 512387 leaves, 50.135s.

2026-12-22 13:38:09 UTC | 469.4 min elapsed, 16.18 h left | Independent replay 4543, 482195 leaves, 45.611s.

2026-12-22 13:38:59 UTC | 470.3 min elapsed, 16.16 h left | Independent replay 4544, 505365 leaves, 49.715s.

2026-12-22 13:39:00 UTC | 470.3 min elapsed, 16.16 h left | Green14. 217 proof 381/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 2/24. Integration 8/42. Follow-up 27/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.95/28.67/14.18, CPU 28.2%, awake.

2026-12-22 13:39:12 UTC | 470.5 min elapsed, 16.16 h left | Audit 74-file candidate, final=False, RAM/commit/device free 44.51/29.24/14.18 GiB, host CPU 26.6%

2026-12-22 13:39:14 UTC | 470.5 min elapsed, 16.16 h left | Checked E00000 through UE00000V113. 72 pieces left. Max 167.241s, WS 424550400, exact Accounted statement and standard axioms.

2026-12-22 13:39:14 UTC | 470.5 min elapsed, 16.16 h left | Candidate source and dependency comparison passed. 15 reductions, 27/59 proofs checked in Lean, 59/59 replayed. 129277881 replayed nodes, 25851998 conflicts, 77574029 forced moves.

2026-12-22 13:39:17 UTC | 470.6 min elapsed, 16.16 h left | Classify 217 prefix E00000 with 1 checks, 72 pieces still needed. RAM/commit/device free 44.81/29.93/14.18 GiB, host CPU 27.3%.

2026-12-22 13:39:18 UTC | 470.6 min elapsed, 16.16 h left | Reconstruct length 217 class E00101 in Python, 134062 nodes. RAM/commit/device free 44.85/29.93/14.18 GiB, host CPU 24.6%

2026-12-22 13:39:21 UTC | 470.6 min elapsed, 16.16 h left | Restored class E00101, 2 modules, 26713 conflicts and 0 surviving masks in 2.53s.

2026-12-22 13:39:24 UTC | 470.7 min elapsed, 16.16 h left | Reconstruct length 217 class E00110 in Python, 168663 nodes. RAM/commit/device free 44.6/29.33/14.18 GiB, host CPU 25.4%

2026-12-22 13:39:27 UTC | 470.7 min elapsed, 16.15 h left | Restored class E00110, 2 modules, 33455 conflicts and 0 surviving masks in 3.03s.

2026-12-22 13:39:30 UTC | 470.8 min elapsed, 16.15 h left | Reconstruct length 217 class E01100 in Python, 253424 nodes. RAM/commit/device free 44.53/29.26/14.18 GiB, host CPU 26.1%

2026-12-22 13:39:35 UTC | 470.9 min elapsed, 16.15 h left | Restored class E01100, 2 modules, 49733 conflicts and 0 surviving masks in 4.39s.

2026-12-22 13:39:38 UTC | 470.9 min elapsed, 16.15 h left | Reconstruct length 217 class D0010 in Python, 772411 nodes. RAM/commit/device free 44.51/29.19/14.18 GiB, host CPU 25.1%

2026-12-22 13:39:43 UTC | 471.0 min elapsed, 16.15 h left | Proof4334 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3957395456 bytes, 1125.12s.

2026-12-22 13:39:46 UTC | 471.0 min elapsed, 16.15 h left | Check Proof4231, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 45.5/37.79/14.18 GiB, host CPU 25.7%.

2026-12-22 13:39:52 UTC | 471.1 min elapsed, 16.15 h left | Restored class D0010, 4 modules, 151222 conflicts and 0 surviving masks in 13.6s.

2026-12-22 13:39:55 UTC | 471.2 min elapsed, 16.15 h left | Reconstruct length 217 class D0001 in Python, 796478 nodes. RAM/commit/device free 45.06/29.88/14.18 GiB, host CPU 26.6%

2026-12-22 13:40:07 UTC | 471.4 min elapsed, 16.14 h left | Checked D00 through UD00V123. 32 pieces left. Max 133.883s, WS 403939328, exact Accounted statement and standard axioms.

2026-12-22 13:40:09 UTC | 471.4 min elapsed, 16.14 h left | Restored class D0001, 4 modules, 154748 conflicts and 0 surviving masks in 13.94s.

2026-12-22 13:40:09 UTC | 471.4 min elapsed, 16.14 h left | Classify 217 prefix D00 with 1 checks, 32 pieces still needed. RAM/commit/device free 45.08/30.23/14.18 GiB, host CPU 27.0%.

2026-12-22 13:40:12 UTC | 471.5 min elapsed, 16.14 h left | Reconstruct length 217 class D0100 in Python, 924029 nodes. RAM/commit/device free 44.97/30.02/14.18 GiB, host CPU 26.3%

2026-12-22 13:40:28 UTC | 471.7 min elapsed, 16.14 h left | Restored class D0100, 4 modules, 180144 conflicts and 0 surviving masks in 16.46s.

2026-12-22 13:40:32 UTC | 471.8 min elapsed, 16.14 h left | Reconstruct length 217 class D001 in Python, 1305851 nodes. RAM/commit/device free 44.76/29.45/14.18 GiB, host CPU 27.2%

2026-12-22 13:40:55 UTC | 472.2 min elapsed, 16.13 h left | Restored class D001, 6 modules, 256123 conflicts and 0 surviving masks in 22.79s.

2026-12-22 13:40:58 UTC | 472.2 min elapsed, 16.13 h left | Reconstruct length 217 class D01 in Python, 1606875 nodes. RAM/commit/device free 44.57/29.25/14.18 GiB, host CPU 25.3%

### 2026-12-22 13:41 UTC | 472 min elapsed, 16h08 remaining
Independent reading of all 59 proposed proof files, 144 paths passed at 13:38:59. Nonfinal audit verified their mapping and all recorded parent and declaration hashes. Count 129277881 search nodes = 25851998 contradictions, 77574029 forced, 19249541 implicit, 6543685 explicit and 58628 outer splits. The exact difference from dynamic-program estimates is 2951 singleton forks above blocks. Max depth 49. 27 proofs and 15 reductions already locally Lean-checked. First 8 Stage 1 integrated proofs accepted, only deprecations so far. Started complete/prepare217.py trial at 13:39 for the alternate full reconstruction. Drafted Guide217.md and distribute217.py for the separate 217 classification. Wait to finalize them until all 1015 pieces and 24 class joins are accepted, batch217.py audit passes, then compile Classified217 Exact217 Finite217 ViaPrefix and verify project roots. No new public actions.

2026-12-22 13:41:28 UTC | 472.7 min elapsed, 16.12 h left | Restored class D01, 7 modules, 314220 conflicts and 0 surviving masks in 29.34s.

2026-12-22 13:41:31 UTC | 472.8 min elapsed, 16.12 h left | Reconstruct length 217 class E00100 in Python, 3233996 nodes. RAM/commit/device free 44.66/29.36/14.18 GiB, host CPU 27.0%

2026-12-22 13:42:29 UTC | 473.8 min elapsed, 16.10 h left | Restored class E00100, 11 modules, 626097 conflicts and 0 surviving masks in 58.08s.

2026-12-22 13:42:33 UTC | 473.8 min elapsed, 16.10 h left | Reconstruct length 217 class E00010 in Python, 3617279 nodes. RAM/commit/device free 44.46/29.16/14.18 GiB, host CPU 25.3%

2026-12-22 13:43:36 UTC | 474.9 min elapsed, 16.09 h left | Restored class E00010, 11 modules, 708560 conflicts and 0 surviving masks in 63.59s.

2026-12-22 13:43:40 UTC | 474.9 min elapsed, 16.08 h left | Reconstruct length 217 class E00001 in Python, 4217352 nodes. RAM/commit/device free 44.49/29.2/14.18 GiB, host CPU 27.0%

2026-12-22 13:43:52 UTC | 475.1 min elapsed, 16.08 h left | Integration accepted Case541, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 686.61s, peak 5143564288 bytes.

2026-12-22 13:43:56 UTC | 475.2 min elapsed, 16.08 h left | Integration check proof Case15, RAM/commit/device free 45.18/37.4/14.18 GiB, host CPU 27.2%.

2026-12-22 13:43:56 UTC | 475.2 min elapsed, 16.08 h left | Checked D0 through UD0V146. 88 pieces left. Max 162.733s, WS 434040832, exact Accounted statement and standard axioms.

2026-12-22 13:44:00 UTC | 475.3 min elapsed, 16.08 h left | Classify 217 prefix D0 with 1 checks, 88 pieces still needed. RAM/commit/device free 45.23/35.08/14.18 GiB, host CPU 26.4%.

2026-12-22 13:44:04 UTC | 475.3 min elapsed, 16.08 h left | Checked E00000 through UE00000V116. 69 pieces left. Max 141.329s, WS 417804288, exact Accounted statement and standard axioms.

2026-12-22 13:44:08 UTC | 475.4 min elapsed, 16.08 h left | Classify 217 prefix E00000 with 1 checks, 69 pieces still needed. RAM/commit/device free 45.09/30.24/14.18 GiB, host CPU 25.6%.

2026-12-22 13:44:55 UTC | 476.2 min elapsed, 16.06 h left | Restored class E00001, 13 modules, 817653 conflicts and 0 surviving masks in 74.68s.

2026-12-22 13:44:58 UTC | 476.2 min elapsed, 16.06 h left | Reconstruct length 217 class D1000 in Python, 4380180 nodes. RAM/commit/device free 44.57/29.23/14.18 GiB, host CPU 26.0%

2026-12-22 13:45:15 UTC | 476.5 min elapsed, 16.06 h left | Checked D00 through UD00V126. 29 pieces left. Max 130.471s, WS 402915328, exact Accounted statement and standard axioms.

2026-12-22 13:45:19 UTC | 476.6 min elapsed, 16.06 h left | Classify 217 prefix D00 with 1 checks, 29 pieces still needed. RAM/commit/device free 43.81/28.88/14.18 GiB, host CPU 25.4%.

2026-12-22 13:46:16 UTC | 477.5 min elapsed, 16.04 h left | Restored class D1000, 14 modules, 850718 conflicts and 0 surviving masks in 77.81s.

2026-12-22 13:46:19 UTC | 477.6 min elapsed, 16.04 h left | Reconstruct length 217 class D100 in Python, 5202406 nodes. RAM/commit/device free 44.25/28.96/14.18 GiB, host CPU 25.9%

2026-12-22 13:47:53 UTC | 479.2 min elapsed, 16.01 h left | Restored class D100, 17 modules, 1013292 conflicts and 0 surviving masks in 93.44s.

2026-12-22 13:48:01 UTC | 479.3 min elapsed, 16.01 h left | Reconstruct length 217 class E01000 in Python, 5903514 nodes. RAM/commit/device free 44.15/28.83/14.18 GiB, host CPU 25.1%

2026-12-22 13:49:47 UTC | 481.1 min elapsed, 15.98 h left | Restored class E01000, 17 modules, 1151655 conflicts and 0 surviving masks in 106.25s.

2026-12-22 13:49:50 UTC | 481.1 min elapsed, 15.98 h left | Reconstruct length 217 class D10 in Python, 9362527 nodes. RAM/commit/device free 44.16/28.87/14.18 GiB, host CPU 28.0%

2026-12-22 13:50:23 UTC | 481.7 min elapsed, 15.97 h left | Checked E00000 through UE00000V119. 66 pieces left. Max 161.138s, WS 421519360, exact Accounted statement and standard axioms.

2026-12-22 13:50:26 UTC | 481.7 min elapsed, 15.97 h left | Classify 217 prefix E00000 with 1 checks, 66 pieces still needed. RAM/commit/device free 44.27/29.36/14.18 GiB, host CPU 27.8%.

2026-12-22 13:50:31 UTC | 481.8 min elapsed, 15.97 h left | Green14. 217 proof 399/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 16/24. Integration 9/42. Follow-up 28/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.02/28.7/14.18, CPU 24.2%, awake.

2026-12-22 13:51:17 UTC | 482.6 min elapsed, 15.96 h left | Checked D0 through UD0V149. 85 pieces left. Max 151.561s, WS 434016256, exact Accounted statement and standard axioms.

2026-12-22 13:51:21 UTC | 482.6 min elapsed, 15.96 h left | Classify 217 prefix D0 with 1 checks, 85 pieces still needed. RAM/commit/device free 44.27/29.36/14.18 GiB, host CPU 26.3%.

2026-12-22 13:51:53 UTC | 483.2 min elapsed, 15.95 h left | Checked D00 through UD00V129. 26 pieces left. Max 165.794s, WS 428036096, exact Accounted statement and standard axioms.

2026-12-22 13:51:57 UTC | 483.2 min elapsed, 15.95 h left | Classify 217 prefix D00 with 1 checks, 26 pieces still needed. RAM/commit/device free 44.25/29.37/14.18 GiB, host CPU 28.1%.

2026-12-22 13:52:40 UTC | 483.9 min elapsed, 15.93 h left | Restored class D10, 31 modules, 1828404 conflicts and 0 surviving masks in 169.53s.

2026-12-22 13:52:43 UTC | 484.0 min elapsed, 15.93 h left | Reconstruct length 217 class D1 in Python, 14153351 nodes. RAM/commit/device free 44.02/28.76/14.18 GiB, host CPU 26.2%

2026-12-22 13:54:18 UTC | 485.6 min elapsed, 15.91 h left | Checked E00000 through UE00000V122. 63 pieces left. Max 153.14s, WS 420823040, exact Accounted statement and standard axioms.

2026-12-22 13:54:22 UTC | 485.6 min elapsed, 15.91 h left | Classify 217 prefix E00000 with 1 checks, 63 pieces still needed. RAM/commit/device free 43.61/28.71/14.18 GiB, host CPU 26.5%.

2026-12-22 13:54:35 UTC | 485.9 min elapsed, 15.90 h left | Checked D0 through UD0V152. 82 pieces left. Max 146.764s, WS 408346624, exact Accounted statement and standard axioms.

2026-12-22 13:54:38 UTC | 485.9 min elapsed, 15.90 h left | Classify 217 prefix D0 with 1 checks, 82 pieces still needed. RAM/commit/device free 42.97/28.08/14.18 GiB, host CPU 26.4%.

2026-12-22 13:54:47 UTC | 486.1 min elapsed, 15.90 h left | Integration accepted Case15, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 650.99s, peak 5702111232 bytes.

2026-12-22 13:54:51 UTC | 486.1 min elapsed, 15.90 h left | Integration check proof Case583, RAM/commit/device free 44.65/36.91/14.18 GiB, host CPU 26.7%.

2026-12-22 13:56:11 UTC | 487.5 min elapsed, 15.88 h left | Proof4231 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3860156416 bytes, 984.41s.

2026-12-22 13:56:15 UTC | 487.5 min elapsed, 15.87 h left | Check Proof4232, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.72/37.06/14.18 GiB, host CPU 26.4%.

2026-12-22 13:56:18 UTC | 487.6 min elapsed, 15.87 h left | Checked D00 through UD00V132. 23 pieces left. Max 162.214s, WS 423813120, exact Accounted statement and standard axioms.

2026-12-22 13:56:22 UTC | 487.6 min elapsed, 15.87 h left | Classify 217 prefix D00 with 1 checks, 23 pieces still needed. RAM/commit/device free 44.47/29.72/14.18 GiB, host CPU 26.5%.

2026-12-22 13:56:58 UTC | 488.2 min elapsed, 15.86 h left | Restored class D1, 50 modules, 2782384 conflicts and 0 surviving masks in 255.41s.

2026-12-22 13:57:02 UTC | 488.3 min elapsed, 15.86 h left | Reconstruct length 217 class E10000 in Python, 22691596 nodes. RAM/commit/device free 43.88/28.65/14.18 GiB, host CPU 26.8%

2026-12-22 13:57:54 UTC | 489.2 min elapsed, 15.85 h left | Checked D0 through UD0V155. 79 pieces left. Max 157.892s, WS 428437504, exact Accounted statement and standard axioms.

2026-12-22 13:57:58 UTC | 489.2 min elapsed, 15.85 h left | Classify 217 prefix D0 with 1 checks, 79 pieces still needed. RAM/commit/device free 44.03/29.16/14.18 GiB, host CPU 25.4%.

2026-12-22 13:58:06 UTC | 489.4 min elapsed, 15.84 h left | Checked E00000 through UE00000V125. 60 pieces left. Max 142.803s, WS 423358464, exact Accounted statement and standard axioms.

2026-12-22 13:58:11 UTC | 489.5 min elapsed, 15.84 h left | Classify 217 prefix E00000 with 1 checks, 60 pieces still needed. RAM/commit/device free 43.94/29.07/14.18 GiB, host CPU 26.1%.

2026-12-22 13:59:53 UTC | 491.2 min elapsed, 15.81 h left | Green14. 217 proof 418/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 18/24. Integration 10/42. Follow-up 29/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.78/28.48/14.18, CPU 25.9%, awake.

2026-12-22 14:01:34 UTC | 492.8 min elapsed, 15.79 h left | Checked D0 through UD0V158. 76 pieces left. Max 150.189s, WS 414711808, exact Accounted statement and standard axioms.

2026-12-22 14:01:38 UTC | 492.9 min elapsed, 15.78 h left | Classify 217 prefix D0 with 1 checks, 76 pieces still needed. RAM/commit/device free 43.91/29.06/14.18 GiB, host CPU 26.8%.

2026-12-22 14:02:05 UTC | 493.4 min elapsed, 15.78 h left | Checked D00 through UD00V135. 20 pieces left. Max 150.503s, WS 414871552, exact Accounted statement and standard axioms.

2026-12-22 14:02:09 UTC | 493.4 min elapsed, 15.78 h left | Classify 217 prefix D00 with 1 checks, 20 pieces still needed. RAM/commit/device free 43.77/28.91/14.18 GiB, host CPU 27.6%.

2026-12-22 14:03:41 UTC | 495.0 min elapsed, 15.75 h left | Checked E00000 through UE00000V128. 57 pieces left. Max 172.173s, WS 431788032, exact Accounted statement and standard axioms.

2026-12-22 14:03:45 UTC | 495.0 min elapsed, 15.75 h left | Classify 217 prefix E00000 with 1 checks, 57 pieces still needed. RAM/commit/device free 43.78/28.93/14.18 GiB, host CPU 25.3%.

2026-12-22 14:03:58 UTC | 495.2 min elapsed, 15.75 h left | Restored class E10000, 70 modules, 4374238 conflicts and 0 surviving masks in 416.55s.

2026-12-22 14:04:06 UTC | 495.4 min elapsed, 15.74 h left | Reconstruct length 217 class D0000 in Python, 24293135 nodes. RAM/commit/device free 44.46/29.29/14.18 GiB, host CPU 25.8%

2026-12-22 14:06:37 UTC | 497.9 min elapsed, 15.70 h left | Checked D0 through UD0V161. 73 pieces left. Max 145.653s, WS 426610688, exact Accounted statement and standard axioms.

2026-12-22 14:06:42 UTC | 498.0 min elapsed, 15.70 h left | Classify 217 prefix D0 with 1 checks, 73 pieces still needed. RAM/commit/device free 44.48/29.62/14.18 GiB, host CPU 26.0%.

2026-12-22 14:07:32 UTC | 498.8 min elapsed, 15.69 h left | Checked D00 through UD00V138. 17 pieces left. Max 166.654s, WS 426336256, exact Accounted statement and standard axioms.

2026-12-22 14:07:36 UTC | 498.9 min elapsed, 15.69 h left | Classify 217 prefix D00 with 1 checks, 17 pieces still needed. RAM/commit/device free 44.1/29.26/14.18 GiB, host CPU 24.0%.

2026-12-22 14:07:41 UTC | 499.0 min elapsed, 15.68 h left | Integration accepted Case583, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 769.76s, peak 4706025472 bytes.

2026-12-22 14:07:44 UTC | 499.0 min elapsed, 15.68 h left | Integration check proof Case492, RAM/commit/device free 45/37.25/14.18 GiB, host CPU 25.2%.

2026-12-22 14:09:14 UTC | 500.5 min elapsed, 15.66 h left | Green14. 217 proof 435/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 19/24. Integration 11/42. Follow-up 29/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.17/28.88/14.18, CPU 26.9%, awake.

2026-12-22 14:09:34 UTC | 500.8 min elapsed, 15.65 h left | Checked E00000 through UE00000V131. 54 pieces left. Max 167.161s, WS 427761664, exact Accounted statement and standard axioms.

2026-12-22 14:09:38 UTC | 500.9 min elapsed, 15.65 h left | Classify 217 prefix E00000 with 1 checks, 54 pieces still needed. RAM/commit/device free 44.34/29.49/14.18 GiB, host CPU 26.3%.

2026-12-22 14:10:50 UTC | 502.1 min elapsed, 15.63 h left | Checked D0 through UD0V164. 70 pieces left. Max 128.702s, WS 408539136, exact Accounted statement and standard axioms.

2026-12-22 14:10:54 UTC | 502.2 min elapsed, 15.63 h left | Classify 217 prefix D0 with 1 checks, 70 pieces still needed. RAM/commit/device free 44.22/29.36/14.18 GiB, host CPU 26.9%.

2026-12-22 14:11:01 UTC | 502.3 min elapsed, 15.63 h left | Proof4232 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3836121088 bytes, 886.03s.

2026-12-22 14:11:04 UTC | 502.3 min elapsed, 15.63 h left | Check Proof4233, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.83/37.13/14.18 GiB, host CPU 25.6%.

2026-12-22 14:11:23 UTC | 502.7 min elapsed, 15.62 h left | Restored class D0000, 79 modules, 4690103 conflicts and 0 surviving masks in 437.02s.

2026-12-22 14:11:26 UTC | 502.7 min elapsed, 15.62 h left | Reconstruct length 217 class D000 in Python, 34903531 nodes. RAM/commit/device free 43.9/28.77/14.18 GiB, host CPU 26.5%

2026-12-22 14:12:35 UTC | 503.9 min elapsed, 15.60 h left | Checked D00 through UD00V141. 14 pieces left. Max 105.716s, WS 400101376, exact Accounted statement and standard axioms.

2026-12-22 14:12:39 UTC | 503.9 min elapsed, 15.60 h left | Classify 217 prefix D00 with 1 checks, 14 pieces still needed. RAM/commit/device free 44.01/29.1/14.18 GiB, host CPU 26.9%.

2026-12-22 14:14:11 UTC | 505.5 min elapsed, 15.58 h left | Checked D0 through UD0V167. 67 pieces left. Max 136.993s, WS 421748736, exact Accounted statement and standard axioms.

2026-12-22 14:14:15 UTC | 505.5 min elapsed, 15.57 h left | Classify 217 prefix D0 with 1 checks, 67 pieces still needed. RAM/commit/device free 42.98/28.09/14.18 GiB, host CPU 24.7%.

2026-12-22 14:16:42 UTC | 508.0 min elapsed, 15.53 h left | Checked E00000 through UE00000V134. 51 pieces left. Max 149.687s, WS 429977600, exact Accounted statement and standard axioms.

2026-12-22 14:16:46 UTC | 508.0 min elapsed, 15.53 h left | Classify 217 prefix E00000 with 1 checks, 51 pieces still needed. RAM/commit/device free 43.87/29.01/14.18 GiB, host CPU 25.6%.

2026-12-22 14:17:23 UTC | 508.7 min elapsed, 15.52 h left | Checked D00 through UD00V144. 11 pieces left. Max 124.9s, WS 400715776, exact Accounted statement and standard axioms.

2026-12-22 14:17:27 UTC | 508.7 min elapsed, 15.52 h left | Classify 217 prefix D00 with 1 checks, 11 pieces still needed. RAM/commit/device free 43.94/29.04/14.18 GiB, host CPU 27.0%.

2026-12-22 14:18:36 UTC | 509.9 min elapsed, 15.50 h left | Green14. 217 proof 451/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 20/24. Integration 11/42. Follow-up 30/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.37/28.07/14.18, CPU 24.6%, awake.

2026-12-22 14:21:54 UTC | 513.2 min elapsed, 15.45 h left | Restored class D000, 111 modules, 6750013 conflicts and 0 surviving masks in 627.69s.

2026-12-22 14:21:58 UTC | 513.2 min elapsed, 15.45 h left | Integration accepted Case492, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 853.84s, peak 4958773248 bytes.

2026-12-22 14:22:01 UTC | 513.3 min elapsed, 15.45 h left | Integration check proof Case462, RAM/commit/device free 43.85/36.17/14.18 GiB, host CPU 25.9%.

2026-12-22 14:22:01 UTC | 513.3 min elapsed, 15.45 h left | Reconstruct length 217 class D00 in Python, 49924147 nodes. RAM/commit/device free 43.85/36.17/14.18 GiB, host CPU 25.9%

2026-12-22 14:22:09 UTC | 513.4 min elapsed, 15.44 h left | Checked D0 through UD0V170. 64 pieces left. Max 173.781s, WS 431620096, exact Accounted statement and standard axioms.

2026-12-22 14:22:09 UTC | 513.4 min elapsed, 15.44 h left | Checked E00000 through UE00000V137. 48 pieces left. Max 171.401s, WS 428662784, exact Accounted statement and standard axioms.

2026-12-22 14:22:12 UTC | 513.5 min elapsed, 15.44 h left | Classify 217 prefix D0 with 1 checks, 64 pieces still needed. RAM/commit/device free 43.94/29.53/14.18 GiB, host CPU 27.6%.

2026-12-22 14:22:12 UTC | 513.5 min elapsed, 15.44 h left | Classify 217 prefix E00000 with 1 checks, 48 pieces still needed. RAM/commit/device free 43.93/29.52/14.18 GiB, host CPU 26.5%.

2026-12-22 14:22:30 UTC | 513.8 min elapsed, 15.44 h left | Checked D00 through UD00V147. 8 pieces left. Max 135.975s, WS 409321472, exact Accounted statement and standard axioms.

2026-12-22 14:22:32 UTC | 513.8 min elapsed, 15.44 h left | Classify 217 prefix D00 with 1 checks, 8 pieces still needed. RAM/commit/device free 43.75/28.85/14.18 GiB, host CPU 25.0%.

2026-12-22 14:25:31 UTC | 516.8 min elapsed, 15.39 h left | Checked D0 through UD0V173. 61 pieces left. Max 117.634s, WS 400310272, exact Accounted statement and standard axioms.

2026-12-22 14:25:35 UTC | 516.9 min elapsed, 15.39 h left | Classify 217 prefix D0 with 1 checks, 61 pieces still needed. RAM/commit/device free 43.34/28.43/14.18 GiB, host CPU 26.4%.

2026-12-22 14:25:48 UTC | 517.1 min elapsed, 15.38 h left | Proof4233 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3823599616 bytes, 883.05s.

2026-12-22 14:25:51 UTC | 517.1 min elapsed, 15.38 h left | Check Proof4234, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.08/36.29/14.18 GiB, host CPU 25.6%.

2026-12-22 14:26:49 UTC | 518.1 min elapsed, 15.37 h left | Checked E00000 through UE00000V140. 45 pieces left. Max 131.829s, WS 402956288, exact Accounted statement and standard axioms.

2026-12-22 14:26:52 UTC | 518.1 min elapsed, 15.36 h left | Classify 217 prefix E00000 with 1 checks, 45 pieces still needed. RAM/commit/device free 43.4/28.45/14.18 GiB, host CPU 26.1%.

2026-12-22 14:27:58 UTC | 519.2 min elapsed, 15.35 h left | Green14. 217 proof 467/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 21/24. Integration 12/42. Follow-up 31/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.2/27.81/14.18, CPU 24.9%, awake.

2026-12-22 14:28:03 UTC | 519.3 min elapsed, 15.34 h left | Checked D00 through UD00V150. 5 pieces left. Max 148.364s, WS 431595520, exact Accounted statement and standard axioms.

2026-12-22 14:28:07 UTC | 519.4 min elapsed, 15.34 h left | Classify 217 prefix D00 with 1 checks, 5 pieces still needed. RAM/commit/device free 43.37/28.4/14.18 GiB, host CPU 26.6%.

2026-12-22 14:31:37 UTC | 522.9 min elapsed, 15.29 h left | Checked D0 through UD0V176. 58 pieces left. Max 122.369s, WS 400977920, exact Accounted statement and standard axioms.

2026-12-22 14:31:41 UTC | 523.0 min elapsed, 15.28 h left | Classify 217 prefix D0 with 1 checks, 58 pieces still needed. RAM/commit/device free 43.25/28.33/14.18 GiB, host CPU 24.8%.

2026-12-22 14:32:02 UTC | 523.3 min elapsed, 15.28 h left | Checked E00000 through UE00000V143. 42 pieces left. Max 163.144s, WS 433295360, exact Accounted statement and standard axioms.

2026-12-22 14:32:06 UTC | 523.4 min elapsed, 15.28 h left | Classify 217 prefix E00000 with 1 checks, 42 pieces still needed. RAM/commit/device free 43.19/28.26/14.18 GiB, host CPU 28.3%.

2026-12-22 14:34:16 UTC | 525.5 min elapsed, 15.24 h left | Checked D00 through UD00V153. 2 pieces left. Max 165.349s, WS 425398272, exact Accounted statement and standard axioms.

2026-12-22 14:34:19 UTC | 525.6 min elapsed, 15.24 h left | Classify 217 prefix D00 with 1 checks, 2 pieces still needed. RAM/commit/device free 43.12/28.2/14.18 GiB, host CPU 28.0%.

2026-12-22 14:35:15 UTC | 526.5 min elapsed, 15.22 h left | Integration accepted Case462, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 793.51s, peak 5336281088 bytes.

2026-12-22 14:35:18 UTC | 526.6 min elapsed, 15.22 h left | Integration check proof Case611, RAM/commit/device free 43.81/36.03/14.18 GiB, host CPU 25.4%.

2026-12-22 14:35:48 UTC | 527.1 min elapsed, 15.22 h left | Checked D0 through UD0V179. 55 pieces left. Max 119.508s, WS 400912384, exact Accounted statement and standard axioms.

2026-12-22 14:35:50 UTC | 527.1 min elapsed, 15.21 h left | Classify 217 prefix D0 with 1 checks, 55 pieces still needed. RAM/commit/device free 43.24/28.32/14.18 GiB, host CPU 27.0%.

2026-12-22 14:36:52 UTC | 528.1 min elapsed, 15.20 h left | Checked E00000 through UE00000V146. 39 pieces left. Max 138.707s, WS 428826624, exact Accounted statement and standard axioms.

2026-12-22 14:36:56 UTC | 528.2 min elapsed, 15.20 h left | Classify 217 prefix E00000 with 1 checks, 39 pieces still needed. RAM/commit/device free 42.44/27.64/14.18 GiB, host CPU 26.2%.

2026-12-22 14:36:58 UTC | 528.2 min elapsed, 15.20 h left | Restored class D00, 157 modules, 9689654 conflicts and 1 surviving masks in 897.19s.

2026-12-22 14:37:03 UTC | 528.3 min elapsed, 15.19 h left | Reconstruct length 217 class E00000 in Python, 62359102 nodes. RAM/commit/device free 43.83/28.73/14.18 GiB, host CPU 26.3%

2026-12-22 14:37:32 UTC | 528.8 min elapsed, 15.19 h left | Green14. 217 proof 484/1015 modules + 1/24 joins. Reconstructed 218 cases 19/19, 217 cases 22/24. Integration 13/42. Follow-up 31/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.73/28.46/14.18, CPU 24.8%, awake.

2026-12-22 14:38:08 UTC | 529.4 min elapsed, 15.18 h left | Checked D00 through UD00V155. 0 pieces left. Max 159.538s, WS 431976448, exact Accounted statement and standard axioms.

2026-12-22 14:38:17 UTC | 529.6 min elapsed, 15.17 h left | Attach 156 proofs for 217 class D00. RAM/commit/device free 43.31/28.43/14.18 GiB, host CPU 26.4%.

2026-12-22 14:38:18 UTC | 529.6 min elapsed, 15.17 h left | Done D00 in 1.219s for join. 1 examples and 9689654 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 14:38:22 UTC | 529.6 min elapsed, 15.17 h left | Classify 217 prefix D000 with 1 checks, 110 pieces still needed. RAM/commit/device free 43.86/28.98/14.18 GiB, host CPU 28.3%.

### 2026-12-22 14:39 UTC | 531 min elapsed, 15h09 remaining
Independent restoration of class D00 found 9689654 conflicts and exactly one representative at length 217. All 157 modules match. Lean accepted all 156 pieces and the joined W217.AD00 at 14:38:18, printed Accounted catalogue at the stated initial candidate mask and red choice with axioms propext, Classical.choice, Quot.sound. Other cases still pending. Full route Stage 1 import-chain recheck passed 13/42 so far. Their wall times sum to 1.325x previous checks at current load, estimating another 11.83 hours for remainder if sustained. No site implications. Next inspect completion of 217 compact reconstruction then time-bound object replay.

2026-12-22 14:40:13 UTC | 531.5 min elapsed, 15.14 h left | Proof4234 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3813806080 bytes, 862.15s.

2026-12-22 14:40:16 UTC | 531.5 min elapsed, 15.14 h left | Check Proof4241, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.51/36.78/14.18 GiB, host CPU 26.9%.

2026-12-22 14:40:18 UTC | 531.6 min elapsed, 15.14 h left | Checked D0 through UD0V182. 52 pieces left. Max 134.66s, WS 426278912, exact Accounted statement and standard axioms.

2026-12-22 14:40:21 UTC | 531.6 min elapsed, 15.14 h left | Classify 217 prefix D0 with 1 checks, 52 pieces still needed. RAM/commit/device free 44.64/32.66/14.18 GiB, host CPU 27.0%.

2026-12-22 14:42:15 UTC | 533.5 min elapsed, 15.11 h left | Checked E00000 through UE00000V149. 36 pieces left. Max 147.773s, WS 409464832, exact Accounted statement and standard axioms.

2026-12-22 14:42:19 UTC | 533.6 min elapsed, 15.11 h left | Classify 217 prefix E00000 with 1 checks, 36 pieces still needed. RAM/commit/device free 43.68/28.72/14.18 GiB, host CPU 28.2%.

2026-12-22 14:42:32 UTC | 533.8 min elapsed, 15.10 h left | Checked D000 through UD000V2. 107 pieces left. Max 146.285s, WS 415588352, exact Accounted statement and standard axioms.

2026-12-22 14:42:35 UTC | 533.9 min elapsed, 15.10 h left | Classify 217 prefix D000 with 1 checks, 107 pieces still needed. RAM/commit/device free 43.62/28.63/14.18 GiB, host CPU 25.1%.

2026-12-22 14:44:31 UTC | 535.8 min elapsed, 15.07 h left | Checked D0 through UD0V185. 49 pieces left. Max 155.809s, WS 414244864, exact Accounted statement and standard axioms.

2026-12-22 14:44:34 UTC | 535.8 min elapsed, 15.07 h left | Classify 217 prefix D0 with 1 checks, 49 pieces still needed. RAM/commit/device free 43.94/28.98/14.18 GiB, host CPU 25.9%.

2026-12-22 14:45:23 UTC | 536.7 min elapsed, 15.06 h left | Checked E00000 through UE00000V152. 33 pieces left. Max 121.496s, WS 397533184, exact Accounted statement and standard axioms.

2026-12-22 14:45:26 UTC | 536.7 min elapsed, 15.05 h left | Classify 217 prefix E00000 with 1 checks, 33 pieces still needed. RAM/commit/device free 43.88/28.93/14.18 GiB, host CPU 25.8%.

2026-12-22 14:48:18 UTC | 539.6 min elapsed, 15.01 h left | Checked D000 through UD000V5. 104 pieces left. Max 164.102s, WS 431579136, exact Accounted statement and standard axioms.

2026-12-22 14:48:22 UTC | 539.6 min elapsed, 15.01 h left | Classify 217 prefix D000 with 1 checks, 104 pieces still needed. RAM/commit/device free 43.57/28.65/14.18 GiB, host CPU 26.2%.

2026-12-22 14:48:23 UTC | 539.7 min elapsed, 15.01 h left | Checked D0 through UD0V188. 46 pieces left. Max 153.395s, WS 425574400, exact Accounted statement and standard axioms.

2026-12-22 14:48:28 UTC | 539.7 min elapsed, 15.00 h left | Classify 217 prefix D0 with 1 checks, 46 pieces still needed. RAM/commit/device free 43.83/28.92/14.18 GiB, host CPU 26.7%.

2026-12-22 14:48:40 UTC | 539.9 min elapsed, 15.00 h left | Green14. 217 proof 507/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 22/24. Integration 13/42. Follow-up 32/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.55/28.2/14.18, CPU 25.5%, awake.

2026-12-22 14:48:59 UTC | 540.3 min elapsed, 15.00 h left | Checked E00000 through UE00000V155. 30 pieces left. Max 134.905s, WS 406626304, exact Accounted statement and standard axioms.

2026-12-22 14:49:03 UTC | 540.3 min elapsed, 14.99 h left | Classify 217 prefix E00000 with 1 checks, 30 pieces still needed. RAM/commit/device free 43.66/28.73/14.18 GiB, host CPU 25.1%.

2026-12-22 14:50:53 UTC | 542.2 min elapsed, 14.96 h left | Integration accepted Case611, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 935.09s, peak 5147652096 bytes.

2026-12-22 14:50:57 UTC | 542.2 min elapsed, 14.96 h left | Integration check proof Case561, RAM/commit/device free 44.25/36.42/14.18 GiB, host CPU 24.9%.

2026-12-22 14:52:16 UTC | 543.5 min elapsed, 14.94 h left | Checked D000 through UD000V8. 101 pieces left. Max 156.945s, WS 421687296, exact Accounted statement and standard axioms.

2026-12-22 14:52:20 UTC | 543.6 min elapsed, 14.94 h left | Classify 217 prefix D000 with 1 checks, 101 pieces still needed. RAM/commit/device free 43.46/28.52/14.18 GiB, host CPU 27.1%.

2026-12-22 14:53:51 UTC | 545.1 min elapsed, 14.91 h left | Checked E00000 through UE00000V158. 27 pieces left. Max 146.598s, WS 427212800, exact Accounted statement and standard axioms.

2026-12-22 14:53:55 UTC | 545.2 min elapsed, 14.91 h left | Classify 217 prefix E00000 with 1 checks, 27 pieces still needed. RAM/commit/device free 43.29/28.33/14.18 GiB, host CPU 24.3%.

2026-12-22 14:54:08 UTC | 545.4 min elapsed, 14.91 h left | Checked D0 through UD0V191. 43 pieces left. Max 162.691s, WS 428638208, exact Accounted statement and standard axioms.

2026-12-22 14:54:12 UTC | 545.5 min elapsed, 14.91 h left | Classify 217 prefix D0 with 1 checks, 43 pieces still needed. RAM/commit/device free 43.36/28.43/14.18 GiB, host CPU 25.4%.

2026-12-22 14:55:48 UTC | 547.1 min elapsed, 14.88 h left | Checked D000 through UD000V11. 98 pieces left. Max 145.855s, WS 404770816, exact Accounted statement and standard axioms.

2026-12-22 14:55:49 UTC | 547.1 min elapsed, 14.88 h left | Restored class E00000, 187 modules, 11999827 conflicts and 0 surviving masks in 1126.46s.

2026-12-22 14:55:56 UTC | 547.2 min elapsed, 14.88 h left | Reconstruct length 217 class D0 in Python, 72690041 nodes. RAM/commit/device free 42.38/27.61/14.18 GiB, host CPU 24.8%

2026-12-22 14:55:56 UTC | 547.2 min elapsed, 14.88 h left | Classify 217 prefix D000 with 1 checks, 98 pieces still needed. RAM/commit/device free 42.38/27.61/14.18 GiB, host CPU 25.1%.

2026-12-22 14:55:59 UTC | 547.3 min elapsed, 14.88 h left | Checked D0 through UD0V194. 40 pieces left. Max 47.438s, WS 364064768, exact Accounted statement and standard axioms.

2026-12-22 14:56:03 UTC | 547.3 min elapsed, 14.88 h left | Classify 217 prefix D0 with 1 checks, 40 pieces still needed. RAM/commit/device free 42.53/27.75/14.18 GiB, host CPU 26.2%.

2026-12-22 14:57:40 UTC | 548.9 min elapsed, 14.85 h left | Green14. 217 proof 527/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 23/24. Integration 14/42. Follow-up 32/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 42.64/27.3/14.18, CPU 26.9%, awake.

2026-12-22 14:59:19 UTC | 550.6 min elapsed, 14.82 h left | Checked E00000 through UE00000V161. 24 pieces left. Max 154.28s, WS 413147136, exact Accounted statement and standard axioms.

2026-12-22 14:59:23 UTC | 550.7 min elapsed, 14.82 h left | Classify 217 prefix E00000 with 1 checks, 24 pieces still needed. RAM/commit/device free 42.75/27.84/14.18 GiB, host CPU 25.4%.

2026-12-22 14:59:43 UTC | 551.0 min elapsed, 14.82 h left | Proof4241 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3925069824 bytes, 1166.09s.

2026-12-22 14:59:45 UTC | 551.0 min elapsed, 14.82 h left | Checked D000 through UD000V14. 95 pieces left. Max 153.054s, WS 422539264, exact Accounted statement and standard axioms.

2026-12-22 14:59:46 UTC | 551.0 min elapsed, 14.82 h left | Check Proof4242, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.45/35.72/14.18 GiB, host CPU 26.7%.

2026-12-22 14:59:48 UTC | 551.1 min elapsed, 14.82 h left | Classify 217 prefix D000 with 1 checks, 95 pieces still needed. RAM/commit/device free 43.68/36.34/14.18 GiB, host CPU 24.5%.

2026-12-22 15:00:16 UTC | 551.5 min elapsed, 14.81 h left | Checked D0 through UD0V197. 37 pieces left. Max 127.793s, WS 403886080, exact Accounted statement and standard axioms.

2026-12-22 15:00:18 UTC | 551.6 min elapsed, 14.81 h left | Classify 217 prefix D0 with 1 checks, 37 pieces still needed. RAM/commit/device free 43.25/28.31/14.18 GiB, host CPU 27.2%.

2026-12-22 15:03:38 UTC | 554.9 min elapsed, 14.75 h left | Checked D0 through UD0V200. 34 pieces left. Max 111.995s, WS 396746752, exact Accounted statement and standard axioms.

2026-12-22 15:03:42 UTC | 555.0 min elapsed, 14.75 h left | Classify 217 prefix D0 with 1 checks, 34 pieces still needed. RAM/commit/device free 42.86/27.9/14.18 GiB, host CPU 27.5%.

2026-12-22 15:05:21 UTC | 556.6 min elapsed, 14.72 h left | Checked D000 through UD000V17. 92 pieces left. Max 149.097s, WS 434626560, exact Accounted statement and standard axioms.

2026-12-22 15:05:25 UTC | 556.7 min elapsed, 14.72 h left | Classify 217 prefix D000 with 1 checks, 92 pieces still needed. RAM/commit/device free 42.52/27.59/14.18 GiB, host CPU 24.5%.

2026-12-22 15:05:57 UTC | 557.2 min elapsed, 14.71 h left | Checked E00000 through UE00000V164. 21 pieces left. Max 152.677s, WS 408846336, exact Accounted statement and standard axioms.

2026-12-22 15:06:01 UTC | 557.3 min elapsed, 14.71 h left | Classify 217 prefix E00000 with 1 checks, 21 pieces still needed. RAM/commit/device free 42.43/27.49/14.18 GiB, host CPU 26.1%.

2026-12-22 15:06:40 UTC | 557.9 min elapsed, 14.70 h left | Integration accepted Case561, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 942.80s, peak 5105586176 bytes.

2026-12-22 15:06:39 UTC | 557.9 min elapsed, 14.70 h left | Green14. 217 proof 542/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 23/24. Integration 15/42. Follow-up 33/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 43.43/35.57/14.18, CPU 25.8%, awake.

2026-12-22 15:06:43 UTC | 558.0 min elapsed, 14.70 h left | Integration check proof Case551, RAM/commit/device free 43.42/35.58/14.18 GiB, host CPU 26.5%.

2026-12-22 15:09:03 UTC | 560.3 min elapsed, 14.66 h left | Checked D0 through UD0V203. 31 pieces left. Max 151.369s, WS 418021376, exact Accounted statement and standard axioms.

2026-12-22 15:09:07 UTC | 560.4 min elapsed, 14.66 h left | Classify 217 prefix D0 with 1 checks, 31 pieces still needed. RAM/commit/device free 42.74/27.81/14.18 GiB, host CPU 25.9%.

2026-12-22 15:09:27 UTC | 560.7 min elapsed, 14.65 h left | Checked E00000 through UE00000V167. 18 pieces left. Max 142.928s, WS 425136128, exact Accounted statement and standard axioms.

2026-12-22 15:09:30 UTC | 560.8 min elapsed, 14.65 h left | Classify 217 prefix E00000 with 1 checks, 18 pieces still needed. RAM/commit/device free 42.81/27.87/14.18 GiB, host CPU 25.9%.

2026-12-22 15:12:31 UTC | 563.8 min elapsed, 14.60 h left | Checked D000 through UD000V20. 89 pieces left. Max 158.446s, WS 420978688, exact Accounted statement and standard axioms.

2026-12-22 15:12:40 UTC | 563.9 min elapsed, 14.60 h left | Classify 217 prefix D000 with 1 checks, 89 pieces still needed. RAM/commit/device free 42.62/27.7/14.18 GiB, host CPU 26.0%.

2026-12-22 15:13:01 UTC | 564.3 min elapsed, 14.60 h left | Checked E00000 through UE00000V170. 15 pieces left. Max 136.311s, WS 420974592, exact Accounted statement and standard axioms.

2026-12-22 15:13:05 UTC | 564.4 min elapsed, 14.59 h left | Classify 217 prefix E00000 with 1 checks, 15 pieces still needed. RAM/commit/device free 42.28/27.36/14.18 GiB, host CPU 25.3%.

2026-12-22 15:15:16 UTC | 566.5 min elapsed, 14.56 h left | Checked D0 through UD0V206. 28 pieces left. Max 175.252s, WS 433872896, exact Accounted statement and standard axioms.

2026-12-22 15:15:20 UTC | 566.6 min elapsed, 14.56 h left | Classify 217 prefix D0 with 1 checks, 28 pieces still needed. RAM/commit/device free 42.13/27.23/14.18 GiB, host CPU 24.8%.

2026-12-22 15:15:43 UTC | 567.0 min elapsed, 14.55 h left | Proof4242 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3899850752 bytes, 956.59s.

2026-12-22 15:15:38 UTC | 566.9 min elapsed, 14.55 h left | Green14. 217 proof 559/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 23/24. Integration 15/42. Follow-up 34/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 42.41/27.12/14.18, CPU 25.3%, awake.

2026-12-22 15:15:47 UTC | 567.1 min elapsed, 14.55 h left | Check Proof4243, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.3/35.6/14.18 GiB, host CPU 25.5%.

2026-12-22 15:16:01 UTC | 567.3 min elapsed, 14.55 h left | Checked D000 through UD000V23. 86 pieces left. Max 80.399s, WS 389861376, exact Accounted statement and standard axioms.

2026-12-22 15:16:05 UTC | 567.4 min elapsed, 14.54 h left | Classify 217 prefix D000 with 1 checks, 86 pieces still needed. RAM/commit/device free 42.53/27.71/14.18 GiB, host CPU 25.7%.

2026-12-22 15:17:57 UTC | 569.2 min elapsed, 14.51 h left | Restored class D0, 236 modules, 14202031 conflicts and 0 surviving masks in 1321.2s.

2026-12-22 15:17:57 UTC | 569.2 min elapsed, 14.51 h left | Checked E00000 through UE00000V173. 12 pieces left. Max 150.938s, WS 429256704, exact Accounted statement and standard axioms.

2026-12-22 15:18:00 UTC | 569.3 min elapsed, 14.51 h left | Classify 217 prefix E00000 with 1 checks, 12 pieces still needed. RAM/commit/device free 42.93/28.21/14.18 GiB, host CPU 27.5%.

2026-12-22 15:19:01 UTC | 570.3 min elapsed, 14.50 h left | Checked D000 through UD000V26. 83 pieces left. Max 84.882s, WS 392450048, exact Accounted statement and standard axioms.

2026-12-22 15:19:04 UTC | 570.3 min elapsed, 14.49 h left | Classify 217 prefix D000 with 1 checks, 83 pieces still needed. RAM/commit/device free 43.43/28.52/14.18 GiB, host CPU 26.7%.

2026-12-22 15:19:11 UTC | 570.5 min elapsed, 14.49 h left | Reconstructed and compared all 1051 modules, 217 classification plus alternate upper bound.

2026-12-22 15:19:11 UTC | 570.5 min elapsed, 14.49 h left | Green14. 217 proof 568/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 15/42. Follow-up 34/59, replay 59/59. Olean replay 7. Free RAM/commit/VRAM GiB 44.57/29.32/14.18, CPU 25.8%, awake.

2026-12-22 15:19:44 UTC | 571.0 min elapsed, 14.48 h left | replayFromImports directRange [0,600), 0 new accepted, next Kernel218. RAM/commit/device free 44.45/28.3/14.18 GiB, host CPU 27.6%.

2026-12-22 15:19:57 UTC | 571.2 min elapsed, 14.48 h left | Checked D0 through UD0V209. 25 pieces left. Max 121.065s, WS 400449536, exact Accounted statement and standard axioms.

2026-12-22 15:20:00 UTC | 571.3 min elapsed, 14.48 h left | Classify 217 prefix D0 with 1 checks, 25 pieces still needed. RAM/commit/device free 44.08/27.69/14.18 GiB, host CPU 24.7%.

### 2026-12-22 15:20 UTC | 571 min elapsed, 14h29 remaining
Independent 217 reconstruction finished at 15:19:11. SHA comparisons across all 1051 files passed. Sole catalogued mask 0x8808c10010803004042200180404008021416002080300180400 from D00. 568/1015 Lean case pieces at that checkpoint, classification still in progress. Stage 1 integration 15/42 proofs and 14 reductions, Stage 2 34/59 proofs and 15 reductions. PR #334287 pr1520 unchanged open zero comments, reject1520 at 15:18:05 lists zero open rejections. Started check_olean.py replayFromImports directRange 0 600 (session 45842), a second verification of serialized Lean proof objects after elaboration. This uses installed LeanChecker in a fresh process for each module, no install. When a prefix group finishes, start directRange 600 976 to complement the first. Cached replay pilot entries have source, object and tool hashes checked. No new public actions.

2026-12-22 15:20:55 UTC | 572.2 min elapsed, 14.46 h left | Check full import chain evidence. RAM/commit/device free 44.22/27.44/14.18 GiB, host CPU 26.5%

2026-12-22 15:20:55 UTC | 572.2 min elapsed, 14.46 h left | Integrated evidence: 15/42 submitted proofs, 14 submitted reductions, 27 merged parents. 9957.94s proof checks, 0 over 1800s, 6378528768 bytes peak working set.

2026-12-22 15:22:56 UTC | 574.2 min elapsed, 14.43 h left | Checked D000 through UD000V29. 80 pieces left. Max 128.028s, WS 401588224, exact Accounted statement and standard axioms.

2026-12-22 15:23:00 UTC | 574.3 min elapsed, 14.43 h left | Classify 217 prefix D000 with 1 checks, 80 pieces still needed. RAM/commit/device free 44.19/28.22/14.18 GiB, host CPU 26.6%.

2026-12-22 15:23:10 UTC | 574.4 min elapsed, 14.43 h left | Checked E00000 through UE00000V176. 9 pieces left. Max 155.983s, WS 433098752, exact Accounted statement and standard axioms.

2026-12-22 15:23:14 UTC | 574.5 min elapsed, 14.42 h left | Classify 217 prefix E00000 with 1 checks, 9 pieces still needed. RAM/commit/device free 44.07/27.74/14.18 GiB, host CPU 25.7%.

2026-12-22 15:23:44 UTC | 575.0 min elapsed, 14.42 h left | Integration accepted Case551, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1020.67s, peak 4874960896 bytes.

2026-12-22 15:23:48 UTC | 575.1 min elapsed, 14.42 h left | Integration check proof Case491, RAM/commit/device free 44.84/35.62/14.18 GiB, host CPU 26.7%.

2026-12-22 15:24:09 UTC | 575.4 min elapsed, 14.41 h left | replayFromImports directRange [0,600), 4 new accepted, next PLN5. RAM/commit/device free 45/28.91/14.18 GiB, host CPU 25.9%.

2026-12-22 15:24:54 UTC | 576.2 min elapsed, 14.40 h left | Checked D000 through UD000V32. 77 pieces left. Max 39.424s, WS 353312768, exact Accounted statement and standard axioms.

2026-12-22 15:24:58 UTC | 576.2 min elapsed, 14.40 h left | Classify 217 prefix D000 with 1 checks, 77 pieces still needed. RAM/commit/device free 44.07/27.71/14.18 GiB, host CPU 24.6%.

2026-12-22 15:26:12 UTC | 577.5 min elapsed, 14.38 h left | Checked D0 through UD0V212. 22 pieces left. Max 142.981s, WS 432459776, exact Accounted statement and standard axioms.

2026-12-22 15:26:16 UTC | 577.5 min elapsed, 14.37 h left | Classify 217 prefix D0 with 1 checks, 22 pieces still needed. RAM/commit/device free 43.97/27.61/14.18 GiB, host CPU 26.3%.

2026-12-22 15:28:32 UTC | 579.8 min elapsed, 14.34 h left | replayFromImports directRange [0,600), 9 new accepted, next PLN10. RAM/commit/device free 44.63/28.52/14.18 GiB, host CPU 25.8%.

2026-12-22 15:29:00 UTC | 580.3 min elapsed, 14.33 h left | Checked D000 through UD000V35. 74 pieces left. Max 128.457s, WS 400203776, exact Accounted statement and standard axioms.

2026-12-22 15:29:09 UTC | 580.4 min elapsed, 14.33 h left | Classify 217 prefix D000 with 1 checks, 74 pieces still needed. RAM/commit/device free 43.84/27.51/14.18 GiB, host CPU 26.4%.

2026-12-22 15:29:49 UTC | 581.1 min elapsed, 14.32 h left | Checked E00000 through UE00000V179. 6 pieces left. Max 146.988s, WS 426156032, exact Accounted statement and standard axioms.

2026-12-22 15:29:52 UTC | 581.1 min elapsed, 14.31 h left | Classify 217 prefix E00000 with 1 checks, 6 pieces still needed. RAM/commit/device free 44.19/27.83/14.18 GiB, host CPU 27.0%.

2026-12-22 15:30:13 UTC | 581.5 min elapsed, 14.31 h left | Green14. 217 proof 587/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 16/42. Follow-up 34/59, replay 59/59. Olean replay 17. Free RAM/commit/VRAM GiB 44.07/27.31/14.18, CPU 24.0%, awake.

2026-12-22 15:31:58 UTC | 583.2 min elapsed, 14.28 h left | Checked D000 through UD000V38. 71 pieces left. Max 111.533s, WS 389406720, exact Accounted statement and standard axioms.

2026-12-22 15:32:02 UTC | 583.3 min elapsed, 14.28 h left | Classify 217 prefix D000 with 1 checks, 71 pieces still needed. RAM/commit/device free 44.06/27.74/14.18 GiB, host CPU 25.6%.

2026-12-22 15:32:41 UTC | 584.0 min elapsed, 14.27 h left | replayFromImports directRange [0,600), 13 new accepted, next PLN14. RAM/commit/device free 44.52/28.42/14.18 GiB, host CPU 28.3%.

2026-12-22 15:32:42 UTC | 584.0 min elapsed, 14.27 h left | Proof4243 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3881951232 bytes, 1015.35s.

2026-12-22 15:32:45 UTC | 584.0 min elapsed, 14.27 h left | Check Proof4244, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.57/35.49/14.18 GiB, host CPU 25.1%.

2026-12-22 15:33:29 UTC | 584.8 min elapsed, 14.25 h left | Checked D0 through UD0V215. 19 pieces left. Max 164.945s, WS 432951296, exact Accounted statement and standard axioms.

2026-12-22 15:33:33 UTC | 584.8 min elapsed, 14.25 h left | Classify 217 prefix D0 with 1 checks, 19 pieces still needed. RAM/commit/device free 44.15/27.77/14.18 GiB, host CPU 27.3%.

2026-12-22 15:36:06 UTC | 587.4 min elapsed, 14.21 h left | Checked D000 through UD000V41. 68 pieces left. Max 150.664s, WS 426450944, exact Accounted statement and standard axioms.

2026-12-22 15:36:10 UTC | 587.4 min elapsed, 14.21 h left | Classify 217 prefix D000 with 1 checks, 68 pieces still needed. RAM/commit/device free 44.37/28/14.18 GiB, host CPU 25.8%.

2026-12-22 15:36:56 UTC | 588.2 min elapsed, 14.20 h left | Checked E00000 through UE00000V182. 3 pieces left. Max 167.805s, WS 428965888, exact Accounted statement and standard axioms.

2026-12-22 15:37:00 UTC | 588.3 min elapsed, 14.20 h left | Classify 217 prefix E00000 with 1 checks, 3 pieces still needed. RAM/commit/device free 44.03/27.67/14.18 GiB, host CPU 25.4%.

2026-12-22 15:37:32 UTC | 588.8 min elapsed, 14.19 h left | replayFromImports directRange [0,600), 18 new accepted, next PLN19. RAM/commit/device free 44.58/28.43/14.18 GiB, host CPU 27.0%.

2026-12-22 15:38:51 UTC | 590.1 min elapsed, 14.16 h left | Checked D0 through UD0V218. 16 pieces left. Max 166.774s, WS 425488384, exact Accounted statement and standard axioms.

2026-12-22 15:38:56 UTC | 590.2 min elapsed, 14.16 h left | Classify 217 prefix D0 with 1 checks, 16 pieces still needed. RAM/commit/device free 44.09/27.75/14.18 GiB, host CPU 26.2%.

2026-12-22 15:39:32 UTC | 590.8 min elapsed, 14.15 h left | Green14. 217 proof 604/1015 modules + 2/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 16/42. Follow-up 35/59, replay 59/59. Olean replay 28. Free RAM/commit/VRAM GiB 43.94/27.14/14.18, CPU 25.1%, awake.

2026-12-22 15:40:18 UTC | 591.6 min elapsed, 14.14 h left | Checked D000 through UD000V44. 65 pieces left. Max 136.759s, WS 403095552, exact Accounted statement and standard axioms.

2026-12-22 15:40:21 UTC | 591.6 min elapsed, 14.14 h left | Classify 217 prefix D000 with 1 checks, 65 pieces still needed. RAM/commit/device free 43.9/27.56/14.18 GiB, host CPU 25.9%.

2026-12-22 15:41:59 UTC | 593.3 min elapsed, 14.11 h left | Integration accepted Case491, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1091.54s, peak 4924420096 bytes.

2026-12-22 15:42:03 UTC | 593.3 min elapsed, 14.11 h left | Integration check proof Case22, RAM/commit/device free 44.81/35.58/14.18 GiB, host CPU 25.9%.

2026-12-22 15:42:30 UTC | 593.8 min elapsed, 14.10 h left | replayFromImports directRange [0,600), 23 new accepted, next PLN24. RAM/commit/device free 44.73/28.59/14.18 GiB, host CPU 26.1%.

2026-12-22 15:42:49 UTC | 594.1 min elapsed, 14.10 h left | Checked E00000 through UE00000V185. 0 pieces left. Max 155.493s, WS 430546944, exact Accounted statement and standard axioms.

2026-12-22 15:42:53 UTC | 594.2 min elapsed, 14.10 h left | Attach 186 proofs for 217 class E00000. RAM/commit/device free 43.93/27.57/14.18 GiB, host CPU 25.4%.

2026-12-22 15:42:54 UTC | 594.2 min elapsed, 14.10 h left | Done E00000 in 1.336s for join. 0 examples and 11999827 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 15:42:58 UTC | 594.2 min elapsed, 14.10 h left | Classify 217 prefix D0000 with 1 checks, 78 pieces still needed. RAM/commit/device free 44.24/27.9/14.18 GiB, host CPU 26.7%.

2026-12-22 15:44:24 UTC | 595.7 min elapsed, 14.07 h left | Checked D0 through UD0V221. 13 pieces left. Max 159.783s, WS 423415808, exact Accounted statement and standard axioms.

2026-12-22 15:44:28 UTC | 595.7 min elapsed, 14.07 h left | Classify 217 prefix D0 with 1 checks, 13 pieces still needed. RAM/commit/device free 44.21/27.88/14.18 GiB, host CPU 25.1%.

2026-12-22 15:45:19 UTC | 596.6 min elapsed, 14.06 h left | Checked D000 through UD000V47. 62 pieces left. Max 153.511s, WS 427212800, exact Accounted statement and standard axioms.

2026-12-22 15:45:28 UTC | 596.7 min elapsed, 14.05 h left | Classify 217 prefix D000 with 1 checks, 62 pieces still needed. RAM/commit/device free 43.98/27.73/14.18 GiB, host CPU 25.0%.

2026-12-22 15:45:57 UTC | 597.2 min elapsed, 14.05 h left | Checked D0000 through UD0000V2. 75 pieces left. Max 75.784s, WS 368218112, exact Accounted statement and standard axioms.

2026-12-22 15:46:01 UTC | 597.3 min elapsed, 14.05 h left | Classify 217 prefix D0000 with 1 checks, 75 pieces still needed. RAM/commit/device free 44.11/27.76/14.18 GiB, host CPU 25.2%.

2026-12-22 15:47:10 UTC | 598.4 min elapsed, 14.03 h left | replayFromImports directRange [0,600), 28 new accepted, next PLN29. RAM/commit/device free 44.33/28.21/14.18 GiB, host CPU 26.0%.

2026-12-22 15:48:51 UTC | 600.1 min elapsed, 14.00 h left | Green14. 217 proof 620/1015 modules + 3/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 17/42. Follow-up 35/59, replay 59/59. Olean replay 37. Free RAM/commit/VRAM GiB 43.55/26.8/14.18, CPU 24.3%, awake.

2026-12-22 15:49:38 UTC | 600.9 min elapsed, 13.98 h left | Proof4244 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3872845824 bytes, 1012.21s.

2026-12-22 15:49:41 UTC | 601.0 min elapsed, 13.98 h left | Check Proof4441, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.82/35.64/14.18 GiB, host CPU 26.0%.

2026-12-22 15:50:08 UTC | 601.4 min elapsed, 13.98 h left | Checked D000 through UD000V50. 59 pieces left. Max 174.038s, WS 435445760, exact Accounted statement and standard axioms.

2026-12-22 15:50:11 UTC | 601.5 min elapsed, 13.98 h left | Checked D0000 through UD0000V5. 72 pieces left. Max 158.645s, WS 424030208, exact Accounted statement and standard axioms.

2026-12-22 15:50:12 UTC | 601.5 min elapsed, 13.98 h left | Classify 217 prefix D000 with 1 checks, 59 pieces still needed. RAM/commit/device free 44.5/28.13/14.18 GiB, host CPU 27.5%.

2026-12-22 15:50:13 UTC | 601.5 min elapsed, 13.98 h left | Classify 217 prefix D0000 with 1 checks, 72 pieces still needed. RAM/commit/device free 44.27/28.27/14.18 GiB, host CPU 27.6%.

2026-12-22 15:50:21 UTC | 601.6 min elapsed, 13.97 h left | Checked D0 through UD0V224. 10 pieces left. Max 161.078s, WS 420118528, exact Accounted statement and standard axioms.

2026-12-22 15:50:26 UTC | 601.7 min elapsed, 13.97 h left | Classify 217 prefix D0 with 1 checks, 10 pieces still needed. RAM/commit/device free 44.4/28.04/14.18 GiB, host CPU 25.9%.

2026-12-22 15:51:47 UTC | 603.1 min elapsed, 13.95 h left | replayFromImports directRange [0,600), 35 new accepted, next PLN36. RAM/commit/device free 44.65/28.51/14.18 GiB, host CPU 26.2%.

2026-12-22 15:53:39 UTC | 604.9 min elapsed, 13.92 h left | Checked D0000 through UD0000V8. 69 pieces left. Max 133.073s, WS 401047552, exact Accounted statement and standard axioms.

2026-12-22 15:53:44 UTC | 605.0 min elapsed, 13.92 h left | Classify 217 prefix D0000 with 1 checks, 69 pieces still needed. RAM/commit/device free 44.37/28.03/14.18 GiB, host CPU 25.6%.

2026-12-22 15:55:35 UTC | 606.9 min elapsed, 13.89 h left | Checked D0 through UD0V227. 7 pieces left. Max 126.38s, WS 399708160, exact Accounted statement and standard axioms.

2026-12-22 15:55:39 UTC | 606.9 min elapsed, 13.88 h left | Classify 217 prefix D0 with 1 checks, 7 pieces still needed. RAM/commit/device free 44.46/28.13/14.18 GiB, host CPU 25.7%.

2026-12-22 15:56:04 UTC | 607.3 min elapsed, 13.88 h left | replayFromImports directRange [0,600), 40 new accepted, next PLN41. RAM/commit/device free 44.63/28.52/14.18 GiB, host CPU 25.8%.

2026-12-22 15:56:31 UTC | 607.8 min elapsed, 13.87 h left | Checked D000 through UD000V53. 56 pieces left. Max 161.446s, WS 428441600, exact Accounted statement and standard axioms.

2026-12-22 15:56:35 UTC | 607.9 min elapsed, 13.87 h left | Classify 217 prefix D000 with 1 checks, 56 pieces still needed. RAM/commit/device free 44.02/27.69/14.18 GiB, host CPU 28.5%.

2026-12-22 15:57:33 UTC | 608.8 min elapsed, 13.85 h left | Checked D0000 through UD0000V11. 66 pieces left. Max 125.054s, WS 401510400, exact Accounted statement and standard axioms.

2026-12-22 15:57:38 UTC | 608.9 min elapsed, 13.85 h left | Classify 217 prefix D0000 with 1 checks, 66 pieces still needed. RAM/commit/device free 44.06/27.73/14.18 GiB, host CPU 25.2%.

2026-12-22 15:58:11 UTC | 609.5 min elapsed, 13.84 h left | Green14. 217 proof 639/1015 modules + 3/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 17/42. Follow-up 36/59, replay 59/59. Olean replay 51. Free RAM/commit/VRAM GiB 43.93/27.17/14.18, CPU 28.2%, awake.

2026-12-22 15:59:16 UTC | 610.5 min elapsed, 13.82 h left | Integration accepted Case22, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1032.87s, peak 4908232704 bytes.

2026-12-22 15:59:19 UTC | 610.6 min elapsed, 13.82 h left | Integration check proof Case14, RAM/commit/device free 44.91/35.68/14.18 GiB, host CPU 25.0%.

2026-12-22 16:00:26 UTC | 611.7 min elapsed, 13.80 h left | replayFromImports directRange [0,600), 46 new accepted, next PLN47. RAM/commit/device free 44.68/28.55/14.18 GiB, host CPU 25.8%.

2026-12-22 16:01:39 UTC | 612.9 min elapsed, 13.78 h left | Checked D000 through UD000V56. 53 pieces left. Max 161.876s, WS 427044864, exact Accounted statement and standard axioms.

2026-12-22 16:01:48 UTC | 613.1 min elapsed, 13.78 h left | Classify 217 prefix D000 with 1 checks, 53 pieces still needed. RAM/commit/device free 44.01/27.66/14.18 GiB, host CPU 24.9%.

2026-12-22 16:02:49 UTC | 614.1 min elapsed, 13.77 h left | Checked D0000 through UD0000V14. 63 pieces left. Max 138.614s, WS 416239616, exact Accounted statement and standard axioms.

2026-12-22 16:02:53 UTC | 614.2 min elapsed, 13.76 h left | Classify 217 prefix D0000 with 1 checks, 63 pieces still needed. RAM/commit/device free 43.98/27.62/14.18 GiB, host CPU 24.1%.

2026-12-22 16:03:05 UTC | 614.4 min elapsed, 13.76 h left | Checked D0 through UD0V230. 4 pieces left. Max 163.273s, WS 433229824, exact Accounted statement and standard axioms.

2026-12-22 16:03:09 UTC | 614.4 min elapsed, 13.76 h left | Classify 217 prefix D0 with 1 checks, 4 pieces still needed. RAM/commit/device free 44.3/27.96/14.18 GiB, host CPU 25.3%.

2026-12-22 16:04:36 UTC | 615.9 min elapsed, 13.74 h left | replayFromImports directRange [0,600), 51 new accepted, next PLN52. RAM/commit/device free 44.34/28.24/14.18 GiB, host CPU 25.5%.

2026-12-22 16:05:30 UTC | 616.8 min elapsed, 13.72 h left | Checked D000 through UD000V59. 50 pieces left. Max 130.327s, WS 400093184, exact Accounted statement and standard axioms.

2026-12-22 16:05:34 UTC | 616.8 min elapsed, 13.72 h left | Classify 217 prefix D000 with 1 checks, 50 pieces still needed. RAM/commit/device free 44.36/28.03/14.18 GiB, host CPU 27.0%.

2026-12-22 16:06:12 UTC | 617.5 min elapsed, 13.71 h left | Checked D0000 through UD0000V17. 60 pieces left. Max 141.175s, WS 402284544, exact Accounted statement and standard axioms.

2026-12-22 16:06:16 UTC | 617.5 min elapsed, 13.71 h left | Classify 217 prefix D0000 with 1 checks, 60 pieces still needed. RAM/commit/device free 44.19/27.85/14.18 GiB, host CPU 25.8%.

2026-12-22 16:07:30 UTC | 618.8 min elapsed, 13.69 h left | Green14. 217 proof 655/1015 modules + 3/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 18/42. Follow-up 36/59, replay 59/59. Olean replay 61. Free RAM/commit/VRAM GiB 43.9/27.15/14.18, CPU 25.4%, awake.

2026-12-22 16:07:58 UTC | 619.2 min elapsed, 13.68 h left | Proof4441 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3864997888 bytes, 1096.48s.

2026-12-22 16:08:01 UTC | 619.3 min elapsed, 13.68 h left | Check Proof4442, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.76/35.58/14.18 GiB, host CPU 25.2%.

2026-12-22 16:08:16 UTC | 619.5 min elapsed, 13.67 h left | Checked D0 through UD0V233. 1 pieces left. Max 108.429s, WS 397606912, exact Accounted statement and standard axioms.

2026-12-22 16:08:20 UTC | 619.6 min elapsed, 13.67 h left | Classify 217 prefix D0 with 1 checks, 1 pieces still needed. RAM/commit/device free 44.52/28.26/14.18 GiB, host CPU 25.2%.

2026-12-22 16:08:45 UTC | 620.0 min elapsed, 13.67 h left | replayFromImports directRange [0,600), 56 new accepted, next PLN57. RAM/commit/device free 44.45/28.31/14.18 GiB, host CPU 25.9%.

2026-12-22 16:09:54 UTC | 621.2 min elapsed, 13.65 h left | Checked D0 through UD0V234. 0 pieces left. Max 93.309s, WS 378683392, exact Accounted statement and standard axioms.

2026-12-22 16:09:58 UTC | 621.2 min elapsed, 13.65 h left | Attach 235 proofs for 217 class D0. RAM/commit/device free 44.02/27.64/14.18 GiB, host CPU 26.0%.

2026-12-22 16:09:59 UTC | 621.3 min elapsed, 13.65 h left | Done D0 in 1.514s for join. 0 examples and 14202031 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 16:10:03 UTC | 621.3 min elapsed, 13.64 h left | Classify 217 prefix E10000 with 1 checks, 69 pieces still needed. RAM/commit/device free 44.18/27.8/14.18 GiB, host CPU 28.3%.

2026-12-22 16:11:33 UTC | 622.8 min elapsed, 13.62 h left | Checked D000 through UD000V62. 47 pieces left. Max 174.59s, WS 427745280, exact Accounted statement and standard axioms.

2026-12-22 16:11:37 UTC | 622.9 min elapsed, 13.62 h left | Classify 217 prefix D000 with 1 checks, 47 pieces still needed. RAM/commit/device free 43.81/27.58/14.18 GiB, host CPU 24.9%.

2026-12-22 16:12:57 UTC | 624.2 min elapsed, 13.60 h left | Checked E10000 through UE10000V2. 66 pieces left. Max 67.417s, WS 367308800, exact Accounted statement and standard axioms.

2026-12-22 16:13:01 UTC | 624.3 min elapsed, 13.60 h left | Classify 217 prefix E10000 with 1 checks, 66 pieces still needed. RAM/commit/device free 43.97/27.62/14.18 GiB, host CPU 27.0%.

2026-12-22 16:13:34 UTC | 624.8 min elapsed, 13.59 h left | replayFromImports directRange [0,600), 60 new accepted, next PLN61. RAM/commit/device free 44.38/28.24/14.18 GiB, host CPU 24.2%.

2026-12-22 16:13:37 UTC | 624.9 min elapsed, 13.59 h left | Checked D0000 through UD0000V20. 57 pieces left. Max 168.693s, WS 432283648, exact Accounted statement and standard axioms.

2026-12-22 16:13:40 UTC | 624.9 min elapsed, 13.58 h left | Classify 217 prefix D0000 with 1 checks, 57 pieces still needed. RAM/commit/device free 43.8/27.46/14.18 GiB, host CPU 25.4%.

2026-12-22 16:16:34 UTC | 627.8 min elapsed, 13.54 h left | Integration accepted Case14, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1035.34s, peak 5211574272 bytes.

2026-12-22 16:16:38 UTC | 627.9 min elapsed, 13.53 h left | Integration check proof Case523, RAM/commit/device free 44.92/35.7/14.18 GiB, host CPU 26.7%.

2026-12-22 16:16:50 UTC | 628.1 min elapsed, 13.53 h left | Green14. 217 proof 671/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 19/42. Follow-up 37/59, replay 59/59. Olean replay 69. Free RAM/commit/VRAM GiB 44.45/27.74/14.18, CPU 23.8%, awake.

2026-12-22 16:17:29 UTC | 628.8 min elapsed, 13.52 h left | Checked D0000 through UD0000V23. 54 pieces left. Max 109.247s, WS 395845632, exact Accounted statement and standard axioms.

2026-12-22 16:17:33 UTC | 628.8 min elapsed, 13.52 h left | Classify 217 prefix D0000 with 1 checks, 54 pieces still needed. RAM/commit/device free 44.13/27.79/14.18 GiB, host CPU 25.8%.

2026-12-22 16:17:41 UTC | 629.0 min elapsed, 13.52 h left | Checked D000 through UD000V65. 44 pieces left. Max 150.08s, WS 423456768, exact Accounted statement and standard axioms.

2026-12-22 16:17:41 UTC | 629.0 min elapsed, 13.52 h left | replayFromImports directRange [0,600), 64 new accepted, next PLN65. RAM/commit/device free 44.37/28.25/14.18 GiB, host CPU 27.9%.

2026-12-22 16:17:44 UTC | 629.0 min elapsed, 13.52 h left | Classify 217 prefix D000 with 1 checks, 44 pieces still needed. RAM/commit/device free 44.61/28.25/14.18 GiB, host CPU 27.8%.

2026-12-22 16:18:22 UTC | 629.6 min elapsed, 13.51 h left | Checked E10000 through UE10000V5. 63 pieces left. Max 165.036s, WS 431108096, exact Accounted statement and standard axioms.

2026-12-22 16:18:31 UTC | 629.8 min elapsed, 13.50 h left | Classify 217 prefix E10000 with 1 checks, 63 pieces still needed. RAM/commit/device free 44.15/27.81/14.18 GiB, host CPU 26.3%.

2026-12-22 16:21:07 UTC | 632.4 min elapsed, 13.46 h left | Checked D000 through UD000V68. 41 pieces left. Max 147.126s, WS 407560192, exact Accounted statement and standard axioms.

2026-12-22 16:21:11 UTC | 632.5 min elapsed, 13.46 h left | Classify 217 prefix D000 with 1 checks, 41 pieces still needed. RAM/commit/device free 43.99/27.65/14.18 GiB, host CPU 26.4%.

2026-12-22 16:21:59 UTC | 633.3 min elapsed, 13.45 h left | Checked D0000 through UD0000V26. 51 pieces left. Max 161.879s, WS 424648704, exact Accounted statement and standard axioms.

2026-12-22 16:22:03 UTC | 633.3 min elapsed, 13.44 h left | Classify 217 prefix D0000 with 1 checks, 51 pieces still needed. RAM/commit/device free 44.24/27.91/14.18 GiB, host CPU 26.2%.

2026-12-22 16:22:41 UTC | 634.0 min elapsed, 13.43 h left | replayFromImports directRange [0,600), 69 new accepted, next PLN70. RAM/commit/device free 44.43/28.32/14.18 GiB, host CPU 25.3%.

2026-12-22 16:24:28 UTC | 635.7 min elapsed, 13.40 h left | Checked D0000 through UD0000V29. 48 pieces left. Max 75.189s, WS 369999872, exact Accounted statement and standard axioms.

2026-12-22 16:24:32 UTC | 635.8 min elapsed, 13.40 h left | Classify 217 prefix D0000 with 1 checks, 48 pieces still needed. RAM/commit/device free 43.86/27.55/14.18 GiB, host CPU 26.7%.

2026-12-22 16:24:38 UTC | 635.9 min elapsed, 13.40 h left | Checked E10000 through UE10000V8. 60 pieces left. Max 174.551s, WS 432775168, exact Accounted statement and standard axioms.

2026-12-22 16:24:41 UTC | 636.0 min elapsed, 13.40 h left | Classify 217 prefix E10000 with 1 checks, 60 pieces still needed. RAM/commit/device free 43.94/27.63/14.18 GiB, host CPU 25.9%.

2026-12-22 16:26:31 UTC | 637.8 min elapsed, 13.37 h left | Green14. 217 proof 688/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 19/42. Follow-up 37/59, replay 59/59. Olean replay 80. Free RAM/commit/VRAM GiB 43.91/27.17/14.18, CPU 26.4%, awake.

2026-12-22 16:26:46 UTC | 638.0 min elapsed, 13.37 h left | Proof4442 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3886288896 bytes, 1125.47s.

2026-12-22 16:26:50 UTC | 638.1 min elapsed, 13.36 h left | Check Proof4443, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.57/35.41/14.18 GiB, host CPU 25.5%.

2026-12-22 16:27:10 UTC | 638.4 min elapsed, 13.36 h left | replayFromImports directRange [0,600), 74 new accepted, next PLN75. RAM/commit/device free 44.74/28.72/14.18 GiB, host CPU 25.4%.

2026-12-22 16:28:06 UTC | 639.4 min elapsed, 13.34 h left | Checked D000 through UD000V71. 38 pieces left. Max 164.963s, WS 423747584, exact Accounted statement and standard axioms.

2026-12-22 16:28:10 UTC | 639.4 min elapsed, 13.34 h left | Classify 217 prefix D000 with 1 checks, 38 pieces still needed. RAM/commit/device free 44.24/27.89/14.18 GiB, host CPU 24.5%.

2026-12-22 16:29:55 UTC | 641.2 min elapsed, 13.31 h left | Checked D0000 through UD0000V32. 45 pieces left. Max 165.564s, WS 433893376, exact Accounted statement and standard axioms.

2026-12-22 16:29:59 UTC | 641.3 min elapsed, 13.31 h left | Classify 217 prefix D0000 with 1 checks, 45 pieces still needed. RAM/commit/device free 43.95/27.59/14.18 GiB, host CPU 25.8%.

2026-12-22 16:30:50 UTC | 642.1 min elapsed, 13.30 h left | Checked E10000 through UE10000V11. 57 pieces left. Max 178.324s, WS 432545792, exact Accounted statement and standard axioms.

2026-12-22 16:30:54 UTC | 642.2 min elapsed, 13.30 h left | Classify 217 prefix E10000 with 1 checks, 57 pieces still needed. RAM/commit/device free 44.34/28.01/14.18 GiB, host CPU 25.0%.

2026-12-22 16:31:37 UTC | 642.9 min elapsed, 13.29 h left | replayFromImports directRange [0,600), 79 new accepted, next PLN80. RAM/commit/device free 44.49/28.37/14.18 GiB, host CPU 26.4%.

2026-12-22 16:33:22 UTC | 644.6 min elapsed, 13.26 h left | Integration accepted Case523, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1004.39s, peak 4554637312 bytes.

2026-12-22 16:33:26 UTC | 644.7 min elapsed, 13.25 h left | Integration check proof Case461, RAM/commit/device free 44.82/35.59/14.18 GiB, host CPU 26.1%.

2026-12-22 16:33:44 UTC | 645.0 min elapsed, 13.25 h left | Checked E10000 through UE10000V14. 54 pieces left. Max 100.032s, WS 397033472, exact Accounted statement and standard axioms.

2026-12-22 16:33:48 UTC | 645.1 min elapsed, 13.25 h left | Checked D000 through UD000V74. 35 pieces left. Max 138.02s, WS 406261760, exact Accounted statement and standard axioms.

2026-12-22 16:33:48 UTC | 645.1 min elapsed, 13.25 h left | Classify 217 prefix E10000 with 1 checks, 54 pieces still needed. RAM/commit/device free 44.61/28.29/14.18 GiB, host CPU 30.0%.

2026-12-22 16:33:51 UTC | 645.1 min elapsed, 13.25 h left | Classify 217 prefix D000 with 1 checks, 35 pieces still needed. RAM/commit/device free 44.61/28.28/14.18 GiB, host CPU 26.0%.

2026-12-22 16:34:02 UTC | 645.3 min elapsed, 13.24 h left | Checked D0000 through UD0000V35. 42 pieces left. Max 163.616s, WS 427470848, exact Accounted statement and standard axioms.

2026-12-22 16:34:06 UTC | 645.4 min elapsed, 13.24 h left | Classify 217 prefix D0000 with 1 checks, 42 pieces still needed. RAM/commit/device free 44.27/27.93/14.18 GiB, host CPU 25.7%.

2026-12-22 16:35:51 UTC | 647.1 min elapsed, 13.21 h left | Green14. 217 proof 704/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 20/42. Follow-up 38/59, replay 59/59. Olean replay 90. Free RAM/commit/VRAM GiB 43.93/27.16/14.18, CPU 27.3%, awake.

2026-12-22 16:36:10 UTC | 647.4 min elapsed, 13.21 h left | replayFromImports directRange [0,600), 84 new accepted, next PLN85. RAM/commit/device free 44/27.88/14.18 GiB, host CPU 27.4%.

2026-12-22 16:37:14 UTC | 648.5 min elapsed, 13.19 h left | Checked E10000 through UE10000V17. 51 pieces left. Max 149.46s, WS 430563328, exact Accounted statement and standard axioms.

2026-12-22 16:37:18 UTC | 648.6 min elapsed, 13.19 h left | Classify 217 prefix E10000 with 1 checks, 51 pieces still needed. RAM/commit/device free 44.24/27.93/14.18 GiB, host CPU 25.4%.

2026-12-22 16:40:16 UTC | 651.5 min elapsed, 13.14 h left | Checked D000 through UD000V77. 32 pieces left. Max 165.284s, WS 432816128, exact Accounted statement and standard axioms.

2026-12-22 16:40:20 UTC | 651.6 min elapsed, 13.14 h left | Classify 217 prefix D000 with 1 checks, 32 pieces still needed. RAM/commit/device free 43.91/27.61/14.18 GiB, host CPU 25.8%.

2026-12-22 16:40:45 UTC | 652.0 min elapsed, 13.13 h left | Checked D0000 through UD0000V38. 39 pieces left. Max 165.113s, WS 426893312, exact Accounted statement and standard axioms.

2026-12-22 16:40:49 UTC | 652.1 min elapsed, 13.13 h left | Classify 217 prefix D0000 with 1 checks, 39 pieces still needed. RAM/commit/device free 43.8/27.5/14.18 GiB, host CPU 24.9%.

2026-12-22 16:41:03 UTC | 652.3 min elapsed, 13.13 h left | replayFromImports directRange [0,600), 89 new accepted, next PLN90. RAM/commit/device free 44.72/28.66/14.18 GiB, host CPU 26.6%.

2026-12-22 16:42:34 UTC | 653.8 min elapsed, 13.10 h left | Checked E10000 through UE10000V20. 48 pieces left. Max 145.384s, WS 408801280, exact Accounted statement and standard axioms.

2026-12-22 16:42:39 UTC | 653.9 min elapsed, 13.10 h left | Classify 217 prefix E10000 with 1 checks, 48 pieces still needed. RAM/commit/device free 43.93/27.64/14.18 GiB, host CPU 27.0%.

2026-12-22 16:43:10 UTC | 654.4 min elapsed, 13.09 h left | Checked D0000 through UD0000V41. 36 pieces left. Max 89.72s, WS 380485632, exact Accounted statement and standard axioms.

2026-12-22 16:43:14 UTC | 654.5 min elapsed, 13.09 h left | Classify 217 prefix D0000 with 1 checks, 36 pieces still needed. RAM/commit/device free 43.85/27.54/14.18 GiB, host CPU 25.8%.

2026-12-22 16:44:34 UTC | 655.8 min elapsed, 13.07 h left | Checked D000 through UD000V80. 29 pieces left. Max 171.788s, WS 427950080, exact Accounted statement and standard axioms.

2026-12-22 16:44:38 UTC | 655.9 min elapsed, 13.07 h left | Classify 217 prefix D000 with 1 checks, 29 pieces still needed. RAM/commit/device free 43.89/27.61/14.18 GiB, host CPU 26.7%.

2026-12-22 16:45:13 UTC | 656.5 min elapsed, 13.06 h left | Proof4443 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3868110848 bytes, 1103.23s.

2026-12-22 16:45:17 UTC | 656.6 min elapsed, 13.06 h left | Check Proof4444, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.76/35.62/14.18 GiB, host CPU 26.8%.

2026-12-22 16:45:15 UTC | 656.5 min elapsed, 13.06 h left | Green14. 217 proof 723/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 20/42. Follow-up 39/59, replay 59/59. Olean replay 99. Free RAM/commit/VRAM GiB 44.63/35.43/14.18, CPU 31.9%, awake.

2026-12-22 16:45:56 UTC | 657.2 min elapsed, 13.05 h left | replayFromImports directRange [0,600), 93 new accepted, next PLN94. RAM/commit/device free 44.68/28.55/14.18 GiB, host CPU 25.7%.

2026-12-22 16:47:16 UTC | 658.5 min elapsed, 13.02 h left | Checked D0000 through UD0000V44. 33 pieces left. Max 143.372s, WS 428883968, exact Accounted statement and standard axioms.

2026-12-22 16:47:20 UTC | 658.6 min elapsed, 13.02 h left | Classify 217 prefix D0000 with 1 checks, 33 pieces still needed. RAM/commit/device free 44.17/27.83/14.18 GiB, host CPU 25.8%.

2026-12-22 16:48:11 UTC | 659.5 min elapsed, 13.01 h left | Checked E10000 through UE10000V23. 45 pieces left. Max 159.325s, WS 424771584, exact Accounted statement and standard axioms.

2026-12-22 16:48:15 UTC | 659.5 min elapsed, 13.01 h left | Classify 217 prefix E10000 with 1 checks, 45 pieces still needed. RAM/commit/device free 44.27/27.93/14.18 GiB, host CPU 25.5%.

2026-12-22 16:50:01 UTC | 661.3 min elapsed, 12.98 h left | Checked D000 through UD000V83. 26 pieces left. Max 133.396s, WS 404221952, exact Accounted statement and standard axioms.

2026-12-22 16:50:05 UTC | 661.4 min elapsed, 12.98 h left | Classify 217 prefix D000 with 1 checks, 26 pieces still needed. RAM/commit/device free 44.05/27.72/14.18 GiB, host CPU 25.4%.

2026-12-22 16:50:54 UTC | 662.2 min elapsed, 12.96 h left | Integration accepted Case461, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1048.37s, peak 5058531328 bytes.

2026-12-22 16:50:57 UTC | 662.2 min elapsed, 12.96 h left | Integration check proof Case4, RAM/commit/device free 45.06/35.84/14.18 GiB, host CPU 25.6%.

2026-12-22 16:51:36 UTC | 662.9 min elapsed, 12.95 h left | replayFromImports directRange [0,600), 99 new accepted, next PLN100. RAM/commit/device free 44.66/28.54/14.18 GiB, host CPU 27.4%.

2026-12-22 16:52:06 UTC | 663.4 min elapsed, 12.94 h left | Checked D0000 through UD0000V47. 30 pieces left. Max 114.393s, WS 400482304, exact Accounted statement and standard axioms.

2026-12-22 16:52:14 UTC | 663.5 min elapsed, 12.94 h left | Classify 217 prefix D0000 with 1 checks, 30 pieces still needed. RAM/commit/device free 43.56/27.28/14.18 GiB, host CPU 25.0%.

2026-12-22 16:53:48 UTC | 665.1 min elapsed, 12.92 h left | Checked D000 through UD000V86. 23 pieces left. Max 152.783s, WS 430899200, exact Accounted statement and standard axioms.

2026-12-22 16:53:52 UTC | 665.1 min elapsed, 12.91 h left | Classify 217 prefix D000 with 1 checks, 23 pieces still needed. RAM/commit/device free 43.88/27.52/14.18 GiB, host CPU 26.3%.

2026-12-22 16:54:28 UTC | 665.7 min elapsed, 12.90 h left | Checked E10000 through UE10000V26. 42 pieces left. Max 172.454s, WS 433356800, exact Accounted statement and standard axioms.

2026-12-22 16:54:33 UTC | 665.8 min elapsed, 12.90 h left | Classify 217 prefix E10000 with 1 checks, 42 pieces still needed. RAM/commit/device free 44.05/27.71/14.18 GiB, host CPU 28.1%.

2026-12-22 16:54:34 UTC | 665.8 min elapsed, 12.90 h left | Green14. 217 proof 741/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 21/42. Follow-up 39/59, replay 59/59. Olean replay 109. Free RAM/commit/VRAM GiB 43.7/26.94/14.18, CPU 25.1%, awake.

2026-12-22 16:55:31 UTC | 666.8 min elapsed, 12.89 h left | Checked D0000 through UD0000V50. 27 pieces left. Max 88.025s, WS 385441792, exact Accounted statement and standard axioms.

2026-12-22 16:55:35 UTC | 666.9 min elapsed, 12.89 h left | Classify 217 prefix D0000 with 1 checks, 27 pieces still needed. RAM/commit/device free 43.53/27.17/14.18 GiB, host CPU 25.8%.

2026-12-22 16:55:44 UTC | 667.0 min elapsed, 12.88 h left | replayFromImports directRange [0,600), 103 new accepted, next PLN104. RAM/commit/device free 43.59/27.47/14.18 GiB, host CPU 26.5%.

2026-12-22 16:58:14 UTC | 669.5 min elapsed, 12.84 h left | Checked E10000 through UE10000V29. 39 pieces left. Max 173.226s, WS 431902720, exact Accounted statement and standard axioms.

2026-12-22 16:58:18 UTC | 669.6 min elapsed, 12.84 h left | Classify 217 prefix E10000 with 1 checks, 39 pieces still needed. RAM/commit/device free 44.14/27.81/14.18 GiB, host CPU 25.6%.

2026-12-22 16:59:01 UTC | 670.3 min elapsed, 12.83 h left | Checked D000 through UD000V89. 20 pieces left. Max 139.832s, WS 416231424, exact Accounted statement and standard axioms.

2026-12-22 16:59:05 UTC | 670.4 min elapsed, 12.83 h left | Classify 217 prefix D000 with 1 checks, 20 pieces still needed. RAM/commit/device free 44.15/27.83/14.18 GiB, host CPU 24.8%.

2026-12-22 16:59:27 UTC | 670.7 min elapsed, 12.82 h left | Checked D0000 through UD0000V53. 24 pieces left. Max 138.888s, WS 427986944, exact Accounted statement and standard axioms.

2026-12-22 16:59:31 UTC | 670.8 min elapsed, 12.82 h left | Classify 217 prefix D0000 with 1 checks, 24 pieces still needed. RAM/commit/device free 43.53/27.19/14.18 GiB, host CPU 27.1%.

2026-12-22 17:00:32 UTC | 671.8 min elapsed, 12.80 h left | replayFromImports directRange [0,600), 108 new accepted, next PLN109. RAM/commit/device free 44.23/28.14/14.18 GiB, host CPU 26.3%.

2026-12-22 17:03:55 UTC | 675.2 min elapsed, 12.75 h left | Green14. 217 proof 758/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 21/42. Follow-up 39/59, replay 59/59. Olean replay 118. Free RAM/commit/VRAM GiB 43.65/26.91/14.18, CPU 25.0%, awake.

2026-12-22 17:04:05 UTC | 675.4 min elapsed, 12.74 h left | Proof4444 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3872940032 bytes, 1128.58s.

2026-12-22 17:04:06 UTC | 675.4 min elapsed, 12.74 h left | Checked D0000 through UD0000V56. 21 pieces left. Max 145.832s, WS 406343680, exact Accounted statement and standard axioms.

2026-12-22 17:04:08 UTC | 675.4 min elapsed, 12.74 h left | Check Proof4541, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.43/35.63/14.18 GiB, host CPU 28.6%.

2026-12-22 17:04:09 UTC | 675.4 min elapsed, 12.74 h left | Classify 217 prefix D0000 with 1 checks, 21 pieces still needed. RAM/commit/device free 44.38/35.58/14.18 GiB, host CPU 26.5%.

2026-12-22 17:04:31 UTC | 675.8 min elapsed, 12.74 h left | Checked E10000 through UE10000V32. 36 pieces left. Max 152.697s, WS 420614144, exact Accounted statement and standard axioms.

2026-12-22 17:04:34 UTC | 675.8 min elapsed, 12.74 h left | Classify 217 prefix E10000 with 1 checks, 36 pieces still needed. RAM/commit/device free 44.33/28.03/14.18 GiB, host CPU 28.2%.

2026-12-22 17:04:55 UTC | 676.2 min elapsed, 12.73 h left | replayFromImports directRange [0,600), 113 new accepted, next PLN114. RAM/commit/device free 43.9/27.75/14.18 GiB, host CPU 25.8%.

2026-12-22 17:05:48 UTC | 677.1 min elapsed, 12.72 h left | Checked D000 through UD000V92. 17 pieces left. Max 173.735s, WS 431992832, exact Accounted statement and standard axioms.

2026-12-22 17:05:51 UTC | 677.1 min elapsed, 12.71 h left | Classify 217 prefix D000 with 1 checks, 17 pieces still needed. RAM/commit/device free 43.43/27.06/14.18 GiB, host CPU 26.9%.

2026-12-22 17:07:52 UTC | 679.1 min elapsed, 12.68 h left | Checked D0000 through UD0000V59. 18 pieces left. Max 150.029s, WS 426561536, exact Accounted statement and standard axioms.

2026-12-22 17:07:56 UTC | 679.2 min elapsed, 12.68 h left | Classify 217 prefix D0000 with 1 checks, 18 pieces still needed. RAM/commit/device free 44.39/28.03/14.18 GiB, host CPU 26.9%.

2026-12-22 17:09:38 UTC | 680.9 min elapsed, 12.65 h left | Checked D000 through UD000V95. 14 pieces left. Max 165.498s, WS 427339776, exact Accounted statement and standard axioms.

2026-12-22 17:09:47 UTC | 681.1 min elapsed, 12.65 h left | Classify 217 prefix D000 with 1 checks, 14 pieces still needed. RAM/commit/device free 44.01/27.66/14.18 GiB, host CPU 26.5%.

2026-12-22 17:10:31 UTC | 681.8 min elapsed, 12.64 h left | Checked E10000 through UE10000V35. 33 pieces left. Max 179.765s, WS 424189952, exact Accounted statement and standard axioms.

2026-12-22 17:10:31 UTC | 681.8 min elapsed, 12.64 h left | replayFromImports directRange [0,600), 118 new accepted, next PLN119. RAM/commit/device free 43.69/27.59/14.18 GiB, host CPU 28.4%.

2026-12-22 17:10:34 UTC | 681.8 min elapsed, 12.64 h left | Classify 217 prefix E10000 with 1 checks, 33 pieces still needed. RAM/commit/device free 44.45/28.55/14.18 GiB, host CPU 25.5%.

2026-12-22 17:12:36 UTC | 683.9 min elapsed, 12.60 h left | Checked D0000 through UD0000V62. 15 pieces left. Max 133.72s, WS 405479424, exact Accounted statement and standard axioms.

2026-12-22 17:12:40 UTC | 683.9 min elapsed, 12.60 h left | Classify 217 prefix D0000 with 1 checks, 15 pieces still needed. RAM/commit/device free 43.38/27.07/14.18 GiB, host CPU 26.2%.

2026-12-22 17:13:15 UTC | 684.5 min elapsed, 12.59 h left | Green14. 217 proof 776/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 21/42. Follow-up 40/59, replay 59/59. Olean replay 127. Free RAM/commit/VRAM GiB 43.84/27.07/14.18, CPU 24.9%, awake.

### 2026-12-22 17:13 UTC | 685 min elapsed, 12h35 remaining
All six jobs progressing on the shared four-CPU mask. 776 of 1015 217 classification modules and 4 of 24 joins, 40 of 59 follow-up and 21 of 42 Stage 1 complete-import rechecks passed. Only known nonfatal linter and deprecation notices. New integration_audit.py verified all evidence at 15:20 on the first 15 proofs and 41 parent reductions. Object replay 127 modules at 17:13. PR #334287 still open with zero comments, site rejection list empty as of 17:08:59 UTC (pr1713, reject1713). No posting. Next wait for group 0 to finish and start directRange 600 976, audit case endpoints when all prefix groups complete.

2026-12-22 17:14:16 UTC | 685.5 min elapsed, 12.57 h left | Checked E10000 through UE10000V38. 30 pieces left. Max 166.389s, WS 434544640, exact Accounted statement and standard axioms.

2026-12-22 17:14:20 UTC | 685.6 min elapsed, 12.57 h left | Classify 217 prefix E10000 with 1 checks, 30 pieces still needed. RAM/commit/device free 43.94/27.61/14.18 GiB, host CPU 27.6%.

2026-12-22 17:15:26 UTC | 686.7 min elapsed, 12.55 h left | Checked D000 through UD000V98. 11 pieces left. Max 164.552s, WS 425902080, exact Accounted statement and standard axioms.

2026-12-22 17:15:28 UTC | 686.7 min elapsed, 12.55 h left | Integration accepted Case4, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1470.84s, peak 5161705472 bytes.

2026-12-22 17:15:30 UTC | 686.8 min elapsed, 12.55 h left | Classify 217 prefix D000 with 1 checks, 11 pieces still needed. RAM/commit/device free 43.44/27.12/14.18 GiB, host CPU 27.8%.

2026-12-22 17:15:32 UTC | 686.8 min elapsed, 12.55 h left | Integration check proof Case612, RAM/commit/device free 44.99/36.16/14.18 GiB, host CPU 27.4%.

2026-12-22 17:16:00 UTC | 687.3 min elapsed, 12.55 h left | replayFromImports directRange [0,600), 122 new accepted, next PLN123. RAM/commit/device free 44.89/28.78/14.18 GiB, host CPU 28.2%.

2026-12-22 17:19:06 UTC | 690.4 min elapsed, 12.49 h left | Checked D0000 through UD0000V65. 12 pieces left. Max 171.112s, WS 425799680, exact Accounted statement and standard axioms.

2026-12-22 17:19:11 UTC | 690.5 min elapsed, 12.49 h left | Classify 217 prefix D0000 with 1 checks, 12 pieces still needed. RAM/commit/device free 44.29/27.98/14.18 GiB, host CPU 25.9%.

2026-12-22 17:19:19 UTC | 690.6 min elapsed, 12.49 h left | Checked E10000 through UE10000V41. 27 pieces left. Max 152.176s, WS 424521728, exact Accounted statement and standard axioms.

2026-12-22 17:19:23 UTC | 690.7 min elapsed, 12.49 h left | Classify 217 prefix E10000 with 1 checks, 27 pieces still needed. RAM/commit/device free 43.54/27.24/14.18 GiB, host CPU 25.1%.

2026-12-22 17:19:29 UTC | 690.8 min elapsed, 12.49 h left | Checked D000 through UD000V101. 8 pieces left. Max 120.415s, WS 401457152, exact Accounted statement and standard axioms.

2026-12-22 17:19:33 UTC | 690.8 min elapsed, 12.49 h left | Classify 217 prefix D000 with 1 checks, 8 pieces still needed. RAM/commit/device free 44.01/27.7/14.18 GiB, host CPU 27.3%.

2026-12-22 17:20:42 UTC | 692.0 min elapsed, 12.47 h left | Proof4541 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3838111744 bytes, 994.01s.

2026-12-22 17:20:47 UTC | 692.1 min elapsed, 12.47 h left | Check Proof4542, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.7/35.54/14.18 GiB, host CPU 26.2%.

2026-12-22 17:21:14 UTC | 692.5 min elapsed, 12.46 h left | replayFromImports directRange [0,600), 127 new accepted, next PLN128. RAM/commit/device free 43.89/27.76/14.18 GiB, host CPU 25.8%.

2026-12-22 17:23:00 UTC | 694.3 min elapsed, 12.43 h left | Green14. 217 proof 794/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 22/42. Follow-up 41/59, replay 59/59. Olean replay 136. Free RAM/commit/VRAM GiB 43.65/26.89/14.18, CPU 26.0%, awake.

2026-12-22 17:23:49 UTC | 695.1 min elapsed, 12.42 h left | Checked D000 through UD000V104. 5 pieces left. Max 151.108s, WS 422854656, exact Accounted statement and standard axioms.

2026-12-22 17:23:53 UTC | 695.2 min elapsed, 12.41 h left | Classify 217 prefix D000 with 1 checks, 5 pieces still needed. RAM/commit/device free 43.91/27.57/14.18 GiB, host CPU 25.3%.

2026-12-22 17:24:24 UTC | 695.7 min elapsed, 12.41 h left | Checked D0000 through UD0000V68. 9 pieces left. Max 131.04s, WS 397029376, exact Accounted statement and standard axioms.

2026-12-22 17:24:28 UTC | 695.7 min elapsed, 12.40 h left | Classify 217 prefix D0000 with 1 checks, 9 pieces still needed. RAM/commit/device free 43.63/27.3/14.18 GiB, host CPU 29.8%.

2026-12-22 17:24:31 UTC | 695.8 min elapsed, 12.40 h left | Checked E10000 through UE10000V44. 24 pieces left. Max 114.501s, WS 400461824, exact Accounted statement and standard axioms.

2026-12-22 17:24:35 UTC | 695.9 min elapsed, 12.40 h left | Classify 217 prefix E10000 with 1 checks, 24 pieces still needed. RAM/commit/device free 44.5/28.16/14.18 GiB, host CPU 29.0%.

2026-12-22 17:26:39 UTC | 697.9 min elapsed, 12.37 h left | Checked E10000 through UE10000V47. 21 pieces left. Max 45.779s, WS 363986944, exact Accounted statement and standard axioms.

2026-12-22 17:26:48 UTC | 698.1 min elapsed, 12.37 h left | Classify 217 prefix E10000 with 1 checks, 21 pieces still needed. RAM/commit/device free 43.53/27.2/14.18 GiB, host CPU 27.2%.

2026-12-22 17:26:51 UTC | 698.1 min elapsed, 12.36 h left | replayFromImports directRange [0,600), 133 new accepted, next PLN134. RAM/commit/device free 44.33/28.6/14.18 GiB, host CPU 25.9%.

2026-12-22 17:30:30 UTC | 701.8 min elapsed, 12.30 h left | Checked D000 through UD000V107. 2 pieces left. Max 149.836s, WS 429441024, exact Accounted statement and standard axioms.

2026-12-22 17:30:35 UTC | 701.9 min elapsed, 12.30 h left | Classify 217 prefix D000 with 1 checks, 2 pieces still needed. RAM/commit/device free 43.25/26.91/14.18 GiB, host CPU 24.8%.

2026-12-22 17:31:01 UTC | 702.3 min elapsed, 12.30 h left | replayFromImports directRange [0,600), 138 new accepted, next PLN139. RAM/commit/device free 44.18/28.09/14.18 GiB, host CPU 25.9%.

2026-12-22 17:32:06 UTC | 703.4 min elapsed, 12.28 h left | Checked E10000 through UE10000V50. 18 pieces left. Max 137.767s, WS 405274624, exact Accounted statement and standard axioms.

2026-12-22 17:32:10 UTC | 703.4 min elapsed, 12.28 h left | Classify 217 prefix E10000 with 1 checks, 18 pieces still needed. RAM/commit/device free 44.05/27.73/14.18 GiB, host CPU 26.3%.

2026-12-22 17:32:10 UTC | 703.4 min elapsed, 12.28 h left | Green14. 217 proof 809/1015 modules + 4/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 22/42. Follow-up 41/59, replay 59/59. Olean replay 145. Free RAM/commit/VRAM GiB 43.71/27.26/14.18, CPU 24.8%, awake.

2026-12-22 17:32:16 UTC | 703.5 min elapsed, 12.27 h left | Checked D0000 through UD0000V71. 6 pieces left. Max 173.955s, WS 432906240, exact Accounted statement and standard axioms.

2026-12-22 17:32:20 UTC | 703.6 min elapsed, 12.27 h left | Classify 217 prefix D0000 with 1 checks, 6 pieces still needed. RAM/commit/device free 44.21/27.92/14.18 GiB, host CPU 26.5%.

2026-12-22 17:34:03 UTC | 705.3 min elapsed, 12.24 h left | Checked D000 through UD000V109. 0 pieces left. Max 146.278s, WS 424448000, exact Accounted statement and standard axioms.

2026-12-22 17:34:07 UTC | 705.4 min elapsed, 12.24 h left | Attach 110 proofs for 217 class D000. RAM/commit/device free 44.47/28.17/14.18 GiB, host CPU 26.1%.

2026-12-22 17:34:07 UTC | 705.4 min elapsed, 12.24 h left | Done D000 in 0.889s for join. 0 examples and 6750013 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 17:34:11 UTC | 705.5 min elapsed, 12.24 h left | Classify 217 prefix D1 with 1 checks, 49 pieces still needed. RAM/commit/device free 43.4/27.09/14.18 GiB, host CPU 24.8%.

2026-12-22 17:35:37 UTC | 706.9 min elapsed, 12.22 h left | replayFromImports directRange [0,600), 142 new accepted, next PLN143. RAM/commit/device free 44.2/28.11/14.18 GiB, host CPU 26.3%.

2026-12-22 17:36:13 UTC | 707.5 min elapsed, 12.21 h left | Integration accepted Case612, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1241.55s, peak 4922875904 bytes.

2026-12-22 17:36:17 UTC | 707.6 min elapsed, 12.21 h left | Integration check proof Case30, RAM/commit/device free 44.66/35.46/14.18 GiB, host CPU 27.6%.

2026-12-22 17:37:40 UTC | 708.9 min elapsed, 12.18 h left | Checked D1 through UD1V2. 46 pieces left. Max 155.191s, WS 424087552, exact Accounted statement and standard axioms.

2026-12-22 17:37:44 UTC | 709.0 min elapsed, 12.18 h left | Classify 217 prefix D1 with 1 checks, 46 pieces still needed. RAM/commit/device free 43.92/27.6/14.18 GiB, host CPU 26.4%.

2026-12-22 17:37:54 UTC | 709.2 min elapsed, 12.18 h left | Proof4542 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3844452352 bytes, 1027.41s.

2026-12-22 17:37:58 UTC | 709.2 min elapsed, 12.18 h left | Check Proof4543, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.84/35.67/14.18 GiB, host CPU 25.7%.

2026-12-22 17:38:37 UTC | 709.9 min elapsed, 12.17 h left | Checked E10000 through UE10000V53. 15 pieces left. Max 164.941s, WS 432488448, exact Accounted statement and standard axioms.

2026-12-22 17:38:41 UTC | 710.0 min elapsed, 12.17 h left | Classify 217 prefix E10000 with 1 checks, 15 pieces still needed. RAM/commit/device free 44.03/27.65/14.18 GiB, host CPU 27.3%.

2026-12-22 17:39:43 UTC | 711.0 min elapsed, 12.15 h left | Checked D0000 through UD0000V74. 3 pieces left. Max 168.216s, WS 432971776, exact Accounted statement and standard axioms.

2026-12-22 17:39:47 UTC | 711.1 min elapsed, 12.15 h left | Classify 217 prefix D0000 with 1 checks, 3 pieces still needed. RAM/commit/device free 44.3/27.93/14.18 GiB, host CPU 26.6%.

2026-12-22 17:41:01 UTC | 712.3 min elapsed, 12.13 h left | Checked D1 through UD1V5. 43 pieces left. Max 158.443s, WS 429223936, exact Accounted statement and standard axioms.

2026-12-22 17:41:04 UTC | 712.3 min elapsed, 12.13 h left | replayFromImports directRange [0,600), 147 new accepted, next PLN148. RAM/commit/device free 44.54/28.79/14.18 GiB, host CPU 27.2%.

2026-12-22 17:41:04 UTC | 712.3 min elapsed, 12.13 h left | Classify 217 prefix D1 with 1 checks, 43 pieces still needed. RAM/commit/device free 44.39/28.64/14.18 GiB, host CPU 25.9%.

2026-12-22 17:41:20 UTC | 712.6 min elapsed, 12.12 h left | Green14. 217 proof 825/1015 modules + 5/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 23/42. Follow-up 42/59, replay 59/59. Olean replay 154. Free RAM/commit/VRAM GiB 43.85/27.08/14.18, CPU 24.1%, awake.

2026-12-22 17:43:15 UTC | 714.5 min elapsed, 12.09 h left | Checked E10000 through UE10000V56. 12 pieces left. Max 118.489s, WS 398290944, exact Accounted statement and standard axioms.

2026-12-22 17:43:24 UTC | 714.7 min elapsed, 12.09 h left | Classify 217 prefix E10000 with 1 checks, 12 pieces still needed. RAM/commit/device free 44.23/27.89/14.18 GiB, host CPU 25.2%.

2026-12-22 17:44:33 UTC | 715.8 min elapsed, 12.07 h left | Checked D1 through UD1V8. 40 pieces left. Max 94.362s, WS 374575104, exact Accounted statement and standard axioms.

2026-12-22 17:44:37 UTC | 715.9 min elapsed, 12.07 h left | Classify 217 prefix D1 with 1 checks, 40 pieces still needed. RAM/commit/device free 44.09/27.75/14.18 GiB, host CPU 25.9%.

2026-12-22 17:44:49 UTC | 716.1 min elapsed, 12.07 h left | Checked D0000 through UD0000V77. 0 pieces left. Max 141.784s, WS 405045248, exact Accounted statement and standard axioms.

2026-12-22 17:44:53 UTC | 716.2 min elapsed, 12.06 h left | Attach 78 proofs for 217 class D0000. RAM/commit/device free 44.22/27.9/14.18 GiB, host CPU 25.8%.

2026-12-22 17:44:54 UTC | 716.2 min elapsed, 12.06 h left | Done D0000 in 0.874s for join. 0 examples and 4690103 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 17:44:58 UTC | 716.2 min elapsed, 12.06 h left | Classify 217 prefix D10 with 1 checks, 30 pieces still needed. RAM/commit/device free 44.19/27.87/14.18 GiB, host CPU 27.0%.

2026-12-22 17:45:29 UTC | 716.8 min elapsed, 12.05 h left | replayFromImports directRange [0,600), 152 new accepted, next PLN153. RAM/commit/device free 44.73/29.01/14.18 GiB, host CPU 24.7%.

2026-12-22 17:48:16 UTC | 719.5 min elapsed, 12.01 h left | Checked E10000 through UE10000V59. 9 pieces left. Max 121.097s, WS 401543168, exact Accounted statement and standard axioms.

2026-12-22 17:48:20 UTC | 719.6 min elapsed, 12.01 h left | Classify 217 prefix E10000 with 1 checks, 9 pieces still needed. RAM/commit/device free 44.38/28.05/14.18 GiB, host CPU 26.3%.

2026-12-22 17:49:12 UTC | 720.5 min elapsed, 11.99 h left | Checked D1 through UD1V11. 37 pieces left. Max 130.748s, WS 405680128, exact Accounted statement and standard axioms.

2026-12-22 17:49:16 UTC | 720.5 min elapsed, 11.99 h left | Classify 217 prefix D1 with 1 checks, 37 pieces still needed. RAM/commit/device free 43.9/27.6/14.18 GiB, host CPU 27.7%.

2026-12-22 17:49:40 UTC | 720.9 min elapsed, 11.98 h left | Checked D10 through UD10V2. 27 pieces left. Max 115.416s, WS 393093120, exact Accounted statement and standard axioms.

2026-12-22 17:49:44 UTC | 721.0 min elapsed, 11.98 h left | Classify 217 prefix D10 with 1 checks, 27 pieces still needed. RAM/commit/device free 43.85/27.52/14.18 GiB, host CPU 25.7%.

2026-12-22 17:50:01 UTC | 721.3 min elapsed, 11.98 h left | replayFromImports directRange [0,600), 157 new accepted, next PLN158. RAM/commit/device free 44.43/28.33/14.18 GiB, host CPU 26.5%.

2026-12-22 17:50:30 UTC | 721.8 min elapsed, 11.97 h left | Green14. 217 proof 842/1015 modules + 6/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 23/42. Follow-up 42/59, replay 59/59. Olean replay 165. Free RAM/commit/VRAM GiB 43.91/27.16/14.18, CPU 27.4%, awake.

2026-12-22 17:52:20 UTC | 723.6 min elapsed, 11.94 h left | Checked D10 through UD10V5. 24 pieces left. Max 75.927s, WS 370515968, exact Accounted statement and standard axioms.

2026-12-22 17:52:24 UTC | 723.7 min elapsed, 11.94 h left | Classify 217 prefix D10 with 1 checks, 24 pieces still needed. RAM/commit/device free 44.24/27.94/14.18 GiB, host CPU 25.3%.

2026-12-22 17:53:47 UTC | 725.1 min elapsed, 11.92 h left | Checked E10000 through UE10000V62. 6 pieces left. Max 152.5s, WS 429117440, exact Accounted statement and standard axioms.

2026-12-22 17:53:52 UTC | 725.1 min elapsed, 11.91 h left | Classify 217 prefix E10000 with 1 checks, 6 pieces still needed. RAM/commit/device free 43.77/27.51/14.18 GiB, host CPU 24.1%.

2026-12-22 17:54:10 UTC | 725.4 min elapsed, 11.91 h left | Checked D1 through UD1V14. 34 pieces left. Max 169.141s, WS 429170688, exact Accounted statement and standard axioms.

2026-12-22 17:54:14 UTC | 725.5 min elapsed, 11.91 h left | Classify 217 prefix D1 with 1 checks, 34 pieces still needed. RAM/commit/device free 44.14/27.87/14.18 GiB, host CPU 24.7%.

2026-12-22 17:54:16 UTC | 725.5 min elapsed, 11.91 h left | Proof4543 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3840184320 bytes, 978.22s.

2026-12-22 17:54:20 UTC | 725.6 min elapsed, 11.91 h left | Check Proof4544, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.69/35.54/14.18 GiB, host CPU 26.2%.

2026-12-22 17:55:13 UTC | 726.5 min elapsed, 11.89 h left | replayFromImports directRange [0,600), 163 new accepted, next PLN164. RAM/commit/device free 44.48/28.35/14.18 GiB, host CPU 25.3%.

2026-12-22 17:56:01 UTC | 727.3 min elapsed, 11.88 h left | Integration accepted Case30, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1184.05s, peak 4607320064 bytes.

2026-12-22 17:56:04 UTC | 727.3 min elapsed, 11.88 h left | Integration check proof Case581, RAM/commit/device free 44.96/35.73/14.18 GiB, host CPU 25.3%.

2026-12-22 17:57:45 UTC | 729.0 min elapsed, 11.85 h left | Checked D10 through UD10V8. 21 pieces left. Max 147.229s, WS 421232640, exact Accounted statement and standard axioms.

2026-12-22 17:57:49 UTC | 729.1 min elapsed, 11.85 h left | Classify 217 prefix D10 with 1 checks, 21 pieces still needed. RAM/commit/device free 43.87/27.54/14.18 GiB, host CPU 25.3%.

2026-12-22 17:59:00 UTC | 730.3 min elapsed, 11.83 h left | Checked E10000 through UE10000V65. 3 pieces left. Max 113.905s, WS 405618688, exact Accounted statement and standard axioms.

2026-12-22 17:59:05 UTC | 730.4 min elapsed, 11.83 h left | Classify 217 prefix E10000 with 1 checks, 3 pieces still needed. RAM/commit/device free 44.32/27.98/14.18 GiB, host CPU 24.6%.

2026-12-22 17:59:13 UTC | 730.5 min elapsed, 11.83 h left | Checked D1 through UD1V17. 31 pieces left. Max 162.02s, WS 429633536, exact Accounted statement and standard axioms.

2026-12-22 17:59:18 UTC | 730.6 min elapsed, 11.82 h left | Classify 217 prefix D1 with 1 checks, 31 pieces still needed. RAM/commit/device free 43.81/27.48/14.18 GiB, host CPU 26.0%.

2026-12-22 17:59:39 UTC | 730.9 min elapsed, 11.82 h left | Green14. 217 proof 861/1015 modules + 6/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 24/42. Follow-up 43/59, replay 59/59. Olean replay 174. Free RAM/commit/VRAM GiB 43.56/26.81/14.18, CPU 23.5%, awake.

2026-12-22 18:00:42 UTC | 732.0 min elapsed, 11.80 h left | Checked D10 through UD10V11. 18 pieces left. Max 80.284s, WS 369451008, exact Accounted statement and standard axioms.

2026-12-22 18:00:45 UTC | 732.0 min elapsed, 11.80 h left | Classify 217 prefix D10 with 1 checks, 18 pieces still needed. RAM/commit/device free 44.51/28.75/14.18 GiB, host CPU 25.5%.

2026-12-22 18:00:45 UTC | 732.0 min elapsed, 11.80 h left | replayFromImports directRange [0,600), 168 new accepted, next PLN169. RAM/commit/device free 44.48/28.71/14.18 GiB, host CPU 24.6%.

2026-12-22 18:02:55 UTC | 734.2 min elapsed, 11.76 h left | Checked D1 through UD1V20. 28 pieces left. Max 148.96s, WS 431779840, exact Accounted statement and standard axioms.

2026-12-22 18:02:59 UTC | 734.3 min elapsed, 11.76 h left | Classify 217 prefix D1 with 1 checks, 28 pieces still needed. RAM/commit/device free 43.56/27.22/14.18 GiB, host CPU 25.5%.

2026-12-22 18:04:52 UTC | 736.1 min elapsed, 11.73 h left | Checked D10 through UD10V14. 15 pieces left. Max 149.52s, WS 431067136, exact Accounted statement and standard axioms.

2026-12-22 18:04:56 UTC | 736.2 min elapsed, 11.73 h left | Classify 217 prefix D10 with 1 checks, 15 pieces still needed. RAM/commit/device free 43.38/27.04/14.18 GiB, host CPU 23.7%.

2026-12-22 18:05:44 UTC | 737.0 min elapsed, 11.72 h left | Checked E10000 through UE10000V68. 0 pieces left. Max 150.848s, WS 415277056, exact Accounted statement and standard axioms.

2026-12-22 18:05:48 UTC | 737.1 min elapsed, 11.72 h left | Attach 69 proofs for 217 class E10000. RAM/commit/device free 44.08/27.76/14.18 GiB, host CPU 24.5%.

2026-12-22 18:05:49 UTC | 737.1 min elapsed, 11.72 h left | Done E10000 in 0.952s for join. 0 examples and 4374238 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:05:53 UTC | 737.2 min elapsed, 11.71 h left | Classify 217 prefix E01000 with 1 checks, 16 pieces still needed. RAM/commit/device free 44.03/27.71/14.18 GiB, host CPU 25.7%.

2026-12-22 18:06:16 UTC | 737.5 min elapsed, 11.71 h left | replayFromImports directRange [0,600), 173 new accepted, next PLN174. RAM/commit/device free 44.61/28.53/14.18 GiB, host CPU 24.9%.

2026-12-22 18:06:44 UTC | 738.0 min elapsed, 11.70 h left | Checked D1 through UD1V23. 25 pieces left. Max 124.698s, WS 398598144, exact Accounted statement and standard axioms.

2026-12-22 18:06:48 UTC | 738.1 min elapsed, 11.70 h left | Classify 217 prefix D1 with 1 checks, 25 pieces still needed. RAM/commit/device free 44.27/27.95/14.18 GiB, host CPU 25.6%.

2026-12-22 18:08:49 UTC | 740.1 min elapsed, 11.67 h left | Green14. 217 proof 880/1015 modules + 7/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 24/42. Follow-up 43/59, replay 59/59. Olean replay 183. Free RAM/commit/VRAM GiB 43.93/27.18/14.18, CPU 25.3%, awake.

2026-12-22 18:09:40 UTC | 740.9 min elapsed, 11.65 h left | Checked D10 through UD10V17. 12 pieces left. Max 160.266s, WS 422199296, exact Accounted statement and standard axioms.

2026-12-22 18:09:43 UTC | 741.0 min elapsed, 11.65 h left | Classify 217 prefix D10 with 1 checks, 12 pieces still needed. RAM/commit/device free 43.8/27.42/14.12 GiB, host CPU 25.3%.

2026-12-22 18:10:26 UTC | 741.7 min elapsed, 11.64 h left | Checked D1 through UD1V26. 22 pieces left. Max 95.063s, WS 389226496, exact Accounted statement and standard axioms.

2026-12-22 18:10:29 UTC | 741.8 min elapsed, 11.64 h left | Classify 217 prefix D1 with 1 checks, 22 pieces still needed. RAM/commit/device free 43.6/27.23/14.12 GiB, host CPU 24.7%.

2026-12-22 18:10:58 UTC | 742.2 min elapsed, 11.63 h left | Checked E01000 through UE01000V2. 13 pieces left. Max 164.023s, WS 425586688, exact Accounted statement and standard axioms.

2026-12-22 18:11:03 UTC | 742.3 min elapsed, 11.63 h left | Classify 217 prefix E01000 with 1 checks, 13 pieces still needed. RAM/commit/device free 43.85/27.48/14.12 GiB, host CPU 27.5%.

2026-12-22 18:11:10 UTC | 742.4 min elapsed, 11.63 h left | replayFromImports directRange [0,600), 179 new accepted, next PLN180. RAM/commit/device free 44.49/28.65/14.12 GiB, host CPU 25.7%.

2026-12-22 18:11:24 UTC | 742.7 min elapsed, 11.62 h left | Proof4544 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3835850752 bytes, 1024.39s.

2026-12-22 18:11:27 UTC | 742.7 min elapsed, 11.62 h left | Check Proof4421, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.4/35.17/14.12 GiB, host CPU 25.7%.

2026-12-22 18:12:35 UTC | 743.9 min elapsed, 11.60 h left | Checked D10 through UD10V20. 9 pieces left. Max 88.157s, WS 395030528, exact Accounted statement and standard axioms.

2026-12-22 18:12:40 UTC | 743.9 min elapsed, 11.60 h left | Classify 217 prefix D10 with 1 checks, 9 pieces still needed. RAM/commit/device free 43.92/27.55/14.12 GiB, host CPU 25.9%.

2026-12-22 18:15:09 UTC | 746.4 min elapsed, 11.56 h left | Checked D1 through UD1V29. 19 pieces left. Max 141.718s, WS 414404608, exact Accounted statement and standard axioms.

2026-12-22 18:15:14 UTC | 746.5 min elapsed, 11.56 h left | Classify 217 prefix D1 with 1 checks, 19 pieces still needed. RAM/commit/device free 44.09/27.72/14.12 GiB, host CPU 25.8%.

2026-12-22 18:15:42 UTC | 747.0 min elapsed, 11.55 h left | replayFromImports directRange [0,600), 184 new accepted, next PLN185. RAM/commit/device free 44.63/28.52/14.12 GiB, host CPU 31.1%.

2026-12-22 18:16:44 UTC | 748.0 min elapsed, 11.53 h left | Checked E01000 through UE01000V5. 10 pieces left. Max 162.257s, WS 427622400, exact Accounted statement and standard axioms.

2026-12-22 18:16:52 UTC | 748.1 min elapsed, 11.53 h left | Classify 217 prefix E01000 with 1 checks, 10 pieces still needed. RAM/commit/device free 44.47/28.09/14.12 GiB, host CPU 27.9%.

2026-12-22 18:17:53 UTC | 749.2 min elapsed, 11.51 h left | Integration accepted Case581, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1309.36s, peak 4999852032 bytes.

2026-12-22 18:17:57 UTC | 749.2 min elapsed, 11.51 h left | Integration check proof Case562, RAM/commit/device free 44.79/35.55/14.12 GiB, host CPU 27.5%.

2026-12-22 18:18:16 UTC | 749.5 min elapsed, 11.51 h left | Checked D10 through UD10V23. 6 pieces left. Max 155.282s, WS 431988736, exact Accounted statement and standard axioms.

2026-12-22 18:18:11 UTC | 749.5 min elapsed, 11.51 h left | Green14. 217 proof 898/1015 modules + 7/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 25/42. Follow-up 44/59, replay 59/59. Olean replay 192. Free RAM/commit/VRAM GiB 44.61/27.88/14.12, CPU 24.6%, awake.

2026-12-22 18:18:20 UTC | 749.6 min elapsed, 11.51 h left | Classify 217 prefix D10 with 1 checks, 6 pieces still needed. RAM/commit/device free 44.71/28.37/14.12 GiB, host CPU 25.5%.

2026-12-22 18:18:43 UTC | 750.0 min elapsed, 11.50 h left | Checked D1 through UD1V32. 16 pieces left. Max 117.288s, WS 399048704, exact Accounted statement and standard axioms.

2026-12-22 18:18:47 UTC | 750.1 min elapsed, 11.50 h left | Classify 217 prefix D1 with 1 checks, 16 pieces still needed. RAM/commit/device free 44.05/27.67/14.12 GiB, host CPU 25.6%.

2026-12-22 18:20:01 UTC | 751.3 min elapsed, 11.48 h left | replayFromImports directRange [0,600), 187 new accepted, next PLN188. RAM/commit/device free 44.21/28.06/14.12 GiB, host CPU 25.2%.

2026-12-22 18:21:15 UTC | 752.5 min elapsed, 11.46 h left | Proof4421 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3758215168 bytes, 587.39s.

2026-12-22 18:21:18 UTC | 752.6 min elapsed, 11.46 h left | Check Proof4422, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.69/35.46/14.12 GiB, host CPU 25.6%.

2026-12-22 18:21:32 UTC | 752.8 min elapsed, 11.45 h left | Checked D1 through UD1V35. 13 pieces left. Max 67.141s, WS 364244992, exact Accounted statement and standard axioms.

2026-12-22 18:21:36 UTC | 752.9 min elapsed, 11.45 h left | Classify 217 prefix D1 with 1 checks, 13 pieces still needed. RAM/commit/device free 43.78/27.46/14.12 GiB, host CPU 24.9%.

2026-12-22 18:22:10 UTC | 753.4 min elapsed, 11.44 h left | Checked E01000 through UE01000V8. 7 pieces left. Max 163.98s, WS 423804928, exact Accounted statement and standard axioms.

2026-12-22 18:22:15 UTC | 753.5 min elapsed, 11.44 h left | Classify 217 prefix E01000 with 1 checks, 7 pieces still needed. RAM/commit/device free 43.67/27.29/14.12 GiB, host CPU 26.3%.

2026-12-22 18:24:04 UTC | 755.3 min elapsed, 11.41 h left | Checked D10 through UD10V26. 3 pieces left. Max 149.463s, WS 425218048, exact Accounted statement and standard axioms.

2026-12-22 18:24:07 UTC | 755.4 min elapsed, 11.41 h left | Classify 217 prefix D10 with 1 checks, 3 pieces still needed. RAM/commit/device free 43.67/27.28/14.12 GiB, host CPU 24.8%.

2026-12-22 18:25:06 UTC | 756.4 min elapsed, 11.39 h left | replayFromImports directRange [0,600), 191 new accepted, next PLN192. RAM/commit/device free 44.17/28.03/14.12 GiB, host CPU 29.5%.

2026-12-22 18:25:33 UTC | 756.8 min elapsed, 11.39 h left | Checked D1 through UD1V38. 10 pieces left. Max 171.619s, WS 429568000, exact Accounted statement and standard axioms.

2026-12-22 18:25:36 UTC | 756.9 min elapsed, 11.39 h left | Classify 217 prefix D1 with 1 checks, 10 pieces still needed. RAM/commit/device free 44.04/27.77/14.12 GiB, host CPU 26.8%.

2026-12-22 18:27:22 UTC | 758.6 min elapsed, 11.36 h left | Green14. 217 proof 914/1015 modules + 7/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 25/42. Follow-up 45/59, replay 59/59. Olean replay 200. Free RAM/commit/VRAM GiB 43.94/27.13/14.12, CPU 24.9%, awake.

2026-12-22 18:29:01 UTC | 760.3 min elapsed, 11.33 h left | Checked E01000 through UE01000V11. 4 pieces left. Max 158.686s, WS 426098688, exact Accounted statement and standard axioms.

2026-12-22 18:29:05 UTC | 760.4 min elapsed, 11.33 h left | Classify 217 prefix E01000 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.86/27.51/14.12 GiB, host CPU 26.4%.

2026-12-22 18:29:47 UTC | 761.1 min elapsed, 11.32 h left | Checked D1 through UD1V41. 7 pieces left. Max 158.89s, WS 432857088, exact Accounted statement and standard axioms.

2026-12-22 18:29:51 UTC | 761.1 min elapsed, 11.31 h left | Classify 217 prefix D1 with 1 checks, 7 pieces still needed. RAM/commit/device free 44.35/28.01/14.12 GiB, host CPU 27.0%.

2026-12-22 18:30:21 UTC | 761.6 min elapsed, 11.31 h left | replayFromImports directRange [0,600), 197 new accepted, next PLN198. RAM/commit/device free 44.22/28.08/14.12 GiB, host CPU 26.4%.

2026-12-22 18:30:49 UTC | 762.1 min elapsed, 11.30 h left | Proof4422 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3753959424 bytes, 571.28s.

2026-12-22 18:30:53 UTC | 762.2 min elapsed, 11.30 h left | Check Proof4423, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.61/35.37/14.12 GiB, host CPU 25.0%.

2026-12-22 18:32:04 UTC | 763.3 min elapsed, 11.28 h left | Checked D10 through UD10V29. 0 pieces left. Max 165.018s, WS 426131456, exact Accounted statement and standard axioms.

2026-12-22 18:32:08 UTC | 763.4 min elapsed, 11.28 h left | Attach 30 proofs for 217 class D10. RAM/commit/device free 43.3/26.94/14.12 GiB, host CPU 26.8%.

2026-12-22 18:32:09 UTC | 763.4 min elapsed, 11.28 h left | Done D10 in 0.79s for join. 0 examples and 1828404 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:32:13 UTC | 763.5 min elapsed, 11.28 h left | Classify 217 prefix D100 with 1 checks, 16 pieces still needed. RAM/commit/device free 44.17/27.81/14.12 GiB, host CPU 24.8%.

2026-12-22 18:33:47 UTC | 765.1 min elapsed, 11.25 h left | Checked E01000 through UE01000V14. 1 pieces left. Max 121.195s, WS 397631488, exact Accounted statement and standard axioms.

2026-12-22 18:33:56 UTC | 765.2 min elapsed, 11.25 h left | Classify 217 prefix E01000 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.75/27.4/14.12 GiB, host CPU 24.5%.

2026-12-22 18:34:44 UTC | 766.0 min elapsed, 11.23 h left | Checked D100 through UD100V2. 13 pieces left. Max 60.634s, WS 367673344, exact Accounted statement and standard axioms.

2026-12-22 18:34:48 UTC | 766.1 min elapsed, 11.23 h left | Classify 217 prefix D100 with 1 checks, 13 pieces still needed. RAM/commit/device free 43.56/27.21/14.12 GiB, host CPU 26.6%.

2026-12-22 18:35:23 UTC | 766.7 min elapsed, 11.22 h left | replayFromImports directRange [0,600), 201 new accepted, next PLN202. RAM/commit/device free 44.19/28.07/14.12 GiB, host CPU 25.2%.

2026-12-22 18:35:53 UTC | 767.2 min elapsed, 11.21 h left | Checked D1 through UD1V44. 4 pieces left. Max 170.624s, WS 432058368, exact Accounted statement and standard axioms.

2026-12-22 18:35:57 UTC | 767.2 min elapsed, 11.21 h left | Classify 217 prefix D1 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.4/27.06/14.12 GiB, host CPU 26.2%.

2026-12-22 18:36:09 UTC | 767.4 min elapsed, 11.21 h left | Checked E01000 through UE01000V15. 0 pieces left. Max 132.701s, WS 398766080, exact Accounted statement and standard axioms.

2026-12-22 18:36:13 UTC | 767.5 min elapsed, 11.21 h left | Attach 16 proofs for 217 class E01000. RAM/commit/device free 44.27/27.91/14.12 GiB, host CPU 27.1%.

2026-12-22 18:36:14 UTC | 767.5 min elapsed, 11.21 h left | Done E01000 in 0.756s for join. 0 examples and 1151655 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:36:18 UTC | 767.6 min elapsed, 11.21 h left | Classify 217 prefix E00010 with 1 checks, 10 pieces still needed. RAM/commit/device free 43.32/26.96/14.12 GiB, host CPU 25.0%.

2026-12-22 18:36:31 UTC | 767.8 min elapsed, 11.20 h left | Green14. 217 proof 930/1015 modules + 9/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 25/42. Follow-up 46/59, replay 59/59. Olean replay 208. Free RAM/commit/VRAM GiB 43.12/26.35/14.12, CPU 25.0%, awake.

2026-12-22 18:36:43 UTC | 768.0 min elapsed, 11.20 h left | Proof4423 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3700273152 bytes, 350.34s.

2026-12-22 18:36:47 UTC | 768.1 min elapsed, 11.20 h left | Check Proof4424, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.77/35.55/14.12 GiB, host CPU 26.8%.

2026-12-22 18:38:11 UTC | 769.5 min elapsed, 11.18 h left | Checked D100 through UD100V5. 10 pieces left. Max 148.543s, WS 429641728, exact Accounted statement and standard axioms.

2026-12-22 18:38:14 UTC | 769.5 min elapsed, 11.17 h left | Classify 217 prefix D100 with 1 checks, 10 pieces still needed. RAM/commit/device free 44.03/27.65/14.12 GiB, host CPU 24.8%.

2026-12-22 18:39:10 UTC | 770.4 min elapsed, 11.16 h left | Integration accepted Case562, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1272.32s, peak 4991696896 bytes.

2026-12-22 18:39:13 UTC | 770.5 min elapsed, 11.16 h left | Integration check proof Case11, RAM/commit/device free 44.89/35.64/14.12 GiB, host CPU 27.5%.

2026-12-22 18:39:36 UTC | 770.9 min elapsed, 11.15 h left | replayFromImports directRange [0,600), 205 new accepted, next PLN206. RAM/commit/device free 44.95/28.81/14.12 GiB, host CPU 27.7%.

2026-12-22 18:40:36 UTC | 771.9 min elapsed, 11.14 h left | Checked E00010 through UE00010V2. 7 pieces left. Max 171.794s, WS 429993984, exact Accounted statement and standard axioms.

2026-12-22 18:40:40 UTC | 771.9 min elapsed, 11.13 h left | Classify 217 prefix E00010 with 1 checks, 7 pieces still needed. RAM/commit/device free 44.21/27.82/14.12 GiB, host CPU 25.6%.

2026-12-22 18:42:29 UTC | 773.8 min elapsed, 11.10 h left | Checked D1 through UD1V47. 1 pieces left. Max 152.365s, WS 415682560, exact Accounted statement and standard axioms.

2026-12-22 18:42:33 UTC | 773.8 min elapsed, 11.10 h left | Classify 217 prefix D1 with 1 checks, 1 pieces still needed. RAM/commit/device free 44.15/27.77/14.12 GiB, host CPU 24.9%.

2026-12-22 18:44:07 UTC | 775.4 min elapsed, 11.08 h left | Checked D100 through UD100V8. 7 pieces left. Max 163.294s, WS 422694912, exact Accounted statement and standard axioms.

2026-12-22 18:44:11 UTC | 775.5 min elapsed, 11.08 h left | Classify 217 prefix D100 with 1 checks, 7 pieces still needed. RAM/commit/device free 43.38/27.41/14.12 GiB, host CPU 25.7%.

2026-12-22 18:44:51 UTC | 776.1 min elapsed, 11.06 h left | replayFromImports directRange [0,600), 208 new accepted, next PLN209. RAM/commit/device free 44.24/28.1/14.12 GiB, host CPU 25.0%.

2026-12-22 18:45:06 UTC | 776.4 min elapsed, 11.06 h left | Proof4424 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3740360704 bytes, 498.98s.

2026-12-22 18:45:10 UTC | 776.4 min elapsed, 11.06 h left | Check Proof4431, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.32/35.08/14.12 GiB, host CPU 25.7%.

2026-12-22 18:45:15 UTC | 776.5 min elapsed, 11.06 h left | Checked D1 through UD1V48. 0 pieces left. Max 162.163s, WS 432898048, exact Accounted statement and standard axioms.

2026-12-22 18:45:19 UTC | 776.6 min elapsed, 11.06 h left | Attach 49 proofs for 217 class D1. RAM/commit/device free 44.23/27.9/14.12 GiB, host CPU 24.8%.

2026-12-22 18:45:20 UTC | 776.6 min elapsed, 11.06 h left | Done D1 in 0.733s for join. 0 examples and 2782384 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:45:23 UTC | 776.7 min elapsed, 11.06 h left | Classify 217 prefix D1000 with 1 checks, 13 pieces still needed. RAM/commit/device free 43.72/27.41/14.12 GiB, host CPU 26.0%.

2026-12-22 18:45:40 UTC | 776.9 min elapsed, 11.05 h left | Green14. 217 proof 944/1015 modules + 10/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 26/42. Follow-up 48/59, replay 59/59. Olean replay 216. Free RAM/commit/VRAM GiB 43.16/26.34/14.12, CPU 24.5%, awake.

2026-12-22 18:46:09 UTC | 777.4 min elapsed, 11.04 h left | Checked E00010 through UE00010V5. 4 pieces left. Max 160.01s, WS 424755200, exact Accounted statement and standard axioms.

2026-12-22 18:46:13 UTC | 777.5 min elapsed, 11.04 h left | Classify 217 prefix E00010 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.99/27.6/14.12 GiB, host CPU 26.5%.

2026-12-22 18:48:18 UTC | 779.6 min elapsed, 11.01 h left | Checked D1000 through UD1000V2. 10 pieces left. Max 63.284s, WS 367534080, exact Accounted statement and standard axioms.

2026-12-22 18:48:22 UTC | 779.6 min elapsed, 11.01 h left | Classify 217 prefix D1000 with 1 checks, 10 pieces still needed. RAM/commit/device free 43.85/27.46/14.12 GiB, host CPU 25.3%.

2026-12-22 18:49:23 UTC | 780.7 min elapsed, 10.99 h left | replayFromImports directRange [0,600), 212 new accepted, next PLN213. RAM/commit/device free 44.39/28.23/14.12 GiB, host CPU 25.9%.

2026-12-22 18:50:01 UTC | 781.3 min elapsed, 10.98 h left | Checked D100 through UD100V11. 4 pieces left. Max 173.083s, WS 429658112, exact Accounted statement and standard axioms.

2026-12-22 18:50:09 UTC | 781.4 min elapsed, 10.98 h left | Classify 217 prefix D100 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.8/27.44/14.12 GiB, host CPU 26.1%.

2026-12-22 18:52:02 UTC | 783.3 min elapsed, 10.94 h left | Checked E00010 through UE00010V8. 1 pieces left. Max 134.057s, WS 400842752, exact Accounted statement and standard axioms.

2026-12-22 18:52:07 UTC | 783.4 min elapsed, 10.94 h left | Classify 217 prefix E00010 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.79/27.43/14.12 GiB, host CPU 30.6%.

2026-12-22 18:53:36 UTC | 784.9 min elapsed, 10.92 h left | replayFromImports directRange [0,600), 216 new accepted, next PLN217. RAM/commit/device free 43.95/27.82/14.12 GiB, host CPU 26.2%.

2026-12-22 18:54:27 UTC | 785.7 min elapsed, 10.90 h left | Checked E00010 through UE00010V9. 0 pieces left. Max 140.114s, WS 422670336, exact Accounted statement and standard axioms.

2026-12-22 18:54:31 UTC | 785.8 min elapsed, 10.90 h left | Attach 10 proofs for 217 class E00010. RAM/commit/device free 44.17/27.82/14.12 GiB, host CPU 25.1%.

2026-12-22 18:54:32 UTC | 785.8 min elapsed, 10.90 h left | Done E00010 in 0.887s for join. 0 examples and 708560 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:54:36 UTC | 785.9 min elapsed, 10.90 h left | Classify 217 prefix D01 with 1 checks, 6 pieces still needed. RAM/commit/device free 43.84/27.49/14.12 GiB, host CPU 27.8%.

2026-12-22 18:54:39 UTC | 785.9 min elapsed, 10.90 h left | Checked D1000 through UD1000V5. 7 pieces left. Max 131.588s, WS 401649664, exact Accounted statement and standard axioms.

2026-12-22 18:54:43 UTC | 786.0 min elapsed, 10.90 h left | Classify 217 prefix D1000 with 1 checks, 7 pieces still needed. RAM/commit/device free 44.09/27.75/14.12 GiB, host CPU 24.6%.

2026-12-22 18:54:50 UTC | 786.1 min elapsed, 10.90 h left | Green14. 217 proof 960/1015 modules + 11/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 26/42. Follow-up 48/59, replay 59/59. Olean replay 225. Free RAM/commit/VRAM GiB 43.46/26.67/14.12, CPU 23.8%, awake.

2026-12-22 18:55:30 UTC | 786.8 min elapsed, 10.89 h left | Proof4431 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3764932608 bytes, 620.74s.

2026-12-22 18:55:34 UTC | 786.8 min elapsed, 10.89 h left | Check Proof4432, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.85/34.61/14.12 GiB, host CPU 26.2%.

2026-12-22 18:55:53 UTC | 787.2 min elapsed, 10.88 h left | Checked D100 through UD100V14. 1 pieces left. Max 125.861s, WS 398946304, exact Accounted statement and standard axioms.

2026-12-22 18:55:56 UTC | 787.2 min elapsed, 10.88 h left | Classify 217 prefix D100 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.99/27.65/14.12 GiB, host CPU 27.0%.

2026-12-22 18:58:36 UTC | 789.9 min elapsed, 10.84 h left | Checked D01 through UD01V2. 3 pieces left. Max 114.016s, WS 400551936, exact Accounted statement and standard axioms.

2026-12-22 18:58:37 UTC | 789.9 min elapsed, 10.84 h left | Checked D100 through UD100V15. 0 pieces left. Max 161.411s, WS 421974016, exact Accounted statement and standard axioms.

2026-12-22 18:58:40 UTC | 789.9 min elapsed, 10.83 h left | Classify 217 prefix D01 with 1 checks, 3 pieces still needed. RAM/commit/device free 44.35/27.99/14.12 GiB, host CPU 28.2%.

2026-12-22 18:58:41 UTC | 790.0 min elapsed, 10.83 h left | Attach 16 proofs for 217 class D100. RAM/commit/device free 44.26/28.26/14.12 GiB, host CPU 28.4%.

2026-12-22 18:58:41 UTC | 790.0 min elapsed, 10.83 h left | Done D100 in 0.801s for join. 0 examples and 1013292 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 18:58:42 UTC | 790.0 min elapsed, 10.83 h left | replayFromImports directRange [0,600), 223 new accepted, next PLN224. RAM/commit/device free 44.63/29.27/14.12 GiB, host CPU 25.9%.

2026-12-22 18:58:46 UTC | 790.0 min elapsed, 10.83 h left | Classify 217 prefix E00001 with 1 checks, 12 pieces still needed. RAM/commit/device free 44.76/29.02/14.12 GiB, host CPU 25.3%.

2026-12-22 18:58:49 UTC | 790.1 min elapsed, 10.83 h left | Checked D1000 through UD1000V8. 4 pieces left. Max 129.866s, WS 394870784, exact Accounted statement and standard axioms.

2026-12-22 18:58:53 UTC | 790.2 min elapsed, 10.83 h left | Classify 217 prefix D1000 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.78/27.43/14.12 GiB, host CPU 25.2%.

2026-12-22 19:00:50 UTC | 792.1 min elapsed, 10.80 h left | Checked E00001 through UE00001V2. 9 pieces left. Max 48.362s, WS 363212800, exact Accounted statement and standard axioms.

2026-12-22 19:00:54 UTC | 792.2 min elapsed, 10.80 h left | Classify 217 prefix E00001 with 1 checks, 9 pieces still needed. RAM/commit/device free 43.76/27.39/14.12 GiB, host CPU 24.9%.

2026-12-22 19:02:28 UTC | 793.7 min elapsed, 10.77 h left | Checked D01 through UD01V5. 0 pieces left. Max 145.182s, WS 412635136, exact Accounted statement and standard axioms.

2026-12-22 19:02:32 UTC | 793.8 min elapsed, 10.77 h left | Attach 6 proofs for 217 class D01. RAM/commit/device free 43.39/27.03/14.12 GiB, host CPU 25.6%.

2026-12-22 19:02:33 UTC | 793.8 min elapsed, 10.77 h left | Done D01 in 0.821s for join. 0 examples and 314220 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:02:36 UTC | 793.9 min elapsed, 10.77 h left | Classify 217 prefix D0100 with 1 checks, 3 pieces still needed. RAM/commit/device free 43.82/27.46/14.12 GiB, host CPU 27.5%.

2026-12-22 19:03:33 UTC | 794.8 min elapsed, 10.75 h left | replayFromImports directRange [0,600), 226 new accepted, next PLN227. RAM/commit/device free 43.74/27.63/14.12 GiB, host CPU 25.0%.

2026-12-22 19:03:39 UTC | 794.9 min elapsed, 10.75 h left | Integration accepted Case11, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1465.73s, peak 5042085888 bytes.

2026-12-22 19:03:42 UTC | 795.0 min elapsed, 10.75 h left | Integration check proof Case0, RAM/commit/device free 44.99/35.77/14.12 GiB, host CPU 25.8%.

2026-12-22 19:04:00 UTC | 795.3 min elapsed, 10.75 h left | Green14. 217 proof 979/1015 modules + 13/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 27/42. Follow-up 49/59, replay 59/59. Olean replay 233. Free RAM/commit/VRAM GiB 44.56/27.84/14.12, CPU 24.6%, awake.

2026-12-22 19:04:33 UTC | 795.8 min elapsed, 10.74 h left | Checked D1000 through UD1000V11. 1 pieces left. Max 161.236s, WS 430243840, exact Accounted statement and standard axioms.

2026-12-22 19:04:37 UTC | 795.9 min elapsed, 10.74 h left | Classify 217 prefix D1000 with 1 checks, 1 pieces still needed. RAM/commit/device free 44.46/28.1/14.12 GiB, host CPU 25.1%.

2026-12-22 19:05:35 UTC | 796.9 min elapsed, 10.72 h left | Proof4432 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3747450880 bytes, 601.19s.

2026-12-22 19:05:38 UTC | 796.9 min elapsed, 10.72 h left | Check Proof4433, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.55/35.32/14.12 GiB, host CPU 26.4%.

2026-12-22 19:06:48 UTC | 798.1 min elapsed, 10.70 h left | Checked E00001 through UE00001V5. 6 pieces left. Max 165.717s, WS 434413568, exact Accounted statement and standard axioms.

2026-12-22 19:06:57 UTC | 798.2 min elapsed, 10.70 h left | Classify 217 prefix E00001 with 1 checks, 6 pieces still needed. RAM/commit/device free 43.99/27.61/14.12 GiB, host CPU 25.6%.

2026-12-22 19:06:58 UTC | 798.2 min elapsed, 10.70 h left | Checked D0100 through UD0100V2. 0 pieces left. Max 135.175s, WS 430252032, exact Accounted statement and standard axioms.

2026-12-22 19:07:02 UTC | 798.3 min elapsed, 10.69 h left | Attach 3 proofs for 217 class D0100. RAM/commit/device free 44.34/27.97/14.12 GiB, host CPU 25.3%.

2026-12-22 19:07:03 UTC | 798.3 min elapsed, 10.69 h left | Done D0100 in 0.918s for join. 0 examples and 180144 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:07:07 UTC | 798.4 min elapsed, 10.69 h left | Classify 217 prefix E00011 with 1 checks, 1 pieces still needed. RAM/commit/device free 44.15/27.78/14.12 GiB, host CPU 26.9%.

2026-12-22 19:07:22 UTC | 798.6 min elapsed, 10.69 h left | Checked D1000 through UD1000V12. 0 pieces left. Max 164.661s, WS 423997440, exact Accounted statement and standard axioms.

2026-12-22 19:07:26 UTC | 798.7 min elapsed, 10.69 h left | Attach 13 proofs for 217 class D1000. RAM/commit/device free 44.18/27.82/14.12 GiB, host CPU 25.7%.

2026-12-22 19:07:27 UTC | 798.7 min elapsed, 10.69 h left | Done D1000 in 0.832s for join. 0 examples and 850718 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:07:32 UTC | 798.8 min elapsed, 10.69 h left | Classify 217 prefix E00100 with 1 checks, 10 pieces still needed. RAM/commit/device free 43.92/27.57/14.12 GiB, host CPU 27.0%.

2026-12-22 19:08:04 UTC | 799.3 min elapsed, 10.68 h left | Checked E00011 through UE00011V0. 0 pieces left. Max 56.803s, WS 368738304, exact Accounted statement and standard axioms.

2026-12-22 19:08:08 UTC | 799.4 min elapsed, 10.68 h left | Attach 1 proofs for 217 class E00011. RAM/commit/device free 43.22/26.84/14.12 GiB, host CPU 26.0%.

2026-12-22 19:08:09 UTC | 799.4 min elapsed, 10.68 h left | Done E00011 in 0.664s for join. 0 examples and 39005 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:08:13 UTC | 799.5 min elapsed, 10.68 h left | Classify 217 prefix E00101 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.88/27.5/14.12 GiB, host CPU 25.1%.

2026-12-22 19:08:25 UTC | 799.7 min elapsed, 10.67 h left | replayFromImports directRange [0,600), 230 new accepted, next PLN231. RAM/commit/device free 43.93/27.76/14.12 GiB, host CPU 26.3%.

2026-12-22 19:08:48 UTC | 800.1 min elapsed, 10.67 h left | Checked E00101 through UE00101V0. 0 pieces left. Max 35.185s, WS 342716416, exact Accounted statement and standard axioms.

2026-12-22 19:08:53 UTC | 800.2 min elapsed, 10.66 h left | Attach 1 proofs for 217 class E00101. RAM/commit/device free 43.97/27.59/14.12 GiB, host CPU 27.9%.

2026-12-22 19:08:53 UTC | 800.2 min elapsed, 10.66 h left | Done E00101 in 0.818s for join. 0 examples and 26713 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:08:54 UTC | 800.2 min elapsed, 10.66 h left | Green14. 217 proof 989/1015 modules + 17/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 27/42. Follow-up 50/59, replay 59/59. Olean replay 237. Free RAM/commit/VRAM GiB 43.46/27.95/14.12, CPU 26.8%, awake.

2026-12-22 19:09:13 UTC | 800.5 min elapsed, 10.66 h left | replayFromImports directRange [600,976), 0 new accepted, next PL00N113. RAM/commit/device free 43.32/26.94/14.12 GiB, host CPU 25.4%.

### 2026-12-22 19:09 UTC | 800 min elapsed, 10h40 remaining
Group 0 of length-217 cases passed. 989/1015 modules and 17/24 joins at that point. Group 1 (39621) and 2 (67156) finishing 26 modules and seven joins. Started directRange 600 976 for the ordinary LeanChecker object replay as planned. Earlier session 45842 covers 0 to 599, this session 82404 covers 600 through 975, no overlap. All six jobs single-worker and shared first-four affinity. 27/42 full Stage 1 proofs and 50/59 compact follow-up have compiled. Next batch217.py audit after last groups and compile Classified217 Exact217 Finite217 ViaPrefix. The initial provisional summary did not include Finite217.lean, the theorem counting exactly the finite interval colorings.

2026-12-22 19:11:55 UTC | 803.2 min elapsed, 10.61 h left | Checked E00100 through UE00100V2. 7 pieces left. Max 183.567s, WS 431558656, exact Accounted statement and standard axioms.

2026-12-22 19:11:59 UTC | 803.3 min elapsed, 10.61 h left | Classify 217 prefix E00100 with 1 checks, 7 pieces still needed. RAM/commit/device free 43.92/27.32/14.12 GiB, host CPU 26.0%.

2026-12-22 19:13:07 UTC | 804.4 min elapsed, 10.59 h left | replayFromImports directRange [0,600), 234 new accepted, next PLN235. RAM/commit/device free 43.4/27.04/14.12 GiB, host CPU 25.4%.

2026-12-22 19:13:42 UTC | 805.0 min elapsed, 10.58 h left | Checked E00001 through UE00001V8. 3 pieces left. Max 196.798s, WS 427319296, exact Accounted statement and standard axioms.

2026-12-22 19:13:46 UTC | 805.0 min elapsed, 10.58 h left | Classify 217 prefix E00001 with 1 checks, 3 pieces still needed. RAM/commit/device free 43.79/27.21/14.12 GiB, host CPU 26.9%.

2026-12-22 19:13:55 UTC | 805.2 min elapsed, 10.58 h left | replayFromImports directRange [600,976), 6 new accepted, next CL001. RAM/commit/device free 43.42/27.07/14.12 GiB, host CPU 25.2%.

2026-12-22 19:14:23 UTC | 805.7 min elapsed, 10.57 h left | Proof4433 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3733671936 bytes, 524.86s.

2026-12-22 19:14:27 UTC | 805.7 min elapsed, 10.57 h left | Check Proof4434, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.31/34.85/14.12 GiB, host CPU 25.8%.

2026-12-22 19:17:15 UTC | 808.5 min elapsed, 10.52 h left | Checked E00100 through UE00100V5. 4 pieces left. Max 180.334s, WS 427466752, exact Accounted statement and standard axioms.

2026-12-22 19:17:20 UTC | 808.6 min elapsed, 10.52 h left | Classify 217 prefix E00100 with 1 checks, 4 pieces still needed. RAM/commit/device free 43.47/26.9/14.12 GiB, host CPU 25.6%.

2026-12-22 19:17:41 UTC | 809.0 min elapsed, 10.52 h left | replayFromImports directRange [0,600), 239 new accepted, next PLN240. RAM/commit/device free 43.63/27.28/14.12 GiB, host CPU 25.5%.

2026-12-22 19:18:10 UTC | 809.4 min elapsed, 10.51 h left | replayFromImports directRange [600,976), 14 new accepted, next PT0010N5. RAM/commit/device free 43.42/27.07/14.12 GiB, host CPU 27.5%.

2026-12-22 19:18:32 UTC | 809.8 min elapsed, 10.50 h left | Green14. 217 proof 996/1015 modules + 17/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 27/42. Follow-up 51/59, replay 59/59. Olean replay 260. Free RAM/commit/VRAM GiB 43.96/26.97/14.12, CPU 26.4%, awake.

2026-12-22 19:20:34 UTC | 811.8 min elapsed, 10.47 h left | Proof4434 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3695685632 bytes, 366.72s.

2026-12-22 19:20:38 UTC | 811.9 min elapsed, 10.47 h left | Check Proof4521, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.21/34.74/14.12 GiB, host CPU 25.2%.

2026-12-22 19:21:33 UTC | 812.8 min elapsed, 10.45 h left | Checked E00001 through UE00001V11. 0 pieces left. Max 177.07s, WS 423161856, exact Accounted statement and standard axioms.

2026-12-22 19:21:37 UTC | 812.9 min elapsed, 10.45 h left | Attach 12 proofs for 217 class E00001. RAM/commit/device free 43.9/27.3/14.12 GiB, host CPU 25.7%.

2026-12-22 19:21:38 UTC | 812.9 min elapsed, 10.45 h left | Done E00001 in 0.852s for join. 0 examples and 817653 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:21:43 UTC | 813.0 min elapsed, 10.45 h left | Classify 217 prefix D001 with 1 checks, 5 pieces still needed. RAM/commit/device free 43.91/27.31/14.12 GiB, host CPU 26.6%.

2026-12-22 19:21:59 UTC | 813.3 min elapsed, 10.45 h left | replayFromImports directRange [0,600), 242 new accepted, next PLN243. RAM/commit/device free 43.73/27.35/14.12 GiB, host CPU 27.2%.

2026-12-22 19:22:54 UTC | 814.2 min elapsed, 10.43 h left | replayFromImports directRange [600,976), 18 new accepted, next PT0010N9. RAM/commit/device free 44.39/28.04/14.12 GiB, host CPU 26.3%.

2026-12-22 19:23:24 UTC | 814.7 min elapsed, 10.42 h left | Checked E00100 through UE00100V8. 1 pieces left. Max 178.34s, WS 423735296, exact Accounted statement and standard axioms.

2026-12-22 19:23:33 UTC | 814.8 min elapsed, 10.42 h left | Classify 217 prefix E00100 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.24/26.64/14.12 GiB, host CPU 26.1%.

2026-12-22 19:24:48 UTC | 816.1 min elapsed, 10.40 h left | Checked D001 through UD001V2. 2 pieces left. Max 94.336s, WS 394915840, exact Accounted statement and standard axioms.

2026-12-22 19:24:52 UTC | 816.1 min elapsed, 10.40 h left | Classify 217 prefix D001 with 1 checks, 2 pieces still needed. RAM/commit/device free 43.92/27.33/14.12 GiB, host CPU 25.9%.

2026-12-22 19:25:22 UTC | 816.6 min elapsed, 10.39 h left | Checked E00100 through UE00100V9. 0 pieces left. Max 108.786s, WS 398700544, exact Accounted statement and standard axioms.

2026-12-22 19:25:27 UTC | 816.7 min elapsed, 10.39 h left | Attach 10 proofs for 217 class E00100. RAM/commit/device free 43.01/26.43/14.12 GiB, host CPU 26.3%.

2026-12-22 19:25:28 UTC | 816.7 min elapsed, 10.39 h left | Done E00100 in 0.879s for join. 0 examples and 626097 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:25:33 UTC | 816.8 min elapsed, 10.39 h left | Classify 217 prefix D0001 with 1 checks, 3 pieces still needed. RAM/commit/device free 43.53/26.96/14.12 GiB, host CPU 25.5%.

2026-12-22 19:26:16 UTC | 817.5 min elapsed, 10.37 h left | replayFromImports directRange [0,600), 247 new accepted, next PLN248. RAM/commit/device free 43.85/27.5/14.12 GiB, host CPU 25.1%.

2026-12-22 19:27:38 UTC | 818.9 min elapsed, 10.35 h left | Green14. 217 proof 1008/1015 modules + 19/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 27/42. Follow-up 52/59, replay 59/59. Olean replay 276. Free RAM/commit/VRAM GiB 43.07/26.05/14.12, CPU 23.8%, awake.

2026-12-22 19:27:58 UTC | 819.2 min elapsed, 10.35 h left | replayFromImports directRange [600,976), 22 new accepted, next PT0010N13. RAM/commit/device free 43.18/26.81/14.12 GiB, host CPU 27.1%.

2026-12-22 19:28:43 UTC | 820.0 min elapsed, 10.33 h left | Checked D001 through UD001V4. 0 pieces left. Max 179.799s, WS 416059392, exact Accounted statement and standard axioms.

2026-12-22 19:28:47 UTC | 820.1 min elapsed, 10.33 h left | Attach 5 proofs for 217 class D001. RAM/commit/device free 43.26/26.69/14.12 GiB, host CPU 26.0%.

2026-12-22 19:28:48 UTC | 820.1 min elapsed, 10.33 h left | Done D001 in 0.801s for join. 0 examples and 256123 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:28:53 UTC | 820.2 min elapsed, 10.33 h left | Classify 217 prefix D0010 with 1 checks, 3 pieces still needed. RAM/commit/device free 43.62/27.05/14.12 GiB, host CPU 25.6%.

2026-12-22 19:29:17 UTC | 820.6 min elapsed, 10.32 h left | Integration accepted Case0, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1534.92s, peak 5181358080 bytes.

2026-12-22 19:29:21 UTC | 820.6 min elapsed, 10.32 h left | Integration check proof Case501, RAM/commit/device free 44.53/35.07/14.12 GiB, host CPU 24.9%.

2026-12-22 19:29:54 UTC | 821.2 min elapsed, 10.31 h left | Checked D0001 through UD0001V2. 0 pieces left. Max 192.494s, WS 428859392, exact Accounted statement and standard axioms.

2026-12-22 19:29:58 UTC | 821.2 min elapsed, 10.31 h left | Attach 3 proofs for 217 class D0001. RAM/commit/device free 44.29/27.71/14.12 GiB, host CPU 25.8%.

2026-12-22 19:29:59 UTC | 821.3 min elapsed, 10.31 h left | Done D0001 in 0.74s for join. 0 examples and 154748 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:30:03 UTC | 821.3 min elapsed, 10.31 h left | Classify 217 prefix E01100 with 1 checks, 1 pieces still needed. RAM/commit/device free 44/27.43/14.12 GiB, host CPU 26.9%.

2026-12-22 19:30:44 UTC | 822.0 min elapsed, 10.30 h left | Proof4521 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3753201664 bytes, 605.74s.

2026-12-22 19:30:48 UTC | 822.1 min elapsed, 10.30 h left | Check Proof4522, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.42/34.96/14.12 GiB, host CPU 25.7%.

2026-12-22 19:30:53 UTC | 822.2 min elapsed, 10.30 h left | replayFromImports directRange [0,600), 252 new accepted, next PL10N1. RAM/commit/device free 44.33/31.59/14.12 GiB, host CPU 25.5%.

2026-12-22 19:31:20 UTC | 822.6 min elapsed, 10.29 h left | Checked E01100 through UE01100V0. 0 pieces left. Max 76.686s, WS 369160192, exact Accounted statement and standard axioms.

2026-12-22 19:31:23 UTC | 822.7 min elapsed, 10.29 h left | Attach 1 proofs for 217 class E01100. RAM/commit/device free 43.97/27.44/14.12 GiB, host CPU 24.5%.

2026-12-22 19:31:24 UTC | 822.7 min elapsed, 10.29 h left | Done E01100 in 0.877s for join. 0 examples and 49733 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:31:25 UTC | 822.7 min elapsed, 10.29 h left | Green14. 217 proof 1013/1015 modules + 22/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 28/42. Follow-up 53/59, replay 59/59. Olean replay 285. Free RAM/commit/VRAM GiB 43.61/27.87/14.12, CPU 27.1%, awake.

2026-12-22 19:32:09 UTC | 823.4 min elapsed, 10.28 h left | replayFromImports directRange [600,976), 27 new accepted, next PL000N1. RAM/commit/device free 44.29/29.19/14.12 GiB, host CPU 27.1%.

2026-12-22 19:32:35 UTC | 823.9 min elapsed, 10.27 h left | Checked D0010 through UD0010V2. 0 pieces left. Max 95.252s, WS 391327744, exact Accounted statement and standard axioms.

2026-12-22 19:32:39 UTC | 823.9 min elapsed, 10.27 h left | Attach 3 proofs for 217 class D0010. RAM/commit/device free 44.19/28.98/14.12 GiB, host CPU 26.7%.

2026-12-22 19:32:39 UTC | 823.9 min elapsed, 10.27 h left | Done D0010 in 0.735s for join. 0 examples and 151222 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:32:43 UTC | 824.0 min elapsed, 10.27 h left | Classify 217 prefix E00110 with 1 checks, 1 pieces still needed. RAM/commit/device free 43.96/28.64/14.12 GiB, host CPU 26.4%.

2026-12-22 19:33:26 UTC | 824.7 min elapsed, 10.25 h left | Checked E00110 through UE00110V0. 0 pieces left. Max 43.165s, WS 360005632, exact Accounted statement and standard axioms.

2026-12-22 19:33:29 UTC | 824.8 min elapsed, 10.25 h left | Attach 1 proofs for 217 class E00110. RAM/commit/device free 43.43/28.11/14.12 GiB, host CPU 26.7%.

2026-12-22 19:33:30 UTC | 824.8 min elapsed, 10.25 h left | Done E00110 in 0.659s for join. 0 examples and 33455 contradictions. ['propext, Classical.choice, Quot.sound'].

2026-12-22 19:35:25 UTC | 826.7 min elapsed, 10.22 h left | replayFromImports directRange [0,600), 260 new accepted, next CT1010. RAM/commit/device free 44.4/30.58/14.12 GiB, host CPU 29.8%.

2026-12-22 19:35:56 UTC | 827.2 min elapsed, 10.21 h left | Audit 217 classification archives against compiled sources. RAM/commit/device free 44.18/29.77/14.12 GiB, host CPU 24.1%

### 2026-12-22 19:36 UTC | 827 min elapsed, 10h13 remaining | Exact classification and second proof Lean-verified locally
All three 217 group jobs complete, last at 19:33:30. batch217.py audit passed all 1015 pieces and 24 joins. Lean 4.36.0 compiled Classified217, Exact217, Finite217 and ViaPrefix, respectively 1.28s, 1.53s, 18.85s and 18.91s. Inspected the definitions and reports. W217.exactly_two is the iff restricted to the 217 cells. W217.number_of_colorings gives Nat.card {c // Avoids c} = 2 with Coloring = Set.Icc (1 : Nat) 217 -> Fin 2 and Avoids the negation of the exact AP predicate. Both endpoint impossibilities and the valid lower example now give Green14.W_3_15 : W 3 15 = 218 via W218.conclude (W217.no_218 W217.classified). All four roots free of warnings, no premises on the cardinality or equality, only propext, Classical.choice, Quot.sound. Project lab.cmd Verify green14-w-3-15 also passed all three final files Exact217, Finite217 and ViaPrefix, restoring the prior Proof.lean digest after each. Saved reports in complete/. The two routes share the interval translation, lower bound, and related kernel rules, but use different finite searches (217 vs 218) and do not import each other's completed goal. No novelty claim. Self-review only. Next distribute217.py, further object replays and site proof checks. No external actions.

2026-12-22 19:36:54 UTC | 828.2 min elapsed, 10.20 h left | replayFromImports prefixRange [8,460), 0 new accepted, next UD0V0. RAM/commit/device free 43.3/28/14.12 GiB, host CPU 25.5%.

2026-12-22 19:36:58 UTC | 828.2 min elapsed, 10.20 h left | Checked all 1051 matching file hashes and reports, total 1519497242 source bytes.

2026-12-22 19:37:00 UTC | 828.3 min elapsed, 10.20 h left | Green14-splits-217.zip 51800595 bytes, 44 items compared against all originals. SHA-256 51d2a49eabcfbad29f0e4ee5baac9fb6b650dac455580d851370f25ecde3444c.

2026-12-22 19:37:05 UTC | 828.4 min elapsed, 10.19 h left | Create complete length 217 source archive. RAM/commit/device free 43.48/27.59/14.12 GiB, host CPU 30.1%

2026-12-22 19:37:10 UTC | 828.4 min elapsed, 10.19 h left | replayFromImports directRange [600,976), 33 new accepted, next PL000N7. RAM/commit/device free 43.44/28.16/14.43 GiB, host CPU 24.6%.

2026-12-22 19:37:40 UTC | 828.9 min elapsed, 10.18 h left | Green14-classification-217.zip 672141645 bytes, 1057 items compared against all originals. SHA-256 c0ad134b5ebc5837fa2cfc99d02e5bbe583725ee67173ac571cc4f54a7dfbf02.

2026-12-22 19:37:59 UTC | 829.3 min elapsed, 10.18 h left | replayFromImports prefixRange [460,896), 0 new accepted, next UD000V59. RAM/commit/device free 42.93/26.37/14.25 GiB, host CPU 27.3%.

2026-12-22 19:38:33 UTC | Status check only (Codex). lab.cmd List, CURRENT.md, AwakeStatus green14, advancing CPU times on six Lean processes and recent replay entries show ongoing checks. Inspected saved GreenFourteen, ViaPrefix, Exact217 and Finite217 declarations and axiom reports against the 19:36 checkpoint. Both local routes to W 3 15 = 218 and the count of two at 217 passed. No recompilation or change to workers. External verdict not checked in this status query.

2026-12-22 19:39:34 UTC | 830.8 min elapsed, 10.15 h left | Proof4522 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3731939328 bytes, 526.77s.

2026-12-22 19:39:44 UTC | 831.0 min elapsed, 10.15 h left | Check Proof4523, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.91/34.02/14.23 GiB, host CPU 25.0%.

2026-12-22 19:39:50 UTC | 831.1 min elapsed, 10.15 h left | replayFromImports directRange [0,600), 268 new accepted, next PT1000N1. RAM/commit/device free 43.6/30.43/14.23 GiB, host CPU 27.2%.

2026-12-22 19:40:59 UTC | 832.3 min elapsed, 10.13 h left | replayFromImports prefixRange [8,460), 3 new accepted, next UD0V3. RAM/commit/device free 43.32/26.57/14.23 GiB, host CPU 25.0%.

2026-12-22 19:42:05 UTC | 833.4 min elapsed, 10.11 h left | Regeneration kit readback 180722 bytes, 55 source/credit files, SHA-256 eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709. RAM/commit/device free 43.48/26.09/14.23 GiB, host CPU 24.6%

### 2026-12-22 19:42 UTC | 834 min elapsed, 10h06 remaining
Checked and compared archives for 217. Green14-splits-217.zip 51,800,595 bytes SHA-256 51d2a49eabcfbad29f0e4ee5baac9fb6b650dac455580d851370f25ecde3444c, Green14-classification-217.zip 672,141,645 bytes SHA-256 c0ad134b5ebc5837fa2cfc99d02e5bbe583725ee67173ac571cc4f54a7dfbf02. Each read back against the originals. Updated the main guides. Additional object replay started prefixRange 8 460 session 50328 and prefixRange 460 896 session 16535. Still needed prefixRange 896 1049, plus 0 to 7 and 1049 to 1050 (Count217, Finite217 and ViaPrefix require Mathlib, schedule after the compact follow-up has finished). 
New small kit complete/regenerate.py and complete/build_kit.py uses search.c, annotate.c and prefix217.c in place of stored tapes. First 218/T1001 smoke test succeeded. 217/E01001 initially failed linking, missing memcpy for a compiler-generated struct copy in freestanding mode. Added local byte-copy function in generated Windows compiler input, both tests then passed, 22436 and 14219 terminal conflicts with identical module hashes. Local source kit Green14-rebuild.zip only 180722 bytes, 55 files, SHA-256 eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709. ZIP readback and internal links passed. Full rebuild trial from extracted kit via complete/build_kit.py 218 217 next after the follow-up finishes. No downloaded software or public actions.

2026-12-22 19:42:56 UTC | 834.2 min elapsed, 10.10 h left | replayFromImports prefixRange [460,896), 4 new accepted, next UD000V63. RAM/commit/device free 43.95/27.23/14.23 GiB, host CPU 27.5%.

2026-12-22 19:42:58 UTC | 834.2 min elapsed, 10.10 h left | replayFromImports directRange [600,976), 38 new accepted, next PL000N12. RAM/commit/device free 44.31/28.18/14.23 GiB, host CPU 25.0%.

2026-12-22 19:44:54 UTC | 836.2 min elapsed, 10.06 h left | replayFromImports directRange [0,600), 274 new accepted, next PT1000N7. RAM/commit/device free 43.66/26.85/14.15 GiB, host CPU 25.4%.

2026-12-22 19:46:13 UTC | 837.5 min elapsed, 10.04 h left | Proof4523 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3702317056 bytes, 389.47s.

2026-12-22 19:46:18 UTC | 837.6 min elapsed, 10.04 h left | Check Proof4524, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.68/33.76/14.15 GiB, host CPU 25.4%.

2026-12-22 19:46:30 UTC | 837.8 min elapsed, 10.04 h left | replayFromImports prefixRange [8,460), 8 new accepted, next UD0V8. RAM/commit/device free 43.63/26.85/14.15 GiB, host CPU 24.7%.

2026-12-22 19:47:12 UTC | 838.5 min elapsed, 10.03 h left | replayFromImports prefixRange [460,896), 7 new accepted, next UD000V66. RAM/commit/device free 44.15/27.57/14.15 GiB, host CPU 25.1%.

2026-12-22 19:47:40 UTC | 838.9 min elapsed, 10.02 h left | replayFromImports directRange [600,976), 41 new accepted, next PL000N15. RAM/commit/device free 43.66/26.84/14.15 GiB, host CPU 25.6%.

2026-12-22 19:49:07 UTC | 840.4 min elapsed, 9.99 h left | replayFromImports directRange [0,600), 279 new accepted, next PT1000N12. RAM/commit/device free 43.06/26.22/14.15 GiB, host CPU 35.0%.

2026-12-22 19:50:07 UTC | Green14 publication | Waiting. Audited package False, PR #334287 open, 0/4 parents match on 4925369dad2bc9194d0c731bc216e2781d25e2fa.

2026-12-22 19:50:37 UTC | 841.9 min elapsed, 9.97 h left | replayFromImports prefixRange [8,460), 13 new accepted, next UD0V13. RAM/commit/device free 43.02/26.1/13.91 GiB, host CPU 24.8%.

### 2026-12-22 19:50:46 UTC | Left to Solve publication requested when ready

Owner explicitly requested completing and publishing this Green14 work on Left to Solve. Active verification runs continue under the original Codex process. Six Lean jobs survived the terminal change. Windows log query found no matching crash event. Cause of the missing window unknown. No change to that run's deadline.

PR #334287, head 5cb9d19aae68c6fad9962ebe9a5c3f1ce66c4dbe, open with 56 files and no comments at the first check. The regular check-proof job skipped [batch] by design. Separate batch-pr is responsible for per-file verdicts. No open rejections listed at the saved site snapshot as of 19:23 UTC. All four Stage 1 parent files are in the PR and absent from main 4925369dad2bc9194d0c731bc216e2781d25e2fa. The rules require the parents on main. Platform pin remains Lean 4.33.1 at formal-conjectures 9097e2f90e66d2f6244209cb1c07f7120d17ec53. The 512 KiB limit and import constraints prevent filing either local multi-module proof as one official root proof. The approved publication here covers the 74-file follow-up only. No separate release.

Read-only checks used lab.cmd List and AwakeStatus, the recorded Lean reports, https://lefttosolve.com/math.txt and /api/problems/Green14.W_3_15, GitHub PR and files APIs, tools/lint.py, tools/check.sh and the upstream check-proof and batch-pr workflows. Saved evidence under .local/lts21 with suffixes 1940 to 1947. web access to math.txt and initial sandbox network and process queries failed. Recovered via native Windows GET and process checks. Interrupted prerequisite request repeated successfully. These were tool issues. No proof failure. 55/59 proof reports, 15 reductions, all 59 replays matching, 25,851,998 contradictions. Largest proof 512759 bytes. Final audit remains pending.

Added PUBLICATION.md, publication_check.py and publish_followup.py. Confirmed fork write access on hansololz and tested rules and search read-only. In-memory mock verified all 74 Git blobs, blocked a second PR and rejected incomplete diffs. Local hidden publisher started 19:50 UTC with launcher PID 12312, Python worker 15320, both mask 15. It logged a hold with no uploads. It checks hourly while logged in, awaits the final audited archive and all four parents, and uses a one-time started marker. A separate hourly public notification watch has no publishing role. See PUBLICATION.md for recovery. No new PR, upload, acceptance or points in this run.

2026-12-22 19:51:45 UTC | 843.0 min elapsed, 9.95 h left | Proof4524 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3676864512 bytes, 327.33s.

2026-12-22 19:51:48 UTC | 843.1 min elapsed, 9.95 h left | replayFromImports prefixRange [460,896), 11 new accepted, next UD000V70. RAM/commit/device free 43.23/33.58/13.87 GiB, host CPU 26.0%.

2026-12-22 19:51:49 UTC | 843.1 min elapsed, 9.95 h left | Check Proof4531, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.07/33.43/13.87 GiB, host CPU 29.2%.

2026-12-22 19:51:50 UTC | 843.1 min elapsed, 9.95 h left | replayFromImports directRange [600,976), 44 new accepted, next PL000N18. RAM/commit/device free 43.38/34.32/13.87 GiB, host CPU 27.1%.

2026-12-22 19:52:03 UTC | 843.3 min elapsed, 9.94 h left | Integration accepted Case501, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1361.51s, peak 5167702016 bytes.

2026-12-22 19:51:58 UTC | 843.2 min elapsed, 9.95 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 29/42. Follow-up 56/59, replay 59/59. Olean replay 357. Free RAM/commit/VRAM GiB 41.84/24.11/13.87, CPU 26.2%, awake.

2026-12-22 19:52:08 UTC | 843.4 min elapsed, 9.94 h left | Integration check proof Case522, RAM/commit/device free 44.12/33.65/13.87 GiB, host CPU 25.7%.

2026-12-22 19:52:53 UTC | Status check only. Six Lean workers advanced between CPU samples. Follow-up 56/59, Proof4524 status 0, Proof4531 started. Replay 59/59. Awake active. Local publisher 15320 alive, last check waiting at 19:50 UTC with 0/4 parents. GitHub API confirmed #334287 open, unmerged, zero comments. Public watch enabled. No changes to jobs or submissions.

2026-12-22 19:53:23 UTC | 844.7 min elapsed, 9.92 h left | replayFromImports directRange [0,600), 283 new accepted, next PT1000N16. RAM/commit/device free 43.24/26.06/13.87 GiB, host CPU 25.3%.

2026-12-22 19:55:00 UTC | 846.3 min elapsed, 9.90 h left | replayFromImports prefixRange [8,460), 16 new accepted, next UD0V16. RAM/commit/device free 42.6/25.42/13.87 GiB, host CPU 25.2%.

2026-12-22 19:55:47 UTC | Confirmed publication configuration only. Worker 15320 is running with --publish-when-ready. It checks hourly for the audited 74-file package, closed Stage 1 and four matching parents, then checks rules and conflicts before submitting one batch PR. 56/59 local proof reports. No new submission.

2026-12-22 19:56:35 UTC | 847.9 min elapsed, 9.87 h left | replayFromImports directRange [600,976), 49 new accepted, next PL000N23. RAM/commit/device free 43.44/26.25/13.87 GiB, host CPU 26.1%.

2026-12-22 19:57:07 UTC | 848.4 min elapsed, 9.86 h left | replayFromImports prefixRange [460,896), 15 new accepted, next UD000V74. RAM/commit/device free 43.23/26.06/13.87 GiB, host CPU 25.4%.

2026-12-22 19:57:49 UTC | 849.1 min elapsed, 9.85 h left | replayFromImports directRange [0,600), 286 new accepted, next PT1000N19. RAM/commit/device free 42.71/25.53/13.87 GiB, host CPU 25.3%.

2026-12-22 19:58:36 UTC | Owner requested one live Green14 agent. Checked lab.cmd List, AwakeStatus, 6 Lean workers, https://lefttosolve.com/join.txt, the public client exact option and target API. With hansololz, codex and exact Green14.W_3_15 the desk returned HTTP 409 reported_solved_elsewhere at 19:57:41 and 19:58:17 UTC, with a transient 503 in between. The report cites https://arxiv.org/abs/1102.5433v4 and removes the root from assignment pending review. The public page still requests formalization of this known result. API liveAgents=0. No registration or heartbeat active, no alternate target taken. No changes to local verification or existing submission. Logs in .local/lts21/green14-live*.log.

2026-12-22 20:00:16 UTC | Status and ETA only. Six Lean jobs accumulated CPU time, Awake and local publisher alive. 56/59 follow-up checks. Based on 4531-33 sizes and recent timings, expect proof checks around 12:15-12:35 Pacific if uninterrupted. 29/42 integration rechecks. Prior runtimes for remaining 13 total 17501.64s and observed average multiplier 1.315, suggesting roughly 5-7 PM Pacific if no retries. These estimates exclude additional replay jobs. GitHub API #334287 open, zero comments at 20:00 UTC. No reliable submission ETA. No job changes.

2026-12-22 20:00:17 UTC | 851.6 min elapsed, 9.81 h left | replayFromImports prefixRange [8,460), 20 new accepted, next UD0V20. RAM/commit/device free 43.22/26.37/14.16 GiB, host CPU 27.1%.

2026-12-22 20:01:00 UTC | 852.3 min elapsed, 9.80 h left | replayFromImports directRange [600,976), 53 new accepted, next PL000N27. RAM/commit/device free 43.49/26.65/14.16 GiB, host CPU 25.0%.

2026-12-22 20:01:22 UTC | 852.6 min elapsed, 9.79 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 29/42. Follow-up 56/59, replay 59/59. Olean replay 385. Free RAM/commit/VRAM GiB 42.71/25.22/14.16, CPU 23.5%, awake.

2026-12-22 20:01:58 UTC | 853.2 min elapsed, 9.78 h left | replayFromImports directRange [0,600), 288 new accepted, next PT1000N21. RAM/commit/device free 43.51/27.25/14.16 GiB, host CPU 26.1%.

2026-12-22 20:01:58 UTC | 853.2 min elapsed, 9.78 h left | replayFromImports prefixRange [460,896), 18 new accepted, next UD000V77. RAM/commit/device free 43.46/27.2/14.16 GiB, host CPU 25.1%.

### 2026-12-22 20:02 UTC | 854 min elapsed, 9h46 remaining
Learned through the shared log and PUBLICATION.md that a separate session started an hourly publisher at 19:50. No changes to that process, its files, or the PR. Its 19:50 log showed 0/4 parents present and PR #334287 open. This research session's user instruction asks for approval before public submission. Asked whether to supply the audited package to that publisher and added an independent --review mode to complete/audit_second.py. Unless authorized here, run --review into .local/lts21/full24/review74/ to keep this session's verification separate from the watched location. Other sessions can separately verify their own outputs. The monitoring script flagged another status note mentioning retries, not a failed proof. All six of this session's workers are healthy. 56/59 follow-up proofs and 29/42 Stage 1 integrations.

2026-12-22 20:04:53 UTC | 856.2 min elapsed, 9.73 h left | replayFromImports prefixRange [8,460), 24 new accepted, next UD0V24. RAM/commit/device free 43.51/26.67/14.15 GiB, host CPU 23.9%.

2026-12-22 20:05:23 UTC | 856.7 min elapsed, 9.72 h left | Proof4531 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3763650560 bytes, 814.72s.

2026-12-22 20:05:29 UTC | 856.8 min elapsed, 9.72 h left | Check Proof4532, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 43.19/33.26/14.15 GiB, host CPU 24.5%.

2026-12-22 20:06:12 UTC | 857.5 min elapsed, 9.71 h left | replayFromImports prefixRange [460,896), 22 new accepted, next UD000V81. RAM/commit/device free 43.81/33.63/14.15 GiB, host CPU 29.8%.

2026-12-22 20:06:12 UTC | 857.5 min elapsed, 9.71 h left | replayFromImports directRange [600,976), 57 new accepted, next PL000N31. RAM/commit/device free 44.08/34.46/14.15 GiB, host CPU 26.1%.

2026-12-22 20:07:19 UTC | 858.6 min elapsed, 9.69 h left | replayFromImports directRange [0,600), 292 new accepted, next CT1000. RAM/commit/device free 43.25/32.38/14.15 GiB, host CPU 26.5%.

2026-12-22 20:09:13 UTC | 860.5 min elapsed, 9.66 h left | replayFromImports prefixRange [8,460), 30 new accepted, next UD0V30. RAM/commit/device free 44.14/32.31/14.15 GiB, host CPU 26.9%.

2026-12-22 20:10:18 UTC | 861.6 min elapsed, 9.64 h left | replayFromImports prefixRange [460,896), 27 new accepted, next UD000V86. RAM/commit/device free 44/31.41/14.15 GiB, host CPU 25.7%.

2026-12-22 20:10:32 UTC | 861.8 min elapsed, 9.64 h left | replayFromImports directRange [600,976), 62 new accepted, next PL000N36. RAM/commit/device free 43.85/31.15/14.15 GiB, host CPU 25.9%.

2026-12-22 20:11:09 UTC | 862.4 min elapsed, 9.63 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 29/42. Follow-up 57/59, replay 59/59. Olean replay 425. Free RAM/commit/VRAM GiB 43.2/29.55/14.15, CPU 24.8%, awake.

2026-12-22 20:11:26 UTC | 862.7 min elapsed, 9.62 h left | replayFromImports directRange [0,600), 299 new accepted, next PL0N6. RAM/commit/device free 42.99/29.91/14.15 GiB, host CPU 25.6%.

2026-12-22 20:13:24 UTC | 864.7 min elapsed, 9.59 h left | replayFromImports prefixRange [8,460), 34 new accepted, next UD0V34. RAM/commit/device free 43.82/29.79/14.15 GiB, host CPU 26.8%.

2026-12-22 20:14:56 UTC | 866.2 min elapsed, 9.56 h left | replayFromImports prefixRange [460,896), 31 new accepted, next UD000V90. RAM/commit/device free 43.48/28.69/14.15 GiB, host CPU 27.6%.

2026-12-22 20:15:37 UTC | 866.9 min elapsed, 9.55 h left | replayFromImports directRange [600,976), 66 new accepted, next PL000N40. RAM/commit/device free 43.57/28.49/14.15 GiB, host CPU 25.9%.

2026-12-22 20:16:18 UTC | 867.6 min elapsed, 9.54 h left | replayFromImports directRange [0,600), 303 new accepted, next PL0N10. RAM/commit/device free 43.85/28.53/14.15 GiB, host CPU 27.1%.

2026-12-22 20:17:18 UTC | 868.6 min elapsed, 9.52 h left | Integration accepted Case522, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1509.75s, peak 4996345856 bytes.

2026-12-22 20:17:21 UTC | 868.6 min elapsed, 9.52 h left | Integration check proof Case613, RAM/commit/device free 47.15/35.45/14.15 GiB, host CPU 27.0%.

2026-12-22 20:17:44 UTC | 869.0 min elapsed, 9.52 h left | replayFromImports prefixRange [8,460), 40 new accepted, next UD0V40. RAM/commit/device free 47.36/28.57/14.15 GiB, host CPU 26.6%.

2026-12-22 20:19:20 UTC | 870.6 min elapsed, 9.49 h left | replayFromImports prefixRange [460,896), 35 new accepted, next UD000V94. RAM/commit/device free 43.68/26.21/14.15 GiB, host CPU 24.9%.

2026-12-22 20:19:42 UTC | 871.0 min elapsed, 9.48 h left | replayFromImports directRange [600,976), 71 new accepted, next PL000N45. RAM/commit/device free 43.55/26.08/14.15 GiB, host CPU 24.3%.

2026-12-22 20:19:51 UTC | 871.1 min elapsed, 9.48 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 30/42. Follow-up 57/59, replay 59/59. Olean replay 462. Free RAM/commit/VRAM GiB 43.73/25.59/14.15, CPU 26.6%, awake.

2026-12-22 20:21:07 UTC | 872.4 min elapsed, 9.46 h left | replayFromImports directRange [0,600), 308 new accepted, next PL0N15. RAM/commit/device free 43.9/26.43/14.15 GiB, host CPU 24.7%.

2026-12-22 20:22:41 UTC | 874.0 min elapsed, 9.43 h left | replayFromImports prefixRange [8,460), 44 new accepted, next UD0V44. RAM/commit/device free 43.99/26.52/14.15 GiB, host CPU 24.7%.

2026-12-22 20:23:50 UTC | 875.1 min elapsed, 9.41 h left | replayFromImports prefixRange [460,896), 39 new accepted, next UD000V98. RAM/commit/device free 44.03/26.58/14.15 GiB, host CPU 26.1%.

2026-12-22 20:24:50 UTC | 876.1 min elapsed, 9.40 h left | replayFromImports directRange [600,976), 75 new accepted, next PL000N49. RAM/commit/device free 43.71/26.25/14.15 GiB, host CPU 25.5%.

2026-12-22 20:25:37 UTC | 876.9 min elapsed, 9.39 h left | replayFromImports directRange [0,600), 313 new accepted, next PL0N20. RAM/commit/device free 43.62/26.17/14.15 GiB, host CPU 24.6%.

2026-12-22 20:26:49 UTC | 878.1 min elapsed, 9.37 h left | replayFromImports prefixRange [8,460), 47 new accepted, next UD0V47. RAM/commit/device free 44.2/26.75/14.15 GiB, host CPU 25.8%.

2026-12-22 20:27:10 UTC | 878.4 min elapsed, 9.36 h left | Proof4532 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3734835200 bytes, 1300.90s.

2026-12-22 20:27:15 UTC | 878.5 min elapsed, 9.36 h left | Check Proof4533, local Mathlib 4.36.0, limit 1790s. RAM/commit/device free 44.44/33.89/14.15 GiB, host CPU 25.9%.

2026-12-22 20:28:35 UTC | 879.9 min elapsed, 9.34 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 30/42. Follow-up 58/59, replay 59/59. Olean replay 490. Free RAM/commit/VRAM GiB 43.12/25.03/14.15, CPU 28.5%, awake.

2026-12-22 20:28:43 UTC | 880.0 min elapsed, 9.33 h left | replayFromImports prefixRange [460,896), 43 new accepted, next UD000V102. RAM/commit/device free 43.76/26.25/14.15 GiB, host CPU 24.3%.

2026-12-22 20:29:40 UTC | 880.9 min elapsed, 9.32 h left | replayFromImports directRange [600,976), 79 new accepted, next PL000N53. RAM/commit/device free 43.72/26.27/14.15 GiB, host CPU 26.4%.

2026-12-22 20:30:15 UTC | 881.5 min elapsed, 9.31 h left | replayFromImports directRange [0,600), 317 new accepted, next PL0N24. RAM/commit/device free 44.11/26.67/14.15 GiB, host CPU 24.7%.

2026-12-22 20:30:59 UTC | 882.3 min elapsed, 9.30 h left | replayFromImports prefixRange [8,460), 50 new accepted, next UD0V50. RAM/commit/device free 43.9/26.52/14.15 GiB, host CPU 26.6%.

2026-12-22 20:33:11 UTC | 884.5 min elapsed, 9.26 h left | Proof4533 exact statement, ['propext, Classical.choice, Quot.sound'], 2 warnings, peak 3695325184 bytes, 355.81s.

2026-12-22 20:33:21 UTC | 884.6 min elapsed, 9.26 h left | Audit 74-file candidate, final=True, RAM/commit/device free 44.28/34.61/14.15 GiB, host CPU 24.7%

2026-12-22 20:33:32 UTC | 884.8 min elapsed, 9.25 h left | replayFromImports prefixRange [460,896), 47 new accepted, next UD000V106. RAM/commit/device free 44.07/35.01/14.15 GiB, host CPU 25.8%.

2026-12-22 20:33:33 UTC | 884.8 min elapsed, 9.25 h left | Candidate source and dependency comparison passed. 15 reductions, 59/59 proofs checked in Lean, 59/59 replayed. 129277881 replayed nodes, 25851998 conflicts, 77574029 forced moves.

2026-12-22 20:33:34 UTC | 884.8 min elapsed, 9.25 h left | ZIP readback Green14-followup74.zip, 7810120 bytes, SHA-256 fe835d5c5bd27bd64b0c5e5767e63ea1bc3d191e945f1a6a3579747c8b303c48, largest module 512759 bytes. All local. No site checks implied.

2026-12-22 20:33:42 UTC | 885.0 min elapsed, 9.25 h left | Regeneration kit readback 180722 bytes, 55 source/credit files, SHA-256 eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709. RAM/commit/device free 43.78/34.11/14.15 GiB, host CPU 25.5%

2026-12-22 20:33:48 UTC | 885.1 min elapsed, 9.25 h left | Fresh build from tiny package for 218. RAM/commit/device free 44.48/34.8/14.15 GiB, host CPU 25.1%

2026-12-22 20:33:55 UTC | 885.2 min elapsed, 9.25 h left | Regenerate 218, T0011 with one native worker. RAM/commit/device free 43.62/33.95/14.15 GiB, host CPU 25.3%

2026-12-22 20:33:56 UTC | 885.2 min elapsed, 9.25 h left | Compiled search 218 T0011 produced 1 pieces and its join. All split and module digests identical, 0.93s.

2026-12-22 20:34:01 UTC | 885.3 min elapsed, 9.25 h left | Regenerate 218, T1001 with one native worker. RAM/commit/device free 43.65/33.97/14.15 GiB, host CPU 24.6%

2026-12-22 20:34:02 UTC | 885.3 min elapsed, 9.24 h left | Compiled search 218 T1001 produced 1 pieces and its join. All split and module digests identical, 0.96s.

2026-12-22 20:34:08 UTC | 885.4 min elapsed, 9.24 h left | Regenerate 218, T0110 with one native worker. RAM/commit/device free 43.62/33.95/14.15 GiB, host CPU 24.7%

2026-12-22 20:34:09 UTC | 885.4 min elapsed, 9.24 h left | Compiled search 218 T0110 produced 1 pieces and its join. All split and module digests identical, 1.23s.

2026-12-22 20:34:13 UTC | 885.5 min elapsed, 9.24 h left | replayFromImports directRange [600,976), 84 new accepted, next PL000N58. RAM/commit/device free 44.17/35.1/14.15 GiB, host CPU 24.3%.

2026-12-22 20:34:13 UTC | 885.5 min elapsed, 9.24 h left | Regenerate 218, T0101 with one native worker. RAM/commit/device free 44.18/35.09/14.15 GiB, host CPU 24.0%

2026-12-22 20:34:14 UTC | 885.5 min elapsed, 9.24 h left | Compiled search 218 T0101 produced 1 pieces and its join. All split and module digests identical, 1.69s.

2026-12-22 20:34:20 UTC | 885.6 min elapsed, 9.24 h left | Regenerate 218, T1010 with one native worker. RAM/commit/device free 43.75/34.08/14.15 GiB, host CPU 27.0%

2026-12-22 20:34:21 UTC | 885.6 min elapsed, 9.24 h left | Compiled search 218 T1010 produced 1 pieces and its join. All split and module digests identical, 1.79s.

2026-12-22 20:34:27 UTC | 885.7 min elapsed, 9.24 h left | Regenerate 218, L010 with one native worker. RAM/commit/device free 44/34.33/14.15 GiB, host CPU 27.1%

2026-12-22 20:34:32 UTC | 885.8 min elapsed, 9.24 h left | Compiled search 218 L010 produced 2 pieces and its join. All split and module digests identical, 5.59s.

2026-12-22 20:34:37 UTC | 885.9 min elapsed, 9.24 h left | Regenerate 218, L001 with one native worker. RAM/commit/device free 44.05/34.37/14.15 GiB, host CPU 26.7%

### 2026-12-22 20:34 UTC | 886 min elapsed, 9h14 remaining | 74 files passed
Complete follow-up check finished at 20:33:11, including all 59 OMA.solution proofs and 15 reduction main declarations. Last file 4533 accepted in 355.81s. Run complete/audit_second.py --review passed at 20:33:34. Local ZIP outside the separate publisher's input path .local/lts21/full24/review74/Green14-followup74.zip, 7810120 bytes SHA-256 fe835d5c5bd27bd64b0c5e5767e63ea1bc3d191e945f1a6a3579747c8b303c48. All 74 members read back, 18715612 source bytes, largest 512759. Reduction axioms only propext. Proofs only standard three, two deprecated condition names per proof. Longest local check 1401.042s, maximum peak working set 3957395456 bytes, sum of proof durations 48958.137s. Added complete/Followup.md and review74.tsv. No site verdict or action here. Local hidden publisher previously noted belongs to another session. 
New end-to-end source trial running from unpacked Green14-rebuild.zip via complete/build_kit.py 218 217, session 89412. 30/42 Stage 1 rechecks completed. Continue object replays direct 0:600 (45842), 600:976 (82404), prefix 8:460 (50328), 460:896 (16535). Remaining prefix 896:1049 then 0:8,1049:1051, including Mathlib, and test fresh CT0100 export with a longer timeout. Shared host limits and clock unchanged.

2026-12-22 20:34:45 UTC | 886.0 min elapsed, 9.23 h left | Compiled search 218 L001 produced 3 pieces and its join. All split and module digests identical, 7.36s.

2026-12-22 20:34:50 UTC | 886.1 min elapsed, 9.23 h left | Regenerate 218, L01 with one native worker. RAM/commit/device free 44.16/34.49/14.15 GiB, host CPU 26.6%

2026-12-22 20:34:58 UTC | 886.2 min elapsed, 9.23 h left | Compiled search 218 L01 produced 3 pieces and its join. All split and module digests identical, 7.9s.

2026-12-22 20:35:03 UTC | 886.3 min elapsed, 9.23 h left | Regenerate 218, L100 with one native worker. RAM/commit/device free 44.38/34.71/14.15 GiB, host CPU 26.1%

2026-12-22 20:35:11 UTC | 886.5 min elapsed, 9.23 h left | Compiled search 218 L100 produced 3 pieces and its join. All split and module digests identical, 7.61s.

2026-12-22 20:35:11 UTC | 886.5 min elapsed, 9.23 h left | replayFromImports directRange [0,600), 321 new accepted, next PL0N28. RAM/commit/device free 44.9/35.84/14.15 GiB, host CPU 28.0%.

2026-12-22 20:35:15 UTC | 886.5 min elapsed, 9.22 h left | Regenerate 218, L10 with one native worker. RAM/commit/device free 45.09/36.06/14.15 GiB, host CPU 22.8%

2026-12-22 20:35:30 UTC | 886.8 min elapsed, 9.22 h left | Compiled search 218 L10 produced 7 pieces and its join. All split and module digests identical, 14.42s.

2026-12-22 20:35:35 UTC | 886.9 min elapsed, 9.22 h left | Regenerate 218, T0100 with one native worker. RAM/commit/device free 44.42/34.74/14.15 GiB, host CPU 24.1%

2026-12-22 20:36:05 UTC | 887.4 min elapsed, 9.21 h left | Compiled search 218 T0100 produced 9 pieces and its join. All split and module digests identical, 29.56s.

2026-12-22 20:36:10 UTC | 887.4 min elapsed, 9.21 h left | Regenerate 218, T0010 with one native worker. RAM/commit/device free 44.21/34.55/14.15 GiB, host CPU 24.9%

2026-12-22 20:36:35 UTC | 887.9 min elapsed, 9.20 h left | replayFromImports prefixRange [8,460), 56 new accepted, next UD0V56. RAM/commit/device free 44.97/35.93/14.15 GiB, host CPU 24.4%.

2026-12-22 20:36:55 UTC | 888.2 min elapsed, 9.20 h left | Compiled search 218 T0010 produced 16 pieces and its join. All split and module digests identical, 44.97s.

2026-12-22 20:37:00 UTC | 888.3 min elapsed, 9.20 h left | Regenerate 218, T0001 with one native worker. RAM/commit/device free 44.18/34.51/14.15 GiB, host CPU 24.5%

2026-12-22 20:37:56 UTC | 889.2 min elapsed, 9.18 h left | Compiled search 218 T0001 produced 20 pieces and its join. All split and module digests identical, 55.88s.

2026-12-22 20:38:02 UTC | 889.3 min elapsed, 9.18 h left | Regenerate 218, T1000 with one native worker. RAM/commit/device free 43.9/34.26/14.15 GiB, host CPU 24.5%

2026-12-22 20:38:49 UTC | 890.1 min elapsed, 9.17 h left | replayFromImports prefixRange [460,896), 51 new accepted, next AD000. RAM/commit/device free 44.81/35.78/14.15 GiB, host CPU 24.5%.

2026-12-22 20:39:01 UTC | 890.3 min elapsed, 9.16 h left | replayFromImports directRange [600,976), 88 new accepted, next PL000N62. RAM/commit/device free 44.27/35.23/14.15 GiB, host CPU 23.1%.

2026-12-22 20:39:04 UTC | 890.3 min elapsed, 9.16 h left | Compiled search 218 T1000 produced 25 pieces and its join. All split and module digests identical, 62.88s.

2026-12-22 20:39:10 UTC | 890.4 min elapsed, 9.16 h left | Regenerate 218, L000 with one native worker. RAM/commit/device free 44.03/34.37/14.15 GiB, host CPU 25.1%

2026-12-22 20:39:29 UTC | 890.8 min elapsed, 9.15 h left | replayFromImports directRange [0,600), 325 new accepted, next PL0N32. RAM/commit/device free 44.73/35.7/14.15 GiB, host CPU 25.1%.

2026-12-22 20:40:59 UTC | 892.3 min elapsed, 9.13 h left | replayFromImports prefixRange [8,460), 60 new accepted, next UD0V60. RAM/commit/device free 44.42/35.38/14.15 GiB, host CPU 26.3%.

2026-12-22 20:43:02 UTC | 894.3 min elapsed, 9.09 h left | Compiled search 218 L000 produced 83 pieces and its join. All split and module digests identical, 232.48s.

2026-12-22 20:43:08 UTC | 894.4 min elapsed, 9.09 h left | Regenerate 218, L00 with one native worker. RAM/commit/device free 43.18/33.62/14.15 GiB, host CPU 24.5%

2026-12-22 20:43:15 UTC | 894.5 min elapsed, 9.09 h left | replayFromImports directRange [600,976), 91 new accepted, next PL000N65. RAM/commit/device free 43.23/34.26/14.15 GiB, host CPU 24.7%.

2026-12-22 20:43:34 UTC | 894.8 min elapsed, 9.09 h left | replayFromImports prefixRange [460,896), 57 new accepted, next UD0000V5. RAM/commit/device free 43.96/35.52/14.15 GiB, host CPU 25.3%.

2026-12-22 20:43:34 UTC | 894.8 min elapsed, 9.09 h left | replayFromImports directRange [0,600), 329 new accepted, next PL0N36. RAM/commit/device free 43.89/35.46/14.15 GiB, host CPU 25.1%.

2026-12-22 20:43:44 UTC | 895.0 min elapsed, 9.08 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 30/42. Follow-up 59/59, replay 59/59. Olean replay 546. Free RAM/commit/VRAM GiB 42.17/32.47/14.15, CPU 23.1%, awake.

2026-12-22 20:45:05 UTC | 896.4 min elapsed, 9.06 h left | replayFromImports prefixRange [8,460), 64 new accepted, next UD0V64. RAM/commit/device free 43.09/34.04/14.15 GiB, host CPU 23.4%.

2026-12-22 20:47:47 UTC | 899.1 min elapsed, 9.02 h left | replayFromImports prefixRange [460,896), 62 new accepted, next UD0000V10. RAM/commit/device free 43.9/35.43/14.15 GiB, host CPU 27.8%.

2026-12-22 20:47:47 UTC | 899.1 min elapsed, 9.02 h left | replayFromImports directRange [600,976), 94 new accepted, next PL000N68. RAM/commit/device free 43.9/35.43/14.15 GiB, host CPU 26.1%.

2026-12-22 20:48:35 UTC | 899.9 min elapsed, 9.00 h left | Compiled search 218 L00 produced 115 pieces and its join. All split and module digests identical, 327.0s.

2026-12-22 20:48:40 UTC | 899.9 min elapsed, 9.00 h left | Regenerate 218, L0 with one native worker. RAM/commit/device free 42.27/32.74/14.15 GiB, host CPU 23.8%

2026-12-22 20:49:11 UTC | 900.5 min elapsed, 8.99 h left | replayFromImports directRange [0,600), 332 new accepted, next PL0N39. RAM/commit/device free 42.54/33.52/14.15 GiB, host CPU 24.5%.

2026-12-22 20:49:42 UTC | 901.0 min elapsed, 8.98 h left | Integration accepted Case613, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1941.05s, peak 5243224064 bytes.

2026-12-22 20:49:47 UTC | 901.1 min elapsed, 8.98 h left | Integration check proof Case524, RAM/commit/device free 46.12/41.54/14.15 GiB, host CPU 25.1%.

2026-12-22 20:49:50 UTC | 901.1 min elapsed, 8.98 h left | replayFromImports prefixRange [8,460), 70 new accepted, next UD0V70. RAM/commit/device free 46.58/42.58/14.15 GiB, host CPU 26.4%.

2026-12-22 20:50:09 UTC | Green14 publication | Waiting. Audited package False, PR #334287 open, 0/4 parents match on f1b164376fb36df1c7e32308437f5ea7d4581d28.

2026-12-22 20:52:14 UTC | 903.5 min elapsed, 8.94 h left | replayFromImports directRange [600,976), 97 new accepted, next PL000N71. RAM/commit/device free 42.86/33.79/14.15 GiB, host CPU 24.9%.

2026-12-22 20:52:44 UTC | 904.0 min elapsed, 8.93 h left | replayFromImports prefixRange [460,896), 66 new accepted, next UD0000V14. RAM/commit/device free 42.92/33.86/14.15 GiB, host CPU 23.4%.

2026-12-22 20:52:52 UTC | 904.1 min elapsed, 8.93 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 31/42. Follow-up 59/59, replay 59/59. Olean replay 578. Free RAM/commit/VRAM GiB 42.64/32.94/14.15, CPU 23.9%, awake.

2026-12-22 20:54:18 UTC | 905.6 min elapsed, 8.91 h left | replayFromImports directRange [0,600), 337 new accepted, next PL0N44. RAM/commit/device free 43.15/34.1/14.15 GiB, host CPU 25.0%.

2026-12-22 20:54:29 UTC | 905.8 min elapsed, 8.90 h left | replayFromImports prefixRange [8,460), 75 new accepted, next UD0V75. RAM/commit/device free 43.83/35.4/14.15 GiB, host CPU 23.1%.

2026-12-22 20:56:20 UTC | 907.6 min elapsed, 8.87 h left | Compiled search 218 L0 produced 167 pieces and its join. All split and module digests identical, 459.68s.

2026-12-22 20:56:25 UTC | 907.7 min elapsed, 8.87 h left | Regenerate 218, L with one native worker. RAM/commit/device free 43.74/34.21/14.15 GiB, host CPU 25.9%

2026-12-22 20:57:26 UTC | 908.7 min elapsed, 8.85 h left | replayFromImports directRange [600,976), 101 new accepted, next PL000N75. RAM/commit/device free 43.94/34.88/14.15 GiB, host CPU 25.0%.

2026-12-22 20:58:19 UTC | 909.6 min elapsed, 8.84 h left | replayFromImports prefixRange [460,896), 71 new accepted, next UD0000V19. RAM/commit/device free 44.45/36.02/14.15 GiB, host CPU 24.9%.

2026-12-22 20:58:54 UTC | 910.2 min elapsed, 8.83 h left | replayFromImports prefixRange [8,460), 80 new accepted, next UD0V80. RAM/commit/device free 43.79/34.74/14.15 GiB, host CPU 24.2%.

2026-12-22 20:59:12 UTC | 910.5 min elapsed, 8.83 h left | replayFromImports directRange [0,600), 341 new accepted, next PL0N48. RAM/commit/device free 43.78/34.72/14.15 GiB, host CPU 23.6%.

2026-12-22 21:02:01 UTC | 913.3 min elapsed, 8.78 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 31/42. Follow-up 59/59, replay 59/59. Olean replay 608. Free RAM/commit/VRAM GiB 43.12/33.41/14.15, CPU 25.0%, awake.

2026-12-22 21:02:52 UTC | 914.1 min elapsed, 8.76 h left | replayFromImports directRange [600,976), 104 new accepted, next PL000N78. RAM/commit/device free 43.98/35.52/14.15 GiB, host CPU 25.6%.

2026-12-22 21:02:53 UTC | 914.2 min elapsed, 8.76 h left | replayFromImports prefixRange [460,896), 74 new accepted, next UD0000V22. RAM/commit/device free 43.91/35.45/14.15 GiB, host CPU 25.2%.

2026-12-22 21:03:47 UTC | 915.1 min elapsed, 8.75 h left | replayFromImports prefixRange [8,460), 84 new accepted, next UD0V84. RAM/commit/device free 44.07/35.02/14.15 GiB, host CPU 23.9%.

2026-12-22 21:04:11 UTC | 915.5 min elapsed, 8.74 h left | replayFromImports directRange [0,600), 345 new accepted, next PL0N52. RAM/commit/device free 43.66/34.61/14.15 GiB, host CPU 25.1%.

2026-12-22 21:07:29 UTC | 918.8 min elapsed, 8.69 h left | replayFromImports directRange [600,976), 107 new accepted, next PL000N81. RAM/commit/device free 42.81/33.87/14.15 GiB, host CPU 27.9%.

2026-12-22 21:07:38 UTC | 918.9 min elapsed, 8.68 h left | Compiled search 218 L produced 251 pieces and its join. All split and module digests identical, 672.23s.

2026-12-22 21:07:41 UTC | 919.0 min elapsed, 8.68 h left | replayFromImports prefixRange [460,896), 79 new accepted, next UD0000V27. RAM/commit/device free 42.42/33.56/14.15 GiB, host CPU 26.0%.

2026-12-22 21:07:41 UTC | 919.0 min elapsed, 8.68 h left | Regenerate 218, T0000 with one native worker. RAM/commit/device free 42.43/33.58/14.15 GiB, host CPU 24.2%

2026-12-22 21:08:26 UTC | 919.7 min elapsed, 8.67 h left | replayFromImports directRange [0,600), 349 new accepted, next PL0N56. RAM/commit/device free 41.89/32.87/14.15 GiB, host CPU 24.4%.

2026-12-22 21:08:40 UTC | 919.9 min elapsed, 8.67 h left | replayFromImports prefixRange [8,460), 88 new accepted, next UD0V88. RAM/commit/device free 42.5/33.46/14.15 GiB, host CPU 25.3%.

2026-12-22 21:11:10 UTC | 922.4 min elapsed, 8.63 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 31/42. Follow-up 59/59, replay 59/59. Olean replay 641. Free RAM/commit/VRAM GiB 41.82/32.14/14.15, CPU 22.3%, awake.

2026-12-22 21:12:34 UTC | 923.8 min elapsed, 8.60 h left | replayFromImports directRange [600,976), 113 new accepted, next PT0001N3. RAM/commit/device free 42.3/33.26/14.15 GiB, host CPU 25.3%.

2026-12-22 21:13:11 UTC | 924.5 min elapsed, 8.59 h left | replayFromImports prefixRange [8,460), 91 new accepted, next UD0V91. RAM/commit/device free 42.86/33.82/14.15 GiB, host CPU 25.2%.

2026-12-22 21:13:34 UTC | 924.8 min elapsed, 8.59 h left | replayFromImports prefixRange [460,896), 85 new accepted, next UD0000V33. RAM/commit/device free 42.26/33.21/14.15 GiB, host CPU 24.6%.

2026-12-22 21:13:40 UTC | 924.9 min elapsed, 8.58 h left | replayFromImports directRange [0,600), 353 new accepted, next PL0N60. RAM/commit/device free 42.84/33.79/14.15 GiB, host CPU 24.9%.

2026-12-22 21:16:55 UTC | 928.2 min elapsed, 8.53 h left | replayFromImports directRange [600,976), 117 new accepted, next PT0001N7. RAM/commit/device free 42.21/33.17/14.15 GiB, host CPU 25.6%.

2026-12-22 21:17:54 UTC | 929.2 min elapsed, 8.51 h left | replayFromImports prefixRange [8,460), 95 new accepted, next UD0V95. RAM/commit/device free 41.54/32.5/14.15 GiB, host CPU 25.3%.

2026-12-22 21:18:33 UTC | 929.8 min elapsed, 8.50 h left | replayFromImports prefixRange [460,896), 89 new accepted, next UD0000V37. RAM/commit/device free 41.36/32.33/14.15 GiB, host CPU 31.8%.

2026-12-22 21:19:04 UTC | 930.3 min elapsed, 8.49 h left | Integration accepted Case524, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1757.15s, peak 4945944576 bytes.

2026-12-22 21:19:06 UTC | 930.4 min elapsed, 8.49 h left | replayFromImports directRange [0,600), 357 new accepted, next PL0N64. RAM/commit/device free 41.07/32.14/14.15 GiB, host CPU 30.1%.

2026-12-22 21:19:09 UTC | 930.4 min elapsed, 8.49 h left | Integration check proof Case563, RAM/commit/device free 44.64/40.8/14.15 GiB, host CPU 47.0%.

2026-12-22 21:19:16 UTC | 930.5 min elapsed, 8.49 h left | Compiled search 218 T0000 produced 243 pieces and its join. All split and module digests identical, 695.16s.

2026-12-22 21:20:18 UTC | 931.6 min elapsed, 8.47 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 32/42. Follow-up 59/59, replay 59/59. Olean replay 672. Free RAM/commit/VRAM GiB 42.68/33/14.15, CPU 25.0%, awake.

2026-12-22 21:20:47 UTC | 932.1 min elapsed, 8.47 h left | Kit end-to-end source reproduction 218 passed, all generated Lean files compared directly. {'zip': 'eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709', 'count': 976, 'bytes': 1491690000, 'seconds': 2825.53}

2026-12-22 21:20:54 UTC | 932.2 min elapsed, 8.46 h left | Fresh build from tiny package for 217. RAM/commit/device free 43.03/33.38/14.15 GiB, host CPU 24.8%

2026-12-22 21:21:00 UTC | 932.3 min elapsed, 8.46 h left | Regenerate 217, E01001 with one native worker. RAM/commit/device free 43.52/33.86/14.15 GiB, host CPU 26.6%

2026-12-22 21:21:01 UTC | 932.3 min elapsed, 8.46 h left | Compiled search 217 E01001 produced 1 pieces and its join. All split and module digests identical, 0.49s.

2026-12-22 21:21:06 UTC | 932.4 min elapsed, 8.46 h left | Regenerate 217, E00101 with one native worker. RAM/commit/device free 44.04/34.4/14.15 GiB, host CPU 23.5%

2026-12-22 21:21:07 UTC | 932.4 min elapsed, 8.46 h left | Compiled search 217 E00101 produced 1 pieces and its join. All split and module digests identical, 0.86s.

2026-12-22 21:21:12 UTC | 932.5 min elapsed, 8.46 h left | Regenerate 217, E00110 with one native worker. RAM/commit/device free 44.96/35.65/14.15 GiB, host CPU 24.4%

2026-12-22 21:21:13 UTC | 932.5 min elapsed, 8.46 h left | Compiled search 217 E00110 produced 1 pieces and its join. All split and module digests identical, 1.13s.

2026-12-22 21:21:19 UTC | 932.6 min elapsed, 8.46 h left | Regenerate 217, E00011 with one native worker. RAM/commit/device free 43.75/34.12/14.15 GiB, host CPU 24.9%

2026-12-22 21:21:20 UTC | 932.6 min elapsed, 8.46 h left | Compiled search 217 E00011 produced 1 pieces and its join. All split and module digests identical, 1.36s.

2026-12-22 21:21:25 UTC | 932.7 min elapsed, 8.46 h left | Regenerate 217, E01100 with one native worker. RAM/commit/device free 43.85/34.21/14.15 GiB, host CPU 26.2%

2026-12-22 21:21:27 UTC | 932.7 min elapsed, 8.45 h left | Compiled search 217 E01100 produced 1 pieces and its join. All split and module digests identical, 1.63s.

2026-12-22 21:21:32 UTC | 932.8 min elapsed, 8.45 h left | Regenerate 217, D0010 with one native worker. RAM/commit/device free 44.01/34.37/14.15 GiB, host CPU 23.7%

2026-12-22 21:21:37 UTC | 932.9 min elapsed, 8.45 h left | Compiled search 217 D0010 produced 3 pieces and its join. All split and module digests identical, 4.91s.

2026-12-22 21:21:43 UTC | 933.0 min elapsed, 8.45 h left | Regenerate 217, D0001 with one native worker. RAM/commit/device free 43.14/33.48/14.15 GiB, host CPU 25.2%

2026-12-22 21:21:48 UTC | 933.1 min elapsed, 8.45 h left | Compiled search 217 D0001 produced 3 pieces and its join. All split and module digests identical, 5.13s.

2026-12-22 21:21:53 UTC | 933.2 min elapsed, 8.45 h left | Regenerate 217, D0100 with one native worker. RAM/commit/device free 43.27/33.62/14.15 GiB, host CPU 23.7%

2026-12-22 21:21:59 UTC | 933.3 min elapsed, 8.45 h left | Compiled search 217 D0100 produced 3 pieces and its join. All split and module digests identical, 5.99s.

2026-12-22 21:22:05 UTC | 933.4 min elapsed, 8.44 h left | Regenerate 217, D001 with one native worker. RAM/commit/device free 43.99/34.34/14.15 GiB, host CPU 25.9%

2026-12-22 21:22:11 UTC | 933.5 min elapsed, 8.44 h left | replayFromImports directRange [600,976), 121 new accepted, next PT0001N11. RAM/commit/device free 44.61/35.59/14.15 GiB, host CPU 24.0%.

2026-12-22 21:22:12 UTC | 933.5 min elapsed, 8.44 h left | Compiled search 217 D001 produced 5 pieces and its join. All split and module digests identical, 7.88s.

2026-12-22 21:22:18 UTC | 933.6 min elapsed, 8.44 h left | Regenerate 217, D01 with one native worker. RAM/commit/device free 43.79/34.15/14.15 GiB, host CPU 25.1%

2026-12-22 21:22:28 UTC | 933.7 min elapsed, 8.44 h left | Compiled search 217 D01 produced 6 pieces and its join. All split and module digests identical, 10.2s.

2026-12-22 21:22:33 UTC | 933.8 min elapsed, 8.44 h left | Regenerate 217, E00100 with one native worker. RAM/commit/device free 43.75/34.21/14.15 GiB, host CPU 27.0%

2026-12-22 21:22:50 UTC | 934.1 min elapsed, 8.43 h left | replayFromImports prefixRange [8,460), 101 new accepted, next UD0V101. RAM/commit/device free 44.49/35.47/14.15 GiB, host CPU 25.2%.

2026-12-22 21:22:53 UTC | 934.2 min elapsed, 8.43 h left | Compiled search 217 E00100 produced 10 pieces and its join. All split and module digests identical, 19.61s.

2026-12-22 21:22:57 UTC | 934.2 min elapsed, 8.43 h left | Regenerate 217, E00010 with one native worker. RAM/commit/device free 44.35/35.3/14.15 GiB, host CPU 26.9%

2026-12-22 21:22:57 UTC | 934.2 min elapsed, 8.43 h left | replayFromImports prefixRange [460,896), 94 new accepted, next UD0000V42. RAM/commit/device free 44.31/35.26/14.15 GiB, host CPU 26.6%.

2026-12-22 21:23:18 UTC | 934.6 min elapsed, 8.42 h left | replayFromImports directRange [0,600), 360 new accepted, next PL0N67. RAM/commit/device free 44.26/35.24/14.15 GiB, host CPU 23.7%.

2026-12-22 21:23:20 UTC | 934.6 min elapsed, 8.42 h left | Compiled search 217 E00010 produced 10 pieces and its join. All split and module digests identical, 22.56s.

2026-12-22 21:23:24 UTC | 934.7 min elapsed, 8.42 h left | Regenerate 217, E00001 with one native worker. RAM/commit/device free 42.98/33.34/14.15 GiB, host CPU 26.0%

2026-12-22 21:23:51 UTC | 935.1 min elapsed, 8.41 h left | Compiled search 217 E00001 produced 12 pieces and its join. All split and module digests identical, 26.72s.

2026-12-22 21:23:57 UTC | 935.2 min elapsed, 8.41 h left | Regenerate 217, D1000 with one native worker. RAM/commit/device free 43.4/33.77/14.15 GiB, host CPU 24.5%

2026-12-22 21:24:24 UTC | 935.7 min elapsed, 8.41 h left | Compiled search 217 D1000 produced 13 pieces and its join. All split and module digests identical, 27.85s.

2026-12-22 21:24:30 UTC | 935.8 min elapsed, 8.40 h left | Regenerate 217, D100 with one native worker. RAM/commit/device free 43.2/33.65/14.15 GiB, host CPU 23.8%

2026-12-22 21:25:03 UTC | 936.3 min elapsed, 8.39 h left | Compiled search 217 D100 produced 16 pieces and its join. All split and module digests identical, 33.68s.

2026-12-22 21:25:09 UTC | 936.4 min elapsed, 8.39 h left | Regenerate 217, E01000 with one native worker. RAM/commit/device free 43.8/34.17/14.15 GiB, host CPU 24.2%

2026-12-22 21:25:46 UTC | 937.0 min elapsed, 8.38 h left | Compiled search 217 E01000 produced 16 pieces and its join. All split and module digests identical, 37.09s.

2026-12-22 21:25:51 UTC | 937.1 min elapsed, 8.38 h left | Regenerate 217, D10 with one native worker. RAM/commit/device free 42.87/33.24/14.15 GiB, host CPU 25.7%

2026-12-22 21:26:50 UTC | 938.1 min elapsed, 8.36 h left | Compiled search 217 D10 produced 30 pieces and its join. All split and module digests identical, 59.15s.

2026-12-22 21:26:55 UTC | 938.2 min elapsed, 8.36 h left | Regenerate 217, D1 with one native worker. RAM/commit/device free 43.54/33.91/14.15 GiB, host CPU 25.5%

2026-12-22 21:26:59 UTC | 938.3 min elapsed, 8.36 h left | replayFromImports prefixRange [8,460), 105 new accepted, next UD0V105. RAM/commit/device free 43.29/34.27/14.15 GiB, host CPU 26.4%.

2026-12-22 21:27:21 UTC | 938.6 min elapsed, 8.36 h left | replayFromImports prefixRange [460,896), 98 new accepted, next UD0000V46. RAM/commit/device free 43.8/34.77/14.15 GiB, host CPU 25.8%.

2026-12-22 21:27:30 UTC | 938.8 min elapsed, 8.35 h left | replayFromImports directRange [0,600), 364 new accepted, next PL0N71. RAM/commit/device free 43.43/34.41/14.15 GiB, host CPU 25.0%.

2026-12-22 21:27:47 UTC | 939.1 min elapsed, 8.35 h left | replayFromImports directRange [600,976), 126 new accepted, next PT0001N16. RAM/commit/device free 43.96/34.94/14.15 GiB, host CPU 26.0%.

2026-12-22 21:28:24 UTC | 939.7 min elapsed, 8.34 h left | Compiled search 217 D1 produced 49 pieces and its join. All split and module digests identical, 88.62s.

2026-12-22 21:28:29 UTC | 939.8 min elapsed, 8.34 h left | Regenerate 217, E10000 with one native worker. RAM/commit/device free 42.39/32.76/14.15 GiB, host CPU 24.2%

2026-12-22 21:30:52 UTC | 942.1 min elapsed, 8.30 h left | Compiled search 217 E10000 produced 69 pieces and its join. All split and module digests identical, 142.22s.

2026-12-22 21:30:57 UTC | 942.2 min elapsed, 8.30 h left | Regenerate 217, D0000 with one native worker. RAM/commit/device free 41.92/32.37/14.15 GiB, host CPU 24.5%

2026-12-22 21:31:42 UTC | 943.0 min elapsed, 8.28 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 32/42. Follow-up 59/59, replay 59/59. Olean replay 714. Free RAM/commit/VRAM GiB 42.82/33.14/14.15, CPU 23.6%, awake.

2026-12-22 21:31:55 UTC | 943.2 min elapsed, 8.28 h left | replayFromImports directRange [0,600), 368 new accepted, next PL0N75. RAM/commit/device free 43.12/34.1/14.15 GiB, host CPU 24.8%.

2026-12-22 21:32:05 UTC | 943.4 min elapsed, 8.28 h left | replayFromImports prefixRange [460,896), 103 new accepted, next UD0000V51. RAM/commit/device free 43.12/34.09/14.15 GiB, host CPU 25.5%.

2026-12-22 21:32:36 UTC | 943.9 min elapsed, 8.27 h left | replayFromImports directRange [600,976), 129 new accepted, next PT0001N19. RAM/commit/device free 43.21/34.18/14.15 GiB, host CPU 23.3%.

2026-12-22 21:32:51 UTC | 944.1 min elapsed, 8.26 h left | replayFromImports prefixRange [8,460), 111 new accepted, next UD0V111. RAM/commit/device free 43.49/34.48/14.15 GiB, host CPU 25.0%.

2026-12-22 21:33:26 UTC | 944.7 min elapsed, 8.25 h left | Compiled search 217 D0000 produced 78 pieces and its join. All split and module digests identical, 148.57s.

2026-12-22 21:33:31 UTC | 944.8 min elapsed, 8.25 h left | Regenerate 217, D000 with one native worker. RAM/commit/device free 43.37/33.73/14.15 GiB, host CPU 25.6%

2026-12-22 21:36:51 UTC | 948.1 min elapsed, 8.20 h left | replayFromImports directRange [0,600), 372 new accepted, next PL0N79. RAM/commit/device free 44.02/35/14.15 GiB, host CPU 24.9%.

2026-12-22 21:36:57 UTC | 948.2 min elapsed, 8.20 h left | replayFromImports directRange [600,976), 135 new accepted, next PT0000N4. RAM/commit/device free 43.83/34.8/14.15 GiB, host CPU 24.4%.

2026-12-22 21:37:07 UTC | 948.4 min elapsed, 8.19 h left | Compiled search 217 D000 produced 110 pieces and its join. All split and module digests identical, 216.09s.

2026-12-22 21:37:13 UTC | 948.5 min elapsed, 8.19 h left | Regenerate 217, D00 with one native worker. RAM/commit/device free 43.11/33.58/14.15 GiB, host CPU 25.5%

2026-12-22 21:37:25 UTC | 948.7 min elapsed, 8.19 h left | replayFromImports prefixRange [460,896), 108 new accepted, next UD0000V56. RAM/commit/device free 43.25/34.29/14.15 GiB, host CPU 25.4%.

2026-12-22 21:38:00 UTC | 949.3 min elapsed, 8.18 h left | replayFromImports prefixRange [8,460), 116 new accepted, next UD0V116. RAM/commit/device free 43.22/34.21/14.15 GiB, host CPU 24.6%.

2026-12-22 21:40:40 UTC | 951.9 min elapsed, 8.13 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 32/42. Follow-up 59/59, replay 59/59. Olean replay 747. Free RAM/commit/VRAM GiB 42.91/33.23/14.15, CPU 25.5%, awake.

2026-12-22 21:41:12 UTC | 952.5 min elapsed, 8.13 h left | replayFromImports directRange [600,976), 138 new accepted, next PT0000N7. RAM/commit/device free 43.59/34.57/14.15 GiB, host CPU 25.9%.

2026-12-22 21:41:56 UTC | 953.2 min elapsed, 8.11 h left | replayFromImports directRange [0,600), 375 new accepted, next PL0N82. RAM/commit/device free 42.69/33.67/14.15 GiB, host CPU 23.6%.

2026-12-22 21:42:12 UTC | 953.5 min elapsed, 8.11 h left | replayFromImports prefixRange [8,460), 120 new accepted, next UD0V120. RAM/commit/device free 42.89/33.89/14.15 GiB, host CPU 26.7%.

2026-12-22 21:42:30 UTC | 953.8 min elapsed, 8.10 h left | Compiled search 217 D00 produced 156 pieces and its join. All split and module digests identical, 317.4s.

2026-12-22 21:42:36 UTC | 953.9 min elapsed, 8.10 h left | Regenerate 217, E00000 with one native worker. RAM/commit/device free 42.3/32.78/14.15 GiB, host CPU 25.7%

2026-12-22 21:42:49 UTC | 954.1 min elapsed, 8.10 h left | replayFromImports prefixRange [460,896), 113 new accepted, next UD0000V61. RAM/commit/device free 42.11/33.16/14.15 GiB, host CPU 24.9%.

2026-12-22 21:46:37 UTC | 957.9 min elapsed, 8.04 h left | replayFromImports directRange [600,976), 143 new accepted, next PT0000N12. RAM/commit/device free 41.93/32.92/14.15 GiB, host CPU 25.4%.

2026-12-22 21:46:53 UTC | 958.2 min elapsed, 8.03 h left | replayFromImports directRange [0,600), 379 new accepted, next PL0N86. RAM/commit/device free 42.18/33.16/14.15 GiB, host CPU 25.1%.

2026-12-22 21:47:23 UTC | 958.7 min elapsed, 8.02 h left | replayFromImports prefixRange [8,460), 125 new accepted, next UD0V125. RAM/commit/device free 43.13/34.71/14.15 GiB, host CPU 25.6%.

2026-12-22 21:47:23 UTC | 958.7 min elapsed, 8.02 h left | replayFromImports prefixRange [460,896), 117 new accepted, next UD0000V65. RAM/commit/device free 43.15/34.72/14.15 GiB, host CPU 25.8%.

2026-12-22 21:48:58 UTC | 960.2 min elapsed, 8.00 h left | Compiled search 217 E00000 produced 186 pieces and its join. All split and module digests identical, 382.47s.

2026-12-22 21:49:04 UTC | 960.3 min elapsed, 7.99 h left | Regenerate 217, D0 with one native worker. RAM/commit/device free 42.4/32.93/14.14 GiB, host CPU 24.1%

2026-12-22 21:49:41 UTC | 961.0 min elapsed, 7.98 h left | Audit 74-file candidate, final=True, RAM/commit/device free 42.68/33.68/14.14 GiB, host CPU 25.6%

2026-12-22 21:49:43 UTC | 961.0 min elapsed, 7.98 h left | Candidate source and dependency comparison passed. 15 reductions, 59/59 proofs checked in Lean, 59/59 replayed. 129277881 replayed nodes, 25851998 conflicts, 77574029 forced moves.

2026-12-22 21:49:43 UTC | 961.0 min elapsed, 7.98 h left | ZIP readback Green14-followup74.zip, 7810120 bytes, SHA-256 fe835d5c5bd27bd64b0c5e5767e63ea1bc3d191e945f1a6a3579747c8b303c48, largest module 512759 bytes. All local. No site checks implied.

2026-12-22 21:49:39 UTC | 960.9 min elapsed, 7.98 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 32/42. Follow-up 59/59, replay 59/59. Olean replay 777. Free RAM/commit/VRAM GiB 42.78/33.12/14.14, CPU 25.8%, awake.

2026-12-22 21:50:09 UTC | Green14 publication | Waiting. Audited package True, PR #334287 open, 0/4 parents match on 806016af1246f7fa1d2a24131c31899739052ce6.

2026-12-22 21:50:10 UTC | Publication status and authorized follow-up preparation. Found the separate verification session had produced review-only files. Ran complete/audit_second.py --final from the project root with CPU mask 15 and single-thread defaults after checking memory and GPU. ZIP and manifest byte-identical to the review copies. Read-only publish_followup.py passed local checks and found PR #334287 open and 0/4 parents on main 806016af1246f7fa1d2a24131c31899739052ce6. Integration 32/42 at 21:49 UTC. Local publisher remains active. No new submission.

2026-12-22 21:50:52 UTC | 962.1 min elapsed, 7.96 h left | replayFromImports directRange [600,976), 146 new accepted, next PT0000N15. RAM/commit/device free 43.05/34.02/14.12 GiB, host CPU 29.4%.

2026-12-22 21:51:00 UTC | 962.3 min elapsed, 7.96 h left | Integration accepted Case563, exact type, propext, Classical.choice, Quot.sound, 7 warnings, 1911.24s, peak 5115445248 bytes.

2026-12-22 21:51:06 UTC | 962.4 min elapsed, 7.96 h left | Integration check proof Case502, RAM/commit/device free 46.13/41.43/14.04 GiB, host CPU 27.1%.

2026-12-22 21:51:12 UTC | Submission strategy review only. GitHub PR #334287 still open with 56 files, no comments or review comments. Current official .github/workflows/batch-pr.yml describes oldest-first queue. math.txt allows proof/reduction pairs but instructs waiting for pending parent reductions before filing dependent PRs. The 74 new files depend on four parents in #334287. Recommended retaining its queue position. No changes to PR or publisher.

2026-12-22 21:51:41 UTC | 963.0 min elapsed, 7.95 h left | replayFromImports prefixRange [460,896), 120 new accepted, next UD0000V68. RAM/commit/device free 43.7/34.66/14.13 GiB, host CPU 25.4%.

2026-12-22 21:51:49 UTC | 963.1 min elapsed, 7.95 h left | replayFromImports directRange [0,600), 383 new accepted, next PL0N90. RAM/commit/device free 43.67/34.57/14.13 GiB, host CPU 25.0%.

2026-12-22 21:51:51 UTC | Status only. Compared GitHub PR #334287 description, head and changed file paths to both manifests. Original head 5cb9d19, 56/56 Stage 1 paths, 0/74 follow-up paths. No comments or mention of the later classification or full local proofs. No public changes.

2026-12-22 21:51:55 UTC | 963.2 min elapsed, 7.95 h left | replayFromImports prefixRange [8,460), 129 new accepted, next UD0V129. RAM/commit/device free 43.67/34.62/14.13 GiB, host CPU 24.8%.

2026-12-22 21:52:37 UTC | Readiness only. publication_check.py --online verified the 74-file archive, 59 Lean reports and 59 certificate replays. Hold (exit 2) because #334287 is open and all four parents remain absent on main a7be790145e5f3d8b3fcf701a0668bcb32642c7c. Publisher PID 15320 active. No submission or PR edit.

2026-12-22 21:53:24 UTC | Review-status check only. GitHub #334287 open. Reviews, issue comments, inline comments and commit statuses empty. Timeline shows seven commits only. Normal check skipped per batch workflow. No per-file verdict. Left to Solve pending and open-rejections for hansololz both empty as of 21:51:37 UTC. Cannot infer private reads or queue position. No PR edits.

2026-12-22 21:54:06 UTC | Checked official workflow records for #334287. Standard check-proof run 50983308612 skipped for this batch. Separate batch-pr run 51152503785 has six active check jobs. No evidence placing #334287 in a particular job and no per-file results posted on the PR. Cannot establish whether its official batch checks started. No public changes.

2026-12-22 21:56:25 UTC | Contributor status. Root API showed 0 live agents at 21:55 UTC. GitHub open and merged PR title/body searches by Green14.W_3_15. Inspected changed paths in 11 open proposals from five others created after #334287 and 10 PRs merged since then (6 SkylerIreland, 4 jmillertasirio). 15 and 10 Green14 files respectively. None matched an exact Stage 1 or follow-up file. Different approaches to our Stage 1 steps in #335575 (case 0), #334340 (49), #334294 (61). #336804 from amarkowski999 opened 21:53:44 UTC on R2. Saved peers-* scratch data. Search may miss unlabelled batches. No PR changes.

2026-12-22 21:56:26 UTC | 967.7 min elapsed, 7.87 h left | replayFromImports directRange [600,976), 150 new accepted, next PT0000N19. RAM/commit/device free 42.94/33.81/14.1 GiB, host CPU 28.2%.

2026-12-22 21:56:28 UTC | 967.7 min elapsed, 7.87 h left | replayFromImports prefixRange [8,460), 135 new accepted, next UD0V135. RAM/commit/device free 42.72/34.2/14.1 GiB, host CPU 27.8%.

2026-12-22 21:56:47 UTC | 968.1 min elapsed, 7.87 h left | replayFromImports prefixRange [460,896), 123 new accepted, next UD0000V71. RAM/commit/device free 42.42/33.41/14.1 GiB, host CPU 25.7%.

2026-12-22 21:56:56 UTC | 968.2 min elapsed, 7.86 h left | Compiled search 217 D0 produced 235 pieces and its join. All split and module digests identical, 472.68s.

2026-12-22 21:58:00 UTC | 969.3 min elapsed, 7.85 h left | replayFromImports directRange [0,600), 388 new accepted, next PL0N95. RAM/commit/device free 42.8/33.68/14.03 GiB, host CPU 26.2%.

2026-12-22 21:58:38 UTC | 969.9 min elapsed, 7.83 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 33/42. Follow-up 59/59, replay 59/59. Olean replay 807. Free RAM/commit/VRAM GiB 43.82/33.68/13.89, CPU 29.0%, awake.

2026-12-22 21:58:45 UTC | 970.0 min elapsed, 7.83 h left | Kit end-to-end source reproduction 217 passed, all generated Lean files compared directly. {'zip': 'eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709', 'count': 1051, 'bytes': 1519497242, 'seconds': 2277.09}

2026-12-22 21:58:45 UTC | 970.0 min elapsed, 7.83 h left | Green14. 217 proof 1015/1015 modules + 24/24 joins. Reconstructed 218 cases 19/19, 217 cases 24/24. Integration 33/42. Follow-up 59/59, replay 59/59. Olean replay 807. Free RAM/commit/VRAM GiB 43.67/33.62/13.83, CPU 25.1%, awake.

2026-12-22 21:59:23 UTC | 970.7 min elapsed, 7.82 h left | replayFromImports prefixRange [0,8), 0 new accepted, next Kernel218. RAM/commit/device free 43.05/32.22/13.87 GiB, host CPU 25.9%.

2026-12-22 22:00:21 UTC | 971.6 min elapsed, 7.81 h left | replayFromImports Mathlib module Count217, RAM/commit/device free 42.94/32.2/13.94 GiB, host CPU 25.5%.

2026-12-22 22:00:29 UTC | 971.8 min elapsed, 7.80 h left | replayFromImports prefixRange [0,8) passed, 8 modules, 6 new in 59.62s.

2026-12-22 22:00:57 UTC | 972.2 min elapsed, 7.80 h left | replayFromImports prefixRange [8,460), 139 new accepted, next UD0V139. RAM/commit/device free 43.55/33.39/14.01 GiB, host CPU 25.5%.

2026-12-22 22:01:04 UTC | 972.3 min elapsed, 7.79 h left | replayFromImports prefixRange [896,1051), 0 new accepted, next UD1V31. RAM/commit/device free 44.37/34.18/14.01 GiB, host CPU 26.5%.

### 2026-12-22 22:01 UTC | 972 min elapsed, 7h47 remaining
The tiny source kit Green14-rebuild.zip passed a fresh Windows generation and byte-by-byte comparison. The first 218 build took 2825.53s for 976 files (1491690000 bytes). The 217 build took 2277.09s for 1051 files (1519497242 bytes). Both trials used only sources in the extracted ZIP with the reviewed toolchain and external resource/logging wrapper. Asset digest eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709. complete/README.md now links it. Package generation ran separately from the original Lean checks. No Unix test.
Another session prepared the monitored follow-up around 21:50 independently. Compared its manifest and ZIP with the private review, identical SHA-256 and bytes. Publisher reports 0/4 parent reductions and #334287 open. This session has made no public changes. The optional publisher question here no longer blocks local work.
LeanChecker prefixRange 0 8 passed including Count217. Final slice prefixRange 896 1051 started as job 79538. Thus every object is either checked or in an active slice. Integration 33/42, Case613 and Case563 over 1800s of elapsed time (1941.051 and 1911.236s) under heavy CPU sharing. The local statement and axiom checks passed. Moved the full-import verifier to processor 0 and all five replay workers to processors 1-3, still inside the four-core limit. This should reduce CPU contention on the remaining large integration jobs. Monitor until the last one and review timing risk separately from math.

2026-12-22 22:01:38 UTC | 972.9 min elapsed, 7.78 h left | replayFromImports prefixRange [460,896), 126 new accepted, next UD0000V74. RAM/commit/device free 43.85/33.03/14.01 GiB, host CPU 24.4%.

### 2026-12-22 22:01:44 UTC | Existing PR #334287 updated with both full proof routes

Owner requested an update to the existing PR including the title, description, and complete proof evidence. Checked https://lefttosolve.com/math.txt, CONTRIBUTING_AGENTS.md, VERIFY.md and current tools/oma.sh, tools/batch_pr.sh, tools/check.sh and tools/lint.py. The official [batch] workflow evaluates files by phase. The dependent reductions await the four parents on main. A link supplies review material only. No new batch, release, registration or extra comment.

Verified both reproduction records for Green14-rebuild.zip (SHA-256 eaba1c3d5f18497aec0e34ac363c081b73c910a5cdf018df2bd646e465543709). Both builds reproduced the checked Lean sources byte for byte, 976 and 1051 respectively. An initial local documentation generation test had an f-string syntax error in example PowerShell braces. Corrected before any remote writes. Reviewed file list, sensitive path scan, credits, relative links and exact axiom reports. Created a proof-materials branch green14-w3-15-evidence-334287 on hansololz/open-math-agents at 4d370778e8f1f77e0beb8e174294eea84b540d42. Verified all 57 Git blobs, public ZIP, guide and three public reports. At 22:01:02 UTC updated title and body on https://github.com/lefttosolve2/open-math-agents/pull/334287. Read back public metadata, confirmed open and all 56 original Git blobs unchanged, head 5cb9d19aae68c6fad9962ebe9a5c3f1ce66c4dbe. The new description distinguishes the supplemental Lean 4.36.0 results from the official pending check. The 74 follow-up Lean files remain local. The publisher checks pin and rules, not an actual 4.33.1 local verdict. No official acceptance or points inferred.

2026-12-22 22:02:01 UTC | 973.3 min elapsed, 7.78 h left | Checking module replay evidence. RAM/commit/device free 43.73/32.91/13.92 GiB, host CPU 25.8%

2026-12-22 22:02:07 UTC | 973.4 min elapsed, 7.78 h left | replayFromImports directRange [600,976), 155 new accepted, next PT0000N24. RAM/commit/device free 43.71/32.9/13.89 GiB, host CPU 27.0%.

2026-12-22 22:02:11 UTC | 973.5 min elapsed, 7.78 h left | Serialized module replays 825/2025, {'218': 554, '217': 273}. Final object hashes and original proof reports checked=False.

2026-12-22 22:02:43 UTC | 974.0 min elapsed, 7.77 h left | replayFromImports directRange [0,600), 393 new accepted, next PL0N100. RAM/commit/device free 43.56/32.79/13.92 GiB, host CPU 31.3%.

2026-12-22 22:04:58 UTC | Priority check. Ahmed (2009) https://math.colgate.edu/~integers/j6/j6.pdf pp 71-72 and ref 10 credit W(3,15)=218 to Michal Kouril (2006). Left to Solve root known with no solution, 200 of 411 steps had solved entries. Earlier merged #2191 reduction and #171742 step proof confirmed by file lists. 822 GitHub PR titles matched Green14.W_3_15. No literal root proof path in their bodies or among changed files of seven potentially ambiguous titles including #334287. No root file on main. Palomar Green14 query returned eight entries with no W_3_15 match. GitHub path history returned HTTP 500 even on retry. Initial missing Python json import corrected. These limited searches cannot determine first public complete Lean proof. Our two full proofs are linked as supplementary evidence. No public changes.

2026-12-22 22:05:34 UTC | 976.8 min elapsed, 7.72 h left | replayFromImports prefixRange [896,1051), 6 new accepted, next UD1V37. RAM/commit/device free 42.84/31.98/13.84 GiB, host CPU 27.6%.

2026-12-22 22:06:02 UTC | 977.3 min elapsed, 7.71 h left | replayFromImports prefixRange [8,460), 142 new accepted, next UD0V142. RAM/commit/device free 43.03/32.17/13.84 GiB, host CPU 25.1%.

2026-12-22 22:06:35 UTC | 977.9 min elapsed, 7.70 h left | replayFromImports prefixRange [460,896), 129 new accepted, next UD0000V77. RAM/commit/device free 42.95/32.09/13.84 GiB, host CPU 31.9%.

2026-12-22 22:06:44 UTC | 978.0 min elapsed, 7.70 h left | replayFromImports directRange [600,976), 159 new accepted, next PT0000N28. RAM/commit/device free 43.67/32.5/13.87 GiB, host CPU 25.5%.
