# Endpoint cases for W(3,15)

**Two local Lean proofs now give W(3,15) = 218.** The [length-217 proof](complete/Guide217.md) also establishes [exactly two avoiding colorings](complete/Finite217.report.txt) on positions 1 through 217. They are reversals of each other. The [review and downloads](complete/README.md) include both proofs. Checked on Lean 4.36.0 on 22 December 2026. Site credit remains unconfirmed.

The [root problem](https://lefttosolve.com/p/Green14.W_3_15) asks for the van der Waerden number W(3,15). The value 218 was known before this work. These files address individual steps below its first reduction. Each has a nominal price of one point, held until the relevant tree closes up to the root. The [research log](log.md) records local checks, failures and status. Nothing here submits a proof.

**[Current review package](REVIEW.md)** covers 23 targets after the latest overlap check. The inventories below are historical.

## Earlier review package on 22 December 2026

The [dependency table](route-20261222.tsv) traces one route through 120 merged reductions at [revision 42d8815](https://github.com/lefttosolve2/open-math-agents/tree/42d88159f3366df6d887346d762836f82c77be76). It has 322 proof obligations. Of these, 195 have merged proofs. Earlier pull requests propose solutions for 100 more, including two subdivisions with complete sets of proposed proofs. The remaining 27 have complete local solutions here. Earlier pull requests can still fail verification or fail to merge. This package does not establish the root theorem on its own.

| Review stage | Proofs | Reductions | Manifest | Local archive |
|---|---:|---:|---|---|
| 1 | 51 | 16 | [Files](Green14-route27-stage1.tsv) | [ZIP](../../.local/lts21/bundles/Green14-route27-stage1.zip) |
| 2 | 19 | 15 | [Files](Green14-route27-stage2.tsv) | [ZIP](../../.local/lts21/bundles/Green14-route27-stage2.zip) |
| 3 | 125 | 37 | [Files](Green14-route27-stage3.tsv) | [ZIP](../../.local/lts21/bundles/Green14-route27-stage3.zip) |

These 195 local proof files and 68 local reductions account for 38,258,934 terminal contradictions. Eight additional targets have local proofs but earlier competing submissions. Cases 29 and 64 overlap [#333372](https://github.com/lefttosolve2/open-math-agents/pull/333372) and [#333413](https://github.com/lefttosolve2/open-math-agents/pull/333413). Case 59 overlaps [#333664](https://github.com/lefttosolve2/open-math-agents/pull/333664). The remaining five are listed in the earlier snapshot below. The three-stage package supersedes all earlier archives for review.

The checks used Windows Lean and Mathlib 4.36.0, a local interface containing the published parent statement, and the actual local reductions. Lean reported only `propext`, `Classical.choice` and `Quot.sound` for the proofs, and `propext` for reductions. Upstream uses Lean 4.33.1. Neither its full module chain nor the official checker has been run. The largest file is 523,399 bytes, so preserve LF line endings. The longest local proof check took 1,548.94 seconds and the highest peak working set was 6,413,635,584 bytes. The upstream runner can differ.

Follow the reproduction steps below to recheck the local evidence. Run this command from the project root to rebuild the filtered stage archives and verify their file hashes. This is an offline operation.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:PYTHONUTF8 = '1'
$c = 'campaigns/green14-w-3-15-van-der-waerden-colorings'
.\.local\venv\Scripts\python.exe "$c/assemble.py" --hold 2 29 41 48 59 60 62 64 --write Green14-route27
~~~

## Earlier coverage on 21 December 2026

As of 22:07 UTC, use the [26-target inventory](Green14-26-targets.tsv) and [26-target review ZIP](../../.local/lts21/bundles/Green14-26-targets.zip). Two more direct cases overlap [#333321](https://github.com/lefttosolve2/open-math-agents/pull/333321) and [#333356](https://github.com/lefttosolve2/open-math-agents/pull/333356). They are cases 2 and 62. The ZIP holds 57 proofs and 14 reductions with 13,304,214 terminal contradictions. Its SHA-256 is `54fa0a3948a9b0fc4307e6418dc525762cc8be330995dae754f1246f87ab7245`.

The [28-target inventory](Green14-28-targets.tsv) and [filtered review ZIP](../../.local/lts21/bundles/Green14-28-targets.zip) omit three direct proofs after checking the competing submissions on GitHub. They cover case 41 in [#332340](https://github.com/lefttosolve2/open-math-agents/pull/332340), case 48 in [#332521](https://github.com/lefttosolve2/open-math-agents/pull/332521) and case 60 in [#332497](https://github.com/lefttosolve2/open-math-agents/pull/332497). The filtered ZIP contains 59 proofs and 14 reductions, with 14,015,234 terminal contradictions. Its SHA-256 is `15e2937f29c1b05f4d6160a482049745d677273666b527a32df16d4759a48905`. This reflects the 18:22 UTC pending list and subsequent GitHub file checks. Recheck before considering a submission.

The [31-target inventory](Green14-31-targets.tsv) and the corresponding [unfiltered ZIP](../../.local/lts21/bundles/Green14-31-targets.zip) preserve the full local work including the three overlapping proofs. The ZIP contains 62 proofs and 14 reductions. Its SHA-256 is `f2016df4123a45b482368fb7a140e71083bf572f2612b7d9b76fa1566e460811`. All pre-31 archives are superseded. In particular the earlier version of case 4 reached 10.02 GB peak working set. The revised proof splits long runs of forced moves into smaller kernel checks and used 5.17 GB here.

Across the final proof files the longest local trial took 1,548.94 seconds, the maximum peak working set was 6,413,635,584 bytes and the largest file was 524,100 bytes. Preserve LF line endings. The independent replays reached 14,739,971 terminal contradictions in total. The local Lean checks used 4.36.0, the exact public definition in a local module and, for groups, the complete new reduction. The upstream compiler version, full upstream imports and official checker remain untested. Every solution reported only `propext`, `Classical.choice` and `Quot.sound`. The new reductions reported only `propext`.

The selected route runs through the first reduction of each of R1.H1 and R1.H2. The [public file inventory](coverage-1208.tsv) records Git revisions from 12:08 UTC for the 129 targets open at initial screening. One proof had merged by the time of the inventory. Other contributors had 91 proposed direct proofs and two proposed subdivisions with four proofs apiece. Those files still require upstream acceptance. The 13:46 UTC refresh at [750798c](https://github.com/lefttosolve2/open-math-agents/tree/750798ccd67c2d3e349beeea58cfa585d6c7e7b8) found the same merged files for this route.

The local work covers 31 published targets. Seventeen have a direct proof. Fourteen have a reduction and proofs for all its hypotheses. A local target number is the number in the second column of the inventory. A three-digit number appends the index of a new hypothesis. No credit has been recorded for this work.

## The four large cases

Cases 42 through 45 had proposed public reductions without the corresponding proofs at the revisions checked. We use a separate split R2 that retains the same 218 cells. A positive position in the search path means red and a negative one means blue. Each split narrows the possible colorings. Every leaf proof uses all the original assumptions. [The checker](forest_check.py) verifies the reductions with their local ancestors and the exact public statement through a local interface. The pilot leaf 45421 used its immediate parent as an interface with the earlier reductions checked separately.

| Case | Local proofs | Local reductions | Replayed terminal contradictions | Inventory |
|---|---:|---:|---:|---|
| 45 | 24 | 10 | 4,498,330 | [Stage 1](Green14-45-stage1.tsv) · [Stage 2](Green14-45-stage2.tsv) · [Stage 3](Green14-45-stage3.tsv) |
| 44 | 27 | 12 | 5,342,209 | [Stage 1](Green14-44-stage1.tsv) · [Stage 2](Green14-44-stage2.tsv) · [Stage 3](Green14-44-stage3.tsv) |
| 43 | 44 | 16 | 7,605,671 | [Stage 1](Green14-43-stage1.tsv) · [Stage 2](Green14-43-stage2.tsv) · [Stage 3](Green14-43-stage3.tsv) |
| 42 | 49 | 18 | 8,823,312 | [Stage 1](Green14-42-stage1.tsv) · [Stage 2](Green14-42-stage2.tsv) · [Stage 3](Green14-42-stage3.tsv) |

All four are locally complete. They appear in the 22 December package. See the [log](log.md) for the individual checks.

For cases 44 and 45, [cascade.py](cascade.py) tests the first red among up to three successive decisions and also covers the all-blue alternative. For the deeper search trees, [balanced.py](balanced.py) partitions a complete binary decision tree into blocks. In each block one disjunction specifies the allowed paths. The top theorem follows the decisions on the actual coloring. The next theorem selects the corresponding subblock, and the last unpacks the fixed color hypotheses for the individual proof. The independent check rejects duplicate or overlapping paths, checks a unique next cell at each prefix and verifies that the sum of the path weights 2⁻ᵈ is one, where d is the number of decisions. Thus the disjoint paths exhaust all colorings.

Each stage may depend on reductions in earlier stages. The upstream batch worker checks the reductions in a given batch against a common revision before checking the proofs. Check that each earlier reduction has landed before considering the next stage. These are local review artifacts. Any public action requires the owner's approval and an updated availability check.

From the project root, replay a case and verify every archive entry against its report with the following commands. The initial raw search and temporary compiled modules are unnecessary for this audit.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:PYTHONUTF8 = '1'
$c = 'campaigns/green14-w-3-15-van-der-waerden-colorings'
.\lab.cmd Memory -PlannedGiB 1
.\lab.cmd GPU
.\.local\venv\Scripts\python.exe "$c/forest_bundle.py" 45 --replay --write Green14-45
.\.local\venv\Scripts\python.exe "$c/forest_bundle.py" 44 --replay --write Green14-44
.\.local\venv\Scripts\python.exe "$c/forest_bundle.py" 43 --replay --write Green14-43
.\.local\venv\Scripts\python.exe "$c/forest_bundle.py" 42 --replay --write Green14-42
~~~

## What the files prove

The [coverage table](coverage.tsv) records the 129 remaining cases found in the selected tree on 2026-12-21. The second column links to 92 prospective proofs found in open pull requests. Acceptance and the full tree remain unresolved. The third column is a local case number, including potential targets. Only cases with a matching [report](checks/) and [proof](proofs/) have passed local Lean checking.

The [exact statements](problem.md) fix some colors on cells 0 through 216. Red is true. Suppose there is no three-term red progression and no fifteen-term blue progression. Each step asks for a positive difference at most 15 whose fourteen positions preceding 217 are blue.

Append a blue cell at 217. This cannot introduce a red triple. If a blue progression is created, its last cell is 217, and its first cell is 217 − 14d. Necessarily 1 ≤ d ≤ 15. The first fourteen terms give the conclusion, so it suffices to rule out an avoiding coloring of all 218 cells under the step hypotheses. Every use of a finite index is bounded before conversion. In particular 217 is never read through a wrapped index of the original coloring.

Case 41 already supplies a coloring of the natural numbers with blue at 217. Its conclusion is a monochromatic progression of the appropriate color and length in the first 218 cells. The proof applies the finite checker directly to that interval.

## Cases with more than one file

The [groups directory](groups/) contains local subdivisions of published targets. Each group keeps the original statement in parent.json, its proposed reduction under reductions/, and its exact hypotheses in targets.json. The new numbers are local labels. They carry no confirmed site price. Check every file in a group together. A group with any missing child proof or check is still in progress.

The reduction tests the selected cells in order. Either a first red cell occurs or all selected cells are blue. The new statements keep every preceding cell blue in the first-red case and keep all the original assumptions. Each proof file imports the reduction defining its exact statement. Lean checks that the reduction's main theorem supplies the original statement from the listed hypotheses. Each child proof has its own OMA.solution name as required by the site.

For example, run the integrity and replay audit below from the project root. This checks the split against the saved parent, the proof and reduction hashes, the saved reports, and all the search hints. To recompile the files follow the module check instructions below with case numbers 541, 542, 543, 641 and 642. Each check recompiles the actual reduction against the local interface for its parent.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
.\.local\venv\Scripts\python.exe campaigns/green14-w-3-15-van-der-waerden-colorings/group_check.py 54 64
~~~

## How the proof works

The 1,590 progressions of length fifteen on 218 cells must each contain a red cell. Two red positions exclude all third positions that would complete a red triple. After removing those and all known blue cells, any progression with no possible red position is contradictory. A row with exactly one possible red position forces it. Otherwise the certificate supplies a position, and both colors are checked. Every termination of a successful check has a contradiction. The search score never discards a branch.

The Lean proof uses a compatibility predicate between partial states and candidate colorings. It checks each conflict or forced red inference against the underlying progression, including its bounds, and proves the two-color split by cases. The fast bit operations find possible witnesses. The soundness theorem works for arbitrary branching hints and arbitrary ways to advance the hint stream. A large forced subtree can be split explicitly, with a separate contradiction for the opposite color. The Python replay chooses forced points itself and uses separate masks for covered rows and available cells. Each replay must exhaust its hints exactly.

The files in [proofs](proofs/) adapt the checker and endpoint argument from [this merged proof](https://github.com/lefttosolve2/open-math-agents/blob/1178e5e7c7fe069c099aca3ef435c07f5315cb32/proofs/Green14.W_3_15.R1.H2.R1.H4.R1.H4.R1.H3.R1.H4.lean) with credit to the earlier Apache-2.0 checker by @cole-dexter and @Genbox. The specific assumptions, masks and search certificates were generated locally. See [targets.json](targets.json) for the full step names and parent credits. The case numbers below are local identifiers.

## Local records

[Checks](checks/) and the checks directories within [groups](groups/) store reviewed Lean reports with proof and reduction hashes. [LICENSE](upstream/LICENSE) and [NOTICE](upstream/NOTICE) are verbatim copies from the pinned Left to Solve repository. The earlier approval request covered only 14, 15, 16, 22, 23 and 30. A combined archive is for local review. Any public submission requires specific permission.

## Reproduction on Windows

Run the following from the project root, one check at a time. Choose a case number from targets.json. The independent replay needs only the proof files, the target data and Python. It does not require a C build.

~~~powershell
$c = 'campaigns/green14-w-3-15-van-der-waerden-colorings'
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:PYTHONUTF8 = '1'
.\lab.cmd Memory -PlannedGiB 12
.\lab.cmd GPU
.\.local\venv\Scripts\python.exe "$c/controls.py"
.\lab.cmd Run green14-w-3-15 -PlannedGiB 1
.\.local\venv\Scripts\python.exe "$c/group_check.py" 46 47 49 50 52 53 54 55 56 58 59 61 63 64
.\.local\venv\Scripts\python.exe "$c/bundle.py" 46 47 49 50 52 53 54 55 56 58 59 61 63 64 --write Green14-31-targets
.\.local\venv\Scripts\python.exe "$c/bundle.py" 46 47 49 50 52 53 54 55 56 58 59 61 63 64 --hold 41 48 60 --write Green14-28-targets
.\.local\venv\Scripts\python.exe "$c/bundle.py" 46 47 49 50 52 53 54 55 56 58 59 61 63 64 --hold 2 41 48 60 62 --write Green14-26-targets
.\.local\venv\Scripts\python.exe "$c/audit.py" 23
.\lab.cmd Verify green14-w-3-15 -PlannedGiB 12
~~~

The audit stages the selected proof in Proof.lean using Mathlib and the parent definition in place of the upstream import. It appends the exact definition, solution and axiom print commands. The separate module test preserves the proof's import by building a local module containing just that definition. It needs a local Mathlib checkout and psutil.

~~~powershell
$v = (Resolve-Path .local/venv/Scripts/python.exe).Path
$check = (Resolve-Path "$c/module_check.py").Path
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$env:LEAN_NUM_THREADS = '1'
$env:PYTHONUTF8 = '1'
Push-Location .local/mathlib
try { & "$HOME/.elan/bin/lake.exe" env $v $check 23 } finally { Pop-Location }
~~~

The affinity mask above covers four of the sixteen logical processors on this machine. The local installation is Lean 4.36.0. Upstream pins Lean 4.33.1. Neither local test includes the full upstream module chain or the official checker. Recheck those, ownership, availability of the full target ID, and competing pull requests before any proposed publication. Owner approval is required before publishing.

## Search and verification

The C generator uses one thread. For a free cell it weights the unhit rows through it by the number of available cells. Its score also depends on the sum of the weights that would be removed by marking this cell red. The successful search used ratio 23 and bias 12. Left and right subtrees correspond to red and blue. The independent verifier reads the decisions from the Lean file, so the search library and intermediate files can be discarded without invalidating any check.

The generated hints are either byte indices, prefix-coded indices, ranks within groups of sixteen free positions, or ranks counted from the center within a half board. The group of sixteen uses consecutive board indices and skips the occupied cells when counting. The last encoding forms cumulative counts in ten-bit fields, then identifies the first field strictly above the requested ordinal. The optional rank_test.py diagnostics use the intermediate search traces. The controls.py and replay.py checks use only the supplied proof files and targets.json.


## Shortening the larger certificates

For the additional cases, the [optimizer](tune.c) tries other high-scoring cells at intermediate branches. It keeps a new subtree only if the search resolves it completely with lower cost. The [GPU search](alternatives.c) then tests candidate trees of depth one or two between forced moves. The same C source builds the sequential host comparison. The Python driver checks all output slots on the first batch, including zeros, before it runs the remaining batches. The independent replay and Lean checker work from the final hints alone.

The following optional build commands use the Windows Elan installation and workspace used during this run. The driver reads the workspace's existing NVRTC wrapper in [the A351871 campaign](../oeis-a351871-gcd-recurrence/cuda_local.py). It requires the matching NVIDIA hardware and DLLs. The wrapper only accesses the compiler and driver. Check GPU and host headroom between runs. Existing reports can be verified without building these programs.

~~~powershell
[Diagnostics.Process]::GetCurrentProcess().ProcessorAffinity = 15
$c = 'campaigns/green14-w-3-15-van-der-waerden-colorings'
$d = '.local/lts21'
$b = "$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin"
New-Item -ItemType Directory -Force -Path $d | Out-Null
foreach ($n in 'search','tune','alternatives') {
    & "$b/clang.exe" -O3 -march=native -ffreestanding -fno-stack-protector -c "$c/$n.c" -o "$d/$n.obj"
    if ($LASTEXITCODE) { throw "Compilation failed for $n" }
    & "$b/lld.exe" -flavor link /dll /noentry /nodefaultlib "/out:$d/$n.dll" "$d/$n.obj"
    if ($LASTEXITCODE) { throw "Linking failed for $n" }
}
~~~

Each numbered case needs its API definition in targets.json or the corresponding apiNN file under .local/lts21. For a fresh search, use an empty scratch subdirectory with a distinct name. The statistics and proof fingerprints in [the log](log.md) identify which experiments produced checked files. The following example uses case 62. Use one experiment per case at a time, since the generated files share case numbers.

~~~powershell
$v = (Resolve-Path .local/venv/Scripts/python.exe).Path
.\lab.cmd Memory -PlannedGiB 3
.\lab.cmd GPU -PlannedGiB 1
& $v "$c/tune.py" 62 replay62 18 180 3 2
& $v "$c/alternatives.py" 62 full two replay62
& $v "$c/compact.py" 62 two replay62
~~~

This produces a candidate under .local/lts21/small. To run the local import check on the candidate, add the argument `small` after the case number in the module_check.py command above. The generator refuses oversized files. The trial and the independent checks must both succeed before adding a candidate to proofs.
