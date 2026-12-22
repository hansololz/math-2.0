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
