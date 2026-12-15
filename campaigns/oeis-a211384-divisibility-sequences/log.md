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
