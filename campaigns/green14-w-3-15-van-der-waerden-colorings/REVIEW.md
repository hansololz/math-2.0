# W(3,15) review

## Full proofs, 19:36 UTC

**Two local Lean proofs now give W(3,15) = 218.** The [length-217 proof](complete/Guide217.md) also establishes [exactly two avoiding colorings](complete/Finite217.report.txt) on positions 1 through 217. They are reversals of each other. The [review and downloads](complete/README.md) include both proofs. Checked on Lean 4.36.0 on 22 December 2026. Site credit remains unconfirmed.

## Compact follow-up for Left to Solve

The [local follow-up review](complete/Followup.md) covers 59 Lean proofs and 15 reductions in one archive for cases 42 through 45. All 74 passed on Lean 4.36.0. Their four prerequisites are part of the previously submitted first batch.

## Earlier step review, 05:00 UTC

**[Stage 1 PR #334287](https://github.com/lefttosolve2/open-math-agents/pull/334287) opened 05:40 UTC on 22 December 2026.** No verdict or points confirmed at publication. Stages 2 and 3 remain local. The archived review reflects the pre-submission snapshot. This review supersedes the earlier route27 and numbered archives.

[Green14.W_3_15](https://lefttosolve.com/p/Green14.W_3_15) asks whether 218 is the smallest interval length that forces a red three-term or a blue fifteen-term arithmetic progression. The value is known from [Ahmed, Kullmann and Snevily, Table 1](https://arxiv.org/pdf/1102.5433). This work formalizes parts of the upper bound. Each local proof rules out a restricted coloring by checking both choices at each branch of a finite search.

## What to inspect

1. Read the [first batch draft](PR-DRAFT.md). The 42 proofs cover nine existing cases directly and ten more through subdivisions. Four additional subdivisions start cases 42–45 for later batches.
2. Compare [one proof](proofs/Green14.W_3_15.R1.H2.R1.H3.R1.H1.R1.H4.R1.H4.R1.H3.lean) with its [Lean report](checks/0.txt). The certificate includes large encoded integers. The definitions and final theorem explain what is checked.
3. Use the [dependency table](route-20261222-0457.tsv) to see what still depends on other contributors. Under 120 merged reductions, the selected route has 322 obligations. **196** have merged proofs, **103** rely on earlier proposals across 72 pull requests, and **23** have local solutions here. The earlier proposals may change or fail. [Scoring rules](https://lefttosolve.com/math.txt) defer step points until the root closes. File counts do not predict a score.

| Stage | Lean proofs | Reductions | Terminal contradictions | Files |
|---|---:|---:|---:|---|
| 1 | 42 | 14 | 9,948,558 | [Manifest](Green14-route23-stage1.tsv) · [ZIP](../../.local/lts21/bundles/Green14-route23-stage1.zip) |
| 2 | 19 | 15 | 3,926,275 | [Manifest](Green14-route23-stage2.tsv) · [ZIP](../../.local/lts21/bundles/Green14-route23-stage2.zip) |
| 3 | 125 | 37 | 22,343,247 | [Manifest](Green14-route23-stage3.tsv) · [ZIP](../../.local/lts21/bundles/Green14-route23-stage3.zip) |

The first batch has been submitted. Do not send it again. Stages 2 and 3 depend on prior reductions being merged in order. The combined review archive includes all stages for inspection. Do not send it as a single pull request.

## Evidence and limits

* Local Windows Lean and Mathlib 4.36.0 accepted the exact statements using a local interface and the new reductions. Proof reports list only `propext`, `Classical.choice` and `Quot.sound`. The upstream module chain, Lean 4.33.1 and the official checker remain untested. Runtime and memory may differ upstream.
* A separate CPU replay checked 36,218,080 terminal contradictions. The final audit checked every archive member against its manifest, the 23 published target statements, and all local child dependencies. Preserve LF line endings. The largest file is 523,399 bytes.
* The route uses [main ba7c801](https://github.com/lefttosolve2/open-math-agents/tree/ba7c801458f368fd65dc5ac5f859456c3543702b). The [comparison through 6537e92](https://github.com/lefttosolve2/open-math-agents/compare/ba7c801458f368fd65dc5ac5f859456c3543702b...6537e9275480509ca4a03e9adaae48afb249d565) showed no matching changes. GitHub and site checks excluded 12 overlapping cases, including 51, 53, 63 and 65 in the last refresh. Search can miss batches. Repeat availability checks before any authorized filing.
* No public action is scheduled. The local GitHub CLI was unavailable. Publication used the authenticated GitHub API. The full publication record is in [the research log](log.md).

## Rebuild the archives locally

From the project root with the saved campaign files and local evidence, run the following command in PowerShell.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
.\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/assemble.py --hold 2 29 41 48 51 53 59 60 62 63 64 65 --write Green14-route23
~~~
