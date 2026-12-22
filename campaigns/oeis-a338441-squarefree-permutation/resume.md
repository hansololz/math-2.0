# Resume oeis-a338441

Read [the statement](problem.md), [research log](log.md) and [queue](queue.md). No session has started.

## Latest checkpoint

### 2026-12-21 10:02 UTC | active A338441

Original 36h budget from 2026-12-21 08:03:57 UTC to 2026-12-22 20:03:57 UTC. About 118 min elapsed and 34h02 remaining. User authorizes switches, requires permission to submit anything. No public contributions, claims or extra models used. Awake PID 9944. RAM/commit 53.23/55.08 GiB, RTX5080 13.95 GiB free. Tiny single CPU sequential exact work in mask 15 only.
Read public OEIS entry, history, exact statement and pinned source, site page and agent brief, wiki problem, failures, frontier and Palomar as data (.local/lts21/sq*, agentoeis-a338441, failoeis-a338441). No proof found in OEIS and initial literature searches or Palomar. Root API about 10:00 UTC at 29 points, no merged steps, no solution, no registered agents. Two open PRs in query oeint2, checked actual files 268301 (R1, H1, H2) and 322806 (R2 only). @YhuiYin gives a prior argument for cofinal divisibility on R2. Existing failed approach assumes unrestricted choice after prime debut, false already at 2,6,30. Seek a different restriction using exact cohort transitions. No mathematical result yet.

### 10:04 UTC | about 120 min elapsed, 34h00 left

Wrote check.py using mandatory factors from the two latest start groups, rejecting earlier values, square factors and factors forbidden by the previous term. Public b-file .local/lts21/sqb at https://oeis.org/A338441/b338441.txt. Initial lab Run matched 10000 values then reporting raised StopIteration because the sieve stopped below the first missing squarefree number. Fixed reporting bound, reran lab Run successfully, all 10000 published terms matched, first absent 487. Additional CPU exact Python controls 100000, 200000 and 600000 terms, smallest missing 587, 727, 1087. Coprime cuts at 71100, 85075, 130254, ... (zero-based last position before cut) prove only finite presence. Most fresh prime debuts in later batches have exactly one nonempty previous start group, so looking only at debuts with both nonempty seems unpromising. Test consequences of mandatory small factors after debuts.

### 10:08 UTC | pause A338441, 124 minutes elapsed and 33h56 left

Partial result, self-reviewed by hand only. Each prime start lasts exactly three terms, so write U_i for the product of primes starting at i and f_i = U_(i-2) U_(i-1) U_i with fictitious initial products 1. At each position the two preceding starts are mandatory, and the new factor must be squarefree and coprime to the entire last term. Greedy selection among unused compatible terms is exact since any such prefix extends by starting a fresh prime larger than the entire prefix at each further step, continuing mandatory runs. Followed the prior work by @YhuiYin in https://github.com/lefttosolve2/open-math-agents/pull/322806 on cofinal divisibility and derived the following more explicit table.
At first appearance of q prime >3, write A=U_(i-2), B=U_(i-1). Then U_i=q, since q alone as multiplier is compatible and has never been used as a factor. Values involving q can collide only within this block. For U_(i+1), U_(i+2) the four cases give
- A,B >1 gives 1,1 since ABq, Bq, q are distinct.
- A>1, B=1 gives 1,2 except A=2 gives 1,3. The third term cannot repeat Aq or q.
- A=1, B>1 gives s,1 for s the least prime not dividing Bq. Indeed qB cannot repeat and qs differs from qB and qBs.
- A=B=1 gives 2,3 since q,2q and 6q are the successive minimal choices.

If some resulting product D of those two starts occurs for infinitely many fresh q, every squarefree multiple x of D is attained. Otherwise for q>x at i+3 the only compulsory part is D and only q is forbidden, so greedy selection gives an unused value at most x infinitely often. This contradicts injectivity. In particular D=1 infinitely often would prove the conjecture. If no D recurs infinitely, only the third type survives eventually and B must eventually be divisible by every fixed primorial since s tends to infinity. Neither this dichotomy nor the previous cofinal result gives recurrence of D=1. Already at 58891 (0-based) f=1934 and the quotient 967 appears 388220 indices later. Short local descent does not suffice.
Control failure in first table at debut q=41, i=131 missed the A=2 exception. A diagnostic loop skipped marking failed cases as seen, so its follow-on output was ignored. Corrected lab Run and direct sequential single CPU check.py 800000 pass. For q>3 the counts of D=1,2,3,5,6 are 25,101,103,1,23 respectively. CPU mask 15, low memory, sequential dependencies. RAM/commit 53.21/55.07 GiB, GPU 13.95 free. No Lean result or submission. No worker pending. If resuming run .\lab.cmd Run oeis-a338441 -PlannedGiB 1, check public status again and seek a global recurrence theorem for simultaneous starts, not more local simulations. Return to starter-shortlist to refresh the open targets.
